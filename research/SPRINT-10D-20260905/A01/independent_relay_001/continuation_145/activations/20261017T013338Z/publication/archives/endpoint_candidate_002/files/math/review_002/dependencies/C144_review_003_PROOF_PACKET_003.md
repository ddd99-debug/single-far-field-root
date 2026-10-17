# Complete proof of the submitted T_actual_cycle_bound

AUTHOR_RESEARCH_REVIEW_READY, not independently accepted. The exact statement is STATEMENT_PACKET_003.md. This proof assembles020,024,028 with accepted002 as the fixed actual cone input, and writes the task weight (1+kappa) explicitly. It makes no forward-transfer claim. Full predecessors and their actual returns accompany the packet.

## 1. Actual data, real coordinates and the source boundary

Use the ONE fixed apex and oriented frame in the statement. A real orthogonal change preserves the complex bilinear Laplacian, the Hermitian gradient/area norms and the holomorphic volume form. Translation and rotation change the original planes to

    p_sigma(R+O xi)=exp(sigma i kappa delta.R)
                    exp(sigma i kappa (O^T delta).xi).

Keep these factors throughout; no new incident field is introduced. All calculations apply to each sigma with its corresponding kernel and actual full-sharp field.

The open real disk |X|<B lies in the physical fluid. At its boundary, values and jets are actual one-sided smooth exterior traces. These follow from fixed-obstacle exterior regularity in the supplied C048 foundation; neither an analytic D nor a simple interior spectrum is required. For a material contact A let n=(R-A)/B and let t_A be the circle tangent. Since the disk is empty and every contact is transverse, nu.t_A=0 and nu.n>0. The zero Dirichlet condition gives exactly

    F_U(A-R)=0,
    grad_X F_U(A-R)=q_sigma(A) Pi nu(A),
    G_U(A-R)=i q_sigma(A) nu(A).e.                     (P1)

In particular the second Cauchy trace is not set to0. For s=U-p the value at a material contact is -p, and its gradient/normal trace subtracts the full plane jet.

For a real Cauchy calculation one may extend these finite smooth exterior jets across the material boundary without choosing a new physical solution. In local coordinates with fluid r>=0, extend a C^m function to r<0 by sum_(j=1)^(m+1)c_j f(-j r), where the finite Vandermonde system sum c_j(-j)^ell=1, ell=0,...,m, matches the jets. Cutoffs and finitely many charts give a C^m extension, which can be made compactly supported on the real source plane. Choose m sufficiently large, for example m=8. This device supplies a real smooth Cauchy solution. No value of the extension outside E enters the cone calculation below; no Helmholtz equation inside D is assumed.

## 2. Complete real-Wick Cauchy formula

For omega in the real unit disk put

    s_omega=sqrt(1-|omega|^2),
    dmu=domega/(2pi s_omega), integral dmu=1,
    C_T=cosh(kappa T s_omega),
    A_T=C_T+kappa T s_omega sinh(kappa T s_omega).

The solution for real data F,G is

    W(X,T)=integral dmu [A_T F(X+T omega)
                  +T C_T(omega.grad F(X+T omega)+G(X+T omega))]. (P2)

This is partial_T of the WHOLE moving-disk displacement integral plus its velocity integral. For completeness, its kernel multiplier can be checked without a quoted characteristic-solvability theorem. For a real spatial frequency xi, write a=(i xi1,i xi2,kappa). Projection of the two hemispheres of S^2 gives

    integral dmu cosh(kappa T s_omega) exp(iT xi.omega)
       =(1/(4pi)) integral_(S^2) exp(T a.theta) dOmega.

Odd sphere moments vanish and the even normalized moment is

    (1/(4pi)) integral_(S^2)(a.theta)^(2j)dOmega
        =(a.a)^j/(2j+1).

For real a this follows by rotation and integrating theta3^(2j); the polynomial identity extends to complex a. Multiplying the exponential series by T therefore yields

    T sum_(j>=0) T^(2j)(kappa^2-|xi|^2)^j/(2j+1)!
       =sinh(T sqrt(kappa^2-|xi|^2))/sqrt(kappa^2-|xi|^2),

with the continuous value T at a zero square root. Hence(P2) solves

    W_TT-Delta_X W-kappa^2 W=0,
    W(X,0)=F(X), W_T(X,0)=G(X).

The smooth compact extensions justify Fourier inversion and differentiation; the displayed integral formula also gives the needed finite derivatives directly. If0<=T<=B and |X|<=B-T, then X+T omega is in E for every omega. The cone values and derivatives are consequently independent of the extension outside E.

The full differentiated integrand in W_T is

    (2kappa s_omega sinh(kappa T s_omega)
         +kappa^2 T s_omega^2 C_T)F
      +2 A_T omega.grad F+T C_T omega^T D^2F omega
      +A_T G+T C_T omega.grad G.

Using |omega|,s_omega<=1, integral dmu=1, and T<=B gives

    |W|<=exp(kappa B)[(1+kappa B)F0+B(F1+G0)],
    |grad_X W|<=exp(kappa B)[(1+kappa B)F1+B(F2+G1)],
    |W_T|<=exp(kappa B)[(2kappa+kappa^2 B)F0
          +2(1+kappa B)F1+B F2+(1+kappa B)G0+B G1].    (P3)

These are precisely the actual constants in the statement, with the last two bounds added to bound the full source gradient. Higher finite real derivatives can be computed from(P2), but no factorial estimate or uniform complex radius is inferred.

## 3. Match to the accepted actual field, not an independent loading

For |X|+T<B, the backward disk is compactly inside the open E. The original source field, with the original roots supplied by accepted002, is a smooth solution of the same Wick equation throughout that strict backward cone, with the actual initial F,G. It agrees with W by local uniqueness. One explicit proof for their zero-data difference w uses

    E_w(t)=1/2 integral_(|X-X0|<T1-t)
                (|w_t|^2+|grad_X w|^2+kappa^2|w|^2)dX.

Integration by parts and the shrinking lateral boundary give a nonpositive characteristic flux. The remaining mass term is2kappa^2 Re integral w bar(w_t), whose absolute value is at most2kappa E_w. Thus E_w'<=2kappa E_w and E_w(0)=0 imply w=0. Complex values are handled by their real and imaginary parts. This argument uses only a strict cone with an actual original-source gap.

At every positive-height lateral point, accepted002 has ALREADY paid a full holomorphic germ matched on the strict side. W and its required real-Wick derivatives are continuous up to that point by(P2). Taking limits from the strict cone identifies the value and derivatives with that SAME germ. The complex source derivatives there satisfy

    partial_(e1,e2)U=grad_X W, partial_e U=-i W_T.

Consequently(P3) bounds the actual |U| and |grad_v U| on the entire positive-height real-Wick cone by A0(U), A1(U). The same reasoning, or direct plane evaluation and subtraction, applies to p and s. Taking the finite maxima gives A0,A1 in the statement.

This also pays the one-sided limiting real traces used in choosing those constants. At a material contact, the real-Wick Taylor formula and(P1) give

    U_sigma(A+h(Y-A))
        =hB q_sigma(A)(nu.n+i nu.e)+O(h^2).

The scattered limit is -p_sigma(A). This trace fact neither supplies a germ at h=0 nor removes its plane term. No step here asserts that the arbitrary smooth extension is the actual field outside the strict cone.

## 4. Closed lifted Cauchy cycle, orientations and full two layers

Fix0<t<B/2 and tau=B-t. The closed source disk D_t={R+X+i t e: |X|<=tau} and a full neighborhood are already paid by accepted002. Initially use the target Y. The two disks and annulus in the statement form a closed cycle on r^2=(Y-v)^2. At r=+i epsilon the annular boundary is minus the positive disk circle; at r=-i epsilon it is plus the circle and cancels the negative disk. Angular endpoints theta=0,2pi identify with the same germ and root. Thus no angular or disk-rim side is omitted. The annulus's projected square root is the branch near tau; the field germ on it is the same glued source field, regardless of the kernel root.

Write bottom values F_t(V)=f(R+V+i t e), G_t(V)=partial_T f(R+V+i T e)|_(T=t). Then partial_e f=-i G_t. On a disk let s=sqrt(tau^2-|V|^2) and K=cosh(kappa s)/(2pi s). For either sigma,

    Phi_sigma(+is)-Phi_sigma(-is)=-iK.

The source normal derivative of this difference is partial_tau K, so the SUM of the two complete oriented disk forms is

    [F_t partial_tau K+K G_t] dV.                    (P4)

This includes the derivative layer and the C-anti-invariant root contribution. It is not a J-only formula.

On the annulus, rho=sqrt(tau^2+r^2), dV=r dr wedge dtheta and partial_e q=-2i tau. Substitution into the complete Green form gives

    alpha_sigma[f]=[-i tau F_t exp(sigma i kappa r)
                          (sigma i kappa r-1)/(4pi r^2)
                    +i G_t exp(sigma i kappa r)/(4pi)]dr wedge dtheta. (P5)

Both traces here are evaluated at the actual complex source. Since exp(z)(z-1)=-1+O(z^2) and F_t(rho e_theta)=F_t(tau e_theta)+O(r^2), the singular annular term integrates exactly to

    tau/(2pi epsilon) integral_0^(2pi) F_t(tau e_theta)dtheta.    (P6)

There is no r^(-1)dr residue; the remaining annular integral is O(epsilon) for this fixed paid collar. The G_t term vanishes in this particular annulus limit, but its disk term in(P4) remains.

Differentiation of the truncated moving-disk integral with epsilon held fixed has the additional rim term

    tau cosh(kappa epsilon)/(2pi epsilon)
            integral_0^(2pi) F_t(sqrt(tau^2-epsilon^2)e_theta)dtheta.

It differs from(P6) by O(epsilon). It cancels the divergent bare double-layer integral in(P4). The complete cycle limit is therefore

    partial_tau integral_(|V|<tau) K(tau,|V|)F_t(V)dV
          +integral_(|V|<tau) K(tau,|V|)G_t(V)dV.       (P7)

The derivative is of the full moving-disk integral. Rescaling V=tau omega makes all its weights integrable and recovers(P2) at the shifted source height.

For two sufficiently small positive epsilon values, the cycles are joined by changing epsilon through a compact positive interval. The two disk changes and the connecting annular faces have matching lifted boundaries; all sources stay in the already paid disk/collar and q is nonzero on this homotopy. On it

    d alpha=(f Delta Phi-Phi Delta f)dv1 wedge dv2 wedge dv3=0.

Stokes therefore makes their complete integrals equal. Thus(P7) is the value for any one sufficiently small fixed epsilon, not just a limiting formal expression. This homotopy concerns only this paid local cycle family; no unrelated period is discarded.

## 5. Full target-germ identity and original exterior compensation

Fix the lifted cycle at Y. Its compact source set has q nonzero on the cover. It consequently defines a holomorphic integral on some full three-complex-variable neighborhood of Y. At nearby real-Wick targets, move the explicit disk and annulus centers and tau slightly. At any one such target the old and moved cycles are connected by a small homotopy inside the paid source neighborhood with a positive kernel gap; complete Stokes identifies the integrals.

On an open strict-past real-Wick set near Y, (P7) is the actual Cauchy field by section3, now with source height t. The real-Wick slice is a maximal totally real three-plane. Equality on an open set of that plane identifies the full holomorphic germ, for example by three successive one-variable identity arguments. Hence

    I_(V_t)[U_sigma]=U_sigma,
    I_(V_t)[p_sigma]=p_sigma,
    I_(V_t)[s_sigma]=s_sigma.                         (P8)

This is an actual open-germ match, not equality only at Y or on Q. Its target radius is not estimated uniformly in t.

Choose a fixed physical sphere S_L enclosing D,K and so large that the bounded target neighborhood of Y lies in |y|<L/4. For v on S_L,

    |(y-v)^2-L^2|<=2L|y|+|y|^2<L^2.

Thus its physical kernel roots extend holomorphically throughout this target ball with no ambiguity. The actual exterior Green identities in the supplied C143002/C048 foundation give, first on real fluid targets inside the sphere and then by full holomorphic identity,

    I_(S_L)[s_sigma]=0, I_(S_L)[p_sigma]=-p_sigma,
    I_(S_L)[U_sigma]=-p_sigma.                        (P9)

The minus phase follows with the full sharp and corresponding incoming kernel, not conjugation at the same complex target. On the matched incoming open set the original Gamma_D identities are

    I_(Gamma_D)[s_sigma]=s_sigma,
    I_(Gamma_D)[p_sigma]=0,
    I_(Gamma_D)[U_sigma]=s_sigma.                     (P10)

Here the complete source traces are (-p_sigma,q_sigma-partial_nu p_sigma) for s and (0,q_sigma) for U. Equations(P8)-(P10) give the local replacement by S_L+V_t, with plane terms -p_sigma+p_sigma=0. At an original source incidence, the left side denotes its matched actual continued germ, not a reassigned principal evaluation. The same shell e correlates these data with q_K; no independent wall loading is used. This theorem does not extract a further incompatibility from that correlation.

## 6. Adaptive annulus with uniform actual value and gradient bounds

At the fixed t, choose a positive d_t whose closed rim collar is inside the already paid source neighborhood, after shrinking it if needed. On a slightly smaller such collar the full complex Hessians of the finite collection of actual fields have a finite common bound H_t, by holomorphy and Cauchy estimates. This compactness step occurs AFTER each source germ has been supplied by accepted002. Neither d_t nor H_t is asserted uniform as t tends to0.

Choose

    0<a_t<min(d_t/4,1/(1+H_t),1/(1+A1)),
    0<epsilon_t<tau/2, epsilon_t^2/tau<a_t/2,          (P11)

and, if needed, decrease epsilon_t to the small-cycle range of sections4-5. For the chosen square root,

    |sqrt(tau^2+r^2)-tau|
       =|r|^2/|sqrt(tau^2+r^2)+tau|
       <=epsilon_t^2/tau.

Every annular source is joined to its real-Wick rim point by that short straight complex segment within the actual collar. Integrating the Hessian along the segment yields |grad f|<=A1+1. Integrating this gradient gives |f|<=A0+1 by(P11). The source label is unchanged along the segment. The disks already have the sharper A0,A1 bounds from section3.

This choice controls actual values and first derivatives on every source face even if the needed source radius tends to0. It does not assert a uniform Hessian, analytic base norm or target radius. No target-dependent local sphere replaces this bounded cycle.

## 7. Full area, task norm and support

The two disks have total Hermitian area2pi(tau^2-epsilon_t^2). On the annulus, differentiating r=epsilon_t exp(i phi) gives

    v_phi=(i r^2/rho)e_theta,
    v_theta=rho e_theta', rho=sqrt(tau^2+r^2).

These vectors are Hermitian orthogonal, with lengths epsilon_t^2/|rho| and |rho|. The area density is epsilon_t^2. Integrating phi over an interval of length pi and theta over2pi gives EXACTLY2pi^2 epsilon_t^2. With epsilon_t<tau/2 and tau<B, the full area is bounded by2pi^2 B^2. Disk multiplicity is counted; no cancellation is used in this absolute source norm.

On the disks, |v|<=|R|+B. On the annulus, |rho|^2<=tau^2+epsilon_t^2 and t<B/2, so a conservative common support bound is |v|<=|R|+2B. Therefore

    integral_(V_t)((1+kappa)|f|+|grad f|)dA_H
       <=2pi^2 B^2[(1+kappa)(A0+1)+A1+1].             (P12)

The fixed physical sphere contributes the separate finite actual norm N_kappa(S_L;f). Adding it proves the compensated bound and support statement. Neither this absolute norm nor the annular area estimate bounds the separate singular disk integrals at Y; their exact full cancellation was paid in(P4)-(P7).

This proves precisely the submitted uniform actual support/source result and its local matched representation. No step transports the cycle across a later target divisor or supplies an h=0 ambient germ. The complete forward relative transfer, strict endpoint budget and T_QN remain outside the theorem.
