# Complete local geometric proof and exact logical countertests

This proof keeps the fixed k,d and coefficient-one plane wave. It does not
use a verdict from any earlier packet, any shape derivative inversion,
boundary analyticity, finite-order contact theorem or pair-dependent
collar. All local geometry below is supplied directly.

## 1. The standard PDE inputs actually needed

For each bounded one-sided smooth obstacle with connected exterior, use
the physical sound-soft solution U=p+s. It solves (Delta+k^2)U=0 on its
exterior, has zero trace on the entire original boundary, is smooth up
to that boundary on compact sets, and has outgoing s=O(1/|x|).

Rellich's zero-far-field theorem and interior unique continuation imply:
if two such far fields agree, their total fields agree on the unbounded
component of the common exterior. This statement does not initially
identify the fields in bounded components. Unique continuation also says
that U cannot vanish in an exterior open set, since its exterior is
connected and U=p+O(1/|x|) is nonzero at large distances.

The remaining standard tools are the smooth-boundary H1 trace theorem,
zero extension for a function of zero trace, density of smooth tests in
H1_0, one-dimensional Dirichlet Poincare, and the change-of-variables and
Sobolev chain rules for a smooth tubular chart. The potentially nonsmooth
difference domains are handled below without applying a smooth-boundary
trace theorem to them.

## 2. Geometry of the entire common exterior

Let Gamma, rho, Phi and D_f be as in T1. Compactness of the smooth
embedded Gamma supplies a common tubular radius even with several
boundary components. The tube identifies the D0 side with t<0 and its
exterior side with t>0. Values outside the tube are unchanged in D_f.

For any continuous f with |f|<rho, define the following map on each closed
normal interval, writing s for its original coordinate:

    H_f(q,s) = -rho + (s+rho)(rho+f(q))/rho,   -rho<=s<=0,
               f(q) + s(rho-f(q))/rho,         0<=s<=rho.

The two definitions agree at zero; they fix both endpoints, are strictly
increasing, and take zero to f(q). They and their inverses depend
continuously on q. Applied through Phi and extended by the identity
outside the tube, this is a global homeomorphism of R^3 taking D0 to D_f.
No differentiability at s=0 is needed for this topological conclusion.
For smooth f the boundary is the stated smooth graph. Thus D_f is
bounded, nonempty and has connected exterior, regardless of the number
of components of D0.

The union closure(D_f1) union closure(D_f2), within each normal fibre,
occupies precisely t<=g(q), where g=max(f1,f2). Outside the tube the two
sets coincide with closure(D0). The same homeomorphism construction
applies to this continuous g, so the complement of this union is
connected. It is unbounded and is therefore exactly the G_infinity
appearing in Rellich continuation. In particular there are no hidden
common-exterior components in this normal-graph configuration.

This is the missing accessibility check in a naive thin-difference proof.
For arbitrary pairs, connected individual exteriors do not by themselves
imply connected common exterior. Here it follows from a precise global
normal-graph property, not from closeness of a few local patches.

Consequently equal far fields give U1=U2 on the entire common exterior.
At a point of boundary(D2) outside closure(D1), take a limit from that
common exterior: U1=U2=0 there. Points common to the two boundaries also
have U1=0 by U1's own boundary condition. The analogous conclusions hold
with indices reversed.

## 3. A supported H1 function on a nonnested difference

Extend U1 by zero into closure(D1), calling the extension V1. On compact
sets this is continuous and H1, because U1 has zero boundary trace; its
weak gradient equals grad U1 on G1 and zero in D1. Put

    w1 = V1 in D2, and w1=0 outside D2.

The trace of V1 on boundary(D2) is zero everywhere. At its points inside
D1 this follows from the definition; at points outside closure(D1) it
follows from Section 2; at common-boundary points it follows from the
zero trace and continuity of U1. Since D2 itself is smooth, restriction
and zero extension therefore give w1 in H1(R^3), continuous with compact
support. Almost everywhere it is U1 on

    Omega1 = D2 \ closure(D1)

and zero elsewhere. Its trace on the smooth boundary of D1 is also zero.
In particular no jump across a crossing or a tangential meeting of the
two boundaries has been introduced. The construction with reversed
indices gives w2 supported in Omega2=D1\closure(D2).

For completeness, the usual assertion w1 in H1_0(Omega1) can be justified
without any regularity of boundary(Omega1). For epsilon>0 set

    w1,epsilon = (1-epsilon/|w1|)_+ w1,

with value zero where w1=0. The radial truncation is Lipschitz on C=R^2,
so it preserves H1. Its support is contained in the compact set
{|w1|>=epsilon}, which lies strictly inside Omega1 since w1 is continuous
and zero on its complement. Its weak gradients are bounded by a fixed
multiple of |grad w1| and converge almost everywhere to grad w1 off the
zero set. On that zero set grad w1=0 almost everywhere, by the Sobolev
level-set property for its two real components. Dominated convergence
gives w1,epsilon -> w1 in H1. Each truncated function can be mollified
inside its positive distance from the complement of Omega1. The resulting
compactly supported smooth approximants prove H1_0 membership. This also
works when the difference has cusps or infinitely many components.

## 4. The exact energy identity

Let nu1 point from D1 into G1 and q1=partial_nu1 U1. Green's identity on
the smooth original boundary, with compactly supported test functions,
gives the distributional identity

    (Delta+k^2)V1 = q1 delta_boundary(D1).

The sign can be checked from the normal of the exterior domain, which
is -nu1 on this inner boundary; the zero value of U1 removes the term
containing the derivative of the test. Equivalently,

    integral grad V1 · grad conjugate(phi) - k^2 V1 conjugate(phi)
       = - integral_boundary(D1) q1 conjugate(phi).

All integrals can be restricted to a fixed ball containing D2 and D1.
The smooth trace q1 and the H1 trace theorem extend this identity from
smooth compact tests to compactly supported H1 tests. Taking phi=w1
annuls the right side because its trace on boundary(D1) is zero.
On D2\closure(D1) the two functions V1 and w1 and their gradients agree;
off that set either the corresponding gradient/value is zero or grad w1
and w1 are zero. Thus

    integral_R3 |grad w1|^2 = k^2 integral_R3 |w1|^2.          (E)

The same identity holds for w2. This argument integrates only across
the smooth original walls. It does not assume Green's formula on a
piecewise-smooth or Lipschitz difference domain.

One can alternatively test the Helmholtz equation on Omega1 with the
H1_0 approximants just constructed. That gives the same identity.

## 5. The thin normal-fibre Poincare estimate

Write the eigenvalues of d nu on a tangent plane as kappa1,kappa2, so
|kappaj|<=K. The tubular volume element is

    dx=J(q,t) dS(q) dt,
    J(q,t)=(1+t kappa1(q))(1+t kappa2(q)).

For |t|<=a and aK<1 it is positive and satisfies

    m=(1-aK)^2 <= J(q,t) <= (1+aK)^2=M.

Almost every normal section of the H1 function w1 is an H1 function of t.
It is zero unless f1(q)<t<f2(q); if f2<=f1 it is identically zero. In the
nonempty interval it has zero endpoint values and interval length at
most eta=||f1-f2||_infinity. Applying the one-dimensional inequality

    integral_I |v|^2 <= (length(I)/pi)^2 integral_I |v'|^2,
    v in H1_0(I),

to real and imaginary parts and then integrating over Gamma gives

    ||w1||_L2^2
       <= (M/m) eta^2/pi^2 * ||partial_t(w1 composed with Phi)||_L2(dx)^2
       <= (M/m) eta^2/pi^2 * ||grad w1||_L2^2.              (P)

The last inequality follows from partial_t Phi=nu(q), a unit vector.
Tangential slopes of f1,f2 do not enter this estimate. Degenerate zero
length intervals contribute zero. The use of Fubini and the smooth
coordinate map is on the fixed full tube, not on a presumed regular
atlas of boundary(Omega1). The same estimate applies to w2.

This also gives a lower bound pi^2 m/(eta^2 M) for the variational first
Dirichlet eigenvalue of any nonempty open difference region in question,
using H1_0 as its definition. Such a lower bound concerns transverse
thickness, not its diameter, total area or number of connected pieces.

For reference, the one-dimensional constant follows by scaling I to
(0,pi) and expanding compactly supported smooth functions in the sine
basis, where each nonzero mode has squared frequency at least one;
density extends it to H1_0. No spectral nonresonance is imposed on either
original obstacle interior.

## 6. Completion of T1 and an explicit neighbourhood

Combine (E) and (P). Their right-side factor is

    C = k^2 eta^2/pi^2 * ((1+aK)/(1-aK))^2.

Condition (L) is exactly C<1. Hence both w1 and w2 are zero. If f1 and
f2 differed at a point, continuity would give a nonempty open subset of
one of Omega1,Omega2. Its corresponding physical total field would then
vanish on an exterior open set. Unique continuation in its connected
individual exterior contradicts its nonzero plane-wave behaviour at
infinity. Thus f1=f2. The eta=0 case already has this conclusion.

For a0 specified in T1, functions with sup norms below a0 satisfy
aK<=1/2, eta<2a0, and

    k eta (1+aK)/(1-aK) <= 6 k a0 <= pi/2 < pi.

They therefore all lie in a single injectivity neighbourhood, including
pairs with crossing graphs. The radius depends only on k and fixed
reference tubular geometry; it is not a uniform radius over all original
obstacles and does not derive from a pair-dependent separation constant.
It happens to be independent of the incident direction because no bound
on the field itself enters the energy contradiction.

In the usual geometric C2 topology, sufficiently close embedded smooth
boundaries are global normal graphs over Gamma and have small sup norm.
One way to verify this is to use the tubular projection: its derivative
on tangent planes is invertible for C1-close embeddings, hence it is a
local diffeomorphism; compactness and closeness to the identity fix its
degree on each reference component to one, making it a global graph.
Alternatively this is the defining local normal-graph chart of the
geometric shape topology. Small perturbations preserve the chosen inside
side and do not add unseen components. This establishes the asserted
C2-open neighbourhood within the original class. The finer C-infinity
topology has the same implication.

Hausdorff closeness of compact sets alone is a different topology: it
does not guarantee a one-sheet normal graph, preserve topology, or give
a common tubular radius. T1 has not silently replaced that weaker
notion by the normal-graph hypothesis.

## 7. Fibre topology, accumulation and continuous paths

Fix any far-field value F0. Every admissible D, whether or not it lies in
this fibre, has an open neighbourhood N_D on which F is injective by T1.
Thus N_D contains at most one member of the F0 fibre.

In particular each point of the fibre is isolated in its subspace
topology. No sequence of distinct members can converge in geometric C2
to an admissible D*: eventually they would all lie in N_D*, contradicting
the at-most-one property. This argument does not need a separate theorem
about continuity of the direct far-field map.

For any compact subset K of the admissible geometry space, finitely many
of the open sets N_D cover K. Each contains at most one point of the
F0 fibre, so their finite union contains only finitely many such points.
Consequently a hypothetical infinite sequence of distinct same-data
obstacles eventually leaves each such compact set.

Possible losses of compactness include translation to infinity,
unbounded extent, degenerating normal injectivity radius, unbounded
geometric norms, or a limit leaving the admissible smooth connected-
exterior class. These are illustrations of missing compactness estimates,
not constructions of physical equal-data sequences. No bound ruling
them all out follows from T1 or from injectivity of the linearized map.

If T is connected and t -> D(t) is a continuous map into one fibre, the
induced map to that discrete fibre is continuous. A connected subset
of a discrete space is a singleton, so D(t) is constant. For an interval
this can also be seen because T1 makes the map locally constant at every
parameter value. Differentiability, bounded speed and a choice of shape
derivative are unnecessary. A path through a nonsmooth or otherwise
inadmissible limit is not a continuous same-fibre path in the space stated
in the theorem.

## 8. What the shape derivative does and does not establish

Under the usual differentiability result for smooth domain perturbations,
the normal height h produces the outgoing linearized Helmholtz field w
with boundary data -h q, q=partial_nu U. If its full far field is zero,
Rellich and connected-exterior continuation imply w=0, so hq=0.

The continuous q cannot vanish on a relatively open boundary patch.
Otherwise both Dirichlet and Neumann data of U would be zero there;
zero extension across that patch has no distributional source, solves
the constant-coefficient Helmholtz equation locally, and vanishes on an
open set. Interior unique continuation would give U=0 on its connected
exterior, a contradiction. Thus q!=0 on a dense boundary subset, h=0
there, and continuity gives h=0 everywhere. This verifies the kernel
argument without dividing at zeros of q or assuming D connected.

This discussion assumes the standard shape-derivative formula only to
identify the linearized operator. Sections 1--7 do not need that formula.
Injectivity of a derivative alone neither supplies a bounded inverse
estimate nor controls the nonlinear remainder relative to the generally
smoothing, small singular values of this operator. T3 makes the logical
failure explicit even when every derivative is injective.

## 9. Full proof of the Hilbert-space counterexample T3

Let H=l2(N;R), and identify H x H with square-summable pairs. For all real
x the displayed A(x) is well defined, since each coordinate has norm at
most 3 e^(-n^2)/n. Its first derivative is

    (DA(x)h)_n = e^(-n^2) h_n (cos(n x_n), sin(n x_n)).

Its squared norm equals sum_n e^(-2n^2)|h_n|^2, so the derivative is
injective for every x. It is compact and is not bounded below on unit
vectors, since ||DA(x)e_n||=e^(-n^2).

Here is also a direct smoothness check, so coordinatewise differentiation
is not being mistaken for Frechet differentiability. The mth formal
derivative, for m>=1, has a uniformly bounded trigonometric pair times
the multiplier e^(-n^2)n^(m-1) product_j h^j_n. This multiplier has finite
supremum for each fixed m. The coordinate product has l2 norm at most
product_j ||h^j||_l2, using ||h||_infinity<=||h||_l2. The formal mth
derivative is therefore a bounded multilinear map. Its difference at x
and y is bounded in operator norm by a constant times ||x-y||_l2, using
the next multiplier e^(-n^2)n^m and the Lipschitz trigonometric functions.
The ordinary one-coordinate Taylor remainder has the same uniform
multilinear bound. Summing it proves Frechet differentiability and the
stated derivative recursively. Hence A is C-infinity as a Hilbert-space
map, with injective derivative everywhere.

For x^(n)=(2pi/n)e_n, the nth coordinate angle is 2pi and every other
angle is zero. Thus A(x^(n))=0=A(0), while x^(n) are distinct and
||x^(n)||=2pi/n ->0. This completely disproves the proposed abstract
implication from everywhere-injective derivatives to locally discrete
fibres in infinite dimension. It says nothing about realization of A
as a physical scattering map; T1 supplies the additional PDE mechanism
that this abstract example lacks.

## 10. Full proof of the global countertest T4 and first open arrow

For B(t)=(t^2-1,t(t^2-1)),

    B'(t)=(2t,3t^2-1).

The two components never simultaneously vanish. A nonzero component of
the derivative stays nonzero near each t, and that scalar component is
strictly monotone there, so B is locally injective everywhere. It is
proper because ||B(t)|| grows without bound as |t| -> infinity. Its
domain R is connected (indeed contractible). Nevertheless B(-1)=B(1)=0,
and solving its first component for zero shows that this fibre consists
of exactly those two points.

Thus even connected parameter space, local injectivity and properness do
not imply global injectivity. Compactness of a physical far-field fibre,
if established later, would combine with T2 to give finiteness, not by
itself a singleton. Connectedness of each physical fibre would give a
singleton, but it is an additional global assertion. Interpolating two
geometries in their ambient shape space provides no reason for F to
remain constant along the interpolation.

The remaining physical step is exclusion (or construction) of two
distinct equal-data obstacles outside every common neighbourhood covered
by the local thin-region argument. Nothing here promotes an auxiliary
Helmholtz field, an abstract map or a path that leaves the admissible class
to such a physical pair. The original fixed-k,d all-obstacle problem is
therefore still unresolved by this package.
