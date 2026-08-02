# A sharp endpoint likelihood-ratio capacity bound

**Status:** **PROVED** for finite endpoint state distributions with common
positive support.  The inequality is a sharp total-variation consequence of a
bounded likelihood ratio; the mathematics is established in probability and
statistics.  Its protocol-locked sorbent interpretation is
**PROVISIONALLY NOVEL** pending source audit.

## 1. Theorem

Let \(\mathcal S\) be a finite state space.  Let \(P_a\) and \(P_r\) be the
state distributions at adsorption and regeneration endpoints, respectively,
with strictly positive probabilities.  Let the retained-and-releasable payload
of state \(s\) satisfy

\[
0\le c(s)\le C.
\]

Define the endpoint log-likelihood-ratio oscillation

\[
\Omega=
\max_{s\in\mathcal S}\log\frac{P_a(s)}{P_r(s)}
-
\min_{s\in\mathcal S}\log\frac{P_a(s)}{P_r(s)}.
\]

**Theorem 1 (sharp endpoint capacity bound).**

\[
\boxed{
\left|\mathbb E_{P_a}[c]-\mathbb E_{P_r}[c]\right|
\le C\tanh(\Omega/4).}
\]

The constant is sharp for every \(\Omega\ge0\).

### Proof

Write \(R(s)=P_a(s)/P_r(s)\).  Let
\(a=\min_sR(s)\) and \(b=\max_sR(s)\), so that
\(0<a\le1\le b\) because \(\mathbb E_{P_r}R=1\), and
\(b/a=e^\Omega\).

For any random variable \(R\in[a,b]\) with mean one, convexity of
\(|R-1|\) shows that its mean absolute deviation is maximized by a two-point
distribution supported at \(a,b\).  Enforcing mean one gives

\[
\operatorname{TV}(P_a,P_r)
=\frac12\mathbb E_{P_r}|R-1|
\le\frac{(1-a)(b-1)}{b-a}.
\]

Set \(b=e^\Omega a\) and maximize the right-hand side over
\(e^{-\Omega}\le a\le1\).  Differentiation gives the unique maximum at
\(a=e^{-\Omega/2}\), hence \(b=e^{\Omega/2}\), with value

\[
\frac{e^{\Omega/2}-1}{e^{\Omega/2}+1}=\tanh(\Omega/4).
\]

Finally, after scaling \(c/C\) into \([0,1]\), the variational definition of
total variation gives

\[
|\mathbb E_{P_a}c-\mathbb E_{P_r}c|
\le C\operatorname{TV}(P_a,P_r).
\]

The two-state distributions with likelihood ratios
\(e^{-\Omega/2}\) and \(e^{\Omega/2}\), and payloads 0 and \(C\), attain
equality.  QED.

## 2. Necessary record condition

For target \(B\in(0,C)\), Theorem 1 gives the necessary condition

\[
\boxed{\Omega\ge4\operatorname{artanh}(B/C).}
\]

Unlike a nominal binding-energy criterion, this condition concerns the full
change in endpoint state weights and remains valid for simultaneous pressure,
temperature, humidity, and electrochemical changes, provided the chosen finite
state description is adequate.

## 3. Equilibrium thermodynamic specialization

Suppose endpoint \(e\in\{a,r\}\) has reduced state potential
\(u_e(s)\) and

\[
P_e(s)=\frac{e^{-u_e(s)}}{Z_e}.
\]

Partition-function constants cancel from the oscillation, so

\[
\Omega=
\operatorname{osc}_{s\in\mathcal S}[u_r(s)-u_a(s)].
\]

For grand-canonical states one may take

\[
u_e(s)=\beta_e\left[E(s)-\sum_j\mu_{e,j}N_j(s)\right].
\]

Thus temperature, CO2 fugacity, water activity, and other controlled chemical
potentials enter one auditable endpoint contrast.  Electronic energies alone
do not determine \(\Omega\): vibrational, configurational, polymorph, solvation,
and standard-state contributions must be included or bounded.

## 4. Binding-polynomial corollary

For a fixed-temperature binding polynomial with occupancy
\(j\in\{0,\ldots,n\}\), changing activity from \(z_r\) to \(z_a\) changes
the unnormalized log weight by \(j\log(z_a/z_r)\).  Therefore

\[
\Omega=n\log(z_a/z_r),
\]

and Theorem 1 immediately gives

\[
\Delta\theta\le
\tanh\!\left[\frac n4\log(z_a/z_r)\right].
\]

The all-or-none polynomial \(a_0+a_nz^n\) supplies the sharp two-state case.

## 5. What this theorem can certify

Given an independently justified payload ceiling \(C\) and an upper bound on
\(\Omega\), the theorem can rigorously exclude a record target.  A positive
record certificate requires more: one must bound the actual endpoint expected
payloads from below, establish the relevant state space and phase, and verify
kinetic access and recovery.  Therefore TAMM presently passes only a
stoichiometric non-exclusion test; it does not receive a positive material
certificate.

