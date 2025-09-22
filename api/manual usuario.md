# Tractoducto manual de usuario

Este es el manual de usuario para la aplicación Tractoducto, la cual permite predecir la criticidad de un punto de la carretera en base a datos históricos.

## 1. Introducción

La aplicación Tractoducto utiliza modelos de machine learning para analizar datos históricos y proporcionar predicciones sobre la criticidad de los puntos de la carretera. Este manual está diseñado para ayudar a los usuarios a navegar por la aplicación y aprovechar al máximo sus funcionalidades.

## 2. Funcionalidades

La aplicación Tractoducto ofrece las siguientes funcionalidades:

- **Predicción de criticidad**: Utiliza modelos de machine learning para predecir la criticidad de un punto de la carretera.
- **Visualización de datos**: Permite visualizar los datos históricos y las predicciones de manera clara y concisa.

## 3. Uso de la aplicación

Para utilizar la aplicación Tractoducto, sigue estos pasos:

### 1. Ingreso a la app

Se puede ingresar a la aplicacion a través de la URL: `https://tractoducto-ia.up.railway.app`. Allí se encontrará la siguiente interfaz de usuario.

<img src="imgs/app.png" style="width:100%;"/>

---

### Paneles del aplicativo

#### 1. Modo de análisis ⚙️

En la parte superior de la pantalla (área **1** en la imagen) se muestra el modo de análisis:

- **Descriptivo:** Muestra la información histórica de criticidad ya registrada.
- **Predictivo:** Calcula la criticidad esperada usando pronósticos de lluvia y modelos de IA.

👉 Solo uno de los modos puede estar activo.

---

#### 2. Seleccionar punto a inspeccionar 📍

En el mapa (área **2** en la imagen):

- Haz clic en un marcador/punto del mapa.
- Cada marcador corresponde a un tramo o estación de la vía.
- El sistema usará la ubicación seleccionada para mostrar o calcular la criticidad.

---

#### 3. Seleccionar fecha a inspeccionar 📅

En el calendario (área **3** en la imagen):

- Escoge la fecha que deseas analizar
- Si la fecha es pasada, se muestra la criticidad histórica de ese día.
- Si la fecha es futura, se estima la criticidad futura con base en el modelo de pronóstico.

---

#### 4. Visualizar resultados 📋

En el panel de información (área **4** en la imagen):

- Se muestran los datos del punto seleccionado:
  - Coordenadas (latitud y longitud).
  - Criticidad (`NULA`, `BAJA`, `MEDIA`, `ALTA`).
- En modo **Predictivo**, la criticidad corresponde al cálculo estimado para la fecha elegida.

---

#### 5. Grafica de lluvias en un rango de fechas 🌧

En este panel se muestra una gráfica con el histórico de lluvias en un rango de fechas seleccionadas por el usuario.

## 🔄 Flujo de uso recomendado

1. Escoge el **modo de análisis** (Descriptivo o Predictivo).
2. Selecciona en el **mapa** el punto de la vía que quieres inspeccionar.
3. Selecciona la **fecha** a consultar.
4. Visualiza en el panel lateral la **criticidad del punto**.

Con estos pasos podrás navegar entre los diferentes tramos de la vía y conocer tanto su estado histórico como sus posibles condiciones futuras.
