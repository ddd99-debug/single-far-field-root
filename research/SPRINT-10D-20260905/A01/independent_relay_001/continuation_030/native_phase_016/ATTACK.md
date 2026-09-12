# Executed downstream transplantation tests

These are author-side route tests written after req1 was sent. They are NOT in req1 and receive no verdict from it. They are not used as premises of S/P. No original counterpair is asserted.

## Exact primary-source inspection

Brooks--Davidovich, *Isoscattering on surfaces*, arXiv:math/0205219, paper_id BD0205219, Section1, Theorems1.1--1.2 and their complete proofs, were downloaded as BD.pdf and read in BD.txt. Their starting data are a finite group G, subgroups H1,H2 meeting each conjugacy class equally, and a surjection pi1(M)->G. Their covers carry a Laplacian intertwiner expressed as a finite sum of deck actions. In the noncompact hyperbolic-surface setting of Section1, applying this operator to the incoming/outgoing expansion intertwines the scattering operators; their definition of isoscattering there is equality of poles and multiplicities. The proof does not identify the two operators in fixed Euclidean coordinates or keep a specified plane wave unchanged. This paragraph is a scope comparison, not application of their theorem to obstacles. [Primary paper](https://arxiv.org/abs/math/0205219).

The rest of this file consists of independent tests of attempted adaptations, not further claims attributed to that paper. The source proof suggests two concrete tasks: obtain a genuine Euclidean single-end realization, and fix both the actual incoming plane and its full outgoing coefficient. Neither task follows from an abstract intertwining relation.

## Test 1: localized physical replacement with an unchanged exterior patch

The complete proposed S/P theorem treats actual original fields, not a bounded cavity spectrum. Its LemmaF already executes this adaptation in positive smooth radial geometries R_j=R_0-b_j, with b_j supported in a proper cap. All complete original geometry/PDE conditions are retained. A shared surface outside the cap is exposed because the common exterior is the radial epigraph of max(R_1,R_2), which is connected. Equal far fields then propagate the shared component and force b_1=b_2. Thus, conditional only on the correctness of the full submitted proof, this specific transplantation/gluing design is excluded. Infinite flatness at the rim is covered by the no-cone lemma, rather than by an assumed analytic wall or a nonzero normal derivative.

A proposed repair would replace the ENTIRE connected wall, or remove every exposed shared patch of any altered component. That repair leaves the component theorem's hypothesis, so it must be tested separately; it is not ruled out by the first test.

## Test 2: finite covers of an ordinary Euclidean exterior

Suppose the replacement is to construct a connected finite N-sheet covering of a compact manifold-with-boundary having one end exactly R^3 minus a closed ball, and then use that cover, with its pulled-back metric, as a second physical exterior. Include the compact smooth obstacle boundary in the source manifold so that approaching it is not spuriously counted as an end. This is the natural compact-core version of an obstacle exterior.

The remote end retracts to S^2 and is simply connected. Each connected component of its preimage under a covering therefore maps diffeomorphically to it. There are N such components, since a fiber has N points. A finite covering is proper: over a compact set take a finite cover by evenly covered relatively compact coordinate neighborhoods and use the finiteness of the sheets. Hence the preimage of a sufficiently large compact core is compact. For successively larger cores these N remote components persist individually, so the covering has exactly N ends. An actual bounded-obstacle exterior, after adjoining its compact boundary, has one end. Thus this attempted adaptation requires N=1. In a direct Sunada triple with that ordinary base, [G:H1]=[G:H2]=1 gives only the base itself.

This test explicitly assumes an ordinary unbranched covering with an ordinary simply connected Euclidean end. It is not an exclusion of orbifold ends, branched constructions, or some different gluing. Such modifications require their own proof of smooth Euclidean realization and are not covered by this end count.

There is an even more rigid observation if both source and target of the proposed covering are already connected open subsets of Euclidean R^3 and the map is a local Euclidean isometry. On a small ball, preservation of the Levi-Civita connection makes its coordinate second derivatives zero (the Christoffel symbols on both sides are zero). Its derivative is thus a constant orthogonal matrix on that ball. Connectedness and overlapping balls give one global orthogonal matrix A and translation b, so the map is x->Ax+b and is injective. A nontrivial metric covering between two such open Euclidean domains is therefore unavailable. A manifold or orbifold base need not have global Euclidean coordinates, so this observation cannot simply be extended to it.

## Test 3: retain the actual plane and far field under a finite Euclidean field transplant

Let U_1=p+u_1^s be an ACTUAL original physical field. Suppose, on a sufficiently remote common exterior, a proposed transplanted field is

 V(x)=sum_(g=1)^M c_g U_1(A_g x+b_g),

with fixed orthogonal A_g, translations b_g and complex coefficients c_g. These maps send every sufficiently remote point into G_1, so the expression has an actual field domain there and is outgoing after its incoming part is removed. This is only a conditional description of a proposed field; it is not a choice of arbitrary sources or a construction of its whole zero wall.

The incoming part is exactly

 sum_g c_g exp(ik b_g dot d) exp(ik x dot A_g^T d).

Consequently coefficient-one incidence p is retained if and only if, for each distinct direction v among the A_g^T d and also v=d,

 sum_(g:A_g^T d=v) c_g exp(ik b_g dot d) = 1 if v=d, and 0 otherwise.       (I)

To justify necessity without an angular-density substitution, choose a vector xi whose dot products with the finitely many distinct directions are all different; this avoids finitely many planes. Restrict x=s xi. Differentiating the resulting exponential identity at s=0 from order zero through one less than the number of directions yields an invertible Vandermonde system. This proves linear independence of the distinct plane waves. If equality was initially known only remotely, their entire real analyticity extends it to every x. Sufficiency of (I) is immediate by grouping the exact terms.

Writing u_1^s(x)=exp(ikr)F_1(theta)/r+O(r^-2), with x=r theta, gives

 |A_g r theta+b_g|=r+theta dot A_g^T b_g+O(r^-1),
 (A_g r theta+b_g)/|A_g r theta+b_g|=A_g theta+O(r^-1).

Thus the exact far-field coefficient of the outgoing part of V is

 F_V(theta)=sum_g c_g exp(ik theta dot A_g^T b_g) F_1(A_g theta).            (O)

Equality of the complete original data further requires F_V(theta)=F_1(theta) for EVERY theta. Neither (I) nor (O) follows just from an intertwining or matching spectrum. The signed coefficients and translation phases must both remain; taking moduli, keeping finite angular modes, or replacing the plane by a smooth density would change the test.

As an immediate test, T=(I+R)/2 with R a half-turn around d preserves p. Its outgoing field agrees with F_1 precisely when F_1(R theta)=F_1(theta). Producing a different actual obstacle for the transplanted field still requires an entire smooth zero wall with connected exterior and no exterior singularity. Even a datum with this discrete symmetry is not supplied by the operator identity. This is a first failed implication of this proposal, not a proof that no asymmetric obstacle can have such a datum. The earlier continuous-symmetry/finiteness discussion cannot replace that construction.

## Route conclusion and one first open original arrow

The localized cavity mechanism is tested against actual E and whole original traces in S/P. Its proposed global-cover bypass either leaves the actual single Euclidean end under the tested unbranched construction or requires a different, presently unconstructed geometry. The finite rigid-motion field bypass has the explicit necessary equations (I),(O), but no actual second whole zero wall was constructed. I do not claim that all transplantation mechanisms are impossible, or that these elementary applicability tests are new general uniqueness theorems.

First open original physical arrow: exclude or exactly realize a distinct original-plane pair whose differing boundary components have no exposed common patch. This includes separated whole walls and the possible transverse-contact configurations retained by S/P. No argument here forces an arbitrary pair to enter the removed contact class. The old canonical affine/exponential-gap families remain unexcluded and their nonzero-parameter entire-incidence question is not changed by these tests.
