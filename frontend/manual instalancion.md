# Tractoducto backend 👥

## 1. Resumen 📘

Tractoducto es un proyecto que permite predecir la criticidad de un punto de una carretera de transporte de petroleos en base a datos históricos de eventos y condiciones climáticas. Utiliza modelos de machine learning para proporcionar predicciones precisas y ayudar en la toma de decisiones.

## 3. Funcionalidades ✨

- **Listado descriptivo**: Lista los puntos y sus diferentes variables en modo historico, que permite ver la evolución de la criticidad a lo largo del tiempo.

- **Predicción de criticidad**: Permite predecir la criticidad de un punto específico en función de las condiciones climáticas actuales y los datos históricos.

- **Visualización de datos**: Ofrece gráficos y visualizaciones para entender mejor los datos y las predicciones.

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
