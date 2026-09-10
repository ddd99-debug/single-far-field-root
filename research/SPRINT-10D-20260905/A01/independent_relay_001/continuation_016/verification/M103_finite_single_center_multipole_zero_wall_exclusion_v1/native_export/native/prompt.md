Run_id: 20260910T203748Z_2c3a9f90eb0a. Statement: # Finite single-center outgoing multipoles cannot support a closed sound-soft boundary

Status: AUTHOR_PROOF_CANDIDATE, not independently fresh verified. This excludes
one exact ansatz. It does not settle the original single-far-field uniqueness
problem, and does not exclude an infinite outgoing multipole expansion.

## Statement T

Fix k>0, d in S^2, an integer L>=0, and arbitrary complex constants a_lm. Let
Y_lm be any standard basis of spherical harmonics of degree l, and put, for
x in R^3 minus {0}, r=|x|,

    u(x) = exp(ik d.x)
           + sum_{l=0}^L sum_{m=-l}^l a_lm h_l^(1)(kr) Y_lm(x/r).

There is no nonempty compact C-infinity embedded two-dimensional manifold M
without boundary in R^3 minus {0} such that u|M=0. M need not be connected.

In particular, this u cannot be the total field of any nonempty bounded
sound-soft obstacle with C-infinity boundary and with the expansion center
strictly inside the obstacle. The conclusion applies to the original
admissible subclass with connected exterior without needing that condition,
or connectedness of the obstacle or its boundary, convexity, symmetry,
nesting, or a size restriction.

The same conclusion holds with any fixed center x0: after translation the
incident wave has the nonzero scalar factor exp(ik d.x0); dividing the whole
field by that factor restores exactly the coefficient-one incident wave and
only changes the arbitrary multipole coefficients.

## Dependencies and scope

The finite spherical-Hankel formula is DLMF 10.49.1 and 10.49.6. The spherical
harmonic convention is the restriction of homogeneous harmonic polynomials.
The argument otherwise proves its needed elementary algebraic lemmas below,
using polynomial factorization over R, the Euclidean algorithm over a rational
function field, analytic implicit/inverse function theorems, and the
one-variable holomorphic identity theorem. In particular no algebraic-curve
compactification theorem or assertion about a singular locus's dimension is
an unproved dependency.

PROOF.md gives the complete proof. ADVERSE_CHECKS.md records the singular-set,
complexification, constant-propagation, and topology attacks and the precise
limits of the result. SOURCES.md records the primary retrieval and the unused
initial compact-curve approach. No code experiment, native/model call, fresh
verifier, formalization, Git, or external publication was performed.


# Complete additional root physical corollary

# No finite spherical harmonic far field for a physical plane-wave obstacle

Status: new ROOT AUTHOR CANDIDATE, pending complete fresh verification.
This is a consequence of the full finite-single-center theorem T, whose
complete proof must accompany this one. It is not an inverse uniqueness
theorem and constructs no equal-far-field pair.

## Exact statement

Fix k>0 and d in S2. Let D be a nonempty bounded open subset of R3 with
C-infinity boundary and connected exterior Omega=R3 minus closure(D).
Let u=exp(ik d.x)+u_s be its classical sound-soft scattering solution:
(Delta+k^2)u_s=0 in Omega, u_s is outgoing, and u=0 on all of boundary(D).
The usual smooth-boundary solution is continuous up to boundary(D); this
local boundedness is the only boundary regularity property of u_s used below.

For every choice of expansion origin o in R3, write the far-field convention

    u_s(o+r omega)=exp(ikr)/r (F_o(omega)+O(1/r)),  r -> +infinity.

Then F_o is not a finite linear combination of spherical harmonics. Thus
it has infinitely many nonzero spherical harmonic degrees about every o.
The assertion concerns exact equality, not the quality of finite numerical
approximations. Neither D nor its boundary is required to be connected.

In global coordinates, F_o(omega)=exp(ik omega.o)F_0(omega). Moving o is a
change of far-field phase convention, not a change of the given incident
plane wave. The proof does not compare different physical incident waves.

## 1. Finite far field implies a finite multipole formula in the exterior

Suppose F_o=sum_{l=0}^L sum_m f_lm Y_lm, using an orthonormal spherical
harmonic basis. Put y=x-o, r=|y|, and

    v(x)=sum_{l=0}^L sum_m a_lm h_l^(1)(kr)Y_lm(y/r),
    a_lm=k i^(l+1) f_lm.

The exact finite Hankel formula in theorem T gives

    h_l^(1)(kr)=i^(-l-1) exp(ikr)/(kr)+O(r^(-2))

for fixed l, uniformly in angular variables. Therefore v is outgoing,
solves the Helmholtz equation off o, and has far field F_o. The difference
u_s-v has zero far field outside a sufficiently large sphere centered at o.
For clarity, the needed zero-far-field implication can be obtained directly:
project the smooth Helmholtz solution on each Y_lm on spheres r>R. Each
projection solves the spherical radial ODE; the outgoing condition leaves
only c_lm h_l^(1)(kr). Its far-field coefficient is i^(-l-1)c_lm/k, hence
zero, so c_lm=0 for every l,m. Completeness of spherical harmonics implies
u_s-v=0 on every such sphere, thus throughout r>R. Projection of the
uniform far-field remainder, the radial ODE, and the Sommerfeld condition
is legitimate on each compact sphere. Equivalently this is the usual
Rellich argument for constant-frequency outgoing fields.

Both functions are real analytic solutions on Omega minus {o}. This set
is connected. If o is not in Omega, it is Omega itself. If o is in Omega,
an open connected subset of R3 is polygonally connected; a polygonal path
through o can be modified inside a ball compactly contained in Omega to
avoid its center. A punctured three-dimensional ball is path connected.
This proves connectedness also in that case. Unique continuation for the
constant-coefficient Helmholtz equation now gives

    u_s=v everywhere in Omega minus {o}.                         (C1)

Only the standard analyticity/unique-continuation property of classical
Helmholtz solutions and completeness of spherical harmonics are used here;
no inverse uniqueness theorem, Rayleigh hypothesis at the boundary, or
continuation through the obstacle is assumed.

If all coefficients vanish, (C1) implies u_s=0 in Omega. Continuity up to
the nonempty boundary would give exp(ik d.x)=0 there, impossible. Hence we
may choose L to be the largest degree with at least one nonzero a_lm.

## 2. An exterior or boundary center is impossible

For fixed l the highest inverse-radius power in the exact finite Hankel
formula gives

    lim_{r down to 0} r^(l+1)h_l^(1)(kr)
       = -i (2l-1)!!/k^(l+1),

where (-1)!!=1. Consequently, for our maximal L and any fixed omega,

    lim_{r down to 0} r^(L+1)v(o+r omega)
       = -i (2L-1)!!/k^(L+1) sum_m a_Lm Y_Lm(omega).             (C2)

All lower l terms tend to zero after this scaling; the sum is finite.

If o is in Omega, a whole ball around o lies in Omega, where u_s is bounded.
If o is on boundary(D), smoothness supplies a nonempty open angular cap
A and epsilon>0 such that o+r omega is in Omega for 0<r<epsilon and omega
in A. To see this without a geometry restriction, choose coordinates with
outward normal e3 and write the boundary near o as x3=g(x1,x2), with
g(0)=0 and Dg(0)=0, exterior above the graph. The fixed cap omega3>3/4
lies above g(r omega') for all sufficiently small r; g(r omega')=o(r)
uniformly on that cap. The classical solution is bounded on this local
exterior neighborhood by its continuity up to the smooth boundary.

In either case, (C1) and local boundedness make the left side of (C2) zero
on a nonempty open angular cap. The degree-L spherical harmonic on the
right must vanish identically: it is the restriction of a homogeneous
harmonic polynomial, and vanishing on the cap implies vanishing on an
open cone in R3. A polynomial vanishing on an open set is the zero
polynomial. Linear independence of the degree-L basis then gives all
a_Lm=0, contradicting the choice of L. This includes L=0. Thus o cannot
be in Omega or on boundary(D).

## 3. An interior center contradicts the complete closed-surface theorem

The only remaining case is o in D. The full boundary M=boundary(D) is a
nonempty compact smooth embedded two-dimensional manifold without boundary
and is disjoint from o. Formula (C1) extends to every point of M by
continuity of both sides there. The exact field

    exp(ik d.x)+v(x)

therefore vanishes on all of M. Translate x=o+y and divide this equality
by the nonzero constant exp(ik d.o). The incident term becomes exactly
exp(ik d.y), and the scattered part is still a finite single-center
outgoing multipole sum with arbitrary complex coefficients. Theorem T,
with its complete algebraic-amplitude, dense-regular-patch, exponential-
germ and compact-phase-level proof, excludes such M. This contradiction
finishes the corollary.

## Scope and source checks

The Hankel coefficients and signs were checked against the primary NIST
identities [DLMF 10.49.1](https://dlmf.nist.gov/10.49.E1),
[10.49.6](https://dlmf.nist.gov/10.49.E6), and the corresponding
[small-radius and large-radius limits](https://dlmf.nist.gov/10.52).
The finite formula itself is also proved by recurrence in the independent
complete audit of T, which is to be supplied with the fresh candidate.
The decay/singularity consequences above follow directly from that finite
formula, so no asymptotic statement uniform in unbounded l is used.

The classical boundary continuity and Helmholtz analytic continuation are
standard forward PDE properties, explicitly named dependencies. They are
not consequences of finite diagnostics or author agreement. A fresh review
must check their applicability under the stated C-infinity admissibility.
An infinite multipole sum can invalidate the algebraic-amplitude and
highest-finite-degree steps; this proof makes no assertion about that case.
The original full-class single-far-field uniqueness problem remains
UNRESOLVED. No computation or formalization is claimed for this corollary.


# Standalone complete verification boundary

# M103 complete finite-single-center multipole verification scope

This standalone AUTHOR candidate asserts exactly Statement T: for every fixed
k>0, d in S^2, every finite integer L>=0 and arbitrary complex multipole
coefficients, a coefficient-one plane wave plus the stated finite outgoing
spherical multipole sum at one center has no nonempty compact C-infinity
embedded two-manifold without boundary in the punctured three-dimensional
space on which its total field vanishes. Check the exact translated-center
variant and sound-soft-obstacle consequence with all stated hypotheses.
Disconnected surfaces and obstacles are allowed. No bound on finite L,
coefficient size, obstacle size, convexity, nesting or symmetry is assumed.

Read the COMPLETE ORIGINAL AUTHOR PROOF first. Then read every complete
independent mathematical supplement directly. Their opinions or historical
verdicts are not premises. Preserve the author's initial reasoning, the
abandoned compact-curve approach and all actual qualifications. This package
does not assert M102/B17, a theorem for infinite or multiple-center outgoing
expansions, or either unchanged original physical alternative. The original
problem is context only and remains unresolved.

## Exact amplitude and modulus constraint

Verify the exact terminating spherical-Hankel identity, its phases,
factorials, powers of k and r and its initial/recurrence normalization.
Use the full independent recurrence derivation when supplied; verify it,
not its review label. Check the stated DLMF identities and their precise
scope if retained as citations. Distinguish an exact finite formula from
an asymptotic expansion. Verify arbitrary spherical-harmonic conventions
through homogeneous harmonic polynomials and arbitrary complex constants.

Check A=B/r^N and the uniform O(1/r) bound, including L=0 and all-zero
coefficients. Check polynomial coefficient conjugation, the reduced real
element U+rV modulo r^2=q, and the nonzero physical-sheet modulus condition.
Prove q is nonsquare in the rational function field and that the norm
U^2-qV^2 is a nonzero real polynomial. Do not discard the negative-radius
sheet or assume the resultant is nonzero without this argument. Handle
the possible nonzero constant case and the exact square-free reduction.

## Singular locus, graph identification and algebraic germs

Check the entire Lemma 1 proof for an arbitrary smooth embedded surface,
without a semialgebraic-boundary or analyticity hypothesis. Verify the
direction chosen transverse to its tangent plane and avoiding every
D_v P_j=0 subspace, prime-factor argument, coprimality over the rational
coefficient field, the Euclidean identity with nonzero polynomial right
side, and the contradiction on an open graph base. Establish density as
well as openness of regular points, including disconnected real factors.

At a regular point verify that the smooth surface coincides with an open
part of the analytic implicit graph, rather than merely a thin subset.
Check the local complex implicit graph and nonzero positive-radius square
root; no global algebraic surface or global complexification is assumed.

Check the complete algebraic-germ/exponential Lemma 2. In particular,
justify the reversal of algebraicity from f over C(s) to s over C(f),
all finite-field tower steps, the nonzero elimination polynomial, the
open image and entire identity, and the contradiction along w=T/c from
the highest exponential power. Constants and derivative-zero exceptions
must be handled. No global branch, compactification, pole theorem or
Stacks result is an unstated premise of this elementary proof.

## Phase, singular points and topology

Verify exp(-ik(r-d.x))=-A on the boundary and its modulus and phase signs.
Check the two successive one-variable identity arguments on a complex
bidisc, then the specialized nonzero algebraic equation on a parameter
line with nonzero phase derivative. Keep r nonzero and all denominator
hypotheses. Deduce vanishing tangential differential on regular patches.

Pass to every singular point using CONTINUITY OF THE TANGENTIAL
DIFFERENTIAL on the smooth surface and its regular-point density, not
the false general inference that a continuous function constant on dense
pieces is constant. Prove local constancy and constancy on each component
without assuming different components share a value. Check compactness
and smoothness of the selected connected component.

Treat the zero phase level as a ray and exclude a two-manifold by rank.
For a positive phase level derive the whole paraboloid graph without a
squaring ambiguity. Check equality of tangent dimensions, invertibility
of projection on the component, and the nonempty open/compact-image
contradiction in R^2. Verify the translated incident scalar and the exact
physical subclass consequence; do not infer general inverse uniqueness.

## Adverse examples and byte obligations

Check every original adverse example, including the exact monopole zero
circle, the changed incident j0 wave with a spherical zero boundary, all
finite coefficients and complex phases, and the explicitly excluded
infinite/multiple-center cases. Include and check every independent
supplementary exact argument, identifying any correction separately from
the original proof. A review's no-error-found statement is never a premise.

All selected originals must be supplied as full byte-identical snapshots
with SHA256 and length bindings. Complete UTF-8 text is attached directly;
there is no compressed proof and no old 148-source payload. Preserve all
actual mathematical code and outputs if any. A sealing script is provenance
code only and must not be run against a frozen source. There is no invented
numerical experiment or future terminal. Check every source/assembly span
and every JSON field and report exactly which files and proofs were read.

Root owns the eventual submission and mathematical acceptance. This private
preparation performs only copying, assembly, serialization and byte checks.

## Additional complete root physical far-field corollary

The complete root_corollary/PROOF.md is a separate newly scoped assertion:
for every nonempty bounded smooth sound-soft obstacle with connected
exterior and fixed k,d, its exact physical far field is not finite in
spherical harmonics about ANY origin o. It is ROOT AUTHOR, not a claim
contained in the earlier frozen independent audit. Read and verify this
full new proof directly; a later agreement message is not a premise.

Check the phase convention F_o(omega)=exp(ik omega.o)F_0(omega), the
coefficients a_lm=k i^(l+1) f_lm and the exact finite Hankel outgoing
coefficient. Prove the zero-far-field implication via the complete
spherical projection/radial ODE argument, including the outgoing condition,
the legitimate projections, completeness and equality outside a sphere.
Verify connectedness of Omega minus one point by actual path modification,
then the applicability of constant-coefficient Helmholtz analyticity/UCP.
Do not invoke continuation through D or assume a boundary Rayleigh series.

Handle all-zero coefficients. For a nonzero finite expansion, choose the
true highest nonzero degree and check the exact small-r coefficient
-i(2L-1)!!/k^(L+1), including L=0. For an exterior center use local
boundedness; for a boundary center prove the uniform nonempty exterior
angular cap from the one-sided smooth graph and apply boundary continuity.
Check why the leading harmonic cannot vanish on that cap without being
zero everywhere. Both cases must be excluded, not simply assumed absent.

For the remaining interior center use equality and continuity at EVERY
boundary point, the exact incident scalar under translation, and the
complete theorem T already supplied. Explicit standard forward-PDE
dependencies are boundary continuity of the classical smooth Dirichlet
solution and analytic unique continuation of Helmholtz solutions. Check
their hypotheses; neither a computation nor author agreement verifies
them. No connectedness of D or its boundary is added. This is an exact
nontermination statement, not a restriction on numerical approximation
and not inverse uniqueness.

The sealed independent PROOF_CHECKS.md supplies its complete eight-section reconstruction, including the exact Hankel recurrence derivation. Its Section 8 distinction between a globally displayed field and a merely far-out expansion is part of the review boundary. The separately supplied complete root physical corollary is an additional assertion and was not part of that frozen independent audit.
. Proof:
# Complete author proof of Statement T

This is an AUTHOR_PROOF_CANDIDATE, not a fresh-verifier acceptance. All sums
below are finite. The original full physical uniqueness problem remains open
in this work.

## 1. Exact algebraic amplitude and a nonzero polynomial modulus constraint

Write q(x)=x_1^2+x_2^2+x_3^2 and r=sqrt(q(x))>0 on real x!=0. Every spherical
harmonic Y_lm is the restriction of a homogeneous harmonic polynomial H_lm
of degree l. Thus Y_lm(x/r)=H_lm(x)/r^l. No real-valued or special normalization
of the basis is required; all its constants are allowed to be complex.

The exact, not asymptotic, identity is

    h_l^(1)(z) = exp(iz) sum_{j=0}^l
                    i^(j-l-1) (l+j)!/[2^j j! (l-j)! z^(j+1)].             (1)

This follows from DLMF 10.49.1 and 10.49.6:
https://dlmf.nist.gov/10.49.E1 and https://dlmf.nist.gov/10.49.E6.
In particular the outgoing part of u is exp(ikr) A(x,r), where

    A(x,r) = sum_{l,m} sum_{j=0}^l
       a_lm i^(j-l-1) (l+j)! H_lm(x)
          /[2^j j! (l-j)! k^(j+1) r^(l+j+1)].                            (2)

Consequently A belongs to C[x_1,x_2,x_3,r,r^(-1)] subject to r^2=q(x).
There is a polynomial B(x,r) and an integer N>=1 with A=B/r^N; for example
N=2L+1 works, including L=0. Formula (2) also gives

    sup_{omega in S^2} |A(t omega,t)| = O(t^(-1)) as t -> +infinity,       (3)

because H_lm(t omega)=t^l H_lm(omega), each finite j-term is O(t^(-j-1)),
and every H_lm is bounded on S^2. Constants may depend on all fixed data.

Conjugating polynomial coefficients, while leaving x and r as indeterminates,
is denoted by #. For real x,r this agrees with numerical complex conjugation.
The polynomial

    F(x,r)=B(x,r) B#(x,r)-r^(2N)

has real coefficients. In the real ring with r^2=q reduce it uniquely to
U(x)+r V(x), where U,V are real polynomials. This reduced element is nonzero:
if it were zero, substitution r=t>0, x=t omega would give |A|^2=1 for every
t>0, contrary to (3).

The polynomial q is irreducible in R[x_1,x_2,x_3]. For completeness, a
factorization of this homogeneous quadratic into nonconstant polynomials
would be into homogeneous linear forms. A product of two linear forms has
symmetric matrix rank at most two, whereas q has rank three. Homogeneity of
the factors also follows by comparing lowest and highest homogeneous degrees
in their product. Since this polynomial ring is a unique factorization
domain, q is not a square in R(x_1,x_2,x_3): the exponent of the prime factor q
in a square of a rational function is even. Therefore

    P_0(x) = U(x)^2-q(x)V(x)^2                                      (4)

is a nonzero real polynomial. Indeed, if V!=0 and P_0=0, q=(U/V)^2; if V=0,
then P_0=0 forces U=0. Equivalently (4) is the norm under r -> -r of the
nonzero element F of the quadratic function field. This argument addresses
the possible spurious component from the negative-radius sheet directly.

If u=0 on M, division by exp(ikr) gives, on M,

    exp(-ik f(x)) = -A(x,r),       f(x)=r-d.x.                         (5)

Here f is real, so |A|=1. Hence F=0 and P_0=0 on M. If P_0 is a nonzero
constant there is already a contradiction. Otherwise let P be the product
of its distinct nonconstant real irreducible factors. It is a nonzero
square-free polynomial and has the same real zero set as P_0. In particular

    M is contained in {P=0}.                                          (6)

The square-free step is essential; keeping repeated factors would make their
gradients vanish artificially.

## 2. A smooth surface cannot have an open patch entirely in this singular locus

We prove the following elementary lemma without a stratification assumption.

LEMMA 1. If a C-infinity embedded surface M in R^3 is contained in the zero
set of a nonzero square-free real polynomial P, its points with grad P!=0
are relatively open and dense in M.

Proof. Openness is immediate. To prove density, suppose a nonempty relatively
open smooth surface patch W is contained in {P=0, grad P=0}. Factor
P=c product_{j=1}^J P_j into distinct nonconstant real irreducibles. For each
j the real vectors v satisfying D_v P_j=0 as a polynomial form a proper
linear subspace: this condition is linear in v, and all three coordinate
derivatives cannot vanish for a nonconstant polynomial in characteristic
zero. Choose p in W. There is a vector v transverse to T_p M and outside
the union of these finitely many proper linear subspaces. This is possible
because transversality is an open nonempty condition and a finite union of
proper linear subspaces has empty interior. Normalize v and use orthogonal
coordinates (y_1,y_2,t) with t-direction v.

For each j, D_v P_j is nonzero and has strictly smaller total degree than
P_j, so P_j does not divide D_v P_j. Reducing D_v P modulo P_j gives

    (D_v P_j) c product_{i!=j} P_i,

which is nonzero in the integral domain R[x]/(P_j). Here irreducible elements
are prime in the polynomial unique factorization domain. Thus no P_j divides
D_v P, and P and D_v P have no common nonconstant factor in R[x]. They
remain coprime when viewed as polynomials in t over K=R(y_1,y_2): Gauss's
lemma, or clearing denominators of a common primitive factor, proves this.
The choices D_v P_j!=0 ensure no factor P_j depends only on y_1,y_2, so P
has positive t-degree and the preceding argument has not hidden a factor
in the coefficient field.

The Euclidean algorithm in K[t] therefore supplies b,c in K[t] with
b P+c partial_t P=1. Clearing their finitely many coefficient denominators
produces B_1,C_1 in R[y_1,y_2,t] and a nonzero polynomial D(y_1,y_2) with

    B_1 P+C_1 partial_t P=D(y_1,y_2).                                  (7)

By transversality and the smooth inverse function theorem, a smaller patch
of W is the graph t=g(y_1,y_2) over a nonempty open set of R^2. Both terms
on the left of (7) vanish on that graph, so D vanishes on the whole open
base. A nonzero real polynomial cannot vanish on a nonempty open set (apply
the one-variable polynomial identity consecutively to a rectangle there).
This contradiction proves the lemma. QED.

At any regular point p of M, choose local orthogonal coordinates (s,t,z)
with partial_z P(p)!=0. The analytic implicit function theorem expresses
{P=0} locally as z=g(s,t), with g real analytic. The surface M coincides with
an open part of this graph near p, not merely with an arbitrary subset of it:
differentiating P|M=0 gives T_p M=ker dP, the projection onto (s,t) is a local
smooth diffeomorphism of M, and the unique implicit solution of P=0 identifies
its graph with g. After shrinking, this holds throughout the chosen patch.

The same polynomial implicit function theorem over C supplies a holomorphic
g(s,t) near the real point, satisfying the identical polynomial equation.
Moreover q(x(p))=r(p)^2>0, so the positive real radius extends uniquely to a
holomorphic square-root germ of q on this small complex graph. It is algebraic
and nonzero after another shrinking. No continuation through r=0 is being
assumed.

## 3. An elementary exponential/algebraic-germ lemma

LEMMA 2. Let f and g be holomorphic germs in one complex variable s, each
algebraic over C(s). If c is a nonzero complex number and g=exp(c f), then
f is constant.

Proof. Suppose f is not constant. It is transcendental over C itself: any
nonzero constant-coefficient polynomial vanishing at f would force the
continuous nonconstant germ to take values in a finite set. A nonzero
polynomial relation R(s,f)=0 exists by algebraicity over C(s), after clearing
denominators. R must have positive degree in s, since otherwise it would
give the excluded relation over C. When viewed as a polynomial in s with
coefficients in C(f), it is nonzero: evaluation from C[w] to C(f) is injective.
Thus s is algebraic over C(f). Since g is algebraic over C(s), transitivity
of finite algebraic extensions shows g is algebraic over C(f). Clearing
denominators gives a nonzero Q(w,z) in C[w,z] such that Q(f,g)=0.

To spell out the transitivity step, C(s,f) is finite over C(f), because it is
generated by the algebraic element s, and g satisfies over that field the
same polynomial it satisfies over C(s). The tower has finite degree.

Consequently Q(f,exp(c f))=0 as a germ. A nonconstant holomorphic function
has a point with nonzero derivative in every sufficiently small nonconstant
representative; otherwise its derivative vanishes identically and it is
constant. At that point the holomorphic inverse function theorem shows that
its image contains an open set. Therefore the entire function

    H(w)=Q(w,exp(c w))

vanishes on an open set and then on all of C by the identity theorem. Write
Q(w,z)=sum_{j=0}^J q_j(w) z^j with q_J a nonzero polynomial. If J=0 the
identity already contradicts q_0!=0. If J>=1, evaluate w=T/c, T real, and
divide H(T/c)=0 by exp(JT):

    q_J(T/c) = -sum_{j<J} q_j(T/c) exp(-(J-j)T).                         (8)

The right side tends to zero as T tends to +infinity. A nonzero polynomial
q_J(T/c) cannot tend to zero along this ray: its nonzero highest coefficient
gives growth of a nonnegative integer power of T, including a nonzero
constant when its degree is zero. This contradiction proves the lemma. QED.

Thus no compactification, global branch choice, logarithmic branch, pole
claim, or multivalued global exponential is needed. The initial compact-curve
argument is a valid alternative route but is not a premise of this proof.

## 4. The phase has zero tangential derivative on every regular patch

Use the graph and complex square-root germ of Section 2. Define f=r-d.x and
A by (2) on it. Both are holomorphic in the complex parameters (s,t), and
(5) holds for all real (s,t) in an open rectangle of the surface patch.
It follows that (5) holds holomorphically on a smaller complex bidisc:
first fix a real t and apply the one-variable identity theorem in s; next
fix a complex s and apply it in t. This explicit iterated argument is needed;
an arbitrary real subset would not be an identity set in two complex variables.

Suppose the tangential differential of f at a real point of this patch were
nonzero. At least one of partial_s f or partial_t f there is nonzero. Rename
the parameters if necessary and freeze t at that real value t_0. The germ
z=g(s,t_0) is algebraic over C(s), because it satisfies P(s,t_0,z)=0; this
specialized polynomial is nonzero since partial_z P at the point is nonzero.
The radius germ is algebraic over C(s,g), satisfying its quadratic equation,
and therefore algebraic over C(s). Every coordinate of x, and consequently
f and A, is algebraic over C(s). Formula (2) has only powers of the nonzero
radius in its denominator on the germ, so it remains holomorphic there.

Apply Lemma 2 to g_*= -A, c=-ik and this f. Equation (5) and k>0 give all its
hypotheses. It says f is constant on this one-variable germ, contradicting
the chosen nonzero derivative. Hence

    d(f|M)=0 at every point of M where grad P!=0.                        (9)

This argument only uses a single algebraic curve germ through a point, so
it neither assumes that the entire C-infinity boundary is algebraic nor
chooses one global complexification of it.

## 5. Passing through singular points and between local pieces

The ambient function f(x)=|x|-d.x is C-infinity on R^3 minus {0}. Its
restriction to M has a continuous tangential differential in every smooth
chart. Lemma 1 makes the set where (9) is proved dense in each chart; taking
limits shows d(f|M)=0 everywhere on M, including all points in the singular
locus of P.

In a small connected coordinate ball on M, zero derivative implies f is
constant by integrating along straight segments in the coordinate domain.
Thus f is locally constant on M and consequently constant on each connected
component K. This neither assumes finitely many algebraic strata nor asserts
that constants from unrelated components agree. Each component K is a closed
subset of compact M, hence compact, and is itself a nonempty smooth surface
without boundary. A component can be chosen since M is nonempty.

## 6. No compact closed surface lies in one phase level

By Cauchy-Schwarz, f(x)>=0. Let c be its constant value on the chosen K.
If c=0, equality in Cauchy-Schwarz gives x=t d with t>0 (x=0 is excluded).
The image of a two-dimensional embedded surface cannot lie in this line:
the differential of its inclusion would have rank at most one, contradicting
rank two. Thus c>0.

Write x=y+z d with y in d-perp, identified with R^2. The equation f=c is

    sqrt(|y|^2+z^2)-z=c,

which, without squaring ambiguity, is equivalent to

    z=(|y|^2-c^2)/(2c).                                                (10)

Indeed the latter implies z+c=(|y|^2+c^2)/(2c)>0 and hence the original
square-root equation. This is the whole smooth graph over R^2. At any point
of K its tangent space is the two-dimensional tangent space of this graph,
because the former is included in the latter and both have dimension two.
Projection pi(x)=y therefore has invertible derivative on T K. The inverse
function theorem implies pi(K) is a nonempty open subset of R^2. On the other
hand K is compact, so pi(K) is compact and thus closed. The connected plane
has no nonempty subset both open and compact: an open-and-closed nonempty
subset is the entire plane, which is not compact. This is the contradiction.

Statement T follows. The proof excludes even a single compact boundary
component and hence allows arbitrary disconnected obstacle or boundary
configurations in the stated admissible class. It does not use connected
exterior, so certainly does not replace that original condition by a stronger
one. It says nothing about an infinite multipole expansion, a multi-center
ansatz, or the equality of general full far fields. QED.


# Complete accompanying file: S16_PROOF_CHECKS.md

```text
# Complete independent proof checks for the finite-multipole theorem

AUTHOR CROSS-CHECK. This is an independent reconstruction of the stated
finite ansatz exclusion, not a native/fresh-verifier verdict and not a
global obstacle uniqueness result. Every multipole sum below is finite.

## 1. Exact amplitude, including arbitrary complex coefficients

Let r=|x|>0, q=x_1^2+x_2^2+x_3^2, and let H_lm be the homogeneous
harmonic polynomial whose restriction to the unit sphere is Y_lm.
The polynomials H_lm and all multipole coefficients may be complex.
Homogeneity gives Y_lm(x/r)=r^(-l)H_lm(x); no real basis is required.

Here is an independent check of the finite spherical-Hankel formula.
The elementary base functions are
  h_0(z)=-i exp(iz)/z,
  h_1(z)=-exp(iz)/z-i exp(iz)/z^2.
They follow by combining j_0=sin(z)/z, y_0=-cos(z)/z and
j_1=sin(z)/z^2-cos(z)/z, y_1=-cos(z)/z^2-sin(z)/z.
The spherical recurrence is h_(l+1)=(2l+1)h_l/z-h_(l-1).
Set
  C(l,j)=(l+j)!/[2^j j!(l-j)!], 0<=j<=l,
and set C(l,j)=0 outside that range. The formula to prove is
  h_l(z)=exp(iz)sum_(j=0..l)i^(j-l-1) C(l,j)z^(-j-1).
It holds at l=0,1. The recurrence is equivalent coefficient by
coefficient to
  C(l+1,j)=(2l+1)C(l,j-1)+C(l-1,j).
For the interior indices, factor
(l+j-1)!/[2^j j!(l-j+1)!] from the right side. The residual factor is
  2j(2l+1)+(l-j+1)(l-j)=(l+j+1)(l+j),
which gives the left side. The endpoint indices j=0,l,l+1 follow
from the same factorial formula with the absent terms set to zero.
Thus the identity is exact for every finite degree. This uses the
usual elementary recurrence/base characterization of spherical
Hankel functions, not a large-radius asymptotic or an external
complex-order assertion.

Consequently the entire finite outgoing sum is exp(ikr)A(x,r),
where A is a finite sum of
  constant * H_lm(x) r^(-l-j-1).
The constants include arbitrary a_lm, powers of i and fixed k>0.
With N=2L+1>=1, A=B(x,r)/r^N for a complex polynomial B.
Uniformly for real unit omega,
  A(t omega,t)=O(t^(-1)),
since its jth radial term has degree t^(-j-1).
Finiteness is used here: all harmonic polynomials are bounded on
the sphere, and finitely many coefficient bounds can be summed.
There is no claim uniform as L or the coefficients vary.

## 2. Real elimination cannot collapse to the zero polynomial

For polynomial coefficients let # mean complex conjugation; leave the
indeterminates x,r unchanged. For real x,r it agrees with conjugation
of values. The product BB# has real coefficients because applying #
leaves the whole product unchanged. Hence
  F(x,r)=B(x,r)B#(x,r)-r^(2N)
is real. Divide by the monic polynomial r^2-q to obtain the unique
remainder U(x)+rV(x), with U,V real polynomials.

This remainder is nonzero. Otherwise substitution r=t, x=t omega
on every physical positive-radius point would give
  |A(t omega,t)|^2=1.
It contradicts the uniform decay just proved as t tends to infinity.
This argument does not assume that the modulus constraint is
automatically nontrivial for an arbitrary algebraic amplitude.

The polynomial q is irreducible in R[x_1,x_2,x_3]. Any nontrivial
factorization of its degree-two homogeneous expression would consist
of two homogeneous real linear forms. To justify homogeneity, the
lowest and highest nonzero homogeneous degrees in each factor add
under multiplication, since the homogeneous polynomial ring is an
integral domain. Their sums both equal two, forcing each factor to
have a single homogeneous degree. A product of two linear forms
has associated symmetric matrix (ab^T+ba^T)/2, with rank at most
two; q has the rank-three identity matrix. This is impossible.

Unique factorization now makes q nonsquare in the fraction field
R(x). Indeed a rational square has even exponent at every irreducible
polynomial, including q. Thus
  P_0=U^2-qV^2
is a nonzero real polynomial: if V=0 its vanishing forces U=0;
if V!=0 it would make q=(U/V)^2. This also checks the possible
negative-radius sheet. The norm of a nonzero quadratic-field
element cannot vanish; no elimination component is being assumed
away.

If the given total field vanishes at a real point, put
  f(x)=r-d.x.
The exact phase relation is
  exp(-ik f)=-A(x,r).
As f is real, |A|=1 there, so F and P_0 vanish there. If P_0 is
constant this already rules out any point. Otherwise replace it
by the product P of its distinct nonconstant real irreducible
factors. This square-free P has exactly the same real zero set
as P_0. All hypothetical surface points therefore lie in {P=0}.
Repeated factors, including any unnecessary power of q from
clearing radius denominators, have now been removed.

## 3. Dense regular points on an arbitrary smooth embedded surface

This step must not assume that the surface is semialgebraic or
appeal without proof to the dimension of an algebraic singular set.

Suppose a nonempty relatively open surface patch W lay in
P=0 and grad P=0. Write P=c product P_j with distinct irreducibles.
For each nonconstant P_j, vectors v with D_v P_j identically zero
form a proper linear subspace of R^3: all three coordinate
derivatives cannot vanish in characteristic zero. At one p in W,
choose a vector transverse to T_p M and outside the finite union
of these subspaces. The transverse vectors form a nonempty open
set, and a finite union of proper linear subspaces cannot cover
an open set. Use orthogonal coordinates (y_1,y_2,t) in that direction.

Each partial_t P_j is nonzero of strictly smaller total degree.
Modulo the prime polynomial P_j,
  partial_t P = c(partial_t P_j) product_(i!=j)P_i
is nonzero. Primality follows from irreducibility in the polynomial
unique factorization domain. Thus gcd(P,partial_t P)=1.

View these polynomials in K[t], K=R(y_1,y_2). Coprimeness persists
upon this localization. More explicitly, every P_j has positive
t-degree by construction and is primitive over R[y_1,y_2];
a common K[t] factor would clear to a common primitive polynomial
factor by Gauss's lemma, a contradiction. Factors depending only
on y cannot be hidden here, since partial_t P_j!=0.

The Euclidean algorithm over K yields bP+c partial_t P=1.
Clear the finitely many denominators to obtain polynomial B,C
and a NONZERO D(y_1,y_2) with
  BP+C partial_t P=D.
No division at a surface point is made in this final identity.
By the smooth inverse function theorem, transversality makes
a smaller patch of W a graph t=g(y) over a nonempty open plane set.
Substitution into the identity makes D vanish on that open set,
which is impossible for a nonzero polynomial. Restrict to a small
rectangle and apply the ordinary one-variable polynomial identity
in each coordinate to verify the last assertion.

It follows that regular points grad P!=0 are relatively dense.
They are also relatively open by continuity. This proves precisely
the density needed on the given arbitrary smooth surface.

## 4. The actual real patch and its local complexification

At a regular real point choose affine orthogonal coordinates
(s,t,z) with partial_z P!=0. The real analytic implicit function
theorem gives a unique analytic graph z=g(s,t) for the local
hypersurface. The given smooth surface coincides with an OPEN
part of that graph: P restricted to M has zero differential,
T_p M=ker dP by equal dimensions, and projection of M onto (s,t)
is a smooth local diffeomorphism. Its graph must be the unique
implicit graph, after shrinking the neighborhood. It is not
merely a thin subset of an algebraic hypersurface.

The holomorphic implicit theorem complexifies g on a small bidisc.
The physical radius at the base point is positive, so the equation
r^2=q has a unique local holomorphic square root agreeing with it,
with r nonzero on a still smaller bidisc. No global square-root
branch or passage through the origin is needed.

On the complex graph, f=r-d.x and A=B/r^N are holomorphic.
The original phase relation holds on a real open rectangle.
To extend it holomorphically, fix real t and use the identity
theorem in s, then fix complex s and use it in t. This proves
the identity on a bidisc. It does not incorrectly use an
arbitrary real set as a uniqueness set in two complex variables.

Suppose a real tangential derivative of f there were nonzero.
Some parameter derivative, say partial_s f, is nonzero. Freeze
t=t_0 at that real value. The polynomial P(s,t_0,z) is nonzero:
its z derivative at the selected point is nonzero. Thus g(s,t_0)
is algebraic over C(s). All affine ambient coordinates are algebraic
over that field; adjoining the radius adds at most a quadratic
extension. Hence both f and -A are algebraic over C(s) and
holomorphic as one-variable germs. This specialization has not
destroyed the algebraic relation, and all denominators remain
nonzero near the selected point.

## 5. Full local exponential/algebraic argument

Let F,G be one-variable holomorphic germs algebraic over C(s),
and suppose G=exp(cF), c!=0. Assume F is nonconstant.
It is transcendental over C: a constant-coefficient polynomial
relation would confine its continuous values to a finite set.
A nonzero polynomial R(s,F)=0 has positive degree in s, since
a relation of degree zero in s is just the excluded one over C.
When R is viewed as a polynomial in the abstract variable s
with coefficients in C(F), it remains nonzero: evaluation of
polynomial coefficients at the nonconstant F is injective.
Thus s is algebraic over C(F).

The field C(s,F) is finite over C(F). Since G is algebraic over
C(s), adjoining G gives another finite extension, so G is
algebraic over C(F). Clearing denominators gives a NONZERO
polynomial Q(w,z) with Q(F,G)=0. Its coefficients really are
polynomials in w, not arbitrary entire functions.

A nonconstant holomorphic representative has a point where its
derivative is nonzero. The holomorphic inverse function theorem
there makes its image contain an open set. The ENTIRE function
  H(w)=Q(w,exp(cw))
therefore vanishes on an open set and hence everywhere.
Write Q=sum_(j=0..J) q_j(w)z^j with q_J nonzero. If J=0,
H is a nonzero polynomial, contradiction. Otherwise put w=T/c,
T positive real, and divide by exp(JT):
  q_J(T/c)=-sum_(j<J)q_j(T/c)exp(-(J-j)T).
The right side tends to zero. The left side cannot tend to zero:
its nonzero leading coefficient is a nonzero constant times a
nonnegative integer power of T. This is a contradiction.

This proves that F must be constant. It uses no algebraic-curve
compactification or global continuation of either germ. In our
application c=-ik!=0, F=f and G=-A. It contradicts the nonzero
parameter derivative in Section 4. Consequently d(f|M)=0 at
every regular point.

## 6. Crossing singular points and multiple components

The ambient f=|x|-d.x is smooth away from the origin. In every
smooth surface chart its first derivatives are continuous.
They vanish on the dense regular-point set from Section 3,
so they vanish everywhere, including the algebraic singular
locus. This is stronger than merely being constant on dense
pieces, which would not be a sufficient continuity argument.

In a connected small coordinate ball, integrate the zero
derivative along straight coordinate segments to see that f
is constant. Hence it is locally constant on M and constant
on each connected component K. Components of a manifold are
open (each point has a connected coordinate neighborhood),
and connected components are always closed. Thus any chosen
nonempty component is itself a smooth boundaryless surface,
closed in compact M and therefore compact. No assumption that
all components have the same constant is used. Even the standard
additional fact that a compact manifold has finitely many
components is unnecessary.

## 7. The exact compact-paraboloid contradiction

Cauchy-Schwarz gives f>=0. If its value on K is zero, equality
forces x=td with t>0. A smooth embedded surface cannot be contained
in that ray, because the differential of its inclusion has rank
two, whereas a map into a line has rank at most one.

If its constant value is c>0, write x=y+zd with y perpendicular
to d. The equation |x|-z=c is equivalent to
  z=(|y|^2-c^2)/(2c).
There is no spurious branch from squaring: the right side gives
z+c=(|y|^2+c^2)/(2c)>0. Thus the whole phase level is a smooth
global graph over R^2.

The tangent plane of K is contained in that of the graph and
has the same dimension. Projection to y is consequently
invertible on each tangent plane. The inverse function theorem
on the boundaryless surface makes the nonempty image pi(K)
open in R^2. Compactness makes it compact and closed. Since
R^2 is connected, a nonempty open-and-closed subset is all of
R^2; but the latter is not compact. This contradiction excludes K.

This conclusion uses no orientation, convexity, topology of
the enclosed regions, or relationship between different
components. It proves the full stated theorem for arbitrary
complex finite multipole coefficients and arbitrary compact
smooth embedded boundaryless M disjoint from the center.

## 8. Scope of the corollary and translation

For a nonempty bounded smooth obstacle with the expansion center
strictly inside it, the boundary is compact, nonempty, smooth
and disjoint from that center. If the displayed u were its total
field, its Dirichlet condition would give exactly the forbidden M.
Connected exterior is not used in this DIRECT boundary theorem.

If one has specified a finite expansion only outside an enclosing
sphere, extending equality with the physical field down to the
boundary requires the usual connected-domain Helmholtz continuation.
That interpretation is distinct from the displayed theorem, which
states the formula for every x!=0. In the original connected-exterior
subclass that additional interpretation has the needed connectivity;
it was not needed for this direct proof.

For a center x_0 set x=x_0+y. The incident field is the nonzero
constant exp(ik d.x_0) times exp(ik d.y); division by that constant
only changes the arbitrary outgoing coefficients. A unit vector d
and k>0 remain unchanged. The theorem therefore has the claimed
translated version.

No assertion here concerns infinite multipole sums, several centers,
a changed incident field, or general equality of full far fields.


```


# Complete accompanying file: S25_PROOF.md

```text
# No finite spherical harmonic far field for a physical plane-wave obstacle

Status: new ROOT AUTHOR CANDIDATE, pending complete fresh verification.
This is a consequence of the full finite-single-center theorem T, whose
complete proof must accompany this one. It is not an inverse uniqueness
theorem and constructs no equal-far-field pair.

## Exact statement

Fix k>0 and d in S2. Let D be a nonempty bounded open subset of R3 with
C-infinity boundary and connected exterior Omega=R3 minus closure(D).
Let u=exp(ik d.x)+u_s be its classical sound-soft scattering solution:
(Delta+k^2)u_s=0 in Omega, u_s is outgoing, and u=0 on all of boundary(D).
The usual smooth-boundary solution is continuous up to boundary(D); this
local boundedness is the only boundary regularity property of u_s used below.

For every choice of expansion origin o in R3, write the far-field convention

    u_s(o+r omega)=exp(ikr)/r (F_o(omega)+O(1/r)),  r -> +infinity.

Then F_o is not a finite linear combination of spherical harmonics. Thus
it has infinitely many nonzero spherical harmonic degrees about every o.
The assertion concerns exact equality, not the quality of finite numerical
approximations. Neither D nor its boundary is required to be connected.

In global coordinates, F_o(omega)=exp(ik omega.o)F_0(omega). Moving o is a
change of far-field phase convention, not a change of the given incident
plane wave. The proof does not compare different physical incident waves.

## 1. Finite far field implies a finite multipole formula in the exterior

Suppose F_o=sum_{l=0}^L sum_m f_lm Y_lm, using an orthonormal spherical
harmonic basis. Put y=x-o, r=|y|, and

    v(x)=sum_{l=0}^L sum_m a_lm h_l^(1)(kr)Y_lm(y/r),
    a_lm=k i^(l+1) f_lm.

The exact finite Hankel formula in theorem T gives

    h_l^(1)(kr)=i^(-l-1) exp(ikr)/(kr)+O(r^(-2))

for fixed l, uniformly in angular variables. Therefore v is outgoing,
solves the Helmholtz equation off o, and has far field F_o. The difference
u_s-v has zero far field outside a sufficiently large sphere centered at o.
For clarity, the needed zero-far-field implication can be obtained directly:
project the smooth Helmholtz solution on each Y_lm on spheres r>R. Each
projection solves the spherical radial ODE; the outgoing condition leaves
only c_lm h_l^(1)(kr). Its far-field coefficient is i^(-l-1)c_lm/k, hence
zero, so c_lm=0 for every l,m. Completeness of spherical harmonics implies
u_s-v=0 on every such sphere, thus throughout r>R. Projection of the
uniform far-field remainder, the radial ODE, and the Sommerfeld condition
is legitimate on each compact sphere. Equivalently this is the usual
Rellich argument for constant-frequency outgoing fields.

Both functions are real analytic solutions on Omega minus {o}. This set
is connected. If o is not in Omega, it is Omega itself. If o is in Omega,
an open connected subset of R3 is polygonally connected; a polygonal path
through o can be modified inside a ball compactly contained in Omega to
avoid its center. A punctured three-dimensional ball is path connected.
This proves connectedness also in that case. Unique continuation for the
constant-coefficient Helmholtz equation now gives

    u_s=v everywhere in Omega minus {o}.                         (C1)

Only the standard analyticity/unique-continuation property of classical
Helmholtz solutions and completeness of spherical harmonics are used here;
no inverse uniqueness theorem, Rayleigh hypothesis at the boundary, or
continuation through the obstacle is assumed.

If all coefficients vanish, (C1) implies u_s=0 in Omega. Continuity up to
the nonempty boundary would give exp(ik d.x)=0 there, impossible. Hence we
may choose L to be the largest degree with at least one nonzero a_lm.

## 2. An exterior or boundary center is impossible

For fixed l the highest inverse-radius power in the exact finite Hankel
formula gives

    lim_{r down to 0} r^(l+1)h_l^(1)(kr)
       = -i (2l-1)!!/k^(l+1),

where (-1)!!=1. Consequently, for our maximal L and any fixed omega,

    lim_{r down to 0} r^(L+1)v(o+r omega)
       = -i (2L-1)!!/k^(L+1) sum_m a_Lm Y_Lm(omega).             (C2)

All lower l terms tend to zero after this scaling; the sum is finite.

If o is in Omega, a whole ball around o lies in Omega, where u_s is bounded.
If o is on boundary(D), smoothness supplies a nonempty open angular cap
A and epsilon>0 such that o+r omega is in Omega for 0<r<epsilon and omega
in A. To see this without a geometry restriction, choose coordinates with
outward normal e3 and write the boundary near o as x3=g(x1,x2), with
g(0)=0 and Dg(0)=0, exterior above the graph. The fixed cap omega3>3/4
lies above g(r omega') for all sufficiently small r; g(r omega')=o(r)
uniformly on that cap. The classical solution is bounded on this local
exterior neighborhood by its continuity up to the smooth boundary.

In either case, (C1) and local boundedness make the left side of (C2) zero
on a nonempty open angular cap. The degree-L spherical harmonic on the
right must vanish identically: it is the restriction of a homogeneous
harmonic polynomial, and vanishing on the cap implies vanishing on an
open cone in R3. A polynomial vanishing on an open set is the zero
polynomial. Linear independence of the degree-L basis then gives all
a_Lm=0, contradicting the choice of L. This includes L=0. Thus o cannot
be in Omega or on boundary(D).

## 3. An interior center contradicts the complete closed-surface theorem

The only remaining case is o in D. The full boundary M=boundary(D) is a
nonempty compact smooth embedded two-dimensional manifold without boundary
and is disjoint from o. Formula (C1) extends to every point of M by
continuity of both sides there. The exact field

    exp(ik d.x)+v(x)

therefore vanishes on all of M. Translate x=o+y and divide this equality
by the nonzero constant exp(ik d.o). The incident term becomes exactly
exp(ik d.y), and the scattered part is still a finite single-center
outgoing multipole sum with arbitrary complex coefficients. Theorem T,
with its complete algebraic-amplitude, dense-regular-patch, exponential-
germ and compact-phase-level proof, excludes such M. This contradiction
finishes the corollary.

## Scope and source checks

The Hankel coefficients and signs were checked against the primary NIST
identities [DLMF 10.49.1](https://dlmf.nist.gov/10.49.E1),
[10.49.6](https://dlmf.nist.gov/10.49.E6), and the corresponding
[small-radius and large-radius limits](https://dlmf.nist.gov/10.52).
The finite formula itself is also proved by recurrence in the independent
complete audit of T, which is to be supplied with the fresh candidate.
The decay/singularity consequences above follow directly from that finite
formula, so no asymptotic statement uniform in unbounded l is used.

The classical boundary continuity and Helmholtz analytic continuation are
standard forward PDE properties, explicitly named dependencies. They are
not consequences of finite diagnostics or author agreement. A fresh review
must check their applicability under the stated C-infinity admissibility.
An infinite multipole sum can invalidate the algebraic-amplitude and
highest-finite-degree steps; this proof makes no assertion about that case.
The original full-class single-far-field uniqueness problem remains
UNRESOLVED. No computation or formalization is claimed for this corollary.

```


# Complete accompanying file: S01_ADVERSE_CHECKS.md

```text
# Adverse checks and exact limits

Status: author checks of the complete argument, not a fresh verifier verdict.

1. **Could the modulus equation be identically zero?** In a general algebraic
   amplitude it could be: (x_1-i)/(x_1+i) has unit modulus at real points.
   Here the exact finite Hankel expression gives uniform A=O(1/r), so
   A A#-1 is nonzero on the physical positive-radius sheet. The field norm
   is nonzero because q=x_1^2+x_2^2+x_3^2 is nonsquare. This explicitly checks
   both issues before any algebraic zero-set assertion is used.

2. **Could all of the boundary lie in the singular locus?** A repeated-factor
   polynomial such as x_3^2 would make that false argument possible. The proof
   first takes the square-free part. Lemma 1 then proves by Euclidean
   elimination that no relatively open surface patch can be singular. It
   applies to an arbitrary smooth embedded surface, without assuming it is
   semialgebraic. There is no appeal to an unproved dimension bound.

3. **Could polynomial factors independent of the graph direction spoil the
   elimination?** The direction is chosen transverse to the given surface
   and outside the finitely many linear spaces D_v P_j=0. This ensures
   gcd(P,D_v P)=1 before passage to R(y_1,y_2)[t]. The cleared-denominator
   polynomial D in (7) is nonzero; no leading coefficient is divided by on
   the surface, since the final identity is polynomial everywhere.

4. **Could an algebraic implicit graph contain only a thin part of the smooth
   boundary?** At grad P!=0 the surface tangent plane equals ker dP and its
   projection to graph coordinates is a local diffeomorphism. Uniqueness of
   the implicit solution gives an entire open graph patch. This is why the
   two real parameters form a valid uniqueness set for complexification.

5. **Does exponentiating a multivalued algebraic function require an unsafe
   global branch?** No. Lemma 2 eliminates the parameter algebraically from
   two single-valued local germs. The resulting entire function
   Q(w,exp(cw)) is globally single valued without continuing either germ.
   Its highest exponential term gives the contradiction along w=T/c. A
   compact-curve pole proof was explored but is not required by the final
   proof; no imported curve-normalization theorem remains a premise.

6. **Could restriction to a parameter line destroy the algebraic equation?**
   The specialized implicit polynomial P(s,t_0,z) is nonzero because its
   z derivative at the selected point is nonzero. The line is chosen in a
   parameter direction where the derivative of the phase is nonzero. The
   radius is a nonzero local root of its quadratic, so all rational formulas
   remain legitimate on that germ. One such line suffices to contradict a
   nonzero tangential phase differential.

7. **Can constants jump through singular strata?** Merely saying 'constant on
   dense pieces' would be inadequate for an arbitrary continuous function.
   Instead the proof has a continuous tangential differential that vanishes
   on a dense set, and hence vanishes everywhere. This establishes local
   constancy and constancy on each smooth connected component. No finite
   stratification or matching between different components is needed.

8. **Can a compact surface wrap inside a paraboloid with a singular
   projection?** The whole positive phase level is the explicit graph (10).
   A two-dimensional embedded surface inside it has the same tangent space,
   so the transverse-plane projection is locally invertible everywhere.
   Its image would be both open and compact in R^2, which is impossible.
   The zero phase level is separately excluded as a one-dimensional ray.

9. **Compact zero sets of smaller dimension are possible.** For L=0 absorb
   Y_00 into a coefficient a. Fix R>0 and -R<z_0<R, take d=e_3 and

       a=-i kR exp(ik(z_0-R)).

   Since h_0^(1)(kr)=-i exp(ikr)/(kr), the field exp(ikz)+a h_0^(1)(kr)
   vanishes on the circle r=R,z=z_0. This is an exact one-dimensional zero
   set and does not contradict the surface theorem. It also checks the
   sign in the boundary phase identity.

10. **Changing the incident field destroys the conclusion.** For an incident
    regular spherical wave j_0(kr), choose any R>0 and

        a=-j_0(kR)/h_0^(1)(kR).

    The denominator is nonzero for positive kR by its explicit formula.
    Then j_0(kr)+a h_0^(1)(kr) vanishes on the sphere r=R. Thus the
    coefficient-one *plane wave* is a genuine hypothesis. This changed
    incident field is not a physical counterexample to the user's problem.

11. **Zero coefficients, large L, and arbitrary complex phases.** If all
    coefficients are zero the plane wave is nowhere zero, so the theorem is
    immediate and also consistent with the modulus-polynomial construction.
    The proof has no bound on finite L or coefficient size and never assumes
    coefficients are real. It has no uniform assertion in a limit L->infinity.

12. **No claimed full-problem implication.** A general outgoing scattering
    field has an infinite expansion outside an enclosing sphere; the finite
    algebraic-amplitude argument is unavailable for it. Multi-center sums
    also have distinct radial exponential phases and are not covered. No
    uniqueness theorem for the original complete obstacle class and no
    physical same-far-field pair is asserted here. This is a rigorously
    specified exclusion of a finite single-center counterexample ansatz.

No numerical test was needed or run. All checks above are exact arguments.
There is no known gap in this author proof after these attacks, but it still
requires complete independent fresh review before the root may accept it.

```


# Complete accompanying file: S12_ADVERSE_REPORT.md

```text
# Independent attacks and outcome

This report records exact proof checks, not a verifier verdict.

1. Arbitrary complex coefficients survive conjugation. The operation #
conjugates polynomial COEFFICIENTS while leaving the real variables
unchanged. BB# is fixed by #, hence has real coefficients. Neither
individual harmonics nor outgoing coefficients are assumed real.

2. An identically unit-modulus rational amplitude is a genuine risk
in a more general argument. For example (x_1-i)/(x_1+i) has modulus
one on real x_1. Here the finite outgoing amplitude decays uniformly
as 1/r, so the modulus polynomial cannot vanish identically on the
physical sheet. This is a necessary step of the proposed proof,
not an automatic property of arbitrary algebraic amplitudes.

3. The negative-radius sheet cannot make the eliminated polynomial
zero. The nonzero element U+rV is in a quadratic field because
q=x_1^2+x_2^2+x_3^2 is nonsquare over R(x). Its norm U^2-qV^2 is
nonzero. Evaluating only r>0 before this argument would not by
itself establish that fact; the proof supplies both parts.

4. Square-free reduction is indispensable. P=z^2 contains a whole
regular plane in its apparent gradient-zero locus. The proof uses
the square-free part, then a generic transverse direction and a
polynomial Bezout identity. The argument applies to a smooth
surface not known to be semialgebraic. I found no hidden appeal
to a singular-dimension theorem.

5. Coefficient-field localization is legitimate. Every irreducible
factor has positive t-degree after the generic direction is chosen.
It remains primitive, and a common rational-function-field factor
would clear to a common real polynomial factor. The final identity
has a nonzero polynomial right side and makes no division on M.

6. The regular patch is genuinely open in the implicit graph.
Equal tangent dimensions plus the local inverse function theorem
prove this. A thin real subset would not suffice for the later
two-variable holomorphic identity, but it is not what is used.

7. Specializing t=t_0 preserves a nonzero algebraic equation.
The nonzero z derivative prevents the specialized polynomial
from becoming identically zero. The radius stays a nonzero local
square root. No global algebraic curve or global square-root
branch is assumed.

8. Exponential/algebraic transcendence is fully local at the input.
Eliminating the parameter yields a nonzero polynomial Q(F,G),
then the entire function Q(w,exp(cw)). Its largest exponential
coefficient contradicts the identity along w=T/c. This does not
continue the original algebraic germs through singularities.

9. Constants cannot jump through the singular set because the
continuous DIFFERENTIAL vanishes on a dense set and hence
everywhere. Local constancy follows after that step. Merely
saying 'constant on dense pieces' would be insufficient.

10. Multiple components are handled separately. Each connected
component of an embedded manifold is open, closed, a smooth
boundaryless manifold and compact here. It can have its own
constant phase. A single component already contradicts the
paraboloid projection argument.

11. The paraboloid projection has no fold. The containing phase
level is a global graph. The embedded two-dimensional surface
has the same tangent plane, so the projection derivative is
invertible. Its image is open AND compact, which is impossible.
The zero phase level is a ray and is separately excluded.

12. Compact curves do occur. With d=e_3, r=R, z=z_0 and
a=-i kR exp(ik(z_0-R)), the monopole value a h_0^(1)(kR)
equals -exp(ikz_0), since (-i)^2=-1. Thus the source's circle
example is exact. It is one-dimensional and does not weaken
the surface argument.

13. Changing the incident wave is outside the theorem. With regular
spherical incident j_0 and coefficient -j_0(kR)/h_0^(1)(kR),
the sphere r=R is a nodal surface. The plane-wave hypothesis
is therefore substantive. The given theorem does not silently
permit that substitution.

14. The finite external-series interpretation needs care. The
theorem directly defines u on all x!=0; its boundary consequence
is immediate. If only a far-out expansion were known, equality
near a physical boundary would additionally use connected-domain
continuation. This is an interpretation qualification, not a
gap in the stated all-x formula or the original connected-exterior
application.

Outcome: no counterexample or precise mathematical gap was found
in this bounded independent reconstruction. No numerical experiment
was needed. No AUTHOR conclusion from the source was used as a
premise. The scope remains exactly the finite single-center ansatz,
not the original full inverse-obstacle problem.


```


# Complete accompanying file: S03_INITIAL_ASSESSMENT.md

```text
# Initial independent assessment, before source retrieval

AUTHOR exploration only. Original physical uniqueness/counterexample Goal remains
UNRESOLVED. This bounded task concerns finite outgoing multipoles at one center.

I expect an impossibility theorem for every finite L: a coefficient-one plane
wave plus finitely many outgoing single-center spherical multipoles cannot
vanish on a nonempty compact smooth embedded boundary enclosing that center.
This would exclude an ansatz, not prove original uniqueness or rule out infinite
multipole fields. Coefficients may be arbitrary complex constants; no symmetry,
convexity or connected-boundary assumption should be used.

The modulus equation should give a nonzero real polynomial P(x)=0 after clearing
the algebraic radius. It is nontrivial because the outgoing finite sum's
amplitude decays on real rays. Square-free reduction and a local smooth patch
should then supply an algebraic surface germ. The crucial gap to close is that
an arbitrary C-infinity boundary might meet or lie in the singular locus; this
must not be dismissed just by using a formal implicit-function theorem.

On any algebraic patch, the phase f=r-d dot x is algebraic and exp(-ik f) is
algebraic. A nonconstant meromorphic function on a compact algebraic curve has
a pole; its exponential has an essential singularity, so cannot be meromorphic.
One must justify complexification and the availability of a curve on which f
is nonconstant. If this works, f is locally constant on a dense set of boundary
patches; continuity of its tangential derivative would make it constant on
each connected boundary component, with no need to assume that components
are connected to each other. Finally a compact two-dimensional component
cannot sit in a level paraboloid of r-d dot x; the zero level is merely a ray.

Possible shortcuts to investigate: use an algebraic curve cut through a generic
boundary point instead of global analytic continuation, and use d(f|boundary)
continuity to bypass finite-stratification constant matching. Needed precise
inputs are only the exact finite spherical-Hankel formula, an elementary
dimension argument for square-free polynomial singular sets, and algebraic
curve normalization/compactification (or a self-contained algebraic-function
continuation substitute).

No literature is yet accepted as a premise. No native/model/verifier, code
experiment, Git/publication, B or Goal action has been invoked for this task.

```


# Complete accompanying file: S10_SOURCES.md

```text
# Primary sources and source scope

INITIAL_ASSESSMENT.md was actually written before the first public source
retrieval for this bounded task. The final proof uses the exact finite
Hankel formula and an independently written elementary elimination argument.
No third-party full text is copied into this packet.

1. NIST Digital Library of Mathematical Functions, 10.49.1 and 10.49.6:
   https://dlmf.nist.gov/10.49.E1
   https://dlmf.nist.gov/10.49.E6
   Also actually read https://dlmf.nist.gov/10.49.
   These give the terminating factorial coefficients and the exact outgoing
   spherical-Hankel expansion. Both are used in PROOF.md (1)-(3). The text's
   exactness note was checked; an asymptotic approximation is not substituted.

2. The Stacks Project, Theorem 53.2.6, tag 0BY1, and Section 53.2:
   https://stacks.math.columbia.edu/tag/0BY1
   https://stacks.math.columbia.edu/tag/0BXX
   These were actually retrieved for the initial alternative compact-curve
   argument. They identify one-variable algebraic function fields with
   nonsingular projective curve models. This background is NOT used in the
   final proof, which replaces it with Lemma 2's polynomial-exponential
   elimination and highest-exponential-term contradiction.

3. The Stacks Project, Example 9.26.8, tag 09IB:
   https://stacks.math.columbia.edu/tag/09IB
   Actually opened as a reference for the relation to compact Riemann
   surfaces. Also NOT a premise of the final proof.

Search discovery also exposed de Jong's algebraic-curves course notes and
secondary discussions. No claim or proof in this packet relies on the
secondary results, and the course notes were not needed after the elementary
replacement. These retrievals do not establish priority or novelty of
Statement T; no claim that the exclusion theorem is new in the literature
is made.

Standard background used with its full hypotheses: factorization and Gauss's
lemma for polynomial rings over a field, the Euclidean algorithm for a
univariate polynomial ring over a field, real/complex implicit and inverse
function theorems at a nonzero derivative, and the one-variable holomorphic
identity theorem on a connected domain. All specialized algebraic and
geometric implications required here are proved in PROOF.md. No saved prior
PASS, B narrative, or unverified mathematical output is a premise.

```


# Complete accompanying file: S08_RUN_RECORD.md

```text
# Bounded task execution and resume

AUTHOR_PROOF_CANDIDATE. No fresh verdict has been requested or received.
The exact result is Statement T's exclusion of finite single-center outgoing
multipoles. The original full obstacle uniqueness/counterexample Goal is
UNRESOLVED. Next useful step is independent complete review of this packet;
the parent owns any submission and acceptance decision.

The actual local rh-workflow skill was read in this continuing relay context.
The child saved INITIAL_ASSESSMENT.md before its first primary web retrieval.
The actual readback f6587f confirms that initial assessment. The primary
sources and their exact uses are in SOURCES.md. The first method considered
compact algebraic curves; the final proof uses elementary algebraic
elimination plus exponential dominance, so compactification is no premise.

The completed proof, statement and all twelve adverse checks were actually
read back in full in 464a4a, exit 0. The exact canonical original problem was
then read in 0dcb00, exit 0, and is bound here as ORIGINAL_PROBLEM.md; it is
context and a scope check, not a claim that this subclass solves that problem.
There was no numerical experiment, nested/native model, helper, verifier,
formalization, reset redemption, Goal mutation, Git action, or external write.
Public first-party read-only source retrieval was the only network activity.

All mathematical files in this packet are new private author work. No prior
lane result, saved PASS, B assessment or active native output is used as a
mathematical premise. Root's simultaneous M102 and native work is independent
of this derivation. This packet contains no B17 or actual-Psi1 attack and
should not be described as one.

seal.py performs only source copying, checksumming and whole-byte readback.
Its terminal readback is mechanical evidence, never a mathematical PASS.

```


# Complete accompanying file: S15_PRELIMINARY.md

```text
# Initial independent assessment

Read only the sealed finite-multipole STATEMENT.md (e7da7e),
PROOF.md (f7e070), and ADVERSE_CHECKS.md (ef95d1).
No author's verdict, prior workflow verdict, or historical proof
is a premise of this independent audit.

The candidate theorem concerns a finite single-center outgoing multipole
field plus one coefficient-one plane wave. It is not the global
single-far-field uniqueness problem.

Initial attacks find the proposed chain plausible but require explicit
checks of: nonzero elimination after the negative-radius sheet; density
on an arbitrary smooth, potentially nonalgebraic surface; algebraicity
after specializing an implicit graph; local exponential/algebraic
transcendence; continuous differential propagation through singular
points; and compactness of one possibly disconnected boundary component.
Arbitrary complex coefficients must remain arbitrary throughout.

I will reconstruct the finite Hankel identity from its base functions and
recurrence, so no external DLMF page or unexamined global algebraic-curve
theorem is needed as a premise. No numerical experiment is needed for
these exact algebraic/topological steps.


```


# Complete accompanying file: S18_SCOPE.md

```text
# Scope and source provenance

Private independent AUTHOR audit of the sealed finite single-center
multipole theorem. Only its three requested files were read:
STATEMENT.md, PROOF.md, ADVERSE_CHECKS.md. Their complete actual bytes
are snapshotted and hashed in SOURCE_RECEIPT.json.

The proof reconstruction independently derives the finite Hankel formula
from the standard elementary base functions and three-term recurrence.
No DLMF page, algebraic-curve compactification theorem, prior acceptance,
model output, or unrelated research source was imported as a premise.

PROOF_CHECKS.md supplies the complete independent argument.
ADVERSE_REPORT.md records the tested alternatives and exact limits.
There was no arithmetic/numerical experiment, no native or model/API
call, no helper, verifier, POST, public change, Git or goal operation.
Mechanical filesystem readback and hashing are not mathematical
verification by an external verifier.

No native/source/public file was modified. This is not a global
far-field uniqueness statement and is not a fresh-verifier PASS.


```


# Complete accompanying file: S05_ORIGINAL_PROBLEM.md

```text
# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.

```


# Complete accompanying file: S02_CHECKSUMS.sha256

```text
3a1d192a637b43b3a06d87baa0d3c58851f5d36db07a89b4bca96c61002b8ade  ADVERSE_CHECKS.md
c531f0134e062574c689666759e7ad77895d9eade2a8a9e576523a8bc4bacfcc  INITIAL_ASSESSMENT.md
9850c2d58ff8a5a67f5757259532fd4df0f35ab3982d3b691b955c4c26bcc847  MANIFEST.json
a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3  ORIGINAL_PROBLEM.md
b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0  PROOF.md
93f12c6bbd9f9301f83ff5ea13fb735e54d5be53a705ae533baee75262973c34  RUN_RECORD.md
b7d17a760cdf7d8f37c1119f6b6c47b34faea3403be32b9668f7292375ac2b00  SOURCES.md
d5c9b39c2fcdffbc65619e002f56dc860e92a33831f3f94513296d59bff1be24  STATEMENT.md
7b67bcdb2a2d73a3569edc9aa407cc57510e7a165d822e9916b8d54de32263b5  seal.py

```


# Complete accompanying file: S04_MANIFEST.json

```text
{
  "format": "FINITE_SINGLE_CENTER_MULTIPOLE_AUTHOR_CANDIDATE_V1",
  "created_utc": "2026-09-10T20:18:35.197856+00:00",
  "mathematical_status": "AUTHOR_PROOF_CANDIDATE_NOT_FRESH_VERIFIED",
  "original_goal": "UNRESOLVED",
  "original_problem_source": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\continuation_016\\inputs\\ORIGINAL_PROBLEM.md",
  "original_problem_exact_binding": {
    "bytes": 3562,
    "sha256": "a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3"
  },
  "code_experiments": false,
  "native_or_verifier_calls": false,
  "files": [
    {
      "path": "ADVERSE_CHECKS.md",
      "bytes": 5709,
      "sha256": "3a1d192a637b43b3a06d87baa0d3c58851f5d36db07a89b4bca96c61002b8ade"
    },
    {
      "path": "INITIAL_ASSESSMENT.md",
      "bytes": 2472,
      "sha256": "c531f0134e062574c689666759e7ad77895d9eade2a8a9e576523a8bc4bacfcc"
    },
    {
      "path": "ORIGINAL_PROBLEM.md",
      "bytes": 3562,
      "sha256": "a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3"
    },
    {
      "path": "PROOF.md",
      "bytes": 13756,
      "sha256": "b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0"
    },
    {
      "path": "RUN_RECORD.md",
      "bytes": 1867,
      "sha256": "93f12c6bbd9f9301f83ff5ea13fb735e54d5be53a705ae533baee75262973c34"
    },
    {
      "path": "seal.py",
      "bytes": 2165,
      "sha256": "7b67bcdb2a2d73a3569edc9aa407cc57510e7a165d822e9916b8d54de32263b5"
    },
    {
      "path": "SOURCES.md",
      "bytes": 2350,
      "sha256": "b7d17a760cdf7d8f37c1119f6b6c47b34faea3403be32b9668f7292375ac2b00"
    },
    {
      "path": "STATEMENT.md",
      "bytes": 2398,
      "sha256": "d5c9b39c2fcdffbc65619e002f56dc860e92a33831f3f94513296d59bff1be24"
    }
  ]
}

```


# Complete accompanying file: S07_READBACK.json

```text
{
  "utc": "2026-09-10T20:18:35.204353+00:00",
  "mechanical_status": "ALL_LISTED_WHOLE_BYTES_READ_BACK",
  "mathematical_verdict": null,
  "checksummed_files": 9,
  "files": [
    {
      "path": "ADVERSE_CHECKS.md",
      "bytes": 5709,
      "sha256": "3a1d192a637b43b3a06d87baa0d3c58851f5d36db07a89b4bca96c61002b8ade"
    },
    {
      "path": "INITIAL_ASSESSMENT.md",
      "bytes": 2472,
      "sha256": "c531f0134e062574c689666759e7ad77895d9eade2a8a9e576523a8bc4bacfcc"
    },
    {
      "path": "ORIGINAL_PROBLEM.md",
      "bytes": 3562,
      "sha256": "a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3"
    },
    {
      "path": "PROOF.md",
      "bytes": 13756,
      "sha256": "b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0"
    },
    {
      "path": "RUN_RECORD.md",
      "bytes": 1867,
      "sha256": "93f12c6bbd9f9301f83ff5ea13fb735e54d5be53a705ae533baee75262973c34"
    },
    {
      "path": "seal.py",
      "bytes": 2165,
      "sha256": "7b67bcdb2a2d73a3569edc9aa407cc57510e7a165d822e9916b8d54de32263b5"
    },
    {
      "path": "SOURCES.md",
      "bytes": 2350,
      "sha256": "b7d17a760cdf7d8f37c1119f6b6c47b34faea3403be32b9668f7292375ac2b00"
    },
    {
      "path": "STATEMENT.md",
      "bytes": 2398,
      "sha256": "d5c9b39c2fcdffbc65619e002f56dc860e92a33831f3f94513296d59bff1be24"
    },
    {
      "path": "MANIFEST.json",
      "bytes": 1814,
      "sha256": "9850c2d58ff8a5a67f5757259532fd4df0f35ab3982d3b691b955c4c26bcc847"
    }
  ],
  "checksums_sha256": "592cae12f3cf5d67aaf642ba318e6fc36e6ab894b7be24c39cbd31a82c31f937",
  "original_problem_exact_match": true
}

```


# Complete accompanying file: S09_seal.py

```python
from pathlib import Path
import datetime, hashlib, json

R = Path(__file__).resolve().parent
B = R.parent.parent
source = B / 'continuation_016/inputs/ORIGINAL_PROBLEM.md'
target = R / 'ORIGINAL_PROBLEM.md'
H = lambda b: hashlib.sha256(b).hexdigest()
I = lambda b: {'bytes': len(b), 'sha256': H(b)}
J = lambda v: (json.dumps(v, ensure_ascii=False, indent=2) + '\n').encode('utf8')

assert not target.exists()
original = source.read_bytes()
with target.open('xb') as f:
    f.write(original)
assert target.read_bytes() == source.read_bytes() == original
files = []
for p in sorted(R.iterdir()):
    if p.is_file():
        b = p.read_bytes()
        b.decode('utf8')
        assert len(b) < 480000 and b'\0' not in b
        files.append({'path': p.name, **I(b)})
manifest = {
    'format': 'FINITE_SINGLE_CENTER_MULTIPOLE_AUTHOR_CANDIDATE_V1',
    'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'mathematical_status': 'AUTHOR_PROOF_CANDIDATE_NOT_FRESH_VERIFIED',
    'original_goal': 'UNRESOLVED',
    'original_problem_source': str(source),
    'original_problem_exact_binding': I(original),
    'code_experiments': False,
    'native_or_verifier_calls': False,
    'files': files,
}
with (R / 'MANIFEST.json').open('xb') as f:
    f.write(J(manifest))
checkfiles = files + [{'path': 'MANIFEST.json', **I((R / 'MANIFEST.json').read_bytes())}]
checks = ''.join(x['sha256'] + '  ' + x['path'] + '\n' for x in sorted(checkfiles, key=lambda x: x['path'])).encode()
with (R / 'CHECKSUMS.sha256').open('xb') as f:
    f.write(checks)
for x in checkfiles:
    assert I((R / x['path']).read_bytes()) == {k: x[k] for k in ('bytes', 'sha256')}
assert target.read_bytes() == source.read_bytes()
readback = {
    'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'mechanical_status': 'ALL_LISTED_WHOLE_BYTES_READ_BACK',
    'mathematical_verdict': None,
    'checksummed_files': len(checkfiles),
    'files': checkfiles,
    'checksums_sha256': H(checks),
    'original_problem_exact_match': True,
}
with (R / 'READBACK.json').open('xb') as f:
    f.write(J(readback))
print(json.dumps(readback, ensure_ascii=False, indent=2))

```


# Complete accompanying file: S11_STATEMENT.md

```text
# Finite single-center outgoing multipoles cannot support a closed sound-soft boundary

Status: AUTHOR_PROOF_CANDIDATE, not independently fresh verified. This excludes
one exact ansatz. It does not settle the original single-far-field uniqueness
problem, and does not exclude an infinite outgoing multipole expansion.

## Statement T

Fix k>0, d in S^2, an integer L>=0, and arbitrary complex constants a_lm. Let
Y_lm be any standard basis of spherical harmonics of degree l, and put, for
x in R^3 minus {0}, r=|x|,

    u(x) = exp(ik d.x)
           + sum_{l=0}^L sum_{m=-l}^l a_lm h_l^(1)(kr) Y_lm(x/r).

There is no nonempty compact C-infinity embedded two-dimensional manifold M
without boundary in R^3 minus {0} such that u|M=0. M need not be connected.

In particular, this u cannot be the total field of any nonempty bounded
sound-soft obstacle with C-infinity boundary and with the expansion center
strictly inside the obstacle. The conclusion applies to the original
admissible subclass with connected exterior without needing that condition,
or connectedness of the obstacle or its boundary, convexity, symmetry,
nesting, or a size restriction.

The same conclusion holds with any fixed center x0: after translation the
incident wave has the nonzero scalar factor exp(ik d.x0); dividing the whole
field by that factor restores exactly the coefficient-one incident wave and
only changes the arbitrary multipole coefficients.

## Dependencies and scope

The finite spherical-Hankel formula is DLMF 10.49.1 and 10.49.6. The spherical
harmonic convention is the restriction of homogeneous harmonic polynomials.
The argument otherwise proves its needed elementary algebraic lemmas below,
using polynomial factorization over R, the Euclidean algorithm over a rational
function field, analytic implicit/inverse function theorems, and the
one-variable holomorphic identity theorem. In particular no algebraic-curve
compactification theorem or assertion about a singular locus's dimension is
an unproved dependency.

PROOF.md gives the complete proof. ADVERSE_CHECKS.md records the singular-set,
complexification, constant-propagation, and topology attacks and the precise
limits of the result. SOURCES.md records the primary retrieval and the unused
initial compact-curve approach. No code experiment, native/model call, fresh
verifier, formalization, Git, or external publication was performed.

```


# Complete accompanying file: S13_CHECKSUMS.sha256

```text
215088f376e4ff5d8d6453064150abe122d0155c2b0aafdb29566f40a5f0f345  ADVERSE_REPORT.md
ca6fb3f430af3c17ef8ddfda7c4910c436bc9adbb88185929cb56d01a4756c5a  PRELIMINARY.md
24d7164606cf6bee99103023d16d8d9bd755eb3b40cffc5d91681234bc49079d  PROOF_CHECKS.md
ff061e3ed95a2d801f3bcf2447602d01f65232ee4d71803a17c95a84c899d775  READBACK.json
afe413f0beb87b38840e4adda95b7750cf66330ba2eb065983aa54835ff6c12b  SCOPE.md
c424d6fe0d767ef975542ff412050fa147a8bb77d2378a65db7b10ff68349065  seal.py
1088ece53cbc6ad18469322a5dbf14e9f6243b33e11a930820e86a1599607ae6  SOURCE_RECEIPT.json
3a1d192a637b43b3a06d87baa0d3c58851f5d36db07a89b4bca96c61002b8ade  sources/ADVERSE_CHECKS.md
b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0  sources/PROOF.md
d5c9b39c2fcdffbc65619e002f56dc860e92a33831f3f94513296d59bff1be24  sources/STATEMENT.md
fec7bc231b429b34eae51acec6379225bd9df1dd71f1322acfd99fa12afc5760  MANIFEST.json

```


# Complete accompanying file: S14_MANIFEST.json

```text
{
  "scope": "Independent private AUTHOR mathematical audit of finite single-center multipole theorem",
  "files": [
    {
      "relative_path": "ADVERSE_REPORT.md",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\ADVERSE_REPORT.md",
      "bytes": 4687,
      "sha256": "215088f376e4ff5d8d6453064150abe122d0155c2b0aafdb29566f40a5f0f345"
    },
    {
      "relative_path": "PRELIMINARY.md",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\PRELIMINARY.md",
      "bytes": 1174,
      "sha256": "ca6fb3f430af3c17ef8ddfda7c4910c436bc9adbb88185929cb56d01a4756c5a"
    },
    {
      "relative_path": "PROOF_CHECKS.md",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\PROOF_CHECKS.md",
      "bytes": 14177,
      "sha256": "24d7164606cf6bee99103023d16d8d9bd755eb3b40cffc5d91681234bc49079d"
    },
    {
      "relative_path": "READBACK.json",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\READBACK.json",
      "bytes": 1852,
      "sha256": "ff061e3ed95a2d801f3bcf2447602d01f65232ee4d71803a17c95a84c899d775"
    },
    {
      "relative_path": "SCOPE.md",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\SCOPE.md",
      "bytes": 1073,
      "sha256": "afe413f0beb87b38840e4adda95b7750cf66330ba2eb065983aa54835ff6c12b"
    },
    {
      "relative_path": "seal.py",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\seal.py",
      "bytes": 3978,
      "sha256": "c424d6fe0d767ef975542ff412050fa147a8bb77d2378a65db7b10ff68349065"
    },
    {
      "relative_path": "SOURCE_RECEIPT.json",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\SOURCE_RECEIPT.json",
      "bytes": 2385,
      "sha256": "1088ece53cbc6ad18469322a5dbf14e9f6243b33e11a930820e86a1599607ae6"
    },
    {
      "relative_path": "sources/ADVERSE_CHECKS.md",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\sources\\ADVERSE_CHECKS.md",
      "bytes": 5709,
      "sha256": "3a1d192a637b43b3a06d87baa0d3c58851f5d36db07a89b4bca96c61002b8ade"
    },
    {
      "relative_path": "sources/PROOF.md",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\sources\\PROOF.md",
      "bytes": 13756,
      "sha256": "b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0"
    },
    {
      "relative_path": "sources/STATEMENT.md",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\sources\\STATEMENT.md",
      "bytes": 2398,
      "sha256": "d5c9b39c2fcdffbc65619e002f56dc860e92a33831f3f94513296d59bff1be24"
    }
  ]
}

```


# Complete accompanying file: S17_READBACK.json

```text
{
  "status": "PRIVATE_AUTHOR_CROSSCHECK_READBACK_PASS",
  "at_utc": "2026-09-10T20:29:13.048916+00:00",
  "math_files": [
    {
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\PRELIMINARY.md",
      "bytes": 1174,
      "sha256": "ca6fb3f430af3c17ef8ddfda7c4910c436bc9adbb88185929cb56d01a4756c5a"
    },
    {
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\PROOF_CHECKS.md",
      "bytes": 14177,
      "sha256": "24d7164606cf6bee99103023d16d8d9bd755eb3b40cffc5d91681234bc49079d"
    },
    {
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\ADVERSE_REPORT.md",
      "bytes": 4687,
      "sha256": "215088f376e4ff5d8d6453064150abe122d0155c2b0aafdb29566f40a5f0f345"
    },
    {
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\SCOPE.md",
      "bytes": 1073,
      "sha256": "afe413f0beb87b38840e4adda95b7750cf66330ba2eb065983aa54835ff6c12b"
    }
  ],
  "complete_source_count": 3,
  "source_snapshots_byte_equal": true,
  "numerical_experiments": 0,
  "native_model_verifier_calls": 0,
  "mathematical_counterexample_or_gap_found": false,
  "scope_qualification": "Far-out-only expansions require continuation to the boundary; the stated all-x formula needs no such extra step.",
  "author_verdict_used_as_premise": false,
  "fresh_verifier_PASS_claim": false,
  "original_global_uniqueness_claim": false,
  "mechanical_sealing_code_ast_parsed": true,
  "failures_or_revisions_in_this_lane": []
}

```


# Complete accompanying file: S19_SEAL.json

```text
{
  "status": "PRIVATE_AUTHOR_CROSSCHECK_SEALED",
  "manifest_sha256": "fec7bc231b429b34eae51acec6379225bd9df1dd71f1322acfd99fa12afc5760",
  "checksums_sha256": "6e0e97c18fa18d5561a4ccb655cd85837a0e3b6379958267df4a8c3f29c50f7a",
  "readback_sha256": "ff061e3ed95a2d801f3bcf2447602d01f65232ee4d71803a17c95a84c899d775",
  "source_receipt_sha256": "1088ece53cbc6ad18469322a5dbf14e9f6243b33e11a930820e86a1599607ae6",
  "manifest_file_count": 10,
  "fresh_verification": false
}

```


# Complete accompanying file: S20_seal.py

```python
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,ast

D=Path(__file__).resolve().parent
S=D.parent/"c016_finite_multipole_attack_001"
def sha(b): return hashlib.sha256(b).hexdigest()
def rec(p):
    b=p.read_bytes()
    return {"path":str(p),"bytes":len(b),"sha256":sha(b)}
def newjson(name,x):
    p=D/name
    assert not p.exists(),"Refusing overwrite: "+str(p)
    p.write_bytes(json.dumps(x,ensure_ascii=False,indent=2).encode()+b"\n")

snap=D/"sources"
snap.mkdir(exist_ok=False)
rows=[]
reads={"STATEMENT.md":"e7da7e","PROOF.md":"f7e070","ADVERSE_CHECKS.md":"ef95d1"}
for name,receipt in reads.items():
    p=S/name; raw=p.read_bytes()
    assert raw.decode("utf-8").encode("utf-8")==raw
    dest=snap/name;dest.write_bytes(raw)
    assert dest.read_bytes()==p.read_bytes()
    rows.append({"name":name,**rec(p),"snapshot":str(dest),"complete_read_receipt":receipt})
newjson("SOURCE_RECEIPT.json",{
    "status":"THREE_REQUESTED_SOURCES_BYTE_BOUND",
    "at_utc":datetime.now(timezone.utc).isoformat(),
    "source_root":str(S),"sources":rows,
    "read_scope":"Exactly the three requested complete files; no previous verdict or other research file read as premise.",
    "additional_math_sources_read":[],
    "external_page_or_API_calls":False,
    "source_edits":False,
    "mathematical_basics":"Polynomial UFD/Gauss lemma, smooth/analytic implicit and inverse function theorems, one-variable holomorphic identity theorem; finite Hankel expression reconstructed from elementary bases and recurrence."
})
ast.parse(Path(__file__).read_text(encoding="utf-8"))
math=["PRELIMINARY.md","PROOF_CHECKS.md","ADVERSE_REPORT.md","SCOPE.md"]
for name in math:
    b=(D/name).read_bytes()
    t=b.decode("utf-8")
    assert t.strip() and "\x00" not in t
    assert t.encode("utf-8")==b
newjson("READBACK.json",{
    "status":"PRIVATE_AUTHOR_CROSSCHECK_READBACK_PASS",
    "at_utc":datetime.now(timezone.utc).isoformat(),
    "math_files":[rec(D/n) for n in math],
    "complete_source_count":3,
    "source_snapshots_byte_equal":True,
    "numerical_experiments":0,
    "native_model_verifier_calls":0,
    "mathematical_counterexample_or_gap_found":False,
    "scope_qualification":"Far-out-only expansions require continuation to the boundary; the stated all-x formula needs no such extra step.",
    "author_verdict_used_as_premise":False,
    "fresh_verifier_PASS_claim":False,
    "original_global_uniqueness_claim":False,
    "mechanical_sealing_code_ast_parsed":True,
    "failures_or_revisions_in_this_lane":[],
})
for p in D.rglob("*.json"): json.loads(p.read_bytes())
exclude={"MANIFEST.json","CHECKSUMS.sha256","SEAL.json"}
files=sorted(p for p in D.rglob("*") if p.is_file() and p.relative_to(D).as_posix() not in exclude)
m={"scope":"Independent private AUTHOR mathematical audit of finite single-center multipole theorem",
   "files":[{"relative_path":p.relative_to(D).as_posix(),**rec(p)} for p in files]}
newjson("MANIFEST.json",m)
text="".join(f'{r["sha256"]}  {r["relative_path"]}\n' for r in m["files"])
text+=sha((D/"MANIFEST.json").read_bytes())+"  MANIFEST.json\n"
(D/"CHECKSUMS.sha256").write_bytes(text.encode())
for row in m["files"]: assert rec(D/row["relative_path"])["sha256"]==row["sha256"]
for row in rows:
    assert rec(Path(row["path"]))["sha256"]==row["sha256"]
    assert Path(row["path"]).read_bytes()==Path(row["snapshot"]).read_bytes()
newjson("SEAL.json",{
    "status":"PRIVATE_AUTHOR_CROSSCHECK_SEALED",
    "manifest_sha256":sha((D/"MANIFEST.json").read_bytes()),
    "checksums_sha256":sha((D/"CHECKSUMS.sha256").read_bytes()),
    "readback_sha256":sha((D/"READBACK.json").read_bytes()),
    "source_receipt_sha256":sha((D/"SOURCE_RECEIPT.json").read_bytes()),
    "manifest_file_count":len(m["files"]),
    "fresh_verification":False,
})
print((D/"SEAL.json").read_text(encoding="utf-8"))
for name in ["PROOF_CHECKS.md","ADVERSE_REPORT.md","SOURCE_RECEIPT.json"]:
    print(json.dumps(rec(D/name)))


```


# Complete accompanying file: S21_SOURCE_RECEIPT.json

```text
{
  "status": "THREE_REQUESTED_SOURCES_BYTE_BOUND",
  "at_utc": "2026-09-10T20:29:13.047908+00:00",
  "source_root": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_attack_001",
  "sources": [
    {
      "name": "STATEMENT.md",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_attack_001\\STATEMENT.md",
      "bytes": 2398,
      "sha256": "d5c9b39c2fcdffbc65619e002f56dc860e92a33831f3f94513296d59bff1be24",
      "snapshot": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\sources\\STATEMENT.md",
      "complete_read_receipt": "e7da7e"
    },
    {
      "name": "PROOF.md",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_attack_001\\PROOF.md",
      "bytes": 13756,
      "sha256": "b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0",
      "snapshot": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\sources\\PROOF.md",
      "complete_read_receipt": "f7e070"
    },
    {
      "name": "ADVERSE_CHECKS.md",
      "path": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_attack_001\\ADVERSE_CHECKS.md",
      "bytes": 5709,
      "sha256": "3a1d192a637b43b3a06d87baa0d3c58851f5d36db07a89b4bca96c61002b8ade",
      "snapshot": "G:\\RH_A01_20260908_001\\publication\\research\\SPRINT-10D-20260905\\A01\\independent_relay_001\\.runtime\\c016_finite_multipole_independent_001\\sources\\ADVERSE_CHECKS.md",
      "complete_read_receipt": "ef95d1"
    }
  ],
  "read_scope": "Exactly the three requested complete files; no previous verdict or other research file read as premise.",
  "additional_math_sources_read": [],
  "external_page_or_API_calls": false,
  "source_edits": false,
  "mathematical_basics": "Polynomial UFD/Gauss lemma, smooth/analytic implicit and inverse function theorems, one-variable holomorphic identity theorem; finite Hankel expression reconstructed from elementary bases and recurrence."
}

```


# Complete accompanying file: S22_ADVERSE_CHECKS.md

```text
# Adverse checks and exact limits

Status: author checks of the complete argument, not a fresh verifier verdict.

1. **Could the modulus equation be identically zero?** In a general algebraic
   amplitude it could be: (x_1-i)/(x_1+i) has unit modulus at real points.
   Here the exact finite Hankel expression gives uniform A=O(1/r), so
   A A#-1 is nonzero on the physical positive-radius sheet. The field norm
   is nonzero because q=x_1^2+x_2^2+x_3^2 is nonsquare. This explicitly checks
   both issues before any algebraic zero-set assertion is used.

2. **Could all of the boundary lie in the singular locus?** A repeated-factor
   polynomial such as x_3^2 would make that false argument possible. The proof
   first takes the square-free part. Lemma 1 then proves by Euclidean
   elimination that no relatively open surface patch can be singular. It
   applies to an arbitrary smooth embedded surface, without assuming it is
   semialgebraic. There is no appeal to an unproved dimension bound.

3. **Could polynomial factors independent of the graph direction spoil the
   elimination?** The direction is chosen transverse to the given surface
   and outside the finitely many linear spaces D_v P_j=0. This ensures
   gcd(P,D_v P)=1 before passage to R(y_1,y_2)[t]. The cleared-denominator
   polynomial D in (7) is nonzero; no leading coefficient is divided by on
   the surface, since the final identity is polynomial everywhere.

4. **Could an algebraic implicit graph contain only a thin part of the smooth
   boundary?** At grad P!=0 the surface tangent plane equals ker dP and its
   projection to graph coordinates is a local diffeomorphism. Uniqueness of
   the implicit solution gives an entire open graph patch. This is why the
   two real parameters form a valid uniqueness set for complexification.

5. **Does exponentiating a multivalued algebraic function require an unsafe
   global branch?** No. Lemma 2 eliminates the parameter algebraically from
   two single-valued local germs. The resulting entire function
   Q(w,exp(cw)) is globally single valued without continuing either germ.
   Its highest exponential term gives the contradiction along w=T/c. A
   compact-curve pole proof was explored but is not required by the final
   proof; no imported curve-normalization theorem remains a premise.

6. **Could restriction to a parameter line destroy the algebraic equation?**
   The specialized implicit polynomial P(s,t_0,z) is nonzero because its
   z derivative at the selected point is nonzero. The line is chosen in a
   parameter direction where the derivative of the phase is nonzero. The
   radius is a nonzero local root of its quadratic, so all rational formulas
   remain legitimate on that germ. One such line suffices to contradict a
   nonzero tangential phase differential.

7. **Can constants jump through singular strata?** Merely saying 'constant on
   dense pieces' would be inadequate for an arbitrary continuous function.
   Instead the proof has a continuous tangential differential that vanishes
   on a dense set, and hence vanishes everywhere. This establishes local
   constancy and constancy on each smooth connected component. No finite
   stratification or matching between different components is needed.

8. **Can a compact surface wrap inside a paraboloid with a singular
   projection?** The whole positive phase level is the explicit graph (10).
   A two-dimensional embedded surface inside it has the same tangent space,
   so the transverse-plane projection is locally invertible everywhere.
   Its image would be both open and compact in R^2, which is impossible.
   The zero phase level is separately excluded as a one-dimensional ray.

9. **Compact zero sets of smaller dimension are possible.** For L=0 absorb
   Y_00 into a coefficient a. Fix R>0 and -R<z_0<R, take d=e_3 and

       a=-i kR exp(ik(z_0-R)).

   Since h_0^(1)(kr)=-i exp(ikr)/(kr), the field exp(ikz)+a h_0^(1)(kr)
   vanishes on the circle r=R,z=z_0. This is an exact one-dimensional zero
   set and does not contradict the surface theorem. It also checks the
   sign in the boundary phase identity.

10. **Changing the incident field destroys the conclusion.** For an incident
    regular spherical wave j_0(kr), choose any R>0 and

        a=-j_0(kR)/h_0^(1)(kR).

    The denominator is nonzero for positive kR by its explicit formula.
    Then j_0(kr)+a h_0^(1)(kr) vanishes on the sphere r=R. Thus the
    coefficient-one *plane wave* is a genuine hypothesis. This changed
    incident field is not a physical counterexample to the user's problem.

11. **Zero coefficients, large L, and arbitrary complex phases.** If all
    coefficients are zero the plane wave is nowhere zero, so the theorem is
    immediate and also consistent with the modulus-polynomial construction.
    The proof has no bound on finite L or coefficient size and never assumes
    coefficients are real. It has no uniform assertion in a limit L->infinity.

12. **No claimed full-problem implication.** A general outgoing scattering
    field has an infinite expansion outside an enclosing sphere; the finite
    algebraic-amplitude argument is unavailable for it. Multi-center sums
    also have distinct radial exponential phases and are not covered. No
    uniqueness theorem for the original complete obstacle class and no
    physical same-far-field pair is asserted here. This is a rigorously
    specified exclusion of a finite single-center counterexample ansatz.

No numerical test was needed or run. All checks above are exact arguments.
There is no known gap in this author proof after these attacks, but it still
requires complete independent fresh review before the root may accept it.

```


# Complete accompanying file: S23_PROOF.md

```text
# Complete author proof of Statement T

This is an AUTHOR_PROOF_CANDIDATE, not a fresh-verifier acceptance. All sums
below are finite. The original full physical uniqueness problem remains open
in this work.

## 1. Exact algebraic amplitude and a nonzero polynomial modulus constraint

Write q(x)=x_1^2+x_2^2+x_3^2 and r=sqrt(q(x))>0 on real x!=0. Every spherical
harmonic Y_lm is the restriction of a homogeneous harmonic polynomial H_lm
of degree l. Thus Y_lm(x/r)=H_lm(x)/r^l. No real-valued or special normalization
of the basis is required; all its constants are allowed to be complex.

The exact, not asymptotic, identity is

    h_l^(1)(z) = exp(iz) sum_{j=0}^l
                    i^(j-l-1) (l+j)!/[2^j j! (l-j)! z^(j+1)].             (1)

This follows from DLMF 10.49.1 and 10.49.6:
https://dlmf.nist.gov/10.49.E1 and https://dlmf.nist.gov/10.49.E6.
In particular the outgoing part of u is exp(ikr) A(x,r), where

    A(x,r) = sum_{l,m} sum_{j=0}^l
       a_lm i^(j-l-1) (l+j)! H_lm(x)
          /[2^j j! (l-j)! k^(j+1) r^(l+j+1)].                            (2)

Consequently A belongs to C[x_1,x_2,x_3,r,r^(-1)] subject to r^2=q(x).
There is a polynomial B(x,r) and an integer N>=1 with A=B/r^N; for example
N=2L+1 works, including L=0. Formula (2) also gives

    sup_{omega in S^2} |A(t omega,t)| = O(t^(-1)) as t -> +infinity,       (3)

because H_lm(t omega)=t^l H_lm(omega), each finite j-term is O(t^(-j-1)),
and every H_lm is bounded on S^2. Constants may depend on all fixed data.

Conjugating polynomial coefficients, while leaving x and r as indeterminates,
is denoted by #. For real x,r this agrees with numerical complex conjugation.
The polynomial

    F(x,r)=B(x,r) B#(x,r)-r^(2N)

has real coefficients. In the real ring with r^2=q reduce it uniquely to
U(x)+r V(x), where U,V are real polynomials. This reduced element is nonzero:
if it were zero, substitution r=t>0, x=t omega would give |A|^2=1 for every
t>0, contrary to (3).

The polynomial q is irreducible in R[x_1,x_2,x_3]. For completeness, a
factorization of this homogeneous quadratic into nonconstant polynomials
would be into homogeneous linear forms. A product of two linear forms has
symmetric matrix rank at most two, whereas q has rank three. Homogeneity of
the factors also follows by comparing lowest and highest homogeneous degrees
in their product. Since this polynomial ring is a unique factorization
domain, q is not a square in R(x_1,x_2,x_3): the exponent of the prime factor q
in a square of a rational function is even. Therefore

    P_0(x) = U(x)^2-q(x)V(x)^2                                      (4)

is a nonzero real polynomial. Indeed, if V!=0 and P_0=0, q=(U/V)^2; if V=0,
then P_0=0 forces U=0. Equivalently (4) is the norm under r -> -r of the
nonzero element F of the quadratic function field. This argument addresses
the possible spurious component from the negative-radius sheet directly.

If u=0 on M, division by exp(ikr) gives, on M,

    exp(-ik f(x)) = -A(x,r),       f(x)=r-d.x.                         (5)

Here f is real, so |A|=1. Hence F=0 and P_0=0 on M. If P_0 is a nonzero
constant there is already a contradiction. Otherwise let P be the product
of its distinct nonconstant real irreducible factors. It is a nonzero
square-free polynomial and has the same real zero set as P_0. In particular

    M is contained in {P=0}.                                          (6)

The square-free step is essential; keeping repeated factors would make their
gradients vanish artificially.

## 2. A smooth surface cannot have an open patch entirely in this singular locus

We prove the following elementary lemma without a stratification assumption.

LEMMA 1. If a C-infinity embedded surface M in R^3 is contained in the zero
set of a nonzero square-free real polynomial P, its points with grad P!=0
are relatively open and dense in M.

Proof. Openness is immediate. To prove density, suppose a nonempty relatively
open smooth surface patch W is contained in {P=0, grad P=0}. Factor
P=c product_{j=1}^J P_j into distinct nonconstant real irreducibles. For each
j the real vectors v satisfying D_v P_j=0 as a polynomial form a proper
linear subspace: this condition is linear in v, and all three coordinate
derivatives cannot vanish for a nonconstant polynomial in characteristic
zero. Choose p in W. There is a vector v transverse to T_p M and outside
the union of these finitely many proper linear subspaces. This is possible
because transversality is an open nonempty condition and a finite union of
proper linear subspaces has empty interior. Normalize v and use orthogonal
coordinates (y_1,y_2,t) with t-direction v.

For each j, D_v P_j is nonzero and has strictly smaller total degree than
P_j, so P_j does not divide D_v P_j. Reducing D_v P modulo P_j gives

    (D_v P_j) c product_{i!=j} P_i,

which is nonzero in the integral domain R[x]/(P_j). Here irreducible elements
are prime in the polynomial unique factorization domain. Thus no P_j divides
D_v P, and P and D_v P have no common nonconstant factor in R[x]. They
remain coprime when viewed as polynomials in t over K=R(y_1,y_2): Gauss's
lemma, or clearing denominators of a common primitive factor, proves this.
The choices D_v P_j!=0 ensure no factor P_j depends only on y_1,y_2, so P
has positive t-degree and the preceding argument has not hidden a factor
in the coefficient field.

The Euclidean algorithm in K[t] therefore supplies b,c in K[t] with
b P+c partial_t P=1. Clearing their finitely many coefficient denominators
produces B_1,C_1 in R[y_1,y_2,t] and a nonzero polynomial D(y_1,y_2) with

    B_1 P+C_1 partial_t P=D(y_1,y_2).                                  (7)

By transversality and the smooth inverse function theorem, a smaller patch
of W is the graph t=g(y_1,y_2) over a nonempty open set of R^2. Both terms
on the left of (7) vanish on that graph, so D vanishes on the whole open
base. A nonzero real polynomial cannot vanish on a nonempty open set (apply
the one-variable polynomial identity consecutively to a rectangle there).
This contradiction proves the lemma. QED.

At any regular point p of M, choose local orthogonal coordinates (s,t,z)
with partial_z P(p)!=0. The analytic implicit function theorem expresses
{P=0} locally as z=g(s,t), with g real analytic. The surface M coincides with
an open part of this graph near p, not merely with an arbitrary subset of it:
differentiating P|M=0 gives T_p M=ker dP, the projection onto (s,t) is a local
smooth diffeomorphism of M, and the unique implicit solution of P=0 identifies
its graph with g. After shrinking, this holds throughout the chosen patch.

The same polynomial implicit function theorem over C supplies a holomorphic
g(s,t) near the real point, satisfying the identical polynomial equation.
Moreover q(x(p))=r(p)^2>0, so the positive real radius extends uniquely to a
holomorphic square-root germ of q on this small complex graph. It is algebraic
and nonzero after another shrinking. No continuation through r=0 is being
assumed.

## 3. An elementary exponential/algebraic-germ lemma

LEMMA 2. Let f and g be holomorphic germs in one complex variable s, each
algebraic over C(s). If c is a nonzero complex number and g=exp(c f), then
f is constant.

Proof. Suppose f is not constant. It is transcendental over C itself: any
nonzero constant-coefficient polynomial vanishing at f would force the
continuous nonconstant germ to take values in a finite set. A nonzero
polynomial relation R(s,f)=0 exists by algebraicity over C(s), after clearing
denominators. R must have positive degree in s, since otherwise it would
give the excluded relation over C. When viewed as a polynomial in s with
coefficients in C(f), it is nonzero: evaluation from C[w] to C(f) is injective.
Thus s is algebraic over C(f). Since g is algebraic over C(s), transitivity
of finite algebraic extensions shows g is algebraic over C(f). Clearing
denominators gives a nonzero Q(w,z) in C[w,z] such that Q(f,g)=0.

To spell out the transitivity step, C(s,f) is finite over C(f), because it is
generated by the algebraic element s, and g satisfies over that field the
same polynomial it satisfies over C(s). The tower has finite degree.

Consequently Q(f,exp(c f))=0 as a germ. A nonconstant holomorphic function
has a point with nonzero derivative in every sufficiently small nonconstant
representative; otherwise its derivative vanishes identically and it is
constant. At that point the holomorphic inverse function theorem shows that
its image contains an open set. Therefore the entire function

    H(w)=Q(w,exp(c w))

vanishes on an open set and then on all of C by the identity theorem. Write
Q(w,z)=sum_{j=0}^J q_j(w) z^j with q_J a nonzero polynomial. If J=0 the
identity already contradicts q_0!=0. If J>=1, evaluate w=T/c, T real, and
divide H(T/c)=0 by exp(JT):

    q_J(T/c) = -sum_{j<J} q_j(T/c) exp(-(J-j)T).                         (8)

The right side tends to zero as T tends to +infinity. A nonzero polynomial
q_J(T/c) cannot tend to zero along this ray: its nonzero highest coefficient
gives growth of a nonnegative integer power of T, including a nonzero
constant when its degree is zero. This contradiction proves the lemma. QED.

Thus no compactification, global branch choice, logarithmic branch, pole
claim, or multivalued global exponential is needed. The initial compact-curve
argument is a valid alternative route but is not a premise of this proof.

## 4. The phase has zero tangential derivative on every regular patch

Use the graph and complex square-root germ of Section 2. Define f=r-d.x and
A by (2) on it. Both are holomorphic in the complex parameters (s,t), and
(5) holds for all real (s,t) in an open rectangle of the surface patch.
It follows that (5) holds holomorphically on a smaller complex bidisc:
first fix a real t and apply the one-variable identity theorem in s; next
fix a complex s and apply it in t. This explicit iterated argument is needed;
an arbitrary real subset would not be an identity set in two complex variables.

Suppose the tangential differential of f at a real point of this patch were
nonzero. At least one of partial_s f or partial_t f there is nonzero. Rename
the parameters if necessary and freeze t at that real value t_0. The germ
z=g(s,t_0) is algebraic over C(s), because it satisfies P(s,t_0,z)=0; this
specialized polynomial is nonzero since partial_z P at the point is nonzero.
The radius germ is algebraic over C(s,g), satisfying its quadratic equation,
and therefore algebraic over C(s). Every coordinate of x, and consequently
f and A, is algebraic over C(s). Formula (2) has only powers of the nonzero
radius in its denominator on the germ, so it remains holomorphic there.

Apply Lemma 2 to g_*= -A, c=-ik and this f. Equation (5) and k>0 give all its
hypotheses. It says f is constant on this one-variable germ, contradicting
the chosen nonzero derivative. Hence

    d(f|M)=0 at every point of M where grad P!=0.                        (9)

This argument only uses a single algebraic curve germ through a point, so
it neither assumes that the entire C-infinity boundary is algebraic nor
chooses one global complexification of it.

## 5. Passing through singular points and between local pieces

The ambient function f(x)=|x|-d.x is C-infinity on R^3 minus {0}. Its
restriction to M has a continuous tangential differential in every smooth
chart. Lemma 1 makes the set where (9) is proved dense in each chart; taking
limits shows d(f|M)=0 everywhere on M, including all points in the singular
locus of P.

In a small connected coordinate ball on M, zero derivative implies f is
constant by integrating along straight segments in the coordinate domain.
Thus f is locally constant on M and consequently constant on each connected
component K. This neither assumes finitely many algebraic strata nor asserts
that constants from unrelated components agree. Each component K is a closed
subset of compact M, hence compact, and is itself a nonempty smooth surface
without boundary. A component can be chosen since M is nonempty.

## 6. No compact closed surface lies in one phase level

By Cauchy-Schwarz, f(x)>=0. Let c be its constant value on the chosen K.
If c=0, equality in Cauchy-Schwarz gives x=t d with t>0 (x=0 is excluded).
The image of a two-dimensional embedded surface cannot lie in this line:
the differential of its inclusion would have rank at most one, contradicting
rank two. Thus c>0.

Write x=y+z d with y in d-perp, identified with R^2. The equation f=c is

    sqrt(|y|^2+z^2)-z=c,

which, without squaring ambiguity, is equivalent to

    z=(|y|^2-c^2)/(2c).                                                (10)

Indeed the latter implies z+c=(|y|^2+c^2)/(2c)>0 and hence the original
square-root equation. This is the whole smooth graph over R^2. At any point
of K its tangent space is the two-dimensional tangent space of this graph,
because the former is included in the latter and both have dimension two.
Projection pi(x)=y therefore has invertible derivative on T K. The inverse
function theorem implies pi(K) is a nonempty open subset of R^2. On the other
hand K is compact, so pi(K) is compact and thus closed. The connected plane
has no nonempty subset both open and compact: an open-and-closed nonempty
subset is the entire plane, which is not compact. This is the contradiction.

Statement T follows. The proof excludes even a single compact boundary
component and hence allows arbitrary disconnected obstacle or boundary
configurations in the stated admissible class. It does not use connected
exterior, so certainly does not replace that original condition by a stronger
one. It says nothing about an infinite multipole expansion, a multi-center
ansatz, or the equality of general full far fields. QED.

```


# Complete accompanying file: S24_STATEMENT.md

```text
# Finite single-center outgoing multipoles cannot support a closed sound-soft boundary

Status: AUTHOR_PROOF_CANDIDATE, not independently fresh verified. This excludes
one exact ansatz. It does not settle the original single-far-field uniqueness
problem, and does not exclude an infinite outgoing multipole expansion.

## Statement T

Fix k>0, d in S^2, an integer L>=0, and arbitrary complex constants a_lm. Let
Y_lm be any standard basis of spherical harmonics of degree l, and put, for
x in R^3 minus {0}, r=|x|,

    u(x) = exp(ik d.x)
           + sum_{l=0}^L sum_{m=-l}^l a_lm h_l^(1)(kr) Y_lm(x/r).

There is no nonempty compact C-infinity embedded two-dimensional manifold M
without boundary in R^3 minus {0} such that u|M=0. M need not be connected.

In particular, this u cannot be the total field of any nonempty bounded
sound-soft obstacle with C-infinity boundary and with the expansion center
strictly inside the obstacle. The conclusion applies to the original
admissible subclass with connected exterior without needing that condition,
or connectedness of the obstacle or its boundary, convexity, symmetry,
nesting, or a size restriction.

The same conclusion holds with any fixed center x0: after translation the
incident wave has the nonzero scalar factor exp(ik d.x0); dividing the whole
field by that factor restores exactly the coefficient-one incident wave and
only changes the arbitrary multipole coefficients.

## Dependencies and scope

The finite spherical-Hankel formula is DLMF 10.49.1 and 10.49.6. The spherical
harmonic convention is the restriction of homogeneous harmonic polynomials.
The argument otherwise proves its needed elementary algebraic lemmas below,
using polynomial factorization over R, the Euclidean algorithm over a rational
function field, analytic implicit/inverse function theorems, and the
one-variable holomorphic identity theorem. In particular no algebraic-curve
compactification theorem or assertion about a singular locus's dimension is
an unproved dependency.

PROOF.md gives the complete proof. ADVERSE_CHECKS.md records the singular-set,
complexification, constant-propagation, and topology attacks and the precise
limits of the result. SOURCES.md records the primary retrieval and the unused
initial compact-curve approach. No code experiment, native/model call, fresh
verifier, formalization, Git, or external publication was performed.

```


# Complete accompanying file: SOURCE_BINDINGS.json

```text
{
  "format": "m103-full-literal-source-bindings-v1",
  "files": [
    {
      "id": "S01",
      "logical_path": "author/ADVERSE_CHECKS.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/ADVERSE_CHECKS.md",
      "snapshot_relative": "source/S01_ADVERSE_CHECKS.md",
      "bytes": 5709,
      "sha256": "3a1d192a637b43b3a06d87baa0d3c58851f5d36db07a89b4bca96c61002b8ade",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S02",
      "logical_path": "author/CHECKSUMS.sha256",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/CHECKSUMS.sha256",
      "snapshot_relative": "source/S02_CHECKSUMS.sha256",
      "bytes": 723,
      "sha256": "592cae12f3cf5d67aaf642ba318e6fc36e6ab894b7be24c39cbd31a82c31f937",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S03",
      "logical_path": "author/INITIAL_ASSESSMENT.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/INITIAL_ASSESSMENT.md",
      "snapshot_relative": "source/S03_INITIAL_ASSESSMENT.md",
      "bytes": 2472,
      "sha256": "c531f0134e062574c689666759e7ad77895d9eade2a8a9e576523a8bc4bacfcc",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S04",
      "logical_path": "author/MANIFEST.json",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/MANIFEST.json",
      "snapshot_relative": "source/S04_MANIFEST.json",
      "bytes": 1814,
      "sha256": "9850c2d58ff8a5a67f5757259532fd4df0f35ab3982d3b691b955c4c26bcc847",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S05",
      "logical_path": "author/ORIGINAL_PROBLEM.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/ORIGINAL_PROBLEM.md",
      "snapshot_relative": "source/S05_ORIGINAL_PROBLEM.md",
      "bytes": 3562,
      "sha256": "a3dce1f6ee5e58e2d8a39dfbe625f27e3612517e48ca055b517552fb403dcce3",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S06",
      "logical_path": "author/PROOF.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/PROOF.md",
      "snapshot_relative": "source/S06_PROOF.md",
      "bytes": 13756,
      "sha256": "b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S07",
      "logical_path": "author/READBACK.json",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/READBACK.json",
      "snapshot_relative": "source/S07_READBACK.json",
      "bytes": 1648,
      "sha256": "c4aba66502e71408f442b4bd1a63f84b288cd4fc97cf4f9e8b9f6cb71a972ed8",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S08",
      "logical_path": "author/RUN_RECORD.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/RUN_RECORD.md",
      "snapshot_relative": "source/S08_RUN_RECORD.md",
      "bytes": 1867,
      "sha256": "93f12c6bbd9f9301f83ff5ea13fb735e54d5be53a705ae533baee75262973c34",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S09",
      "logical_path": "author/seal.py",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/seal.py",
      "snapshot_relative": "source/S09_seal.py",
      "bytes": 2165,
      "sha256": "7b67bcdb2a2d73a3569edc9aa407cc57510e7a165d822e9916b8d54de32263b5",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S10",
      "logical_path": "author/SOURCES.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/SOURCES.md",
      "snapshot_relative": "source/S10_SOURCES.md",
      "bytes": 2350,
      "sha256": "b7d17a760cdf7d8f37c1119f6b6c47b34faea3403be32b9668f7292375ac2b00",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S11",
      "logical_path": "author/STATEMENT.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_attack_001/STATEMENT.md",
      "snapshot_relative": "source/S11_STATEMENT.md",
      "bytes": 2398,
      "sha256": "d5c9b39c2fcdffbc65619e002f56dc860e92a33831f3f94513296d59bff1be24",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S12",
      "logical_path": "independent/ADVERSE_REPORT.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/ADVERSE_REPORT.md",
      "snapshot_relative": "source/S12_ADVERSE_REPORT.md",
      "bytes": 4687,
      "sha256": "215088f376e4ff5d8d6453064150abe122d0155c2b0aafdb29566f40a5f0f345",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S13",
      "logical_path": "independent/CHECKSUMS.sha256",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/CHECKSUMS.sha256",
      "snapshot_relative": "source/S13_CHECKSUMS.sha256",
      "bytes": 904,
      "sha256": "6e0e97c18fa18d5561a4ccb655cd85837a0e3b6379958267df4a8c3f29c50f7a",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S14",
      "logical_path": "independent/MANIFEST.json",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/MANIFEST.json",
      "snapshot_relative": "source/S14_MANIFEST.json",
      "bytes": 3515,
      "sha256": "fec7bc231b429b34eae51acec6379225bd9df1dd71f1322acfd99fa12afc5760",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S15",
      "logical_path": "independent/PRELIMINARY.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/PRELIMINARY.md",
      "snapshot_relative": "source/S15_PRELIMINARY.md",
      "bytes": 1174,
      "sha256": "ca6fb3f430af3c17ef8ddfda7c4910c436bc9adbb88185929cb56d01a4756c5a",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S16",
      "logical_path": "independent/PROOF_CHECKS.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/PROOF_CHECKS.md",
      "snapshot_relative": "source/S16_PROOF_CHECKS.md",
      "bytes": 14177,
      "sha256": "24d7164606cf6bee99103023d16d8d9bd755eb3b40cffc5d91681234bc49079d",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S17",
      "logical_path": "independent/READBACK.json",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/READBACK.json",
      "snapshot_relative": "source/S17_READBACK.json",
      "bytes": 1852,
      "sha256": "ff061e3ed95a2d801f3bcf2447602d01f65232ee4d71803a17c95a84c899d775",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S18",
      "logical_path": "independent/SCOPE.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/SCOPE.md",
      "snapshot_relative": "source/S18_SCOPE.md",
      "bytes": 1073,
      "sha256": "afe413f0beb87b38840e4adda95b7750cf66330ba2eb065983aa54835ff6c12b",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S19",
      "logical_path": "independent/SEAL.json",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/SEAL.json",
      "snapshot_relative": "source/S19_SEAL.json",
      "bytes": 474,
      "sha256": "4a27345db41f399729b606a654950ee4ccd11a1e978897b439a9e18042678584",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S20",
      "logical_path": "independent/seal.py",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/seal.py",
      "snapshot_relative": "source/S20_seal.py",
      "bytes": 3978,
      "sha256": "c424d6fe0d767ef975542ff412050fa147a8bb77d2378a65db7b10ff68349065",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S21",
      "logical_path": "independent/SOURCE_RECEIPT.json",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/SOURCE_RECEIPT.json",
      "snapshot_relative": "source/S21_SOURCE_RECEIPT.json",
      "bytes": 2385,
      "sha256": "1088ece53cbc6ad18469322a5dbf14e9f6243b33e11a930820e86a1599607ae6",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S22",
      "logical_path": "independent/sources/ADVERSE_CHECKS.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/sources/ADVERSE_CHECKS.md",
      "snapshot_relative": "source/S22_ADVERSE_CHECKS.md",
      "bytes": 5709,
      "sha256": "3a1d192a637b43b3a06d87baa0d3c58851f5d36db07a89b4bca96c61002b8ade",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S23",
      "logical_path": "independent/sources/PROOF.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/sources/PROOF.md",
      "snapshot_relative": "source/S23_PROOF.md",
      "bytes": 13756,
      "sha256": "b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S24",
      "logical_path": "independent/sources/STATEMENT.md",
      "source_relative_to_relay": ".runtime/c016_finite_multipole_independent_001/sources/STATEMENT.md",
      "snapshot_relative": "source/S24_STATEMENT.md",
      "bytes": 2398,
      "sha256": "d5c9b39c2fcdffbc65619e002f56dc860e92a33831f3f94513296d59bff1be24",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    },
    {
      "id": "S25",
      "logical_path": "root_corollary/PROOF.md",
      "source_relative_to_relay": "continuation_016/finite_multipole_far_field_corollary/PROOF.md",
      "snapshot_relative": "source/S25_PROOF.md",
      "bytes": 7356,
      "sha256": "aa8f41f06fe714c1690b923bd37faf3ea0f605f9f7911ce8ce4e4d0f79071232",
      "transport_text": "UTF-8 without BOM, LF; exact original bytes retained",
      "role": "original mathematical/provenance source, not an inherited verifier premise"
    }
  ],
  "original_proof_first": {
    "path": "PROOF.md",
    "source_id": "S06",
    "bytes": 13756,
    "sha256": "b137b002390c8945300cc8b4ae583d6aabf514c897722dd141554f4c5f928ee0"
  },
  "complete_attachment_source_order": [
    "S16",
    "S25",
    "S01",
    "S12",
    "S03",
    "S10",
    "S08",
    "S15",
    "S18",
    "S05",
    "S02",
    "S04",
    "S07",
    "S09",
    "S11",
    "S13",
    "S14",
    "S17",
    "S19",
    "S20",
    "S21",
    "S22",
    "S23",
    "S24"
  ],
  "transport_normalization": "Every selected source is already UTF-8 LF without BOM; complete text attachments preserve each original byte substring. Separators are separately bound.",
  "independent_math_status": "AUTHOR, not a verdict premise",
  "code_scope": "Only two source seal.py programs exist; both are mechanical provenance and must not be rerun against frozen sources. No numerical mathematical program or result was invented.",
  "POST": false
}

```


# Fresh complete verification boundary

# M103 complete finite-single-center multipole verification scope

This standalone AUTHOR candidate asserts exactly Statement T: for every fixed
k>0, d in S^2, every finite integer L>=0 and arbitrary complex multipole
coefficients, a coefficient-one plane wave plus the stated finite outgoing
spherical multipole sum at one center has no nonempty compact C-infinity
embedded two-manifold without boundary in the punctured three-dimensional
space on which its total field vanishes. Check the exact translated-center
variant and sound-soft-obstacle consequence with all stated hypotheses.
Disconnected surfaces and obstacles are allowed. No bound on finite L,
coefficient size, obstacle size, convexity, nesting or symmetry is assumed.

Read the COMPLETE ORIGINAL AUTHOR PROOF first. Then read every complete
independent mathematical supplement directly. Their opinions or historical
verdicts are not premises. Preserve the author's initial reasoning, the
abandoned compact-curve approach and all actual qualifications. This package
does not assert M102/B17, a theorem for infinite or multiple-center outgoing
expansions, or either unchanged original physical alternative. The original
problem is context only and remains unresolved.

## Exact amplitude and modulus constraint

Verify the exact terminating spherical-Hankel identity, its phases,
factorials, powers of k and r and its initial/recurrence normalization.
Use the full independent recurrence derivation when supplied; verify it,
not its review label. Check the stated DLMF identities and their precise
scope if retained as citations. Distinguish an exact finite formula from
an asymptotic expansion. Verify arbitrary spherical-harmonic conventions
through homogeneous harmonic polynomials and arbitrary complex constants.

Check A=B/r^N and the uniform O(1/r) bound, including L=0 and all-zero
coefficients. Check polynomial coefficient conjugation, the reduced real
element U+rV modulo r^2=q, and the nonzero physical-sheet modulus condition.
Prove q is nonsquare in the rational function field and that the norm
U^2-qV^2 is a nonzero real polynomial. Do not discard the negative-radius
sheet or assume the resultant is nonzero without this argument. Handle
the possible nonzero constant case and the exact square-free reduction.

## Singular locus, graph identification and algebraic germs

Check the entire Lemma 1 proof for an arbitrary smooth embedded surface,
without a semialgebraic-boundary or analyticity hypothesis. Verify the
direction chosen transverse to its tangent plane and avoiding every
D_v P_j=0 subspace, prime-factor argument, coprimality over the rational
coefficient field, the Euclidean identity with nonzero polynomial right
side, and the contradiction on an open graph base. Establish density as
well as openness of regular points, including disconnected real factors.

At a regular point verify that the smooth surface coincides with an open
part of the analytic implicit graph, rather than merely a thin subset.
Check the local complex implicit graph and nonzero positive-radius square
root; no global algebraic surface or global complexification is assumed.

Check the complete algebraic-germ/exponential Lemma 2. In particular,
justify the reversal of algebraicity from f over C(s) to s over C(f),
all finite-field tower steps, the nonzero elimination polynomial, the
open image and entire identity, and the contradiction along w=T/c from
the highest exponential power. Constants and derivative-zero exceptions
must be handled. No global branch, compactification, pole theorem or
Stacks result is an unstated premise of this elementary proof.

## Phase, singular points and topology

Verify exp(-ik(r-d.x))=-A on the boundary and its modulus and phase signs.
Check the two successive one-variable identity arguments on a complex
bidisc, then the specialized nonzero algebraic equation on a parameter
line with nonzero phase derivative. Keep r nonzero and all denominator
hypotheses. Deduce vanishing tangential differential on regular patches.

Pass to every singular point using CONTINUITY OF THE TANGENTIAL
DIFFERENTIAL on the smooth surface and its regular-point density, not
the false general inference that a continuous function constant on dense
pieces is constant. Prove local constancy and constancy on each component
without assuming different components share a value. Check compactness
and smoothness of the selected connected component.

Treat the zero phase level as a ray and exclude a two-manifold by rank.
For a positive phase level derive the whole paraboloid graph without a
squaring ambiguity. Check equality of tangent dimensions, invertibility
of projection on the component, and the nonempty open/compact-image
contradiction in R^2. Verify the translated incident scalar and the exact
physical subclass consequence; do not infer general inverse uniqueness.

## Adverse examples and byte obligations

Check every original adverse example, including the exact monopole zero
circle, the changed incident j0 wave with a spherical zero boundary, all
finite coefficients and complex phases, and the explicitly excluded
infinite/multiple-center cases. Include and check every independent
supplementary exact argument, identifying any correction separately from
the original proof. A review's no-error-found statement is never a premise.

All selected originals must be supplied as full byte-identical snapshots
with SHA256 and length bindings. Complete UTF-8 text is attached directly;
there is no compressed proof and no old 148-source payload. Preserve all
actual mathematical code and outputs if any. A sealing script is provenance
code only and must not be run against a frozen source. There is no invented
numerical experiment or future terminal. Check every source/assembly span
and every JSON field and report exactly which files and proofs were read.

Root owns the eventual submission and mathematical acceptance. This private
preparation performs only copying, assembly, serialization and byte checks.

## Additional complete root physical far-field corollary

The complete root_corollary/PROOF.md is a separate newly scoped assertion:
for every nonempty bounded smooth sound-soft obstacle with connected
exterior and fixed k,d, its exact physical far field is not finite in
spherical harmonics about ANY origin o. It is ROOT AUTHOR, not a claim
contained in the earlier frozen independent audit. Read and verify this
full new proof directly; a later agreement message is not a premise.

Check the phase convention F_o(omega)=exp(ik omega.o)F_0(omega), the
coefficients a_lm=k i^(l+1) f_lm and the exact finite Hankel outgoing
coefficient. Prove the zero-far-field implication via the complete
spherical projection/radial ODE argument, including the outgoing condition,
the legitimate projections, completeness and equality outside a sphere.
Verify connectedness of Omega minus one point by actual path modification,
then the applicability of constant-coefficient Helmholtz analyticity/UCP.
Do not invoke continuation through D or assume a boundary Rayleigh series.

Handle all-zero coefficients. For a nonzero finite expansion, choose the
true highest nonzero degree and check the exact small-r coefficient
-i(2L-1)!!/k^(L+1), including L=0. For an exterior center use local
boundedness; for a boundary center prove the uniform nonempty exterior
angular cap from the one-sided smooth graph and apply boundary continuity.
Check why the leading harmonic cannot vanish on that cap without being
zero everywhere. Both cases must be excluded, not simply assumed absent.

For the remaining interior center use equality and continuity at EVERY
boundary point, the exact incident scalar under translation, and the
complete theorem T already supplied. Explicit standard forward-PDE
dependencies are boundary continuity of the classical smooth Dirichlet
solution and analytic unique continuation of Helmholtz solutions. Check
their hypotheses; neither a computation nor author agreement verifies
them. No connectedness of D or its boundary is added. This is an exact
nontermination statement, not a restriction on numerical approximation
and not inverse uniqueness.

The sealed independent PROOF_CHECKS.md supplies its complete eight-section reconstruction, including the exact Hankel recurrence derivation. Its Section 8 distinction between a globally displayed field and a merely far-out expansion is part of the review boundary. The separately supplied complete root physical corollary is an additional assertion and was not part of that frozen independent audit.



Use AGENTS.md to verify the above proof for the statement.