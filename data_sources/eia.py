import requests
from config import EIA_API_KEY

# Only include CAISO balancing authorities
CAISO_RESPONDENTS = ["BANC", "CAL"]

# Emission factors in gCO2/kWh
EIA_EMISSION_FACTORS = {
    "COL": 820, "NG": 490, "SUN": 40,
    "WND": 12, "WAT": 24, "NUC": 12,
    "GEO": 45, "OIL": 650,
}

def get_generation_mix():
    """
    Fetch the latest hourly generation for CAISO respondents from EIA API.
    Returns a list of dicts: [{"fuel": fuel, "generation": value, "ef": emission_factor}, ...]
    """
    url = "https://api.eia.gov/v2/electricity/rto/fuel-type-data/data/"
    params = {
        "api_key": EIA_API_KEY,
        "frequency": "hourly",
        "data[]": ["value"],
        "sort[0][column]": "period",
        "sort[0][direction]": "desc",
        "length": 24  # last 24 hours
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
    except requests.RequestException as e:
        print("EIA API request failed:", e)
        return []

    raw_data = response.json().get("response", {}).get("data", [])
    if not raw_data:
        print("DEBUG EIA Raw Data: []")
        return []

    # Filter to CAISO respondents only
    caiso_data = [row for row in raw_data if row["respondent"] in CAISO_RESPONDENTS]
    if not caiso_data:
        print("DEBUG EIA CAISO Data: []")
        return []

    # Find the latest period
    latest_period = max(row["period"] for row in caiso_data)

    generation_mix = []
    for row in caiso_data:
        if row["period"] != latest_period:
            continue
        fuel = row.get("fueltype")
        gen = float(row.get("value", 0))
        ef = EIA_EMISSION_FACTORS.get(fuel, 0)
        generation_mix.append({"fuel": fuel, "generation": gen, "ef": ef})

    print(f"DEBUG EIA Latest CAISO Data Count: {len(generation_mix)}")
    return generation_mix


def compute_carbon_intensity_from_generation(generation_mix):
    """
    Compute carbon intensity (gCO2/kWh) from a generation mix.
    """
    total_gen = sum(row["generation"] for row in generation_mix)
    total_co2 = sum(row["generation"] * row["ef"] for row in generation_mix)

    return round(total_co2 / total_gen, 2) if total_gen else None


if __name__ == "__main__":
    mix = get_generation_mix()
    print("Latest Generation Mix:", mix)
    ci = compute_carbon_intensity_from_generation(mix)
    print("EIA Carbon Intensity (gCO2/kWh):", ci)