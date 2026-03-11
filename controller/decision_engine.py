def decide_power_level(carbon_score):

    if carbon_score > 300:
        return "LOW_POWER"

    if carbon_score > 200:
        return "MEDIUM_POWER"

    return "FULL_POWER"