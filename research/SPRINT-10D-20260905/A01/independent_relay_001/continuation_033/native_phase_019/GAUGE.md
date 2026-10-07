# Actual conformal axis cancellation and propagation test

AUTHOR RESEARCH after req3 was submitted. This file is outside req1, req2 and req3. No verified propagation or nonlinear existence claim is assigned to it.

## Proposed claim and physical use

Test whether the ACTUAL three-dimensional axisymmetric equation in the common conformal meridian coordinates is conjugate to the fixed spherical angular operator plus an analytic scalar potential, including BOTH poles. If so, test an increasing angular weight along the radial annulus instead of estimating the ring kernel at its coalescing endpoint divisors. The intended use is an exact-modulus estimate for the ACTUAL outgoing propagation, which the accepted strict-margin source estimate does not give. This is a new PDE test on the actual map, not an inference from an arbitrary-load failure.

## Exact derivation

Let r=exp(s), w_+=r exp(i theta), w_-=r exp(-i theta), mu=cos(theta), and let Phi be real-conjugation symmetric, univalent, and sufficiently close to bw on a fixed annulus. Work on strict compact product domains where both w_+,w_- remain in that annulus. Put

M=(Phi(w_+)-Phi(w_-))/(w_+-w_-), J=Phi'(w_+)Phi'(w_-).

The divided difference has its usual derivative value on the diagonal. For the annulus this is NOT a claim that the straight chord lies in the domain. On a fixed compact set of pairs it is holomorphic after removal of the diagonal and uniformly close to b; local Taylor estimates near the diagonal and compact separation away from it prove this. Thus its square root near sqrt(b) is single valued. Both M and J are invariant under w_+ <-> w_-, so they are holomorphic functions of s,mu, with removable branches at mu=+/-1. At these two poles J=M^2. Consequently

K=(J/M^2-1)/(4(1-mu^2))

is holomorphic at BOTH poles and on a neighborhood of each fixed admissible closed product domain. Its norm tends to zero with Phi-bw, after retaining strict margins for the derivatives and the removable divisions. This follows either from Cauchy estimates at the two simple factors mu-1,mu+1, or from the Taylor calculation below; no uniform limiting-annulus assertion is used.

Write the physical meridian as Z+iY=Phi(r exp(i theta)), Y>0. Then Y=r sin(theta)M and Y_s^2+Y_theta^2=r^2 J on the real meridian. An actual axisymmetric Helmholtz field u satisfies
u_ZZ+u_YY+Y^(-1)u_Y+k^2 u=0.
For v=sqrt(Y)u, direct differentiation gives
v_ZZ+v_YY+(k^2+1/(4Y^2))v=0.
Conformal pullback multiplies the potential by r^2 J. Now write v=sqrt(r sin(theta)) z, so z=sqrt(M)u. Differentiating the explicit square root gives

z_ss+z_s+z_theta_theta+cot(theta)z_theta+[k^2 r^2 J+K]z=0.       (G)

Indeed the sum of the second logarithmic derivatives of sqrt(r sin(theta)) is -1/(4 sin^2(theta)), which cancels the corresponding part of r^2 J/(4Y^2). Equivalently the angular operator in (G) is (1-mu^2)partial_mu^2-2mu partial_mu, with its REGULAR spherical domain. The substitution z=sqrt(M)u, unlike the intermediate sqrt(Y), is regular and nonzero at both axes. It preserves whole zero walls and the regular even meridian solution space. It does not turn the physical Helmholtz problem into Laplace's equation or remove its outgoing condition.

The exact pole value is
K(s,+/-1)=-r^2 S(Phi)(+/-r)/6,
S(Phi)=Phi'''/Phi'-(3/2)(Phi''/Phi')^2.
To check it, center the two arguments at m=r cos(theta), with half difference h=i r sin(theta). Then M=Phi'(m)+h^2 Phi'''(m)/6+O(h^4), while J=Phi'(m)^2+h^2[Phi'(m)Phi'''(m)-Phi''(m)^2]+O(h^4). Subtraction and division by 4(1-mu^2), with h^2=-r^2(1-mu^2), gives the formula at either pole. These Taylor expansions are used only for the holomorphic divided difference near a point already in the map's domain, not as an assumed global field continuation.

Exact checks: for Phi=w+c w^2, M=1+2cr mu and K=c^2 r^2/M^2. For Phi=w+c w^3, M=1+cr^2(4mu^2-1) and K=[-cr^2+2c^2r^4(1+2mu^2)]/M^2. Affine maps give K=0; these include actual axial translations. For the ACTUAL Phi_t=bw+tV(w), the complete Laurent V is retained and gives
K'_0=[V'(w_+)+V'(w_-)-2(V(w_+)-V(w_-))/(w_+-w_-)]/[4b(1-mu^2)].
It is holomorphic including the poles by the preceding proof. No finite Laurent truncation is substituted for V.

## Downstream weighted test and the actual remaining condition

Put y=exp(s/2)z and N P_l=l P_l. Then (G) is
y_ss-(N+1/2)^2 y+[k^2 exp(2s)J+K]y=0.
Relative to the spherical problem, the perturbation is multiplication by
V_Phi=k^2 exp(2s)(J-b^2)+K,
which is uniformly small in any fixed narrower analytic angular norm for the ACTUAL family at sufficiently small t. The three-dimensional axis has not introduced a new derivative-valued singular coefficient.

There is a concrete favorable weight calculation. Set s0=log Q and s1=0. For a diagonal decaying Green factor exp(-(l+1/2)|s-s'|), the increasing weight exp((s-s0)l) satisfies
exp((s-s0)l) exp(-l|s-s'|) exp(-(s'-s0)l)<=1.
Thus an integral correction by a scalar analytic potential need not spend a positive strip margin on every iteration. Angular multiplication at s needs coefficient width at least s-s0, so a fixed map domain with angular width strictly greater than log(1/Q) is relevant. This is a favorable estimate, not an identification of the ACTUAL full radial Green operator with that single decaying factor.

The latter replacement would omit the outgoing exterior Dirichlet-to-Neumann condition on the outer wall. The map Phi is only controlled on a fixed annulus; it is not assumed a global conformal change of the exterior. The actual DtN pulled back and conjugated by sqrt(M), with the actual radial normal factor, must be bounded at the SAME terminal analytic weight, and its perturbation must be controlled in the appropriate order-one norm. The existing L2 combined-field inverse and strict-margin rotation estimate do not establish this exact-width norm. In addition the low radial Helmholtz modes require their actual outgoing boundary condition, not positivity of a Laplace model. Even such a complex propagation estimate would still need the full conjugate real-wall inverse, finite incidence controls and nonlinear flux application.

No failure of this missing estimate, no actual source singularity, and no physical pair nonexistence follows. This derivation gives a more precise executable continuation: prove the actual exterior DtN estimate in the regular spherical angular space for (G), then attempt its increasing-weight Green construction and the coupled real-wall derivative. It does not repeat the old scalar angular regularity countermodel or impose this method on the original full-class target.
