from flask import Blueprint, jsonify
import MetaTrader5 as mt5
from flasgger import swag_from
import logging

symbol_bp = Blueprint('symbol', __name__)
logger = logging.getLogger(__name__)

@symbol_bp.route('/symbol_info_tick/<symbol>', methods=['GET'])
@swag_from({
    'tags': ['Symbol'],
    'parameters': [
        {
            'name': 'symbol',
            'in': 'path',
            'type': 'string',
            'required': True,
            'description': 'Symbol name to retrieve tick information.'
        }
    ],
    'responses': {
        200: {
            'description': 'Tick information retrieved successfully.',
            'schema': {
                'type': 'object',
                'properties': {
                    'bid': {'type': 'number'},
                    'ask': {'type': 'number'},
                    'last': {'type': 'number'},
                    'volume': {'type': 'integer'},
                    'time': {'type': 'integer'}
                }
            }
        },
        404: {
            'description': 'Failed to get symbol tick info.'
        }
    }
})
def get_symbol_info_tick_endpoint(symbol):
    """
    Get Symbol Tick Information
    ---
    description: Retrieve the latest tick information for a given symbol.
    """
    tick = mt5.symbol_info_tick(symbol)
    if tick is None:
        return jsonify({"error": "Failed to get symbol tick info"}), 404
    
    tick_dict = tick._asdict()
    return jsonify(tick_dict)

@symbol_bp.route('/symbol_info/<symbol>', methods=['GET'])
@swag_from({
    'tags': ['Symbol'],
    'parameters': [
        {
            'name': 'symbol',
            'in': 'path',
            'type': 'string',
            'required': True,
            'description': 'Symbol name to retrieve information.'
        }
    ],
    'responses': {
        200: {
            'description': 'Symbol information retrieved successfully.',
            'schema': {
                'type': 'object',
                'properties': {
                    'name': {'type': 'string'},
                    'path': {'type': 'string'},
                    'description': {'type': 'string'},
                    'volume_min': {'type': 'number'},
                    'volume_max': {'type': 'number'},
                    'volume_step': {'type': 'number'},
                    'price_digits': {'type': 'integer'},
                    'spread': {'type': 'number'},
                    'points': {'type': 'integer'},
                    'trade_mode': {'type': 'integer'},
                    # Add other relevant fields as needed
                }
            }
        },
        404: {
            'description': 'Failed to get symbol info.'
        }
    }
})
def get_symbol_info(symbol):
    """
    Get Symbol Information
    ---
    description: Retrieve detailed information for a given symbol.
    """
    symbol_info = mt5.symbol_info(symbol)
    if symbol_info is None:
        return jsonify({"error": "Failed to get symbol info"}), 404
    
    symbol_info_dict = symbol_info._asdict()
    return jsonify(symbol_info_dict)

@symbol_bp.route('/symbols', methods=['GET'])
@swag_from({
    'tags': ['Symbol'],
    'responses': {
        200: {
            'description': 'List of available symbols',
            'schema': {
                'type': 'object',
                'properties': {
                    'symbols': {'type': 'array'},
                    'count': {'type': 'integer'}
                }
            }
        }
    }
})
def get_all_symbols():
    """Get All Available Symbols"""
    symbols = mt5.symbols_get()
    if symbols is None:
        return jsonify({"error": "Failed to get symbols"}), 404
    
    symbol_list = [{"name": s.name, "description": s.description} for s in symbols]
    return jsonify({"symbols": symbol_list, "count": len(symbol_list)})

@symbol_bp.route('/timeframes', methods=['GET'])
@swag_from({
    'tags': ['Symbol'],
    'responses': {
        200: {
            'description': 'List of available timeframes'
        }
    }
})
def get_timeframes():
    """Get All Available Timeframes"""
    timeframes = [
        {"code": "M1", "name": "1 Minute", "minutes": 1},
        {"code": "M5", "name": "5 Minutes", "minutes": 5},
        {"code": "M15", "name": "15 Minutes", "minutes": 15},
        {"code": "M30", "name": "30 Minutes", "minutes": 30},
        {"code": "H1", "name": "1 Hour", "minutes": 60},
        {"code": "H4", "name": "4 Hours", "minutes": 240},
        {"code": "D1", "name": "1 Day", "minutes": 1440},
        {"code": "W1", "name": "1 Week", "minutes": 10080},
        {"code": "MN1", "name": "1 Month", "minutes": 43200}
    ]
    return jsonify({"timeframes": timeframes, "count": len(timeframes)})

@symbol_bp.route('/account', methods=['GET'])
@swag_from({
    'tags': ['Account'],
    'responses': {
        200: {
            'description': 'Account information retrieved successfully'
        }
    }
})
def get_account_info():
    """Get Account Information"""
    account_info = mt5.account_info()
    if account_info is None:
        return jsonify({"error": "Failed to get account info"}), 404
    
    return jsonify({"account": account_info._asdict()})