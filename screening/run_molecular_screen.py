import csv
from pathlib import Path

from molecular_phase_change_screen import candidates


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "results" / "molecular_phase_change_screen.csv"
BENCHMARKS = {"true_air_2023": 5.1, "cyclic_2026": 6.57, "TriH_raw_2025": 8.9, "LiOH_reactive_2025": 18.4}


def main() -> None:
    OUTPUT.parent.mkdir(exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow([
            "candidate", "formula", "dry_carbamate_limit_mmol_g",
            "humid_monovalent_limit_mmol_g", "benchmark", "benchmark_mmol_g",
            "dry_utilization_needed", "humid_utilization_needed",
            "readiness", "prior_CO2_use",
        ])
        for candidate in candidates():
            for benchmark, value in BENCHMARKS.items():
                writer.writerow([
                    candidate.name,
                    candidate.formula,
                    f"{candidate.dry_carbamate_limit_mmol_g:.6f}",
                    f"{candidate.humid_monovalent_limit_mmol_g:.6f}",
                    benchmark,
                    value,
                    f"{candidate.utilization_needed(value):.6f}",
                    f"{candidate.utilization_needed(value, humid=True):.6f}",
                    candidate.physical_readiness,
                    candidate.prior_co2_use,
                ])
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

