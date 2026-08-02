# Capacity and thermodynamic bounds

**Status:** PROVED as a stoichiometric--thermodynamic **relaxation and upper
bound** within the declared finite-species model. It is not an exact
description of chemical reachability: kinetics, activation barriers, phase
nucleation, metastability, and composition-dependent activities can exclude
formally feasible reaction vectors.

## 1. Exact accounting definition

For initial dry loaded-material mass `m0`, define net retained atmospheric
carbon by

    N_net = N_C,retained(final) - N_C,retained(initial)
          = N_CO2,in - sum_j nu_C,j N_j,out.

The gravimetric capacity is `Q = M_CO2 N_net / m0`, with
`M_CO2 = 44.0095 g/mol`. Carbon already present in a reagent is not captured
carbon, and carbon-containing exhaust is subtracted.

## 2. Stoichiometric--thermodynamic relaxation

Let `A` be the element-plus-charge matrix for a declared finite species set,
`xi` a net reaction vector, `n0` the loaded inventory, and `mu` the vector of
chemical potentials at fixed temperature, pressure, and activities. An upper
bound on passive retained carbon is

    maximize    c^T xi
    subject to  A xi = 0,
                xi_i >= -n0_i for finite loaded species,
                mu^T xi <= 0,

together with declared reservoir bounds, allowed phases, and carbon-exhaust
constraints.

### Upper-bound proof

Element and charge conservation give `A xi = 0`; finite inventories give the
lower bounds; and the second law for an isothermal-isobaric passive process
gives `Delta G = mu^T xi <= 0`. Retained atmospheric carbon is linear in the
reaction extent. Therefore every physically realized reaction in the declared
fixed-potential setting maps to a feasible point of this linear program, so
the program optimum is an upper bound. The converse is not asserted: atom and
charge balance plus favorable net free energy do not prove a reaction path,
finite rate, or accessible product phase. Linear-program dual variables give
auditable upper-bound certificates. When chemical potentials change with
composition, the corresponding equilibrium relaxation is constrained
Gibbs-energy minimization rather than this linear program. QED.

### Unboundedness criterion

If a recession direction `d` satisfies

    A d = 0,       mu^T d <= 0,       c^T d > 0,

and consumes no finite loaded inventory, then capture divided by loaded
material mass is unbounded. This is the mathematical form of capacity
laundering by an uncounted feed, energy source, or exported product sink.

## 3. Basicity/charge bound

Suppose carbon is retained only as carbon-bearing anions, and one mole of
initial material supplies at most `E_B` acid-neutralization equivalents.

- normal carbonate only: `n_CO2 <= E_B/2` and
  `Q <= 44.0095 E_B/(2M)` g/g;
- monovalent bicarbonate or carbamate: `n_CO2 <= E_B` and
  `Q <= 44.0095 E_B/M` g/g.

### Proof

Electroneutrality requires two positive equivalents per carbonate and one per
bicarbonate or monovalent carbamate. Competing anions can only lower retained
carbon. QED.

For an oxide `M_a O_b` ending as normal carbonate, `n_CO2 <= b`. A composite's
stoichiometric capacity is a mass-weighted average of component capacities.
Thus an inert support or dopant cannot raise the stoichiometric ceiling above
that of the best pure active component; it may only raise accessible conversion.

## 4. Redox bound

If loaded material can donate at most `E_e` moles of electrons per formula and
captured carbon product `j` has oxidation state `s_j`, then

    sum_j (4 - s_j) n_j <= E_e.

This is electron conservation. Equality requires that no electrons reduce
water, oxygen, protons, or other oxidants. Hydrides, metals, and borohydrides
therefore obtain large one-shot numbers by discharging stored chemical energy;
they are not reusable adsorption records.

## 5. Passive-DAC thermodynamic threshold

For pure condensed phases `S + CO2(g) -> P`,

    Delta G = Delta G° - RT ln(p_CO2/p°).

Passive uptake at 298.15 K and 420 ppm requires

    Delta G° < RT ln(4.20e-4) = -19.27 kJ/mol.

The same magnitude is the ideal reversible minimum separation work:
`19.27 kJ/mol = 0.438 GJ/tCO2 = 0.122 MWh/tCO2`.

NIST-JANAF values give `Delta G° = -175.629 kJ/mol` for
`Li2O + CO2 -> Li2CO3`, so Li2O passes this thermodynamic screen strongly.

## 6. Consequences for the discovery target

1. No universal material record exists across reusable adsorption, reactive
   fixation, catalytic turnover, and high-pressure pore filling.
2. Known LiBH4 chemistry reaches three CO2 insertions, a formal 6.06 g/g, but
   this is sacrificial reductive conversion.
3. The credible redox-neutral, anhydrous normal-carbonate ceiling among simple
   ambient-stable oxides is Li2O at 1.4729 g/g. Formal BeO gives 1.7596 g/g,
   but normal BeCO3 stability is disputed, an older thermodynamic screen fails
   at air pressure, and beryllium is severely toxic.
4. A reusable DAC record candidate must instead win on late-cycle working
   capacity under a fixed air protocol.
