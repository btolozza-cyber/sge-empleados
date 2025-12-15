from auxiliares import config
import requests

def obtener_datos_api(url: str):
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Error al obtener datos de la API: {response.status_code}")
