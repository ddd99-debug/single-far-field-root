# Author self-audit; no independent or native review

The current WHOLE_ZERO_ARC.md is AUTHOR_UNVERIFIED. This is an author
checking record, not a verifier verdict. Main alone allocates any later
checker/verifier; no such request or call has been made by this worker.

One scope clarification was made during the audit: source-current
formulas use A,Z of the original complex field; they are not asserted
for the original q_j with A taken from an arbitrary real projection.
The scalar amplitude equation remains valid for every actual projection.
WHOLE_ZERO_ARC_v2.md preserves the earlier wording. No formula changed.

## Carrying checks completed

- The zero-arc row is re-derived with arbitrary A from the exact gauged
  Helmholtz operator and BOTH wall substitutions. Neither A'/A nor
  delta/tau is used.
- The degree n+2 function Z is restored with the entire degree n+3
  response. Its raw compatibility contribution cancels, but its
  opposite contributions to the two transverse source currents are
  retained. It also returns as L_(n+2)Z in the next whole row.
- The angular proof includes C_0 at n=2 and H_0=0. A separate monomial
  inverse/wall reconstruction at n=2 exactly matches the row.
- The symbolic-n scalar collection was checked against the independently
  written unreduced raw expression with all derivative jets independent.
  All k, curvature, wall coefficients and amplitude derivatives remain.
- The source normal formulas use the actual fluid-directed normals.
  The second graph is X=-f_2, so its leading multiplier is
  -n(-1)^(n/2), and its Z contribution has the opposite sign to wall 1.
- The mixed two-origin Wronskian equation retains its Q forcing.
  It is not a homogeneous transport equation.
- The effective double-zero argument works modulo the ideal of flat
  coefficient germs. This preserves every finite derivative and wall
  substitution. Flat lower germs need not vanish on a neighborhood.
- Each actual phase has a finite first NONFLAT pair by the accepted
  boundary-order theorem. Cancelling a coincident scalar coefficient
  gives a different pair, possibly at the SAME normal order.
- The sign test has zero roots if epsilon e_*>0 and precisely one
  possible root (2,0) in the stated boundary case. Its proof uses
  nonnegative terms, not sampled index values.
- The flat-twist extension uses the FULL undivided operator modulo flat
  germs and accepted delta flatness. It does not identify a flat point
  with a zero arc or export the interval Wronskian law outside that arc.
- The physical contradiction uses the original coefficient-one plane,
  connected own exterior and finite boundary order of every real phase.
  It imposes no source prescription, hidden-fluid equality, material PDE
  extension or resonance restriction.
- The whole-zero-loop specialization retains the term D'A/2 paired
  with D A'. Their periodic integral cancels exactly; the energy
  potential is N B+V-D'/2. Its sign test kills every n>=4 and leaves
  at most the real constants at n=2, which is insufficient for the
  actual two phases. The entire zero-loop assumption is explicit.

## Scalar edge check

This is a scalar ODE diagnostic only, not an obstacle construction.
With t=s-s_0, C=t^2,D=-2t,B=1,V=k^2t^2,

    L_n[t^(n+1)v]=t^(n+3)(v''+k^2v).

Thus t^(n+1)cos(kt) and t^(n+1)sin(kt) are independent smooth
solutions, with the same normal order n and tangential orders n+1,n+2.
Their Wronskian is k t^(2n+2). The indicial polynomial has exactly
the roots m=n+1,n+2 for that n. This checks the need for two index
pairs rather than two different normal orders, and for the STRICT
inequality b_*/c_*>1 in the straight-arc sufficient test.
Published as example 22fcfd40ddfcefc8.

## Precise remaining mathematical limits

The regular C!=0 equation allows two real leading amplitudes and a
nonzero weighted Wronskian. This is compatible with the known local
flat-wall diagnostic. No global source estimate forcing that Wronskian
to vanish has been proved.

The finite-point exclusion requires the printed effective degeneracy
C=C'=D=0 and an indicial set of size at most one. It is not asserted
for every zero arc or every flat twist point. The sign tests and
arithmetic tests are sufficient/necessary conditions in their exact
scopes; they are not automatically satisfied by an arbitrary pair.

For arbitrary geometry making L_n identically zero, the full next
A-forcing has not been evaluated. The manuscript does evaluate the
next whole row in the straight, wall-flat-through-five subclass.
With all wall jets flat, the written formal construction shows why no
universal finite local independent compatibility can be supplied.

The current whole object is ready for a focused mathematical audit of
Sections 6--8, especially the flat-ideal passage and two-pair consumer.
It has NOT received that independent audit or native acceptance.
