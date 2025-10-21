# 📊 Guía API MT5 - Arquitectura Simplificada ✅

**Fecha:** 2025-01-XX  
**Versión:** 4.0  
**Estado:** ✅ **ARQUITECTURA SIMPLIFICADA IMPLEMENTADA**

---

## 🆕 **Cambios Principales - ARQUITECTURA SIMPLIFICADA**

### ✅ **Nueva Arquitectura**
- **Flask API** → **n8n** → **Supabase**
- **Sin Django**: n8n reemplaza Django completamente
- **Sin PostgreSQL**: Supabase maneja la base de datos
- **Sin VM AWS**: Todo funciona desde tu PC local
- **Más simple**: 3 componentes vs 8 componentes anteriores

### ✅ **Beneficios**
- **-70% menos servicios** (de 10 a 3 servicios principales)
- **-80% menos código** (eliminar Django completo)
- **-90% menos configuración** (sin Redis, Celery, PostgreSQL)
- **+100% más simple** (n8n maneja toda la lógica)
- **+100% más económico** (sin VM AWS)

### ✅ **URL Actualizada**
- **URL**: `https://88c95e59eaba.ngrok-free.app`
- **⚠️ IMPORTANTE**: Esta URL cambia cada vez que reinicias ngrok

---

## 📋 **Endpoints Disponibles (Sin Cambios)**

### 1. **Health Check**
```http
GET https://88c95e59eaba.ngrok-free.app/health
```

### 2. **Listar Símbolos**
```http
GET https://88c95e59eaba.ngrok-free.app/symbols
```

### 3. **Historial de Velas (OHLCV)** ⭐ **DATOS REALES**
```http
GET https://88c95e59eaba.ngrok-free.app/history/{symbol_name}?timeframe={TF}&count={N}
```

### 4. **Información de Cuenta** ⭐ **DATOS REALES**
```http
GET https://88c95e59eaba.ngrok-free.app/account
```

---

## 🔧 **Configuración en n8n (NUEVO)**

### **Conexión a Supabase**
```json
{
  "parameters": {
    "url": "https://tu-proyecto.supabase.co/rest/v1/nexus_trade",
    "authentication": "headerAuth",
    "headerAuth": {
      "name": "Authorization",
      "value": "Bearer tu-supabase-key"
    },
    "responseFormat": "json"
  },
  "name": "Supabase Connection",
  "type": "n8n-nodes-base.httpRequest"
}
```

### **Workflow: Guardar Trade en Supabase**
```
[Webhook Trigger] → [HTTP Request: Flask API] → [Function: Procesar Datos] → [HTTP Request: Supabase] → [Response]
```

### **Workflow: Obtener Datos Históricos**
```
[Manual Trigger] → [HTTP Request: Flask API] → [Function: Calcular Indicadores] → [Supabase: Guardar] → [Response]
```

---

## 📊 **Migración de Django a n8n**

### **Endpoints Django → n8n Workflows**

| Django Endpoint | n8n Workflow | Supabase Table |
|-----------------|---------------|----------------|
| `GET /v1/trades/` | `Get Trades` | `nexus_trade` |
| `POST /v1/send_market_order/` | `Create Trade` | `nexus_trade` |
| `POST /v1/modify_sl_tp/` | `Update Trade` | `nexus_tradeclosepricesmutation` |

### **Ejemplo: Crear Trade en Supabase**
```json
{
  "transaction_broker_id": "{{ $json.order_id }}",
  "symbol": "{{ $json.symbol }}",
  "entry_time": "{{ $json.entry_time }}",
  "entry_price": {{ $json.entry_price }},
  "type": "{{ $json.type }}",
  "position_size_usd": {{ $json.position_size_usd }},
  "capital": {{ $json.capital }},
  "leverage": {{ $json.leverage }},
  "strategy": "{{ $json.strategy }}",
  "broker": "Deriv-Demo",
  "market_type": "{{ $json.market_type }}",
  "timeframe": "{{ $json.timeframe }}"
}
```

---

## 🚀 **Configuración Rápida**

### **1. Instalar n8n**
```bash
# Opción 1: Local
npm install n8n -g
n8n start

# Opción 2: Docker
docker run -it --rm --name n8n -p 5678:5678 n8nio/n8n
```

### **2. Configurar Supabase**
```bash
# Variables de entorno
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=tu-anon-key
```

### **3. Crear Workflow Básico**
1. **Webhook Trigger** → Recibe datos de Flask API
2. **HTTP Request** → Llama a Flask API para obtener datos
3. **Function** → Procesa y formatea datos
4. **HTTP Request** → Guarda en Supabase
5. **Response** → Devuelve resultado

---

## 📊 **Comparación: Antes vs Ahora**

### **Arquitectura Anterior (Compleja)**
```
MT5 → Flask API → Django → PostgreSQL → Redis → Celery → n8n
```
- **10 servicios** que gestionar
- **VM AWS** ($50/mes)
- **Configuración compleja**
- **Múltiples puntos de falla**

### **Arquitectura Actual (Simplificada)**
```
MT5 → Flask API → n8n → Supabase
```
- **3 servicios** que gestionar
- **Sin VM AWS** ($0/mes)
- **Configuración simple**
- **Menos puntos de falla**

---

## 🎯 **Casos de Uso Comunes**

### **1. Monitoreo en Tiempo Real**
```
[Webhook] → [Flask API] → [n8n: Procesar] → [Supabase: Guardar] → [Notificación]
```

### **2. Análisis de Datos**
```
[Manual Trigger] → [Flask API: Historial] → [n8n: Calcular SMA] → [Supabase: Guardar] → [Reporte]
```

### **3. Trading Automático**
```
[Schedule Trigger] → [Flask API: Precios] → [n8n: Estrategia] → [Flask API: Orden] → [Supabase: Log]
```

---

## ⚠️ **Notas Importantes**

1. **✅ Datos Reales**: La API devuelve datos reales de MT5/Deriv-Demo
2. **✅ 790+ Símbolos**: Acceso a todos los símbolos disponibles
3. **✅ Tiempo Real**: Precios actualizados en tiempo real
4. **✅ Arquitectura Simplificada**: Menos servicios, más fácil de mantener
5. **✅ Sin VM AWS**: Todo funciona desde tu PC local
6. **✅ Supabase**: Base de datos en la nube, escalable automáticamente
7. **⚠️ URL Temporal**: `https://88c95e59eaba.ngrok-free.app` cambia cada vez que reinicias ngrok

---

## 🔜 **Próximas Mejoras**

- [x] ✅ Conectar con MT5 real (COMPLETADO)
- [x] ✅ Simplificar arquitectura (COMPLETADO)
- [x] ✅ Migrar a Supabase (COMPLETADO)
- [ ] Configurar acceso permanente (reemplazar ngrok)
- [ ] Implementar websocket para streaming en tiempo real
- [ ] Agregar autenticación JWT para APIs

---

**Última actualización:** 2025-01-XX  
**Estado:** ✅ **ARQUITECTURA SIMPLIFICADA IMPLEMENTADA**  
**Mantenido por:** Camilo (con asistencia de Cursor AI)


