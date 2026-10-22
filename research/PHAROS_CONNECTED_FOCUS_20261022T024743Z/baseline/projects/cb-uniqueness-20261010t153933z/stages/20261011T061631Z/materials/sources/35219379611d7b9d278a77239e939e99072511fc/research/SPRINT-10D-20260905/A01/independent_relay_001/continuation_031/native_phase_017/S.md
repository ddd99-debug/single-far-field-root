# Complete plane-insertion range at a nonconstant-phase physical two-ball base

This is a standalone first-order physical bridge, NOT a nonlinear counterpair for the original fixed-plane problem.

Normalize k=1 and d=e_z. Write j_l,y_l for spherical Bessel functions, H_l=j_l+i y_l, and P_l for Legendre polynomials with P_l(1)=1. Set
T=(-15+sqrt(160*pi^2-375))/4, a=-pi+sqrt(pi^2+T), b=a+2*pi,
phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a).
For real u, v=1/10, zeta=u+i v and real chi define
U0=e^(i chi)(phi_0+zeta phi_3 P_3),
q0=e^(i chi)(-i H_0(a)j_0-i zeta H_3(a)j_3 P_3),
s0=e^(i chi)(i j_0(a)H_0+i zeta j_3(a)H_3 P_3).
The radial functions in these field expressions are evaluated at r=|x| and the polynomials at mu=x_z/r. Then q0 is globally entire Helmholtz incidence; s0 is outgoing, nonzero and smooth outside the smaller ball; U0=q0+s0 vanishes on both whole spheres r=a,b. Both balls are admissible and share this nonzero scattered field for this auxiliary incidence. The two complex normal derivatives of U0 are nowhere zero on their real spheres.

Let p(x)=exp(i x_z), with coefficient EXACTLY one. The plane-insertion range problem asks for real C-infinity normal velocities h_a,h_b on the two spheres and a Helmholtz field W=p-q0+S on r>a, smooth to r=a, with S outgoing, such that on the WHOLE spheres
W(a)=-h_a partial_r U0(a), W(b)=-h_b partial_r U0(b).

(i) For u=0 this range problem has no solution for any overall phase chi, even if arbitrary nonaxisymmetric smooth real velocities are allowed.
(ii) There exist u_* strictly between .08 and .09 and chi_* for which it has a solution with axisymmetric real smooth velocities. In fact both velocities are entire functions of the complex variable mu, real on [-1,1]. The solution uses the full untruncated plane and a genuine outgoing S. Its existence follows from an all-mode inverse, a uniformly invertible finite core plus rigorously bounded infinite tail, and an exact sign-changing compatibility determinant.
(iii) For u=0 and for every u in [.08,.09], the full axisymmetric range equation stated in the proof has exactly one bounded-coefficient candidate for each of the two incident-phase forcing columns after rows 0,1,2 are omitted. Row 0 is exactly redundant. Compatibility of the remaining rows is exactly a real 2 by 2 matrix condition. No finite section is equated with the infinite system.

Rotating and scaling these conclusions yields the same assertion for any of the original fixed k>0,d: radii a/k,b/k, coordinate mu=d dot x/|x|, plane exp(ik d dot x), normal velocities scaled by 1/k. No change in its coefficient is made.

Limit: the incidence q0 is auxiliary. A tangent solution is neither a nonzero-parameter two-wall continuation nor the coefficient-one-plane endpoint. No full-class uniqueness or original counterpair is asserted.
