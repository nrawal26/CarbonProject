import requests
from config import ELECTRICITYMAPS_API_KEY

ZONE = "US-CAL-CISO"

def get_carbon_intensity():

    headers = {"auth-token": ELECTRICITYMAPS_API_KEY}

    url = f"https://api.electricitymaps.com/v3/carbon-intensity/latest?zone={ZONE}"

    response = requests.get(url, headers=headers)

    data = response.json()

    print("DEBUG RESPONSE:", data)   # add this line

    return data["carbonIntensity"]