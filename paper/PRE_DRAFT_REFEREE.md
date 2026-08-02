# Superseded pre-draft hostile referee report

> **Historical document.** This report evaluates an earlier design and is
> superseded by `FINAL_PROOF_REFEREE.md` and `FINAL_SUBMISSION_AUDIT.md`. It is
> retained only as an audit trail and must not be uploaded with the manuscript.

**Provisional verdict:** **MAJOR REVISION before drafting.**  The central
finite-state identity appears mathematically correct, but the likely paper is
at substantial risk of editorial rejection unless it separates the abstract
optimization theorem from its much stronger chemical interpretation.  The
new formula is elementary once denominator fixing is used, the prior-art
boundary is not yet secure enough to support a priority claim, and the current
material examples do not demonstrate that the refinement changes a real
sorbent decision.

## 1. Result audited

For a finite state set, payloads `c_i` in `R`, scores `a_i` in `R`, and `q`
in the closed probability simplex, define

\[
 (T_aq)_i=\frac{q_i e^{a_i}}{\sum_jq_je^{a_j}},
 \qquad
 W(q)=\langle c,T_aq-q\rangle .
\]

The proposed identity is

\[
 \max_{q}W(q)
 =\max\left\{0,
 \max_{(c_i-c_j)(a_i-a_j)>0}
 |c_i-c_j|\tanh\frac{|a_i-a_j|}{4}\right\}.
\]

Equivalently, with the maximum over all ordered pairs and the zero option,

\[
 \max_qW(q)=
 \max\left\{0,\max_{i,j}
 (c_i-c_j)\tanh\frac{a_i-a_j}{4}\right\}.
\]

The second form is shorter and makes the orientation of the signed swing
explicit.

## 2. Mathematical correctness

### 2.1 Central identity: passes, subject to proof repairs

The denominator-fixing argument is valid.  Put `r_i = exp(a_i)` and
`m = q dot r`.  For fixed feasible `m`,

\[
 W(q)=\sum_i q_i c_i\left(\frac{r_i}{m}-1\right)
\]

is linear on

\[
 \{q\geq0:\mathbf 1\cdot q=1,\ r\cdot q=m\}.
\]

An optimizer can be chosen with support of cardinality at most two.  The
two-state calculation then gives the displayed formula.  I found no
counterexample in the declared finite model, and the randomized tests are
consistent with the proof.

The manuscript proof should nevertheless be tightened in four places.

1. **Establish existence before slicing.**  State that `W` is continuous on
   the compact closed simplex because `q dot exp(a) > 0`, hence a maximum
   exists.  Then slice at the maximizing value of `m`.  This avoids an
   implicit interchange of maxima over `q` and `m`.
2. **Handle repeated scores cleanly.**  Cite or prove the rank argument for
   extreme points of a polytope with two equality constraints.  If all active
   `r_i` coincide, the second constraint is redundant and a one-point
   optimizer exists.  The current mass-shifting prose is correct in spirit but
   unnecessarily informal.
3. **Give the optimizer explicitly.**  For an optimizing ordered pair with
   (a_i>a_j),
   \[
   q_i^*=\frac{e^{a_j/2}}{e^{a_i/2}+e^{a_j/2}},\qquad
   q_j^*=\frac{e^{a_i/2}}{e^{a_i/2}+e^{a_j/2}}.
   \]
   All other components vanish.  This makes attainability and the strict
   support caveat transparent.
4. **Separate maximum from supremum.**  The formula is a maximum on the closed
   simplex.  In a finite equilibrium model with all degeneracy/free-energy
   factors (b_i>0), the regeneration distribution has full support; the same
   value is generally only a supremum as (b_k\downarrow0) for nonoptimizing
   states.  The paper must not say that a physical full-support sorbent attains
   the closed-simplex optimizer.

### 2.2 Multicomponent specialization: correct only at fixed reduced-state model

The specialization `a_i = s_i dot Delta x` is valid when the two endpoints
share the same finite state set and the same endpoint-independent base factors,
with protocol dependence entering only through the stated reduced fields.
Typical sufficient data are a fixed temperature, dimensionless activities,
and state weights

\[
 P_x(i)=\frac{b_i e^{s_i\cdot x}}{\sum_jb_je^{s_j\cdot x}},\qquad b_i>0.
\]

The formula is not automatically valid across temperature-dependent phase
changes, hysteretic branches, kinetic trapping, changing support, degradation,
or Hamiltonians that vary with the protocol.  A more general endpoint theorem
can still use arbitrary scores

\[
 a_i=\log\frac{\widetilde w_a(i)}{\widetilde w_r(i)},
\]

provided both positive unnormalized weights refer to the same exhaustive state
set.  Only the stoichiometric dot-product representation requires the stronger
fixed-model assumptions.

### 2.3 Protocol-uncertainty formula: mathematically correct, terminology risky

For compact `U`, the support-function formula for

\[
 \sup_{v\in U}\sup_q W(q;v)
\]

is correct.  This is an **uncertainty-union upper envelope** useful for
exclusion: if even this supremum is below a target, all protocols in `U` are
excluded.  It is not a robust positive-performance certificate.  Robust
performance would involve an infimum over protocol uncertainty, normally
`sup_q inf_{v in U} W(q;v)`, and the same pairwise support-function formula
does not establish that quantity.  Avoid the unqualified phrases “robust
envelope” and “worst case,” which can mean opposite optimizations in robust
design.

### 2.4 Inverse target criterion: correct but only class-level

For a fixed score vector and freely selectable baseline weights, the condition

\[
 c_i-c_j>B,\qquad
 a_i-a_j\geq4\operatorname{artanh}\frac{B}{c_i-c_j}
\]

for some ordered pair is necessary and sufficient for the **closed-simplex
class envelope** to reach `B`.  It is only necessary for a given material
whose base weights are fixed.  It does not certify that a state pair exists as
a phase, that its free-energy weights can be centered, or that it can be
accessed in finite time.

### 2.5 Finite-cycle factor: correct in a much narrower model

The scalar affine recurrence and its attenuation factor are correct.  They do
not follow from the finite-state equilibrium theorem, and they do not describe
general multistate Markov kinetics, diffusion, heat and mass transfer,
nucleation, hysteresis, or degradation.  Present this as a separate elementary
proposition, not as a dynamical consequence of the payload theorem.  Define
the two scalar endpoint equilibria and the periodic steady state before giving
the factor.  Include the zero-exposure limiting convention.

## 3. Hidden assumptions that must be visible

Any chemical corollary requires all of the following.

1. **Exhaustive common state space.**  Every endpoint state carrying relevant
   carbon must be represented.  Omitting a high-payload accessible state can
   turn the alleged upper certificate into a false exclusion.
2. **Common support or an explicit closure.**  Finite scores preserve zero
   support.  A state assigned exactly zero regeneration weight can never be
   populated by the exponential tilt.  Physical equilibrium weights are
   normally positive, making boundary maximizers limiting constructions.
3. **State-observable payload.**  `c_i` must be a property of the declared
   state.  If release, recovery, or durability depends on the path, cycle
   history, crystal size, or degradation history, those variables must be
   included in an enlarged state.
4. **Fixed denominator and units.**  Payloads must use one declared deployed
   dry-mass denominator.  Water uptake, support mass, and retained product
   cannot be changed silently between endpoints.
5. **Dimensionless protocol fields.**  Log activities, fugacities, and reduced
   chemical potentials require declared standard states.  Temperature changes
   generally cannot be represented by a bare stoichiometric log-activity dot
   product.
6. **Equilibrium endpoints.**  A breakthrough uptake, a first-cycle uptake, a
   kinetic loading, and a released periodic working capacity are different
   observables.  The theorem concerns endpoint distributions in the declared
   model, not whichever experimental number is largest.
7. **No state-space engineering by omission.**  The exact numerical bound is
   model-relative.  It is invariant under relabeling and common shifts of
   `a` or `c`, but not under an unjustified coarse-graining that erases
   payload heterogeneity.

## 4. Prior-art boundary

The manuscript must concede prominently that the following are established.

- The sharp `tanh(Delta/4)` contraction/total-variation bound follows
  from classical Hilbert-projective and bounded likelihood-ratio theory.
- Every two-state slice is the familiar optimized logistic/Langmuir delivery
  calculation.
- Denominator fixing and linear optimization over prior classes are standard
  in robust Bayesian analysis.
- Exponential-family state weights, binding polynomials, cooperative
  adsorption, and protocol-specific working capacity are standard.
- The support-function reduction for a finite maximum of linear protocol
  contrasts is elementary convex analysis.

The audit has not located a source stating the exact payload-aligned finite
identity or its sorbent exclusion specialization.  That supports only this
claim:

> The paper gives a payload-resolved finite-state formulation, apparently not
> stated in the checked sources, of an extremal consequence of established
> likelihood-ratio and two-state optimization machinery.

It does not support “new fundamental inequality,” “first exact capacity
bound,” or “discovery.”  The closest methodological threat is robust Bayesian
posterior-expectation optimization: the formula may be an unrecorded elementary
corollary rather than genuinely new mathematics.  A specialist search should
also use “linear-fractional moment problem,” “extreme posterior expectation,”
“density-ratio class,” “ratio of affine functionals,” “generalized Grüss
inequality,” and “maximum covariance over probability measures.”

## 5. Chemical significance and likely editorial objections

The Journal of Mathematical Chemistry states that it seeks original,
chemically important mathematical results or novel chemical applications of
familiar methods.  The present package is not yet safely over that threshold.

### Major rejection risk 1: the mathematics may be judged too elementary

The main proof is a one-parameter denominator slice, an extreme-point
observation, and a two-state derivative.  The uncertainty corollary and scalar
cycle factor are also elementary.  Correctness is not enough.  The paper needs
to show that the payload alignment changes an actual chemical conclusion that
the classical range-only bound gets wrong or leaves unresolved.

**Repair:** include a theorem and explicit family proving arbitrarily severe
looseness of the range-only bound.  For example,

\[
 (a,c)=(-L,0),(-L+\varepsilon,1),(L,0).
\]

The coarse range bound tends to one as `L` tends to infinity, while the exact
payload-aware envelope is `tanh(epsilon/4)`, which can be made
arbitrarily small.  Then give a chemically interpretable multicomponent state
analogue, not only an abstract vector example.

### Major rejection risk 2: no material-specific state model uses the new theorem

The current TriH and TAMM calculations are essentially two-state or
stoichiometric-ceiling calculations.  They do not exercise the new
payload-aligned multi-state formula.  A referee can therefore say that the
only novel-looking theorem is disconnected from the chemical examples.

**Repair:** construct at least one source-grounded finite state table in which
CO2 occupancy, water occupancy, and payload are declared; propagate a real
protocol interval through the exact and coarse bounds; and show what additional
measurement would tighten the result.  If the literature cannot justify such a
state set, present the example explicitly as a hypothetical mechanism and
weaken the journal-readiness claim.

### Major rejection risk 3: optimization over free baseline weights is too loose

The exact envelope discards the most material-specific quantities, namely the
base free energies `b_i`.  It is a useful universal exclusion bound but may
be nearly unattainable for a given sorbent.

**Repair:** add a constrained-baseline extension.  At minimum, formulate
computable upper bounds when `q` belongs to a declared polytope or has
componentwise lower/upper bounds.  Denominator fixing reduces each fixed-
`m` subproblem to a linear program, leaving a certified one-dimensional
optimization.  Even without a closed form, this would materially improve the
method's chemical usefulness.

### Major rejection risk 4: equilibrium exponential tilt excludes the main DAC complications

Phase-changing amines and humid DAC materials can be hysteretic, metastable,
transport-limited, or chemically transformed.  The common finite equilibrium
state model is a hypothesis, not a generic description.

**Repair:** state the theorem first as mathematics.  Give a checklist for when
an adsorption system qualifies.  Present kinetic trapping and changing state
support as counterexamples, not small perturbations.

### Major rejection risk 5: benchmark numbers are not protocol matched

The TriH `8.9 mmol g^-1` value is reported humid dilute-gas
uptake, not demonstrated late-cycle released working capacity.  The proposed
`9.8 mmol g^-1` TAMM number is hypothetical.  Comparing them as
record quantities would be misleading even with caveats.

**Repair:** use the TriH calculation only as a labeled inverse illustration of
how close an uptake lies to a reported stoichiometric ceiling.  Do not put TAMM
in the title, abstract, highlights, or conclusions.  Better still, move TAMM
to a short “prospective screen” box or omit it from the paper.

### Major rejection risk 6: the TAMM ceiling is mechanism-specific

The `15.127 mmol g^-1` value assumes two CO2 per TAMM molecule
under a dry pairwise-carbamate accounting model.  It is not a universal humid
DAC ceiling; water-assisted bicarbonate or other stoichiometries change the
formal count.  Conversely, bulk phases, volatility, dilution, inaccessible
amines, and recovery lower usable capacity.

**Repair:** call it “the declared two-CO2-per-molecule stoichiometric ceiling,”
not “the TAMM ceiling.”  Never use it to exclude mechanisms with different
stoichiometry.

### Major rejection risk 7: “robust” may reverse the quantifier

The uncertainty result maximizes over uncertain protocols.  Readers may
interpret robust performance as a guarantee under the least favorable
protocol.

**Repair:** reserve “robust” for explicitly ordered max-min or min-max
problems.  Call the current result a “uniform exclusion envelope over a
protocol set.”

## 6. Recommended central theorem statement

> **Theorem (payload-aligned envelope for a finite exponential tilt).**
> Let `N >= 1`, `a,c` in `R^N`, and
> \(\Delta_N=\{q\in\mathbb R_+^N:\sum_iq_i=1\}\).  For
> \[
> (T_aq)_i=\frac{q_i e^{a_i}}{\sum_{k=1}^Nq_ke^{a_k}},
> \qquad W_{a,c}(q)=\sum_i c_i[(T_aq)_i-q_i],
> \]
> one has
> \[
> \max_{q\in\Delta_N}W_{a,c}(q)
> =\max\left\{0,\max_{1\le i,j\le N}
> (c_i-c_j)\tanh\!\left(\frac{a_i-a_j}{4}\right)\right\}.
> \]
> If the value is positive, a maximizer can be chosen on an aligned pair
> `(i,j)` attaining the right-hand side, with
> \[
> q_i=\frac{e^{a_j/2}}{e^{a_i/2}+e^{a_j/2}},\qquad
> q_j=\frac{e^{a_i/2}}{e^{a_i/2}+e^{a_j/2}},
> \]
> and all other coordinates zero.  Over the open simplex the same expression
> is the supremum.  It is attained there only in the exceptional cases in
> which a full-support optimizer exists.

The chemical corollary should then be stated separately:

> **Corollary (fixed-temperature finite-state adsorption model).**  Suppose an
> exhaustive common state set has endpoint-independent positive base weights
> `b_i`, state stoichiometries `s_i`, and payloads `c_i`, and its endpoint
> probabilities satisfy
> \[
> P_x(i)=\frac{b_i e^{s_i\cdot x}}{\sum_jb_je^{s_j\cdot x}}
> \]
> at two fixed-temperature protocols `x_r,x_a`.  Then the signed equilibrium
> payload swing is bounded above by the theorem with
> `a_i=s_i dot (x_a-x_r)`.  The bound is exact as a supremum over all positive
> base-weight vectors, not necessarily for the specified sorbent.

That wording prevents the theorem from silently changing a class envelope
into a material prediction.

## 7. Minimum additions required before submission

1. A complete proof with compactness, repeated-score, optimizer, and open-
   simplex details.
2. An explicit invariance and modeling ledger: common shifts, units, support,
   state refinement, exhaustive-state assumption, fixed temperature, and
   path-dependent payload.
3. A theorem showing the coarse range-only bound can be arbitrarily loose,
   plus a chemically interpretable realization.
4. A constrained-baseline extension or a convincing explanation of why the
   unconstrained envelope alone changes a real screening decision.
5. A protocol- and denominator-matched numerical example using the new
   multi-state theorem.  If none can be supported, remove record-language and
   present the paper as a mathematical note.
6. A strengthened prior-art search in robust Bayes, fractional programming,
   moment problems, covariance inequalities, and exponential families.
7. Removal of all isolated-molecule quantum calculations from the evidentiary
   chain.
8. Strict separation of uptake, equilibrium swing, released working capacity,
   product retention, and cycle durability.

## 8. Recommended title and claim language

The current title's word “cooperative” is not a theorem hypothesis and may
overstate the application.  Prefer:

> **Exact Payload-Aligned Working-Capacity Envelopes for Finite-State
> Exponential-Tilt Adsorption Models**

Acceptable novelty sentence:

> Classical Hilbert-metric and likelihood-ratio theory provides a sharp
> range-only tanh-quarter bound, and each two-state adsorption slice is
> established.  The present work derives a payload-resolved finite-state
> envelope and protocol-set exclusion formulation not found in the checked
> sources; priority and practical value remain subject to external review.

Prohibited language includes “new carbon-capture material,” “record
certificate,” “universal capacity law,” “validated DAC predictor,” and “first
theorem of its kind.”

## 9. Final recommendation

The main identity is suitable as the mathematical spine of a paper, but the
current package is not yet safe for Journal of Mathematical Chemistry.  Without
a nontrivial chemical state example or constrained-baseline extension, I would
recommend **REJECT as too elementary and insufficiently chemically important**.
With the repairs above, especially a model in which payload alignment changes a
protocol-screening conclusion, the manuscript could become suitable for
external review.  Adsorption is a riskier target because its official scope
expects significant theoretical insight rather than routine capacity
screening; the lack of experimental validation is not fatal, but the model
must do more than restate optimized two-state delivery.
