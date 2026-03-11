import requests

def get_generation_mix():

    url = "https://api.caiso.com/api/marketdata/generation"

    r = requests.get(url)

    data = r.json()

    generation = {
        "solar": data["solar"],
        "wind": data["wind"],
        "hydro": data["hydro"],
        "gas": data["gas"]
    }

    return generation