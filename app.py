import streamlit as st
import pandas as pd

from api_client import obtener_clima_api

st.set_page_config(page_title="API-STREAMLIT", page_icon="🌤️", layout="wide")

# Inicializar el historial en la memoria de la sesión si no existe
if "historial" not in st.session_state:
    st.session_state.historial = []

st.title("API-STREAMLIT - Walter Rápalo")
st.write("Esta aplicación permite obtener datos climáticos en tiempo real consumiendo una API pública.")

menu = st.sidebar.selectbox(
    "Seleccione una opción",
    [
        "Inicio",
        "Consumir API",
        "Ver el Historial",
        "Buscar Ciudades",
        "Eliminar los datos"
    ] 
)

if menu == "Inicio":
    st.header("Bienvenido a la aplicación API-STREAMLIT")
    st.write("Esta aplicación consume la API de Open-Meteo para mostrar el estado del tiempo actual.")
    st.info("Seleccione una opción en el menú lateral para comenzar a usar la aplicación.")
    
elif menu == "Consumir API":
    st.header("Consumir API pública de Meteorología")
    st.write("API utilizada:")
    st.code("https://api.open-meteo.com/v1/forecast")
    
    # Listado de ciudades directo en el código
    ciudades = {
        "Tegucigalpa": {"lat": 14.0818, "lon": -87.2068},
        "Madrid": {"lat": 40.4168, "lon": -3.7038},
        "Ciudad de México": {"lat": 19.4326, "lon": -99.1332},
        "Buenos Aires": {"lat": -34.6037, "lon": -58.3816},
        "Bogotá": {"lat": 4.7110, "lon": -74.0721},
        "Santiago": {"lat": -33.4489, "lon": -70.6693}
    }
    
    ciudad_sel = st.selectbox("Seleccione una ciudad:", list(ciudades.keys()))
    
    if st.button("Obtener clima actual de la API"):
        lat = ciudades[ciudad_sel]["lat"]
        lon = ciudades[ciudad_sel]["lon"]
        
        datos_clima = obtener_clima_api(ciudad_sel, lat, lon)
        
        if datos_clima:
            st.session_state.historial.append(datos_clima)
            st.success(f"¡Datos de {ciudad_sel} obtenidos correctamente!")
            
            # Elementos visuales (Métricas en columnas)
            col1, col2, col3 = st.columns(3)
            col1.metric("Temperatura", f"{datos_clima['temperatura']} °C")
            col2.metric("Velocidad Viento", f"{datos_clima['viento']} km/h")
            col3.metric("Código del Clima", datos_clima['condicion'])
            
            st.json(datos_clima)
        else:
            st.error("No se pudieron obtener los datos de la API.")
            
elif menu == "Ver el Historial":
    st.header("Historial de Consultas de la Sesión")
    df = pd.DataFrame(st.session_state.historial)
    
    if df.empty:
        st.warning("El historial está vacío. Primero consuma la API.")
    else:
        st.dataframe(df, use_container_width=True)
        col1, col2 = st.columns(2)
        col1.metric("Total consultas", len(df))
        col2.metric("Ciudades distintas", df["ciudad"].nunique())

elif menu == "Buscar Ciudades":
    st.header("Buscar consultas en el historial")
    df = pd.DataFrame(st.session_state.historial)
    
    if df.empty:
        st.warning("No hay datos guardados en esta sesión.")
    else:
        nombre = st.text_input("Ingrese el nombre de la ciudad a buscar")
        if nombre:
            resultado = df[df["ciudad"].str.contains(nombre, case=False, na=False)]
            if resultado.empty:
                st.error("No se encontraron coincidencias.")
            else:
                st.success("Resultado encontrado.")
                st.dataframe(resultado, use_container_width=True)

elif menu == "Eliminar los datos":
    st.header("Limpiar historial de la sesión")
    st.warning("Esta acción vaciará el historial acumulado en esta pestaña.")
    if st.button("Eliminar todos los datos"):
        st.session_state.historial = []
        st.success("Datos eliminados correctamente.")