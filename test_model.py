from data_sources.eia import get_generation_mix, compute_carbon_intensity_from_generation
from data_sources.electricity_maps import get_carbon_intensity as get_em_ci
from model.smoothing import smooth_ci
from controller.decision_engine import decide_power_level

def test_model_once():
    # 1. Fetch generation mix from EIA
    generation_mix = get_generation_mix()
    print("Generation Mix:", generation_mix)

    # 2. Compute model CI from generation
    model_ci = compute_carbon_intensity_from_generation(generation_mix)
    print("Model CI (gCO2/kWh):", model_ci)

    # 3. Smooth CI
    smoothed_ci = smooth_ci(model_ci)
    print("Smoothed CI:", smoothed_ci)

    # 4. Make decision
    decision = decide_power_level(smoothed_ci)
    print("Decision:", decision)

    # 5. Compare with ElectricityMaps CI
    reference_em = get_em_ci()
    print("ElectricityMaps CI:", reference_em)

if __name__ == "__main__":
    test_model_once()