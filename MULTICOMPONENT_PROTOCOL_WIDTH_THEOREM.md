# Multicomponent protocol-width and finite-cycle exclusion certificates

**Status:** **PROVED** within the declared finite-state equilibrium and
first-order relaxation models.  The likelihood-ratio inequality is known
mathematics.  Its multicomponent sorbent-capacity specialization and joint
kinetic screening use are **PROVISIONALLY NOVEL** pending external review.

## 1. Multicomponent equilibrium theorem

Let state \(i\) have a stoichiometric vector
\(s_i\in\mathbb R^d\), whose components count coupled CO2, water,
counterions, or other species.  At fixed temperature and Hamiltonian, write
the state weights at log-activity vector \(x\) as

\[
P_x(i)=\frac{a_i e^{s_i\cdot x}}{\sum_j a_j e^{s_j\cdot x}},
\qquad a_i>0.
\]

Let \(\Delta x=x_a-x_r\), and define the stoichiometric protocol width

\[
D(\Delta x)=
\max_i s_i\cdot\Delta x-min_i s_i\cdot\Delta x.
\]

**Theorem 1.**  For any releasable payload \(c_i\in[0,C]\),

\[
\boxed{
|\mathbb E_{x_a}c-\mathbb E_{x_r}c|
\le C\tanh[D(\Delta x)/4].}
\]

The bound is sharp over all positive base weights and bounded payloads.

**Proof.**  The endpoint likelihood ratio is

\[
\frac{P_{x_a}(i)}{P_{x_r}(i)}
=\frac{Z_r}{Z_a}e^{s_i\cdot\Delta x}.
\]

The normalization constant cancels from its log oscillation, which is exactly
\(D(\Delta x)\).  The sharp likelihood-ratio capacity theorem then gives the
bound.  Two states attaining the minimum and maximum projections, with base
weights chosen to center their endpoint likelihood ratios and payloads 0 and
\(C\), attain equality.  QED.

Geometrically,

\[
D(v)=h_P(v)+h_P(-v),
\qquad P=\operatorname{conv}\{s_i\},
\]

where \(h_P\) is the support function of the stoichiometric polytope.  The
certificate is therefore computable by two linear optimizations when the state
set is represented by linear constraints.

**Corollary 2 (uncertain protocol box).**  If \(\Delta x\) lies in a compact
polytope \(U\), then

\[
D_U=\max_{v\in U}D(v)
\]

is attained at an extreme point of \(U\), because \(D\) is convex.  Hence

\[
W\le C\tanh(D_U/4).
\]

For a low-dimensional axis-aligned uncertainty box, exact vertex enumeration
provides an auditable no-record certificate.

## 2. Finite-cycle kinetic attenuation

Now suppose a scalar loading relaxes toward endpoint equilibria
\(\theta_a\) and \(\theta_r\) according to first-order laws, with rates
\(k_a,k_r\) and leg durations \(t_a,t_r\).  Put

\[
A=e^{-k_at_a},\qquad R=e^{-k_rt_r}.
\]

**Theorem 3 (periodic finite-cycle swing).**  At the unique periodic steady
state, the realized loading swing is

\[
\boxed{
\Delta\theta_{\rm cyc}
=(\theta_a-\theta_r)
\frac{(1-A)(1-R)}{1-AR}.}
\]

**Proof.**  If \(x_0\) is the loading after regeneration and \(x_1\) after
adsorption, then

\[
x_1=\theta_a+(x_0-\theta_a)A,
\qquad
x_0=\theta_r+(x_1-\theta_r)R.
\]

Solving these two affine equations and subtracting gives the displayed
formula.  If both leg exposures vanish, the limiting swing is zero.  QED.

Combining Theorems 1 and 3 gives the joint upper certificate

\[
\boxed{
W_{\rm cyc}
\le C\tanh[D(\Delta x)/4]
\frac{(1-e^{-k_at_a})(1-e^{-k_rt_r})}
{1-e^{-k_at_a-k_rt_r}}.}
\]

Because the attenuation factor is no larger than either
\(1-e^{-k_at_a}\) or \(1-e^{-k_rt_r}\), realizing a fraction
\(r\in(0,1)\) of the equilibrium swing requires, separately,

\[
t_a\ge-\frac{\log(1-r)}{k_a},
\qquad
t_r\ge-\frac{\log(1-r)}{k_r}.
\]

## 3. Interpretation

The width theorem distinguishes coupled humidity effects from a single CO2
pressure ratio.  Water can enlarge, shrink, or redirect the protocol width
depending on the stoichiometric state set.  The kinetic factor then excludes
candidates whose equilibrium switching could be adequate but whose finite
contact times cannot deliver the claimed cycle capacity.

The theorem remains an exclusion framework.  A positive material claim still
requires a justified state polytope, endpoint thermodynamics, rate bounds,
phase existence, and product recovery.

