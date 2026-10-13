# R2 continuation02 — transport recovery and complete q=3 comparison

Exposed nonauthor reconstruction, author-unverified. No native submission or verdict. The incomplete continuation01 body is preserved. This is the same Stage08, home, account and model, with no replacement wall-clock cutoff.

## 1. First independently reconstructed formulas

Write zeta=sin(alpha)=sqrt(3)/2, epsilon=cos(3alpha), cos(alpha)=-epsilon/2, n in 3N, sigma=cos(n alpha), R^2=X^2+Y^2, H_j=Im(X+iY)^j, C_j=Re(X+iY)^j. For a polynomial of degree n+3 let D_n P=P(v2)/sigma-epsilon P(v1).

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

This reconstructs the opposite signs in B1 (2.2). Full wall elimination, coefficient expansion, gauge and physical consumer are being completed below.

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

If beta=beta1 X+beta2 Y, then beta1=kappa1'-tau kappa2 and beta2=kappa2'+tau kappa1. For any linear form L=aX+bY, the section 1 maps K(L),T(L) satisfy K(JL)=T(L), T(JL)=-K(L). Hence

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

Use D^2(A S_n)=A''S_n+2A'(S_n'-tau J S_n)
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
