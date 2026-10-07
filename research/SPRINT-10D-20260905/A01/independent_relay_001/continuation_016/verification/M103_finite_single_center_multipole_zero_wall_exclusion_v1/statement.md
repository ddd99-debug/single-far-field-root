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
