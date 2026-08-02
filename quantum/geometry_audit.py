"""Connectivity sanity checks for optimized molecular surrogate geometries."""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np
from ase.io import read
from rdkit import Chem


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "quantum" / "results" / "molecular_state_energies.csv"
OUTPUT = ROOT / "quantum" / "results" / "geometry_audit.csv"


def audit_row(row: dict[str, str]) -> dict[str, object]:
    molecule = Chem.AddHs(Chem.MolFromSmiles(row["smiles"]))
    atoms = read(ROOT / row["best_xyz"])
    if molecule.GetNumAtoms() != len(atoms):
        raise ValueError(f"atom-count mismatch for {row['candidate']} {row['state']}")
    positions = atoms.get_positions()
    bonded_distances = []
    bonded_pairs = set()
    for bond in molecule.GetBonds():
        first = bond.GetBeginAtomIdx()
        second = bond.GetEndAtomIdx()
        bonded_pairs.add(tuple(sorted((first, second))))
        bonded_distances.append(float(np.linalg.norm(positions[first] - positions[second])))
    nonbonded = []
    for first in range(len(atoms)):
        for second in range(first + 1, len(atoms)):
            if (first, second) in bonded_pairs:
                continue
            nonbonded.append(float(np.linalg.norm(positions[first] - positions[second])))
    maximum_bond = max(bonded_distances)
    minimum_bond = min(bonded_distances)
    minimum_nonbonded = min(nonbonded) if nonbonded else float("nan")
    return {
        "candidate": row["candidate"],
        "state": row["state"],
        "environment": row["environment"],
        "minimum_declared_bond_angstrom": minimum_bond,
        "maximum_declared_bond_angstrom": maximum_bond,
        "minimum_nonbonded_distance_angstrom": minimum_nonbonded,
        "connectivity_sanity_pass": (
            minimum_bond > 0.65
            and maximum_bond < 2.05
            and (not nonbonded or minimum_nonbonded > 0.65)
        ),
        "scope": "geometric sanity only; bond order and reaction mechanism not validated",
    }


def main() -> None:
    with INPUT.open(encoding="utf-8", newline="") as handle:
        rows = [audit_row(row) for row in csv.DictReader(handle)]
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    failures = [row for row in rows if not row["connectivity_sanity_pass"]]
    print(f"wrote {OUTPUT}; failures={len(failures)}")
    for row in failures:
        print(row)


if __name__ == "__main__":
    main()

