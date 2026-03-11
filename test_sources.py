from data_sources.eia import get_carbon_intensity

ci = get_carbon_intensity()
print("EIA Carbon Intensity (gCO2/kWh):", ci)