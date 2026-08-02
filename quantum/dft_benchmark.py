"""Independent gas-phase DFT single-point sensitivity check.

The benchmark uses xTB-optimized isolated-molecule geometries.  It is not a
solid-state calculation and cannot establish humid-DAC thermodynamics.
"""

from __future__ import annotations

import argparse
import csv
import time
from pathlib import Path

from ase.io import read
from pyscf import dft, gto, lib


ROOT = Path(__file__).resolve().parents[1]
STATE_INPUT = ROOT / "quantum" / "results" / "molecular_state_energies.csv"
GEOMETRY_AUDIT = ROOT / "quantum" / "results" / "geometry_audit.csv"
OUTPUT = ROOT / "quantum" / "results" / "dft_single_points.csv"
REACTIONS = ROOT / "quantum" / "results" / "dft_reaction_sensitivity.csv"
HARTREE_TO_KJ_MOL = 2625.4996394799


def atom_string(path: Path) -> str:
    atoms = read(path)
    return "; ".join(
        f"{symbol} {x:.12f} {y:.12f} {z:.12f}"
        for symbol, (x, y, z) in zip(atoms.get_chemical_symbols(), atoms.positions)
    )


def run_single_point(path: Path, functional: str, basis: str) -> tuple[float, bool, float]:
    molecule = gto.M(
        atom=atom_string(path),
        basis=basis,
        charge=0,
        spin=0,
        unit="Angstrom",
        verbose=0,
        max_memory=1800,
    )
    calculation = dft.RKS(molecule).density_fit()
    calculation.xc = functional
    calculation.grids.level = 2
    calculation.conv_tol = 1e-8
    calculation.max_cycle = 150
    start = time.perf_counter()
    energy = float(calculation.kernel())
    elapsed = time.perf_counter() - start
    return energy, bool(calculation.converged), elapsed


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--functional", action="append", default=[])
    parser.add_argument("--basis", default="def2-svp")
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument(
        "--candidate",
        action="append",
        default=[],
        help="Candidate to include; defaults to ethylenediamine, TAME, and TAMM.",
    )
    args = parser.parse_args()
    functionals = args.functional or ["pbe0", "wb97x"]
    candidates = set(args.candidate or ["ethylenediamine", "TAME", "TAMM"])
    lib.num_threads(args.threads)

    with GEOMETRY_AUDIT.open(encoding="utf-8", newline="") as handle:
        passed = {
            (row["candidate"], row["state"], row["environment"])
            for row in csv.DictReader(handle)
            if row["connectivity_sanity_pass"] == "True"
        }
    with STATE_INPUT.open(encoding="utf-8", newline="") as handle:
        states = [
            row
            for row in csv.DictReader(handle)
            if row["candidate"] in candidates
            and row["environment"] == "gas"
            and (row["candidate"], row["state"], row["environment"]) in passed
        ]
    co2_path = ROOT / "quantum" / "results" / "work" / "gas" / "CO2" / "conformer_00.xyz"
    calculations = [
        {
            "candidate": "CO2",
            "state": "CO2",
            "co2_count": "0",
            "best_xyz": str(co2_path.relative_to(ROOT)),
        }
    ] + states

    rows = []
    energy_index = {}
    for functional in functionals:
        for state in calculations:
            path = ROOT / state["best_xyz"]
            energy, converged, elapsed = run_single_point(path, functional, args.basis)
            key = (state["candidate"], state["state"], functional)
            energy_index[key] = energy
            rows.append(
                {
                    "candidate": state["candidate"],
                    "state": state["state"],
                    "functional": functional,
                    "basis": args.basis,
                    "energy_hartree": energy,
                    "converged": converged,
                    "wall_seconds": elapsed,
                    "geometry": state["best_xyz"],
                    "scope": "gas-phase single point on GFN2-xTB geometry",
                }
            )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    reaction_rows = []
    for functional in functionals:
        co2_energy = energy_index[("CO2", "CO2", functional)]
        for state in states:
            count = int(state["co2_count"])
            if count == 0:
                continue
            unloaded_key = (state["candidate"], "unloaded", functional)
            if unloaded_key not in energy_index:
                continue
            reaction = (
                energy_index[(state["candidate"], state["state"], functional)]
                - energy_index[unloaded_key]
                - count * co2_energy
            )
            reaction_rows.append(
                {
                    "candidate": state["candidate"],
                    "product_state": state["state"],
                    "co2_count": count,
                    "functional": functional,
                    "basis": args.basis,
                    "reaction_energy_kj_mol_product": reaction * HARTREE_TO_KJ_MOL,
                    "reaction_energy_kj_mol_co2": reaction
                    * HARTREE_TO_KJ_MOL
                    / count,
                    "scope": "electronic energy only; no ZPE entropy solvation or crystal packing",
                }
            )
    with REACTIONS.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(reaction_rows[0]))
        writer.writeheader()
        writer.writerows(reaction_rows)
    print(f"wrote {OUTPUT}")
    print(f"wrote {REACTIONS}")


if __name__ == "__main__":
    main()
