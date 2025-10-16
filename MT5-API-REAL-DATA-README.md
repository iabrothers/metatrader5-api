# 🚀 MT5 API con Datos Reales - Guía de Uso

## ✅ **CAMBIOS IMPLEMENTADOS**

### **1. Inicialización MT5 con Credenciales Reales**
- ✅ Agregadas credenciales de Deriv-Demo (Login: 31964908)
- ✅ Inicialización automática al iniciar la API
- ✅ Manejo de errores mejorado

### **2. Nuevos Endpoints Agregados**
- ✅ `GET /symbols` - Lista todos los símbolos disponibles
- ✅ `GET /timeframes` - Lista todas las temporalidades
- ✅ `GET /account` - Información de cuenta real
- ✅ `GET /history/{symbol}` - Historial compatible con guía API

### **3. Endpoints Existentes Mejorados**
- ✅ `GET /health` - Verifica conexión MT5 real
- ✅ `GET /symbol_info_tick/{symbol}` - Precios en tiempo real
- ✅ `GET /fetch_data_pos` - Datos históricos reales
- ✅ `GET /fetch_data_range` - Datos por rango de fechas

---

## 🎯 **CÓMO USAR**

### **Opción 1: Script Automático (Recomendado)**
```bash
# Doble clic en el archivo:
iniciar_mt5_api.bat
```

### **Opción 2: Manual**
```bash
# Navegar al directorio
cd backend/mt5/app

# Instalar dependencias (si es necesario)
pip install flask MetaTrader5 flask-cors python-dotenv flasgger pandas

# Ejecutar la API
python app.py
```

### **Opción 3: Con Variables de Entorno**
```bash
# Configurar variables (opcional)
set MT5_LOGIN=31964908
set MT5_PASSWORD=Ac3er0.S21*%
set MT5_SERVER=Deriv-Demo
set MT5_API_PORT=5001

# Ejecutar
python app.py
```

---

## 🧪 **PROBAR LA API**

### **Script de Prueba Automático**
```bash
# En otra terminal, ejecutar:
python test_mt5_api.py
```

### **Pruebas Manuales**
```bash
# Health Check
curl http://localhost:5001/health

# Lista de símbolos
curl http://localhost:5001/symbols

# Precio actual EURUSD
curl http://localhost:5001/symbol_info_tick/EURUSD

# Historial EURUSD (5 velas H1)
curl "http://localhost:5001/history/EURUSD?timeframe=H1&count=5"

# Información de cuenta
curl http://localhost:5001/account
```

---

## 📊 **ENDPOINTS DISPONIBLES**

### **Información General**
- `GET /health` - Estado de la API y conexión MT5
- `GET /symbols` - Lista de símbolos disponibles
- `GET /timeframes` - Lista de temporalidades
- `GET /account` - Información de cuenta

### **Datos de Mercado**
- `GET /symbol_info_tick/{symbol}` - Precio actual (bid/ask)
- `GET /symbol_info/{symbol}` - Información detallada del símbolo

### **Datos Históricos**
- `GET /history/{symbol}?timeframe=H1&count=100` - Historial (compatible con guía API)
- `GET /fetch_data_pos?symbol=EURUSD&timeframe=M1&num_bars=100` - Datos desde posición
- `GET /fetch_data_range?symbol=EURUSD&start=2025-01-01&end=2025-01-02` - Datos por rango

### **Trading (si está habilitado)**
- `POST /order` - Enviar orden de mercado
- `GET /get_positions` - Posiciones abiertas
- `POST /close_position` - Cerrar posición específica
- `POST /close_all_positions` - Cerrar todas las posiciones

---

## 🔧 **CONFIGURACIÓN**

### **Credenciales MT5**
```python
# En app.py (líneas 40-42)
MT5_LOGIN = 31964908
MT5_PASSWORD = "Ac3er0.S21*%"
MT5_SERVER = "Deriv-Demo"
```

### **Puerto de la API**
```python
# Puerto por defecto: 5001
# Cambiable con variable de entorno: MT5_API_PORT
```

---

## 🚨 **SOLUCIÓN DE PROBLEMAS**

### **Error: "Failed to initialize MT5"**
1. Verificar que MT5 esté instalado
2. Verificar credenciales en `app.py`
3. Verificar conexión a internet
4. Verificar que Deriv-Demo esté disponible

### **Error: "Connection refused"**
1. Verificar que la API esté corriendo
2. Verificar el puerto (por defecto 5001)
3. Verificar firewall de Windows

### **Error: "No module named 'MetaTrader5'"**
```bash
pip install MetaTrader5
```

### **Datos no se actualizan**
1. Verificar conexión a Deriv-Demo
2. Verificar que el símbolo esté disponible
3. Verificar que el mercado esté abierto

---

## 📈 **EJEMPLOS DE RESPUESTA**

### **Health Check**
```json
{
  "status": "healthy",
  "mt5_connected": true,
  "mt5_initialized": true
}
```

### **Símbolos**
```json
{
  "symbols": [
    {"name": "EURUSD", "description": "Euro vs US Dollar"},
    {"name": "GBPUSD", "description": "British Pound vs US Dollar"}
  ],
  "count": 2
}
```

### **Historial**
```json
{
  "symbol": "EURUSD",
  "timeframe": "H1",
  "count": 5,
  "history": [
    {
      "time": "2025-01-13T10:00:00",
      "open": 1.0850,
      "high": 1.0852,
      "low": 1.0848,
      "close": 1.0851,
      "volume": 1000
    }
  ]
}
```

---

## 🎯 **PRÓXIMOS PASOS**

1. **Probar la API** con el script de prueba
2. **Verificar endpoints** con n8n o Postman
3. **Actualizar workflows** de n8n si es necesario
4. **Configurar ngrok** para acceso remoto (opcional)

---

## 📞 **SOPORTE**

Si encuentras problemas:
1. Revisar logs en la consola donde corre la API
2. Ejecutar `python test_mt5_api.py` para diagnóstico
3. Verificar que MT5 esté funcionando correctamente

---

**¡La API ahora devuelve datos reales de Deriv-Demo! 🎉**


