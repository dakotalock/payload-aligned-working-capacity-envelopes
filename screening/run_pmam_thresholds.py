"""Generate exact candidate thresholds and an explicitly idealized pKa screen."""

import csv
from pathlib import Path

from pmam_candidate import PMAmArchitecture, ideal_aqueous_bicarbonate_occupancy


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"


def main() -> None:
    RESULTS.mkdir(exist_ok=True)
    architectures = {
        "uncrosslinked_PMA_m": PMAmArchitecture(),
        "2molpct_light_bridge": PMAmArchitecture(
            crosslinkers_per_repeat=0.02,
            sites_consumed_per_crosslinker=2.0,
            retained_crosslinker_mass=57.07,
        ),
    }
    benchmarks = {"true_air_2023": 5.1, "cyclic_2026": 6.57, "TriH_raw_2025": 8.9, "LiOH_reactive_2025": 18.4}

    with (RESULTS / "pmam_capacity_thresholds.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["architecture", "binding_mode", "max_mmol_g", "benchmark", "benchmark_mmol_g", "required_site_occupancy"])
        for name, architecture in architectures.items():
            for mode, stoich in (("dry_ammonium_carbamate", 0.5), ("humid_bicarbonate_or_carbamic_acid", 1.0)):
                maximum = architecture.maximum_mmol_g(stoich)
                for benchmark, value in benchmarks.items():
                    writer.writerow([name, mode, f"{maximum:.6f}", benchmark, value, f"{architecture.occupancy_to_beat(value, stoich):.6f}"])

    with (RESULTS / "ideal_film_basicity_screen.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["pKa_BH", "effective_site_M", "ideal_occupancy_at_400ppm"])
        for pka in (9.0, 10.0, 11.0, 12.0, 13.0, 13.6):
            for site_m in (1.0, 5.0, 10.0, 20.0):
                writer.writerow([pka, site_m, f"{ideal_aqueous_bicarbonate_occupancy(pka, site_m):.6f}"])

    print("wrote PMAm threshold screens")


if __name__ == "__main__":
    main()

