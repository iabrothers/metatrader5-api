#!/usr/bin/env python3
"""
Script simple para probar diferentes enfoques del endpoint modify_sl_tp
"""

import requests
import json

BASE_URL = "http://localhost:5001"

def test_simple():
    """Probar con el enfoque más simple posible"""
    
    # Obtener posición
    response = requests.get(f"{BASE_URL}/get_positions")
    if response.status_code != 200:
        print("❌ Error obteniendo posiciones")
        return
    
    positions = response.json()
    if not positions:
        print("❌ No hay posiciones")
        return
    
    position_id = positions[0]['ticket']
    print(f"📋 Usando posición: {position_id}")
    
    # Probar diferentes enfoques
    test_cases = [
        {
            "name": "Solo SL con valor válido",
            "data": {"position": position_id, "sl": 108500.0}
        },
        {
            "name": "Solo TP con valor válido", 
            "data": {"position": position_id, "tp": 108800.0}
        },
        {
            "name": "SL y TP válidos",
            "data": {"position": position_id, "sl": 108500.0, "tp": 108800.0}
        },
        {
            "name": "Eliminar SL (0.0)",
            "data": {"position": position_id, "sl": 0.0}
        },
        {
            "name": "Eliminar TP (0.0)",
            "data": {"position": position_id, "tp": 0.0}
        },
        {
            "name": "Eliminar ambos (0.0)",
            "data": {"position": position_id, "sl": 0.0, "tp": 0.0}
        }
    ]
    
    for test_case in test_cases:
        print(f"\n🧪 {test_case['name']}")
        print(f"   Datos: {test_case['data']}")
        
        response = requests.post(f"{BASE_URL}/modify_sl_tp", json=test_case['data'])
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.text}")
        
        if response.status_code == 200:
            print("   ✅ ÉXITO")
        else:
            print("   ❌ FALLO")

if __name__ == "__main__":
    test_simple()



