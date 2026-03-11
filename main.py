import time

from data_sources.eia import get_carbon_intensity  # EIA CAISO-like data
from data_sources.electricity_maps import get_carbon_intensity as get_em_ci

from model.smoothing import smooth_ci
from controller.decision_engine import decide_power_level


def main():
    while True:
        # EIA generation-based carbon intensity (model input)
        model_ci = get_carbon_intensity()

        # ElectricityMaps reference CI
        reference_ci = get_em_ci()

        if model_ci is None:
            print("EIA data unavailable. Skipping this iteration.")
            time.sleep(600)
            continue

        # Smoothing
        smoothed_ci = smooth_ci(model_ci)

        # Make decision
        decision = decide_power_level(smoothed_ci)

        print("Model CI:", model_ci)
        print("Smoothed CI:", smoothed_ci)
        print("ElectricityMaps CI:", reference_ci)
        print("Decision:", decision)

        time.sleep(600)


if __name__ == "__main__":
    main()