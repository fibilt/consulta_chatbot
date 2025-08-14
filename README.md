# Asistente Ana Olivares - Chatbot Médico

Chatbot inteligente para consultas médicas desarrollado con Streamlit y integración webhook.

## 🚀 Características

- ✅ Interfaz moderna con diseño glassmorphism
- ✅ Integración completa con webhook (n8n compatible)
- ✅ Historial de conversación persistente
- ✅ Indicador de "pensando" elegante
- ✅ Manejo robusto de errores
- ✅ Configuración flexible de autenticación

## 📋 Requisitos

- Python 3.8+
- Streamlit
- Requests

## 🔧 Instalación

1. **Clonar el repositorio:**
```bash
git clone <repository-url>
cd Chatwindow
```

2. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

3. **Configurar webhook:**
```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

4. **Editar secrets.toml con tu webhook URL:**
```toml
WEBHOOK_URL = "https://tu-webhook-url.com/endpoint"
# WEBHOOK_TOKEN = "opcional-si-necesitas-auth"
```

## ▶️ Ejecución

```bash
streamlit run app.py
```

La aplicación estará disponible en: `http://localhost:8501`

## 🌐 Deployment

### Streamlit Cloud
1. Subir código a GitHub (sin secrets.toml)
2. Conectar repositorio en Streamlit Cloud
3. Configurar secrets en la interfaz web de Streamlit Cloud

### Docker
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

## 🔒 Seguridad

- ✅ Archivo `secrets.toml` está en `.gitignore`
- ✅ Soporte para autenticación Bearer token
- ✅ Timeouts configurados para requests
- ✅ Manejo robusto de errores de red

## 📝 Configuración del Webhook

El chatbot envía requests POST con:
- **Content-Type:** `text/plain`
- **Body:** Mensaje del usuario como texto plano
- **Headers:** Authorization Bearer (opcional)

Respuesta esperada: texto plano con la respuesta del AI.

## 🛠️ Desarrollo

Para desarrollo local sin webhook:
- Comenta la línea `WEBHOOK_URL` en `secrets.toml`
- La aplicación mostrará mensaje de configuración requerida

## 📚 Documentación

- Ver `WEBHOOK_SETUP.md` para detalles de integración
- Ver `Requirements.md` para especificaciones originales