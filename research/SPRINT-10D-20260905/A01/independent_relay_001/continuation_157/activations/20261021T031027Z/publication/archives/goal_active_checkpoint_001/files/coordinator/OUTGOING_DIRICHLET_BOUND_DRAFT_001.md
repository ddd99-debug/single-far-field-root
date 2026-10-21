# Author-research input: outgoing Dirichlet residual certificate

Status: NOT independently verified; proposed derivation within the same actual-trace
certificate route, not permission to switch the target or assume a positive margin.

Take an exactly defined outgoing finite-source approximation v_h with all source
points strictly inside the original K, at the actual kappa. Let u_h=p+v_h and
g=u_h|Sigma. The error w=u_h-U_K is outgoing, solves Helmholtz throughout the true
exterior, and has boundary trace g. Its unknown q=partial_nu w is not freely chosen.

Use the exterior Morawetz-Ludwig identity in scom.pdf Lemma 2.5, with alpha=1 in
dimension three. The outer-sphere term tends to zero for this outgoing error.
Writing a=x.nu>=r_*, |x|<=Rmax, tangential gradient t=grad_Sigma g, the identity
has boundary quadratic

Q=a|q|^2+2Re[(x_T.t+(1-i*kappa*|x|)g) conjugate(q)]
  +a(kappa^2|g|^2-|t|^2).

The cross-term conjugation should be rechecked directly against (2.15)/(4.11);
the following norm estimate is unaffected by the sign of i. Exterior positivity
gives integral Q<=0, hence with G=||g||_2, T=||t||_2, X=||q||_2,

r_* X^2 <= 2 B X+Rmax T^2,
B=Rmax T+sqrt(1+(kappa Rmax)^2)G.

Consequently X <= [B+sqrt(B^2+r_* Rmax T^2)]/r_*.
This needs a fully stated regularity/limiting argument, but K and the finite-source
residual are smooth and the entire exterior error is the actual Dirichlet solution.

For a target x0/rho separated from Sigma by delta>0, full exterior Green gives
w=Dg-Sq. Therefore the elementary pointwise bound is

|w(x0/rho)| <= sqrt(area(Sigma))/(4pi) *
  [(kappa/delta+1/delta^2)G + X/delta].

No original layer source is deleted: Dg and Sq are both retained. This replaces
principal-value residual quadrature by a rigorous continuous H1 bound on the
boundary error of the same PDE approximation. It does not pay that H1 bound or
the final positive observation margin. Any finite MFS/collocation fit is only
exploration until continuous geometry, derivatives, rounding, tail and parameter
variation are certified.

An exact six-face parametrization of Sigma is
y(u,v)=s(u,v)(1,u,v), plus signed/permuted faces, u,v in[-1,1],
s^2=2/[b+sqrt(b^2+4a)], a=1+u^4+v^4, b=1+u^2+v^2.
This may support a finite analytic interpolation remainder or interval cover;
the cover, complex branches and all derivative bounds must actually be supplied.
No unknown analytic strip or arbitrary uniform inverse may be presumed.

This is an entry candidate only. If useful, explicitly instantiate it at the
original B0 (or a genuine positive-width subbox), not at a sphere or a new shape.
