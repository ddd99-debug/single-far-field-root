# Independent hostile review: closed zero surface catalog

Contract A_INDEPENDENT_RELAY_V1_20260908. A only.

## Finding and reviewed bytes

No substantive mathematical error or bearing proof gap was found in
the complete eight-section candidate CLOSED_ZERO_SURFACE_CATALOG.md.
Mandatory mathematical repairs: zero.

The author described the candidate as complete but not yet frozen.
This review is therefore bound to the actual snapshot, SHA-256

    6b248cc3752856d1752e5930358025120f880fe0504b65cf8ef469121ace1568

The source was read in full and copied to
AUTHOR_CANDIDATE_SNAPSHOT.md. Its hash was unchanged at the concluding
check. No author file was edited. This is an independent mathematical
review, not a native verifier verdict or a finding that the original
inverse-obstacle Goal is complete.

The primary Malgrange regularity input was independently checked in
Lebl's full arXiv text during this review. The rest of the argument
was checked directly, including topology, rough nodal truncations,
the exact counting injection, and the pair-level consequences.
No prior PASS, finite-upper-cone result, or desired verdict was used
as a premise.

## 1. Exact assumptions and theorem scope

The reference obstacle is bounded, open, has compact one-sided
C-infinity boundary, and has connected exterior G_D. Obstacle and
boundary connectedness are not assumed. The total field is the
physical field for fixed k>0, fixed real unit d, and the same incident
coefficient-one plane.

The catalog contains connected compact embedded smooth surfaces
without boundary, entirely in G_D, on which the full complex field
vanishes. A catalog member need not be assumed a connected component
of the entire zero set; the proof never uses that stronger assumption.
Surfaces meeting the original obstacle boundary are not catalog
members. Nor are partial, nonclosed, or merely locally visible
zero patches automatically members.

The exterior decay and modulus-one plane imply |U_D|>=1/2 for
|x|>=R. Hence every catalog surface lies in the open ball B_R.
The chosen R also contains the original closed obstacle. This is a
bound for one fixed physical field, not a uniform radius over all
obstacles. In contrast, the real part v can have unbounded nodal
components despite this nonvanishing complex field. The proof
correctly counts only real nodal components entirely contained
in B_R.

The cube count M includes every sine eigenvalue less than or equal
to k^2, including equality. This is the correct threshold for the
later strict spectral contradiction. No size assumption is added:
if M=0 the conclusion simply forces the catalog to be empty.

## 2. Analyticity at all points, including critical points

The exact source was opened directly:
Jiří Lebl, "Levi-flat hypersurfaces with real analytic boundary",
arXiv:0710.3801v3, Section 2, Theorem 2.1, printed p. 4
([HTML](https://arxiv.org/html/0710.3801v3#S2),
[PDF](https://arxiv.org/pdf/0710.3801v3)).
Its regularity theorem covers a smooth embedded manifold contained
in a subanalytic set of equal dimension. No regularity of the
defining equations or nonzero gradient hypothesis is imposed.
The analytic-set case used here is included.

At an arbitrary point q of a catalog surface, choose a ball with
closure in G_D and a smooth local surface patch. F=|U_D|^2 is
real analytic there. It cannot be identically zero on a ball:
connected interior continuation would make U_D zero throughout
G_D, contradicting the exterior lower bound.

The zero set of this nontrivial analytic function has dimension
at most two. For example its local analytic stratification cannot
contain a three-dimensional stratum, which would give an open
zero set. It contains the given two-dimensional smooth patch,
so its dimension is at least two and hence exactly two.
Equivalently, a lower-dimensional analytic stratification cannot
contain a smooth surface of dimension two.

This is a local real analytic set and thus is locally subanalytic.
The source theorem applies to the full local patch through q.
Since q was arbitrary, the conclusion covers every point of the
surface. It does not merely extract some noncritical analytic
subpatch.

The gradient of |U_D|^2 vanishes at every zero of U_D, including
ordinary zeros of its real or imaginary part. Therefore applying
the usual implicit function theorem directly to this particular
defining function would be wrong. The candidate explicitly
avoids that mistake by using equal-dimensional analytic-set
regularity, which also covers simultaneous critical points of
the real and imaginary fields.

This reasoning requires the field on a full neighborhood of the
surface point. It provides no direct analyticity theorem for the
original merely smooth boundary of D, where such an interior
analytic neighborhood has not been supplied.

## 3. Promotion: topology, smoothness, physical field and injectivity

### Separation and collar

A connected compact smooth embedded hypersurface in R3 separates
space into one bounded connected side and one unbounded connected
side, with the surface as their common boundary. This standard
smooth separation statement applies at any genus. In particular the
surface is two-sided and has a global normal collar. No assumption
that it is a sphere is introduced.

Because the surface is compact and lies in the open set G_D, its
distance from the closed set D-bar is positive. A sufficiently
small two-sided collar is disjoint from D-bar. Both half-collars
are connected: each is a product of the connected surface with an
interval.

### Connected exterior after promotion

For H=D union B_Sigma, the exterior is exactly
G_D intersect (R3 minus closure(B_Sigma)). This uses the elementary
closure identity for a finite union.

The first-contact argument establishing its connectedness is valid.
Fix w in the inner half-collar, hence in G_D and the bounded side.
For any x in the proposed exterior, a path from x to w in G_D
exists because a connected open subset of R3 is path connected.
The first time that path meets Sigma exists by separation and
compactness of the path parameter interval. Before that time the
path is on the unbounded side: changing sides requires an earlier
intersection with Sigma.

Immediately before first contact, the path lies in the outer
half-collar. That preceding segment stays in the proposed exterior.
Thus every exterior point can be connected to the same connected
outer half-collar. This proves connectedness of the entire proposed
exterior, rather than merely selecting its unbounded component.

Neither path transversality nor a finite number of later crossings
is required. The argument does not assume general pairwise common
exteriors are connected.

### Boundary and admissibility

Near Sigma, the promoted obstacle is exactly its bounded side.
Near any original boundary point outside the closed bounded side,
the promoted obstacle is exactly D. Original boundary points inside
the bounded side become interior points of H. The two boundaries
are disjoint, so these cases cover all possibilities and give

    boundary(H) = Sigma union
                  (boundary(D) minus closure(B_Sigma)).

Each connected component of the original boundary is wholly on
one side of Sigma. There are finitely many such components:
a compact smooth manifold is locally connected, its connected
components are open in the manifold, and compactness applied to
this open cover yields finiteness. Therefore the retained part is
a union of whole compact smooth components. Its distance from
Sigma is positive. The displayed boundary is compact, smooth and
one-sided, with the claimed local obstacle sides.

The bounded side is contained in B_R. Indeed a point with radius
at least R connects radially to infinity without meeting Sigma,
which is wholly inside that ball. The whole promoted obstacle is
bounded, and the inner collar contains open points newly included
in H and outside D-bar. Thus D is strictly contained in H.

Together with connected exterior, this verifies every original
admissibility condition. No obstacle or boundary connectedness
has been added.

### Physical field and injectivity

The restriction of U_D to G_H solves the same Helmholtz equation,
has the same incident coefficient-one plane and outgoing remainder,
and vanishes on every component of the displayed boundary.
It is analytic near Sigma and has the original smooth boundary
regularity near retained original boundary components.

Exterior Dirichlet uniqueness identifies this restriction with
the physical field of H. Its standard proof uses the radiating
homogeneous Dirichlet energy identity, Rellich, and continuation
in the connected exterior. The fields agree outside B_R, so the
entire complex far fields agree exactly.

Finally, boundary(H) intersect G_D is exactly Sigma: every
retained original boundary point is excluded from G_D by
definition. Consequently the promoted obstacle determines its
catalog surface, proving injectivity. The map does not merely
identify the surface up to a component or an isotopy.

## 4. Rough nodal domains, Sobolev membership and spectral estimate

### Boundary values and bounded gradients

The real part v is nonzero as an analytic function on connected
G_D: along a large ray perpendicular to d it tends to 1.
It solves the real Helmholtz equation and is smooth up to the
original boundary, with zero trace.

The zero extension into D is locally Lipschitz near B_R-bar.
In a smooth boundary chart with exterior defining coordinate
t>=0, the zero trace gives v=t a with a smooth up-to-boundary
function. Extend a smoothly across the chart and multiply by
the positive part of the defining coordinate. This gives the
stated Lipschitz zero extension. A finite chart cover and the
remaining compact region give the needed uniform bounds.

For a nodal component O contained in B_R, every boundary point
in G_D has v=0; otherwise a small connected nonzero neighborhood
would belong to the same component and the point would be
interior. Points of boundary(D) have zero trace. The continuous
extension is therefore zero on all of boundary(O). No smoothness
or finite perimeter of this nodal boundary is assumed.

### The cutoff really has compact support in the rough domain

The sign of v on the connected component is constant. Take the
positive case. The support of the zero-extended
(v-epsilon)_+ restricted to O lies in

    closure(O) intersect {extended v >= epsilon}.

This set is compact because closure(O) is in B_R-bar, and it
is disjoint from boundary(O) because the extended field is zero
there. Hence the support is compactly contained in O, even if
O accumulates on the original obstacle boundary or on the sphere
of radius R. Continuity already proves this; the uniform
Lipschitz bound also gives a positive separation estimate.

The cutoff is Lipschitz on its support region and vanishes in
a neighborhood of the rough boundary. It can thus be mollified
inside O and approximated by smooth compactly supported
functions in H1. Across O's boundary there is no distributional
jump. The weak gradient is exactly
1_{O intersect {v>epsilon}} grad(v).

Dominated convergence applies to both the functions and the
gradients, using bounded O and the uniform gradient bound.
It gives v 1_O in H0^1(O), its zero extension in H0^1(Q), and
gradient 1_O grad(v). The cube contains the entire support with
positive margin because L>R.

For negative nodal components the same argument applies to
-v and then multiplication by -1 returns v 1_O. Thus there
is no sign-dependent gap in the statements for w_O.

### Energy and count

The Helmholtz equation can be tested against the cutoff through
its compactly supported smooth approximation. The displayed
energy identity follows from the gradient formula. Dominated
convergence as epsilon tends to zero yields

    norm(grad w_O)^2 = k^2 norm(w_O)^2.

Each function is nonzero because v is nonzero on a nonempty open
component. Different nodal components are orthogonal in L2 and
in their gradient inner products: the exact zero-extension
gradient formulas have disjoint indicators. Potentially rough
or even positive-measure nodal boundaries introduce no extra
gradient term.

The cube sine normalization L^{-3/2} is correct: each one-variable
sine has squared integral L over (-L,L). Its eigenvalue is
pi^2 |n|^2/(4 L^2). The L2 and H0^1 Parseval identities follow
by odd extension or the usual complete Dirichlet sine expansion.

If M+1 localized nodal components existed, their span would
have exactly the same Rayleigh quotient k^2 for every nonzero
combination. A nonzero combination orthogonal to all M modes
with eigenvalue <=k^2 would have only higher modes. Its
energy would be strictly greater than k^2 times its squared
norm, a contradiction. This also excludes infinitely many
components by taking M+1 of them.

Thus J<=M is valid on arbitrary rough nodal domains under the
stated physical smooth-boundary hypotheses. The argument uses
no regularity of their interfaces and no unproved trace theorem
for those interfaces.

## 5. The nonempty nodal encoding and exact 2^J-1 bound

A nodal component in G_D is open and connected and hence path
connected. It cannot cross Sigma, on which v=0. Therefore it
lies wholly on the bounded side or wholly on the unbounded
side, and in the latter case wholly in E_Sigma. An excluded
component lies inside B_Sigma and hence inside B_R, so it is
one of the counted O_1,...,O_J.

The excluded selection is nonempty. The inner collar is a
nonempty open subset of G_D inside the bounded side. The
nonzero analytic function v cannot vanish identically on it.
A point with v!=0 there belongs to a component that cannot
cross Sigma, producing at least one excluded index.

For a selection I, the union A_I of every real nodal component
except the selected localized ones is unambiguous, even though
there may be unbounded nodal components. For an actual surface
it equals E_Sigma intersect {v!=0}. Since the analytic zero
set of v has empty interior, this union is dense in E_Sigma.

E_Sigma is regular open relative to G_D. Its relative boundary
is exactly Sigma. At every point of that boundary an inner
half-collar is an open set disjoint from its relative closure,
so the boundary point is not interior to that closure.
The other bounded-side points are likewise outside the
closure. It follows that

    E_Sigma = interior_{G_D}(closure_{G_D}(A_I)).

Density alone would not determine an arbitrary open set:
the relative regular-open argument is essential and has
been supplied correctly. There are no omitted hidden pockets
in this reconstruction.

The selection therefore determines E_Sigma and then its
relative boundary Sigma. This proves injection into the
nonempty subsets of a J-element set. Excluding the empty
subset is justified by the inner-collar argument, giving
the exact upper bound 2^J-1, not just 2^J. If J=0 the
catalog must be empty.

This count does not presume that distinct surfaces are
disjoint, nested, or different connected components of the
full zero set.

## 6. Uniform collar quantifiers

Each individual catalog surface has positive distance from
D-bar and a positive two-sided normal tubular radius.
Finiteness of the actual catalog lets one take a positive
eta smaller than half every distance and smaller than every
tubular radius.

Then each surface has distance at least 2 eta from D-bar,
its normal map is a diffeomorphism on |t|<eta, and the image
lies in G_D: a point in the image is less than eta from its
base point, leaving positive distance from D-bar.

This is a single number uniform over the catalog of one
fixed physical field. The argument neither produces a
quantitative number depending only on k,R,J nor supplies
a common tube over arbitrary obstacle families. Distinct
catalog tubes may intersect; disjointness was not asserted.
The nonempty-catalog qualifier is explicit.

## 7. Equal-data consequences and the conditional crossing claim

### Common field and separated nesting

Equal complete complex far fields identify the physical total
fields outside a common ball by Rellich, and then on the
unbounded common-exterior component E(D,H) by continuation.
No equality on bounded components of the common exterior is
used.

Under D-bar subset H, the connected exterior G_H is a subset
of G_D and is exactly that unbounded component. Every boundary
point of H has a full neighborhood in G_D, so continuity and
the zero trace of U_H make U_D zero on the entire boundary.
Each connected boundary component is compact and smooth and
belongs to the catalog, including its critical points.

For mere D subset H, G_H is still a subset of G_D because
D-bar is a subset of H-bar. A component of boundary(H)
disjoint from boundary(D) cannot meet open D (which is inside
open H), and so lies in G_D. Its zero trace follows in the
same way. Components meeting boundary(D) are explicitly left
unclassified. No unproved contact theorem is inserted here.

### Locally visible patches and whole exposed components

For q in boundary(H) intersect G_D intersect boundary(E),
choose a boundary chart for H with closure in G_D. Its
connected exterior half lies in G_D intersect G_H and meets
E because q is in its boundary. The whole half-chart
therefore lies in the same connected component E.
The common-field equality and U_H's zero boundary trace
give U_D=0 on the full local H boundary patch. The all-point
analytic-set argument of Section 2 applies.

If a whole connected boundary component Sigma of H lies
in G_D, it has a connected exterior normal collar avoiding
D-bar and the other boundary components of H. Exposure
at any point makes this collar meet E, hence lie wholly
in E. Trace continuity makes the whole component a
catalog member. Compactness and finiteness of the smooth
boundary components justify choosing the collar.

Thus the count bounds distinct complete exposed components
of this type as all competitors vary. It is not a count
of all hidden components or of all competitors.

### Crossing with an explicitly assumed extension

At a point q of both obstacle boundaries and boundary(E),
the candidate separately assumes a full-neighborhood
Helmholtz extension of U_D agreeing with the exterior
field. This is the new premise, not a derived fact.

Choose a sufficiently small H boundary box inside this
extension neighborhood. Its exterior half is connected.
It meets E in a nonempty open set because q is in
boundary(E), and every point of E lies outside H.
There the extension equals U_D and hence U_H.
Interior Helmholtz continuation makes the two fields
equal throughout the half-box. Their boundary traces
then show that the extension vanishes on the full H
boundary patch through the crossing.

The extension is not the zero germ: otherwise U_D would
vanish on that nonempty open common-exterior part, and
connected physical continuation would contradict its
infinity behavior. Interior elliptic analyticity gives
an analytic nonzero full-neighborhood field, so the
same equal-dimensional analytic-set theorem applies
at the crossing point, including at critical points.

The condition q in boundary(E), the full-neighborhood
extension, and agreement on the exterior side together
supply exactly the open equality set required by UCP.
No continuation from smooth Taylor jets alone is used.

## 8. What has and has not been established

The candidate proves a finite, fully analytic catalog
of complete closed zero surfaces of one fixed physical
reference field, a physical strict enlargement for each
member, and a qualitative common collar radius.
These conclusions are stronger than the existence
of a regular analytic subpatch, but their fixed-field
and full-zero-surface hypotheses remain indispensable.

A competitor's component entering D is outside the
reference field's original domain. A component in
a bounded common-exterior region has no established
common-field equality merely from the far field.
Neither case has been placed in the catalog. The
candidate correctly identifies common-field extension
or zero trace on such hidden parts as an unresolved
arrow.

The companion local sectorial countertest was not
audited here and is not a premise of any proved claim
in this document. Its mention in the discussion cannot
replace the missing global physical argument.

No singleton-fiber theorem, classification of every
hidden boundary, complete original uniqueness proof,
or exact original-class counterexample follows from
this candidate. Original Goal status: unresolved.

No numerical certificate was needed: the reviewed
claims are analytic, functional-analytic and
topological. No native request, recursive worker,
publication, installation or B action was performed.
