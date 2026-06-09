import requests

URL = "https://api.exchangerate-api.com/v4/latest/USD"

def buscar_cotacao():

    response = requests.get(URL, timeout=20)

    response.raise_for_status()

    dados = response.json()

    return {
        "moeda": "USD",
        "valor": dados["rates"]["BRL"]
    }