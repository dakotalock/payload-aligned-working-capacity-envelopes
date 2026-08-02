"""Auditable descriptor and stoichiometric screen for compact amines.

The script does not predict uptake.  It combines RDKit molecular descriptors
with declared reaction stoichiometries and exact record-window thresholds.
"""

from __future__ import annotations

import csv
import sys
from pathlib import Path

from rdkit import Chem
from rdkit.Chem import Crippen, Descriptors, Lipinski, rdMolDescriptors


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from certification.record_window import (  # noqa: E402
    effective_capacity,
    minimum_driving_separation,
    support_fraction_floor,
)


INPUT = ROOT / "design" / "candidate_library.csv"
OUTPUT = ROOT / "results" / "amine_descriptor_screen.csv"
TARGET = 9.8
CO2_MOLAR_MASS = 44.0095


def screen_row(row: dict[str, str]) -> dict[str, object]:
    molecule = Chem.MolFromSmiles(row["smiles"])
    if molecule is None:
        raise ValueError(f"invalid SMILES for {row['name']}")
    molar_mass = Descriptors.MolWt(molecule)
    dry_stoichiometry = float(row["dry_co2_per_molecule"])
    capture_nitrogens = int(row["capture_nitrogens"])
    dry_ceiling = 1000.0 * dry_stoichiometry / molar_mass
    formal_humid_ceiling = 1000.0 * capture_nitrogens / molar_mass
    effective_dry = effective_capacity(
        dry_ceiling, product_recovery=0.95, late_cycle_retention=0.90
    )

    if TARGET < dry_ceiling:
        ideal_minimum_separation = minimum_driving_separation(TARGET, dry_ceiling)
    else:
        ideal_minimum_separation = ""

    if TARGET < effective_dry:
        active_floor = support_fraction_floor(
            TARGET,
            dry_ceiling,
            product_recovery=0.95,
            late_cycle_retention=0.90,
        )
        durability_minimum_separation = minimum_driving_separation(
            TARGET, effective_dry
        )
    else:
        active_floor = ""
        durability_minimum_separation = ""

    return {
        **row,
        "canonical_smiles": Chem.MolToSmiles(molecule),
        "formula": rdMolDescriptors.CalcMolFormula(molecule),
        "molar_mass_g_mol": molar_mass,
        "dry_ceiling_mmol_g": dry_ceiling,
        "formal_humid_1to1_ceiling_mmol_g": formal_humid_ceiling,
        "effective_dry_ceiling_95pct_recovery_90pct_retention": effective_dry,
        "ideal_minimum_log_odds_separation_for_9p8": ideal_minimum_separation,
        "durability_adjusted_minimum_log_odds_separation_for_9p8": durability_minimum_separation,
        "minimum_active_fraction_for_9p8": active_floor,
        "h_bond_donors": Lipinski.NumHDonors(molecule),
        "h_bond_acceptors": Lipinski.NumHAcceptors(molecule),
        "rotatable_bonds": Lipinski.NumRotatableBonds(molecule),
        "tpsa_angstrom2": rdMolDescriptors.CalcTPSA(molecule),
        "clogp": Crippen.MolLogP(molecule),
        "not_excluded_by_ceiling_after_declared_durability": effective_dry > TARGET,
    }


def main() -> None:
    with INPUT.open(encoding="utf-8", newline="") as handle:
        rows = [screen_row(row) for row in csv.DictReader(handle)]
    rows.sort(key=lambda row: float(row["dry_ceiling_mmol_g"]), reverse=True)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"wrote {len(rows)} candidates to {OUTPUT}")


if __name__ == "__main__":
    main()
