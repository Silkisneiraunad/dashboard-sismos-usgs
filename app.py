"""Dashboard interactivo: sismos significativos 1965-2016 (USGS).

Extensión comunicativa del EDA de la Tarea 3 (Silkis Neira, Grupo 3).
Ejecutar localmente:  streamlit run app.py
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
from scipy import stats

st.set_page_config(page_title="Sismos significativos 1965-2016", page_icon="🌋", layout="wide")

CLASES_PROF = ["Superficial (< 70 km)", "Intermedio (70-300 km)", "Profundo (≥ 300 km)"]
COLORES = {CLASES_PROF[0]: "#0f766e", CLASES_PROF[1]: "#d97706", CLASES_PROF[2]: "#9f1239"}
TIPOS_ES = {"Earthquake": "Terremoto", "Nuclear Explosion": "Explosión nuclear",
            "Explosion": "Explosión", "Rock Burst": "Estallido de roca"}
ESTADO_ES = {"Reviewed": "Revisado", "Automatic": "Automático"}
sns.set_theme(style="whitegrid")


@st.cache_data
def cargar():
    df = pd.read_csv("sismos.csv")
    df["tipo"] = df["type"].map(TIPOS_ES)
    df["estado"] = df["status"].map(ESTADO_ES)
    df["clase_prof"] = pd.cut(df["depth"], [-np.inf, 70, 300, np.inf], right=False, labels=CLASES_PROF)
    return df


@st.cache_data
def prueba_global(df):
    """Prueba t de Welch de la Tarea 3: magnitud de eventos automáticos vs. revisados."""
    a = df.loc[df["status"] == "Automatic", "magnitude"]
    r = df.loc[df["status"] == "Reviewed", "magnitude"]
    t, p = stats.ttest_ind(a, r, equal_var=False)
    return a.mean(), r.mean(), len(a), len(r), t, p


def mostrar(fig):
    """Dibuja la figura y libera su memoria (evita acumular figuras en cada interacción)."""
    st.pyplot(fig)
    plt.close(fig)


def coma(x, dec=2):
    return f"{x:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")


df = cargar()

# ------------------------------------------------------------------ encabezado
st.title("🌋 ¿Cómo tiembla la Tierra? Sismos fuertes entre 1965 y 2016")
st.caption("Catálogo del Servicio Geológico de los Estados Unidos (USGS) · 23.412 sismos de magnitud 5,5 o mayor · "
           "Silkis Neira · Programación para el análisis de datos · UNAD")

# ------------------------------------------------------------------ filtros
with st.sidebar:
    st.header("Filtros")
    st.write("Cambie las opciones y todo el tablero se actualiza.")
    tipos = st.multiselect("Tipo de evento", sorted(df["tipo"].unique()), default=["Terremoto"],
                           help="Por defecto solo terremotos; agregue 'Explosión nuclear' para compararlos.")
    prof = st.selectbox("Profundidad del sismo", ["Todas"] + CLASES_PROF)
    mag_min, mag_max = st.slider("Magnitud", 5.5, 9.1, (5.5, 9.1), step=0.1)
    a_min, a_max = st.slider("Años", 1965, 2016, (1965, 2016))
    st.markdown("---")
    st.caption("Magnitud: tamaño del sismo (una unidad más equivale a unas 32 veces más energía). "
               "Profundidad: a qué distancia bajo la superficie se originó.")

f = df[df["tipo"].isin(tipos) & df["magnitude"].between(mag_min, mag_max) & df["anio"].between(a_min, a_max)]
if prof != "Todas":
    f = f[f["clase_prof"] == prof]

if f.empty:
    st.warning("Con esos filtros no hay sismos. Amplíe el rango o elija otro tipo de evento.")
    st.stop()

tab_hall, tab_exp, tab_vis, tab_val, tab_acerca = st.tabs(
    ["📖 Hallazgos", "🔎 Exploración de datos", "📊 Visualizaciones", "✅ Validación estadística", "ℹ️ Acerca del análisis"])

# ------------------------------------------------------------------ hallazgos (narrativa)
with tab_hall:
    st.header("Lo que cuentan los datos, en palabras sencillas")
    st.subheader("1. ¿Qué analicé?")
    st.write("Revisé el registro de **23.412 sismos fuertes** (de magnitud 5,5 o más) ocurridos en el mundo durante "
             "52 años. De cada uno se sabe cuándo y dónde pasó, qué tan grande fue, a qué profundidad nació y si el "
             "dato fue revisado por especialistas o quedó como lectura automática.")
    st.subheader("2. ¿Qué encontré?")
    st.markdown("""
- **Casi 8 de cada 10 sismos nacen cerca de la superficie** (a menos de 70 km). Solo 1 de cada 18 nace a más de 300 km.
- **Los sismos no se reparten al azar**: dibujan líneas en el mapa, que coinciden con los bordes de las placas que forman la corteza terrestre, sobre todo el llamado "Cinturón de Fuego" del Pacífico.
- **Los sismos grandes son muy raros**: por cada sismo de magnitud 7 hay unos 10 de magnitud 6. Solo 2 llegaron a 9,1 (Sumatra, 2004, y Japón, 2011).
- **Qué tan profundo es un sismo no dice qué tan fuerte es**: los profundos y los superficiales tienen magnitudes parecidas.
- **Los registros automáticos parecen "más fuertes", pero es un espejismo**: vienen sobre todo de los primeros años, cuando solo se anotaban los sismos más grandes.
""")
    st.subheader("3. ¿Qué significa?")
    st.write("Que lo que importa para proteger a las personas es **dónde** se vive, no a qué profundidad se produce un "
             "sismo concreto: la actividad se concentra en zonas conocidas, y allí cualquier magnitud es posible. "
             "También significa que hay que leer con cuidado los datos antiguos: el catálogo era más completo en "
             "los años recientes, así que parecer que hay \"más sismos hoy\" se debe en parte a que se miden mejor.")
    st.subheader("4. ¿Qué se recomendaría?")
    st.markdown("""
- Planear la construcción y los planes de emergencia según **la zona**, y no según el último sismo ocurrido.
- Exigir normas de construcción sismorresistente en las regiones del Cinturón de Fuego, Colombia incluida.
- Al comparar épocas, usar solo los años recientes (desde 1980), donde el registro es más confiable.
- Mantener simulacros periódicos: aunque los sismos muy grandes son raros, ocurren.
""")
    c1, c2 = st.columns(2)
    with c1:
        base = df[df["tipo"] == "Terremoto"]
        cont = base["clase_prof"].value_counts().reindex(CLASES_PROF)
        fig, ax = plt.subplots(figsize=(5.2, 3.4))
        ax.barh(["Superficial\n(menos de 70 km)", "Intermedio\n(70 a 300 km)", "Profundo\n(más de 300 km)"][::-1],
                (cont / cont.sum() * 100).values[::-1], color=[COLORES[c] for c in CLASES_PROF][::-1])
        for i, v in enumerate((cont / cont.sum() * 100).values[::-1]):
            ax.text(v + 1, i, f"{coma(v, 1)} %", va="center", fontsize=10)
        ax.set_xlim(0, 100)
        ax.set_xlabel("Porcentaje de los sismos")
        ax.set_title("¿A qué profundidad nacen los sismos?", loc="left", fontweight="bold")
        sns.despine(left=True)
        mostrar(fig)
    with c2:
        por_clase = pd.cut(base["magnitude"], [5.5, 6, 7, 8, 10], right=False,
                           labels=["5,5 a 5,9", "6,0 a 6,9", "7,0 a 7,9", "8 o más"]).value_counts().sort_index()
        fig, ax = plt.subplots(figsize=(5.2, 3.4))
        ax.bar(por_clase.index.astype(str), por_clase.values, color="#475569")
        for i, v in enumerate(por_clase.values):
            ax.text(i, v + 250, f"{v:,}".replace(",", "."), ha="center", fontsize=10)
        ax.set_ylabel("Cantidad de sismos")
        ax.set_xlabel("Magnitud")
        ax.set_title("Cuanto más fuerte, menos frecuente", loc="left", fontweight="bold")
        sns.despine()
        mostrar(fig)

# ------------------------------------------------------------------ exploración
with tab_exp:
    st.header("Exploración de datos")
    st.write("Las cifras reflejan **los filtros activos** de la barra lateral.")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Sismos", f"{len(f):,}".replace(",", "."))
    m2.metric("Magnitud promedio", coma(f["magnitude"].mean()))
    m3.metric("Variación de la magnitud (desv. estándar)", coma(f["magnitude"].std()),
              help="Qué tanto se alejan, en promedio, las magnitudes de su promedio.")
    m4.metric("Profundidad promedio (km)", coma(f["depth"].mean(), 1))
    tabla = f[["anio", "tipo", "magnitude", "depth", "clase_prof", "estado", "latitude", "longitude"]].rename(
        columns={"anio": "Año", "tipo": "Tipo", "magnitude": "Magnitud", "depth": "Profundidad (km)",
                 "clase_prof": "Clase de profundidad", "estado": "Estado del dato", "latitude": "Latitud",
                 "longitude": "Longitud"})
    st.dataframe(tabla.sort_values("Magnitud", ascending=False), width="stretch", hide_index=True, height=380)
    st.download_button("Descargar los datos filtrados (CSV)", tabla.to_csv(index=False).encode("utf-8"),
                       "sismos_filtrados.csv", "text/csv")

# ------------------------------------------------------------------ visualizaciones
with tab_vis:
    st.header("Visualizaciones")
    st.caption("Se actualizan con los filtros de la barra lateral.")

    st.subheader("Mapa de los sismos")
    mapa = f[f["magnitude"] >= max(mag_min, 6.0)] if len(f) > 4000 else f
    if len(mapa) < len(f):
        st.caption(f"Para que el mapa sea legible se muestran los {len(mapa):,} sismos de magnitud 6,0 o más.".replace(",", "."))
    fig, ax = plt.subplots(figsize=(11, 4.8))
    for c in CLASES_PROF:
        g = mapa[mapa["clase_prof"] == c]
        ax.scatter(g["longitude"], g["latitude"], s=(g["magnitude"] - 5) ** 3 * 5, alpha=0.45, color=COLORES[c],
                   label=c, edgecolors="none")
    ax.set_xlim(-180, 180); ax.set_ylim(-90, 90)
    ax.set_xlabel("Longitud"); ax.set_ylabel("Latitud")
    ax.set_title("El tamaño del círculo indica la magnitud; el color, la profundidad", loc="left", fontweight="bold")
    ax.legend(loc="lower left", fontsize=8, markerscale=0.6)
    mostrar(fig)

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Sismos por año")
        por_anio = f.groupby("anio").size()
        fig, ax = plt.subplots(figsize=(6, 3.6))
        ax.fill_between(por_anio.index, por_anio.values, color="#99d5cf")
        ax.plot(por_anio.index, por_anio.values, color="#0f766e", lw=2)
        ax.set_xlabel("Año"); ax.set_ylabel("Cantidad de sismos")
        sns.despine()
        mostrar(fig)
        st.caption("El aumento no significa necesariamente más sismos: con los años, los instrumentos registran mejor.")
    with c2:
        st.subheader("¿Qué tan fuertes son?")
        fig, ax = plt.subplots(figsize=(6, 3.6))
        sns.histplot(f["magnitude"], bins=np.arange(5.5, f["magnitude"].max() + 0.2, 0.1), color="#475569", ax=ax)
        ax.set_xlabel("Magnitud"); ax.set_ylabel("Cantidad de sismos")
        sns.despine()
        mostrar(fig)
        st.caption("Los sismos más fuertes son muy pocos: la barra baja rápido hacia la derecha.")

    c3, c4 = st.columns(2)
    with c3:
        st.subheader("Magnitud según la profundidad")
        fig, ax = plt.subplots(figsize=(6, 3.8))
        sns.boxplot(data=f, x="clase_prof", y="magnitude", hue="clase_prof", palette=COLORES, legend=False,
                    order=[c for c in CLASES_PROF if c in set(f["clase_prof"])], ax=ax, fliersize=2)
        ax.set_xlabel(""); ax.set_ylabel("Magnitud")
        ax.set_xticks(ax.get_xticks()); ax.set_xticklabels([t.get_text().replace(" (", "\n(") for t in ax.get_xticklabels()], fontsize=8)
        sns.despine()
        mostrar(fig)
        st.caption("Las tres cajas están casi a la misma altura: la profundidad no determina la fuerza del sismo.")
    with c4:
        st.subheader("Sismos por década y tamaño")
        d = f.assign(decada=(f["anio"] // 10 * 10).astype(int),
                     fuerza=pd.cut(f["magnitude"], [5.5, 6, 7, 10], right=False,
                                   labels=["Moderado (5,5-5,9)", "Fuerte (6,0-6,9)", "Mayor (7 o más)"]))
        pv = d.pivot_table(index="decada", columns="fuerza", values="id", aggfunc="count", observed=False).fillna(0)
        fig, ax = plt.subplots(figsize=(6, 3.8))
        pv.plot(kind="bar", stacked=True, ax=ax, color=["#94a3b8", "#d97706", "#9f1239"], width=0.75)
        ax.set_xlabel("Década"); ax.set_ylabel("Cantidad de sismos")
        ax.legend(fontsize=8, title="")
        plt.setp(ax.get_xticklabels(), rotation=0)
        sns.despine()
        mostrar(fig)
        st.caption("La década de 1960 solo incluye 5 años de registro.")

# ------------------------------------------------------------------ validación estadística
with tab_val:
    st.header("Validación estadística")
    st.write("Esta comprobación viene de la Tarea 3 y se calcula sobre **todo el catálogo** (no cambia con los filtros).")
    ma, mr, na, nr, t, p = prueba_global(df)
    st.subheader("La pregunta")
    st.write("Los registros marcados como *automáticos* tienen una magnitud promedio un poco mayor que los *revisados*. "
             "¿Es una diferencia real o pudo darse por casualidad?")
    v1, v2, v3 = st.columns(3)
    v1.metric("Magnitud promedio · automáticos", coma(ma, 3), help=f"{na:,} registros".replace(",", "."))
    v2.metric("Magnitud promedio · revisados", coma(mr, 3), help=f"{nr:,} registros".replace(",", "."))
    v3.metric("Diferencia", coma(ma - mr, 3))
    fig, ax = plt.subplots(figsize=(7, 2.6))
    sns.kdeplot(df.loc[df["status"] == "Reviewed", "magnitude"], ax=ax, fill=True, color="#0f766e", label="Revisados", clip=(5.5, 8))
    sns.kdeplot(df.loc[df["status"] == "Automatic", "magnitude"], ax=ax, fill=True, color="#d97706", label="Automáticos", clip=(5.5, 8))
    ax.set_xlabel("Magnitud"); ax.set_ylabel("")
    ax.set_yticks([]); ax.legend()
    sns.despine(left=True)
    mostrar(fig)
    st.subheader("¿Qué dice la prueba?")
    st.success(f"**La diferencia es real y no es casualidad** (prueba t de Welch: t = {coma(t, 1)}; "
               f"la probabilidad de verla por azar es prácticamente cero).")
    st.subheader("Pero cuidado con la conclusión")
    st.write("Que la diferencia exista **no significa que el procesamiento automático \"infle\" la magnitud**. "
             "Los registros automáticos son sobre todo de los años 60 y 70, cuando solo se anotaban con seguridad los "
             "sismos más grandes. Es decir, la diferencia se explica por *la época*, no por el método. "
             "Además, los sismos de una misma serie (por ejemplo, las réplicas) no son independientes, "
             "así que la prueba tiende a verse más contundente de lo que realmente es.")

# ------------------------------------------------------------------ acerca
with tab_acerca:
    st.header("Acerca del análisis")
    st.markdown("""
**Datos.** *Significant Earthquakes, 1965-2016*: catálogo del USGS publicado en Kaggle con 23.412 sismos de magnitud 5,5 o mayor.
El archivo `sismos.csv` de este repositorio conserva las columnas necesarias para el tablero.

**Origen.** Este tablero no es un análisis nuevo: comunica, para un público no especializado, el análisis exploratorio de la Tarea 3.

**Limitaciones.**
- Solo hay sismos de magnitud 5,5 o más; los pequeños no están.
- La cantidad y calidad de las mediciones cambia con los años y con las redes de estaciones.
- Se mezclan varias escalas de magnitud que no son estrictamente equivalentes.
- El archivo no trae el nombre del lugar, solo coordenadas.

**Clases de profundidad usadas:** superficial (menos de 70 km), intermedia (70 a 300 km) y profunda (300 km o más).

**Autora:** Silkis Neira · Grupo 3 · Programación para el análisis de datos · UNAD · diciembre de 2026.
""")
