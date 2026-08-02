# Final independent proof-referee report

**Manuscript:** *Exact Payload-Aligned Working-Capacity Envelopes for
Finite-State Exponential-Tilt Adsorption Models*  
**Review date:** 2026-08-02  
**Verdict:** **ACCEPTABLE FOR EXTERNAL REVIEW**

This verdict concerns mathematical correctness and internal logical scope.  It
is not a priority judgment, an endorsement of the chemical state model, or a
recommendation to submit before the human author has personally checked the
material claims.

## Results re-derived

### Theorem 4.1

**Correct.**  Fixing the denominator
\(m=\sum_i q_i e^{a_i}\) makes the objective linear on a simplex slice with
normalization and one moment constraint.  An extreme optimizer of that slice
has support at most two.  On a pair \((i,j)\), direct differentiation gives

\[
q_i^*=\frac{e^{a_j/2}}{e^{a_i/2}+e^{a_j/2}},\qquad
q_j^*=\frac{e^{a_i/2}}{e^{a_i/2}+e^{a_j/2}},
\]

and value

\[
(c_i-c_j)\tanh\!\left(\frac{a_i-a_j}{4}\right)
\]

for an aligned pair.  The formula with an explicit union with \(\{0\}\)
correctly covers \(N=1\), tied scores, tied payloads, and the absence of an
aligned pair.  The closed-simplex maximum/open-simplex supremum distinction is
now stated correctly.  Repeated scores do not invalidate the rank/nullspace
argument.

### Proposition 4.4

**Correct.**  The normalized tilt satisfies

\[
\|T_aq-T_aq^0\|_1\le 2e^{\operatorname{osc}(a)}\|q-q^0\|_1.
\]

Applying the bounded-observable estimate twice yields exactly
\(C(e^{\operatorname{osc}(a)}+1/2)\|q-q^0\|_1\).  The proof remains valid
when \(q^0\) lies on the simplex boundary, when \(C=0\), and when the
neighborhood radius is zero.  The constant is conservative but valid.

### Theorem 4.5

**Correct.**  If an extreme optimizer of the fixed-denominator slice lay in
the relative interior of a face of dimension at least two, the face tangent
space would contain a nonzero direction annihilated by the one denominator
functional; small displacements of both signs would remain in the slice,
contradicting extremality.  Hence an optimizer lies on a vertex or edge.

On an edge the derivative is

\[
\frac{\beta\gamma-\alpha\delta}{(\gamma+\delta t)^2}-\phi.
\]

Because \(\gamma+\delta t>0\), there is at most one isolated interior root,
and the displayed candidate
\(t=(\sqrt{(\beta\gamma-\alpha\delta)/\phi}-\gamma)/\delta\) is correct under
the stated sign and nonzero conditions.  The manuscript also correctly handles
zero-dimensional polytopes, constant edges, \(\delta=0\), \(\phi=0\), and
inadmissible roots by retaining the vertices.

### Theorem 5.2

**Correct for the displayed quantifiers.**  For each ordered pair with
positive payload gap, the positive contribution is monotone in the positive
part of \((s_i-s_j)\cdot v\).  Finiteness of the pair set and compactness of
the protocol set justify exchanging the finite maximum with the protocol
maximum.  The support-function formula remains valid for compact nonconvex
sets, singleton sets, negative support values, and zero payload gaps.  The
paper now accurately calls this a union/exclusion envelope, not a
least-favorable robust-performance guarantee.

### Other checked results

- Proposition 3.1 now treats \(\Omega=0\) separately and restricts the
  likelihood-ratio oscillation to the actual support.
- Corollary 5.1 now distinguishes the supremum over positive base weights from
  the maximum on their closed-simplex closure.
- Corollary 6.1 has the necessary strict condition \(c_i-c_j>B\) for finite
  score separation.
- Proposition 7.1 has the correct affine-cycle fixed point, orientation, zero
  exposure cases, and attenuation factor.
- The revised humidity illustration no longer makes the false claim that the
  aligned envelope stops increasing when two state scores exchange order.

## Independent computational stress check

Randomized calculations were used only as a falsification aid.  They found no
violation of Theorem 4.1 over randomly generated finite models and baseline
distributions, no violation of Proposition 4.4, agreement of the protocol-box
formula with explicit box-vertex enumeration to floating-point precision, and
agreement of the edge critical-point formula with dense segment scans.

## Numbering and cross-reference audit

The compiled auxiliary file consistently labels the requested results as:

- Theorem 4.1: payload-aligned envelope;
- Proposition 4.4: baseline-neighborhood bound;
- Theorem 4.5: one-skeleton reduction;
- Corollary 5.1: stoichiometric specialization;
- Theorem 5.2: protocol-set exclusion envelope;
- Proposition 7.1: scalar cycle attenuation.

No stale theorem number was found in the mathematical discussion or claim
checklist.

## Remaining issues

**No precise mathematical error remains in the audited principal results.**
The following are submission risks rather than proof defects:

1. The exact identity remains only **provisionally novel**; its ingredients are
   classical, and external review by specialists in robust Bayes, moment
   problems, and extremal inequalities is still warranted.
2. The public N5 observations motivate the model-selection problem but do not
   validate the finite-state exponential-tilt representation.
3. The manuscript still needs an immutable public code/data version in its
   availability statement before publication.
4. The AI disclosure correctly reveals that the author has not personally
   verified every intermediate calculation.  Journal submission should wait
   until the human author has reviewed every theorem and evidentiary claim for
   which the author will accept responsibility.
5. The prose sentence listing software checks has a minor grammatical defect
   (a semicolon before item (vi) and a long final line), but this does not alter
   any claim.

## Final recommendation

From a proof-engineering standpoint, the revised manuscript is
**ACCEPTABLE FOR EXTERNAL REVIEW**.  The earlier empty-set, zero-oscillation,
support, full-support, protocol-quantifier, edge-case, and state-ordering
objections have been repaired.  I found no remaining counterexample or hidden
case invalidating Theorem 4.1, Proposition 4.4, Theorem 4.5, or Theorem 5.2.
