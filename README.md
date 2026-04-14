# Explicación de cómo correr el proyecto

# 🚗 Tasador de Vehículos RD (Tasador-RD)

Sistema híbrido de tasación de vehículos para el mercado de República Dominicana.

### 🚀 Características
- **Backend:** FastAPI (Python) + SQLAlchemy.
- **Frontend:** Interfaz limpia con Bootstrap 5 y JavaScript.
- **Scraper:** Extracción de datos en tiempo real de portales locales.
- **Base de Datos:** Almacenamiento de registros para promedios históricos.

### 🛠️ Instalación
1. Clonar el repo: `git clone [TU_URL]`
2. Crear venv: `python -m venv .venv`
3. Instalar dependencias: `pip install -r requirements.txt`
4. Ejecutar backend: `uvicorn app.main:app --reload`