# C142 actual Green-kernel infinity bound — coordinator author research

This is a new author-side derivation to check, not an independent acceptance.
It concerns the actual single-mode exterior solution of the same fixed ellipsoid.
No new incident wave or freely chosen physical source is introduced.

Let f>0, 0<=alpha<1, z0>1 and a1=f z0. For real omega in S2 put
s(w,omega)=(omega1,sqrt(1-alpha w^2) omega2,sqrt(1-w^2) omega3).
For y on the actual ellipsoid Gamma let v=(y-c)/f, so |v|<=z0. Set

    w0=1/[16(1+z0)],
    H(w,omega,y)^2=s.s-2w s.v+w^2 v.v.

All dots are complex bilinear; omega and y are real parameters. The component
roots are the power-series roots at w=0. For |w|<=w0, ||s||<=2 and
|s.s-1|<=|w|^2. Hence

    |H^2-1| <= |w|^2+4|w|z0+|w|^2 z0^2 < 1/2.

Thus the root H with H(0)=1 is analytic on a common disk, has Re H>0,
|H|>=1/sqrt(2), and |H+1|>=1. This is uniform over all real omega and all y
on Gamma. Define

    Psi=f(H-1)/w,  Psi(0)=-omega.(y-c).

It is analytic at zero, and

    |Psi| <= f[|w|+4z0+|w|z0^2] <= 6 a1.

For positive real w small, rho=(f/w)H equals the positive Euclidean distance
|X(1/w,omega)-y|. This fixes its analytic outgoing branch. With q=kf,
Phi_k(x-y)=exp(ik rho)/(4pi rho), the *exact* normalized kernel is

    z exp(-iqz) Phi_k(X(z,omega)-y)
      = exp(ik Psi)/(4pi f H),  w=1/z.                 (G1)

The right side extends analytically to w=0 and is bounded by
sqrt(2) exp(6ka1)/(4pi f). For the source normal derivative,

    partial_nu_y rho = -(s-w v).nu_y/H,
    z exp(-iqz) partial_nu_y Phi_k
      = exp(ik Psi)/(4pi f H)
          [ik-w/(fH)] [-(s-w v).nu_y/H].              (G2)

Both expressions are analytic in w on a slightly larger common disk than
any closed disk |w|<=w0. Their y derivatives to each fixed finite order are
uniformly bounded by explicit rational combinations of f, z0, k and finitely
many fixed Gamma chart/normal derivatives, times exp(6ka1). There is no j
dependence. In particular they are holomorphic as H^(1/2)(Gamma)-valued
functions (one may first prove the uniform C1/Gamma-chart bound, then use
the continuous C1 -> H1 -> H^(1/2) embeddings on the fixed compact surface).

Suppose the actual normalized single-mode outgoing field u_j=r_j(z)Y_j(omega)
has been independently identified via its real radial Jost solution and
fixed-exterior uniqueness, with Dirichlet trace f_j=Y_j on Gamma. Let
t_j=partial_nu u_j be its *actual* weak Neumann trace. Use the complete
representation, with the sign checked against the chosen outward-from-material
normal and fundamental solution:

    u_j = D_Gamma f_j - S_Gamma t_j.                  (G3)

The fixed-domain outgoing inverse and a collar lift chi(z)Y_j supply

    ||f_j||H^(1/2)(Gamma)+||t_j||H^(-1/2)(Gamma)
       <= C_E sqrt(1+lambda_j).                      (G4)

Here C_E is the already-established fixed real exterior inverse/lift/trace
constant, not a norm of a continued field or a new unknown target estimate.
Actually prove G4 with the fixed metric and weak conormal estimate; do not
replace it by mere positive-problem solvability.

Choose omega_j real maximizing |Y_j|. L2(S2)-normalization gives
|Y_j(omega_j)|>=1/sqrt(4pi). Evaluate G3 at X(z,omega_j) on the real positive
tail, apply G1-G2 with the weak pairings, and divide by that lower bound.
It follows that z exp(-iqz)r_j(z) has a holomorphic extension to w=0,

    sup_{|z|>=1/w0} |z exp(-iqz)r_j(z)|
       <= C(f,z0,k,Gamma,C_E) sqrt(1+lambda_j).        (G5)

This uses both actual layers, no freely chosen source. The real direction
omega_j is only an evaluation point, not extra incidence. Its dependence on j
costs no inverse because the lower bound and kernel disk are uniform.

G5 supplies the outgoing germ around a common large circle. Only after this
may radial ODE continuation and the fundamental-group generator of
C\[-1,1] be used to prove single-valuedness; it does not assert trivial
monodromy for all radial solutions. Combined with actual factorial incident
coefficients and whole-degree angular bounds, its polynomial j-cost is enough
for the complete linear-exponential angular growth. All those other steps,
physical identification, phase correlation and the focal-disk accessible-wall
argument still need their full proofs.

The case alpha=0 is included directly in the kernel formulas. No continuity
argument in alpha and no removal of the focal disk is used here.
