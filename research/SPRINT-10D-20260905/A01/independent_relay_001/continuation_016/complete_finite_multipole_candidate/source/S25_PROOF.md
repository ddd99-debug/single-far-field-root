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
