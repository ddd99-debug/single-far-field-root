# The single-atom branch after the regularity bridge failed

This is the developed original-target impasse, not another terminal theorem.

## Selected hypotheses and intended conclusion

H: D1,D2 are distinct original admissible obstacles; their exact physical
far-field operators are F1,F2 at the fixed original k. The prescribed data
are the single column at coefficient-one delta_d. Write K=ker_D'(F1-F2).

C: delta_d is not in K.

If C follows from H, original A follows without any additional hypothesis.
If actual admissible D1,D2 with delta_d in K can be constructed, original B
follows. Merely constructing other distributions in K does neither.

## Proof attempt 1: finite-dimensional kernels force regularity

The all-class restriction argument succeeds: K injects into a finite
Dirichlet eigenspace even when the bounded difference region has irregular
boundary. The next proposed line, K subset L2, is false. The explicit
finite quadrature construction in PROOF.md has K=span{g}, with g singular
atomic, and uses actual analytic sound-soft obstacles. Its whole boundaries
and complete incoming spectrum are checked. Thus further work cannot reuse
that regularity line with a renamed function space.

## Proof attempt 2: conservation and the single plane's nonzero column

The bounded helper independently tested the sharper idea that unitarity,
reciprocity, analytic kernels, finite-dimensional distributional nullspace,
L2 injectivity, the optical identity, and the sound-soft finite-positive-sign
property could exclude delta_d. Its full exact NONPHYSICAL proof constructs
S_j=I+i k/(2pi) F_j with all those properties, but

    F1 delta_d=F2 delta_d=(2i/(4pi k/(2pi))) 1 !=0,
    ker_D'(F1-F2)=span{delta_d,delta_-d-2/(4pi)1}.

The complete statements and polynomial-basis construction, not a vote or
summary, were read in operator_countertest/PROOF.md. This meets the abstract
antecedent while violating its intended conclusion. It has no obstacle
realization, so it is not a counterexample to H=>C itself.

Directly trying to turn unitarity identities into more illumination gives
only a finite closure: if A=S1-S2 and A delta_d=0, unitarity gives
A* S1 delta_d=0. Reciprocity converts this to a conjugated antipodal
kernel vector; it does not create an open set of new incident directions.
The helper's exact two-dimensional kernel shows why an infinite-dimensional
contradiction cannot be obtained from these operations alone. In particular,
one must not differentiate equality at a single incident direction to
claim equality of angular derivatives.

## Construction attempt: exploit an interior resonance

The complete original physical calculation in PHYSICAL_RESPONSE.md fixes
the same p_d, constructs exact outgoing corrections in any background, and
shows that resonant normal-eigenfunction sources have zero radiation.
They consequently cannot be tuned to cancel the nonzero physical response
of an added component. The required whole physical zero trace remains
unconstructed. This failure is stronger than a small-residual calculation:
the proposed tuning parameter has exactly zero effect on the far field.

## Construction attempt: convert the finite standing wave to the single plane

Suppose an auxiliary added sound-soft converter C could make its physical
field p_d+u_C^s equal the exact finite standing wave W of PROOF.md on an
open neighborhood outside C. Interior continuation would then give equality
throughout its connected exterior. Hence W-p_d would be outgoing outside
a ball. It is an entire Helmholtz solution, so it must vanish identically.
Fourier uniqueness would give g=delta_d, contradicting the explicit antipodal
atomic spectrum. Thus exact local conversion to this W by a bounded
scatterer is impossible. This does not exclude a different physical field
whose zero boundaries are obtained without agreeing with W on an open set.

## First unresolved implication and a concrete next criterion

Exactly one original arrow is left open here:

    distinct original admissible D1,D2
    => delta_d not in their geometric distributional kernel K(D1,D2).

A next proof must use an additional property tied to actual boundary
geometry and the prescribed one-atom incidence. It must survive both the
actual-obstacle singular-kernel example and the abstract single-column
countermodel. A next construction must instead realize a single-atom
kernel by actual complete sound-soft boundaries with connected exteriors.
Neither a proof of that geometry-specific criterion nor such a realization
has been obtained. This is an explicit missing implication, not evidence
that original A is false and not a claim that original B exists.
