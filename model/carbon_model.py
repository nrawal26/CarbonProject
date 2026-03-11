from data_sources.eia import EIA_EMISSION_FACTORS

def compute_carbon_intensity(generation):

    total_emissions = 0
    total_generation = 0

    for source, energy in generation.items():

        ef = EIA_EMISSION_FACTORS.get(source, 0)

        total_emissions += energy * ef
        total_generation += energy

    if total_generation == 0:
        return 0

    return total_emissions / total_generation