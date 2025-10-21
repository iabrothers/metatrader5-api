# 🚀 CURLs para n8n - API MT5 con Datos Reales

## ✅ **API FUNCIONANDO CON DATOS REALES**

La API está corriendo en: `http://localhost:5001` con datos reales de Deriv-Demo (Cuenta: 31964908)

---

## 📋 **CURLs para n8n**

### **1. Health Check**
```bash
curl -X GET "http://localhost:5001/health"
```
**Respuesta esperada:**
```json
{
  "mt5_connected": true,
  "mt5_initialized": true,
  "status": "healthy"
}
```

### **2. Lista de Símbolos**
```bash
curl -X GET "http://localhost:5001/symbols"
```
**Respuesta:** Lista de 790+ símbolos disponibles en Deriv-Demo

### **3. Temporalidades Disponibles**
```bash
curl -X GET "http://localhost:5001/timeframes"
```
**Respuesta:**
```json
{
  "timeframes": [
    {"code": "M1", "name": "1 Minute", "minutes": 1},
    {"code": "M5", "name": "5 Minutes", "minutes": 5},
    {"code": "H1", "name": "1 Hour", "minutes": 60},
    {"code": "D1", "name": "1 Day", "minutes": 1440}
  ],
  "count": 9
}
```

### **4. Información de Cuenta**
```bash
curl -X GET "http://localhost:5001/account"
```
**Respuesta:**
```json
{
  "account": {
    "login": 31964908,
    "server": "Deriv-Demo",
    "balance": 10000.0,
    "equity": 10000.0,
    "currency": "USD",
    "leverage": 1000
  }
}
```

### **5. Precio Actual (Tick)**
```bash
curl -X GET "http://localhost:5001/symbol_info_tick/EURUSD"
```
**Respuesta:**
```json
{
  "ask": 1.16781,
  "bid": 1.16765,
  "time": 1760626458,
  "volume": 0
}
```

### **6. Historial de Velas (Compatible con Guía API)**
```bash
curl -X GET "http://localhost:5001/history/EURUSD?timeframe=H1&count=100"
```
**Respuesta:**
```json
{
  "symbol": "EURUSD",
  "timeframe": "H1",
  "count": 100,
  "history": [
    {
      "time": "Thu, 16 Oct 2025 10:00:00 GMT",
      "open": 1.16583,
      "high": 1.1663,
      "low": 1.16529,
      "close": 1.16554,
      "volume": 3544
    }
  ]
}
```

### **7. Datos Históricos desde Posición**
```bash
curl -X GET "http://localhost:5001/fetch_data_pos?symbol=EURUSD&timeframe=M1&num_bars=50"
```

### **8. Datos por Rango de Fechas**
```bash
curl -X GET "http://localhost:5001/fetch_data_range?symbol=EURUSD&timeframe=H1&start=2025-10-15T00:00:00Z&end=2025-10-16T00:00:00Z"
```

---

## 🔧 **Configuración en n8n**

### **Nodo HTTP Request - Health Check**
```json
{
  "parameters": {
    "url": "http://localhost:5001/health",
    "authentication": "none",
    "responseFormat": "json"
  },
  "name": "MT5 Health Check",
  "type": "n8n-nodes-base.httpRequest"
}
```

### **Nodo HTTP Request - Obtener Historial**
```json
{
  "parameters": {
    "url": "http://localhost:5001/history/{{ $json.symbol }}?timeframe={{ $json.timeframe }}&count={{ $json.count }}",
    "authentication": "none",
    "responseFormat": "json"
  },
  "name": "Get MT5 History",
  "type": "n8n-nodes-base.httpRequest"
}
```

### **Nodo HTTP Request - Precio Actual**
```json
{
  "parameters": {
    "url": "http://localhost:5001/symbol_info_tick/{{ $json.symbol }}",
    "authentication": "none",
    "responseFormat": "json"
  },
  "name": "Get Current Price",
  "type": "n8n-nodes-base.httpRequest"
}
```

---

## 🎯 **Ejemplos de Workflows n8n**

### **Workflow 1: Monitoreo de Precios**
```
[Manual Trigger] 
  ↓
[Set Node] → {"symbol": "EURUSD"}
  ↓
[HTTP Request] → GET /symbol_info_tick/EURUSD
  ↓
[Function Node] → Calcular spread = ask - bid
  ↓
[IF Node] → Si spread > 0.0002, enviar alerta
  ↓
[Email/Slack] → Notificación
```

### **Workflow 2: Análisis de Historial**
```
[Manual Trigger]
  ↓
[Set Node] → {"symbol": "GBPUSD", "timeframe": "H1", "count": 200}
  ↓
[HTTP Request] → GET /history/GBPUSD?timeframe=H1&count=200
  ↓
[Function Node] → Calcular SMA 20, SMA 50
  ↓
[IF Node] → Si SMA 20 > SMA 50, señal alcista
  ↓
[Google Sheets] → Guardar análisis
```

### **Workflow 3: Verificación de Estado**
```
[Schedule Trigger] → Cada 5 minutos
  ↓
[HTTP Request] → GET /health
  ↓
[IF Node] → Si mt5_initialized = false
  ↓
[Email] → Alerta de desconexión MT5
```

---

## 🌐 **Para Acceso Remoto (Opcional)**

Si quieres acceder desde otra máquina o n8n en la nube:

### **Opción 1: ngrok (Recomendado)**
```bash
# Instalar ngrok
# Ejecutar en otra terminal:
ngrok http 5001
```
**URL pública:** `https://abc123.ngrok.io`

### **Opción 2: Configurar Router**
- Abrir puerto 5001 en tu router
- Usar tu IP pública: `http://TU_IP_PUBLICA:5001`

---

## ✅ **Verificación de Funcionamiento**

### **Prueba Rápida:**
```bash
# 1. Verificar que la API esté corriendo
curl http://localhost:5001/health

# 2. Obtener precio actual
curl http://localhost:5001/symbol_info_tick/EURUSD

# 3. Obtener historial
curl "http://localhost:5001/history/EURUSD?timeframe=H1&count=5"
```

### **En n8n:**
1. Crear nuevo workflow
2. Agregar nodo "HTTP Request"
3. Configurar URL: `http://localhost:5001/health`
4. Ejecutar y verificar respuesta

---

## 🎉 **¡LISTO PARA USAR!**

- ✅ **API funcionando** con datos reales de Deriv-Demo
- ✅ **790+ símbolos** disponibles
- ✅ **Historial completo** con datos OHLCV
- ✅ **Precios en tiempo real**
- ✅ **Compatible 100%** con tu guía API
- ✅ **Listo para n8n** workflows

**¡Tu API MT5 ahora devuelve datos reales! 🚀**

