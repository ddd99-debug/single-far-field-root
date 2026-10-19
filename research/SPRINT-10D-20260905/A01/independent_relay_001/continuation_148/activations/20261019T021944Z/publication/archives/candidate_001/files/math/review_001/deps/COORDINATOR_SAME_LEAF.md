# Coordinator calculation 001: same transverse coordinate source pair

AUTHOR_RESEARCH only; not a fresh review. This records an independent algebraic check of the actual native author's GEOMETRY_DISCOVERY_001, using its original coordinate-direction subcase. It does not assign the original t anew.

In coordinates (x,v,w), P=x^4+x^2+v^4+v^2+w^4+w^2-1 and psi(w)=psi0(1-w^2/a^2). Use the SECOND pair with the same real transverse coordinate m: (0,+a_E,m),(0,-a_E,m), where E=1-m^2-m^4 and a_E^4+a_E^2=E. These are distinct actual real source points, not an antipodal pair for m nonzero. Their imaginary W-flow images at the central collision are of the form (-ir,+x,m),(+ir,-x,m).

Set z=r/x on the central planar orbit. Its ODE gives
z_u=4*x^2*(1+z^4)+2*(1-z^2)=2*sqrt((1-z^2)^2+4*E*(1+z^4)).
Therefore
s_a(E)=1/2 integral_0^1 [(1-z^2)^2+4E(1+z^4)]^(-1/2) dz,
s_a'(E)=-integral_0^1 (1+z^4)[(1-z^2)^2+4E(1+z^4)]^(-3/2) dz <0.
Differentiation is valid uniformly for E in a compact positive neighborhood of 1. At the central collision the chord derivative in V imaginary time is -32E.

At the original W time h=s_a(1)/psi0 the V time on the m-leaf is s_a(1)*(1-m^2/a^2), whereas the new collision V time is s_a(1)-s_a'(1)m^2+O(m^4). Hence the chord square at fixed h is
q(h,m,0)=32*[s_a(1)/a^2-s_a'(1)]m^2+O(m^4)=4*k0*m^2+O(m^4),
k0=8*[s_a(1)/a^2-s_a'(1)]>0.
This explicitly keeps the cross-leaf time shear. It is not the Hessian for antipodal sources with opposite transverse coordinates.

For the second pair D=(-2ir,2x,0). With Z=(1+x)(P_x partial_w-P_w partial_x), the difference of x velocities is 2ir*P_w. Thus q_zeta=2*(-2ir)*(2ir*P_w)=8*r^2*P_w and q_(m,zeta)=16*rho^2 at m=0. The other diagonal contribution at the original event is -K2*zeta^2, K2=8*(sqrt(2)-1). The first fixed pair contributes K1*zeta^2, K1=8*(sqrt(2)+1).

For zeta=u+iv choose the real source parameter m=-2*rho^2*u/k0. The two collision-height quadratic numerators are
f1=K1*(u^2-v^2),
f2=-K2*(u^2-v^2)-8*u^2/k0.
Writing w=(u^2-v^2)/(u^2+v^2), their normalized minimum is the minimum of two affine functions on [-1,1]. Their intersection occurs at w=-1/(4*sqrt(2)*k0+1), inside this interval. Thus
min(f1,f2) <= -c0*(u^2+v^2),
c0=K1/(4*sqrt(2)*k0+1)>0.

The real source relabeling, finite local flow neighborhoods, common O(|zeta|^3) remainders and branch identities are still required in the final proof; this calculation alone is not the complete theorem. Nor does it control general t, finite Z excursions, all earlier source events, spatial Cauchy regularity or new middle arrival. The full native statement/proof must bind these exclusions before verification.
