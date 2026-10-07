# Actual-tail method, failures, and next proof input

This document distinguishes established author derivations in PROOF.md from
tested hypotheses and failed implications. All independent verification is
reserved to the root. The original endpoint has not changed.

The method change is to analyze the fixed first field and the actual quadratic
source in complex angle. No automatic fourth/fifth jet was generated. The
entire incidence was not corrected again.

## What the new asymptotic does establish

The exact infinite M02 inverse yields an explicit comparison x0 built from
y_l(b)/y_l(a). Its difference from the actual outgoing trace is not an
uncontrolled small error: it has the nonzero leading coefficient (20)--(21),
a relative O(l^-2) error in its local-radial form, and angular order exactly
1/3. The proof includes an unbounded set of actual coefficients (indeed all
sufficiently large degrees). The angular types are approximately 17.49012
at a and 14.59981 at b, but their exact values are (23).

This identifies a term that any cancellation proof for the nonlinear source
must retain. It does not identify that term with the incoming coefficient
s_l of QTAIL. In particular, order 1/3 is below the order-1/2 necessary
class in Proposition 6; the remainder alone cannot violate that class.
Its products with the main exponential-type field can have larger order.

## An explicit failed inference

For a fixed c>0 take

    T(z)=sum_(n>=0)(-ic z)^n/(n!)^3,
    E(z)=exp(-ic z)+i T(z), B(z)=E(z).

The correction T is nonzero and has order 1/3, yet on every real t,
Im(conjugate(E(t))B(t))=0. Even the simpler choice E=B=exp(-ic z)
annuls the quadratic expression despite both factors having type c.
These are auxiliary counterexamples to an inference, not solutions of the
actual DtN equations and not physical obstacle pairs.

Thus neither a sharp leading factorial tail, a nonzero radiative correction,
nor separate exponential types of factors implies a nonlinear lower bound.
The exact commutator (30) is needed. Its two different wall asymptotics (32)
are useful data, but their multiplication with E and E* still needs proof.

## Direct screening of the two approaches

The coefficient approach now has sharp all-degree first-field and commutator
asymptotics. It fails at replacing the full convolution in (31) by its
largest separate terms. Opposite phases can remove an exponential contribution,
and unequal cutoffs create spurious convolution tails.

The complex-growth approach now has an exact order/type result for the
radiation remainder and the necessary bound (34). It fails at controlling
the comparison field in the opposite complex-angular direction and the
cross-products of that field with the small remainder, at both radii.
No one-sided indicator bound for that comparison field is presumed.

Both failures locate the same missing implication: a lower bound for the
actual nonlinear two-wall mismatch, rather than its separate factors.

## A new screened route for the same open arrow

Keep the explicitly fixed decomposition (18),(22) and the actual B in (30).
Freeze the object to be estimated as the high-degree function Phi in (33).
The proposed next route is a Borel-transform or complex-direction analysis
of the explicit comparison coefficients, followed by the full commutator
product. Its necessary substeps are:

1. Prove directional bounds for the explicit comparison E0 and for its
   commutator counterpart in the direction opposite their dominant phase.
   Large-degree asymptotics alone do not supply these bounds.
2. Combine those bounds with the sharp radiation term, keeping both
   conjugate cross-products in (31). Obtain a lower bound on an unbounded
   complex-direction sequence or on an unbounded coefficient sequence.
3. Perform the actual two-radius subtraction in (33), including the exact
   multiplier Q_l, before comparing with (34) or (36).

Direct screening gets through definition and entire convergence of these
objects but does not complete substep 1. A tempting assertion that a single
dominant phase in the coefficients forces zero opposite-direction indicator
is false without extra information: adding exp(+id z), 0<d<c, to exp(-ic z)
does not change the leading coefficient asymptotic, but gives a positive
opposite-direction indicator. This is another auxiliary inference test;
the explicit comparison coefficients, not just their asymptotic series,
must be used.

This is a substantive unresolved proof input for the same quadratic source,
not a claim that the open scalar condition was solved or moved to higher order.

## Diagnostic evidence and its limits

The N100 and N160 computations evaluate finite approximations to the original
quadratic source. They suggest large outgoing requirements, but supply no
interval enclosure or lower bound on an unbounded set of actual coefficients.
Representative values are:

| degree | s_l, N160 (rounded) | relative N100/N160 discrepancy |
|---:|---:|---:|
| 40 | 1.58634938e9 | 1.29e-65 |
| 80 | 4.51985391e13 | 1.23e-31 |
| 100 | 9.28846856e14 | 1.77e-10 |
| 120 | 1.00499458e16 | 3.98e10 |
| 160 | 3.82031293e17 | 6.89e31 |

The last rows invalidate interpreting a finite-source tail beyond the cutoff
as the actual infinite tail. Both raw reports are retained. No extrapolated
value or plot is used in PROOF.md.

For the radiation correction, the ratio to the local leading expression
in (20) has real parts approximately 0.994805 at l=40, 0.999053 at l=100,
and 0.999829 at l=240. These support the derivation but do not prove it.
The proof is (24)--(29). Real-part differences below working precision can
round to zero in this diagnostic; the stable rotated imaginary component
is stored separately and zero output is not an exact vanishing claim.

The commutator script independently evaluates v'-conjugate(u') and (30)
for the same finite field. The maximum differences are about 1.68e-228
at a and 6.99e-100 at b. The latter includes the finite outer-wall mismatch.
These are normalization diagnostics only. The analytical identity uses
the exact all-degree wall relation in Lemma 1.

The Decimal context varies from 400 to 600 digits. The inherited elementary
series stop at relative 1e-225, and root iteration at 1e-210; the extra
context digits reduce subsequent cancellation but do not upgrade those
input accuracies. Only the separate integer-interval M02 certificate is
an exact computational premise.

## Scope and first open arrow

The one first open arrow remains an unbounded-sequence lower bound for
the actual dgamma_l violating (36), after all cancellations in (30)--(33).
There is no proof that this lower bound holds and no proof of QTAIL.
The native task allows a substantive unresolved checkpoint; it does not
allow promoting these local results to the original alternatives A or B.
