# 🌋 ¿Cómo tiembla la Tierra? Sismos fuertes entre 1965 y 2016

Dashboard interactivo en Streamlit que comunica, para un público no especializado, el análisis exploratorio de datos de la Tarea 3 del curso *Programación para el análisis de datos* (UNAD).

**👉 Dashboard publicado:** https://sismos-usgs-silkis-t4.streamlit.app/

![Captura del dashboard: pestaña de hallazgos](captura_dashboard_1.jpg)
![Captura del dashboard: mapa de sismos](captura_dashboard_2.jpg)

## Descripción

El proyecto trabaja con el catálogo *Significant Earthquakes, 1965-2016* del Servicio Geológico de los Estados Unidos (USGS), publicado en Kaggle. Reúne 23.412 sismos de magnitud 5,5 o mayor, con su fecha, ubicación, profundidad, magnitud, tipo de evento y estado de revisión del dato.

El tablero no es un análisis nuevo: reutiliza los datos, los gráficos y la prueba estadística de la Tarea 3, pero los presenta de forma interactiva y con lenguaje cotidiano. Se eligió este conjunto de datos porque mezcla variables numéricas y categóricas, tiene coordenadas y fechas, y permite entender cómo se distribuye el riesgo sísmico, un tema muy cercano a Colombia.

El tablero tiene cinco pestañas: **Hallazgos** (narrativa para no técnicos), **Exploración de datos** (métricas y tabla filtrable), **Visualizaciones** (mapa y cuatro gráficos), **Validación estadística** (prueba t de la Tarea 3 explicada en lenguaje claro) y **Acerca del análisis**. La barra lateral permite filtrar por tipo de evento, clase de profundidad, rango de magnitud y rango de años.

## Hallazgos principales

1. Casi 8 de cada 10 sismos (79,7 %) nacen a menos de 70 km de profundidad; solo 5,7 % supera los 300 km.
2. Los sismos dibujan los bordes de las placas tectónicas, sobre todo el Cinturón de Fuego del Pacífico.
3. Los sismos fuertes son raros: solo 40 llegaron a magnitud 8 o más y dos alcanzaron 9,1 (Sumatra 2004 y Tohoku 2011).
4. La profundidad no determina la magnitud: los sismos profundos y los superficiales tienen magnitudes parecidas (r ≈ 0,02).
5. Los registros "automáticos" tienen una magnitud media algo mayor (6,006 frente a 5,867), pero se debe a que provienen de los primeros años, cuando solo se anotaban los sismos más grandes.

## Instalación y ejecución local

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/Silkisneiraunad/dashboard-sismos-usgs.git
   cd dashboard-sismos-usgs
   ```
2. (Opcional) crear un entorno virtual:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate        # en Linux/Mac: source .venv/bin/activate
   ```
3. Instalar las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
4. Ejecutar la aplicación:
   ```bash
   streamlit run app.py
   ```
5. Abrir http://localhost:8501 en el navegador.

## Archivos

| Archivo | Contenido |
|---|---|
| `app.py` | Código del dashboard |
| `sismos.csv` | Datos (23.412 sismos, 9 columnas del catálogo original) |
| `requirements.txt` | Librerías necesarias |

## Autoría

Silkis Rubiela Neira · Grupo 3 · Programación para el análisis de datos · Universidad Nacional Abierta y a Distancia (UNAD) · 6 de diciembre de 2026.

Datos: USGS, vía Kaggle (*Significant Earthquakes, 1965-2016*).
