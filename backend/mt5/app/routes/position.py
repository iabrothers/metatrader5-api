from flask import Blueprint, jsonify, request
import MetaTrader5 as mt5
import logging
from lib import close_position, close_all_positions, get_positions
from flasgger import swag_from

position_bp = Blueprint('position', __name__)
logger = logging.getLogger(__name__)

@position_bp.route('/close_position', methods=['POST'])
@swag_from({
    'tags': ['Position'],
    'parameters': [
        {
            'name': 'body',
            'in': 'body',
            'required': True,
            'schema': {
                'type': 'object',
                'properties': {
                    'position': {
                        'type': 'object',
                        'properties': {
                            'type': {'type': 'integer'},
                            'ticket': {'type': 'integer'},
                            'symbol': {'type': 'string'},
                            'volume': {'type': 'number'}
                        },
                        'required': ['type', 'ticket', 'symbol', 'volume']
                    }
                },
                'required': ['position']
            }
        }
    ],
    'responses': {
        200: {
            'description': 'Position closed successfully.',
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
            'description': 'Bad request or failed to close position.'
        },
        500: {
            'description': 'Internal server error.'
        }
    }
})
def close_position_endpoint():
    """
    Close a Specific Position
    ---
    description: Close a specific trading position based on the provided position data.
    """
    try:
        data = request.get_json()
        if not data or 'position' not in data:
            return jsonify({"error": "Position data is required"}), 400
        
        result = close_position(data['position'])
        if result is None:
            return jsonify({"error": "Failed to close position"}), 400
        
        return jsonify({"message": "Position closed successfully", "result": result._asdict()})
    
    except Exception as e:
        logger.error(f"Error in close_position: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@position_bp.route('/close_all_positions', methods=['POST'])
@swag_from({
    'tags': ['Position'],
    'parameters': [
        {
            'name': 'body',
            'in': 'body',
            'required': False,
            'schema': {
                'type': 'object',
                'properties': {
                    'order_type': {'type': 'string', 'enum': ['BUY', 'SELL', 'all'], 'default': 'all'},
                    'magic': {'type': 'integer'}
                }
            }
        }
    ],
    'responses': {
        200: {
            'description': 'Closed positions successfully.',
            'schema': {
                'type': 'object',
                'properties': {
                    'message': {'type': 'string'},
                    'results': {
                        'type': 'array',
                        'items': {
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
            }
        },
        400: {
            'description': 'Bad request or no positions were closed.'
        },
        500: {
            'description': 'Internal server error.'
        }
    }
})
def close_all_positions_endpoint():
    """
    Close All Positions
    ---
    description: Close all open trading positions based on optional filters like order type and magic number.
    """
    try:
        data = request.get_json() or {}
        order_type = data.get('order_type', 'all')
        magic = data.get('magic')
        
        results = close_all_positions(order_type, magic)
        if not results:
            return jsonify({"message": "No positions were closed"}), 200
        
        return jsonify({
            "message": f"Closed {len(results)} positions",
            "results": [result._asdict() for result in results]
        })
    
    except Exception as e:
        logger.error(f"Error in close_all_positions: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@position_bp.route('/modify_sl_tp', methods=['POST'])
@swag_from({
    'tags': ['Position'],
    'parameters': [
        {
            'name': 'body',
            'in': 'body',
            'required': True,
            'schema': {
                'type': 'object',
                'properties': {
                    'position': {'type': 'integer'},
                    'sl': {'type': 'number'},
                    'tp': {'type': 'number'}
                },
                'required': ['position']
            }
        }
    ],
    'responses': {
        200: {
            'description': 'SL/TP modified successfully.',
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
            'description': 'Bad request or failed to modify SL/TP.'
        },
        500: {
            'description': 'Internal server error.'
        }
    }
})
def modify_sl_tp_endpoint():
    """
    Modify Stop Loss and Take Profit
    ---
    description: Modify the Stop Loss (SL) and Take Profit (TP) levels for a specific position.
    """
    try:
        data = request.get_json()
        if not data or 'position' not in data:
            return jsonify({"error": "Position data is required"}), 400
        
        position = data['position']
        sl = data.get('sl')
        tp = data.get('tp')
        
        # Validar que al menos uno de SL o TP esté presente
        if sl is None and tp is None:
            return jsonify({"error": "At least one of 'sl' or 'tp' must be provided"}), 400
        
        # Obtener información de la posición para validaciones
        positions = mt5.positions_get()
        if positions is None:
            return jsonify({"error": "Failed to get positions"}), 400
        
        position_info = None
        for pos in positions:
            if pos.ticket == position:
                position_info = pos
                break
        
        if position_info is None:
            return jsonify({"error": f"Position {position} not found"}), 400
        
        # Obtener información del símbolo para validaciones
        symbol_info = mt5.symbol_info(position_info.symbol)
        if symbol_info is None:
            return jsonify({"error": f"Failed to get symbol info for {position_info.symbol}"}), 400
        
        # Obtener precio actual
        tick = mt5.symbol_info_tick(position_info.symbol)
        if tick is None:
            return jsonify({"error": f"Failed to get current price for {position_info.symbol}"}), 400
        
        # Preparar request_data
        request_data = {
            "action": mt5.TRADE_ACTION_SLTP,
            "position": position,
        }
        
        # Obtener parámetros comunes
        digits = symbol_info.digits
        point = symbol_info.point
        stops_level = symbol_info.trade_stops_level
        min_distance = stops_level * point
        
        # Manejar SL
        if sl is not None:
            if sl == 0.0:
                # Para eliminar SL, usar 0.0
                request_data["sl"] = 0.0
            else:
                # Validar distancia mínima para SL
                if position_info.type == 0:  # BUY
                    # Para BUY, SL debe estar por debajo del precio actual
                    if sl >= tick.bid:
                        return jsonify({"error": f"SL for BUY position must be below current price. Current bid: {tick.bid}, SL: {sl}"}), 400
                    if tick.bid - sl < min_distance:
                        return jsonify({"error": f"SL too close to current price. Minimum distance: {min_distance}, Current distance: {tick.bid - sl}"}), 400
                else:  # SELL
                    # Para SELL, SL debe estar por encima del precio actual
                    if sl <= tick.ask:
                        return jsonify({"error": f"SL for SELL position must be above current price. Current ask: {tick.ask}, SL: {sl}"}), 400
                    if sl - tick.ask < min_distance:
                        return jsonify({"error": f"SL too close to current price. Minimum distance: {min_distance}, Current distance: {sl - tick.ask}"}), 400
                
                # Redondear a los dígitos correctos
                request_data["sl"] = round(sl, digits)
        
        # Manejar TP
        if tp is not None:
            if tp == 0.0:
                # Para eliminar TP, usar 0.0
                request_data["tp"] = 0.0
            else:
                # Validar distancia mínima para TP
                if position_info.type == 0:  # BUY
                    # Para BUY, TP debe estar por encima del precio actual
                    if tp <= tick.ask:
                        return jsonify({"error": f"TP for BUY position must be above current price. Current ask: {tick.ask}, TP: {tp}"}), 400
                    if tp - tick.ask < min_distance:
                        return jsonify({"error": f"TP too close to current price. Minimum distance: {min_distance}, Current distance: {tp - tick.ask}"}), 400
                else:  # SELL
                    # Para SELL, TP debe estar por debajo del precio actual
                    if tp >= tick.bid:
                        return jsonify({"error": f"TP for SELL position must be below current price. Current bid: {tick.bid}, TP: {tp}"}), 400
                    if tick.bid - tp < min_distance:
                        return jsonify({"error": f"TP too close to current price. Minimum distance: {min_distance}, Current distance: {tick.bid - tp}"}), 400
                
                # Redondear a los dígitos correctos
                request_data["tp"] = round(tp, digits)
        
        # IMPORTANTE: Solo agregar SL/TP al request si fueron especificados
        # No agregar campos None o usar valores actuales automáticamente
        
        logger.info(f"Sending modify SL/TP request: {request_data}")
        
        result = mt5.order_send(request_data)
        if result.retcode != mt5.TRADE_RETCODE_DONE:
            error_msg = f"Failed to modify SL/TP: {result.comment}"
            logger.error(f"MT5 Error - Retcode: {result.retcode}, Comment: {result.comment}")
            return jsonify({"error": error_msg}), 400
        
        logger.info(f"SL/TP modified successfully for position {position}")
        return jsonify({"message": "SL/TP modified successfully", "result": result._asdict()})
    
    except Exception as e:
        logger.error(f"Error in modify_sl_tp: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@position_bp.route('/get_positions', methods=['GET'])
@swag_from({
    'tags': ['Position'],
    'parameters': [
        {
            'name': 'magic',
            'in': 'query',
            'type': 'integer',
            'required': False,
            'description': 'Magic number to filter positions.'
        }
    ],
    'responses': {
        200: {
            'description': 'Positions retrieved successfully.',
            'schema': {
                'type': 'object',
                'properties': {
                    'positions': {
                        'type': 'array',
                        'items': {
                            'type': 'object',
                            'properties': {
                                'ticket': {'type': 'integer'},
                                'time': {'type': 'string', 'format': 'date-time'},
                                'type': {'type': 'integer'},
                                'magic': {'type': 'integer'},
                                'symbol': {'type': 'string'},
                                'volume': {'type': 'number'},
                                'price_open': {'type': 'number'},
                                'sl': {'type': 'number'},
                                'tp': {'type': 'number'},
                                'price_current': {'type': 'number'},
                                'swap': {'type': 'number'},
                                'profit': {'type': 'number'},
                                'comment': {'type': 'string'},
                                'external_id': {'type': 'string'}
                            }
                        }
                    }
                }
            }
        },
        400: {
            'description': 'Bad request or failed to retrieve positions.'
        },
        500: {
            'description': 'Internal server error.'
        }
    }
})
def get_positions_endpoint():
    """
    Get Open Positions
    ---
    description: Retrieve all open trading positions, optionally filtered by magic number.
    """
    try:
        magic = request.args.get('magic', type=int)

        positions_df = get_positions(magic)

        if positions_df is None:
            return jsonify({"error": "Failed to retrieve positions"}), 500
            
        if positions_df.empty:
            return jsonify({"positions": []}), 200
            
        return jsonify(positions_df.to_dict(orient='records')), 200
    
    except Exception as e:
        logger.error(f"Error in get_positions: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

@position_bp.route('/positions_total', methods=['GET'])
@swag_from({
    'tags': ['Position'],
    'responses': {
        200: {
            'description': 'Total number of open positions retrieved successfully.',
            'schema': {
                'type': 'object',
                'properties': {
                    'total': {'type': 'integer'}
                }
            }
        },
        400: {
            'description': 'Failed to get positions total.'
        },
        500: {
            'description': 'Internal server error.'
        }
    }
})
def positions_total_endpoint():
    """
    Get Total Open Positions
    ---
    description: Retrieve the total number of open trading positions.
    """
    try:
        total = mt5.positions_total()
        if total is None:
            return jsonify({"error": "Failed to get positions total"}), 400
        
        return jsonify({"total": total})
    
    except Exception as e:
        logger.error(f"Error in positions_total: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500