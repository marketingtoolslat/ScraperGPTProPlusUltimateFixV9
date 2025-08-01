# 🚀 ScraperGPTProPlus_Ultimate

ScraperGPT Pro++ es una herramienta de scraping automatizado que permite enviar URLs de la librería de anuncios de Facebook para obtener insights de campañas publicitarias.

## 🛠 Cómo usar

1. Clona el repositorio.
2. Instala las dependencias:
   ```
   pip install -r requirements.txt
   ```
3. Ejecuta la app localmente (opcional):
   ```
   gunicorn app:app
   ```
4. O súbela a Render siguiendo el archivo `render.yaml`.

## 📦 Estructura
- `app.py`: Backend Gradio principal.
- `requirements.txt`: Dependencias del proyecto.
- `render.yaml`: Configuración para despliegue automático.
- `README.md`: Este archivo.