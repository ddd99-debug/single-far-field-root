# Vertex-centered inverse by a closed Green form

Round R002, role X1, RH_MODE=RETHLAS_ONLY. Author derivation; actual UTC tool reading during the calculation: 2026-10-16T07:33:07Z. This removes a path-legality obstruction. It does not prove nonlinear endpoint continuation.

## Statement and hypotheses

Let G_R be the actual local transverse fluid union of draft 010, with switch at 0. Let u be a real C-infinity Helmholtz solution on G_R, smooth to its two outer boundary arcs and to the vertex, with a common smooth jet there. Set c=k^2/4. The actual glued real phases meet this regularity by the previously read boundary-jet foundation.

There is an exact vertex-centered representation

    u(z)=Re T f(z),  T f(z)=sum_{l>=0}(-c)^l bar z^l I^l f(z)/l!,    (11.1)

where f is holomorphic on a sufficiently small G_R, I denotes a holomorphic primitive based at the boundary vertex, and all primitive paths remain in the true fluid. If u is flat with all derivatives at 0, f can be chosen flat with all derivatives. Thus neither star-shapedness about 0 nor an analytic Schwarz germ is needed for this representation.

## Legal paths with almost radial bounds

Retain the defining functions phi_j, their Hessian bound M, and the common inward vector e from draft 010. After shrinking R, grad phi_j(x) dot e>=eta/2 in B_R. Choose A>M/eta, increasing it if needed. For z in G_R, put r=|z| and

    gamma_z(t)=tz+A r^2 t(1-t)e,  0<=t<=1.                        (11.2)

Choose j with phi_j(z)>0. Hessian interpolation gives

    phi_j(tz)>=t phi_j(z)-(M/2)t(1-t)r^2.

The shift in (11.2) increases phi_j by at least
(A eta/2)r^2 t(1-t), as long as the shift stays in the fixed ball. Hence gamma_z(t) is in the SAME true fluid as z for 0<t<=1. When Ar<1,

    |gamma_z(t)| <= tr[1+Ar(1-t)] <= r,
    |gamma_z'(t)| <= r(1+Ar),
    |z-gamma_z(t)| <= (1-t)r(1+Ar).

These estimates hold even when a radial segment from 0 to z leaves the fluid. The domain is simply connected by draft 010. Primitives based at 0 are therefore well-defined by path integration and limits at the vertex. In particular, for a holomorphic f with weighted norm ||f||_(N,r)=sup_(G_r)|f(z)|/|z|^N,

    |I^l f(z)| <= (1+Ar)^(N+l) N!/(N+l)! |z|^(N+l) ||f||_(N,r)   (11.3)

for integer N>=0 and l>=1. To verify (11.3), use
I^l f(z)=integral_(gamma_z) (z-zeta)^(l-1) f(zeta) dzeta/(l-1)!
and the displayed path bounds, followed by the beta integral. For each fixed N,l the sharp radial bound is perturbed by 1+O(r), rather than lost completely.

## The closed Green form

For a complex parameter p define the entire kernel

    R_p(zeta,w)=sum_{n>=0} c^n(p-zeta)^n w^n/(n!)^2.

It satisfies partial_zeta partial_w R_p=-c R_p. On the real section w=bar zeta set

    theta_p[u] = R_p(zeta,bar zeta) u_zeta dzeta
                  +u(zeta) (partial_w R_p)(zeta,bar zeta) dbar zeta.

Direct differentiation gives

    d theta_p[u]
      = (u partial_zeta partial_w R_p
           -R_p partial_zeta partial_bar_zeta u) dzeta wedge dbar zeta
      =0.

Thus its integral depends only on endpoints in G_R, including the limit at 0. Define

    A u(p)=u(0)+2 integral_0^p theta_p[u].                        (11.4)

The dependence of the integrand on p is holomorphic. At the moving endpoint,

    R_p(p,bar p)=1,  partial_w R_p(p,bar p)=0.

Differentiating the integral locally therefore gives partial_bar_p A u=0. This proves that f=A u is holomorphic, using only true-fluid values of u and its first derivatives. Its normalization is f(0)=u(0), which is real.

The kernel and all its parameter derivatives are bounded on a small product ball. Formula (11.4), its differentiated forms, and the paths (11.2) show that a smooth flat u yields a holomorphic f flat with all derivatives. For a general smooth u they similarly give the finite smooth vertex jets. No analyticity of those jets is assumed.

## Exact inversion

For holomorphic f smooth at the vertex, define

    F_f(z,w)=sum_{l>=0}(-c)^l w^l I^l f(z)/l!.

The path bounds imply local uniform convergence with derivatives. We have
partial_z partial_w F_f=-c F_f. Therefore V f=Re F_f(z,bar z) is a real Helmholtz solution.

We first prove A(V f)=f when f(0) is real. Complexify the preceding closed form on G_R times its conjugate domain. For its F_f contribution, deform a path from (0,0) to (p,bar p) first along w=0 and then along z=p. The first part contributes f(p)-f(0), because R_p(z,0)=1 and F_f(z,0)=f(z). The second part contributes zero because partial_w R_p(p,w)=0.

For the conjugate contribution
F_f^*(z,w)=sum_l (-c)^l z^l I_w^l bar f(w)/l!,
the same path contributes zero: F_f^*(z,0)=bar f(0) is constant, and again the vertical contribution vanishes. These deformations are justified on the simply connected product domain; paths on w=0 or z=0 are limits of interior paths. Smoothness at the vertex makes their omitted end pieces tend to zero. Since V f=(F_f+F_f^*)/2 and V f(0)=f(0), (11.4) gives A(V f)=f.

It remains to justify injectivity of A on real solutions. Suppose A h=0. Then h(0)=0. Parameter differentiation of (11.4) gives

    0=h_z(p)+integral_0^p[
         (partial_p R_p)h_z dz
           +h (partial_p partial_w R_p)dbar z].

On |p|,|z|<=r, the two kernel factors are bounded respectively by C c r and C c, for c r^2 bounded. The legal path length is at most r(1+Ar). Let M_r=sup_(G_r)|grad h|. Since h(0)=0, the same paths give sup_(G_r)|h|<=2r M_r. The last identity therefore yields

    |grad h(p)| <= C' c r^2 M_r.

Taking the supremum and shrinking r until C'c r^2<1 proves M_r=0 and h=0. Apply this to h=u-V(Au). Both terms are real Helmholtz solutions smooth at 0 and A h=0, so (11.1) follows.

For the imaginary-part convention in drafts 006--008, replace f=A u by i A u: then u=Im T(i A u). The actual switch phases vanish at 0, so both holomorphic data are normalized to zero there.

## Consequence for the nonlinear actual pair

Both actual phases now have a SAME vertex-centered holomorphic representation on the SAME true fluid union,

    u=Im T f,  v=Im T g,

with legal primitives and no shifted-basepoint jet contamination. Both complete actual zero arcs satisfy exactly

    Im T f(gamma_j(s))=Im T g(gamma_j(s))=0,  j=1,2.               (11.5)

The almost-radial primitive estimate preserves the leading weighted integral constants used in drafts 007--008 up to an O(r) error. This is a genuine repair of their legal-domain issue.

However, (11.5) does not yet give holomorphic Schwarz functions for the smooth gamma_j, a convergent analytic reference pair, or the two eliminated flat equations. The first unpaid nonlinear line is extracting such a coercive coupled equation directly from the two unknown smooth complete zero arcs, without assuming endpoint analyticity.

## Dependencies, scope and reproducibility

The only geometric input is draft 010. The transform and inverse above are proved here by differentiation, path independence, a product-domain deformation, and a small-radius gradient estimate. Native search 010 and web 007 were diagnostic and supplied no theorem used in this proof. Check all signs against partial_z partial_bar_z u=-c u and the displayed plus sign in theta_p[u]. No numerical computation or verifier is claimed.

