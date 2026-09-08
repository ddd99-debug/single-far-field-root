# Geometry and Cauchy constraints for a finite physical span

RH_MODE = RETHLAS_ONLY. This is a complete scoped helper derivation. It
does not assert the finite-span hypothesis for the original problem and
does not perform the root's affine-subspace counting step. No verifier was
called by this helper.

## Definitions and hypotheses

Fix the original real k>0 and d in S2, with incident field
p(x)=exp(ik x dot d), coefficient one. An obstacle is bounded and open,
has smooth one-sided boundary, and has connected exterior
G_D=R3 minus closure(D). The obstacle and its boundary may be disconnected.
The empty obstacle is allowed when relevant. Let U_D be its physical
sound-soft total field and W_D its continuous extension by zero to
closure(D). Only local regularity is used: W_D is H1_loc and piecewise
smooth, not generally H1 on all of R3.

Fix finitely many linearly independent selected physical extensions
W_1,...,W_n and put V=span_C{W_1,...,W_n}. Let F be a family of physical
extensions in V, with the prescribed incidence and one common far field,
and let Sigma_i be the boundary of the ith selected obstacle. Set
S=union_i Sigma_i. Equality in V may be interpreted either pointwise or
as equality of distributions: continuity makes the two interpretations
equivalent here. The common outer field is nonzero, so n>=1 for a
nonempty family.

An **ordinary patch** of S is a connected smooth surface patch Sigma in
an open coordinate neighborhood Q such that every Sigma_i either equals
Sigma in Q or is absent from Q, and at least one equals Sigma there.
Choose either unit normal nu on Sigma and use that same normal in both
one-sided derivative traces. For W in V write

```text
w(W)=W|Sigma,
p_+(W)=lim from the plus side of nu dot grad W,
p_-(W)=lim from the minus side of nu dot grad W,
J(W)=p_+(W)-p_-(W).
```

The traces are defined pointwise along the patch. They are complex linear
in W, and w is common to both sides by continuity.

## Standard PDE input, with source and local reconstruction

The background Cauchy uniqueness statement is as follows. On a bounded
connected smooth domain Omega, let q be an essentially bounded scalar
potential and let u belong to H2(Omega). If (-Delta+q)u=0 and both u and
its outward normal derivative vanish on a nonempty relatively open
boundary subset, then u vanishes throughout Omega. For the present
application q=-k^2 is real, so the statement may be applied separately to
real and imaginary parts.

Source: Mikko Salo (editor), *Unique continuation for elliptic equations*,
Fall 2014 lecture notes, paper_id=JYU-Salo-2014-UCP,
theorem_id=Theorem 3.9, arXiv id=not applicable; the full proof and the
preceding Theorem 3.8 were read in the downloaded local text.
Primary URL: <https://www.jyu.fi/en/file-download/download/public/11763>.
Local files: `sources/salo_unique_continuation_2014.pdf` and `.txt`.
The source's proof extends the domain and glues zero across the patch;
both trace conditions remove interface terms. Its bounded-domain H2
hypotheses are not imposed globally on an outgoing field below: the
needed constant-coefficient local form is reconstructed directly.

# Lemma 1: local zero-Cauchy uniqueness without analytic boundary

## Statement

Suppose a smooth surface Sigma divides a coordinate neighborhood Q into
two sides. Let u be C2 on one side, smooth up to Sigma, solve
(Delta+k^2)u=0 there, and satisfy u=partial_nu u=0 on Sigma. Then u is
zero in a smaller one-sided neighborhood of every point of that patch.
Consequently a physical U_D cannot have its normal derivative identically
zero on any nonempty open subset of its boundary.

## Proof

Extend u by zero to the other side, obtaining a continuous function v on
a smaller Q. For any smooth test phi compactly supported in Q, Green's
identity on the u side gives

```text
integral v(Delta+k^2)phi
 = integral_Sigma (u partial_n phi - phi partial_n u) = 0.
```

Artificial outer boundary terms vanish because phi is compactly supported.
Thus (Delta+k^2)v=0 distributionally in Q. There is no analytic-boundary
assumption: smoothness and the two zero traces are enough for this step.

The lift H(x,s)=exp(ks)v(x) is continuous and distributionally harmonic
in four dimensions. Here is a direct regularity justification. Smooth
radial mollifications H_epsilon are harmonic on slightly smaller open
sets. Their mean-value identities pass to H by local uniform convergence.
The resulting mean-value property implies that convolution with any
sufficiently small normalized radial mollifier equals H itself. Hence H
is smooth and harmonic. The Poisson formula then gives real analyticity
inside balls. Since H vanishes on the nonempty extended open side, the
analytic identity principle makes it zero on a connected smaller
neighborhood. Restricting s=0 proves the claim for u.

If partial_nu U_D were zero on a physical boundary patch, this argument
would make U_D zero on an exterior open set. Analytic continuation in
connected G_D would make it zero everywhere there. This contradicts
U_D=p+O(1/|x|), since |p|=1. Therefore the normal derivative has a
nonzero point in every boundary open patch. By continuity it is nonzero
on some smaller open patch. This does not assert pointwise nonvanishing
on the entire boundary. QED.

# Lemma 2: an exposed boundary patch for distinct obstacles

## Statement

If D and E are distinct obstacles satisfying the geometric hypotheses,
then at least one of boundary(D) intersect G_E and boundary(E) intersect
G_D contains a nonempty relatively open smooth surface patch.

## Proof

Suppose both intersections were empty. Then connected G_E avoids
boundary(D). The complement of boundary(D) is the disjoint union of the
two open sets D and G_D. Since D is bounded, G_E contains points near
infinity lying in G_D. Connectedness forces G_E to be contained in G_D.
Interchanging D and E gives the reverse inclusion. Equal exteriors give
equal closed obstacles. A smooth one-sided domain is regular open,
D=int(closure(D)): the reverse inclusion beyond D is excluded at each
boundary point by its open exterior side. Thus D=E, a contradiction.

At a point of either nonempty intersection, the other exterior is open,
so a small open boundary patch lies entirely in it. If one obstacle is
empty, use a boundary patch of the nonempty one; its counterpart's
exterior is all of R3. Two empty obstacles are not distinct.

The argument imposes no connectedness on D or E themselves, no nesting
assumption, and no connectivity on their common exterior. QED.

# Lemma 3: finite support rigidity

## Statement

For every family member W_D in V, boundary(D) is contained in S.

## Proof

If a point of boundary(D) were outside S, choose a connected small ball
avoiding all selected boundaries. On this ball each W_i is either zero
or an analytic Helmholtz field: the ball lies wholly inside its obstacle
or wholly in its exterior. Therefore W_D, being a finite linear
combination, is analytic in the entire ball. Its zero values on the
obstacle-side open subset force zero values on the exterior-side open
subset as well. Connectedness of G_D and physical nontriviality give a
contradiction. This reconstructs the conditional support statement in
the supplied M3 proof; the supplied correct verifier verdict is not used
as a substitute for the argument. QED.

# Lemma 4: regularization by removing finite relative frontiers

## Statement

Let M be a smooth embedded surface contained in a finite union of closed
smooth embedded surfaces Sigma_1,...,Sigma_n. Every nonempty relatively
open patch O of M contains a smaller nonempty patch with an ambient
coordinate neighborhood in which each Sigma_i either coincides with M
or is absent, and at least one coincides.

## Proof

Set A_i=M intersect Sigma_i, closed in M, and let F_i be its relative
frontier in M. Because A_i is closed, F_i=A_i minus int_M(A_i) is closed
and has empty interior. A finite union of these closed nowhere-dense
sets cannot fill O. This follows by successively shrinking a nonempty
open set to avoid each closed nowhere-dense set; no semialgebraic or
analytic stratification is involved.

Choose a small connected coordinate subpatch O' of O avoiding all F_i.
For each i, the set A_i intersect O' is both relatively open and closed
in O'. Therefore it is either all of O' or empty. Since M is covered by
the Sigma_i, at least one of them contains O'.

If O' is contained in Sigma_i, the inclusion of the two-dimensional
smooth subpatch into the two-dimensional smooth surface has invertible
differential and is locally open. Thus at any selected point x of O',
M and Sigma_i coincide in a sufficiently small ambient neighborhood.
If Sigma_i is absent from O', then x is not in the closed Sigma_i, and
a sufficiently small ambient neighborhood misses Sigma_i. There are
only finitely many surfaces, so shrink once to achieve all these
properties simultaneously. Finally choose a connected coordinate
neighborhood in which M is one graph with two connected sides.

This proves existence of a regular subpatch. It does not assert that
every intersection point is regular, that intersection frontiers are
small in measure, or that the whole union has finitely many cells. QED.

# Lemma 5: the trace products are necessary physical constraints

## Statement

At every point of every ordinary patch of S, every family extension W_D
satisfies

```text
J(W_D) w(W_D)=0,
J(W_D) p_+(W_D) p_-(W_D)=0.
```

For every W in V the traces exist and are complex linear functions of
its basis coefficients. Thus each displayed constraint is a product of
two or three complex linear forms, or affine linear forms after any
affine coefficient normalization.

## Proof

Each selected extension is smooth from either side of the ordinary
patch, continuous across it, and either zero or a Helmholtz field on
each side. Finite linear combinations preserve existence and linearity
of those traces.

Fix a point x on the patch. If x is not on boundary(D), W_D is either
identically zero near x or is the analytic physical field U_D near x.
Its derivative jump is zero. If x is on boundary(D), Lemma 3 puts its
boundary locally inside the single smooth patch Sigma. The
equal-dimensional inclusion makes the two boundaries coincide locally.
The one-sided obstacle condition makes W_D zero on one entire side and
its trace zero. Consequently w=0 and at least one of p_+,p_- is zero.
Both displayed products vanish in either case.

The two derivative traces use one and the same nu, not separate outward
normals for each side. Reversing nu swaps the sides and negates both
derivatives, leaving both vanishing conditions unchanged. No conjugates
occur: these are complex polynomial constraints. No global H1 norm or
pairwise common-exterior equality is needed. QED.

## Normalization note

Every selected extension equals the same physical total field U near
infinity by equal full far fields and outgoing uniqueness. If
W_D=sum_i a_i W_i, comparison there gives
U=(sum_i a_i)U. Since U is not identically zero, sum_i a_i=1.
Thus the actual coefficient points lie in H={sum_i a_i=1}. Basis
independence makes coefficients unique. This observation does not
assert finite dimensionality for an arbitrary equal-data family.

## Hostile tests

**Cavities.** Let D={1<|x|<2} and E={|x|<2}. They are distinct bounded
smooth one-sided domains, yet neither boundary has a patch strictly in
the other's exterior. The exterior of D has the bounded component
{|x|<1}, so it is disconnected. This refutes the geometry lemma after
dropping its individual-exterior-connectivity hypothesis. It is a
geometric example, not an equal-data physical example.

**Nested, disconnected, and empty examples.** For concentric balls of
different radii the outer ball's boundary lies in the smaller ball's
exterior. For D=B_1(-3e_1) union B_1(3e_1) and E=B_1(-3e_1), the second
component of boundary(D) lies in G_E; both individual exteriors are
connected. If E is empty, every boundary patch of nonempty D lies in
G_E. These examples explain why no obstacle-connectedness or nonnesting
assumption belongs in Lemma 2.

**Fat-Cantor intersection.** In a local rectangle, let K be a closed
nowhere-dense positive-measure Cantor set in (-1,1). There is a
nonnegative smooth function f with zero set K. One explicit construction
uses the complementary intervals I_j=(a_j,b_j), lengths ell_j, a fixed
positive bump psi on (0,1) flat at its endpoints, and

```text
f(x)=exp(-1/ell_j^2) psi((x-a_j)/ell_j), x in I_j;
f(x)=0, x in K.
```

Derivative bounds C_m ell_j^(-m)exp(-1/ell_j^2) and endpoint flatness
show the pieces glue smoothly. The graphs z=0 and z=f(x), with y free,
intersect in K times an interval, with positive surface measure and no
relative interior. Points on K have no neighborhood where the graphs
coincide or are disjoint. Lemma 4 correctly discards the frontier and
extracts a smaller open patch; it does not claim all-point regularity.

**Both product constraints are needed.** These are exact auxiliary local
Helmholtz examples, not admissible obstacle scattering constructions.
Across z=0 put W_D=sin(kz) for z>0 and W_D=0 for z<0. Its traces are
w_D=0, p_+=k, p_-=0. With smooth U_E=cos(kz), the cubic vanishes on the
whole affine line but the quadratic is t(1-t)k. With U_E=sin(kz), the
quadratic vanishes on the whole line but the cubic is t(1-t)k^3. Checking
only t=0 and t=1 would miss both obstructions.

## Scope, reproducibility, and one integration arrow

All proofs are local or topological and exact. The original hypotheses
are retained; no analyticity of obstacle boundaries, pairwise common
exterior connectivity, finite cell decomposition, or global H1 property
has been introduced. No full uniqueness or physical collision is claimed.

The one remaining integration arrow outside this helper's responsibility
is: **the arbitrary-family affine-subspace counting lemma, together with
the local constraints and line exclusion proved here, yields the proposed
3^(n-1) finite-span bound**. That separate counting argument is assigned
to the root and is not imported here.

To reproduce, read the definitions and Lemmas 1--5 before the theorem
below. The primary-source statement and proof for Cauchy continuation
are preserved locally, but Lemma 1 also gives a direct constant-coefficient
proof. No computational evidence or verifier result is needed to read
the algebra; any native verification and root promotion remain separate.

# Theorem: affine-line exclusion for genuine physical extensions

## Statement

Under the definitions and hypotheses above, consider the set Z of W in
V satisfying both trace-product constraints at every point of every
ordinary patch of S. No complex affine line contained in Z can contain
two distinct family extensions W_D and W_E. In particular, each complex
affine subspace contained in Z contains at most one family extension.

## Proof

Suppose an affine line contained in Z contains W_D and W_E with D!=E.
By Lemma 2, after interchanging D and E there is a nonempty boundary
patch O of D strictly inside G_E. Lemma 3 places boundary(D) in S.
Apply Lemma 4 inside O to obtain an ordinary patch whose ambient
neighborhood remains contained in G_E. Choose nu to be the outward
normal of D. By Lemma 1, shrink further to a nonempty open patch where
A=partial_nu U_D is nonzero at every point. The field U_E is analytic
through this entire neighborhood. Set

```text
w=U_E|Sigma,     B=partial_nu U_E|Sigma.
```

The line may be parameterized as W_t=(1-t)W_D+tW_E, t in C. At each
point of the selected patch its traces are exactly

```text
w(W_t)=t w,
p_+(W_t)=(1-t)A+tB,
p_-(W_t)=tB,
J(W_t)=(1-t)A.
```

Since the entire line lies in Z, the quadratic identity gives
t(1-t)A w=0 for every t. Thus w=0 wherever A!=0. The cubic identity
gives

```text
t(1-t) A B ((1-t)A+tB)=0   for every t in C.
```

Its coefficient of t at t=0 is A^2 B, hence B=0 on the same open patch.
The analytic field U_E has both its value and normal derivative zero
there. Apply Lemma 1 to either side of that smooth patch inside G_E.
It gives a nonempty open zero set of U_E. Analytic continuation in the
connected exterior G_E gives U_E=0 throughout G_E, contradicting
coefficient-one plane incidence and outgoing decay.

Distinct obstacles cannot have the same extension as functions: the
exposed patch from Lemma 2 has an open D-side set in G_E where W_D=0;
equality W_D=W_E would make U_E zero there and give the same contradiction.
Thus the line connecting two distinct family extensions is nondegenerate.
Any affine subspace containing both also contains that line, proving the
last assertion. QED.
