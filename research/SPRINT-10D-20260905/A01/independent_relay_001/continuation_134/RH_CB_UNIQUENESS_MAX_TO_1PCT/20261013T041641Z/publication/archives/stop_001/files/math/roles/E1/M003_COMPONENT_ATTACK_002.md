# E1 attack on M003: genuine entrances, separated same-field components, and the remaining cross-field contacts

AUTHOR_RESEARCH, J-U001 unchanged. FRESH_NOT_SUBMITTED; NOT_FORMALIZED.
This follows the current M003 steer. It is not an independent cold audit.
All N/X/CB/SC uniqueness targets remain OPEN.

## Exact hypotheses, dependencies, and domains

The physical hypotheses are exactly those printed in FIRST_DERIVATION_001.md:
fixed k>0, d, p=exp(ik d·x) of coefficient one; smooth one-sided bounded
connected materials D_j, connected whole Γ_j and connected own G_j;
actual Dirichlet fields U_j=p+s_j with equal complete FF4 far fields.
E is only the unbounded common-fluid component. Set O_j=G_j\cl(E),
and let C_{j,a} be its nonempty connected components. Normals ν_j point
from own material into fluid. All original q_j=∂_{ν_j}U_j, all angular
modes, full resonance spaces, and the O(r^-2) FF4 remainder remain.

The H01 entrance below is independently proved, rather than accepted from
I002's label. For the further separation conclusion the exact additional
input is the FULL C044 carried contact theorem, in corpus blob
831bee1f680f6df2bf2d386431c005463ff28244: exposed contacts are either local
same-side coincidence, or transverse; opposite-normal exposed contact is
impossible. Its finite-boundary-order proof and both accessible graph signs
were read in full. On a distinct CB pair, its common-patch propagation and
whole-boundary connectedness exclude the coincident exposed alternative.
These are mathematical proof dependencies, not old verdicts. No restriction
is imposed on contacts away from cl(E).

## 1. Independent H01 and component restriction check

O_j is bounded. Its boundary lies in Γ_j∪Γ_{3-j}. If x∈∂O_j∩G_j, then
x∈∂E: a boundary point of the complement of cl(E) which stays inside G_j
is in ∂E. Such x must lie on Γ_{3-j}; an interior common-fluid ball cannot
contain a boundary point of a common-fluid component. Approaching x from
E, U_j=U_{3-j} and the other field has zero own trace, so U_j(x)=0.
At ∂O_j∩Γ_j its own trace is zero.

The mathematical zero extension W_j across its OWN smooth wall is locally
Lipschitz. On a fixed enclosing ball its weak gradient is uniformly bounded:
the own-fluid gradient is bounded up to its compact smooth wall, and the
extension has no value jump. Thus one may use a finite Lipschitz constant
L on the ball. For x∈O_j,

    |U_j(x)| ≤ L dist(x,∂O_j).

For any component C=C_{j,a}, ∂C⊂∂O_j: otherwise a ball contained in O_j
would meet C and, being connected, lie in C. Consequently W_j=0 on ∂C,
and the stronger directly useful estimate is

    |U_j(x)| ≤ L dist(x,∂C),  x∈C.

Let η_ε be zero for distance to ∂C at most ε and one for distance at least
2ε, with |∇η_ε|≤2/ε. Then η_ε U_j has compact support in C and converges
to U_j|C in H1(C). Indeed the derivative-of-cutoff error is bounded by
4L on the strip dist(x,∂C)<2ε. Those strips have volume tending to zero
INSIDE C, regardless of the measure or geometry of its boundary. The other
errors follow by boundedness or H1 integrability. Mollify inside C. This
proves U_j|C∈H01(C) independently of whether distinct closures touch.

Compactly supported tests in C are legal tests of the actual equation in
G_j; density extends the weak equation to H01(C). Testing by U_j|C gives
∫C|∇U_j|²=k²∫C|U_j|². The restriction is nonzero, since vanishing on C
would propagate in connected G_j and contradict p+s_j at infinity.

M003's normalized disjoint-support fields therefore have L2 norm one,
gradient norm k, and are mutually orthogonal in an enclosing ball.
Compact embedding H01(ball)→L2(ball) excludes infinitely many of them.
This establishes the qualitative finite count conditional only on the
standard compact embedding. There is no hidden regular-boundary premise
in the component restriction. This recovers an old filled-mismatch
spectral mechanism; it is not a new source incompatibility.

## 2. Every filled component has a direct exposed entrance

This improves the earlier cell-by-cell finite itinerary without spectral
finiteness. Fix x∈C_{j,a} and choose a continuous path in G_j from x to a
point of E. Let z be its first exit from C_{j,a}. The compact path stays
inside G_j, so z∈∂C_{j,a}∩G_j⊂∂E∩Γ_{3-j}. A sufficiently small ball at
z lies in G_j. The other smooth wall divides that ball into two connected
sides. Its exterior side is common fluid, meets E, and hence belongs to
E. Its material side belongs to O_j, meets C_{j,a}, and hence belongs
to that SAME component. Thus a nonempty open patch P of the other original
wall is an E-to-C_{j,a} entrance with an actual two-sided U_j collar.

On P the entire Cauchy data are

    U_j=0,   ∂_{ν_{3-j}}U_j=q_{3-j}.

The source is the original complete-wall response, not a free boundary
load. q_{3-j} cannot vanish on all of P: extension by zero across a zero
Cauchy patch and local unique continuation would kill the actual field
on its connected own exterior. Pointwise zeros remain allowed.

The component is not generally all of G_j∩D_{3-j}; it can include many
hidden common-fluid cells and internal portions of Γ_{3-j}, across which
U_j remains its own true-fluid field. No U_{3-j} is continued through its
material by this assertion.

## 3. Same-j filled closures cannot touch under the actual contact theorem

Claim: for fixed j, two DIFFERENT C_{j,a} have disjoint closures. This
does not concern a component of O_1 meeting a component of O_2.

It suffices to prove that every x∈cl(O_j) has arbitrarily small neighborhoods
whose intersection with O_j is nonempty and connected.

If x is away from Γ_j and ∂E, it is an interior O_j point and a small
ball works. If x∈Γ_j but x∉∂E, then x∉cl(E): an E point cannot lie on
Γ_j. A small own boundary chart disjoint from cl(E) has O_j equal to its
connected own-fluid half-chart. This includes ALL buried contacts with
the other wall; the other wall is not a boundary for this U_j domain.

If x∈∂E∩G_j, it is a free patch of Γ_{3-j} and O_j is the connected
other-material half-chart, by section 2's local argument. If
x∈Γ_j∩∂E away from the other wall, the entire local own-fluid half-chart
belongs to E, so x is not in cl(O_j), contrary to the present case.

The remaining possibility is x∈Γ_1∩Γ_2∩∂E. Local same-side coincidence
would again leave no O_j locally (and is globally impossible for a
distinct CB pair). Opposite parallel normals are excluded by the exact
carried contact proof. At a transverse point, use local smooth coordinates
(a,b,t) with G_j={a>0}, G_{3-j}={b>0}. The common quadrant {a>0,b>0}
lies wholly in E, so

    O_j={a>0,b<0}

in the coordinate box. This is connected, and such boxes form a neighborhood
basis. These cases exhaust cl(O_j).

If closures of C and C' met at x, a sufficiently small one of these connected
neighborhood intersections would meet both, and therefore join them inside
O_j. Thus C=C'. The dangerous same-j touching-closure case is excluded by
local contact geometry, not by connected supp(V).

Together with M003's finite count and compactness this gives positive
distance between distinct same-j closures, for this fixed actual pair.
There is no uniform distance estimate over pairs or geometry changes.
In fact local connectedness of O_j at every point of its compact closure
already yields finite component count by a finite cover; the spectral
argument supplies a different, quantitative-type constraint.

## 4. What remains at cross-field contacts

A component closure of O_1 and one of O_2 CAN meet at common original
walls; the preceding local argument does not join different fluid domains.
Away from ∂E the common walls can have opposite normals or tangential
contacts. Such points have not been ruled out by the exposed-contact
theorem. Where the two filled domains overlap, they carry U_1 and U_2,
not a proven common field. Their overlap is exactly hidden common fluid.

Thus the genuine improvement is finite, separated same-field components,
each with a direct E entrance. It does not identify cross-field Cauchy
data in their overlaps or at their touching closures. No smoothing,
regrouping, CB replacement, connected-interior inference, or phase-period
argument has been used.

First open arrow for the present chain: obtain a source-preserving
compatibility restriction between the U_1- and U_2-component systems at
hidden overlaps / buried closure contacts that does not already follow
from their separate entrance data. Finiteness and whole-wall connectedness
alone have not supplied that restriction.

## 5. Comparison and minimal checks

C044 S/P were fully read via corpus blobs c269c1402b28d815b2f7ac3db7125a70f26f825e
and 831bee1f680f6df2bf2d386431c005463ff28244. Its full shell formulas are
for the T=empty branch, so they cannot alone establish the general-X O_j
conclusions. The carried exposed-contact proof is valid in general X and
is the exact additional module used in section 3.

The C009 spectral_delta_packet statement, blob
1d3079d4b7c413e88f73490b1db2883be2cac43d, already states an even stronger
componentwise filled-mismatch spectral/volume conclusion under arbitrary
geometry. Its full proof has not yet been imported. The C016 complete-shell
statement and matching Lemma 2 locator also explicitly use components of
G_j\cl(E), not unfilled material differences. This is a prior-location
finding only until the exact corresponding proof sections are read.

The old fixed B001 cup geometry was read in full, including its ball
diffeomorphism and explicit E,H. It refutes the topology-only claim that
connected whole walls make their portions in opponent fluid connected.
No equality of the two actual fields is known for that geometry; hence it
is not a counterexample to any same-data claim here. No new geometry,
radius search, matching computation, or physical counterexample is built.

Reproduce by checking the distance-cutoff estimates, first exit inside
G_j, and all five local cl(O_j) cases. Local forms, not an assumed finite
intersection decomposition, settle the same-j touching issue.

Verdict: CHECKPOINT.
