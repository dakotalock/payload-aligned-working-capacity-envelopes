# Computational audit

## Reproducible components

- **certification/**: exact formulas for likelihood-ratio, protocol-width,
  payload-aware, support/durability, and finite-cycle certificates.
- **design/**: an explicitly hand-curated 17-compound molecular descriptor
  and stoichiometric triage.  It is not a chemical-space search.
- **analysis/**: theorem illustrations, inverse thresholds, finite-cycle
  grids, and figures.
- **quantum/**: exploratory isolated-molecule GFN2-xTB calculations plus
  connectivity auditing.

## Test status

- 32 certification unit tests pass.
- 3 protocol-case tests pass.
- 3 descriptor-screen tests pass.
- Quantum species-table tests pass.
- Random probability distributions were checked against the payload-aware
  bound.
- Robust protocol-box results were checked against explicit vertex
  enumeration.
- The constrained-baseline one-skeleton algorithm was checked against the
  unrestricted simplex formula and a dense scan on a restricted segment.

## Quantum disposition

The GFN2-xTB calculations are **NON-EVIDENTIARY TRIAGE**.  They omit crystal
packing, polymorphism, configurational entropy, phonons, water stoichiometry,
phase boundaries, transport, and regeneration.  Five declared gas-phase
products changed connectivity during optimization.  Passing aqueous implicit-
solvent geometries do not establish a solid humid phase.

A PBE0/wB97X def2-SVP single-point sensitivity run was attempted and
terminated because its computational cost was disproportionate to its
scientific value: single points on isolated xTB geometries still would not
answer the bulk-phase question.  No DFT result enters a theorem, candidate
certificate, or manuscript conclusion.

## Known model restrictions

1. Endpoint equilibrium states must share a declared finite state space.
2. The exponential-tilt representation must be valid.  At varying temperature,
   use full reduced-potential differences rather than only stoichiometric
   log-activity changes.
3. Payload must be a state observable.  Path-dependent recovery or degradation
   requires an enlarged state description.
4. Pairwise sharpness optimizes over baseline free-energy weights.  A fixed
   real material generally lies below the envelope.
5. The finite-cycle factor assumes scalar affine relaxation, not arbitrary
   multistate kinetics.

## Reproduction commands

1. python3 -m unittest discover -s certification/tests -v
2. python3 -m unittest discover -s analysis/tests -v
3. .chem-env/bin/python -m unittest discover -s design/tests -v
4. .chem-env/bin/python design/descriptor_screen.py
5. python3 -m certification.run_candidate_certificates
6. python3 analysis/run_protocol_cases.py
7. .chem-env/bin/python analysis/make_figures.py
