#!/usr/bin/env python3
"""
Script de diagnóstico para el endpoint /modify_sl_tp
Analiza las causas del error "Invalid stops" en MetaTrader 5
"""

import requests
import json
import logging
from datetime import datetime

# Configurar logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# URL base de la API Flask
BASE_URL = "http://localhost:5001"

def test_endpoint_health():
    """Verificar que la API esté funcionando"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            logger.info("✅ API Flask está funcionando correctamente")
            return True
        else:
            logger.error(f"❌ API Flask no responde correctamente: {response.status_code}")
            return False
    except Exception as e:
        logger.error(f"❌ Error conectando con la API: {e}")
        return False

def get_positions():
    """Obtener posiciones abiertas"""
    try:
        response = requests.get(f"{BASE_URL}/get_positions")
        if response.status_code == 200:
            data = response.json()
            # El endpoint devuelve directamente un array de posiciones, no un objeto con 'positions'
            if isinstance(data, list):
                positions = data
            else:
                positions = data.get('positions', [])
            logger.info(f"📊 Posiciones encontradas: {len(positions)}")
            return positions
        else:
            logger.error(f"❌ Error obteniendo posiciones: {response.status_code}")
            return []
    except Exception as e:
        logger.error(f"❌ Error obteniendo posiciones: {e}")
        return []

def get_symbol_info(symbol):
    """Obtener información detallada del símbolo"""
    try:
        response = requests.get(f"{BASE_URL}/symbol_info/{symbol}")
        if response.status_code == 200:
            data = response.json()
            logger.info(f"📈 Información del símbolo {symbol}:")
            logger.info(f"   - Digits: {data.get('digits', 'N/A')}")
            logger.info(f"   - Point: {data.get('point', 'N/A')}")
            logger.info(f"   - Trade stops level: {data.get('trade_stops_level', 'N/A')}")
            logger.info(f"   - Trade freeze level: {data.get('trade_freeze_level', 'N/A')}")
            logger.info(f"   - Trade mode: {data.get('trade_mode', 'N/A')}")
            return data
        else:
            logger.error(f"❌ Error obteniendo info del símbolo {symbol}: {response.status_code}")
            return None
    except Exception as e:
        logger.error(f"❌ Error obteniendo info del símbolo {symbol}: {e}")
        return None

def get_current_price(symbol):
    """Obtener precio actual del símbolo"""
    try:
        response = requests.get(f"{BASE_URL}/symbol_info_tick/{symbol}")
        if response.status_code == 200:
            data = response.json()
            logger.info(f"💰 Precio actual de {symbol}:")
            logger.info(f"   - Bid: {data.get('bid', 'N/A')}")
            logger.info(f"   - Ask: {data.get('ask', 'N/A')}")
            return data
        else:
            logger.error(f"❌ Error obteniendo precio de {symbol}: {response.status_code}")
            return None
    except Exception as e:
        logger.error(f"❌ Error obteniendo precio de {symbol}: {e}")
        return None

def calculate_valid_stops(symbol_info, current_price, position_type):
    """Calcular stops válidos basados en las reglas del broker"""
    if not symbol_info or not current_price:
        return None, None
    
    digits = symbol_info.get('digits', 5)
    point = symbol_info.get('point', 0.00001)
    stops_level = symbol_info.get('trade_stops_level', 0)
    
    # Calcular distancia mínima en puntos
    min_distance_points = stops_level
    min_distance_price = min_distance_points * point
    
    bid = current_price.get('bid', 0)
    ask = current_price.get('ask', 0)
    
    if position_type == 'BUY':
        # Para posición BUY, SL debe estar por debajo del precio de entrada
        # TP debe estar por encima del precio de entrada
        entry_price = ask
        min_sl = entry_price - min_distance_price
        min_tp = entry_price + min_distance_price
    else:  # SELL
        # Para posición SELL, SL debe estar por encima del precio de entrada
        # TP debe estar por debajo del precio de entrada
        entry_price = bid
        min_sl = entry_price + min_distance_price
        min_tp = entry_price - min_distance_price
    
    # Redondear a los dígitos correctos
    min_sl = round(min_sl, digits)
    min_tp = round(min_tp, digits)
    
    logger.info(f"🎯 Stops válidos calculados:")
    logger.info(f"   - Precio entrada: {entry_price}")
    logger.info(f"   - SL mínimo: {min_sl}")
    logger.info(f"   - TP mínimo: {min_tp}")
    logger.info(f"   - Distancia mínima: {min_distance_price} ({min_distance_points} puntos)")
    
    return min_sl, min_tp

def test_modify_sl_tp(position_id, sl=None, tp=None):
    """Probar el endpoint modify_sl_tp con diferentes valores"""
    try:
        request_data = {
            "position": position_id
        }
        
        if sl is not None:
            request_data["sl"] = sl
        if tp is not None:
            request_data["tp"] = tp
        
        logger.info(f"🧪 Probando modify_sl_tp con:")
        logger.info(f"   - Position: {position_id}")
        logger.info(f"   - SL: {sl}")
        logger.info(f"   - TP: {tp}")
        
        response = requests.post(f"{BASE_URL}/modify_sl_tp", json=request_data)
        
        logger.info(f"📤 Respuesta del servidor:")
        logger.info(f"   - Status: {response.status_code}")
        logger.info(f"   - Response: {response.text}")
        
        if response.status_code == 200:
            logger.info("✅ modify_sl_tp exitoso")
            return True
        else:
            logger.error("❌ modify_sl_tp falló")
            return False
            
    except Exception as e:
        logger.error(f"❌ Error en test_modify_sl_tp: {e}")
        return False

def main():
    """Función principal de diagnóstico"""
    logger.info("🔍 INICIANDO DIAGNÓSTICO DEL ENDPOINT /modify_sl_tp")
    logger.info("=" * 60)
    
    # 1. Verificar salud de la API
    if not test_endpoint_health():
        logger.error("❌ La API no está funcionando. Abortando diagnóstico.")
        return
    
    # 2. Obtener posiciones abiertas
    positions = get_positions()
    if not positions:
        logger.warning("⚠️ No hay posiciones abiertas para probar")
        logger.info("💡 Para probar el endpoint, necesitas tener al menos una posición abierta")
        return
    
    # 3. Analizar cada posición
    for position in positions:
        logger.info(f"\n📋 ANALIZANDO POSICIÓN: {position.get('ticket', 'N/A')}")
        logger.info("-" * 40)
        
        symbol = position.get('symbol', '')
        position_type = 'BUY' if position.get('type', 0) == 0 else 'SELL'
        current_sl = position.get('sl', 0)
        current_tp = position.get('tp', 0)
        price_open = position.get('price_open', 0)
        
        logger.info(f"   - Símbolo: {symbol}")
        logger.info(f"   - Tipo: {position_type}")
        logger.info(f"   - Precio entrada: {price_open}")
        logger.info(f"   - SL actual: {current_sl}")
        logger.info(f"   - TP actual: {current_tp}")
        
        # 4. Obtener información del símbolo
        symbol_info = get_symbol_info(symbol)
        if not symbol_info:
            logger.error(f"❌ No se pudo obtener información del símbolo {symbol}")
            continue
        
        # 5. Obtener precio actual
        current_price = get_current_price(symbol)
        if not current_price:
            logger.error(f"❌ No se pudo obtener precio actual de {symbol}")
            continue
        
        # 6. Calcular stops válidos
        valid_sl, valid_tp = calculate_valid_stops(symbol_info, current_price, position_type)
        if valid_sl is None or valid_tp is None:
            logger.error(f"❌ No se pudieron calcular stops válidos para {symbol}")
            continue
        
        # 7. Probar diferentes escenarios
        logger.info(f"\n🧪 PROBANDO ESCENARIOS PARA POSICIÓN {position.get('ticket')}")
        
        # Escenario 1: Solo modificar SL con valor válido
        logger.info("\n📝 Escenario 1: Solo SL válido")
        test_modify_sl_tp(position.get('ticket'), sl=valid_sl)
        
        # Escenario 2: Solo modificar TP con valor válido
        logger.info("\n📝 Escenario 2: Solo TP válido")
        test_modify_sl_tp(position.get('ticket'), tp=valid_tp)
        
        # Escenario 3: Modificar ambos con valores válidos
        logger.info("\n📝 Escenario 3: SL y TP válidos")
        test_modify_sl_tp(position.get('ticket'), sl=valid_sl, tp=valid_tp)
        
        # Escenario 4: Probar con valores inválidos (muy cerca del precio)
        logger.info("\n📝 Escenario 4: SL inválido (muy cerca del precio)")
        invalid_sl = price_open + (0.0001 if position_type == 'SELL' else -0.0001)
        test_modify_sl_tp(position.get('ticket'), sl=invalid_sl)
        
        # Escenario 5: Probar con valores None (eliminar stops)
        logger.info("\n📝 Escenario 5: Eliminar SL (None)")
        test_modify_sl_tp(position.get('ticket'), sl=None)
        
        logger.info("\n" + "=" * 60)
    
    logger.info("🏁 DIAGNÓSTICO COMPLETADO")
    logger.info("\n💡 RECOMENDACIONES:")
    logger.info("1. Verifica que los valores de SL/TP estén a la distancia mínima requerida")
    logger.info("2. Asegúrate de que los valores tengan la precisión correcta (digits)")
    logger.info("3. Para eliminar stops, envía None en lugar de 0")
    logger.info("4. Verifica que la posición esté abierta y sea modificable")

if __name__ == "__main__":
    main()
