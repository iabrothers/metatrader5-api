#!/usr/bin/env python3
"""
Script de prueba para verificar que la Flask API MT5 funciona con datos reales
"""

import requests
import json
import time
from datetime import datetime

# Configuración
BASE_URL = "http://localhost:5001"  # Puerto por defecto de la API
TEST_SYMBOL = "EURUSD"

def test_endpoint(endpoint, description):
    """Prueba un endpoint específico"""
    print(f"\n🔍 Probando: {description}")
    print(f"URL: {BASE_URL}{endpoint}")
    
    try:
        response = requests.get(f"{BASE_URL}{endpoint}", timeout=10)
        print(f"Status: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Éxito: {json.dumps(data, indent=2)[:200]}...")
            return True
        else:
            print(f"❌ Error: {response.text}")
            return False
            
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar a la API. ¿Está corriendo?")
        return False
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return False

def main():
    """Función principal de pruebas"""
    print("🚀 Iniciando pruebas de la API MT5 con datos reales")
    print("=" * 60)
    
    # Lista de endpoints a probar
    tests = [
        ("/health", "Health Check - Verificar conexión MT5"),
        ("/symbols", "Lista de símbolos disponibles"),
        ("/timeframes", "Lista de temporalidades disponibles"),
        ("/account", "Información de cuenta"),
        (f"/symbol_info_tick/{TEST_SYMBOL}", f"Precio actual de {TEST_SYMBOL}"),
        (f"/history/{TEST_SYMBOL}?timeframe=H1&count=5", f"Historial de {TEST_SYMBOL} (5 velas H1)"),
        (f"/fetch_data_pos?symbol={TEST_SYMBOL}&timeframe=M1&num_bars=10", f"Datos de posición {TEST_SYMBOL}"),
    ]
    
    results = []
    
    for endpoint, description in tests:
        success = test_endpoint(endpoint, description)
        results.append((endpoint, success))
        time.sleep(1)  # Pausa entre requests
    
    # Resumen de resultados
    print("\n" + "=" * 60)
    print("📊 RESUMEN DE PRUEBAS")
    print("=" * 60)
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    
    for endpoint, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {endpoint}")
    
    print(f"\nResultado: {passed}/{total} pruebas pasaron")
    
    if passed == total:
        print("🎉 ¡Todas las pruebas pasaron! La API está funcionando con datos reales.")
    else:
        print("⚠️  Algunas pruebas fallaron. Revisa los errores arriba.")
    
    print(f"\nTiempo de prueba: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main()


