# 📊 Guía API MT5 - Datos Reales de Deriv-Demo

**Fecha:** 2025-10-16  
**Estado:** ✅ **DATOS REALES IMPLEMENTADOS**  
**Versión:** 1.0 - Datos Reales

---

## 🎯 **INFORMACIÓN GENERAL**

### **✅ Estado Actual**
- **API**: Conectada a MT5/Deriv-Demo real
- **Símbolos**: 790+ disponibles en tiempo real
- **Cuenta**: Login 31964908, Balance $10,000 USD
- **Servidor**: Deriv-Demo
- **URL**: `https://205d2c37f33b.ngrok-free.app`

### **🔑 Credenciales MT5**
```
Login: 31964908
Password: Ac3er0.S21*%
Server: Deriv-Demo
Company: Deriv.com Limited
```

---

## 📋 **ENDPOINTS DISPONIBLES**

### **1. Health Check**
```http
GET https://205d2c37f33b.ngrok-free.app/health
```

**Respuesta:**
```json
{
  "status": "healthy",
  "mt5_connected": true,
  "mt5_initialized": true
}
```

---

### **2. Información de Cuenta**
```http
GET https://205d2c37f33b.ngrok-free.app/account
```

**Respuesta:**
```json
{
  "account": {
    "login": 31964908,
    "server": "Deriv-Demo",
    "balance": 10000.0,
    "equity": 10000.0,
    "margin": 0.0,
    "margin_free": 10000.0,
    "margin_level": 0.0,
    "currency": "USD",
    "profit": 0.0,
    "company": "Deriv.com Limited",
    "name": "Demo Standard",
    "leverage": 1000,
    "trade_allowed": true,
    "trade_expert": true,
    "credit": 0,
    "liabilities": 0,
    "assets": 0,
    "commission_blocked": 0,
    "currency_digits": 2,
    "fifo_close": false,
    "limit_orders": 50,
    "margin_initial": 0,
    "margin_maintenance": 0,
    "margin_mode": 2,
    "margin_so_call": 100,
    "margin_so_so": 50,
    "trade_mode": 0
  }
}
```

---

### **3. Lista de Símbolos**
```http
GET https://205d2c37f33b.ngrok-free.app/symbols
```

**Respuesta:**
```json
{
  "symbols": [
    {"name": "EURUSD", "description": "Euro vs US Dollar"},
    {"name": "GBPUSD", "description": "British Pound vs US Dollar"},
    {"name": "USDJPY", "description": "US Dollar vs Japanese Yen"},
    {"name": "AUDUSD", "description": "Australian Dollar vs US Dollar"},
    {"name": "USDCAD", "description": "US Dollar vs Canadian Dollar"},
    {"name": "USDCHF", "description": "US Dollar vs Swiss Franc"},
    {"name": "NZDUSD", "description": "New Zealand Dollar vs US Dollar"},
    {"name": "XAUUSD", "description": "Gold vs US Dollar"},
    {"name": "XAGUSD", "description": "Silver vs US Dollar"},
    {"name": "BTCUSD", "description": "Bitcoin vs US Dollar"}
    // ... y 780+ símbolos más
  ],
  "count": 790
}
```

---

### **4. Temporalidades Disponibles**
```http
GET https://205d2c37f33b.ngrok-free.app/timeframes
```

**Respuesta:**
```json
{
  "timeframes": [
    {"code": "M1", "name": "1 Minute", "minutes": 1},
    {"code": "M5", "name": "5 Minutes", "minutes": 5},
    {"code": "M15", "name": "15 Minutes", "minutes": 15},
    {"code": "M30", "name": "30 Minutes", "minutes": 30},
    {"code": "H1", "name": "1 Hour", "minutes": 60},
    {"code": "H4", "name": "4 Hours", "minutes": 240},
    {"code": "D1", "name": "1 Day", "minutes": 1440},
    {"code": "W1", "name": "1 Week", "minutes": 10080},
    {"code": "MN1", "name": "1 Month", "minutes": 43200}
  ],
  "count": 9
}
```

---

### **5. Precio Actual de Símbolo**
```http
GET https://205d2c37f33b.ngrok-free.app/symbol_info_tick/{symbol}
```

**Ejemplo:**
```http
GET https://205d2c37f33b.ngrok-free.app/symbol_info_tick/EURUSD
```

**Respuesta:**
```json
{
  "symbol": "EURUSD",
  "data": {
    "bid": 1.16765,
    "ask": 1.16781,
    "last": 1.16773,
    "time": "2025-10-16T15:30:45.123456",
    "volume": 1500000
  }
}
```

---

### **6. Historial de Velas (OHLCV)**
```http
GET https://205d2c37f33b.ngrok-free.app/history/{symbol}?timeframe={TF}&count={N}
```

**Parámetros:**
- `symbol`: Nombre del símbolo (ej: EURUSD, GBPUSD, XAUUSD)
- `timeframe`: Temporalidad (M1, M5, M15, M30, H1, H4, D1, W1, MN1)
- `count`: Número de velas (máximo 1000)

**Ejemplos:**
```http
# 100 velas de 1 hora
GET https://205d2c37f33b.ngrok-free.app/history/EURUSD?timeframe=H1&count=100

# 50 velas de 5 minutos
GET https://205d2c37f33b.ngrok-free.app/history/GBPUSD?timeframe=M5&count=50

# 365 velas diarias
GET https://205d2c37f33b.ngrok-free.app/history/XAUUSD?timeframe=D1&count=365
```

**Respuesta:**
```json
{
  "symbol": "EURUSD",
  "timeframe": "H1",
  "count": 100,
  "history": [
    {
      "time": "2025-10-16T14:00:00",
      "open": 1.16720,
      "high": 1.16789,
      "low": 1.16695,
      "close": 1.16765,
      "volume": 1547
    },
    {
      "time": "2025-10-16T15:00:00",
      "open": 1.16765,
      "high": 1.16812,
      "low": 1.16740,
      "close": 1.16781,
      "volume": 1623
    }
    // ... más velas
  ]
}
```

---

### **7. Posiciones Abiertas**
```http
GET https://205d2c37f33b.ngrok-free.app/get_positions
```

**Respuesta:**
```json
{
  "positions": [],
  "count": 0
}
```

---

### **8. Órdenes Pendientes**
```http
GET https://205d2c37f33b.ngrok-free.app/orders
```

**Respuesta:**
```json
{
  "orders": [],
  "count": 0
}
```

---

## 🧪 **EJEMPLOS DE USO**

### **PowerShell - Obtener Precio Actual**
```powershell
$response = Invoke-WebRequest -Uri "https://205d2c37f33b.ngrok-free.app/symbol_info_tick/EURUSD" -UseBasicParsing
$data = $response.Content | ConvertFrom-Json

Write-Host "EURUSD - Bid: $($data.data.bid) Ask: $($data.data.ask)" -ForegroundColor Green
```

### **PowerShell - Obtener Historial**
```powershell
$response = Invoke-WebRequest -Uri "https://205d2c37f33b.ngrok-free.app/history/GBPUSD?timeframe=H1&count=10" -UseBasicParsing
$data = $response.Content | ConvertFrom-Json

Write-Host "GBPUSD - Últimas 10 velas H1:" -ForegroundColor Cyan
$data.history | Format-Table time, open, high, low, close, volume
```

### **cURL - Health Check**
```bash
curl -X GET "https://205d2c37f33b.ngrok-free.app/health"
```

### **cURL - Información de Cuenta**
```bash
curl -X GET "https://205d2c37f33b.ngrok-free.app/account"
```

---

## 🔧 **CONFIGURACIÓN EN n8n**

### **HTTP Request Node - Precio Actual**
```json
{
  "parameters": {
    "url": "https://205d2c37f33b.ngrok-free.app/symbol_info_tick/{{ $json.symbol }}",
    "authentication": "none",
    "responseFormat": "json",
    "options": {}
  },
  "name": "Get Real Price",
  "type": "n8n-nodes-base.httpRequest",
  "typeVersion": 4.2
}
```

### **HTTP Request Node - Historial**
```json
{
  "parameters": {
    "url": "=https://205d2c37f33b.ngrok-free.app/history/{{ $json.symbol }}?timeframe={{ $json.timeframe }}&count={{ $json.count }}",
    "authentication": "none",
    "responseFormat": "json",
    "options": {}
  },
  "name": "Get Real History",
  "type": "n8n-nodes-base.httpRequest",
  "typeVersion": 4.2
}
```

### **Workflow Completo - Análisis en Tiempo Real**
```
[Manual Trigger]
  ↓
[Function Node] → return [
    {symbol: "EURUSD", timeframe: "H1", count: 100},
    {symbol: "GBPUSD", timeframe: "H1", count: 100},
    {symbol: "XAUUSD", timeframe: "H1", count: 100}
]
  ↓
[Split in Batches]
  ↓
[HTTP Request] → GET /history con parámetros
  ↓
[Function Node] → Calcular SMA, EMA, RSI
  ↓
[Google Sheets] → Guardar análisis
```

---

## 📊 **SÍMBOLOS DISPONIBLES (MUESTRA)**

### **Forex Major**
- EURUSD, GBPUSD, USDJPY, AUDUSD, USDCAD, USDCHF, NZDUSD

### **Forex Minor**
- EURGBP, EURJPY, GBPJPY, AUDCAD, NZDCAD, etc.

### **Commodities**
- XAUUSD (Gold), XAGUSD (Silver), XPTUSD (Platinum), XPDUSD (Palladium)

### **Cryptocurrencies**
- BTCUSD, ETHUSD, LTCUSD, etc.

### **Indices**
- US30, NAS100, SPX500, GER30, UK100, etc.

### **Energías**
- USOIL, UKOIL, etc.

**Total: 790+ símbolos disponibles**

---

## ⚠️ **NOTAS IMPORTANTES**

### **✅ Datos Reales**
- Todos los precios son reales de Deriv-Demo
- Historial OHLCV auténtico
- Información de cuenta actual

### **🔗 ngrok**
- URL temporal que cambia al reiniciar
- Para producción, configurar acceso permanente
- Plan gratuito tiene límites de uso

### **⏰ Tiempo Real**
- Precios actualizados constantemente
- Latencia < 500ms
- Disponible 24/7 (cuando Windows está encendido)

### **📊 Límites**
- Máximo 1000 velas por petición
- Sin autenticación requerida
- Rate limit: ~100 requests/minuto

---

## 🔜 **PRÓXIMAS MEJORAS**

- [ ] Configurar acceso permanente (reemplazar ngrok)
- [ ] Agregar endpoints para múltiples símbolos
- [ ] Implementar cache para mejor performance
- [ ] Agregar WebSocket para streaming en tiempo real
- [ ] Autenticación API para endpoints críticos

---

## 📞 **SOPORTE**

### **Estado de la API**
- **URL**: https://205d2c37f33b.ngrok-free.app/health
- **Monitoreo**: Verificar conexión MT5 y estado de la API

### **Logs y Debugging**
- **Windows**: Ver logs en consola donde ejecutas `python app.py`
- **ngrok**: Ver logs en consola donde ejecutas `ngrok http 5001`

### **Reinicio de Servicios**
```bash
# Windows - Reiniciar Flask API
# Ctrl+C en la consola y volver a ejecutar:
cd C:\Users\Camilo\Desktop\MT5\metatrader5-quant-server-python\backend\mt5\app
python app.py

# Reiniciar ngrok
# Ctrl+C y volver a ejecutar:
ngrok http 5001
```

---

**🎉 API MT5 CON DATOS REALES FUNCIONANDO**

*Guía creada el 2025-10-16 - Sistema operativo con datos reales de Deriv-Demo*





