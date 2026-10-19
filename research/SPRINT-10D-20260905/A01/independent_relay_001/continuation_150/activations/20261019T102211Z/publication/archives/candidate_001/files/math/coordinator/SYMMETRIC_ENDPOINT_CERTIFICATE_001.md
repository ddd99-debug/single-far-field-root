# Exact symmetric degeneracy calibration
AUTHOR_RESEARCH, independent review not yet requested.
This is a mechanism test of GEOMETRY + ORIGINAL DIRECTION + algebraic root lifting. It is NOT an example of the hypothetical same-far-field pair, does not pay a Q-zero label for a physical U_D, does not prove field singularity, and is outside the C149 C0!=0 target-transport scope.

## Precisely asserted calibration
There exist r>0, 0<s<r and a smooth convex CB (indeed ball-topology) material D compactly contained in K, whose global coordinate maximum is r, with A=(r,1/10,1/10) and S=(r,-s,s) on its flat supporting boundary. The original009 direction selected at A is t=(0,1,-1)/sqrt(2), so C0=0. For this S,t the quartic F_tau(h)=P(S+h(e1+i tau t)) has a continuous root from its positive real tau=0 root to an endpoint with Re h>0, F_1=F_1'=chi=0. The tau=1 right half-plane contains precisely this one root location with multiplicity two. These claims do not assert U_D=0 on Q.

## Exact numbers and executable bounds
Use the rational polynomial
p(v)=3v^6-3v^4+14v^3-6v^2+10,
vc=(8186650263+8227773198 i)/10^10, rv=10^-8,
xc=(6965866855+3348639031 i)/10^10, rx=10^-6.

symmetric_endpoint_certificate_001.py uses only Fraction rational arithmetic. For complex numbers N1(z)=|Re z|+|Im z| upper bounds |z| and Nlo(z)=max(|Re z|,|Im z|) lower bounds |z|. It verifies
N1(p(vc))+sum_{j=2}^6 N1(p^(j)(vc)/j!)rv^j < Nlo(p'(vc))rv.
On |v-vc|=rv the linear term p'(vc)(v-vc) therefore strictly dominates every remainder. Rouche's theorem gives exactly one zero v, counted with multiplicity, in that disk. In particular it is simple.

Put g(v)=(v-1)/(v^3+2). The code pays a strictly positive denominator lower bound
Dlow=Nlo(vc^3+2)-3(N1(vc)+rv)^2 rv.
The disk has no denominator zero. Since
g'(v)=(-2v^3+3v^2+2)/(v^3+2)^2,
it bounds |g(v)-g(vc)| by rv [2(N1(vc)+rv)^3+3(N1(vc)+rv)^2+2]/Dlow^2.
It then verifies
N1(xc^2-g(vc))+|g(v)-g(vc)|_upper+rx^2 < 2Nlo(xc)rx.
Rouche again gives a unique square root x of g(v) in |x-xc|<rx. All inequalities are strict rational inequalities recorded without rounded acceptance tests.

Define real r,s and h by
(1-v)x=r-i sqrt(2)s, h=x-r, y=-ivx/sqrt(2)=s-ih/sqrt(2).
The exact symbolic identities, also independently rerun from the fixed input, give
2(v^3+2)^2 [f(x)+2f(y)-1]=-p(v)=0,
f'(x)-i sqrt(2)f'(y)=2x[(2+v^3)x^2+1-v]=0.
Thus Y=(x,-y,y)=S+h(e1+i t) lies on Q and F_1'(h)=0.
Furthermore
chi=f'(x)^2+2f'(y)^2
=[f'(x)-i sqrt(2)f'(y)][f'(x)+i sqrt(2)f'(y)]=0.

The interval file gives, as rational enclosures,
r in [0.401832938,0.401834968],
s in [0.362330123,0.362331559],
Re h in [0.294750718,0.294754747],
Im h in [0.334862903,0.334864904].
They prove strict support gap, P(S)<0, and P(A)<0. These decimal endpoints are terminating rational numbers; the program stores all intermediate bounds as fractions.

## Root identity through the ENTIRE tau interval
At tau=0, write x=r+h. The equation x^4+x^2=1-2f(s)>f(r)>0 has two simple real roots +xS,-xS and two simple imaginary roots. Exactly xS-r is in Re h>0.

For arbitrary tau the exact imaginary part on h=iy is
Im F_tau(iy)=(4r^3+2r)y-4ry^3.
The only possible imaginary-axis roots are h=+ic,-ic with c=sqrt(r^2+1/2); h=0 is excluded by P(S)<0. Their values are
R_plus(tau)=2f(s+tau c/sqrt(2))-1-(2r^2+1/2)^2,
R_minus(tau)=2f(s-tau c/sqrt(2))-1-(2r^2+1/2)^2.
Both are strictly convex in tau and negative at zero. The rational bounds certify R_plus(1)>0 and R_minus(1)<0. Hence R_plus has precisely one crossing in (0,1), R_minus none. At any positive crossing R'>0. The spatial derivative has real part -2(4r^3+2r)<0, so the crossing root is simple and its real velocity -R' Re(F')/|F'|^2 is positive. Thus the number of right half-plane roots, counted with multiplicity, changes only from 1 to 2.

The leading coefficient is 1+tau^4/2>=1; coefficients are bounded. The discriminant is nonzero at zero and has finitely many zeros unless identically zero, which it is not. On each complementary interval simple roots continue; across each finite collision the local polynomial root cluster has continuous selections (e.g. local convergent Puiseux parametrizations for a one-parameter polynomial). Select continuously from the initial real root. It cannot exit through an axis root because all such simple crossings go left-to-right. It cannot escape to infinity because the leading coefficient and coefficient bounds give a common Cauchy root bound. At tau=1 both axis values are nonzero, so the limit is strictly in the right half-plane. The certified h is already at least double there; the total count is exactly two. Therefore it is exactly double, is the unique right root location, and every such initial selection ends there. This proves an algebraic lift identity; no physical field zero is assigned in this calibration.

## A legal smooth material with BOTH support points
Let zA=(1/10,1/10), zS=(-s,s). The convex open plane set
V={z in R^2: |z_j|<r, f(r)+f(z2)+f(z3)<1}
contains the compact segment [zA,zS]. Choose a closed thin ellipse E(z)<=1 contained in V, with E(zA),E(zS)<q0<1; such an ellipse exists by the segment's positive distance from the complement of V. E is a positive definite quadratic form centered at the segment midpoint, with a sufficiently small transverse semiaxis and a longitudinal semiaxis just larger than half the segment length.

Choose a smooth convex nondecreasing function psi on [0,infinity), zero on [0,q0], strictly increasing beyond q0, psi(1)=1, psi'(1)>0. For example, normalize the double integral of the nonnegative smooth flat function exp[-1/(t-q0)] for t>q0 and zero otherwise. For 0<epsilon<r/2 set
D={ (x1,z): ((x1-(r-epsilon))/epsilon)^2+psi(E(z))<1 }.
This is a bounded convex open body. Its boundary is smooth: if x1!=(r-epsilon), the x1 derivative is nonzero; otherwise E=1 and psi'(1)grad E is nonzero. It has nonempty interior, connected smooth boundary, connected exterior, and ball topology. Its closure lies in r-2epsilon<=x1<=r and E<=1, hence inside K because f is increasing for x1>0 and f(r)+f(z2)+f(z3)<1 uniformly on E<=1. Its other coordinate magnitudes are strictly below r. The top patch E<q0 is x1=r, contains both A,S, and has outer normal e1.

For alpha=beta=1/10, the original009 rule explicitly fixes t=(1,-1)/sqrt(2). The first-contact polynomial at A has negative constant P(A) and positive linear plus nonnegative higher coefficients, hence has one positive first root. Its original C0 is zero. No invented rotation or auxiliary illumination is used.

## Exact limitation
This D is geometric calibration, NOT a hypothetical equal-data pair. The original same-data premise could conceivably rule out it or its endpoint by a still-unproved full-field condition. The certificate rules out deriving universal nondegeneracy from the support gap, original direction and algebraic root lift alone. It neither refutes endpoint removability nor supplies an actual failure of Hartogs. No native correct or Lean status has been assigned.

