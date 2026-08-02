"""Attach geometry-validity status to molecular surrogate reaction energies."""

from __future__ import annotations

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REACTIONS = ROOT / "quantum" / "results" / "molecular_surrogate.csv"
AUDIT = ROOT / "quantum" / "results" / "geometry_audit.csv"
OUTPUT = ROOT / "quantum" / "results" / "validated_molecular_surrogate.csv"


def main() -> None:
    with AUDIT.open(encoding="utf-8", newline="") as handle:
        passed = {
            (row["candidate"], row["state"], row["environment"]):
            row["connectivity_sanity_pass"] == "True"
            for row in csv.DictReader(handle)
        }
    with REACTIONS.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    output = []
    for row in rows:
        candidate = row["candidate"]
        environment = row["environment"]
        product_pass = passed[(candidate, row["product_state"], environment)]
        unloaded_pass = passed[(candidate, "unloaded", environment)]
        valid = product_pass and unloaded_pass
        output.append(
            {
                **row,
                "geometry_valid": valid,
                "disposition": (
                    "retain as qualitative molecular surrogate"
                    if valid
                    else "reject: optimized geometry broke declared connectivity"
                ),
            }
        )
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(output[0]))
        writer.writeheader()
        writer.writerows(output)
    print(f"wrote {OUTPUT}")


if __name__ == "__main__":
    main()

