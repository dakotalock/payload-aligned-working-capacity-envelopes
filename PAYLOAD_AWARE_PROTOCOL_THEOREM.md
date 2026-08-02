# Payload-aware protocol envelopes for finite sorbent state models

**Status:** **PROVED** for the declared finite exponential-tilt model.  The
optimization argument is elementary finite-dimensional convex analysis.  Its
use as a protocol-locked sorbent exclusion certificate is
**PROVISIONALLY NOVEL** pending the documented source audit and external
specialist review.

## 1. Setting

Let the admissible states be indexed by \(i=1,\ldots,N\).  State \(i\) has
a retained-and-releasable carbon payload \(c_i\in\mathbb R\) and a protocol
score \(a_i\in\mathbb R\).  If \(q=(q_i)\) is the regeneration-endpoint
distribution, the adsorption endpoint obtained by an exponential protocol
tilt is

\[
 p_i=\frac{q_i e^{a_i}}{\sum_jq_je^{a_j}}.
\]

The endpoint working payload is

\[
 W(q)=\sum_i(p_i-q_i)c_i.
\]

For a multicomponent equilibrium protocol one has

\[
 a_i=s_i\mathbin\cdot\Delta x,
\]

where \(s_i\) is the state's stoichiometric vector and \(\Delta x\) is the
change in log activities or other reduced endpoint fields.  The theorem does
not assume that every abstract state is chemically realizable; the state set
must be independently declared.

## 2. Exact pairwise envelope

**Theorem 1 (payload-aware exponential-tilt envelope).**  Over all probability
vectors \(q\) on the declared state set,

\[
\boxed{
 \sup_q W(q)
 =
 \max\!\left\{0,
 \max_{i,j:\,(c_i-c_j)(a_i-a_j)>0}
 |c_i-c_j|\,
 \tanh\!\left(\frac{|a_i-a_j|}{4}\right)
 \right\}.}
\]

The maximum is attained by a distribution supported on one optimizing pair.
If strictly positive probability is required for every declared state, the
same expression is the supremum; it is approached by assigning arbitrarily
small positive mass to all other states.  For a genuine two-state model the
bound is attained with strictly positive probabilities.

### Proof

Put \(r_i=e^{a_i}>0\) and \(m=\sum_iq_ir_i\).  Then

\[
 W(q)=\frac{\sum_iq_ic_ir_i}{m}-\sum_iq_ic_i.
\]

Fix a feasible value \(m\in[\min_i r_i,\max_i r_i]\).  On the polytope

\[
 \mathcal Q_m=
 \left\{q_i\ge0:\ \sum_iq_i=1,\quad\sum_iq_ir_i=m\right\},
\]

the displayed expression is linear in \(q\).  Every extreme point of
\(\mathcal Q_m\) has support on at most two states: if three positive
components had distinct \(r_i\), there would be a nonzero perturbation of
those three components preserving both equality constraints; if some of the
three \(r_i\) coincide, mass can be shifted between equal-\(r\) states until
one component vanishes without changing feasibility, while a linear
objective is maximized at an endpoint of that shift.  A linear functional on
the compact polytope therefore has an optimizer with support at most two.

It remains to optimize a two-state distribution.  For states \(i,j\), let
\(q_i=t\), \(q_j=1-t\).  Direct substitution gives

\[
 W(t)=(c_i-c_j)
 \frac{t(1-t)(r_i-r_j)}{tr_i+(1-t)r_j}.
\]

If \((c_i-c_j)(r_i-r_j)\le0\), its maximum over \(t\in[0,1]\) is zero,
attained at an endpoint.  Otherwise differentiation gives the unique
interior maximizer

\[
 t_* = \frac{\sqrt{r_j}}{\sqrt{r_i}+\sqrt{r_j}},
\]

and

\[
 W(t_*)
 =|c_i-c_j|
 \frac{|\sqrt{r_i}-\sqrt{r_j}|}
 {\sqrt{r_i}+\sqrt{r_j}}
 =|c_i-c_j|
 \tanh\!\left(\frac{|a_i-a_j|}{4}\right).
\]

Maximizing over pairs proves the formula.  QED.

## 3. Multicomponent corollary

**Corollary 2 (pairwise stoichiometric envelope).**  For states
\((s_i,c_i)\) and protocol change \(\Delta x\), every finite-state
equilibrium model of the form

\[
 P_x(i)=\frac{b_i e^{s_i\cdot x}}{\sum_jb_j e^{s_j\cdot x}},
 \qquad b_i>0,
\]

satisfies

\[
\boxed{
 W\le
 \max\!\left\{0,
 \max_{i,j:\,(c_i-c_j)(s_i-s_j)\cdot\Delta x>0}
 |c_i-c_j|
 \tanh\!\left(
 \frac{|(s_i-s_j)\cdot\Delta x|}{4}
 \right)
 \right\}.}
\]

This is never weaker than the coarse bound
\(C\tanh[D(\Delta x)/4]\) when all payloads lie in an interval of width
\(C\).  It is strictly stronger whenever the states attaining the largest
protocol-score separation do not also carry the largest payload separation.

## 4. Robust protocol uncertainty

Let the possible protocol changes form a compact set \(U\subset\mathbb R^d\),
and write its support function as

\[
 h_U(d)=\max_{v\in U}d\cdot v.
\]

**Corollary 3 (exact worst-case envelope over protocol uncertainty).**

\[
\boxed{
 \sup_{v\in U}\sup_q W(q;v)
 =
 \max\!\left\{0,
 \max_{i,j:c_i>c_j}
 (c_i-c_j)
 \tanh\!\left(
 \frac{[h_U(s_i-s_j)]_+}{4}
 \right)
 \right\},}
\]

where \([z]_+=\max\{z,0\}\).  The result follows from Theorem 1, monotonicity
of \(\tanh\), compactness of \(U\), and interchange of two finite maxima.  If
\(U\) is the axis-aligned box with center \(u\) and half-widths \(\rho_k\),

\[
 h_U(d)=d\cdot u+\sum_k\rho_k|d_k|.
\]

## 5. Sharp target exclusion criterion

For a target \(B>0\), a necessary and, over freely selectable base weights,
sufficient condition for \(W\ge B\) is that at least one ordered pair with
\(c_i-c_j>B\) obey

\[
\boxed{
 (s_i-s_j)\cdot\Delta x
 \ge
 4\operatorname{artanh}\!\left(\frac{B}{c_i-c_j}\right).}
\]

Thus a large protocol width is not enough.  The protocol must separate two
states in the correct direction, and those same states must differ by enough
releasable carbon payload.

## 6. Finite-cycle corollary

If the expected payload itself follows the declared two-leg scalar
first-order relaxation model, with rates \(k_a,k_r\) and leg times
\(t_a,t_r\), Theorem 1 combines with the exact periodic-cycle factor

\[
 F_{\rm cyc}=
 \frac{(1-e^{-k_at_a})(1-e^{-k_rt_r})}
 {1-e^{-k_at_a-k_rt_r}}
\]

to give

\[
 W_{\rm cyc}\le F_{\rm cyc}\sup_q W(q).
\]

This kinetic corollary does not cover an arbitrary multistate Markov process;
it assumes scalar affine relaxation of the retained-payload expectation on
each leg.

## 7. Scope

The theorem is an upper-envelope and exclusion result.  It does not show that
the optimizing two-state chemistry exists, that its base weights can be
tuned independently, or that equilibrium is reached in a finite cycle.  It
also does not validate a molecular candidate.  Those require phase-resolved
thermodynamics, kinetics, transport, recovery, and cycling data.
