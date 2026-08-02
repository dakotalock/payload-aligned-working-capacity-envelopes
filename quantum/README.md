# Molecular surrogate calculations

The calculations in this directory are deliberately limited.  They compare
isolated neutral molecules with intramolecular zwitterionic ammonium-carbamate
surrogates using GFN2-xTB, both in the gas phase and with ALPB implicit water.

They **do not** predict a crystalline phase, a 400-ppm equilibrium, a rate, a
breakthrough capacity, regeneration, or cycling.  Their only admissible use is
to identify gross molecular strain or internal ion-pair stabilization that
could make a proposed cooperative solid phase more or less plausible.

The connectivity audit is mandatory.  Gas-phase products that break a declared
bond during unconstrained optimization are rejected rather than assigned a
reaction energy.  This occurred for several candidates in the audited run and
is one reason the molecular screen is non-evidentiary for bulk solids.

## Environment

```bash
python3 -m venv --system-site-packages .chem-env
.chem-env/bin/python -m pip install rdkit ase tblite pyscf
```

## Tests

```bash
.chem-env/bin/python -m unittest discover -s quantum/tests -v
```

## Screen

Quick two-candidate smoke test:

```bash
OMP_NUM_THREADS=1 .chem-env/bin/python quantum/molecular_surrogate.py \
  --candidate ethylenediamine --candidate TAMM --conformers 6 --finalists 2
```

Audited screen:

```bash
OMP_NUM_THREADS=1 .chem-env/bin/python quantum/molecular_surrogate.py \
  --conformers 20 --finalists 5 --fmax 0.05 --steps 400

.chem-env/bin/python quantum/geometry_audit.py
```
