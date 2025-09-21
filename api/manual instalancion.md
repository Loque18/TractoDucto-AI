# Tractoducto backend 👥

## 1. Resumen 📘

Tus datos es un proyecto que permite predecir la criticidad de un punto de la carretera en base a datos históricos

## 3. Funcionalidades ✨

- **Listado descriptivo**: Lista los puntos descriptivos.
- **Creación de eventos**: Los usuarios pueden crear y gestionar eventos, incluyendo la carga de imágenes y la configuración de detalles del evento.
- **Exploración de eventos**: Los usuarios pueden explorar eventos creados por otros, con opciones de filtrado y búsqueda.

## 4. Tech Stack 🛠️

**Backend:** Python, FastAPI
**Base de datos:** -
**Modelos** XGBoost, Prophet

## 5. Resumen de la estructura del proyecto 📂

La aplicación está construida con FastAPI y Python.

a continuación una pequeña descripción de la estructura del proyecto:

```
tractoducto/api/
├── db/                  # datos finales
├── points/              # carpeta con los endpoints relacionados a los puntos
├── di/                  # inyección de dependencias
├── models/              # archivos pkl de los modelos
├── main.py              # Punto de entrada de la aplicación
└── config.py            # Configuración y utilidades de la aplicación

```

## 6. Setup e instalación ⚙️

```bash
# 1. crear un entorno virtual
python -m venv venv

# 2. activar el entorno virtual

# En Windows
venv/scripts/activate.ps1
# En Linux o MacOS
source venv/bin/activate

# Clonar repositorio
git clone
cd tractoducto/api

# Instalar dependencias
pip install -r requirements.txt

# Comenzar la app
uvicorn main:app --reload --port 8000
```

<!-- ### 7 .env 🔐

Create a `.env` file in the root directory of the project, using .env.example as a template.

| Variable Name    | Description                                           |
| ---------------- | ----------------------------------------------------- |
| `DB_NAME`        | Nombre de la base de datos PostgreSQL                 |
| `DB_USER`        | Usuario de la base de datos PostgreSQL                |
| `DB_PASSWORD`    | Contraseña del usuario de la base de datos PostgreSQL |
| `DB_HOST`        | Host de la base de datos PostgreSQL                   |
| `DB_PORT`        | Puerto de la base de datos Postgre                    |
| `JWT_SECRET_KEY` | Clave secreta para la firma de tokens JWT             | -->

## 8. Ramas Git 🌿

1. main -> producción
