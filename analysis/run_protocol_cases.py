"""Generate reproducible theorem illustrations and inverse certificates."""

from __future__ import annotations

import csv
import sys
from math import atanh, exp, tanh
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from certification.payload_envelope import (
    fixed_baseline_working,
    multicomponent_payload_upper,
    polytope_edge_upper,
)
from certification.protocol_width import kinetic_attenuation, protocol_width


RESULTS = ROOT / "results"


def alignment_cases() -> None:
    rows = []
    payloads = [0.0, 0.0, 1.0]
    decoupled_states = [[0.0, 0.0], [0.0, 4.0], [1.0, 0.0]]
    coupled_states = [[0.0, 0.0], [0.0, 4.0], [1.0, 2.0]]
    for index in range(81):
        water_change = index / 20.0
        protocol = [2.0, water_change]
        for label, states in (
            ("water_only_state", decoupled_states),
            ("water_coupled_carbon_state", coupled_states),
        ):
            width = protocol_width(states, protocol)
            rows.append(
                {
                    "case": label,
                    "delta_log_co2_activity": protocol[0],
                    "delta_log_water_activity": protocol[1],
                    "coarse_width": width,
                    "coarse_capacity_upper_fraction": tanh(width / 4.0),
                    "payload_aware_upper_fraction": multicomponent_payload_upper(
                        payloads, states, protocol
                    ),
                }
            )
    path = RESULTS / "payload_alignment_cases.csv"
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def finite_cycle_cases() -> None:
    rows = []
    for adsorption_index in range(21):
        for regeneration_index in range(21):
            adsorption_exposure = adsorption_index / 4.0
            regeneration_exposure = regeneration_index / 4.0
            factor = kinetic_attenuation(
                1.0, adsorption_exposure, 1.0, regeneration_exposure
            )
            rows.append(
                {
                    "dimensionless_adsorption_exposure": adsorption_exposure,
                    "dimensionless_regeneration_exposure": regeneration_exposure,
                    "periodic_cycle_attenuation": factor,
                }
            )
    path = RESULTS / "finite_cycle_attenuation.csv"
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def inverse_cases() -> None:
    cases = [
        {
            "case": "TriH reported humid uptake relative to reported ceiling",
            "target_mmol_g": 8.9,
            "ceiling_mmol_g": 9.14,
            "interpretation": "inverse equilibrium endpoint contrast; not a released-capacity claim",
        },
        {
            "case": "TAMM prospective target, ideal neat ceiling",
            "target_mmol_g": 9.8,
            "ceiling_mmol_g": 15.127334336779846,
            "interpretation": "hypothetical design threshold only",
        },
        {
            "case": "TAMM prospective target, 95% recovery and 90% retention",
            "target_mmol_g": 9.8,
            "ceiling_mmol_g": 12.933870857946768,
            "interpretation": "hypothetical durability-adjusted threshold only",
        },
    ]
    for row in cases:
        fraction = row["target_mmol_g"] / row["ceiling_mmol_g"]
        separation = 4.0 * atanh(fraction)
        row["target_fraction_of_ceiling"] = fraction
        row["minimum_log_likelihood_oscillation"] = separation
        row["minimum_likelihood_ratio_range"] = exp(separation)
    path = RESULTS / "inverse_protocol_certificates.csv"
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(cases[0]))
        writer.writeheader()
        writer.writerows(cases)


def constrained_baseline_case() -> None:
    payloads = [0.0, 0.0, 1.0]
    scores = [0.0, 6.0, 2.0]
    first = [0.180, 0.006, 0.814]
    second = [0.934, 0.002, 0.064]
    rows = [
        {
            "quantity": "unrestricted_class_envelope",
            "value": multicomponent_payload_upper(
                payloads,
                [[0.0, 0.0], [0.0, 4.0], [1.0, 0.0]],
                [2.0, 1.5],
            ),
        },
        {
            "quantity": "first_vertex_working",
            "value": fixed_baseline_working(payloads, scores, first),
        },
        {
            "quantity": "second_vertex_working",
            "value": fixed_baseline_working(payloads, scores, second),
        },
        {
            "quantity": "constrained_segment_maximum",
            "value": polytope_edge_upper(
                payloads, scores, [first, second], [(0, 1)]
            ),
        },
    ]
    path = RESULTS / "polytope_baseline_case.csv"
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    RESULTS.mkdir(parents=True, exist_ok=True)
    alignment_cases()
    finite_cycle_cases()
    inverse_cases()
    constrained_baseline_case()
    print("wrote protocol illustration tables")


if __name__ == "__main__":
    main()
