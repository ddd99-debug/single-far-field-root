# Unflattened analytic Goursat synthesis and the exact remaining wall kernel

Main derivation,2026-10-11T09:31UTC. UNVERIFIED, not a fact or novelty claim.
Derived after reading the complete round10 complement obstruction and its
natural report092609. The aim is to separate a BAD wall-preserving projection
from the original PDE's actual analytic synthesis. No physical counterpair.

## 1. Original operator, before any nonlinear wall flattening

In the exact circular model of accepted9186596065d1c965/c3b12ad171482057,
put z=X+iY,w=X-iY as INDEPENDENT complex variables. The full original PDE is

 4 V_zw + [k^2 + kappa^2(1-kappa(z+w)/2)^(-2)
                              (partial_theta^2+1/4)]V=0.       (G1)

The coefficient is independent of theta. The complete walls remain

 z_1=t+i a1 t^4,                 w_1=t-i a1 t^4,
 z_2=e^(i alpha)[t+i(a2 t^4+g(theta)t^5)],
 w_2=e^(-i alpha)[t-i(a2 t^4+g(theta)t^5)],
 g=epsilon cos(r theta).                                      (G2)

No wall has been flattened into the differential operator. Unlike the G_d
in the author counterexample, the integration operator below does not
preserve zero wall traces. Both traces will be imposed EXACTLY afterwards.

## 2. All-frequency analytic estimate for arbitrary pure harmonic data

Let I act on every monomial by
 I(z^a w^b)=z^(a+1)w^(b+1)/[4(a+1)(b+1)].
For the theta frequency ell, put
 c_ell(z,w)=k^2+kappa^2(1/4-ell^2)(1-kappa(z+w)/2)^(-2),
 K_ell F=I(c_ell F).
Let H contain only pure transverse monomials: H=H_+(theta,z)+
H_-(theta,w)-H_0(theta), the two axis values agreeing at the origin.
Equivalently H is in ker(partial_z partial_w). No wall condition is yet
placed on these data and every angular Fourier coefficient is retained.
The unique FORMAL solution of (G1) with pure-monomial projection H is

 (T H)_ell=sum_(j>=0)(-K_ell)^j H_ell.                       (G3)

Every K raises each of the z,w powers by at least one, so each coefficient
is a finite sum. The pure projection pi satisfies pi T H=H; conversely
every formal PDE solution obeys V=pi V-I(c V), hence is T(pi V).

Define ||F||_(rho,tau)=sum_(a,b,ell)|F_(a,b,ell)|rho^(a+b)e^(tau|ell|).
For0<kappa rho<1, the coefficient l1 norm at rho of
(1-kappa(z+w)/2)^(-2) is exactly A_rho=(1-kappa rho)^(-2).
Consequently ||c_ell||_rho <= M_ell,
 M_ell=k^2+kappa^2(ell^2+1/4)A_rho.

Crucially every one of j nested integrations raises BOTH exponents. Along
every coefficient convolution path the product of integration denominators
is at least4^j(j!)^2, independently of the source degrees and of all chosen
coefficient monomials of c_ell. Taking absolute coefficients and summing gives

 ||K_ell^j H_ell||_rho
 <= M_ell^j rho^(2j)||H_ell||_rho/[4^j(j!)^2].             (G4)

This estimate retains the repeated radial correlations which a one-step
1/d norm forgets. Since binom(2j,j)<=4^j,
 sum x^(2j)/[4^j(j!)^2] <= cosh(x) <= exp(x), x>=0.
Put sigma_rho=kappa rho/(1-kappa rho). Then
 rho sqrt(M_ell)<=k rho+sigma_rho/2+sigma_rho|ell|, so

 ||T H||_(rho,tau-sigma_rho)
 <=exp(k rho+sigma_rho/2)||H||_(rho,tau),
                 tau>sigma_rho.                          (G5)

Absolute convergence justifies the integrated equation and, on any smaller
polydisc/strip, its derivatives and the PDE. Thus this is a proposed exact
analytic synthesis estimate for the WHOLE circular PDE, all transverse
orders and ALL frequencies, not merely its constant-J harmonic subblock.
Its constants are independent of the leading n. The contour axes are
mathematical complex characteristics, not extra physical measurements.

The converse is simple but useful: pi is a coefficient projection of norm
at most1 in every such l1 norm. A jointly analytic PDE germ has pi V
analytic after an ordinary smaller-radius/strip restriction. Conversely
analytic pi V gives analytic V by (G5), after choosing rho small enough.
Hence FORMAL PDE solutions converge as joint analytic germs iff their
pure transverse harmonic data do. This is NOT convergence of every formal
seed: those harmonic data themselves may diverge.

## 3. Bounded complete wall-trace operators

Let tau'=tau-sigma_rho>0. Choose s>0 such that

 s+|a1|s^4<=rho,
 s+|a2|s^4+|epsilon|e^(r tau')s^5<=rho.                 (G6)

The Fourier/coefficient l1 algebra property shows each substituted z_i,w_i
in (G2) has norm at most rho at (s,tau'). Therefore exact substitution
defines bounded analytic maps

 M_i H=(T H)(theta,z_i(theta,t),w_i(theta,t)),
 ||M_i H||_(s,tau')<=exp(k rho+sigma_rho/2)||H||_(rho,tau). (G7)

Their simultaneous kernel is closed in the specified input Banach space.
There is no hidden finite-order truncation: these are the original entire
local analytic wall functions. A PDE germ satisfies both zero wall traces
iff its pure data H lies in this kernel, at suitably smaller radii. The
same formal equivalence retains every coefficient/kernel of the accepted
formal recurrence. Constants and spaces may change with chosen radius;
do not infer one fixed physical angular relation from this Banach kernel.

For n>=1 and H having no terms below n, all of (G3)--(G7) preserve that
order. No division by T_l, no new resonance assumption, and no annihilation
of its true kernels enters these synthesis estimates. The accepted strict
cone remains necessary to use c3b12's particular formal seed classification;
(G5) does not remove that theorem's hypothesis.

## 4. What is paid and what is not

If the estimates survive author/verifier audit, they remove an unnecessary
arbitrary wall-preserving-complement inverse from the proof architecture.
The actual unpaid analytic issue becomes the harmonic-data space cut out
by both explicit M_i, with quantitative growth/closure and restriction
properties. This is a substantial residual problem. The main has NOT
proved that the normalized formal seeds have analytic H, that infinitely
many admissible seeds have a common radius, that this wall kernel is a
compact deformation of a sparse space, or that it gives a fixed relation
in general-X fluid. A bounded trace map alone is not that relation.

The author counterexample does not contradict (G5): its projected U leaves
a residual in (Delta+J)U and is not a homogeneous solution of (G1) with
the prescribed pure data. Conversely (G5) does not make that projected
inverse bounded. The two maps and their domains must be kept distinct.

Next worthwhile test: express the full two-wall constraints on H, compare
their exact triangular leading system with accepted c3b12, and seek an
analytic bound or a usable actual relation WITHOUT inverting the disproved
arbitrary-input complement. Retain all later seed freedom, all original
wall terms, physical source limits and the general-X scope transfer.

## 5. Provenance and reading

Native fact_search for Goursat/pure harmonic/analytic synthesis returned
9186596065d1c965,c3b12ad171482057,9f9202935386ed39,2abf707933a28273,
no accepted equivalent analytic estimate. This is not a novelty claim.
The exact PDE/recurrence is from the first two accepted facts; (G3)--(G7)
are main's unverified explicit coefficient argument, importing no unexamined
Cauchy--Kowalevski or Goursat theorem. The author CORRELATED_COMPLEMENT,
CONSTANT_COMPLEMENT_WORKING, canonical counterexample wrapper/diff, and
FULL_FIRST_ROW have all now been fully read. The first-row derivative-free
identity improves MAIN10's earlier derivative-norm estimate, but does not
by itself estimate the infinite coupled wall kernel.

Later source screen09:42UTC: literature/goursat_synthesis/SCREEN.md and
SOURCE_LEDGER.json locate the same classical double-integration/Bessel
mechanism in arXiv1208.5984v1 Proposition18 (carrying proof read). This was
read after the derivation above. No novelty or unexamined transmutation
theorem is claimed; the actual complex/Fourier/wall estimates still require
their own audit. Paths here are relative to this stage.
