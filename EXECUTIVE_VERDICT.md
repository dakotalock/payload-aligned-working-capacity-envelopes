# Executive verdict

## Plain answer

**GO for a narrow theoretical-computational paper; STOP for any claim that a
record carbon-capture material has been computationally discovered.**

## Strongest established result

For a declared finite equilibrium state set, a protocol changes a baseline
distribution \(q\) by the exponential tilt

\[
p_i=\frac{q_i e^{a_i}}{\sum_jq_je^{a_j}}.
\]

If state \(i\) carries releasable payload \(c_i\), the largest possible
endpoint payload swing over all unknown baseline free-energy weights is

\[
\sup_q\sum_i(p_i-q_i)c_i
=
\max_{(c_i-c_j)(a_i-a_j)>0}
|c_i-c_j|\tanh\!\left(\frac{|a_i-a_j|}{4}\right),
\]

with zero included.  The proof reduces the ratio-linear optimization to a
two-moment polytope and shows that an optimizer uses at most two states.  This
is sharper than the classical range-only bound because the states separated
most strongly by a protocol need not be the states that differ in carbon
payload.

For multicomponent endpoint changes \(a_i=s_i\cdot\Delta x\), the result gives
an exact pairwise exclusion envelope and a support-function formula under
bounded protocol uncertainty.  Under an additional scalar first-order
relaxation assumption, it combines with an exact finite-cycle attenuation
factor.

## Material result

Tetrakis(aminomethyl)methane (TAMM) has a formal dry pairwise-carbamate ceiling
of 15.127 mmol CO2 per gram of neat amine.  A hypothetical 9.8 mmol/g
late-cycle released-capacity target is not excluded by that ceiling.  With
95% product recovery and 90% late-cycle retention, the effective ceiling is
12.934 mmol/g, the active-mass floor is 75.77%, and the necessary endpoint
log-likelihood oscillation is 3.963.

These are necessary conditions only.  TAMM has already been studied on silica
under CO2-rich conditions.  No checked source establishes a neat TAMM humid
DAC phase, uptake near the ceiling, released working capacity, regeneration,
or cycling.  The isolated-molecule xTB calculations do not resolve those
questions and are excluded from the evidentiary chain.

## Novelty status

- **PROVED:** exact payload-aligned finite-state envelope, pairwise optimizer,
  protocol-box support-function corollary, and declared finite-cycle formula.
- **ESTABLISHED PRIOR ART:** the \(\tanh(\Delta/4)\) Hilbert/total-variation
  bound, two-state/Langmuir optimum, Hill-slope bounds, and standard
  adsorption working-capacity optimization.
- **PROVISIONALLY NOVEL:** the exact payload-resolved maximum over aligned
  state pairs and its protocol-uncertainty specialization for sorbent
  exclusion.  No checked source states this exact formulation, but its proof
  uses established convex and projective-metric machinery.  Priority requires
  external review.
- **OPEN:** whether the formulation is chemically useful enough for
  acceptance without a phase-resolved experimental case.

## Recommendation

Target the **Journal of Mathematical Chemistry** with the title
“Payload-Aligned Protocol Bounds for Finite Cooperative Carbon-Capture
Sorbents.”  Use TAMM only as a prospective necessary-condition example.
Adsorption is a plausible fallback if the chemical interpretation survives
specialist review.
