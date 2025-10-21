#!/usr/bin/env python3
"""
Script de prueba mejorado para el endpoint /modify_sl_tp
Usa valores más apropiados para BTCUSD con stops_level de 20,000 puntos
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

def get_positions():
    """Obtener posiciones abiertas"""
    try:
        response = requests.get(f"{BASE_URL}/get_positions")
        if response.status_code == 200:
            data = response.json()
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

def main():
    """Función principal de prueba"""
    logger.info("🔍 PROBANDO ENDPOINT /modify_sl_tp MEJORADO")
    logger.info("=" * 60)
    
    # Obtener posiciones
    positions = get_positions()
    if not positions:
        logger.warning("⚠️ No hay posiciones abiertas para probar")
        return
    
    # Usar la primera posición
    position = positions[0]
    position_id = position.get('ticket')
    symbol = position.get('symbol', '')
    position_type = 'BUY' if position.get('type', 0) == 0 else 'SELL'
    price_open = position.get('price_open', 0)
    
    logger.info(f"📋 Probando con posición:")
    logger.info(f"   - ID: {position_id}")
    logger.info(f"   - Símbolo: {symbol}")
    logger.info(f"   - Tipo: {position_type}")
    logger.info(f"   - Precio entrada: {price_open}")
    
    # Para BTCUSD con stops_level de 20,000 puntos (20.0 USD)
    # Necesitamos valores que estén al menos 20 USD de distancia
    
    if position_type == 'BUY':
        # Para BUY: SL por debajo, TP por encima
        # Usar valores más conservadores con mayor distancia
        valid_sl = price_open - 50.0  # 50 USD por debajo del precio de entrada
        valid_tp = price_open + 100.0  # 100 USD por encima del precio de entrada
    else:  # SELL
        # Para SELL: SL por encima, TP por debajo
        valid_sl = price_open + 50.0  # 50 USD por encima del precio de entrada
        valid_tp = price_open - 100.0  # 100 USD por debajo del precio de entrada
    
    logger.info(f"\n🧪 PROBANDO ESCENARIOS MEJORADOS")
    logger.info("-" * 40)
    
    # Escenario 1: Solo SL válido (distancia suficiente)
    logger.info("\n📝 Escenario 1: Solo SL válido (distancia 50 USD)")
    test_modify_sl_tp(position_id, sl=valid_sl)
    
    # Escenario 2: Solo TP válido (distancia suficiente)
    logger.info("\n📝 Escenario 2: Solo TP válido (distancia 100 USD)")
    test_modify_sl_tp(position_id, tp=valid_tp)
    
    # Escenario 3: Ambos válidos
    logger.info("\n📝 Escenario 3: SL y TP válidos")
    test_modify_sl_tp(position_id, sl=valid_sl, tp=valid_tp)
    
    # Escenario 4: Eliminar SL (usar 0.0)
    logger.info("\n📝 Escenario 4: Eliminar SL (0.0)")
    test_modify_sl_tp(position_id, sl=0.0)
    
    # Escenario 5: Eliminar TP (usar 0.0)
    logger.info("\n📝 Escenario 5: Eliminar TP (0.0)")
    test_modify_sl_tp(position_id, tp=0.0)
    
    # Escenario 6: Eliminar ambos
    logger.info("\n📝 Escenario 6: Eliminar SL y TP (ambos 0.0)")
    test_modify_sl_tp(position_id, sl=0.0, tp=0.0)
    
    # Escenario 7: Probar con valores muy cercanos (debería fallar)
    logger.info("\n📝 Escenario 7: SL muy cercano (debería fallar)")
    invalid_sl = price_open + (1.0 if position_type == 'SELL' else -1.0)
    test_modify_sl_tp(position_id, sl=invalid_sl)
    
    logger.info("\n" + "=" * 60)
    logger.info("🏁 PRUEBAS COMPLETADAS")
    logger.info("\n💡 NOTAS:")
    logger.info("- Para BTCUSD, stops_level = 20,000 puntos = 20.0 USD")
    logger.info("- Los valores deben estar al menos 20 USD de distancia del precio actual")
    logger.info("- Usar 0.0 para eliminar stops")
    logger.info("- Los valores se redondean automáticamente a 3 decimales")

if __name__ == "__main__":
    main()



