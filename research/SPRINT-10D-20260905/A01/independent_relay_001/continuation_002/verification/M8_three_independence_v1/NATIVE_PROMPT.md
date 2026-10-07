Run_id: 20260908T134321Z_d2d065b9904a. Statement: # No three distinct physical zero extensions are linearly dependent

Fix a real k>0, a direction d in S^2, and the coefficient-one incident
plane wave p_d(x)=exp(ik x dot d) in R^3. Let D_0,D_1,D_2 be three
pairwise distinct bounded open obstacles with C-infinity one-sided
boundaries and connected individual exteriors
G_i=R^3 minus closure(D_i). Neither the obstacles nor their boundaries
are required to be connected. The empty obstacle is permitted if it is
included in the admissible convention.

Let U_i=p_d+u_i^s be their physical sound-soft Helmholtz total fields,
where u_i^s is outgoing in the Sommerfeld sense. Assume the full complex
far fields agree at this k,d in the same normalization. Let W_i be the
continuous zero extension: W_i=U_i on G_i and W_i=0 on closure(D_i).

Then W_0,W_1,W_2 are linearly independent over C as functions on R^3.
Equivalently, an identity

    a_0 W_0+a_1 W_1+a_2 W_2=0

with complex constant coefficients implies a_0=a_1=a_2=0. In particular
no complex affine line contains three distinct physical zero extensions
from this equal-data class. If such a class has complex linear span of
dimension two, it contains at most two obstacles.

This is a scoped structural theorem. It does not establish linear
independence for four or more members, finite-dimensional span for the
unrestricted family, global obstacle uniqueness, or a physical
counterexample. No common-exterior connectivity between different
obstacles, analytic obstacle boundary, nonzero normal derivative at
every boundary point, or finite-cell arrangement is assumed.
. Proof:
# Three-term rigidity of physical zero extensions

RH_MODE=RETHLAS_ONLY. This complete scoped helper candidate was derived
independently while testing the proportional hidden branch forced by
three collinear physical extensions. No native verifier was called by
the helper. All original global alternatives remain outside its scope.

## Definitions and dependency boundary

Use the exact k,d,p_d,D_i,G_i,U_i,W_i of `statement.md`. The one-sided
smooth boundary hypothesis means that around every boundary point there
is a coordinate neighborhood in which the boundary is one smooth graph
and the obstacle occupies exactly one of its two open sides. This
implies regular openness, D_i=int(closure(D_i)): a boundary point cannot
be interior to closure(D_i), because its exterior side is open.

The physical fields have continuous zero Dirichlet trace, are smooth up
to a compact smooth boundary patch from the exterior, and solve
(Delta+k^2)U_i=0 in G_i. Consequently the zero extensions are continuous;
their local H^1 regularity is available but is not used in this proof.

The analytic facts used here have the following precise scope. A
classical Helmholtz solution on an open set is real analytic. Indeed,
H(x,s)=exp(ks)U(x) is harmonic in one additional variable; the harmonic
Poisson formula in interior balls gives real analyticity. The statement
holds for complex U by taking real and imaginary parts. A real analytic
function zero on a nonempty open subset of a connected open domain is
zero throughout that domain, by continuation through overlapping balls.
These are interior facts and do not require analytic boundary.

Each physical U_i is not identically zero. The outgoing expansion gives
U_i=p_d+O(1/|x|) uniformly near infinity, whereas |p_d|=1. Thus U_i is
nonzero sufficiently far away. Connectedness of its individual exterior
then prevents its vanishing on any nonempty exterior open set.

No paper-specific theorem is imported for the new argument. Native
arXiv searches for the proportional-branch restriction and the exact
three-term rigidity statement returned unrelated inverse-data theorems;
none is used as a premise. The source and search context are recorded in
`SOURCE_AUDIT.md`. The earlier phase-independence, eigenspace-multiplicity,
and nodal-volume observations are reused relay background, not the new
step and not dependencies of this proof.

# lemma lem:zero-interior

## statement

For each physical extension, int{x:W_i(x)=0}=D_i. In particular W_i is
not the zero function, and two proportional nonzero extensions must have
the same obstacle.

## proof

The inclusion D_i subset int{W_i=0} follows from its definition. Suppose
an open set O is contained in the zero set. If O met G_i, U_i would
vanish on an exterior nonempty open set, contrary to the preceding
analytic continuation and nontriviality. Thus O is contained in
closure(D_i). Since it is open, it is contained in
int(closure(D_i))=D_i. This proves equality of the interiors. Multiplying
a nonzero function by a nonzero constant does not change its zero set,
so proportional extensions determine the same D_i. QED.

# lemma lem:boundary-matching-in-third-exterior

## statement

Suppose

    a_0 W_0+a_1 W_1+a_2 W_2=0,

where all three coefficients are nonzero. Then inside G_1 the boundaries
of D_0 and D_2 agree exactly:

    boundary(D_0) intersect G_1 = boundary(D_2) intersect G_1.

The analogous statement holds after any permutation of the indices.

## proof

Let x belong to boundary(D_0) intersect G_1 and suppose that it does not
belong to boundary(D_2). The set G_1 is open and boundary(D_2) is closed.
Choose a connected small ball B about x contained in G_1 and avoiding
boundary(D_2). The complement of boundary(D_2) is the disjoint union of
the open sets D_2 and G_2. Hence B lies wholly in one of these sets.
Accordingly W_2 is either zero on B or the analytic field U_2 on B.
Also W_1=U_1 is analytic on B. The identity and a_0!=0 therefore make

    W_0=-(a_1/a_0)U_1-(a_2/a_0)W_2

analytic throughout B. Its values on the nonempty open set B intersect
D_0 are zero. Analytic continuation within B makes it zero throughout
B, including the nonempty open exterior side B intersect G_0 supplied
by one-sidedness. This contradicts nontriviality of U_0 in connected
G_0. Thus x is on boundary(D_2). Interchanging indices 0 and 2 gives
the reverse inclusion. The argument is symmetric in all indices. QED.

# lemma lem:opposite-sides

## statement

Under the same three-term identity, at every point of the common
boundary inside G_1, the obstacles D_0 and D_2 occupy opposite sides
of their shared smooth boundary. Their two closures therefore cover an
entire neighborhood of that point contained in G_1.

## proof

Choose a sufficiently small graph neighborhood Q about the point, with
Q contained in G_1. The previous lemma gives literal equality
boundary(D_0) intersect Q = boundary(D_2) intersect Q. Shrink Q so that
this is a single smooth graph with two connected open sides, as supplied
by the one-sided boundary charts. Each obstacle occupies exactly one
of these two sides. There is no fat-Cantor matching issue here: equality
of the two boundary sets holds at every point in the open neighborhood,
not merely on a selected subset or along a frontier.

If D_0 and D_2 occupied the same side, that nonempty open side would be
contained in D_0 intersect D_2 intersect G_1. There W_0=W_2=0, so the
relation would imply a_1 U_1=0. Because a_1!=0, this contradicts
nontriviality of U_1 in its connected exterior. Hence the two obstacles
occupy opposite sides. Their closures cover both sides and the graph,
so Q is contained in closure(D_0) union closure(D_2). QED.

# lemma lem:three-term-domain-rigidity

## statement

If a three-term identity as above has all coefficients nonzero, then
D_0=D_1=D_2.

## proof

Inside the connected open set G_1 consider

    A=G_1 intersect (closure(D_0) union closure(D_2)).

This is relatively closed in G_1. It is also relatively open. Indeed,
at a point in D_0 or D_2 this follows from openness of the obstacle.
Every remaining point of A lies on at least one of the two boundaries.
By boundary-matching-in-third-exterior it lies on both, and by
opposite-sides their closures cover a neighborhood within G_1. Such a
point is again a relative interior point of A.

Boundedness of D_0,D_1,D_2 implies that G_1 contains all sufficiently
distant points while A contains none of them. Thus A is not all of
G_1. A relatively open and relatively closed subset of a connected set
is empty or the whole set. Therefore A is empty. It follows that

    closure(D_0) subset closure(D_1),
    closure(D_2) subset closure(D_1).

Repeating this argument in G_0 gives closure(D_1) subset closure(D_0).
Repeating in G_2 gives closure(D_1) subset closure(D_2). Hence all three
closures are equal. Regular openness turns equality of the closures
into D_0=D_1=D_2.

This argument includes the empty obstacle. If, for example, D_1 is
empty, then G_1=R^3 and the same relatively open/closed argument forces
closure(D_0) union closure(D_2) to be empty. No boundary patch of an
empty obstacle was required. QED.

## Normalization and the proportional-branch attempt

Equal full far fields, the same incidence, and outgoing uniqueness make
the three total fields agree outside a ball containing their obstacles.
Thus any linear relation in this setting also satisfies
a_0+a_1+a_2=0, by evaluating it against that nonzero common field. This
normalization is consistent with the proof but is not needed for its
domain-rigidity step.

The parent derived from the local trace constraints that an affine third
member W_t=(1-t)W_0+tW_1, t!=0,1, would force a bounded component of
G_0 intersect G_1 on which U_1=cU_0 with c=(t-1)/t. The present proof
rules out the complete three-extension configuration by using all of
the third exterior. It does not claim that an arbitrary proportional
hidden branch for a pair is itself impossible, or that every such pair
automatically produces a third physical extension.

The local scalar tests in `HOSTILE_TESTS.md` allow arbitrary nonzero
c!=1 and satisfy the zero traces and side-switch algebra. Their failure
to be bounded complete physical obstacles is exactly what the relative
open/closed argument uses. No planar-screen monodromy construction or
global optical Green computation is duplicated here.

## Scope, first open arrow, and reproducibility

The proof is symbolic and uses no numerical evidence. Check first the
analyticity argument at a point of one boundary away from the other,
then the opposite-side implication, then the relative open/closed set
A. Neither normal derivatives nor a finite stratification is needed.

The first open arrow beyond this scoped theorem is: **the original
equal-data physical structure excludes configurations involving four
or more extensions, or otherwise controls the unrestricted family**.
Three-term independence does not prove that arrow. In particular it
does not establish the original full uniqueness alternative, a physical
collision, or finite-dimensional span.

No unsupported implication is identified inside the scoped derivation.
Any fresh native verification and root adjudication are separate from
this helper proof. A four-term auxiliary construction in HOSTILE_TESTS
also explains why the new argument must not be generalized mechanically.

# theorem thm:three-physical-extensions-independent

## statement

Fix a real k>0, a direction d in S^2, and the coefficient-one incident
plane wave p_d(x)=exp(ik x dot d) in R^3. Let D_0,D_1,D_2 be three
pairwise distinct bounded open obstacles with C-infinity one-sided
boundaries and connected individual exteriors
G_i=R^3 minus closure(D_i). Neither the obstacles nor their boundaries
are required to be connected. The empty obstacle is permitted if it is
included in the admissible convention.

Let U_i=p_d+u_i^s be their physical sound-soft Helmholtz total fields,
where u_i^s is outgoing in the Sommerfeld sense. Assume the full complex
far fields agree at this k,d in the same normalization. Let W_i be the
continuous zero extension: W_i=U_i on G_i and W_i=0 on closure(D_i).

Then W_0,W_1,W_2 are linearly independent over C as functions on R^3.
Equivalently, an identity

    a_0 W_0+a_1 W_1+a_2 W_2=0

with complex constant coefficients implies a_0=a_1=a_2=0. In particular
no complex affine line contains three distinct physical zero extensions
from this equal-data class. If such a class has complex linear span of
dimension two, it contains at most two obstacles.

This is a scoped structural theorem. It does not establish linear
independence for four or more members, finite-dimensional span for the
unrestricted family, global obstacle uniqueness, or a physical
counterexample. No common-exterior connectivity between different
obstacles, analytic obstacle boundary, nonzero normal derivative at
every boundary point, or finite-cell arrangement is assumed.

## proof

Suppose a nontrivial relation exists. If exactly one coefficient is
nonzero, its W_i would be the zero function, contradicting zero-interior
and physical nontriviality. If exactly two are nonzero, the corresponding
extensions are proportional, so zero-interior makes their two obstacles
equal, contradicting pairwise distinctness. If all three are nonzero,
three-term-domain-rigidity makes all three obstacles equal, again a
contradiction. These exhaust the possibilities, proving linear
independence.

Three distinct points on a complex affine line have a relation
W_2=(1-t)W_0+tW_1 with t!=0,1, which is a forbidden nontrivial linear
relation. Finally, three vectors in a two-dimensional complex linear
space are linearly dependent; therefore a class with span dimension
two cannot contain three distinct obstacles. QED.


Use AGENTS.md to verify the above proof for the statement.