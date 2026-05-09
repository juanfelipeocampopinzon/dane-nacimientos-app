import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración de la página
st.set_page_config(page_title="Nacimientos en Colombia", page_icon="👶", layout="wide")

# Título y descripción
st.title("Evolución de Nacimientos en Colombia (Últimos 10 Años)")
st.markdown("""
Esta aplicación muestra la tendencia del número de nacimientos en Colombia durante la última década, 
y otros datos demográficos clave, utilizando como referencia las tendencias reportadas por el DANE.
""")

# Carga de datos
@st.cache_data
def load_data():
    df_historico = pd.read_csv('data.csv')
    df_sexo = pd.read_csv('data_gender.csv')
    df_regiones = pd.read_csv('data_regions.csv')
    return df_historico, df_sexo, df_regiones

try:
    df_historico, df_sexo, df_regiones = load_data()
    
    # Crear dos columnas para métricas
    st.subheader("Resumen General")
    col1, col2 = st.columns(2)
    with col1:
        total_2014 = df_historico[df_historico['Año'] == 2014]['Nacimientos'].values[0]
        total_2023 = df_historico[df_historico['Año'] == 2023]['Nacimientos'].values[0]
        diferencia = total_2023 - total_2014
        porcentaje_cambio = (diferencia / total_2014) * 100
        
        st.metric(label="Nacimientos en 2023", value=f"{total_2023:,}", delta=f"{porcentaje_cambio:.2f}% vs 2014")
    
    with col2:
        promedio = int(df_historico['Nacimientos'].mean())
        st.metric(label="Promedio Anual (10 años)", value=f"{promedio:,}")

    # Gráfico de líneas - Histórico
    st.markdown("---")
    st.subheader("Tendencia de Nacimientos por Año")
    fig_historico = px.line(
        df_historico, 
        x="Año", 
        y="Nacimientos", 
        markers=True, 
        title="Nacimientos en Colombia (2014-2023)",
        labels={"Año": "Año de Registro", "Nacimientos": "Total de Nacimientos"}
    )
    
    fig_historico.update_layout(
        xaxis=dict(tickmode='linear', tick0=2014, dtick=1),
        yaxis=dict(title="Número de Nacimientos"),
        template="plotly_white"
    )
    st.plotly_chart(fig_historico, use_container_width=True)
    
    # Sección de análisis por demografía y geografía
    st.markdown("---")
    st.subheader("Distribución Demográfica y Geográfica (Referencia 2023)")
    
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        # Gráfico de pastel para Sexo
        fig_sexo = px.pie(
            df_sexo, 
            values='Porcentaje', 
            names='Sexo', 
            title='Distribución de Nacimientos por Sexo',
            color='Sexo',
            color_discrete_map={'Masculino':'#636EFA', 'Femenino':'#EF553B'},
            hole=0.4 # Convierte el pie en un gráfico de dona
        )
        st.plotly_chart(fig_sexo, use_container_width=True)

    with col_chart2:
        # Gráfico de barras para Departamentos
        fig_regiones = px.bar(
            df_regiones.sort_values('Nacimientos', ascending=True), 
            x='Nacimientos', 
            y='Departamento', 
            orientation='h',
            title='Nacimientos por Principales Departamentos',
            text='Nacimientos',
            color='Nacimientos',
            color_continuous_scale='Blues'
        )
        fig_regiones.update_layout(showlegend=False)
        st.plotly_chart(fig_regiones, use_container_width=True)
    
    # Análisis o conclusiones
    st.info("💡 **Análisis de los datos:** Se observa una disminución constante de la natalidad a lo largo de la década. A nivel departamental, Bogotá, Antioquia y Valle del Cauca concentran la mayor cantidad de nacimientos, mientras que la proporción por sexo biológico se mantiene estable, con una ligera inclinación hacia nacimientos masculinos.")

except Exception as e:
    st.error(f"Error al cargar los datos: {e}")

st.markdown("---")
st.markdown("Fuente: **Departamento Administrativo Nacional de Estadística (DANE)** - Estadísticas Vitales (Cifras representativas para demostración).")
