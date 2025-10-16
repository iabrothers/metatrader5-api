#!/usr/bin/env python3
"""
Script para abrir puerto 5001 automáticamente usando UPnP
"""

import miniupnpc
import time

def abrir_puerto_upnp():
    """Abre el puerto 5001 usando UPnP"""
    print("🔧 Configurando UPnP para abrir puerto 5001...")
    
    try:
        # Crear objeto UPnP
        upnp = miniupnpc.UPnP()
        
        # Descubrir dispositivos UPnP
        print("📡 Buscando dispositivos UPnP...")
        upnp.discoverdelay = 200
        devices = upnp.discover()
        print(f"✅ Encontrados {devices} dispositivos UPnP")
        
        # Seleccionar el primer dispositivo
        upnp.selectigd()
        
        # Obtener información del router
        external_ip = upnp.externalipaddress()
        print(f"🌐 IP Externa: {external_ip}")
        
        # Verificar si el puerto ya está abierto
        port_mappings = upnp.getportmappings()
        puerto_abierto = False
        
        for mapping in port_mappings:
            if mapping[0] == 5001:
                print("✅ Puerto 5001 ya está abierto")
                puerto_abierto = True
                break
        
        if not puerto_abierto:
            # Abrir el puerto
            print("🔓 Abriendo puerto 5001...")
            result = upnp.addportmapping(
                5001,           # Puerto externo
                'TCP',          # Protocolo
                '192.168.1.45', # IP interna
                5001,           # Puerto interno
                'MT5 API',      # Descripción
                ''              # Host remoto (vacío = cualquier host)
            )
            
            if result:
                print("✅ Puerto 5001 abierto exitosamente")
                print(f"🌐 Tu API será accesible en: http://{external_ip}:5001")
                print(f"🌐 O usando tu dominio: http://api.iabrothers.co:5001")
            else:
                print("❌ Error al abrir el puerto")
                return False
        else:
            print(f"🌐 Tu API ya es accesible en: http://{external_ip}:5001")
            print(f"🌐 O usando tu dominio: http://api.iabrothers.co:5001")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        print("💡 Esto puede significar que:")
        print("   - Tu router no soporta UPnP")
        print("   - UPnP está deshabilitado")
        print("   - Necesitas configurar el router manualmente")
        return False

def verificar_puerto():
    """Verifica si el puerto está abierto"""
    print("\n🔍 Verificando si el puerto está abierto...")
    
    try:
        upnp = miniupnpc.UPnP()
        upnp.discoverdelay = 200
        devices = upnp.discover()
        upnp.selectigd()
        
        port_mappings = upnp.getportmappings()
        
        for mapping in port_mappings:
            if mapping[0] == 5001:
                print("✅ Puerto 5001 está abierto y mapeado")
                print(f"   IP Interna: {mapping[2]}")
                print(f"   Puerto Interno: {mapping[1]}")
                print(f"   Protocolo: {mapping[3]}")
                return True
        
        print("❌ Puerto 5001 no está abierto")
        return False
        
    except Exception as e:
        print(f"❌ Error al verificar: {str(e)}")
        return False

if __name__ == "__main__":
    print("🚀 Configurador UPnP para API MT5")
    print("=" * 40)
    
    # Verificar estado actual
    if verificar_puerto():
        print("\n🎉 ¡El puerto ya está configurado!")
    else:
        print("\n🔧 Configurando puerto...")
        if abrir_puerto_upnp():
            print("\n🎉 ¡Configuración completada!")
        else:
            print("\n⚠️  No se pudo configurar automáticamente")
            print("💡 Necesitarás configurar el router manualmente")
    
    print("\n📋 Próximos pasos:")
    print("1. Verificar que la API esté corriendo")
    print("2. Probar acceso externo")
    print("3. Configurar n8n con las nuevas URLs")
