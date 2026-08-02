# Superseded hostile referee report on an earlier manuscript

> **Historical document.** The objections below refer to an earlier draft.
> Repairs are recorded in `REVISION_LOG.md`; the controlling final reviews are
> `FINAL_PROOF_REFEREE.md` and `FINAL_SUBMISSION_AUDIT.md`. This file must not be
> uploaded with the manuscript.

**Manuscript:** *Exact Payload-Aligned Working-Capacity Envelopes for
Finite-State Exponential-Tilt Adsorption Models*

**Review date:** 2026-08-02

**Recommendation:** **MAJOR REVISION — not yet acceptable for submission.**

The central identity in Theorem 4.1 appears correct, Proposition 4.2 is a
valid conservative Lipschitz estimate, and Theorem 5.2 is a correct
support-function reduction for the quantifiers actually displayed.  I found
no fatal mathematical error in those results.  The manuscript is unusually
careful about what it does not prove.

Nevertheless, I would presently recommend rejection at the *Journal of
Mathematical Chemistry*.  The principal obstacle is not algebra; it is the
combination of (i) an elementary theorem with a serious unresolved-priority
risk, and (ii) no source-grounded chemical example that actually uses the
new multistate refinement.  The TriH and TAMM calculations use a coarse
ceiling inversion rather than the payload-aligned theorem's distinctive
content.  Several smaller mathematical and editorial defects also require
repair.

## 1. Classification of objections

### Fatal objections

**None presently identified.**  In particular, I did not find a
counterexample to Theorem 4.1 or Theorem 5.2 under their declared hypotheses.

There is, however, one potentially fatal external issue: an exact prior theorem
in robust Bayesian posterior-expectation optimization, linear-fractional
moment problems, or covariance inequalities could eliminate the claimed
novelty.  The current negative search does not resolve this.  That is a
priority risk, not a demonstrated mathematical failure.

### Major objections

1. The chemical importance of the new identity is not established.
2. The novelty audit remains insufficient for such an elementary theorem.
3. The real-material examples do not exercise the new multistate result.
4. The equilibrium/full-support interpretation is inconsistent in one
   corollary.
5. The AI disclosure admits incomplete personal verification, creating an
   authorship and editorial-accountability problem.
6. The repository is described as public but is not identified or archived in
   the manuscript.

### Minor objections

1. Several edge cases and quantifiers need correction.
2. One numerical-illustration sentence is false as written.
3. Some “robust” terminology survives despite the manuscript's own warning.
4. The coarse theorem's proof omits the zero-oscillation case.
5. The final build must retain the verified DOI and arXiv links now present.

## 2. Theorem 4.1: mathematical audit

### 2.1 Result

Theorem 4.1 states, for

\[
 (T_aq)_i=\frac{q_i e^{a_i}}{\sum_kq_ke^{a_k}},\qquad
 W(q)=\langle c,T_aq-q\rangle,
\]

that the maximum over the closed simplex equals the largest
payload-aligned two-state value

\[
 |c_i-c_j|\tanh(|a_i-a_j|/4),
\]

with zero included.

**Verdict: correct under the finite closed-simplex hypotheses.**

The proof correctly:

1. establishes existence on the compact simplex;
2. fixes the denominator (m=q\cdot e^a);
3. obtains a linear objective on a polytope with two affine equalities;
4. shows an extreme optimizer can use at most two states; and
5. optimizes the remaining two-state rational expression exactly.

The repeated-score case is handled adequately by the rank argument.  The
explicit optimizer in equation (4.2) has the correct orientation and weights.

### 2.2 Required corrections

**Minor — undefined maximum over an empty set.**  In lines 250--263, the
inner maximum is undefined if there is no aligned pair, including (N=1) or
constant scores.  The prose says zero is included, but the displayed formula
is not formally defined.  Write the right-hand side as a maximum of the set

\[
 \{0\}\cup\{(c_i-c_j)\tanh[(a_i-a_j)/4]:1\le i,j\le N\},
\]

or explicitly declare the empty-inner-maximum convention.

**Minor — state (N\ge1) in the theorem.**  This is implicit in the model but
should be visible in the theorem.

**Minor — full-support attainability should be sharper.**  Lines 264--268 say
the open-simplex supremum is attained whenever an optimizing distribution is
compatible with full support.  This is true but vague.  The paper should say
that the boundary optimizer normally makes the result only a supremum for a
physical equilibrium with all finite positive base weights; a genuine
two-state model is the clean attaining case.

**Minor — signed versus absolute range comparison.**  Theorem 4.1 is a signed
positive-direction envelope, while Proposition 3.1 bounds an absolute
difference.  The orientation remark repairs the mathematics, but the
comparison in Section 4.2 should repeatedly call the new quantity the
“positive signed envelope.”  Otherwise readers may incorrectly conclude that
the range-only absolute bound is intrinsically loose for absolute swing.  In
the three-state example, the large oppositely directed carbon swing is exactly
what the signed theorem discards.

### 2.3 Scientific significance

The theorem is elegant but mathematically elementary.  Denominator fixing,
two-moment extreme points, and two-state optimization are established tools.
The paper therefore needs more than formal correctness.  It must demonstrate
that retaining payload--score alignment resolves a chemically meaningful
decision that existing Hilbert/TV or Langmuir formulas do not.

At present, it does not.  The only multistate application is a hypothetical
three-vector humidity example.  This is the manuscript's largest weakness.

## 3. Proposition 4.2: baseline-neighborhood audit

### 3.1 Correctness

Proposition 4.2 claims

\[
 W(q)\le W(q^0)+C(\kappa+1/2)\delta,
 \qquad \|q-q^0\|_1\le\delta,
\]

where (C=\max c-\min c) and
(\kappa=e^{\max a-\min a}).

**Verdict: correct.**  The proof obtains

\[
 \|T_aq-T_aq^0\|_1\le2\kappa\|q-q^0\|_1
\]

and then uses the sharp (C\|p-p'\|_1/2) expectation estimate twice.  The
constant is conservative but valid, including when (q^0) lies on the
boundary.

### 3.2 Major significance objection

The result is a straightforward global Lipschitz estimate and is likely
standard.  It should not be advertised as an independent novelty.  More
importantly, it does not solve the practical problem of constraining unknown
baseline free energies: for large score oscillation, (kappa) makes the bound
nearly vacuous.

The paper would be substantially stronger with a constrained-baseline
optimization theorem.  If (q) belongs to a measured polytope or has
componentwise bounds, denominator fixing gives a family of linear programs
indexed by (m).  Even a certified one-dimensional algorithm, rather than a
closed formula, would provide real chemical value.  Without that extension,
the “measured-baseline” subsection feels appended to answer a referee rather
than integrated into the paper's main contribution.

### 3.3 Minor presentation objection

The theorem provides a one-sided upper bound, but the proof obtains an
absolute difference bound.  State the stronger absolute inequality first and
derive the one-sided form as a corollary.  That would make the logic cleaner
and avoid suggesting that the sign received special treatment.

## 4. Proposition 4.3: misalignment counterexample

The construction

\[
 (c,a)=(0,0),(C,\varepsilon),(0,M),\quad M>\varepsilon,
\]

is correct for the positive signed envelope.  The only positively aligned
payload-changing pair is states 2 and 1, so the exact value is
(C\tanh(\varepsilon/4)), while the global range bound is
(C\tanh(M/4)).

**Minor quantifier defect.**  Lines 405--416 say “for every positive
`C`, `M`, and `epsilon`” and then impose `M > epsilon`.  Quantify directly
over `C > 0` and `M > epsilon > 0`.

**Major chemical-relevance defect.**  The subsequent sentence calls this a
humidity-sensitive empty state, but no chemistry establishes that the chosen
scores and payloads describe a realizable adsorption system.  Keep the
abstract counterexample, but label the humidity interpretation hypothetical
unless a published state model supplies those stoichiometries.

## 5. Theorem 5.2: protocol-set exclusion audit

### 5.1 Correctness

The displayed quantifiers are

\[
 \sup_{v\in U}\max_{q\in\Delta_N}W(q;v).
\]

For a finite pair set and compact (U), interchanging the finite maximum and
the supremum is valid.  For each ordered payload-decreasing-to-increasing pair,
monotonicity reduces the score optimization to the support function
(h_U(s_i-s_j)), with a positive part.  The axis-aligned box formula is also
correct.

**Verdict: mathematically correct.**

### 5.2 Major interpretation objection

This is a union envelope over both protocols and freely variable baseline
weights.  It is useful for a uniform negative certificate: if this largest
possible value is below a target, every member of the declared class fails.
It is not robust positive performance and it does not keep one material's
baseline weights fixed while varying the protocol.

The prose mostly acknowledges this, but “robust sorbent specialization” in
the introduction and “box-robust result” at line 686 reintroduce the
ambiguous term.  Use “protocol-set exclusion envelope” everywhere.

### 5.3 Full-support inconsistency

Corollary 5.1 begins with the equilibrium family (2.3), where (b_i>0), but
then says the bound is exact after optimization over baseline weights on the
closed simplex.  Positive (b_i) generate a full-support (q), not the
closed-simplex boundary.  The correct physical statement is:

> the expression is the supremum over positive base weights and is the
> maximum over their closed-simplex closure.

This is a **major logical consistency issue**, although not a failure of the
underlying inequality.

### 5.4 Minor wording defect

Lines 480--482 say “if its right-hand side lies below a target for every
admissible protocol.”  The right-hand side has already maximized over all
admissible protocols and is one scalar.  Write simply: “if the right-hand
side lies below a target, no admissible protocol and no baseline distribution
in the declared class reaches that target.”

## 6. Proposition 3.1 and the classical comparison

The total-variation proof is standard and essentially correct.

**Minor edge-case gap.**  At (Omega=0), the displayed fraction
((1-\alpha)(\beta-1)/(\beta-\alpha)) is (0/0).  Handle (Omega=0)
separately, where (p=q), before assuming (Omega>0).

**Minor support inaccuracy.**  Immediately after Proposition 3.1, the text
says that for the tilt, (Omega=\max_i a_i-\min_i a_i).  If (q) is on the
closed-simplex boundary, the likelihood-ratio oscillation is over
(operatorname{supp}q), and can be strictly smaller.  The global score range
is still a valid uniform upper bound.  State equality for full support and an
inequality otherwise.

## 7. Corollary 6.1 and inverse arithmetic

The pairwise inversion is correct for the freely selectable class envelope.
The strict payload-gap condition (c_i-c_j>B) is required for finite scores
and is correctly included.

The TriH and TAMM calculations, however, use a global declared ceiling (C),
not an identified payload pair (C_{ij}).  The necessary scalar inequality

\[
 \Omega\ge4\operatorname{artanh}(B/C)
\]

does follow from the classical global range bound, but it is not an
application of the distinctive payload-aligned pair theorem unless a pair
with that payload gap and the required score is identified.  The text should
say this explicitly.

This matters because the manuscript's only real-material arithmetic does not
test the proposed new refinement.  It tests the established tanh-quarter
range bound.

## 8. Proposition 7.1: scalar finite-cycle model

The affine recurrence, uniqueness condition, and attenuation formula are
correct.  The condition (k_at_a+k_rt_r>0) gives (AR<1), hence a unique
periodic fixed point.  The zero-exposure edge cases are handled.

The result is elementary and wholly conditional on a scalar closed relaxation
law.  It should remain outside the abstract's principal novelty sentence and
must not be described as a kinetic bound for finite-state adsorption generally.
The current manuscript mostly respects this.

One wording repair is needed: “with equality at zero if either leg has zero
exposure” should read “and (F_{\rm cyc}=0) if either leg has zero exposure.”

## 9. Computational and chemical examples

### 9.1 Humidity illustration

The computations agree with the formulas, but line 618 says the coupled
payload-aware bound “rises with (h) until the ordering changes.”  For the
printed states, the carbon-bearing state (s_3=(1,2)) retains a growing score
gap (2+2h) over state (s_1=(0,0)), so the exact positive envelope continues
to rise after its ordering relative to (s_2=(0,4)) changes at (h=1).
This sentence is false and should be removed or corrected.

The example is dimensionless and hypothetical.  It illustrates the theorem
but does not demonstrate chemical utility.  The phrase “humidity-sensitive
state” is permissible only as an interpretation, not as validation.

### 9.2 Public N5-dGA humidity data

The newly added six-observation table is a genuine improvement.  It prints
all three dry and all three humid uptake replicates, states the protocol,
identifies the official CC BY 4.0 source workbook, recomputes the means and
sample standard deviations correctly, and does not pretend that six uptake
observations identify an equilibrium mechanism.  The dry mean is `2.93`, the
humid mean is `6.57`, the difference is `3.64 mmol g^-1`, and the ratio is
about `2.24`, consistent with the displayed values.

This section supplies a source-grounded reason to care about humidity, but it
does **not** solve the principal chemical-significance objection.  As the
manuscript correctly admits, those data provide no finite state polytope,
payload vector, or state-score contrasts.  They cannot distinguish the two
mechanisms in Figure 3 and therefore do not test Theorem 4.1.  Describe the
table as motivation and an identifiability limitation, not empirical support
for the new theorem.

### 9.3 TriH

The reported (8.9\ \mathrm{mmol\,g^{-1}}), (20^\circ\mathrm C), (80\%\)
RH, (200\) sccm, and (9.14\ \mathrm{mmol\,g^{-1}}) ceiling are supported by
Huang et al.  The manuscript correctly says that this is dynamic uptake, not
released cyclic working capacity.

Nevertheless, the example risks confusing readers because it treats a
kinetically flow-dependent uptake as an equilibrium endpoint change only for
arithmetic.  Since the resulting formula is established prior art and does
not use the multistate refinement, it adds little scientific value.  I
recommend moving it to an appendix or omitting it.

### 9.4 TAMM

The formula and arithmetic for a declared two-CO2-per-molecule dry
pairwise-carbamate model are correct.  Chernikova et al. did study TAMM
immobilized on silica under CO2-rich conditions.  The manuscript correctly
disclaims neat humid-DAC phase existence and performance.

Still, the example is speculative and editorially distracting.  The
(15.127\ \mathrm{mmol\,g^{-1}}) number is not a universal TAMM ceiling under
humid chemistry; different bicarbonate or cooperative stoichiometries change
the formal count.  The (0.95) and (0.90) factors are illustrative and have
no source.  This gives the appearance of candidate promotion without evidence.
Remove TAMM from the main text, figure, table, abstract metadata, and
highlights.  If retained at all, place it in a boxed hypothetical example
explicitly titled “declared stoichiometry, not a material prediction.”

### 9.5 Missing decisive example

The paper needs one of the following before journal submission:

1. a source-grounded multistate adsorption model with printed carbon and
   water stoichiometries, payloads, and a protocol interval, for which the
   payload-aware bound changes an exclusion conclusion relative to the coarse
   bound; or
2. a stronger constrained-baseline theorem that is independently useful even
   without a real-material data case.

Without either, the paper reads as a correct mathematical note whose chemical
application remains conjectural.

## 10. Novelty and prior art

The manuscript uses appropriately modest phrases such as “no checked source”
and “provisionally novel.”  It correctly concedes:

- classical Birkhoff--Bushell/Hilbert contraction structure;
- the sharp total-variation relation;
- robust-Bayesian denominator fixing;
- classical two-state/Langmuir delivery optimization; and
- established protocol-specific adsorption metrics.

This is good practice, but not yet enough.  The exact identity is so short
that it is likely to exist under different terminology.  The final search
must include primary sources on:

- extreme posterior expectations under unrestricted prior classes;
- density-ratio and likelihood-ratio classes;
- linear-fractional moment problems;
- exact covariance bounds over probability simplices;
- generalized Grüss and Kantorovich inequalities;
- Charnes--Cooper transformations; and
- extremal distributions with one moment constraint.

The novelty claim should remain a **new formulation/application**, not a new
fundamental theorem, unless independent experts confirm priority.

There is also a duplicated conceptual claim in the introduction: it calls the
protocol-set result a “robust sorbent specialization,” despite later explaining
that it is not a robust performance guarantee.  Replace “robust” there.

## 11. Reproducibility and build

The supplied PDF compiles without undefined-reference or citation warnings,
and the log reports 16 pages.  The printed state tables and formulas suffice
to reconstruct the deterministic illustrations.

One major problem remains.

1. **Major:** the data/code availability section refers to “a public research
   repository” but provides no URL, release tag, commit hash, or archival DOI.
   A reproducibility claim must identify the exact version reviewed.

The current bibliography does render the Cohen--Fausti arXiv URL and DOI
links for the journal sources; preserve those fields in the submission build.

The numerical tests verify implementation, not theorem truth; the manuscript
correctly says so.

## 12. Authorship and AI disclosure

Transparency is commendable, but the sentence

> “The author does not claim to have independently derived or personally
> verified every intermediate calculation”

is a serious editorial problem.  Journals require the human author to take
accountability for the work.  The following sentence says the author assumes
responsibility, but the two assertions sit uneasily together.

This cannot be repaired merely by hiding AI use or softening the wording.  The
author must personally verify every result material to the paper, preserve the
transparent AI disclosure, and then state unambiguously that the author has
reviewed and takes responsibility for the manuscript's content.  Until that
verification occurs, submission is premature.

## 13. Line-level minor corrections

1. **Introduction:** replace “robust sorbent specialization” with
   “protocol-set sorbent exclusion specialization.”
2. **After Proposition 3.1:** distinguish full-support equality
   (Omega=\operatorname{osc}a) from the boundary-support inequality.
3. **Theorem 4.1:** define the no-aligned-pair case formally.
4. **Proposition 4.3:** quantify (M>\varepsilon>0) directly.
5. **Corollary 5.1:** replace closed-simplex exactness by open-simplex
   supremum/closed-simplex closure.
6. **After Theorem 5.2:** remove the redundant phrase “for every admissible
   protocol.”
7. **Proposition 7.1:** rewrite the zero-exposure sentence.
8. **Section 8.1:** correct the statement about what occurs when the state
   ordering changes.
9. **Section 8.3:** replace “box-robust” with “protocol-box exclusion.”
10. **Availability statement:** add repository URL and immutable version.

## 14. Required revision before external submission

I would require all of the following.

1. Correct every mathematical edge case and full-support inconsistency above.
2. Complete a broader exact-result prior-art audit.
3. Either add a source-grounded multistate chemical application or add a
   materially stronger constrained-baseline result.
4. Remove or demote TAMM and the TriH inverse arithmetic from the main
   evidentiary narrative.
5. Recast Theorem 5.2 terminology as a union/exclusion envelope throughout.
6. Add an immutable repository link and exact reproduction version.
7. Have the human author verify every principal derivation and revise the AI
   disclosure consistently with actual accountability.
8. Run a second independent mathematical review after revision.

## 15. Final verdict

**Mathematical validity:** The central finite-state results appear correct.

**Novelty:** **DISPUTED / PROVISIONAL.**  The exact payload-aligned assembly
was not located in the checked sources, but it is an elementary consequence
of established machinery and remains vulnerable to broader prior art.

**Chemical contribution:** **NOT YET DEMONSTRATED.**  Current chemical
examples do not use the distinctive multistate theorem in a source-grounded
way.

**Submission verdict:** **MAJOR REVISION.**  I would not submit the current
version to the *Journal of Mathematical Chemistry*.  The paper could become
credible after the revisions above.  Without a real multistate application or
a stronger constrained-baseline theorem, I expect desk rejection for limited
chemical importance even though the algebra is sound.
