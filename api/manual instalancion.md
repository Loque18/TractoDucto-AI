# Tractoducto backend 👥

## 1. Resumen 📘

Tractoducto es un proyecto que permite predecir la criticidad de un punto de una carretera de transporte de petroleos en base a datos históricos de eventos y condiciones climáticas. Utiliza modelos de machine learning para proporcionar predicciones precisas y ayudar en la toma de decisiones.

## 2. Funcionalidades ✨

- **Listado descriptivo**: Lista los puntos y sus diferentes variables en modo historico, que permite ver la evolución de la criticidad a lo largo del tiempo.

- **Predicción de criticidad**: Permite predecir la criticidad de un punto específico en función de las condiciones climáticas actuales y los datos históricos.

- **Visualización de datos**: Ofrece gráficos y visualizaciones para entender mejor los datos y las predicciones.

## 3. Tech Stack 🛠️

**Backend:** Javascript Vanilla

## 4. Resumen de la estructura del proyecto 📂

La aplicación está construida con Vanilla JS.

a continuación una pequeña descripción de la estructura del proyecto:

```md
tractoducto/frontend/
├── js # carpeta con los archivos
│ ├── api.js # manejo de llamadas a la API
│ ├── charts.js # manejo de gráficos
│ ├── maps.js # manejo de mapas
│ └── ui.js # paneles del aplicativo
└── index.html # punto de entrada de la aplicación
```

## 5. Setup e instalación ⚙️

```bash
# 1. clonar repositorio
git clone
cd tractoducto/frontend

# Instalar dependencias
npm install

# 2. copiar el .env
cp .env.example .env

# 3. configurar el .env y poner los valores

# 4. comenzar la app
npm run dev
```

### 6 .env 🔐

Crea un archivo `.env` en el directorio raíz del proyecto, utilizando .env.example como plantilla.

| Variable Name               | Description                                      |
| --------------------------- | ------------------------------------------------ |
| `VITE_GOOGLE_MAPS_API_KEY`  | Clave de API de Google Maps                      |
| `VITE_SEGMENT_API_ENDPOINT` | URL del backend (ejemplo: http://localhost:8000) |
