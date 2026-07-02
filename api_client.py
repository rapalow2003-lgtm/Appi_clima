import requests

def obtener_clima_api(ciudad, lat, lon):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            current = data["current_weather"]
            
            return {
                "ciudad": ciudad,
                "temperatura": current["temperature"],
                "viento": current["windspeed"],
                "condicion": f"Code {current['weathercode']}",
                "fecha_consulta": current["time"]
            }
        return None
    except Exception:
        return None