# G1: actual source phase rank and the global graph gap

AUTHOR / hostile reconstruction, not cold review. RH_MODE=RETHLAS_ONLY;
UNIQUENESS_ONLY; run 20261013T041641Z; supplied parent identity
01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. Requested gpt-6-astra / ultra,
fork=false; effective backend and tier UNKNOWN; priority inheritance only
expected. No children, memory/search retries, or verifier calls.

## Statement and hypotheses

Fix k>0, d in S^2, and p(x)=exp(ik d.x), coefficient exactly one. Each
D_j is a bounded nonempty open connected material, with smooth embedded
one-sided connected whole boundary Gamma_j and connected own exterior
G_j=R^3\cl(D_j). Handles are unrestricted. The actual U_j=p+s_j solves
(Delta+k^2)U_j=0 in G_j, U_j=0 on its entire wall, and s_j is outgoing
with full FF4 expansion exp(ikr)F_j(omega)/(4pi r)+O(r^-2). All modes,
resonances and both phases are retained. nu_j is material-outward,
q_j=partial_nu_j U_j. Equal complete farfields give equality on the
unbounded common fluid E only; H denotes any hidden common-fluid component.

For EACH actual field separately and every nonempty relatively open own
wall patch P:

1. Re q_j and Im q_j are linearly independent over R as functions on P.
2. K_j=Im(conj(q_j) grad_Gamma_j q_j) does not vanish identically on P.
   Consequently {K_j != 0} is open and dense in Gamma_j.

These statements are local-to-global necessary conditions on the actual
complete sources. They neither assert nowhere-nonzero q_j nor exclude
critical curves/points, and they do not imply uniqueness.

## Dependencies

Smooth own-wall regularity; interior unique continuation for the real
constant-coefficient Helmholtz equation; uniform O(r^-1) of s_j. For
completeness, the boundary Cauchy-to-interior step is reconstructed below
by zero extension. No C044 conclusion or foreign acceptance is a premise.
The supplied common actual object fixes the source and domain conventions.

## Proof of 1: both real phases are present on every patch

Suppose A Re q_j+B Im q_j=0 on P for real (A,B) != (0,0). Put
v=A Re U_j+B Im U_j. This real Helmholtz solution has both value and
normal derivative zero on P. In a small ball meeting only this own wall
patch, extend v by zero to the material side. Green's identity against
compact smooth tests has neither a value nor a normal jump term, so this
extension solves (Delta+k^2)v_ext=0 distributionally in the full ball.
Interior elliptic regularity and constant-coefficient analyticity give
unique continuation from its open zero material side. Thus v=0 on a
nonempty own-fluid open set, then on all connected G_j.

But v=A cos(k d.x)+B sin(k d.x)+O(|x|^-1) at infinity. Choose a fixed
real t_0 such that A cos(k t_0)+B sin(k t_0)=sqrt(A^2+B^2)>0. For every
R>|t_0| choose x_R on |x|=R with d.x_R=t_0. The error tends uniformly
to zero, a contradiction. This argument uses the original coefficient-one
plane, not a new illumination, an L2 incident density, or a standing-wave
surrogate. It applies separately to j=1,2. In particular q_j cannot vanish
on any nonempty open wall patch.

## Proof of 2: a dense nonzero boundary phase-current set

Suppose K_j=0 on a nonempty open P. By 1 there is a point of P where q_j
is nonzero. Shrink to a connected simply connected coordinate disk P_0
on which q_j=r exp(i chi), r>0, with a smooth local real phase chi. Then
K_j=r^2 grad_Gamma chi=0, so chi is constant on P_0. A fixed real linear
combination of Re q_j and Im q_j vanishes on P_0, contrary to 1.
Thus the closed zero set of the continuous K_j has empty interior.
This uses only local phase lifts, never a lift around a CB handle or a
vortex, and allows arbitrary wall-source zeros and critical sets.

## Exact interface to components and the unsupported graph inference

Set O_j=G_j\cl(E). M004 and E1/M003 supply direct entrances P on the
opponent wall for each filled component C, with U_j=0 and
partial_nu_(3-j) U_j=q_(3-j). Hence BOTH real Cauchy phases, not merely
a nonzero scalar load, occur on every such entrance by statement 1.
The H01 component restriction and two-dimensional real eigenspace in
M004 are consistent with this stronger patch statement; neither creates
more than two independent eigenfields automatically.

Finite same-j separated closures and the connected bipartite contact
graph are CONDITIONAL here on E1's exact C044-based geometry. Their
contact proof is assigned to E2 and is NOT silently imported as verified.
Even granting those geometric conclusions, an edge only asserts closure
intersection. It provides no open common-fluid set, no equal hidden Cauchy
data and no sign for a complex source pairing. At an exposed transverse
edge the two discrepancy sectors have disjoint interiors and the wall
sources can vanish on the edge while remaining phase-rank two on every
open adjacent face. At a buried contact no common-field equality has
been established. Whole-wall connectedness supplies paths on surfaces;
such paths can cross these critical/hidden loci and are not continuation
paths in a common physical fluid.

First unsupported statement: the connected closure-contact graph with
direct exposed entrances forces a source-preserving common-field or
positive-pairing relation across all its edges. No such edge relation
follows from connectedness or from the dense nonzero K_j sets.

## Scope and reproducibility

This is a useful stronger actual-source condition, not a nonautomatic
incompatibility between two distinct CB materials. It holds even for a
single ordinary obstacle, and therefore cannot by itself finish N or X.
All hidden fields U_1|H,U_2|H remain separately present. No field is
evaluated in its own material, no resonance is removed, no geometry is
perturbed and no physical counterexample is searched or claimed.

Reproduce the zero-extension Green identity, the latitude sequence x_R,
and the local phase calculation. Review both the zero set and nonzero set
before using K_j as a global coordinate or dividing by q_j.

Verification: FRESH_NOT_SUBMITTED; no cold review; NOT_FORMALIZED.
Terminal verdict: CHECKPOINT.
