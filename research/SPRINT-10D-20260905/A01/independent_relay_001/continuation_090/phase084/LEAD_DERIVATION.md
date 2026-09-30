# Lead independent moving-base derivation — AUTHOR_RESEARCH

Recorded 2026-09-30T09:47:34.363Z. Fixed original k,d,p, all complete walls and actual outgoing feedback. No stationary hypothesis.

For X_g(x)=x+g(x)nu0(x), put e=nu0 composed X_g inverse, a=e dot nu_g, b=e-a nu_g, eta=h composed X_g inverse. The affine graph path has material velocity V=eta e=w nu+tau, w=a eta, tau=b eta and material acceleration ZERO. The Euler second trace is

z=2w Lambda_g(w q)+q[H w²+2tau dot grad_Gamma w-II(tau,tau)].

Derivation: differentiate U_t(X_t)=0 twice: z=-2V dot grad v-D²U[V,V], with v=-wq. On the zero wall U_nunu=-Hq, D²U[tau,nu]=tau dot grad q, D²U[tau,tau]=qII(tau,tau). Tangential grad q terms cancel exactly. A general nonaffine path adds -q A dot nu.

Pair z with the ACTUAL reciprocal kernel K_g(theta,y)=normal derivative of the same-geometry testing-plane total field. The kernel is bilinear, not conjugated; testing illumination is no extra matching data. The h-gradient term is

 integral 2Kqa eta b dot grad eta = - integral div_Gamma(Kqab) eta²

on the entire closed wall, component by component. Thus

 D²S(g)[h,h](theta)=2 <Lambda_g(qa eta),Ka eta>_bilinear + integral W_g,theta eta²,
 W=Kq(Ha²+2b dot grad a-II(b,b))-div_Gamma(Kqab).

The area Jacobian is inside this divergence when pulled back: div0[J ((Kqa) composed X_g) (DX_g)^(-1)b]. Dropping J or b is invalid. Uniform C1 q,K,a,b, bounded curvature and uniform full Lambda:H1/2->H-1/2 yield a frequency-independent H1/2 squared bound. No q division, stationary or phase assumption.

Proposed complete uniform route: m=6,alpha=1/2 safe smooth graph ball, tubular ambient diffeomorphism identity near enclosing sphere. Pullback variational form on fixed fluid has A_g-A0 bounded by C||g||C1; fixed A0 invertibility and a norm-small inverse series give uniform H1. Whole-boundary H1/2 lifts give full DtN bound. A finite-order boundary H4 estimate from tangential difference quotients and normal ellipticity gives q,K in H5/2(surface), hence C1,beta for beta<1/2. Uniform C6 safety controls coefficients through needed W3,infinity. H1/2 pullback equivalence follows local Slobodeckij double integrals and uniform Jacobians. Integrate actual C2 far-field response along g+th.

First proof obligation: complete finite-order uniform regularity/inverse details and independent checking, not a free residual inverse. Even success proves no actual -R solvability or useful numerical value of C.
