"""Write the deterministic initial capacity screen."""

import csv
from pathlib import Path

from capacity_screen import declared_candidates


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "results" / "stoichiometric_capacity_screen.csv"


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    candidates = sorted(
        declared_candidates(), key=lambda candidate: candidate.mmol_per_g, reverse=True
    )
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "candidate",
                "mechanism",
                "mmol_CO2_per_g_upper_bound",
                "g_CO2_per_g_upper_bound",
                "status",
                "fatal_or_unresolved_gate",
            ]
        )
        for candidate in candidates:
            writer.writerow(
                [
                    candidate.name,
                    candidate.mechanism,
                    f"{candidate.mmol_per_g:.6f}",
                    f"{candidate.grams_co2_per_gram:.6f}",
                    candidate.status,
                    candidate.fatal_gate,
                ]
            )
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

