Run_id: 20260908T141649Z_c1cd830e0993. Statement: # M9_countable_fiber_v1: countability without finite physical span

Fix the original real k>0 and d in S^2, and exactly the coefficient-one
plane wave p(x)=exp(ik x dot d) in R^3. An admissible obstacle D is a bounded
open set with C-infinity one-sided boundary and connected exterior
G_D=R^3 minus closure(D). Neither D nor its boundary must be connected.
Let U_D=p+u_D^s be the physical sound-soft field, solving Helmholtz throughout
G_D, zero on the whole boundary, with u_D^s outgoing. Data are the full complex
far field in one common normalization. The empty obstacle, if admitted, has
U=p and zero scattered field.

1. For any fixed far-field function F, the set of distinct admissible
obstacles producing F is at most countable. No finite-dimensional span,
common-exterior connectivity between arbitrary pairs, analytic boundary,
common geometric bounds, or prescribed topology is assumed.

2. For each nonempty admissible reference D_0, there is a number rho>0 and a
smooth normal tubular chart Phi(q,t)=q+t nu(q) for |t|<3rho, such that all
smooth normal-graph obstacles D_h with ||h||_infinity<rho are admissible and
any two such obstacles with the same original data are identical. They agree
with D_0 outside the tube and occupy t<h(q) inside it. No bound on the first
or higher derivatives of h is assumed. This local uniqueness is classical
in substance; no novelty is claimed for it.

3. Define X_m={f in C-infinity(R^3;R): f=-1 on R^3\B_m}. Give X_m the C^1
norm on the closed ball B_m. Let A_m consist of f in X_m for which zero is a
regular value and D_f={f>0} is admissible, with the empty obstacle permitted
as above. For every compact subset K of A_m in this C^1 topology and every F,
only finitely many distinct D_f with f in K produce F. An infinite sequence
of pairwise distinct equal-data obstacles therefore cannot have defining
functions f_j in a common X_m converging in C^1 to an element of A_m.

The final conclusion concerns this specified defining-function topology. It
does not infer compactness from ball containment, Hausdorff or L^1 convergence,
nor from the original scattering conditions. Countable does not mean finite
or unique. Neither original alternative (full uniqueness or an exact physical
nonunique pair) is resolved.
. Proof:
# Complete proof of M9_countable_fiber_v1

Author candidate, not yet native verified. Original Goal remains UNRESOLVED.
The definitions and quantifiers are exactly those in STATEMENT.md.

## Dependencies and source context

The local mechanism is the classical fixed-energy, fixed-angle local
uniqueness argument: Plamen Stefanov and Gunther Uhlmann, *Local uniqueness
for the fixed energy fixed angle inverse problem in obstacle scattering*,
Proc. Amer. Math. Soc. 132 (2004), 1351-1354, DOI
10.1090/S0002-9939-03-07363-5, author manuscript
https://www.math.purdue.edu/~stefanov/publications/obst.pdf.
Its Theorem 1 and Proposition 1 concern C^2 obstacles, local containment
and the volume of filled differences, respectively. We do not import its
theorem as a black box, claim a new local uniqueness theorem, or extend its
hypotheses by changing terminology. Sections 1-3 below supply the particular
thin-normal-collar argument used here, including the whole rough difference
boundary and H^1_0 step. Earlier relay M2 established a more general finite
collar bound; that result is not a logical dependency of this standalone proof.

The standard direct scattering facts used are: smooth-boundary Dirichlet
regularity gives a continuous total field and bounded first derivatives on
each compact subset of the closed original exterior; a Helmholtz solution is
real analytic in its open domain and has unique continuation on a connected
domain; an outgoing solution outside a ball with zero full far field is zero
there (Rellich); a physical scattered field is O(1/r) near infinity. Rellich
and the discrepancy construction are used explicitly in the cited paper's
Proposition 1 proof, p.3. For analyticity one can lift U to exp(ks)U(x), harmonic
in one more variable, and use the harmonic Poisson formula and analytic identity
theorem. Smooth Dirichlet regularity applies only to the original obstacles,
never to the newly formed difference boundary.

The remaining geometric and topological facts used are the compact smooth
tubular neighborhood theorem, the one-variable implicit function theorem,
the interval Dirichlet Poincare inequality, and second countability of
C(K) for compact metric K. The exact uses and quantitative constants are
spelled out below. None is an obstacle-uniqueness theorem in disguise.

## 1. The thin collar and its Poincare constant

Let Gamma=boundary(D_0). A compact C-infinity boundary is a compact embedded
smooth two-manifold, possibly disconnected; compactness supplies a common
positive tubular radius. Orient its normal nu into the exterior. Choose rho
so that Phi(q,t)=q+t nu(q) is a diffeomorphism for |t|<3rho. Let J(q,t)>0 be
its volume Jacobian relative to dS(q)dt, and set

    C_rho=Phi(Gamma x (-2rho,2rho)),
    J_min=min_(Gamma x [-2rho,2rho]) J,
    J_max=max_(Gamma x [-2rho,2rho]) J.

As rho decreases, J_min/J_max tends to one. Decrease rho further so that

    (J_min/J_max) pi^2/(16 rho^2) > k^2.                 (1)

For v in C_c^infinity(C_rho), use the interval (-2rho,2rho) Dirichlet
Poincare inequality on each fixed q. The interval length is 4rho, so

    integral_C |v|^2
      <= (J_max/J_min) (16rho^2/pi^2) integral_C |grad v|^2.       (2)

Indeed partial_t(v composed with Phi)=grad v dot nu(q), whose absolute value
is at most |grad v|. Integrating the interval inequality and comparing the
positive weights gives (2). Density extends it to H^1_0(C_rho). In particular
no nonzero H^1_0 function on any open subset of C_rho can have Dirichlet
Rayleigh quotient k^2: its extension by zero belongs to H^1_0(C_rho), by
the defining closure of compactly supported smooth functions, contradicting
(1)-(2).

## 2. Geometry of arbitrary-height-small smooth graphs

For any smooth h with |h|<rho, define D_h by replacing the interior t<0 by
t<h(q) in the tube and making no change elsewhere. This is a bounded open
smooth one-sided domain. Its exterior is connected. Here is an explicit
topological verification that also covers a nonsmooth maximum of two heights.

For any continuous a(q) with |a|<rho, define, on each normal fiber, the
strictly increasing piecewise affine homeomorphism of [-2rho,2rho] that fixes
the two endpoints and takes 0 to a(q). It depends continuously on q and has
a continuous inverse. Extend it by the identity outside the closed collar.
The resulting ambient homeomorphism takes closure(D_0) onto the closure
of the subgraph t<a(q). Thus it maps the connected G_0 onto the complement
of this closure.

For two smooth heights h,g, their closed obstacle union equals the closure
of the subgraph t<=max(h,g), with the same unchanged interior elsewhere.
Consequently G_h intersect G_g is connected, even if max(h,g) is nonsmooth
and even if h-g has infinitely many sign components or flat zero sets.
Every point of the symmetric difference of these obstacles is in C_rho.
No bound on derivatives of either height has been used.

## 3. Equal data imply uniqueness throughout this collar

Suppose D_h and D_g have the same full complex far field. Their identical
incident planes cancel, and Rellich plus unique continuation give

    U_h=U_g on the whole connected G_h intersect G_g.             (3)

If h!=g, after interchanging them there is a nonempty open set

    O=G_h intersect D_g
      ={Phi(q,t): h(q)<t<g(q)}.

Choose a nonempty connected component Omega of O. It is bounded and lies
in C_rho. The field U_h is smooth in Omega, has bounded gradient there, and
extends continuously with zero value to every point of boundary(Omega).
To verify the last assertion, every boundary point lies on boundary(D_h)
or boundary(D_g). At the first, U_h=0 by its physical boundary condition.
At a point x on boundary(D_g) lying in G_h, sufficiently near x the exterior
side of D_g belongs to G_h intersect G_g. Equation (3), continuity and U_g=0
on the whole original boundary give U_h(x)=0. At a point on both original
boundaries either argument applies. The boundary of an open component
cannot lie inside O, since a small connected ball inside O meeting the
component would be wholly in it. This covers arbitrary roughness of the
new difference boundary.

Unique continuation on connected G_h and U_h=p+O(1/r) show that U_h does
not vanish identically on any nonempty exterior open set. Thus U=U_h|Omega
is a nonzero Helmholtz solution.

We next justify U in H^1_0(Omega) without assuming a trace theorem on Omega.
Choose a smooth chi on [0,infinity), equal to zero on [0,1], equal to one
on [2,infinity), with |chi'|<=C. Then

    U_epsilon=chi(|U|/epsilon)U

is smooth and compactly supported in Omega. Compact support follows from
boundedness, continuity on the closure and zero value on its entire boundary.
It is smooth across the zero set since it vanishes on a neighborhood of that
set. It converges to U in L^2. Its gradient difference is bounded by a fixed
multiple of |grad U| on {0<|U|<2epsilon} and is zero where |U|>2epsilon.
The nontrivial analytic U has a measure-zero zero set: select a nontrivial
real or imaginary component f, and at any zero of f use a first nonzero
derivative of order r. A derivative of order r-1 vanishes there with nonzero
gradient. The zero set is thus covered by regular hypersurface pieces of
countably many derivatives. Each has measure zero. Bounded gradient and
dominated convergence therefore give H^1 convergence U_epsilon to U.

Testing the weak Helmholtz equation with U, using this H^1_0 approximation,
gives integral_Omega |grad U|^2=k^2 integral_Omega |U|^2. Extend U by zero
to C_rho and apply (1)-(2), a contradiction. Hence h=g. This proves part 2
of the statement and a uniqueness neighborhood for every nonempty reference.

## 4. Defining-function neighborhoods, with no fixed boundary topology

For a positive integer m let X_m be as in the statement. Its C^1 topology
is induced by f -> (f,partial_1 f,partial_2 f,partial_3 f) in
C(closed B_m)^4. The compact ball is metrizable. C(closed B_m) with the
uniform norm is separable, for example by Stone-Weierstrass approximation
with rational-coefficient polynomials; a separable metric space is second
countable using balls with rational radii about a countable dense set.
Finite products and subspaces preserve second countability. Therefore X_m,
its subset A_m, and every further subspace are second countable. Completeness
of X_m in the C^1 norm is not asserted or needed.

Every original admissible D has at least one defining function in some A_m.
For nonempty D choose m with closure(D) strictly inside B_m. In a normal
tube set f=-t near t=0, smoothly saturate it to a positive constant on the
interior side and to -1 on the exterior side, and extend those constants
away from the tube. Choose the transition with no other zeros. Then f is
globally smooth, equals -1 off B_m, has D={f>0} and nonzero boundary gradient.
For the empty obstacle take f=-1.

Fix f in A_m with nonempty D_f. Choose the thin rho collar of section 1
for this domain, shrinking rho as needed. Along Gamma, partial_t(f composed
with Phi)=-|grad f|<0. Compactness and continuity let us shrink the collar
so that this normal derivative is bounded above by a negative constant
throughout it. The compact region of closed B_m outside an inner collar
has |f| bounded below by a positive constant, since there are no other zeros.

It follows directly from sufficiently small C^1 distance that any g in X_m
near f has the same sign as f outside the inner collar, is strictly decreasing
on each normal fiber within it, and has opposite endpoint signs. Each fiber
therefore has exactly one zero h_g(q) with |h_g|<rho. The implicit function
theorem gives smooth h_g because g is smooth and its fiber derivative is
nonzero. Thus D_g is precisely the normal-graph domain of section 2. The
geometric proof there makes its exterior connected and shows admissibility.
We have obtained an open C^1 neighborhood V_f such that any two elements
of V_f with the same far field determine the same obstacle, by section 3.
The neighborhood is selected without knowing that far field.

If D_f is empty, f has no zeros: a regular zero would change sign and
produce points of D_f. Hence f<0 everywhere and its maximum on closed B_m
is strictly negative. In a sufficiently small C^0, and hence C^1,
neighborhood all D_g are empty. This supplies the same neighborhood property.

## 5. The entire original fiber is at most countable

Fix F and let Y_m={f in A_m: D_f has far field F}. For each distinct obstacle
D represented in Y_m, put E_D={f in Y_m: D_f=D}. The sets E_D form a partition
of Y_m into nonempty pairwise disjoint relatively open sets. To check openness,
at any f in E_D the neighborhood V_f from section 4 satisfies
V_f intersect Y_m subset E_D. No continuity of the far-field map or closedness
of Y_m is needed.

In a second-countable space, a family of nonempty pairwise disjoint open sets
is countable. Indeed each contains a nonempty basic open set; assign it the
least index of such a member in a fixed countable base. Disjoint sets cannot
receive the same index. Hence only countably many obstacles occur in Y_m.
Every admissible obstacle has a defining function in some A_m, and there are
only countably many positive integers m. Taking this countable union proves
part 1 for the full original class, without a finite-span assumption.

## 6. Compact-family finiteness and the precise degeneration consequence

Let K be compact in the specified C^1 topology and contained in A_m. The open
sets V_f, f in K, cover K and have a finite subcover V_f1,...,V_fN. For any
fixed F, each such neighborhood represents at most one obstacle with data F,
by section 4. Therefore K represents at most N such distinct obstacles. This
does not require the far-field fiber to be closed in K.

If f_j converges to f in A_m in C^1, then K={f,f_1,f_2,...} is compact and
contained in A_m. Part 3 precludes pairwise distinct equal-data D_fj. Thus an
infinite equal-data family must escape all such compact defining-function
families. This is a necessary condition, not a proof that the escape occurs,
and not a geometric compactness theorem for the original class.

## 7. Hostile checks, scope and the still open original arrow

Finite smooth geometry alone does not imply finitely many cells. Section 2
uses the continuous maximum of two heights and an ambient homeomorphism, so
no finite-cell inference appears. Defining functions may encode any number
of components or handles; countability is proved in a common function space
and does not impose a topological type or use a finite-dimensional chart.

No inference from local injectivity of a Frechet derivative is made: actual
nonlinear local uniqueness is proved before the countability argument. No
inference from a discrete set to a finite set is made without compactness.
For instance {1/n:n>=1} is an infinite discrete subset of (0,1], and loses
discreteness at the excluded accumulation point 0 in the ambient compact
interval. This is only a topological diagnostic, not physical obstacle data.
The prior relay's narrow-cap smooth shell sequence separately shows why
Hausdorff-small differences can close a trapped chamber; it is not imported
as an equal-data counterexample and is not used in this proof.

The exact first missing arrow for a full uniqueness route remains:
**two distinct original admissible obstacles cannot have the same fixed
full far field**. Countability and local uniqueness do not prove that arrow.
Even establishing physical compactness and finite fibers would still leave
the possibility of a finite set with two or more members. No exact physical
counterexample and no global injectivity proof is claimed.

Reproduction requires checking the collar Poincare constant, the max-height
connectivity argument, the cutoff H^1_0 proof, and the second-countable
partition argument. There is no numerical computation, asymptotic truncation,
or Lean formalization in this candidate.


Use AGENTS.md to verify the above proof for the statement.