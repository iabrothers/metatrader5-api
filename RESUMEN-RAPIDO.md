# 🚀 Resumen Rápido - MT5 API Server

**Fecha:** 2025-10-13  
**Estado:** ✅ TODO FUNCIONANDO

---

## ✅ Qué Funciona

### APIs Activas (HTTPS)
- **Flask API:** https://mt5.iabrothers.co
- **Django API:** https://django.mt5.iabrothers.co

### Endpoints Probados
```bash
# Flask
✅ GET https://mt5.iabrothers.co/health
✅ GET https://mt5.iabrothers.co/account
✅ GET https://mt5.iabrothers.co/symbol/EURUSD

# Django
✅ GET https://django.mt5.iabrothers.co/v1/trades/
```

---

## ⚠️ IMPORTANTE: Contenedor MT5 Manual

El contenedor `mt5` **NO está en docker-compose.yml**, corre manualmente.

### Si la VM se reinicia:

```bash
ssh -i claves_MT5web.pem ubuntu@18.223.151.88
cd ~/metatrader5-linux-django-docker
./start-mt5-manual.sh
```

### Ver estado:
```bash
sudo docker ps | grep mt5
sudo docker logs -f mt5
```

---

## 📚 Documentación Completa

Ver `DEPLOYMENT-NOTES.md` para:
- Guía completa de troubleshooting
- Comandos útiles
- Cómo migrar a docker-compose.yml
- Seguridad y credenciales

---

## 🔗 Archivos Importantes

**En la VM (`~/metatrader5-linux-django-docker/`):**
- `start-mt5-manual.sh` - Reiniciar contenedor mt5
- `DEPLOYMENT-NOTES.md` - Documentación completa
- `.env` - Variables de entorno

**Localmente (Windows):**
- `start-mt5-manual.sh` - Backup del script
- `DEPLOYMENT-NOTES.md` - Backup de la documentación
- `RESUMEN-RAPIDO.md` - Este archivo

---

## 🎯 Listo para n8n

Puedes configurar n8n para consumir:

**Flask API (operaciones rápidas):**
- URL: `https://mt5.iabrothers.co`
- Método: GET
- Headers: ninguno

**Django API (gestión de trades):**
- URL: `https://django.mt5.iabrothers.co/v1/trades/`
- Método: GET/POST
- Headers: ninguno

---

## 🆘 Problemas Comunes

### API no responde
```bash
# Reiniciar mt5
cd ~/metatrader5-linux-django-docker
./start-mt5-manual.sh
```

### Django error de base de datos
```bash
sudo docker exec django python manage.py migrate
```

### Ver logs
```bash
sudo docker logs -f mt5      # Flask
sudo docker logs -f django   # Django
sudo docker logs -f traefik  # Traefik
```

---

**✅ Sistema estable y funcionando!** 🎉


