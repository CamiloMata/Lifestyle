import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(
    page_title="Dashboard de Salud del Sueño",
    page_icon="🌙",
    layout="wide"
)

# --- 1. Carga de Datos ---
@st.cache_data
def load_data():
    # Cargar el archivo CSV
    df = pd.read_csv("Sleep_health_and_lifestyle_dataset.csv")
    
    # Limpieza básica: Llenar nulos en 'Sleep Disorder' con 'None' si existen
    if 'Sleep Disorder' in df.columns:
        df['Sleep Disorder'] = df['Sleep Disorder'].fillna('None')
    
    return df

df = load_data()

# --- 2. Barra Lateral y Filtros ---
st.sidebar.header("Configuración")

# Opción para seleccionar género, incluyendo "All Genders"
gender_options = ["All Genders"] + list(df["Gender"].unique())
selected_gender = st.sidebar.selectbox("Filtrar por Género:", gender_options)

# Lógica de filtrado
if selected_gender == "All Genders":
    df_filtered = df
else:
    df_filtered = df[df["Gender"] == selected_gender]

# --- 3. Título y KPIs (Etiquetas informativas) ---
st.title(f"📊 Análisis de Salud del Sueño y Estilo de Vida")
st.markdown(f"**Vista actual:** {selected_gender} | **Total de registros:** {len(df_filtered)}")

st.markdown("---")

# Columnas para métricas (KPIs)
col1, col2, col3, col4 = st.columns(4)

with col1:
    avg_age = df_filtered["Age"].mean()
    st.metric("Edad Promedio", f"{avg_age:.1f} años")

with col2:
    avg_sleep = df_filtered["Sleep Duration"].mean()
    st.metric("Duración Sueño Promedio", f"{avg_sleep:.2f} hrs")

with col3:
    avg_quality = df_filtered["Quality of Sleep"].mean()
    st.metric("Calidad Sueño (1-10)", f"{avg_quality:.1f}")

with col4:
    avg_stress = df_filtered["Stress Level"].mean()
    st.metric("Nivel Estrés Promedio", f"{avg_stress:.1f}")

st.markdown("---")

# --- 4. Visualizaciones ---

# Fila 1: Ocupación y BMI
c1, c2 = st.columns((3, 2))

with c1:
    st.subheader("💤 Duración del Sueño por Ocupación")
    # Agrupamos por ocupación para obtener el promedio de sueño
    occup_data = df_filtered.groupby("Occupation")["Sleep Duration"].mean().reset_index().sort_values(by="Sleep Duration")
    
    fig_occup = px.bar(
        occup_data, 
        x="Sleep Duration", 
        y="Occupation", 
        orientation='h',
        color="Sleep Duration",
        color_continuous_scale="Blues",
        text_auto='.2f',
        title="Promedio de horas de sueño según la profesión"
    )
    st.plotly_chart(fig_occup, use_container_width=True)

with c2:
    st.subheader("⚖️ Distribución por BMI")
    # Gráfico de pastel (Donut chart) para BMI Category
    fig_bmi = px.pie(
        df_filtered, 
        names="BMI Category", 
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Pastel,
        title="Proporción de Categorías BMI"
    )
    st.plotly_chart(fig_bmi, use_container_width=True)

# Fila 2: Tendencia de Desórdenes y Edad
c3, c4 = st.columns((3, 2))

with c3:
    st.subheader("📈 Tendencia de Trastornos del Sueño por Edad")
    # Agrupamos por Edad y Tipo de Desorden para ver la evolución
    disorder_trend = df_filtered.groupby(["Age", "Sleep Disorder"]).size().reset_index(name="Count")
    
    fig_trend = px.line(
        disorder_trend, 
        x="Age", 
        y="Count", 
        color="Sleep Disorder", 
        markers=True,
        title="Evolución de trastornos del sueño a través de la edad"
    )
    st.plotly_chart(fig_trend, use_container_width=True)

with c4:
    st.subheader("🎂 Distribución de Edades")
    fig_age = px.histogram(
        df_filtered, 
        x="Age", 
        nbins=15,
        color_discrete_sequence=["#636EFA"],
        title="Frecuencia de edades en el grupo seleccionado"
    )
    fig_age.update_layout(bargap=0.1)
    st.plotly_chart(fig_age, use_container_width=True)

# --- 5. Tabla Final ---
st.markdown("---")
st.subheader("📋 Detalle de los Datos")

# Ordenar por Age ascendente como solicitado
df_display = df_filtered.sort_values(by="Age", ascending=True)

st.dataframe(
    df_display,
    use_container_width=True,
    hide_index=True
)