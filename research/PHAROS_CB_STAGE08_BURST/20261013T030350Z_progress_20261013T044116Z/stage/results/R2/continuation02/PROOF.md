# R2 continuation02 — transport recovery and complete q=3 comparison

Exposed nonauthor reconstruction, author-unverified. No native submission or verdict. The incomplete continuation01 body is preserved. This is the same Stage08, home, account and model, with no replacement wall-clock cutoff.

## 1. First independently reconstructed formulas

Write zeta=sin(alpha)=sqrt(3)/2, epsilon=cos(3alpha), cos(alpha)=-epsilon/2, n in 3N, sigma=cos(n alpha), R^2=X^2+Y^2, H_j=Im(X+iY)^j, C_j=Re(X+iY)^j. Set v1=(1,0), v2=(cos(alpha),zeta), w1=(0,1), w2=(-zeta,cos(alpha)). For a polynomial of degree n+3 let D_n P=P(v2)/sigma-epsilon P(v1).

For L=aX+bY use the particular inverses

    I_H=R^2(a H_(n+1)-b C_(n+1))/(8(n+2))
          +R^4(a H_(n-1)+b C_(n-1))/(16(n+1)),
    I_C=R^2(a C_(n+1)+b H_(n+1))/(8(n+2))
          +R^4(a C_(n-1)-b H_(n-1))/(16(n+1)).

Indeed Delta(R^(2j)H_l)=4j(l+j)R^(2j-2)H_l, and the usual product-to-sum identities give Delta I_H=L H_n and Delta I_C=L C_n. Direct evaluation, rather than an inferred symmetry, gives

    I_H(v1)=-bn/[16(n+1)(n+2)],
    I_H(v2)/sigma=n(a zeta-b cos(alpha))/[16(n+1)(n+2)],
    I_C(v1)=(3n+4)a/[16(n+1)(n+2)],
    I_C(v2)/sigma=(3n+4)(a cos(alpha)+b zeta)/[16(n+1)(n+2)].

Consequently B1 equation (4.3) is exactly

    D_n I_H=-n zeta K(a,b)/[16(n+1)(n+2)],
    D_n I_C=(3n+4)zeta T(a,b)/[16(n+1)(n+2)],
    K(a,b)=-a-2 epsilon zeta b,  T(a,b)=b-2 epsilon zeta a.

The n and 3n+4 factors are different and both survive the final residual.

For E_n=R^2 C_n-C_(n+2)+2 epsilon zeta H_(n+2), the normal derivative on a unit ray equals the angular derivative. Since sin(n alpha)=0, cos(2alpha)=-1/2 and sin(2alpha)=-epsilon zeta,

    E_n(v1)=E_n(v2)=0,
    partial_w1 E_n(v1)=2 epsilon zeta(n+2),
    partial_w2 E_n(v2)=-2 epsilon zeta(n+2)sigma.

This reconstructs the opposite signs in B1 (2.2). The full wall elimination, coefficient expansion, gauge and physical consumer follow below.

## 2. Reading boundary at recovery

The saved continuation01 ledger predates parts of its own mathematical body. Its final body, not the stale ledger, is the evidence of what was actually written before request 980befaa-ed16-43a3-9ba4-b12150a9ed55 failed. No continuation01 REVIEW.md exists. No completed whole q=3 verdict is inferred from that failed transport. Exact old-versus-new exposure is recorded separately in SOURCE_LEDGER.md.

## 3. Quantifiers, exact operator and the two nonresonant sections

Fix k>0 and d in S^2 before selecting two original obstacles satisfying PROBLEM. Let E be their unbounded common exterior. The additional geometry in this comparison is an entire smooth embedded closed transverse curve C in Gamma1 intersect Gamma2 intersect boundary(E), with constant common-fluid sector angle alpha in {pi/3,2pi/3}. Parametrize C by arclength s modulo L. With original material-to-fluid normals nu_i, the periodic wall frame is

    e2=nu1, e1=(nu2+cos(alpha)nu1)/zeta,
    gamma''=kappa1 e1+kappa2 e2,
    e1'=-kappa1 gamma'+tau e2, e2'=-kappa2 gamma'-tau e1.

Both complete original walls have local fiber graphs t v_i+f_i(s,t)w_i with w_i the positive ninety-degree rotation of v_i. Their material-to-fluid normals on C are w1 and -w2. Write f_i=b_i t^2+c_i t^3+d_i t^4+O(t^5), with factorials thus absorbed into b_i,c_i,d_i. There is no planarity, nonzero curvature, zero twist, matched jet, analytic-wall or material nonresonance hypothesis.

Set rho=kappa1 X+kappa2 Y, h=1-rho, J=-Y partial_X+X partial_Y, D=partial_s-tau J and beta=D rho. For a sufficiently small tube h>0. Its metric and scalar Laplacian are

    h^2 ds^2+(dX-tau Y ds)^2+(dY+tau X ds)^2,
    Delta=Delta_perp-(kappa.grad_perp)/h+h^(-1)D(h^(-1)D).

For W=h^(1/2)U, direct differentiation using D h=-beta gives

    (Delta_perp+D(h^(-2)D)+V)W=0,
    V=k^2+|kappa|^2/(4h^2)+(D beta)/(2h^3)+5 beta^2/(4h^4).       (3.1)

For example the longitudinal conjugation is h^(-2)D^2+2 beta h^(-3)D plus the last two displayed scalar terms. This checks their signs without a formal coordinate analogy. Equation (3.1) is used on finite one-sided jets only. Section 7 below pays that physical entrance.

Let n be the least nonidentically zero normal degree of any nonzero real phase, or of U itself. Then n in 3N and W_n=A H_n. Put

    V0=k^2+|kappa|^2/4, V1=(|kappa|^2 rho+D beta)/2,
    r1=(b1 cos(alpha)-b2)/zeta, r2=(b1-b2 cos(alpha))/zeta,
    S_n=-n b1 C_(n+1)+n r1 H_(n+1),
    J_A=A''+(V0-n^2 tau^2)A,
    Z_A=n(2 tau A'+tau' A).

The degree count in (3.1), with both complete wall substitutions, gives

    W_(n+1)=A S_n,
    Delta_perp W_(n+2)=-J_A H_n+Z_A C_n.                       (3.2)

Indeed D^2(AH_n)=(A''-n^2 tau^2 A)H_n-Z_A C_n. At the two rays, with sigma1=1 and sigma2=sigma,

    S_n(v_i)=-n sigma_i b_i,
    partial_wi S_n(v_i)=n(n+1)sigma_i r_i.

Set t_i=-n c_i-n(n+1)b_i r_i and

    T1=-epsilon(t2+t1/2)/zeta, T2=epsilon(t1+t2/2)/zeta,
    T_n=t1 C_(n+2)+T1 H_(n+2).

The exact solution of (3.2) with the required two wall values is

    W_(n+2)=-J_A R^2 H_n/[4(n+1)]+A T_n+Z_A E_n/[4(n+1)].    (3.3)

Delta E_n=4(n+1)C_n and E_n vanishes on both rays by section 1. The harmonic trace map at n+2 is invertible. Hence (3.3) omits no independent amplitude. Its normal derivatives are

    partial_wi W_(n+2)(v_i)/sigma_i
      =-n J_A/[4(n+1)]+(n+2)Ti A
        +sign_i epsilon zeta(n+2)Z_A/[2(n+1)],                (3.4)
    sign1=+1, sign2=-1.

The beta^2 term in (3.1) starts at transverse degree two; it cannot contribute to Delta W_(n+3), which uses PDE degree n+1. This is a degree exclusion, not a discarded term in the full equation.

## 4. Complete wall composition and its exact subtraction

Let B_i be the required value of W_(n+3)(v_i). Its complete wall condition is

    B_i=-n sigma_i d_i A-c_i A partial_wi S_n(v_i)
        -b_i partial_wi W_(n+2)(v_i)
        -(b_i^2/2)A partial_wi^2 S_n(v_i)
        -(b_i^3/6)A partial_wi^3 H_n(v_i).                    (4.1)

The sole other candidate at this degree is b_i c_i partial_wi^2 H_n, which vanishes on each ray. Harmonicity and homogeneity give partial_wi^2 S_n=n^2(n+1)b_i sigma_i and partial_wi^3 H_n=-n(n-1)(n-2)sigma_i. Therefore the individual values, before any cancellation, are

    B_i/sigma_i=-n d_i A-n(n+1)c_i r_i A+n b_i J_A/[4(n+1)]
        -(n+2)b_i Ti A-n(n^2+3n-1)b_i^3 A/3
        -sign_i epsilon zeta(n+2)b_i Z_A/[2(n+1)].           (4.2)

Define

    delta=2(b2-epsilon b1)/zeta, e=b1+epsilon b2,
    E_c=c2 r2-epsilon c1 r1, E_3=b2^3-epsilon b1^3,
    F_b=epsilon b1 r1^2-b2 r2^2,
    Lambda=24[(d2-epsilon d1)-E_c-E_3].

Expanding r1,r2, and using zeta^2=3/4, yields 3F_b=-E_3. Also

    b2 T2-epsilon b1 T1=-epsilon r1 t1+r2 t2
                        =-n E_c+n(n+1)F_b.

Thus the A part of B2/sigma-epsilon B1 is

    -n(d2-epsilon d1)-n(n+1)E_c
     -(n+2)[-n E_c+n(n+1)F_b]-n(n^2+3n-1)E_3/3
      =-n[(d2-epsilon d1)-E_c-E_3]=-n Lambda/24.

The radial term is n zeta delta J_A/[8(n+1)]. Crucially the two opposite E_n derivatives contribute their SUM after the resonant trace subtraction, giving

    B2/sigma-epsilon B1
      =n zeta delta J_A/[8(n+1)]-n Lambda A/24
           +zeta(n+2)e Z_A/[2(n+1)].                        (4.3)

This is exactly B1 (3.2), including its last sign. Put N_n=8(n+1)(n+2)/(n zeta), g_n=(n+1)(n+2)/(3zeta). The fully expanded normalized wall trace is consequently

    N_n(B2/sigma-epsilon B1)
       =(n+2)delta[A''+(V0-n^2 tau^2)A]-g_n Lambda A
          +4(n+2)^2 e(2 tau A'+tau' A).                     (4.4)

Formula (4.4) is the exact term to subtract; treating E_n as though its normal derivatives agreed would change the e terms and break the degree cancellations.

## 5. Complete PDE trace and coefficient-by-coefficient comparison

Define curvature contractions

    K=-kappa1-2 epsilon zeta kappa2,
    T=kappa2-2 epsilon zeta kappa1.

If beta=beta1 X+beta2 Y, then beta1=kappa1'-tau kappa2 and beta2=kappa2'+tau kappa1. For any linear form L=aX+bY, J L=bX-aY and the section 1 maps satisfy K(JL)=-T(L), T(JL)=K(L). Hence

    K(beta)=K'+tau T, T(beta)=T'-tau K,
    K(D beta)=K''+tau' T+2 tau T'-tau^2 K.                  (5.1)

The complete PDE source for Delta W_(n+3), with no longitudinal derivative of W_(n+2) able to enter at this degree, is

    -(D^2+V0)(A S_n)
    -{2rho A''+2beta A'+[(|kappa|^2/2-2n^2 tau^2)rho
                                      +(D beta)/2]A}H_n
    +{4n tau rho A'+2n(tau' rho+tau beta)A}C_n.             (5.2)

For the first term its harmonic inverse is -R^2(D^2+V0)(A S_n)/[4(n+2)]. The extension of the trace functional to S_n has

    D_n S_n=-n zeta delta/2,
    D_n J S_n=2n(n+1)zeta e,
    J^2 S_n=-(n+1)^2 S_n.

Use

    D^2(A S_n)=A''S_n+2A'(S_n'-tau J S_n)
       +A(S_n''-tau'J S_n-2tau J S_n'-(n+1)^2tau^2 S_n).

After multiplying the inverse trace by N_n, its full contribution is

    R_S=(n+1){delta A''+[2delta'+8(n+1)tau e]A'
       +[delta''+4(n+1)tau'e+8(n+1)tau e'
                  -(n+1)^2tau^2delta+V0delta]A}.            (5.3)

In particular N_n/[4(n+2)]=2(n+1)/(n zeta) fixes every coefficient. This independently reconstructs B1 (4.6), not only its highest derivative.

Apply the distinct section 1 inverse traces to the H_n and C_n terms in (5.2). Their normalized contributions separately are

    R_H=K A''+(K'+tau T)A'
      +[(|kappa|^2/4-n^2tau^2)K
                  +(K''+tau'T+2tau T'-tau^2K)/4]A,
    R_C=2(3n+4)tau T A'
                    +(3n+4)(tau'T+tau T'-tau^2K)A.         (5.4)

Their sum is exactly B1 (4.7). At degree n+3, the harmonic correction has zero D_n trace, so the full necessary equation is R_S+R_H+R_C minus (4.4). The coefficient inventory after that subtraction is

| Term in the residual | Coefficient |
|---|---|
| A'' | K-delta |
| A' | K'+2(n+1)delta'+(2n+3)tau(3T-8e) |
| A, curvature/frequency | (|kappa|^2(K-delta)+K'')/4-k^2delta |
| A, delta'' and fourth/cubic wall data | (n+1)delta''+g_n Lambda |
| A, tau'T | 3n+17/4 |
| A, tau T' | 3n+9/2 |
| A, tau'e | -4(2n+3) |
| A, tau e' | 8(n+1)^2 |
| A, tau^2 K | -(n^2+3n+17/4) |
| A, tau^2 delta | -(n^2+3n+1) |

For example the A' tau e coefficient is 8[(n+1)^2-(n+2)^2]=-8(2n+3), and the A tau^2delta coefficient is -(n+1)^3+n^2(n+2)=-(n^2+3n+1). These are precisely the cancellations which require (4.4).

Set nu_n=n+3/2 and

    P=K-delta,
    F=delta'+tau(3T-8e),
    H=Lambda+3zeta[8tau e'-(K+delta)tau^2],
    C=(|kappa|^2 P+P''-delta'')/4-k^2delta
                              -tau'T/4+4tau e'+(delta-9K/4)tau^2.

The inventory becomes, with no residual term,

    P A''+[P'+2nu_n F]A'+[C+nu_n F'+g_n H]A=0.             (5.5)

To check the less immediate zero-order recombination: the delta'' coefficient is -1/2+nu_n=n+1; that of tau'T is -1/4+3nu_n=3n+17/4; that of tau e' is 4-8nu_n+8(n+1)(n+2)=8(n+1)^2; and those of tau^2K and tau^2delta are -9/4-(n+1)(n+2) and 1-(n+1)(n+2). This establishes exact agreement with all four B1 coefficients P,F,C,H.

The preserved angular integral residual of R2 continuation01 is -epsilon n(n+3)zeta/[8(n+1)(n+2)] times (5.5). Its factor is nonzero and independent of s. At tau=0, kappa1=-K, kappa2=0, set c_i(native)=2b_i, beta_i(native)=6c_i, lambda_i(native)=24d_i; the accepted f240 definitions have R_i(native)=-2r_i. Their Lambda is exactly the one above, and (5.5) reduces to its statement (S2), including -k^2delta and (n+1)delta''. This is a checked overlap, not an invocation of the planar statement for twisted geometry.

## 6. Gauge, endpoint state and both B1 all-degree comparisons

Assume for this section that P is nowhere zero on C; either constant sign is allowed. For the companion state (A,A'), its trace is -P'/P-2nu_n F/P. Therefore

    det M_n=exp[-2nu_n I], I=integral_0^L F/P.              (6.1)

Let phi'=F/P, phi(0)=0, and put b=exp(nu_n phi)A. Direct substitution of A=exp(-nu_n phi)b into (5.5) yields

    (P b')'+[C+g_n H-nu_n^2 F^2/P]b=0.                    (6.2)

The nu_n F' term cancels exactly; it cannot be ignored before differentiation. Using nu_n^2=3zeta g_n+1/4 and y=sqrt(|P|)b gives

    y''+(Q+g_n W)y=0,
    Q=C/P-F^2/(4P^2)-P''/(2P)+P'^2/(4P^2),
    W=H/P-3zeta F^2/P^2.                                  (6.3)

The functions P'/P and F/P are periodic. Thus for a periodic A,

    (y,y')(L)=m_n(y,y')(0), m_n=exp(nu_n I)>0.              (6.4)

This is a REAL positive multiplier, not a unit complex phase. The derivative condition follows from y'=sqrt(|P|)exp(nu_n phi)[A'+(P'/(2P)+nu_n F/P)A], whose bracket coefficient is periodic. Conversely (6.4) recovers both periodic A and A'. The real Hill monodromy has determinant one, so (6.4) requires trace 2cosh(nu_n I). For I!=0 its two eigenvalues m_n,m_n^(-1) differ; its m_n eigenspace is a real line. Hence the periodic real A-kernel has dimension at most one at each n. This does not by itself compare different n.

First B1 criterion: I=0, Q<(2pi/L)^2, W<=0, with either W not identically zero or integral Q>0. Now y is periodic. A nonzero real solution with a zero has simple zeros, an even number per period, and therefore a consecutive nodal interval of length ell<=L/2. Multiplication by y on that interval gives integral |y'|^2=integral(Q+g_nW)y^2<(2pi/L)^2 integral y^2, contradicting the Dirichlet interval inequality with constant (pi/ell)^2. That inequality follows by integrating

    integral [y'^2-(pi/ell)^2y^2]
       =integral sin^2(pi t/ell)[(y/sin(pi t/ell))']^2>=0.

Consequently each nonzero periodic solution has one strict sign and each real kernel has dimension at most one. If W is nonzero and two degrees m<n have positive generators, integration of

    (y_m' y_n-y_m y_n')'=(g_n-g_m)W y_m y_n

over a period is impossible: the left side integrates to zero and the right side is strictly negative. If W=0, a positive periodic solution would instead give integral Q=-integral[(log y)']^2<=0, contradicting the remaining condition. Hence the sum of all real kernel dimensions is at most one, exactly as B1 claims.

Second B1 criterion: let a=I/L, R_*=W+3zeta a^2, Q_*=Q+a^2/4, V3=Q_*+g_3R_*. With phi0=phi-as, the positive gauge z=sqrt(|P|)exp(nu_n phi0)A is periodic and satisfies

    z''+2nu_n a z'+[V3+(g_n-g_3)R_*]z=0.                  (6.5)

If R_*<=0, V3<=0 and at least one is not identically zero, multiplication by real z and full-period integration gives integral |z'|^2=integral[V3+(g_n-g_3)R_*]z^2<=0. If V3 is nonzero, all kernels vanish. If V3=0 but R_* is nonzero, only n=3 can survive, and its kernel is precisely the constants. Again the total real dimension is at most one. No omitted endpoint term or hidden zero-mean hypothesis occurs.

The specialization delta=0, e=3T/8 gives F=0 and recovers B1 (8.1) directly. If P has a zero, (5.5) still holds undivided, but none of (6.1)–(6.5) authorizes division there. Arbitrary smooth zero sets, including intervals, remain in the problem.

## 7. Complete physical two-phase consumer

The physical entrance uses only the following standard PDE inputs, whose primary statements were newly read at the source locations listed in SOURCE_LEDGER: exterior asymptotics/Rellich outside a containing ball ([CWGLS 2012, Lemmas 2.5 and 2.7](https://purehost.bath.ac.uk/ws/files/9253575/acta_numerica_final.pdf)); interior analyticity and continuation for real Helmholtz fields by harmonic lifting ([Hunter, Theorem 2.10 and Corollary 2.11](https://www.math.ucdavis.edu/~hunter/pdes/ch2.pdf)); and smoothness up to a smooth Dirichlet wall for an existing field ([Hunter, Theorems 4.28 and 4.31](https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf)). Smooth regularity is an a priori assertion including an L2 term; it does not impose material nonresonance. To apply it, truncate the own exterior beyond a containing ball, subtract a smooth lift of the outer trace, and bootstrap the zero-Dirichlet weak equation -Delta v=k^2v plus smooth lift terms. The coefficient matrix is the identity and hence uniformly elliptic.

Under hypothetical equal FF4 data, the outgoing difference s1-s2 is O(r^(-2)). Its squared sphere integral tends to zero. Rellich gives equality outside a containing ball, and interior continuation gives U1=U2 in E. Near each transverse exposed point, the two smooth defining functions straighten the local common exterior into a connected quadrant. Exposure ensures that quadrant is in E. Limits of derivatives of the two smooth own-exterior solutions then agree at C, giving one common full jet and both ORIGINAL zero-wall jet identities. No equality is propagated into a hidden common-fluid component. Smooth jet extensions are bookkeeping only.

For each real theta,

    Im(exp(-i theta)U_j(r d))=sin(kr-theta)+O(r^(-1)).        (7.1)

This is nonzero on a sequence r tending to infinity. Thus every nonzero real linear combination of Re U_j and Im U_j is a nonzero real Helmholtz solution on its connected own exterior, and is nonzero on every interior open set. These are the two components of the SAME coefficient-one response; no new illumination is invoked.

Here is the finite boundary-order argument carried completely, rather than using the planar f240 main statement outside its scope. Let v be a real harmonic function, smooth up to and zero on the smooth graph bounding Omega={x_N>f(x')}, with f(0)=Df(0)=0 and |D^2f|<=M. Assume v is nonzero on every interior open set. For an interior center y, write Z=x-y and w=t^2-|Z|^2, and integrate on Omega intersect B_t(y):

    H_y=integral v^2 w, I_y=integral |grad v|^2 w^2,
    J_y=integral (Z.grad v)^2 w.

Integration by parts with the zero graph trace and the spherical weights gives

    I_y=4 integral v(Z.grad v)w,
    t H_y'=(N+2)H_y+I_y/2,
    t I_y'=(N+2)I_y+8J_y+B_y,
    B_y=integral_(graph intersect B_t(y)) (Z.nu)|grad v|^2 w^2.

For the last identity the Rellich vector field |grad v|^2 Z-2(Z.grad v)grad v has divergence (N-2)|grad v|^2 and graph trace -(Z.nu)|grad v|^2, fixing the PLUS sign of B_y. Since I_y^2<=16H_yJ_y,

    (I_y/H_y)'=(8J_y+B_y)/(tH_y)-I_y^2/(2tH_y^2)>=0

whenever Z.nu>=0. Hence log H_y is convex in log t. Set y=A0 r^2 e_N, A0>M+1, a0=A0 r^2. On graph points in B_r(0),

    Z.nu=[x'.Df-f+a0]/sqrt(1+|Df|^2)>=0.

Let G(r)=integral_(Omega intersect B_r(0))v^2(r^2-|x|^2). Positive-weight comparison at t1=r/4-a0, t2=r/2+a0, t3=r-a0 gives H_y(t1)<=G(r/4), H_y(t2)>=G(r/2), H_y(t3)<=G(r). For example (t^2-|x-y|^2)_+<=((t+a0)^2-|x|^2)_+; on the support of the left side the difference of the untruncated weights is 2ta0+2a0^2-2x.y>=0. Interchanging centers gives the other direction needed. Logarithmic convexity implies

    log[G(r/2)/G(r/4)]
       <= log[(1/2+A0r)/(1/4-A0r)]/log[(1-A0r)/(1/2+A0r)]
                                                  *log[G(r)/G(r/2)].

The prefactor is 1+O(r). On dyadic radii r_j=2^(-j)r0 the successive logarithmic ratios are bounded, because the products of these prefactors are bounded by the exponential of a summable series. Thus G(r)>=c r^M0 for some finite M0, also between dyadic radii by monotonicity. A zero full smooth Taylor jet would give G(r)=O(r^m) for every m and is impossible. The weighted identities hold at regular radii and then in integrated form by absolute continuity. For a real Helmholtz field u, exp(kt)u(x) is harmonic in one additional variable on the product graph domain, so the same conclusion holds for u. This proof assumes no analytic wall or material-side solution.

Now let V=span_R{Re U,Im U} on E. By (7.1), dim_R V=2. Define V_j by vanishing of all transverse coefficients of degree <j identically along the ENTIRE loop. If a nonzero v belonged to every V_j, all longitudinal derivatives of those identically zero coefficient functions would also vanish, giving a zero full wall jet and contradicting finite boundary order. The decreasing finite-dimensional sequence therefore eventually becomes zero. Each nonzero graded quotient V_n/V_(n+1) has n in 3N and injects by its leading coefficient A into the real periodic kernel of the full equation (5.5). The real gauge in section 6 preserves dimensions whenever P is nowhere zero. Consequently

    2=sum_n dim_R(V_n/V_(n+1))
         <=sum_(n in 3N) dim_R ker_per(5.5).               (7.2)

Both B1 criteria proved in section 6 make the right side at most one and therefore exclude equal data under their exact additional hypotheses. This completes the original-pair consumer, including the possibility that the second real phase first appears at a HIGHER finite degree. A higher coefficient of the original complex field generally obeys a forced equation. Only the newly leading coefficient of a constant real combination whose entire lower jet vanishes has the homogeneous equation (5.5); the filtration uses exactly those coefficients. No later phase is discarded.

## 8. MAIN06: exact audit of the positive-potential Floquet criterion

Let I!=0, P nowhere zero, Q,W as in (6.3), g_*=g_3=20/(3zeta), and define Q_-=max(-Q,0). MAIN06 assumes the degree-independent function

    D0=W-Q_-/g_*>0 everywhere,
    Vstar=integral_0^L (|W'|+|Q'|/g_*)/D0.                 (8.1)

The notation D0 distinguishes this positive function from the tubular differential operator D. Compactness makes its positive minimum nonzero. For every n in 3N,

    V_n=Q+g_nW>0,
    |V_n'|/V_n=|W'+Q'/g_n|/(W+Q/g_n)
            <=(|W'|+|Q'|/g_*)/D0.                        (8.2)

No derivative of Q_- is used. For a nonzero possibly complex solution let E_n=|y'|^2+V_n|y|^2. It is positive at every point by ODE uniqueness, and direct differentiation cancels the mixed terms:

    E_n'=V_n'|y|^2, |(log E_n)'|<=|V_n'|/V_n.

Since V_n is periodic and BOTH endpoint data have the same real multiplier m_n in (6.4), E_n(L)=m_n^2 E_n(0). Therefore

    2nu_n |I|<=integral |V_n'|/V_n<=Vstar.                 (8.3)

This proves every step of MAIN06 (M6.1)–(M6.8). In particular n<=Vstar/(2|I|)-3/2 and 9|I|>Vstar excludes every leading degree. Its discriminant condition is exactly trace M_Hill=2cosh(nu_n I), with positive m_n; replacing it by a periodic or unit-modulus condition is invalid. This consumer needs only existence of one nonzero physical phase, already paid in section 7. Neither condition in (8.1) nor the numerical threshold follows from general CB geometry.

## 9. A stricter bound and the total-two-phase improvement

This is new R2 candidate reasoning, distinct from the old unfinished all-q work and from the audited MAIN06 bound. Native fact_search was performed before the derivation; it returned no statement of this bound among the displayed hits. No novelty claim is made.

The same positive potential permits the balanced energy

    Ehat_n=E_n/sqrt(V_n)=|y'|^2/sqrt(V_n)+sqrt(V_n)|y|^2.

Directly,

    Ehat_n'/Ehat_n
       =(V_n'/(2V_n))*(V_n|y|^2-|y'|^2)/(V_n|y|^2+|y'|^2).

The absolute value of the last ratio is at most one. Periodicity of V_n again gives Ehat_n(L)=m_n^2 Ehat_n(0). It follows that

    4nu_n |I|<=integral |V_n'|/V_n<=Vstar,
    n<=Vstar/(4|I|)-3/2.                                  (9.1)

Thus 18|I|>Vstar is already enough to remove every degree. More usefully, (6.1), or equivalently the two distinct Hill eigenvalues, gives real kernel dimension at most one at each n when I!=0. If

    P nowhere zero, I!=0, D0>0, and 30|I|>Vstar,           (9.2)

then (9.1) removes every n>=6. At most n=3 survives and contributes at most one real dimension. Equation (7.2) now excludes the actual pair even if the n=3 kernel is nonzero. This is an explicit extension of the all-degree original-wall exclusion using the SAME full coefficient object, not a separate native submission. All inequalities used for exclusion are strict; the threshold equality is not being decided.

The two improvements have different purposes: dividing the energy by sqrt(V_n) halves the variation bound; using both actual phases then allows one surviving real kernel rather than requiring none. Both operations retain the original real endpoint multiplier. This does not assert existence of original geometry satisfying (9.2), and no physical pair, root or donor was searched for.

## 10. Whole comparison, limitations and next unused input

The complete B1 q=3 coefficient identity, its singular undivided form, its two advertised regular subclasses, and its total-two-phase consumer survive this exposed nonauthor reconstruction. MAIN06 survives as printed, with the stronger sufficient subclass (9.2) available in the same proof. All of these are candidate mathematical statements until actual native acceptance. Agreement of the author and this helper is not the correctness gate.

The pre-failure continuation01 body had already completed its all-q top/subprincipal advice, regular/singular filtration discussion, and historical B2 rank/current/sublevel reconstruction. It did NOT contain the present explicit curved/twisted q=3 wall/PDE subtraction or MAIN06 audit. No old body was altered, no missing old REVIEW was fabricated, and max2/34's current B2 frozen packet was neither opened nor reviewed.

First unpaid general-X implication: derive from the COMPLETE original pair an all-degree restriction when P has zeros, the exposed angle is not a third angle, or the actual P,F,C,H fail every displayed sufficient condition. In particular (8.1) is a hypothesis, not a source consequence; (9.1) merely gives finitely many candidates when its cutoff is >=6. A finite set of possible leading degrees, each of real dimension one, still permits the two physical phases.

Concrete unused next input in the regular positive-potential branch: for each remaining n in 3N below the explicit cutoff, the exact full-period transfer condition is tr M_Hill(Q+g_nW)=2cosh(nu_n I). If two degrees survive, the next transverse resonance for the later amplitude carries the complete forcing from the earlier amplitude. The relevant adjoint is explicit. For L_m equal to the left side of (5.5),

    L_m^* psi=P psi''+[P'-2nu_m F]psi'
                         +[C-nu_m F'+g_m H]psi.           (10.1)

If y_minus is the real Hill solution with reciprocal multiplier exp(-nu_m I), then psi_m=exp(nu_m phi)y_minus/sqrt(|P|) is periodic and solves (10.1). The reciprocal solution exists whenever the leading m kernel exists, by the determinant-one Hill monodromy and I!=0. After the full next row has been derived in the form L_m B=R_m(older sections), its exact necessary obstruction is

    integral_0^L psi_m(s) R_m(s) ds=0.                     (10.2)

Indeed the Green boundary expression is P(psi_m B'-psi_m'B)+2nu_m F psi_m B and has equal endpoint values. For the first later origin m=n+3 this row occurs at transverse degree n+6. The COMPLETE older forcing R_m and its actual source evaluation are the concrete UNUSED next input; this proof has not derived or annulled them. Merely defining (10.2) does not pay that arrow. A source-based proof would have to control this coupled compatibility or establish an equally explicit total-rank bound. Singular P and other angles require their undivided equations separately.

The geometry conditions above are sufficient subclass conditions only. This proof does not infer them from CB topology or C044, alter the fixed unit incidence, extend a physical field through material, remove hidden fluid or resonant kernels, give the missing complete-source upper bound, or prove general N/X/CB/SC uniqueness.
