@echo off
echo ========================================
echo    INICIANDO MT5 API CON DATOS REALES
echo ========================================
echo.
echo Conectando a Deriv-Demo...
echo Login: 31964908
echo Servidor: Deriv-Demo
echo.
echo Presiona Ctrl+C para detener la API
echo ========================================
echo.

cd /d "%~dp0backend\mt5\app"
python app.py

echo.
echo ========================================
echo API detenida. Presiona cualquier tecla para salir.
pause >nul


