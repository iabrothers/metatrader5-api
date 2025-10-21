from flask import Blueprint, jsonify, request
import MetaTrader5 as mt5
import logging
from datetime import datetime
from flasgger import swag_from

order_bp = Blueprint('order', __name__)
logger = logging.getLogger(__name__)

@order_bp.route('/order', methods=['POST'])
@swag_from({
    'tags': ['Order'],
    'parameters': [
        {
            'name': 'body',
            'in': 'body',
            'required': True,
            'schema': {
                'type': 'object',
                'properties': {
                    'symbol': {'type': 'string'},
                    'volume': {'type': 'number'},
                    'type': {'type': 'string', 'enum': ['BUY', 'SELL']},
                    'deviation': {'type': 'integer', 'default': 20},
                    'magic': {'type': 'integer', 'default': 0},
                    'comment': {'type': 'string', 'default': ''},
                    'type_filling': {'type': 'integer', 'description': 'Filling mode (1=IOC, 2=FOK, 3=RETURN). If not provided, system tries without filling mode first, then auto-retries with fallback modes', 'enum': [1, 2, 3]},
                    'sl': {'type': 'number'},
                    'tp': {'type': 'number'}
                },
                'required': ['symbol', 'volume', 'type']
            }
        }
    ],
    'responses': {
        200: {
            'description': 'Order executed successfully.',
            'schema': {
                'type': 'object',
                'properties': {
                    'message': {'type': 'string'},
                    'result': {
                        'type': 'object',
                        'properties': {
                            'retcode': {'type': 'integer'},
                            'order': {'type': 'integer'},
                            'magic': {'type': 'integer'},
                            'price': {'type': 'number'},
                            'symbol': {'type': 'string'},
                            # Add other relevant fields as needed
                        }
                    }
                }
            }
        },
        400: {
            'description': 'Bad request or order failed.'
        },
        500: {
            'description': 'Internal server error.'
        }
    }
})
def send_market_order_endpoint():
    """
    Send Market Order
    ---
    description: Execute a market order for a specified symbol with optional parameters.
    """
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "Order data is required"}), 400

        required_fields = ['symbol', 'volume', 'type']
        if not all(field in data for field in required_fields):
            return jsonify({"error": "Missing required fields"}), 400

        # Get symbol info to determine supported filling mode
        symbol_info = mt5.symbol_info(data['symbol'])
        if symbol_info is None:
            return jsonify({"error": "Failed to get symbol info"}), 400
        
        # Get current price
        tick = mt5.symbol_info_tick(data['symbol'])
        if tick is None:
            return jsonify({"error": "Failed to get symbol price"}), 400

        # Determine the appropriate filling mode
        # If user provided type_filling, use it; otherwise try Deriv-compatible approach
        if 'type_filling' in data:
            type_filling = data['type_filling']
            logger.info(f"Using user-provided filling mode: {type_filling}")
            
            # Prepare the order request with user-specified filling mode
            request_data = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": data['symbol'],
                "volume": float(data['volume']),
                "type": data['type'],
                "deviation": data.get('deviation', 20),
                "magic": data.get('magic', 0),
                "comment": data.get('comment', ''),
                "type_time": mt5.ORDER_TIME_GTC,
                "type_filling": type_filling,
            }
        else:
            # Deriv compatibility: Try without type_filling first, then fallback modes
            symbol_filling_mode = symbol_info.filling_mode
            logger.info(f"Symbol's detected filling mode: {symbol_filling_mode}")
            
            # First attempt: Let MT5 decide (no type_filling parameter)
            logger.info("Deriv compatibility: Attempting order without type_filling parameter")
            request_data = {
                "action": mt5.TRADE_ACTION_DEAL,
                "symbol": data['symbol'],
                "volume": float(data['volume']),
                "type": data['type'],
                "deviation": data.get('deviation', 20),
                "magic": data.get('magic', 0),
                "comment": data.get('comment', ''),
                "type_time": mt5.ORDER_TIME_GTC,
                # No type_filling - let MT5 decide
            }

        # Set price based on order type
        if data['type'] == mt5.ORDER_TYPE_BUY:
            request_data["price"] = tick.ask
        elif data['type'] == mt5.ORDER_TYPE_SELL:
            request_data["price"] = tick.bid
        else:
            return jsonify({"error": "Invalid order type"}), 400

        # Add optional SL/TP if provided
        if 'sl' in data:
            request_data["sl"] = data['sl']
        if 'tp' in data:
            request_data["tp"] = data['tp']

        # Send order
        result = mt5.order_send(request_data)
        
        # If order failed and we didn't specify type_filling, try fallback modes
        if result.retcode != mt5.TRADE_RETCODE_DONE and 'type_filling' not in data:
            logger.warning(f"Order failed without type_filling, retcode: {result.retcode}")
            
            # Try fallback filling modes for Deriv compatibility
            fallback_modes = [
                (mt5.ORDER_FILLING_RETURN, "RETURN"),
                (mt5.ORDER_FILLING_FOK, "FOK"),
                (mt5.ORDER_FILLING_IOC, "IOC")
            ]
            
            for mode_value, mode_name in fallback_modes:
                logger.info(f"Trying fallback mode: {mode_name} ({mode_value})")
                
                # Create new request with fallback mode
                fallback_request = request_data.copy()
                fallback_request["type_filling"] = mode_value
                
                # Send order with fallback mode
                result = mt5.order_send(fallback_request)
                if result.retcode == mt5.TRADE_RETCODE_DONE:
                    logger.info(f"Order succeeded with {mode_name} mode")
                    break
                else:
                    logger.warning(f"Order failed with {mode_name} mode, retcode: {result.retcode}")
        
        # Check final result
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            error_code, error_str = mt5.last_error()
            
            return jsonify({
                "error": f"Order failed: {result.comment}",
                "mt5_error": error_str,
                "result": result._asdict()
            }), 400

        return jsonify({
            "message": "Order executed successfully",
            "result": result._asdict()
        })
    
    except Exception as e:
        logger.error(f"Error in send_market_order: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@order_bp.route('/orders', methods=['GET'])
@swag_from({
    'tags': ['Order'],
    'responses': {
        200: {
            'description': 'Orders retrieved successfully.',
            'schema': {
                'type': 'object',
                'properties': {
                    'orders': {
                        'type': 'array',
                        'items': {
                            'type': 'object',
                            'properties': {
                                'ticket': {'type': 'integer'},
                                'time_setup': {'type': 'string', 'format': 'date-time'},
                                'type': {'type': 'integer'},
                                'state': {'type': 'integer'},
                                'time_expiration': {'type': 'string', 'format': 'date-time'},
                                'magic': {'type': 'integer'},
                                'position_id': {'type': 'integer'},
                                'position_by_id': {'type': 'integer'},
                                'reason': {'type': 'integer'},
                                'volume_initial': {'type': 'number'},
                                'volume_current': {'type': 'number'},
                                'price_open': {'type': 'number'},
                                'sl': {'type': 'number'},
                                'tp': {'type': 'number'},
                                'price_current': {'type': 'number'},
                                'price_stoplimit': {'type': 'number'},
                                'symbol': {'type': 'string'},
                                'comment': {'type': 'string'},
                                'external_id': {'type': 'string'}
                            }
                        }
                    },
                    'count': {'type': 'integer'}
                }
            }
        },
        500: {
            'description': 'Internal server error.'
        }
    }
})
def get_orders_endpoint():
    """
    Get Pending Orders
    ---
    description: Retrieve all pending orders from the trading account.
    """
    try:
        # Get pending orders
        orders = mt5.orders_get()
        
        if orders is None:
            return jsonify({"orders": [], "count": 0}), 200
        
        # Convert to list of dictionaries
        orders_list = []
        for order in orders:
            order_dict = order._asdict()
            # Convert timestamps to readable format
            if order_dict['time_setup'] > 0:
                order_dict['time_setup'] = datetime.fromtimestamp(order_dict['time_setup']).isoformat()
            if order_dict['time_expiration'] > 0:
                order_dict['time_expiration'] = datetime.fromtimestamp(order_dict['time_expiration']).isoformat()
            orders_list.append(order_dict)
        
        return jsonify({
            "orders": orders_list,
            "count": len(orders_list)
        })
    
    except Exception as e:
        logger.error(f"Error in get_orders: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500