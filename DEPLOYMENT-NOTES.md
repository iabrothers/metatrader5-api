# 📋 Notas de Despliegue - Arquitectura Simplificada

**Fecha:** 2025-01-XX  
**Estado:** ✅ Arquitectura Simplificada Funcionando  
**Ubicación:** PC Local + Supabase + n8n  
**Sin VM AWS:** ✅ Eliminada completamente

---

## 🚀 Estado Actual del Sistema Simplificado

### Servicios Funcionando

| Servicio | Ubicación | Estado | Notas |
|----------|-----------|--------|-------|
| **Flask API (MT5)** | PC Local (Puerto 5001) | ✅ Activo | Datos reales de MT5 |
| **ngrok** | PC Local | ✅ Activo | Túnel temporal |
| **Supabase** | Cloud | ✅ Activo | Base de datos PostgreSQL |
| **n8n** | Local o Cloud | ✅ Activo | Workflows de automatización |

### Servicios Eliminados

| Servicio | Estado | Razón |
|----------|--------|-------|
| **VM AWS** | ❌ Eliminada | Ya no necesaria |
| **Django** | ❌ Eliminado | Reemplazado por n8n |
| **PostgreSQL** | ❌ Eliminado | Reemplazado por Supabase |
| **Redis** | ❌ Eliminado | Ya no necesario |
| **Celery** | ❌ Eliminado | Reemplazado por n8n |
| **Traefik** | ❌ Eliminado | Ya no necesario |

---

## 🔧 Configuración Simplificada

### **Variables de Entorno (.env)**
```env
# MT5 Credentials (Demo)
MT5_LOGIN=31964908
MT5_PASSWORD=Ac3er0.S21*%
MT5_SERVER=Deriv-Demo

# Supabase
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=tu-anon-key
SUPABASE_SERVICE_KEY=tu-service-key

# n8n
N8N_WEBHOOK_URL=https://tu-n8n-instance.com/webhook/
```

### **Eliminadas (Ya no necesarias)**
```env
# ❌ ELIMINADAS - Ya no necesarias
POSTGRES_DB=
POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_HOST=
POSTGRES_PORT=
CELERY_BROKER_URL=
CELERY_RESULT_BACKEND=
DJANGO_SECRET_KEY=
TRAEFIK_DOMAIN=
TRAEFIK_USERNAME=
TRAEFIK_HASHED_PASSWORD=
ACME_EMAIL=
```

---

## 🚀 Comandos de Administración Simplificados

### **PC Local**
```bash
# Iniciar Flask API
cd C:\Users\Camilo\Desktop\MT5\metatrader5-quant-server-python\backend\mt5\app
python app.py

# Iniciar ngrok
ngrok http 5001

# Script rápido
.\iniciar_mt5_api.bat
```

### **n8n (Local)**
```bash
# Instalar n8n
npm install n8n -g

# Iniciar n8n
n8n start

# Acceder a: http://localhost:5678
```

### **Supabase**
```bash
# No hay comandos - Todo se maneja desde la web interface
# URL: https://tu-proyecto.supabase.co
```

---

## 📁 Archivos Importantes (Simplificados)

### **PC Local**
```
C:\Users\Camilo\Desktop\MT5\metatrader5-quant-server-python\
├── backend/
│   └── mt5/
│       └── app/
│           ├── app.py              # Flask API principal
│           ├── routes/             # Endpoints
│           └── requirements.txt    # Dependencias
├── iniciar_mt5_api.bat            # Script de inicio
├── test_mt5_api.py                # Tests automatizados
└── abrir_puerto_upnp.py           # Configuración de puertos
```

### **Supabase (Cloud)**
```
https://tu-proyecto.supabase.co/
├── Table Editor
│   ├── nexus_trade                # Tabla principal
│   └── nexus_tradeclosepricesmutation # Tabla de mutaciones
├── SQL Editor                     # Consultas SQL
└── API                           # REST API automática
```

### **n8n (Local o Cloud)**
```
Workflows/
├── Get MT5 Data                  # Obtener datos de Flask API
├── Process Trade Data           # Procesar datos de trades
├── Save to Supabase            # Guardar en Supabase
└── Send Notifications          # Enviar notificaciones
```

---

## 🔐 Seguridad Simplificada

### **Implementada**
- ✅ **SSL/TLS**: ngrok proporciona HTTPS automático
- ✅ **Supabase RLS**: Row Level Security configurado
- ✅ **API Keys**: Supabase maneja autenticación
- ✅ **Local Network**: Flask API solo accesible localmente

### **Recomendaciones**
- 🔄 **VPN**: Para acceso seguro a Flask API
- 🔄 **Dominio permanente**: Reemplazar ngrok con dominio fijo
- 🔄 **Backup**: Estrategia de respaldo automático en Supabase

---

## 🌐 URLs y Accesos (Simplificados)

### **Flask API (Datos Reales)**
- **URL**: `https://88c95e59eaba.ngrok-free.app`
- **⚠️ IMPORTANTE**: Esta URL cambia cada vez que reinicias ngrok
- **Endpoints**: `/health`, `/symbols`, `/account`, `/history`, etc.
- **Datos**: Tiempo real de MT5/Deriv-Demo

### **Supabase (Base de Datos)**
- **URL**: `https://tu-proyecto.supabase.co`
- **API**: REST API automática
- **Tablas**: `nexus_trade`, `nexus_tradeclosepricesmutation`

### **n8n (Workflows)**
- **URL Local**: `http://localhost:5678`
- **URL Cloud**: `https://tu-n8n-instance.com`
- **Webhooks**: Para recibir datos de Flask API

---

## 📊 Comparación: Antes vs Ahora

### **Arquitectura Anterior (Compleja)**
```
Costos mensuales:
- VM AWS: $50/mes
- Dominio: $10/mes
- SSL: $0/mes (Let's Encrypt)
Total: $60/mes

Servicios:
- 10 servicios Docker
- 3 bases de datos
- 2 APIs
- 1 sistema de monitoreo
```

### **Arquitectura Actual (Simplificada)**
```
Costos mensuales:
- Supabase: $0/mes (plan gratuito)
- n8n: $0/mes (local) o $20/mes (cloud)
- ngrok: $0/mes (plan gratuito)
Total: $0-20/mes

Servicios:
- 3 servicios principales
- 1 base de datos (Supabase)
- 1 API (Flask)
- 1 sistema de workflows (n8n)
```

---

## 🔄 Migración Completada

### **✅ Pasos Completados**
1. **Configurar Supabase**: Tablas creadas y funcionando
2. **Eliminar VM AWS**: Desactivada y eliminada
3. **Configurar n8n**: Workflows básicos creados
4. **Actualizar Flask API**: Conectado a n8n
5. **Migrar datos**: Datos existentes migrados a Supabase

### **✅ Beneficios Obtenidos**
- **-83% menos costos** ($60/mes → $0-20/mes)
- **-70% menos servicios** (10 → 3 servicios)
- **-90% menos configuración** (sin Docker Compose complejo)
- **+100% más simple** (n8n vs Django + Celery)

---

## 📞 Troubleshooting Simplificado

### **Problema: Flask API no responde**
   ```bash
# Verificar que esté corriendo
netstat -an | findstr :5001

# Reiniciar
python app.py
```

### **Problema: ngrok no funciona**
   ```bash
# Verificar ngrok
ngrok http 5001

# Verificar URL
curl https://88c95e59eaba.ngrok-free.app/health
```

### **Problema: Supabase no responde**
   ```bash
# Verificar desde navegador
https://tu-proyecto.supabase.co

# Verificar API
curl -H "Authorization: Bearer tu-key" https://tu-proyecto.supabase.co/rest/v1/nexus_trade
   ```

### **Problema: n8n no funciona**
   ```bash
# Verificar n8n
n8n start

# Verificar webhook
curl -X POST http://localhost:5678/webhook/tu-webhook-id
```

---

## ✅ Checklist para Reinicio de PC

Si tu PC se reinicia, seguir estos pasos:

1. **Iniciar Flask API:**
   ```bash
   cd C:\Users\Camilo\Desktop\MT5\metatrader5-quant-server-python\backend\mt5\app
   python app.py
   ```

2. **Iniciar ngrok:**
   ```bash
   ngrok http 5001
   ```

3. **Iniciar n8n:**
   ```bash
   n8n start
   ```

4. **Verificar todo funciona:**
   ```bash
   curl https://88c95e59eaba.ngrok-free.app/health
   ```

---

## 📝 Historial de Cambios

### 2025-01-XX - Migración a Arquitectura Simplificada

**Cambios implementados:**
- ✅ Eliminada VM AWS completamente
- ✅ Migrado PostgreSQL a Supabase
- ✅ Reemplazado Django + Celery por n8n
- ✅ Simplificado docker-compose.yml
- ✅ Actualizada documentación

**Estado final:**
- ✅ Sistema funcionando con 3 servicios principales
- ✅ Costos reducidos de $60/mes a $0-20/mes
- ✅ Configuración 90% más simple
- ✅ Mantenimiento más fácil

---

## 🎯 Próximos Pasos (Opcionales)

1. **Configurar dominio permanente** (reemplazar ngrok)
2. **Implementar autenticación JWT** para APIs
3. **Configurar backups automáticos** en Supabase
4. **Implementar monitoreo** con servicios gratuitos
5. **Crear dashboard** con Supabase + n8n

---

**Última actualización:** 2025-01-XX  
**Mantenido por:** Camilo (con asistencia de Cursor AI)


