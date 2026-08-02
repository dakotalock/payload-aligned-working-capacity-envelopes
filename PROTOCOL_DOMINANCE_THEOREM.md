# Protocol dominance is a cone order, not a saturation ranking

**Status:** **PROVED** for differentiable equilibrium uptake functions on the
declared convex protocol domain.  Its application to irreversible or hysteretic
capture requires a larger state description and is **OPEN**.

## 1. Definitions

Let \(X\subset\mathbb R^d\) be an open convex protocol-state domain and let
\(K\subset\mathbb R^d\) be a closed convex cone of admissible endpoint
increments.  For material \(i\), let \(q_i(x)\) be equilibrium retained CO2
per unit deployed dry mass.  Its working capacity between an ordered endpoint
pair is

\[
W_i(x_+,x_-)=q_i(x_+)-q_i(x_-),
\qquad x_+-x_-\in K.
\]

Material \(A\) **protocol-dominates** material \(B\) on \((X,K)\) when

\[
W_A(x_+,x_-)\ge W_B(x_+,x_-)
\]

for every admissible ordered pair.

## 2. Exact characterization

**Theorem 1.**  Put \(\Delta=q_A-q_B\).

1. \(A\) protocol-dominates \(B\) if and only if \(\Delta\) is
   \(K\)-isotone: \(\Delta(x+h)\ge\Delta(x)\) whenever \(h\in K\) and both
   points lie in \(X\).
2. Protocol dominance is a preorder.  After quotienting materials that have
   identical working capacities on every admissible pair, it is a partial
   order.
3. If \(q_A,q_B\in C^1(X)\), dominance is equivalent to

   \[
   \nabla\Delta(x)\in K^*
   \quad\text{for every }x\in X,
   \]

   where \(K^*=\{y:y\cdot h\ge0\text{ for every }h\in K\}\).

**Proof.**  The dominance inequality rearranges exactly to
\(\Delta(x_+)\ge\Delta(x_-)\), proving part 1.  Reflexivity is immediate.
If \(A\) dominates \(B\) and \(B\) dominates \(C\), then
\((q_A-q_C)=(q_A-q_B)+(q_B-q_C)\) is a sum of isotone functions, proving
transitivity.  Dominance in both directions means all admissible working
capacities agree, which gives antisymmetry on the stated quotient.

For part 3, if the gradient lies in the dual cone, then for any admissible
segment,

\[
\Delta(x+h)-\Delta(x)
=\int_0^1\nabla\Delta(x+th)\cdot h\,dt\ge0.
\]

Conversely, apply isotonicity to \(x+th\) for sufficiently small \(t>0\),
divide by \(t\), and take \(t\downarrow0\).  Openness permits every fixed
\(h\in K\) for sufficiently small \(t\), giving
\(\nabla\Delta(x)\cdot h\ge0\).  QED.

## 3. Saturation capacity cannot define this order

On \(X=[0,1]\), let

\[
q_A(x)=1+x,\qquad q_B(x)=2x.
\]

Then \(q_A(x)\ge q_B(x)\) at every state, but for every nonzero swing

\[
W_A=x_+-x_-<2(x_+-x_-)=W_B.
\]

Thus pointwise loading, including saturation loading, does not rank working
capacity.  The ranking depends on uptake differences across the declared
protocol.

## 4. Grand-canonical fluctuation criterion

At fixed temperature let \(\lambda_C\) and \(\lambda_W\) be dimensionless CO2
and water chemical potentials.  For a finite equilibrium system with deployed
mass \(m_i\),

\[
q_i=\frac{\mathbb E_i[N_C]}{m_i}.
\]

Differentiation of the grand partition function gives

\[
\frac{\partial q_i}{\partial\lambda_C}
=\frac{\operatorname{Var}_i(N_C)}{m_i},
\qquad
\frac{\partial q_i}{\partial\lambda_W}
=\frac{\operatorname{Cov}_i(N_C,N_W)}{m_i}.
\]

Consider humid protocol increments satisfying

\[
h_C\ge0,\qquad |h_W|\le\kappa h_C.
\]

**Corollary 2.**  Material \(A\) locally protocol-dominates \(B\) throughout
the domain exactly when

\[
\Delta\!\left(\frac{\operatorname{Var}N_C}{m}\right)
\ge
\kappa\left|
\Delta\!\left(\frac{\operatorname{Cov}(N_C,N_W)}{m}\right)
\right|
\]

at every state.

**Proof.**  The dual cone condition from Theorem 1 must hold for the gradient
pair \((d_C,d_W)\).  Minimizing \(d_Ch_C+d_Wh_W\) over
\(|h_W|\le\kappa h_C\) yields
\(h_C[d_C-\kappa|d_W|]\).  It is nonnegative for all \(h_C\ge0\) exactly
under the displayed inequality.  The fluctuation identities identify the two
gradient components.  QED.

This result gives a simulation target that saturation rankings omit: robust
humid-protocol superiority requires adequate mass-specific CO2 susceptibility
relative to the adverse CO2--water cross-susceptibility difference.

## 5. Scope

The theorem is an order-theoretic statement.  It does not show that a candidate
has equilibrated, remains chemically intact, or can be regenerated.  Hysteresis
requires specifying history variables and comparing path functionals rather
than endpoint state functions.
