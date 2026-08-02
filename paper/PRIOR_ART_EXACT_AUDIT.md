# Exact Prior-Art Audit for the Payload-Aligned Exponential-Tilt Identity

**Audit date:** 2026-08-02  
**Claim audited:** Theorem 4.1 (`thm:main`) in `main.tex`  
**Audit status:** **PROVISIONALLY NOVEL**, with substantial priority risk from adjacent classical literatures  

## 1. Exact mathematical claim

For fixed finite vectors \(a,c\in\mathbb R^N\), a baseline probability vector
\(q\in\Delta_N\), and its exponential tilt

\[
p_i=\frac{q_i e^{a_i}}{\sum_j q_j e^{a_j}},
\qquad
W(q;a,c)=\sum_i p_i c_i-\sum_i q_i c_i,
\]

the manuscript proves

\[
\max_{q\in\Delta_N}W(q;a,c)
=\max\!\left(
\{0\}\cup
\left\{(c_i-c_j)\tanh\!\left(\frac{a_i-a_j}{4}\right):i,j\right\}
\right).
\]

Equivalently, only payload--score aligned pairs contribute positively, and an
optimizer can be chosen on one such pair with weights proportional to the
opposite square roots of the likelihood factors.  Writing \(r_i=e^{a_i}\), the
same objective is

\[
W(q;a,c)=\frac{\operatorname{Cov}_q(c,r)}{\mathbb E_q r}.
\]

The novelty question is therefore **not** whether exponential tilting,
hyperbolic-tangent bounds, fractional-program linearization, or two-point
extremizers are known.  They are.  The narrow question is whether the exact
finite-state, payload-resolved maximum above has already been stated.

## 2. Search scope and limitations

The search used exact formulas and terminology from several fields:

- robust Bayes, posterior-expectation bounds, interval priors, and density-ratio
  classes;
- linear and nonlinear fractional programming, Charnes--Cooper, Dinkelbach,
  and ratio-linear linearization;
- extreme points of moment sets, Richter--Rogosinski/Richter--Tchakaloff
  reduction, and finite-support extremizers;
- Chebyshev functionals, Korkine covariance identities, Grüss inequalities,
  and Kantorovich-type inequalities;
- Hilbert projective metric, base norm, total variation, likelihood-ratio
  oscillation, and the sharp \(\tanh(H/4)\) bound;
- exact and formula-based searches for maximum prior-to-posterior expectation
  change under a fixed likelihood vector.

Primary publisher pages, DOI records, author/institution repositories, arXiv
records, and full TeX sources were checked where accessible.  Full source was
checked for Reeb--Kastoryano--Wolf and Cohen--Fausti.  Several older robust
Bayes papers were available only through publisher abstracts, institutional
metadata, or working-paper versions during this audit.  A negative search is
not a proof of priority.

## 3. Closest exact results

| Source | Exact result checked | Overlap with Theorem 4.1 | Missing element | Novelty impact |
|---|---|---|---|---|
| Reeb, Kastoryano & Wolf (2011), Proposition 7 and Corollary 15 | For normalized elements of a proper cone, one half of the base-norm distance is bounded by \(\tanh(H/4)\); stronger bounds retain the extrema of the density ratio. The authors prove sharpness when only Hilbert distance is retained. | Supplies the manuscript's sharp range-only tanh-quarter envelope after duality to bounded observables. It also explains the square-root likelihood ratio appearing in the equality case. | It optimizes distinguishability over a whole dual unit ball and retains only global density-ratio extrema. It does not retain a fixed statewise payload vector or select a pair by simultaneous payload and likelihood alignment. | The tanh-quarter constant and its sharpness are **established**, not novel. The payload-resolved refinement is not stated there. |
| Cohen & Fausti (arXiv:2309.02413v2, 2024), Theorem `hilbert_and_L1_simplex` and Corollary `tv_H_bound_prob_measures` | On a finite simplex, \(\|\mu-\nu\|_1\le 2\tanh(H(\mu,\nu)/4)\); on general measurable spaces, total variation is bounded by \(\tanh(H/4)\). The paper states sharpness. | Modern probability-measure formulation of the same coarse envelope used in the manuscript. | No fixed payload--score alignment and no maximization of prior-to-posterior change over the baseline law for a prescribed finite likelihood vector. | Useful recent citation, but not the origin of the tanh-quarter inequality; Reeb et al. already contain the general base-norm form. |
| DeRobertis & Hartigan (1981) | Introduces interval/density-ratio classes of priors and bounds induced posterior inferences. | Establishes that likelihood-ratio-constrained posterior expectation optimization is a classical robust-Bayes problem. | The feasible prior class is defined relative to a reference measure and the target is a posterior bound, not the posterior-minus-its-own-prior expectation optimized over the entire simplex. No aligned-pair formula was located. | Strong adjacency and priority risk; no exact identity located. |
| Lavine (1991) | Converts ratio-linear Bayesian sensitivity problems into sequences of linear problems. | Closely parallels the manuscript's denominator-fixing step. | Provides an algorithmic linearization, not the manuscript's closed state-pair formula for the difference of expectations. | The linearization idea is **established** and must not be claimed as new. |
| Lavine, Wasserman & Wolpert (1991) | Bounds posterior expectations with specified prior marginals and gives a general robustness theorem. | Shows that posterior expectation extremization over convex prior classes was already a mature subject. | Different feasible set and no exact payload-aligned exponential-tilt identity located. | Adjacent; raises priority risk but does not presently subsume the claim. |
| Wasserman, Lavine & Wolpert (1993) | Converts nonlinear posterior-expectation optimization into families of linear optimizations. | Directly overlaps the fixed-denominator reduction. | No closed maximum over aligned pairs was located, and the paper studies general robustness classes rather than the specific self-referenced difference \(E_p c-E_q c\). | The method is **established**; the closed form may still be new. |
| Geweke & Petrella (1998) | Computes exact posterior-expectation bounds over density-ratio classes using posterior simulator output. | Demonstrates exact robust posterior bounds in a likelihood/density-ratio setting. | Optimizes over a density-ratio neighborhood of a fixed prior, not over all baseline weights followed by one fixed tilt; no payload-pair tanh formula was located. | Strong terminology overlap; no exact theorem located. |
| Cozman (1999) | Reduces posterior bounds for convex sets of priors and likelihoods to fractional programming; relates Lavine's procedure to Dinkelbach and White--Snow to Charnes--Cooper. | Confirms that the fractional-programming viewpoint is established. | The manuscript objective is a linear-fractional term **minus a linear term**, and the paper does not state the pairwise payload-aligned optimum found here. | Fractional-program interpretation is not novel; exact identity not located. |
| Charnes & Cooper (1962) | Transforms a linear-fractional program into a linear program under the usual positivity assumptions. | Foundational denominator-normalization machinery. | Does not by itself handle or solve the manuscript's self-referenced difference objective, nor produce the two-state tanh formula. | Standard background only. |
| Dinkelbach (1967) | Parametric solution method for nonlinear fractional programs. | Background for ratio-valued optimization and Lavine-type algorithms. | No payload-resolved closed form. | Standard background only. |
| Winkler (1988) | Characterizes extreme points of probability-measure sets with finitely many generalized moment constraints and uses them to optimize affine functionals. | The fixed-denominator slice in the manuscript has normalization plus one moment equality, so support on at most two states is a standard finite-dimensional corollary. | Does not perform the remaining pairwise optimization or derive the aligned payload--score formula. | The support-two reduction is **established**, not independently novel. |
| Grüss/Korkine/Chebyshev-functional literature | The covariance identity expresses \(\operatorname{Cov}_q(c,r)\) as a weighted sum of pairwise products \((c_i-c_j)(r_i-r_j)\); Grüss-type estimates bound it using global ranges. | Explains why pair alignment controls the sign and supplies coarser range bounds. | Standard inequalities discard which payload contrast occurs on which likelihood pair and do not yield the exact normalized maximum over \(q\) found here. | The covariance representation and alignment intuition are standard; the exact normalized envelope was not located. |
| Kantorovich-type inequalities | Classical inequalities control products such as an average of a positive variable times an average of its reciprocal using its extrema. | Shares the same square-root/end-point algebra that often yields sharp two-point equality cases. | No checked Kantorovich result includes an arbitrary second payload vector \(c\) and the statewise alignment needed for the manuscript identity. | Related algebra, but not an equivalent theorem in the checked sources. |

## 4. Why the closest tanh-quarter theorem does not imply the exact identity

For \(p_i/q_i=r_i/\mathbb E_qr\), Reeb et al.'s Proposition 7 and its
probability-simplex specialization give, for \(c\in[c_{\min},c_{\max}]\),

\[
|\mathbb E_p c-\mathbb E_q c|
\le (c_{\max}-c_{\min})
\tanh\!\left(\frac{\max_i a_i-\min_i a_i}{4}\right).
\]

This bound permits the payload range and score range to occur on different
state pairs.  Theorem 4.1 instead retains the joint labeling:

\[
\max_q W(q;a,c)
=\max_{i,j:\,(c_i-c_j)(a_i-a_j)>0}
|c_i-c_j|\tanh\!\left(\frac{|a_i-a_j|}{4}\right).
\]

Thus the coarse projective bound cannot recover the exact result unless an
extreme-score pair also carries the relevant extreme payload contrast.  The
manuscript's three-state examples correctly expose this difference.

## 5. Why robust-Bayes posterior bounds do not obviously imply the identity

If \(q\) is called a prior and \(r=e^a\) a likelihood, then \(p\) is its
posterior.  Robust-Bayes papers generally hold fixed a reference prior or a
convex/density-ratio class and optimize a posterior functional
\(\mathbb E_p c\).  The manuscript instead optimizes

\[
\mathbb E_{p(q)}c-\mathbb E_qc

\]

over the same baseline \(q\) that generates the posterior.  The subtractive
term changes the objective and is the reason a global payload range does not
suffice.  Lavine-type linearization does justify the strategy of fixing the
denominator, but the checked papers do not state the resulting exact
aligned-pair maximum.

## 6. What is established versus potentially new

### Established ingredients

1. Bayes/exponential reweighting of a probability vector.
2. Hilbert projective distance and sharp tanh-quarter base-norm/total-variation
   bounds.
3. Linearization of ratio-valued posterior robustness problems.
4. Charnes--Cooper and Dinkelbach fractional-programming machinery.
5. Extreme-point support reduction under finitely many moment equalities.
6. Korkine's pairwise covariance identity and Grüss-type range bounds.
7. Two-state/Langmuir endpoint optimization and its square-root likelihood
   weights.

### No exact statement located

No checked source states the full combined identity for a **fixed arbitrary
finite payload vector and fixed arbitrary finite exponential score vector**,
optimized over the baseline simplex, with the answer given by the maximum over
payload--score aligned state pairs and the displayed optimizer.

This supports only the label **PROVISIONALLY NOVEL**.  It does not establish
priority.  The result is best described as an exact payload-resolved refinement
or synthesis of established ideas, not as a new contraction theory.

## 7. Priority-risk assessment

**Risk level: moderate to high.**  Reasons:

- the proof is short once denominator fixing and moment-set extremality are
  recognized;
- essentially equivalent formulas may be buried in the large literature on
  weighted Chebyshev functionals, robust Bayes, optimal experimental design,
  or extremal covariance inequalities under different notation;
- abstracts and keyword searches do not expose every theorem in older
  paywalled articles;
- the result may be regarded by some referees as a corollary of standard
  moment-set machinery even if the precise closed form has not been printed.

The correct priority sentence is therefore:

> No checked source states the exact finite-state payload-aligned identity or
> its protocol-set support-function corollary; the result is provisionally
> novel pending specialist review.

The manuscript should not say or imply “first,” “new tanh inequality,” “new
extreme-point principle,” or “new Bayesian robustness method.”

## 8. Required manuscript edits

1. **Retain Reeb--Kastoryano--Wolf (2011) as the primary source for the coarse
   sharp tanh-quarter base-norm inequality.** Cite specifically Proposition 7,
   equations (21) and (23)--(25), and Corollary 15 where appropriate.
2. **Describe Cohen--Fausti as a recent probability-measure formulation, not
   the origin of the bound.** Their finite-simplex theorem and measurable-space
   corollary are useful, but Reeb et al. already prove the general cone/base-norm
   form.
3. **Expand the robustness citation chain.** Add Lavine (1991),
   Lavine--Wasserman--Wolpert (1991), Cozman (1999), and optionally
   DeRobertis--Hartigan (1981) and Geweke--Petrella (1998).  State explicitly
   that denominator fixing and fractional-program linearization are established.
4. **Cite Winkler (1988) for the general moment-set context.** The manuscript's
   finite-dimensional nullspace proof should remain because it is self-contained,
   but support-two extremality should not be presented as a novel principle.
5. **Add the covariance form**
   \(W=\operatorname{Cov}_q(c,e^a)/\mathbb E_qe^a\) and acknowledge the
   classical Korkine/Chebyshev-functional viewpoint.  This makes the exact
   distinction from Grüss range bounds transparent.
6. **Narrow the novelty language.** “Exact payload-resolved refinement and
   protocol application” is defensible. “New inequality framework” is not.
7. **Do not make the chemical application carry mathematical priority.** The
   theorem is abstract; the carbon-capture interpretation is a proposed use and
   must retain its current nonvalidation caveats.

## 9. Audited bibliography

- D. Reeb, M. J. Kastoryano, and M. M. Wolf, “Hilbert's projective metric in
  quantum information theory,” *Journal of Mathematical Physics* **52** (2011),
  082201. [DOI 10.1063/1.3615729](https://doi.org/10.1063/1.3615729),
  [arXiv:1102.5170](https://arxiv.org/abs/1102.5170).
- S. N. Cohen and E. Fausti, “Hyperbolic contractivity and the Hilbert metric
  on probability measures,” arXiv:2309.02413v2 (2024).
  [arXiv](https://arxiv.org/abs/2309.02413).
- L. DeRobertis and J. A. Hartigan, “Bayesian inference using intervals of
  measures,” *The Annals of Statistics* **9** (1981), 235--244.
  [DOI 10.1214/aos/1176345391](https://doi.org/10.1214/aos/1176345391).
- M. Lavine, “Sensitivity in Bayesian statistics: The prior and the
  likelihood,” *Journal of the American Statistical Association* **86** (1991),
  396--399. [DOI 10.1080/01621459.1991.10475055](https://doi.org/10.1080/01621459.1991.10475055).
- M. Lavine, L. Wasserman, and R. L. Wolpert, “Bayesian inference with
  specified prior marginals,” *Journal of the American Statistical Association*
  **86** (1991), 964--971.
  [DOI 10.1080/01621459.1991.10475139](https://doi.org/10.1080/01621459.1991.10475139).
- L. Wasserman, M. Lavine, and R. L. Wolpert, “Linearization of Bayesian
  robustness problems,” *Journal of Statistical Planning and Inference* **37**
  (1993), 307--316.
  [DOI 10.1016/0378-3758(93)90109-J](https://doi.org/10.1016/0378-3758(93)90109-J).
- J. Geweke and L. Petrella, “Prior density-ratio class robustness in
  econometrics,” *Journal of Business & Economic Statistics* **16** (1998),
  469--478.
  [DOI 10.1080/07350015.1998.10524786](https://doi.org/10.1080/07350015.1998.10524786).
- F. G. Cozman, “Calculation of posterior bounds given convex sets of prior
  probability measures and likelihood functions,” *Journal of Computational
  and Graphical Statistics* **8** (1999), 824--838.
  [DOI 10.1080/10618600.1999.10474851](https://doi.org/10.1080/10618600.1999.10474851).
- A. Charnes and W. W. Cooper, “Programming with linear fractional
  functionals,” *Naval Research Logistics Quarterly* **9** (1962), 181--186.
  [DOI 10.1002/nav.3800090303](https://doi.org/10.1002/nav.3800090303).
- W. Dinkelbach, “On nonlinear fractional programming,” *Management Science*
  **13** (1967), 492--498.
  [DOI 10.1287/mnsc.13.7.492](https://doi.org/10.1287/mnsc.13.7.492).
- G. Winkler, “Extreme points of moment sets,” *Mathematics of Operations
  Research* **13** (1988), 581--587.
  [DOI 10.1287/moor.13.4.581](https://doi.org/10.1287/moor.13.4.581).
- G. Grüss, “Über das Maximum des absoluten Betrages von
  \(\frac{1}{b-a}\int_a^b f(x)g(x)\,dx-
  \frac{1}{(b-a)^2}\int_a^b f(x)\,dx\int_a^b g(x)\,dx\),”
  *Mathematische Zeitschrift* **39** (1935), 215--226.
- L. V. Kantorovich, “Functional analysis and applied mathematics,” *Uspekhi
  Matematicheskikh Nauk* **3**(6) (1948), 89--185.
  [MathNet record](https://www.mathnet.ru/eng/rm8775).

## 10. Final verdict

**Exact identity:** no equivalent theorem was located in the checked sources.  
**Ingredients:** overwhelmingly established.  
**Strongest honest claim:** **PROVISIONALLY NOVEL exact payload-resolved
refinement**, pending external review by specialists in robust Bayes and
inequalities.  
**Submission risk:** a referee may regard the result as an elementary corollary
of standard moment-set theory; the paper must earn publication through the
closed form, alignment insight, protocol-set extension, counterexamples, and
carefully delimited carbon-capture use case rather than through claims of a new
general mathematical framework.
