"""Deterministic GFN2-xTB molecular surrogate calculations.

These isolated-molecule calculations are a chemical plausibility screen only.
They omit crystal packing, nucleation, water stoichiometry, and solid-state
entropy and therefore cannot establish an adsorption equilibrium or a record.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from ase import Atoms
from ase.io import write
from ase.optimize import BFGS
from rdkit import Chem
from rdkit.Chem import AllChem, rdMolAlign, rdMolDescriptors
from tblite.ase import TBLite


ROOT = Path(__file__).resolve().parents[1]
SPECIES = ROOT / "quantum" / "species.csv"
WORK = ROOT / "quantum" / "results" / "work"
SUMMARY = ROOT / "quantum" / "results" / "molecular_surrogate.csv"
EV_TO_KJ_MOL = 96.4853321233


@dataclass(frozen=True)
class OptimizedConformer:
    conformer_id: int
    energy_ev: float
    converged: bool
    steps: int
    xyz_path: str


def _rdkit_atoms(molecule: Chem.Mol, conformer_id: int) -> Atoms:
    conformer = molecule.GetConformer(conformer_id)
    positions = np.array(
        [list(conformer.GetAtomPosition(index)) for index in range(molecule.GetNumAtoms())]
    )
    return Atoms(
        symbols=[atom.GetSymbol() for atom in molecule.GetAtoms()],
        positions=positions,
    )


def generate_conformers(smiles: str, count: int, seed: int) -> tuple[Chem.Mol, list[int]]:
    molecule = Chem.AddHs(Chem.MolFromSmiles(smiles))
    if molecule is None:
        raise ValueError(f"invalid SMILES: {smiles}")
    parameters = AllChem.ETKDGv3()
    parameters.randomSeed = seed
    parameters.pruneRmsThresh = 0.35
    parameters.useSmallRingTorsions = True
    conformer_ids = list(AllChem.EmbedMultipleConfs(molecule, numConfs=count, params=parameters))
    if not conformer_ids:
        raise RuntimeError(f"RDKit generated no conformer for {smiles}")

    ranked = []
    for conformer_id in conformer_ids:
        try:
            force_field = AllChem.UFFGetMoleculeForceField(
                molecule, confId=conformer_id, ignoreInterfragInteractions=False
            )
            force_field.Minimize(maxIts=1000)
            energy = force_field.CalcEnergy()
        except Exception:
            energy = float("inf")
        ranked.append((energy, conformer_id))
    ranked.sort()
    return molecule, [conformer_id for _, conformer_id in ranked]


def optimize_species(
    *,
    label: str,
    smiles: str,
    environment: str,
    conformers: int,
    finalists: int,
    seed: int,
    force_threshold: float,
    max_steps: int,
) -> list[OptimizedConformer]:
    molecule, ranked_ids = generate_conformers(smiles, conformers, seed)
    formal_charge = Chem.GetFormalCharge(molecule)
    selected = ranked_ids[:finalists]
    output_directory = WORK / environment / label
    output_directory.mkdir(parents=True, exist_ok=True)
    optimized = []
    for rank, conformer_id in enumerate(selected):
        atoms = _rdkit_atoms(molecule, conformer_id)
        solvation = None if environment == "gas" else ("alpb", "water")
        atoms.calc = TBLite(
            method="GFN2-xTB",
            charge=formal_charge,
            multiplicity=1,
            solvation=solvation,
            accuracy=1.0,
            verbosity=0,
        )
        optimizer = BFGS(atoms, logfile=None)
        converged = optimizer.run(fmax=force_threshold, steps=max_steps)
        energy = float(atoms.get_potential_energy())
        xyz_path = output_directory / f"conformer_{rank:02d}.xyz"
        write(xyz_path, atoms)
        optimized.append(
            OptimizedConformer(
                conformer_id=int(conformer_id),
                energy_ev=energy,
                converged=bool(converged),
                steps=int(optimizer.nsteps),
                xyz_path=str(xyz_path.relative_to(ROOT)),
            )
        )
    return sorted(optimized, key=lambda result: result.energy_ev)


def read_species() -> list[dict[str, str]]:
    with SPECIES.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def molecular_formula(smiles: str) -> str:
    molecule = Chem.MolFromSmiles(smiles)
    if molecule is None:
        raise ValueError(smiles)
    return rdMolDescriptors.CalcMolFormula(molecule)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--conformers", type=int, default=12)
    parser.add_argument("--finalists", type=int, default=3)
    parser.add_argument("--seed", type=int, default=20260802)
    parser.add_argument("--fmax", type=float, default=0.08)
    parser.add_argument("--steps", type=int, default=250)
    parser.add_argument(
        "--candidate",
        action="append",
        help="Restrict to one or more candidate names; may be repeated.",
    )
    args = parser.parse_args()
    os.environ.setdefault("OMP_NUM_THREADS", "1")

    species = read_species()
    if args.candidate:
        requested = set(args.candidate)
        species = [row for row in species if row["candidate"] in requested]
    environments = ("gas", "water_alpb")

    energy_index: dict[tuple[str, str, str], float] = {}
    detailed = []
    for environment in environments:
        # CO2 is calculated once per environment using the same protocol.
        co2_results = optimize_species(
            label="CO2",
            smiles="O=C=O",
            environment=environment,
            conformers=1,
            finalists=1,
            seed=args.seed,
            force_threshold=args.fmax,
            max_steps=args.steps,
        )
        energy_index[("CO2", "CO2", environment)] = co2_results[0].energy_ev
        for row_index, row in enumerate(species):
            label = f"{row['candidate'].replace(' ', '_')}_{row['state']}"
            results = optimize_species(
                label=label,
                smiles=row["smiles"],
                environment=environment,
                conformers=args.conformers,
                finalists=args.finalists,
                seed=args.seed + row_index,
                force_threshold=args.fmax,
                max_steps=args.steps,
            )
            best = results[0]
            energy_index[(row["candidate"], row["state"], environment)] = best.energy_ev
            detailed.append(
                {
                    "candidate": row["candidate"],
                    "state": row["state"],
                    "environment": environment,
                    "smiles": row["smiles"],
                    "formula": molecular_formula(row["smiles"]),
                    "co2_count": int(row["co2_count"]),
                    "interpretation": row["interpretation"],
                    "minimum_energy_ev": best.energy_ev,
                    "converged": best.converged,
                    "steps": best.steps,
                    "conformer_spread_kj_mol": (
                        max(result.energy_ev for result in results)
                        - min(result.energy_ev for result in results)
                    )
                    * EV_TO_KJ_MOL,
                    "best_xyz": best.xyz_path,
                    "all_conformers_json": json.dumps([asdict(result) for result in results]),
                }
            )

    reaction_rows = []
    for row in species:
        co2_count = int(row["co2_count"])
        if co2_count == 0:
            continue
        for environment in environments:
            product = energy_index[(row["candidate"], row["state"], environment)]
            unloaded = energy_index[(row["candidate"], "unloaded", environment)]
            co2 = energy_index[("CO2", "CO2", environment)]
            reaction_ev = product - unloaded - co2_count * co2
            reaction_rows.append(
                {
                    "candidate": row["candidate"],
                    "product_state": row["state"],
                    "co2_count": co2_count,
                    "environment": environment,
                    "reaction_energy_kj_mol_product": reaction_ev * EV_TO_KJ_MOL,
                    "reaction_energy_kj_mol_co2": reaction_ev * EV_TO_KJ_MOL / co2_count,
                    "scope": "isolated-molecule GFN2-xTB surrogate; not a solid free energy",
                }
            )

    result_directory = SUMMARY.parent
    result_directory.mkdir(parents=True, exist_ok=True)
    detail_path = result_directory / "molecular_state_energies.csv"
    with detail_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(detailed[0]))
        writer.writeheader()
        writer.writerows(detailed)
    with SUMMARY.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(reaction_rows[0]))
        writer.writeheader()
        writer.writerows(reaction_rows)
    print(f"wrote {detail_path}")
    print(f"wrote {SUMMARY}")


if __name__ == "__main__":
    main()

