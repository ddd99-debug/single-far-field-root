# General rational first resonance — working derivation

Execution backend: PHAROS. 2026-10-21. AUTHOR_UNVERIFIED; no fact claimed.

Let alpha=pi*p/q, gcd(p,q)=1, 0<p<q. Choose periodic normal frame with first actual wall tangent ray e1 and common-fluid sector 0<theta<alpha. The inward-fluid normals are eta1=e2 and -eta2=sin(alpha)e1-cos(alpha)e2, so their angle is pi-alpha. Put e1'=-kappa1 T+tau e2, e2'=-kappa2 T-tau e1. Walls are z=t ell_j+f_j(s,t) eta_j, ell_1=e1, ell_2=cos(alpha)e1+sin(alpha)e2, eta_j=J ell_j. Own fluids are the positive side of wall 1 and negative side of wall 2. Their union comprises the common fluid sector and the two individual-fluid sectors; the opposite sector of angle alpha is common material. Only the local common-fluid sector is identified with E.

For rho=kappa1*x+kappa2*y, h=1-rho, D=partial_s-tau*J and beta=D rho, W=sqrt(h)U has exact finite-jet operator
Delta_perp + D(h^-2 D)+k^2+|kappa|^2/(4h^2)+(D beta)/(2h^3)+5 beta^2/(4h^4).
Its degree-j part outside Delta_perp is
L_j=(j+1)rho^j D^2+j(j+1)rho^(j-1)beta D
 +delta_j0*k^2 +(j+1)|kappa|^2 rho^j/4
 +j(j+1)rho^(j-1)D beta/4
 +5(j-1)j(j+1)rho^(j-2)beta^2/24,
with nonexistent terms at j=0,1 omitted.

For a first real origin n, q divides n and W_n=a H_n. All nonresonant sections are fixed by the full PDE and both wall substitutions; the first compatibility is at degree n+q. Define its residual T=b2-cos((n+q)alpha)b1 - (P(ell2)-cos((n+q)alpha)P(ell1)), where P is the canonical inverse-Laplacian particular polynomial and b_j are the full required wall values. This convention fixes every sign below.

Put sigma=cos(n alpha), epsilon=(-1)^p, epsilon_N=sigma epsilon and (n+1)_r=product_{j=1}^r(n+j). The maximum derivative order of T is q-1. The provisional principal coefficients derived by angular Green identities and finite differences are:

q=2t: [a^(q-1)]T = (-1)^(t-1)*epsilon_N*n*tau/[4^(t-1)*(n+1)_(q-1)].

q=2t+1: let c_j=f_j''(s,0). Then
[a^(q-1)]T = (-1)^t*epsilon_N*n/[2*4^t*(n+1)_(q-1)]
 *[c1-epsilon*c2-epsilon*sin(alpha)*kappa1-(1-epsilon*cos(alpha))*kappa2].

The even case projects the one-twist perturbation of the pure radial chain onto sin(N theta), N=n+q. With c_r=(-1)^r/[4^r*r!*(n+1)_r], its final projected coefficient is
2n*J*sum_{j=0}^{t-1}(-1)^(t-1-j)c_j/product_{r=j+1}^{t-1}((n+2r)^2-N^2),
J=integral sin(N theta)cos(n theta)dtheta=N/[2t(n+t)]. The sum equals
(-1)^(t-1)*t*(n+t)/[4^(t-1)*(n+1)_(2t-1)].

The odd case has only one quadratic-wall insertion or one degree-one metric insertion in its highest derivative. If b_j=c_j/2 and M=b1-epsilon*b2, its projected compatibility is
(-1)^t*n*N/[4^t*(n+1)_(2t)]
 *[M-(epsilon*sin(alpha)*kappa1+(1-epsilon*cos(alpha))*kappa2)/2].
The ray-difference residual is epsilon_N/N times that projection.

Checks: q=2 reproduces the tau coefficient of e134/5c672 under the explicit frame conversion; q=3 with kappa1=-K,kappa2=tau=0 gives -sigma*n*sin(alpha)*(K-delta)/[8(n+1)(n+2)], the exact normalization of f240.

Next carrying question: find a uniform geometric consumer beyond these principal-symbol formulas. A promising test is circular planar radial walls through order q: the gauged PDE is Delta+k^2+(1+Kx)^-2*(partial_s^2+K^2/4). Its first residual may factor into half-integer spectral factors for all q; this is a conjectured internal step, not an accepted result. All old resonant amplitudes and their forcing must remain in the general theorem.
