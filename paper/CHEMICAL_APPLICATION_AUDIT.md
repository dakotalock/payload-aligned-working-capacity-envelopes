# Chemical application audit for Theorem 4.1

**Audit date:** 2026-08-02  
**Question:** Is there a checked primary source that supplies a finite,
source-grounded multistate CO2/H2O adsorption model with enough information to
evaluate the payload-aligned envelope in Theorem 4.1 of `main.tex`?  
**Verdict:** **NOT ESTABLISHED. Do not insert a numerical real-material
multistate certificate into the paper at this time.**

The checked literature contains unusually informative pieces of the required
data, but no checked system supplies all of them in one thermodynamically
compatible table. TriH supplies resolved carbon-bearing phases but not their
water stoichiometries, common endpoint probabilities, or reduced protocol
scores. N5-dGA supplies a proposed proton-trap mechanism and selected electronic
energies but not an exhaustive finite state space or finite-temperature state
weights. Quantitative solid-state NMR on humid Lewatit resolves adsorption
chemistry and total uptake, but at DAC-relevant loading it reports one carbon
species rather than an exhaustive multistate site distribution. Cooperative
MOF lattice models resolve chain configurations, but the
checked humidity models either hold water loading fixed as a model modifier or
use a correlated lattice/kinetic state space that cannot be replaced by a small
list of independent states. A moisture-swing anion-exchange model comes closest
to a source-grounded thermodynamic application, but its declared chemical
reduction is essentially two-state and its high-humidity fit is poor; it does
not exercise the new multistate payload-alignment refinement.

This is a negative application audit, not evidence that such data do not exist.
It records the primary sources actually checked and the minimum missing data.

## 1. Data required by the theorem

For a source-grounded application of

\[
 p_i=\frac{q_i e^{a_i}}{\sum_j q_j e^{a_j}},\qquad
 W=\sum_i(p_i-q_i)c_i,
\]

the following objects must refer to the **same exhaustive finite state set**.

1. A state catalogue `i=1,...,N` whose coarse graining does not omit an
   endpoint state with appreciable probability or carbon payload.
2. A carbon payload `c_i` on one declared mass or site basis.
3. Either:
   - fixed-temperature stoichiometric vectors `s_i` and dimensionless endpoint
     fields `Delta x`, so that `a_i=s_i dot Delta x`; or
   - the complete reduced-potential difference `a_i` for every state if
     temperature, electric field, host structure, or another Hamiltonian term
     changes.
4. Fixed and declared standards for gas fugacities, water activity, electric
   work, and any proton or counterion chemical potentials.
5. If the calculation is meant to describe a specified material rather than
   the class envelope, endpoint state fractions (or baseline free-energy
   offsets) with uncertainties and an empirical check of
   `log(p_i/q_i)=a_i-constant`.
6. Evidence that the reported endpoints are equilibrium or metastable states
   represented by the same model. Dynamic breakthrough uptake alone is not an
   endpoint equilibrium distribution.

Theorem 4.1 does **not** require state energies for its free-`q` class envelope
when items 1--4 are known. It does require energies or measured populations for
a material-specific prediction. Neither reaction barriers nor isolated-cluster
electronic energies may be substituted for finite-temperature reduced state
potentials.

## 2. TriH: chemically resolved phases, incomplete state thermodynamics

### 2.1 What the primary source establishes

Huang et al. report the molecular triamine TriH and identify several
chemically distinct structures and regimes
([JACS 147 (2025) 10519--10529](https://doi.org/10.1021/jacs.4c18643);
[open NIST copy](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=958798)).

| Candidate state | Source-supported description | CO2 payload per TriH molecule | H2O payload | Eligibility for Theorem 4.1 |
|---|---|---:|---:|---|
| `T0` | Crystalline `TriH`, formula `C9H15N3` (paper pp. 10520--10521) | 0 | not declared as a state stoichiometry | Payload known; score missing |
| `T1` | High-temperature dry ammonium-carbamate phase `TriH(CO2)`, formula `C10H15N3O2` (pp. 10521--10522, Fig. 3b) | 1 | 0 in the reported formula | Payload known; not an endpoint phase of the humid DAC protocol |
| `T1.5x` | Humid porous phase `TriH(CO2)1.5.xH2O` (p. 10522) | 1.5 | `x` explicitly unresolved | Water score cannot be computed |
| `T?` | New phase after 20% RH breakthrough (pp. 10523--10524, Fig. S25) | not structurally resolved | not resolved | Neither payload nor score is known |

The humid phase contains residual channel electron density attributed to
disordered solvent, and the authors deliberately write its composition as
`TriH(CO2)1.5.xH2O`; attempts to remove solvent destroyed crystallinity. This
precludes replacing `x` by an invented integer. The 20% RH material is reported
as a currently unknown phase. The DFT calculation on pp. 10525--10526 treats
one CO2 insertion in dry and one-water clusters. It reports activation barriers
of 79.0 and 49.7 kJ/mol and overall reaction free energies of +11.5 and
-11.4 kJ/mol for those cluster reactions. Those quantities do not constitute
free energies of the complete `T0`, `T1`, `T1.5x`, and `T?` phase set.

The relevant endpoint observations are also dynamic. The maximum 8.9 mmol/g
was obtained in a breakthrough experiment at 20 C, 80% RH, 400 ppm CO2 in N2,
and 200 sccm (paper p. 10524). The article states that the 20 C uptake depends
on flow rate and is kinetically limited. Regeneration changes temperature and
gas composition, and prolonged heating can volatilize TriH. Therefore this
number is not an equilibrium probability assigned to `T1.5x` and is not a
released working payload.

### 2.2 Why a numerical TriH state table would be fabricated

A three-phase symbolic envelope could be written in terms of unknown scores,

\[
 \max\{0,\;\tanh[(a_{1}-a_0)/4],\;
 1.5\tanh[(a_{1.5}-a_0)/4],\;
 0.5\tanh[(a_{1.5}-a_1)/4]\},
\]

with signs/orientations handled as in Theorem 4.1. It would not be a chemical
certificate. The phase list is not exhaustive (`T?` is unresolved), the humid
water stoichiometry is unknown, and the `a_i` are not measured. Treating the
cluster DFT barriers or reaction free energies as the missing `a_i` would mix
kinetics, cluster models, and bulk phase thermodynamics. Accordingly, the
symbolic expression is not recommended for the manuscript except, at most, as
an explicit statement of missing data.

## 3. N5-dGA: mechanism and uptake data, but no finite common state space

Shen et al. report N5-dGA, an amine-functionalized defective graphene aerogel,
and propose a point-defect proton-trap pathway
([Nature Communications, published 21 July 2026](https://doi.org/10.1038/s41467-026-75916-7);
[article-in-press PDF](https://www.nature.com/articles/s41467-026-75916-7_reference.pdf);
[Supporting Information](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41467-026-75916-7/MediaObjects/41467_2026_75916_MOESM1_ESM.pdf)).
The primary paper reports:

- approximately 1.1 amines per captured CO2 under pure CO2 at the selected
  loading;
- an N5-dGA--CO2 product potential energy of -1.38 eV in the declared DFT
  model, versus -0.37 eV for the conventional comparison product;
- a water-associated stabilization of the adsorbed product by 0.80 eV in a
  computational model;
- dry and 80% RH dynamic DAC uptakes of 2.93 and 6.57 mmol/g at 25 C and
  400 ppm CO2/N2; and
- electrothermal regeneration, which changes temperature and applies current.

These facts do not define a finite probability model. N5-dGA is a heterogeneous
grafted defective solid; the paper does not enumerate every local defect,
amine, protonation, hydration, and CO2 occupancy state. The proposed water role
is catalytic/stabilizing rather than a reported fixed reaction stoichiometry.
The quoted eV values are electronic/potential-energy comparisons and barriers,
not a complete set of finite-temperature reduced potentials for adsorption and
regeneration endpoints. The regeneration endpoint also changes temperature and
electric conditions, so a bare `s_i dot Delta log(activity)` score is
insufficient.

The only defensible use of the public N5 data in the present paper is the use
already made: a protocol-locked scalar humidity contrast accompanied by an
explicit statement that it does not identify state scores or validate Theorem
4.1. Creating states such as “empty,” “dry carbamate,” “water-stabilized
carbamate,” and “proton-trapped carbamate” with invented degeneracies or free
energies would not be source-grounded.

## 4. Humid Lewatit NMR: state-resolved chemistry without a theorem-ready state ensemble

Song et al. use quantitative and multidimensional solid-state NMR to study
CO2/H2O coadsorption on the benchmark primary-amine resin Lewatit VP OC 1065
([Journal of Materials Chemistry A 12 (2024),
DOI 10.1039/D4TA05578K](https://doi.org/10.1039/D4TA05578K);
[open article](https://escholarship.org/uc/item/2v79h67f);
[public raw NMR data](https://doi.org/10.5061/dryad.h70rxwdsx)). The paper
identifies ammonium carbamate, carbamic acid, and physisorbed CO2 as loading
increases under dry conditions. At the DAC-like experiment used for the humid
comparison—approximately 0.15 mbar CO2 and 25 C at 0%, 30%, and 80% RH—the
direct-excitation and correlation spectra instead show one resolved
chemisorbed-carbon resonance, assigned to ammonium carbamate. The quantitative
analysis reports the ratio of integrated chemisorbed-carbon intensity to a
polymer-carbon reference and finds approximately twofold greater uptake at 30%
RH than under dry conditions, followed by loss of that enhancement at 80% RH.
The authors attribute the humidity response to hydration-induced polymer
mobility and pore opening rather than bicarbonate formation.

This source is the closest checked experimental route to a state-resolved
application, but it still does not provide the objects required by Theorem 4.1.
The quantitative values are amounts of chemisorbed carbon relative to the
polymer signal, not probabilities on a common exhaustive sorbent microstate
set. At the humid low-CO2 endpoints there is only one resolved carbon species;
the unoccupied-amine population, water occupancies, polymer conformations, and
their degeneracies or reduced potentials are not tabulated as finite states.
At high CO2 pressure, where several carbon environments appear, the reported
speciation changes with loading and does not supply a paired fixed-temperature
humid loading/regeneration protocol with state fractions on one site basis.
Moreover, ammonium carbamate consumes two amines per CO2 whereas carbamic acid
and physisorbed CO2 do not share that site stoichiometry, so normalized NMR
fractions among carbon resonances cannot be reinterpreted as probabilities of
independent adsorption states without a site-balance model.

Accordingly, the Dryad archive is valuable prospective calibration data, not a
ready numerical certificate. A defensible bridge would require absolute
species amounts and empty-site or amine-pair balances at two protocol endpoints,
quantitative water occupancy or a declared hydration coarse graining, and a
statistical-mechanical derivation showing that those populations belong to one
finite exponential-tilt ensemble. None of those missing objects should be
inferred from NMR peak labels alone.

## 5. Cooperative amine--MOF models: closest multistate theory, still not a direct application

### 5.1 Dry cooperative lattice model

Kundu et al. provide a statistical-mechanical lattice description of
cooperative CO2 adsorption in mmen--Mg2(dobpdc), including singly adsorbed CO2,
chain ends, and chain interiors
([Physical Review Letters 121, 015701 (2018)](https://doi.org/10.1103/PhysRevLett.121.015701),
with [2023 erratum](https://doi.org/10.1103/PhysRevLett.130.139901)). For a
finite lattice the microscopic configuration space is finite, but it is not a
small independent-state table: chain-end and chain-interior counts are
correlated. Under a CO2 pressure change alone, both carbon payload and score
are proportional to the number of adsorbed CO2 molecules. That specialization
does not expose the water/payload misalignment that distinguishes Theorem 4.1
from its two-state/range-only antecedents.

### 5.2 Humid lattice kinetic theory

Marshall et al. model humid DAC breakthrough by a lattice kinetic theory in
which water shifts equilibrium clusters from cooperative chains toward
noncooperative adsorbed CO2
([Journal of Chemical Physics 161, 184703 (2024)](https://doi.org/10.1063/5.0228985);
[open preprint](https://arxiv.org/abs/2407.16879)). This is highly relevant
physical prior art, but the reported kinetic cluster variables are not an
exhaustive finite equilibrium state list with one common exponential tilt
between humidity endpoints. Applying Theorem 4.1 would require the underlying
finite configuration probabilities or a proof that the selected cluster
variables close under an endpoint Gibbs distribution. Neither was located in
the checked source.

### 5.3 Fixed-water ab initio/lattice model

Owens et al. extend the mmen--Mg2(dobpdc) lattice model using calculated chain
energetics for 0, 1, 2, or 3 water molecules per diamine
([arXiv:2502.00267v2](https://arxiv.org/abs/2502.00267)). The model explicitly
states that lattice sites are assumed to have already adsorbed a prescribed
amount of water; water then modifies the CO2 energies and accessible volumes.
It does not put all water occupancies in one grand-canonical state space whose
weights are tilted by measured water activity. The paper also cautions that
some extremely low-pressure predictions may be qualitative. Consequently,
its separate fixed-water calculations cannot be combined into the common
finite-state humidity tilt required here without new derivation and water
chemical potentials.

This source is the best prospective starting point for a future application:
augment its lattice partition function with explicit water occupancy, verify
the resulting Gibbs weights at two activities, and then apply the theorem to a
finite lattice or prove the required thermodynamic-limit analogue. That work
is not present in the current repository and should not be improvised during
paper revision.

## 6. Moisture-swing anion exchange: source-grounded, but essentially two-state

Guzzo et al. report CO2--water cosorption data for Fiban A1 and fit a
moisture-swing carbonate/bicarbonate model
([Chemical Engineering Journal 514 (2025) 163024](https://doi.org/10.1016/j.cej.2025.163024);
[open accepted article](https://pure.mpg.de/rest/items/item_3654004_3/component/file_3654631/content)).
The declared net reaction is

\[
 \mathrm{CO_3^{2-}+CO_2\rightleftharpoons2HCO_3^-+nH_2O},
\]

and the paper infers `n=5.379` at 25 C and `n=4.638` at 45 C from measurements
at 15% and 80% RH (Table 7). On a two-charge-equivalent basis, this can be
coarse-grained into two carbon states: carbonate with one retained carbon and
two bicarbonates with two retained carbons. It is a credible source-grounded
two-state mass-action example, not a multistate payload-alignment example.

There are additional reasons not to promote it as a quantitative validation of
Theorem 4.1. The fitted Kaneko model has adjusted R-squared values 1.00 and
0.91 at 15% RH but only 0.59 and -0.097 at 80% RH (Table 6), and the authors
attribute the high-humidity discrepancy to omitted physisorption. The inferred
`n` is an effective hydration exponent, not a resolved integer microstate.
The same paper reports order-of-exposure effects in CO2/H2O cosorption,
warning that a path-independent two-state endpoint may itself be too coarse.

Kaneko and Lackner derive a broader continuous speciation model for amines and
water ([PCCP 25 (2023) 13877--13891](https://doi.org/10.1039/D3CP00624G)), but
that model solves coupled mass-action concentrations with charge and mass
constraints. Its chemical species cannot be treated as freely weighted,
independent finite states without a new statistical-mechanical derivation.

## 7. Candidate comparison

| Candidate | Explicit carbon payloads | Explicit water states | Common endpoint scores | Endpoint populations | Distinctive multistate use | Decision |
|---|---:|---:|---:|---:|---:|---|
| TriH | partial (0, 1, 1.5) | no (`x` and one phase unresolved) | no | no | potentially, but data missing | exclude numerical application |
| N5-dGA | overall stoichiometry only | no finite catalogue | no full reduced scores | uptake totals only | no | retain scalar contrast only |
| Lewatit humid NMR | species identities; absolute site basis absent | RH-controlled, but no finite water-state catalogue | no | total chemisorbed-carbon ratios, not state probabilities | no at low CO2 (one resolved carbon species) | prospective calibration only |
| Kundu dry MOF lattice | yes by configuration | no | CO2-only score | model-computable | alignment collapses to occupancy | cite as prior model only |
| Marshall humid LKT | cluster payload variables | humidity-dependent kinetics, not explicit equilibrium water microstates | not in theorem-ready form | kinetic fits, not common state probabilities | not without derivation | future work |
| Owens fixed-water lattice | yes for CO2 configurations | prescribed 0--3 H2O/diamine in separate models | no common water-activity tilt | predicted isotherms | not across humidity | best future starting point |
| Fiban A1 moisture swing | yes on a two-charge basis | effective hydration exponent | partial mass-action score | isotherm fits | two-state only | optional classical example, not new result |

## 8. Minimum data that would change the verdict

The smallest convincing chemical application would be one fixed-temperature
experiment/model with at least three states in which carbon payload and water
response do not have identical ordering. It should report:

1. an exhaustive state list, for example `{empty/dry, hydrated-empty,
   carbonated-dry, carbonated-hydrated}` or a justified finite cooperative
   cluster list;
2. for every state, exact CO2 and H2O stoichiometries and the carbon payload on
   one deployed dry-mass or site basis;
3. paired endpoint water activities and CO2 fugacities at the same temperature,
   with declared standard states;
4. either the state scores computed from those stoichiometries or full reduced
   endpoint potentials if the host Hamiltonian changes;
5. quantitative endpoint state fractions from operando diffraction/NMR/IR or a
   validated partition function, including uncertainty;
6. a check that all endpoint fractions obey one exponential tilt to within
   measurement uncertainty;
7. a mass balance covering amorphous phases, physisorbed CO2, water, and any
   lost/degraded sorbent; and
8. if breakthrough data are used, a separate demonstration that the reported
   endpoint approximates the equilibrium or metastable ensemble represented by
   the state model.

For TriH specifically, the minimal missing measurements are quantitative phase
fractions and hydration (`x`) at two fixed-temperature RH endpoints, resolution
of the 20% RH phase, and reduced phase free-energy differences or endpoint
fractions. For N5-dGA, the minimum is a justified site/cluster coarse graining,
state-resolved CO2/H2O/proton occupancies, and full reduced potentials under the
same temperature and electric protocol. For Lewatit, the minimum is an absolute
amine-site or amine-pair balance resolving empty, hydrated-empty, carbamate,
carbamic-acid, and physisorbed populations at both endpoints, with consistent
water occupancies and uncertainties.

## 9. Recommendation for `main.tex`

1. **Do not add a claimed real-material evaluation of Theorem 4.1.** It would
   require invented state scores or an unjustified coarse graining.
2. Retain the N5 table only as a humidity-associated scalar observation and
   retain the sentence that it cannot identify the state polytope or validate
   the theorem.
3. Exclude the TriH scalar inverse arithmetic from the manuscript.  Although
   its inputs can be sourced, it does not exercise the distinctive multistate
   theorem and would distract from the state-identifiability limitation.
4. Consider adding one short paragraph citing the Marshall and Owens lattice
   models and the Song et al. quantitative NMR dataset as complementary future
   routes to a source-grounded multistate test: the models provide configuration
   thermodynamics, while the NMR supplies experimentally resolved chemistry.
5. If an additional chemical calculation is desired, the Fiban A1
   moisture-swing relation can be included only as an explicitly **two-state
   classical specialization**. It does not answer the hostile referee's request
   for a distinctive multistate demonstration and should not be presented as
   validation.

The strongest honest conclusion is therefore: the new theorem is chemically
motivated and maps cleanly to data that future state-resolved studies could
provide, but the checked public literature does not presently support a
numerical multistate CO2/H2O application without additional modeling or
measurements.
