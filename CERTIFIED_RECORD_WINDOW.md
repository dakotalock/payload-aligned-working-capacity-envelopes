# Certified record window for cooperative capture phases

**Status:** The mathematical statements below are **PROVED** in the declared
two-state equilibrium model.  Whether any proposed TAMM or polymer phase obeys
that model is **OPEN** until measured or established by independent solid-state
thermodynamics.

## 1. Setup

Let a cooperative domain have two macrostates, unloaded and loaded.  Let

\[
\theta(\ell)=\frac{1}{1+e^{-\ell}}
\]

be its loaded probability when the loaded-to-unloaded log odds are \(\ell\).
Let \(C>0\) be the domain's released-capacity ceiling per unit deployed dry
mass.  At adsorption and regeneration endpoints write

\[
\ell_a=m+\frac{\Lambda}{2},\qquad
\ell_r=m-\frac{\Lambda}{2},
\]

where \(\Lambda=\ell_a-\ell_r\ge0\) is the operating separation and
\(m=(\ell_a+\ell_r)/2\) locates the transition relative to the endpoints.

The equilibrium working capacity is

\[
W=C\,[\theta(\ell_a)-\theta(\ell_r)].
\]

The ceiling must already include active mass fraction, product recovery, and
late-cycle retention when those penalties are part of the claimed protocol.

## 2. Exact capacity formula

**Theorem 1 (exact two-state capacity).**

\[
\boxed{
W(C,m,\Lambda)=
C\frac{\sinh(\Lambda/2)}
{\cosh m+\cosh(\Lambda/2)}.}
\]

**Proof.** Substitute the two endpoint log odds into the logistic function,
put both fractions over a common denominator, and multiply numerator and
denominator by \(2e^{-m}\).  The numerator becomes
\(2\sinh(\Lambda/2)\), while the denominator becomes
\(2[\cosh m+\cosh(\Lambda/2)]\).  Multiplication by \(C\) gives the formula.
QED.

## 3. Record feasibility and transition centering

Fix a target \(B\) with \(0<B<C\), and set \(r=B/C\).

**Theorem 2 (sharp record-feasibility certificate).**  There exists a finite
transition center \(m\) for which \(W\ge B\) if and only if

\[
\boxed{\Lambda\ge 4\operatorname{artanh}(r).}
\]

When this inequality holds, the complete set of feasible centers is

\[
\boxed{
|m|\le
\operatorname{arcosh}
\left[
\frac{\sinh(\Lambda/2)}{r}-\cosh(\Lambda/2)
\right].}
\]

**Proof.** For fixed \(C\) and positive \(\Lambda\), Theorem 1 is maximized
exactly when \(\cosh m\) is minimized, hence at \(m=0\).  The maximum is

\[
W_{\max}=C\frac{\sinh(\Lambda/2)}{1+\cosh(\Lambda/2)}
=C\tanh(\Lambda/4).
\]

Thus some center is feasible exactly when
\(r\le\tanh(\Lambda/4)\), which is equivalent to the boxed separation
condition.  Solving the inequality in Theorem 1 for \(\cosh m\), and using
the monotonicity and evenness of \(\cosh\), gives the stated interval.  QED.

This theorem formalizes why strong binding is insufficient: increasing the
binding strength can move both endpoints onto the loaded plateau, increasing
\(|m|\) while leaving the protocol with little working capacity.

## 4. Robust uncertainty certificates

**Corollary 3 (rectangular robust lower certificate).**  If

\[
C\ge C_L>0,\qquad \Lambda\ge\Lambda_L\ge0,
\qquad |m|\le M,
\]

then

\[
W\ge C_L
\frac{\sinh(\Lambda_L/2)}
{\cosh M+\cosh(\Lambda_L/2)}.
\]

**Proof.** In the nonnegative-separation regime the capacity is increasing in
\(C\) and \(\Lambda\), and decreasing in \(|m|\).  Substitution of the worst
allowed values gives the bound.  Direct differentiation verifies the stated
monotonicities.  QED.

**Corollary 4 (no-record certificate).**  If
\(C\le C_U\) and \(\Lambda\le\Lambda_U\), then for every center

\[
W\le C_U\tanh(\Lambda_U/4).
\]

If the right-hand side is below the lower uncertainty limit of a benchmark,
the candidate is incapable of setting the declared record within the model.

## 5. Support and durability impossibility bound

Let \(C_0\) be the neat active-phase ceiling, \(\phi\) its mass fraction in a
deployed formulation, \(\rho\) the recovered fraction of captured carbon, and
\(\eta\) the retained late-cycle capacity fraction.  Then

\[
C\le \phi\rho\eta C_0.
\]

**Corollary 5.**  Reaching target \(B\) requires

\[
\boxed{\phi\ge \frac{B}{\rho\eta C_0}.}
\]

**Proof.** Even a perfectly centered infinitely sharp transition cannot
release more than its effective ceiling.  Therefore
\(B\le\phi\rho\eta C_0\).  Rearrangement gives the claim.  QED.

For neat TAMM, \(C_0=15.1273\) mmol g\(^{-1}\).  At 95% product recovery and
90% late-cycle retention, clearing 9.8 mmol g\(^{-1}\) requires at least
75.77 wt% TAMM.  For a fully neat formulation with those durability factors,
the effective ceiling is 12.9339 mmol g\(^{-1}\), and Theorem 2 requires
\(\Lambda\ge3.9632\), rather than the ideal-neat value 3.0862.  Any more dilute
supported formulation is excluded without knowing a binding energy or isotherm.

## 6. Sharp finite-domain activity-swing bound

The two-state formula assumes an all-or-none cooperative domain.  A more
general finite equilibrium domain has a binding polynomial

\[
Z(z)=\sum_{j=0}^{n}a_jz^j,\qquad a_j\ge0,\quad a_0a_n>0,
\]

where \(z>0\) is adsorbate activity, \(n\) is maximum occupancy, and its
fractional loading is

\[
\theta(z)=\frac{zZ'(z)}{nZ(z)}.
\]

**Theorem 6 (finite cooperative-domain bound).**  For \(z_a\ge z_r>0\),

\[
\boxed{
\theta(z_a)-\theta(z_r)
\le
\tanh\!\left[\frac{n}{4}\log\!\left(\frac{z_a}{z_r}\right)\right].}
\]

The bound is sharp. Equality is attained by an all-or-none domain
\(Z=a_0+a_nz^n\) with
\(a_n/a_0=(z_az_r)^{-n/2}\), which centers its transition geometrically
between the two activities.

**Proof.** Put \(x=\log z\), and regard \(j\) as a random occupancy with
probabilities \(a_je^{jx}/Z(e^x)\).  Differentiation gives

\[
\frac{d\theta}{dx}=\frac{\operatorname{Var}(j)}{n}.
\]

Because \(0\le j\le n\), the Bhatia--Davis bound, proved here directly from
\(j(n-j)\ge0\), gives

\[
\operatorname{Var}(j)
\le \mathbb E[j](n-\mathbb E[j])
=n^2\theta(1-\theta).
\]

Consequently

\[
\frac{d}{dx}\operatorname{logit}\theta\le n
\]

whenever \(0<\theta<1\); endpoint cases follow by limits.  The endpoint logit
separation is therefore at most \(n\log(z_a/z_r)\).  Among two logistic values
with a prescribed logit separation \(D\), their difference is maximized when
their logits are \(D/2\) and \(-D/2\), giving \(\tanh(D/4)\).  This proves the
bound.  For \(Z=a_0+a_nz^n\), the occupancy distribution has support only at
0 and \(n\), saturating the variance inequality, and choice of \(a_n/a_0\)
centers the transition.  QED.

**Corollary 7 (minimum cooperative domain).**  To reach fraction \(r=B/C\)
using only a fixed-temperature activity ratio \(R=z_a/z_r>1\), it is necessary
that

\[
n\ge
\left\lceil\frac{4\operatorname{artanh}(r)}{\log R}\right\rceil.
\]

For TAMM with a 9.8 mmol g\(^{-1}\) target and only a fourfold activity swing,
the bound excludes domains with maximum occupancy one or two; occupancy at
least three is required.  This is a domain-level statement, not a claim that
one TAMM molecule must bind three CO2 molecules.

## 7. Thermodynamic interpretation

For the idealized cooperative reaction

\[
U+\nu\,\mathrm{CO_2}+h\,\mathrm{H_2O}\rightleftharpoons L,
\]

the endpoint log odds are

\[
\ell(T,f,a_w)=
-\frac{\Delta G^\circ(T)}{RT}
+\nu\log\!\frac{f_{\mathrm{CO_2}}}{f^\circ}
+h\log a_w.
\]

Periodic electronic energies, vibrational free energies, hydration free
energies, and polymorph uncertainties therefore map to intervals for
\((C,m,\Lambda)\).  A nominal molecular binding energy alone does not provide
such an interval and cannot certify a record.

## 8. Scope and novelty status

Logistic two-state models, cooperative adsorption, Hill-type bounds, and
working-capacity optimization are established subjects.  The exact algebra is
elementary once the model is declared.  The potentially publishable
contribution is the combined use of:

1. a sharp separation-and-centering record window;
2. uncertainty-aware positive and negative certificates;
3. a support/durability impossibility bound; and
4. protocol-locked candidate screening against audited DAC benchmarks.

That synthesis is **PROVISIONALLY NOVEL** pending the focused source audit and
external specialist review.  It is not presently a material-discovery claim.
