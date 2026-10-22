# MAIN12 — test the proposed off-phase spectral gap before using it

2026-10-14. Main AUTHOR_UNVERIFIED method audit, not a physical
counterpair, new N source, accepted fact or novelty claim. This is a
minimal logical test of an auxiliary implication, not a geometry search.
The original physical U,p,q,r,E and all its constraints are unchanged.

MAIN06 pays P_mu's derivative commutation and weighted form orthogonality
on its admitted bounded tests. That does NOT by itself prove

 P_mu h=0 => int rho^2|grad h|^2 >= int mu|h|^2.       (1)

The absence of a general implication can be checked by hand in one fixed
flat product. This is NOT an embedded CB shell or a scattering solution;
it tests only whether the conserved-current/form identities imply(1).

For an arbitrary positive k, put alpha=k/sqrt(5), beta=2alpha. Take the
flat product M=(0,pi/alpha) times a periodic y coordinate of period
2pi/beta and a periodic z coordinate of period pi/k. Impose Dirichlet
conditions at the two x ends. Set

 U0=sin(alpha x) exp(i beta y), rho=sin(alpha x),
 theta=beta y mod2pi, mu=beta^2 rho^2, a=beta^2 rho.

Direct differentiation gives (Delta+k^2)U0=0, div(rho^2 grad theta)=0,
and theta_*(mu dx dy dz) is a positive constant times dtheta. The phase
conditional expectation is the rho^2-weighted average in x,z. Its
derivative commutation and energy orthogonality have exactly MAIN06's
form. All coefficients and functions used below are smooth and bounded;
there is no unproved quotient-domain entrance in this test.

Take h=cos(alpha x). Its weighted phase average is zero because
int_0^pi sin^2(s)cos(s) ds=0. Its a-weighted average is zero as well,
since int_0^pi sin(s)cos(s) ds=0. Direct integrals give

 int rho^2 |grad h|^2 / int mu|h|^2
 =alpha^2 int_0^pi sin^4(s)ds /
       [beta^2 int_0^pi sin^2(s)cos^2(s)ds]
 =3alpha^2/beta^2=3/4.                              (2)

Thus(1) fails even with exact current conservation and phase Haar measure.
Equivalently w=rho h=(1/2)sin(2alpha x) has

 Q(w)=int(|grad w|^2-k^2|w|^2)
     =(4alpha^2-k^2)||w||^2=-alpha^2||w||^2<0.       (3)

All actual resonances of THIS AUXILIARY PRODUCT can also be retained.
The eigenvalues are l^2 alpha^2+m^2 beta^2+4j^2 k^2,
l>=1 and m,j integers. Equality to k^2=5alpha^2 forces j=0 and
l^2+4m^2=5, hence l=1,m=+1 or-1. The full eigenspace is precisely
span_C{sin(alpha x)exp(+i beta y),sin(alpha x)exp(-i beta y)}.
The test a h=beta^2 w annihilates that entire space by y integration.
Its zero-Dirichlet solution of Lv=-a h orthogonal to E is v=-4w,
and its real source self-pairing is negative. No original canonical
plane projection or outgoing exterior is asserted for this product.

The point is precise: full E-orthogonality plus phase-orthogonality does
not remove the negative complementary spectrum using ONLY the local
Helmholtz/current/form structure. N02 correctly retained those negative
modes. A further original-plane/two-wall source restriction could still
control the PARTICULAR physical residual; this test does not refute it.
It keeps N03 directed at that actual restriction instead of silently
promoting MAIN06's orthogonality to a spectral gap.

## Narrow original-source audit

The shared-memory entry32af3f9e6b787c04 already records the older positive
supersolution limitation; it is advice, not a newly rediscovered theorem.
Here the separate question was whether the paid off-phase projection
repairs that limitation. The explicit test above answers only that
auxiliary inference; no native submission is requested.

Lenz--Stollmann--Veselic, arXiv:0811.2135v2, Theorem2.3 and Corollary2.4
require a positive weak solution/supersolution with locally bounded
function and inverse. Their ground-state computation is a product-rule
identity; its positivity uses the supersolution sign. In the ACTUAL
problem (-Delta-k^2)rho=-a in the positive-amplitude region, the opposite
sign, and rho inverse is not locally bounded across its nodal set.
The regularized identity instead has the explicit positive V_eps term
already retained in MAIN08. It cannot import that theorem's lower bound
for the original Helmholtz form. The paper's spectral-gap application
also starts with a positive ground-state eigenfunction; it does not
provide a unit lower bound on a phase-orthogonal complement.

Exact paper/reading/version details are in literature/0811.2135v2_NOTE.md
under this math-main directory. The newly read source is contextual;
the displayed auxiliary test and algebra are fully written here. General
N/X/CB/SC remain OPEN. No physical parameter has been selected or varied.
