"""Generate exact record-feasibility thresholds for the declared candidate set."""

from __future__ import annotations

import csv
from pathlib import Path

try:
    from .record_window import (
        effective_capacity,
        minimum_driving_separation,
        support_fraction_floor,
    )
except ImportError:  # Direct-script execution.
    from record_window import (
        effective_capacity,
        minimum_driving_separation,
        support_fraction_floor,
    )


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "results" / "record_window_certificates.csv"

CANDIDATES = [
    ("TriH", 9.14, "source-reported theoretical humid-DAC ceiling"),
    ("TAME", 12.799, "calculated dry pairwise-carbamate ceiling"),
    ("TAMM", 15.1273, "calculated dry pairwise-carbamate ceiling"),
    (
        "tris(aminomethyl)methane",
        14.539,
        "calculated dry pairwise-carbamate ceiling",
    ),
    (
        "poly(methylene amine), repeat basis",
        17.216,
        "formal repeat-unit dry pairwise-carbamate ceiling",
    ),
]

TARGETS = [
    ("reported true-air uptake value", 5.1, "uptake; not asserted as working capacity"),
    (
        "reported humid electric-swing uptake value",
        6.57,
        "dynamic uptake; not asserted as released working capacity",
    ),
    (
        "reported humid-DAC breakthrough uptake value",
        8.9,
        "dynamic breakthrough uptake; not asserted as released working capacity",
    ),
    ("prospective late-cycle released-capacity target", 9.8, "hypothetical design target"),
]


def main() -> None:
    rows = []
    for candidate, neat_ceiling, ceiling_basis in CANDIDATES:
        for target_name, target, observable_basis in TARGETS:
            if target >= neat_ceiling:
                rows.append(
                    {
                        "candidate": candidate,
                        "neat_ceiling_mmol_g": neat_ceiling,
                        "candidate_ceiling_basis": ceiling_basis,
                        "target": target_name,
                        "target_mmol_g": target,
                        "observable_basis": observable_basis,
                        "ideal_ceiling_status": "excluded by declared neat ceiling",
                        "illustrative_95pct_recovery_90pct_retention_status": (
                            "excluded by declared neat ceiling"
                        ),
                        "illustrative_effective_ceiling_mmol_g": "",
                        "ideal_minimum_log_odds_separation": "",
                        "durability_adjusted_minimum_log_odds_separation": "",
                        "minimum_active_fraction_95pct_recovery_90pct_retention": "",
                    }
                )
                continue
            effective = effective_capacity(
                neat_ceiling, product_recovery=0.95, late_cycle_retention=0.90
            )
            active_floor = ""
            durability_separation = ""
            if target < effective:
                active_floor = support_fraction_floor(
                    target,
                    neat_ceiling,
                    product_recovery=0.95,
                    late_cycle_retention=0.90,
                )
                durability_separation = minimum_driving_separation(target, effective)
            rows.append(
                {
                    "candidate": candidate,
                    "neat_ceiling_mmol_g": neat_ceiling,
                    "candidate_ceiling_basis": ceiling_basis,
                    "target": target_name,
                    "target_mmol_g": target,
                    "observable_basis": observable_basis,
                    "ideal_ceiling_status": "not excluded by declared neat ceiling",
                    "illustrative_95pct_recovery_90pct_retention_status": (
                        "not excluded by declared ceiling and durability factors"
                        if target < effective
                        else "impossible after declared durability factors"
                    ),
                    "illustrative_effective_ceiling_mmol_g": effective,
                    "ideal_minimum_log_odds_separation": minimum_driving_separation(
                        target, neat_ceiling
                    ),
                    "durability_adjusted_minimum_log_odds_separation": durability_separation,
                    "minimum_active_fraction_95pct_recovery_90pct_retention": active_floor,
                }
            )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} rows to {OUTPUT}")


if __name__ == "__main__":
    main()
