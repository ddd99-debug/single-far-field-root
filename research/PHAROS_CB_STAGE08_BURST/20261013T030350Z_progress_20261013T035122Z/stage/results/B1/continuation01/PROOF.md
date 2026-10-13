# B1 continuation01 — full third-angle transport

Author derivation in progress; every new claim is a candidate, not an accepted fact. The original all-q body in ../PROOF.md is preserved. The direct human override and LIVE_STAGE.json were actually read: the old absolute stop is cancelled, with no replacement wallclock.

The wall-adapted periodic normal frame has curvature components kappa1,kappa2 and twist tau. Write rho=kappa1 X+kappa2 Y, J=-Y partial_X+X partial_Y, D=partial_s-tau J, beta=D rho, and h=1-rho. Conjugate only the actual one-sided jets by W=h^(1/2)U. The exact jet operator is

    Delta_perp W + D(h^(-2)D W) + V W = 0,
    V = k^2 + |kappa|^2/(4h^2) + D beta/(2h^3) + 5 beta^2/(4h^4).

For q=3 put n in 3N, H_n=Im(X+iY)^n, W_n=A(s)H_n, and write each original wall graph f_i=b_i t^2+c_i t^3+d_i t^4+O(t^5). Put V0=k^2+|kappa|^2/4 and V1=(|kappa|^2 rho+D beta)/2. The complete PDE pieces needed through the first resonance are

    Delta_perp W_(n+1)=0,
    Delta_perp W_(n+2)=-(D^2+V0)(A H_n),
    Delta_perp W_(n+3)=-(D^2+V0)W_(n+1)
                         -2 rho D^2(AH_n)-2 beta D(AH_n)-V1 A H_n.

The first wall correction is exactly

    W_(n+1)=A S_n,
    S_n=-n b1 C_(n+1)+n(b1 cos alpha-b2)H_(n+1)/sin alpha.

The second section also enters the final wall shifts. Its full twist-dependent polynomial and the complete scalar residual will be expanded here before any spectral assertion. No normal jet above degree four can enter the first q=3 resonance, by degree count.

## 1. Early closed coefficient formulas, pending the proof expansion below

Write zeta=sin(alpha)=sqrt(3)/2, epsilon=cos(3alpha) in {+1,-1}, so cos(alpha)=-epsilon/2. All primes are arclength derivatives. Define geometry independent of the leading degree:

    K = -kappa1-2 epsilon zeta kappa2,
    T = kappa2-2 epsilon zeta kappa1,
    delta = 2(b2-epsilon b1)/zeta,
    e = b1+epsilon b2,
    P = K-delta,
    r1 = (b1 cos(alpha)-b2)/zeta,
    r2 = (b1-b2 cos(alpha))/zeta,
    Lambda = 24[(d2-epsilon d1)-(c2 r2-epsilon c1 r1)
                                      -(b2^3-epsilon b1^3)],
    F = delta'+tau(3T-8e),
    H = Lambda+3 zeta[8 tau e'-(K+delta)tau^2],
    C = (|kappa|^2 P+P''-delta'')/4-k^2 delta
                    -tau' T/4+4 tau e'+(delta-9K/4)tau^2.

Here K is a signed curvature combination, NOT the curvature magnitude, T is another curvature combination, and tau is wall-frame twist. For every n in 3N put nu_n=n+3/2 and g_n=(n+1)(n+2)/(3 zeta). The full candidate first-resonance equation is

    P A''+[P'+2 nu_n F]A'+[C+nu_n F'+g_n H]A=0.       (1.1)

In particular the full subprincipal coefficient is P'+(2n+3)F. If P is nowhere zero, the determinant of its actual periodic companion monodromy is

    det M_n = exp[-(2n+3) I],   I = integral_0^L F/P ds. (1.2)

If I=0, the positive periodic transformation

    y_n = sqrt(|P|) exp(nu_n phi) A,
    phi(s)=integral_0^s F/P dt,

gives

    y_n''+[Q+g_n H_star/P]y_n=0,                       (1.3)
    H_star = H-3 zeta F^2/P,
    Q = C/P-F^2/(4P^2)-P''/(2P)+P'^2/(4P^2).

No sign is inferred for P, H_star, Q or I. The formulas are being checked directly against all terms of the first resonant graph identity. They reduce exactly to the accepted planar unmatched equation f240adcc527d81d1 when kappa1=-K, kappa2=tau=0. A proposed sufficient subclass is P>0, I=0, Q<(2pi/L)^2, integral Q>0, and H_star<=0; the all-degree comparison and actual two-phase consumer will be proved after the full coefficient audit.

## 2. Exact second section, including the twist correction

Put sigma=cos(n alpha), sigma_1=1, sigma_2=sigma, l=n+1, R^2=X^2+Y^2, H_j=Im(X+iY)^j and C_j=Re(X+iY)^j. The first section is

    S_n=-n b1 C_l+n r1 H_l,
    S_n(v_i)=-n sigma_i b_i,
    partial_wi S_n(v_i)=n l sigma_i r_i.

These identities follow from cos(alpha)=-epsilon/2 and the definitions of r1,r2. Define the full amplitude-dependent scalars

    J_A=A''+(V0-n^2 tau^2)A,
    Z_A=n(2 tau A'+tau' A),
    t_i=-n c_i-n(n+1)b_i r_i,
    T1=-epsilon(t2+t1/2)/zeta,
    T2=epsilon(t1+t2/2)/zeta,
    T_n=t1 C_(n+2)+T1 H_(n+2),
    E_n=R^2 C_n-C_(n+2)+2 epsilon zeta H_(n+2).

The complete section is

    W_(n+2)=-J_A R^2 H_n/[4(n+1)]
                    +A T_n+Z_A E_n/[4(n+1)].              (2.1)

Indeed its Laplacian is -J_A H_n+Z_A C_n. The polynomial E_n vanishes on both rays because cos(2alpha)=-1/2 and sin(2alpha)=-epsilon zeta. The exact wall values at this degree are sigma_i t_i A; the first radial particular term also has zero ray values. The homogeneous correction T_n attains the required values. The trace map at degree n+2 is invertible, so no additional amplitude is omitted.

The normal derivatives needed one degree later are

    partial_w1 E_n(v1)= 2 epsilon zeta(n+2),
    partial_w2 E_n(v2)=-2 epsilon zeta(n+2)sigma,
    partial_wi T_n(v_i)=(n+2)sigma_i Ti,
    partial_wi W_(n+2)(v_i)/sigma_i
      =-n J_A/[4(n+1)]+(n+2)Ti A
          +sign_i epsilon zeta(n+2)Z_A/[2(n+1)],           (2.2)

where sign_1=1 and sign_2=-1. Omitting E_n would lose the term that cancels most of the apparent quadratic dependence on n in the subprincipal coefficient.

## 3. All final wall shifts

Let B_i be the required value of W_(n+3)(v_i). The full degree-n+3 wall substitution is

    B_i=-n sigma_i d_i A-c_i A partial_wi S_n(v_i)
        -b_i partial_wi W_(n+2)(v_i)
        -(b_i^2/2)A partial_wi^2 S_n(v_i)
        -(b_i^3/6)A partial_wi^3 H_n(v_i).                (3.1)

The possible b_i c_i term multiplying partial_wi^2 H_n vanishes because that derivative is zero at both rays. Every other degree-n+3 composition is printed in (3.1). Harmonicity and homogeneity give

    partial_wi^2 S_n(v_i)=n^2(n+1)b_i sigma_i,
    partial_wi^3 H_n(v_i)=-n(n-1)(n-2)sigma_i.

Use (2.2) in (3.1), subtract epsilon times the first value from the second divided by sigma, and simplify. The exact result is

    B2/sigma-epsilon B1
      =n zeta delta J_A/[8(n+1)]-n Lambda A/24
                  +zeta(n+2)e Z_A/[2(n+1)].              (3.2)

Here is the full cubic-jet cancellation, which does not assume matching. Put E_c=c2 r2-epsilon c1 r1, E_3=b2^3-epsilon b1^3 and F_b=epsilon b1 r1^2-b2 r2^2. Direct expansion using zeta^2=3/4 gives 3F_b=-E_3. Also

    b2 T2-epsilon b1 T1=-epsilon r1 t1+r2 t2
                              =-n E_c+n(n+1)F_b.

The scalar A coefficient in the difference is therefore

    -n(d2-epsilon d1)-n(n+1)E_c
    -(n+2)[-n E_c+n(n+1)F_b]
    -n(n^2+3n-1)E_3/3
      =-n[(d2-epsilon d1)-E_c-E_3]=-n Lambda/24.

The radial H_n derivative gives the first term in (3.2); the two opposite derivatives of E_n give its last term. Thus both complete walls and all their relevant jets have been retained.

## 4. Full PDE residual and its resonant trace

For a degree-n+3 polynomial P define its resonant trace difference

    D_n(P)=P(v2)/sigma-epsilon P(v1).

For a linear polynomial aX+bY, define K(a,b)=-a-2epsilon zeta b and T(a,b)=b-2epsilon zeta a. A particular inverse of Delta_perp acting on (aX+bY)H_n is

    R^2[a H_(n+1)-b C_(n+1)]/[8(n+2)]
       +R^4[a H_(n-1)+b C_(n-1)]/[16(n+1)].              (4.1)

For (aX+bY)C_n a particular inverse is

    R^2[a C_(n+1)+b H_(n+1)]/[8(n+2)]
       +R^4[a C_(n-1)-b H_(n-1)]/[16(n+1)].              (4.2)

Their trace differences are respectively

    -n zeta K(a,b)/[16(n+1)(n+2)],
    (3n+4)zeta T(a,b)/[16(n+1)(n+2)].                   (4.3)

This follows by evaluating H_(n+1),H_(n-1) at the second ray as sigma zeta,-sigma zeta, and both cosine polynomials as sigma cos(alpha). In (4.3), cos(alpha)-epsilon=-2epsilon zeta^2. A harmonic polynomial of degree n+1 has the particular inverse R^2/[4(n+2)] times itself.

Write beta=beta1 X+beta2 Y and D beta=gamma1 X+gamma2 Y. The exact curvature contractions are

    K(beta)=K'+tau T,          T(beta)=T'-tau K,
    K(gamma)=K''+tau' T+2tau T'-tau^2 K.                  (4.4)

The source for Delta_perp W_(n+3) is the sum of the following three complete terms:

    -(D^2+V0)(A S_n),
    -{2rho A''+2beta A'
            +[(|kappa|^2/2-2n^2 tau^2)rho+(D beta)/2]A} H_n,
    +{4n tau rho A'+2n(tau' rho+tau beta)A} C_n.          (4.5)

Let N_n=8(n+1)(n+2)/(n zeta). The normalized trace difference of a particular solution for the first term in (4.5) is

    (n+1){delta A''+[2delta'+8(n+1)tau e]A'
      +[delta''+4(n+1)tau'e+8(n+1)tau e'
                         -(n+1)^2tau^2delta+V0 delta]A}. (4.6)

To verify (4.6), at harmonic degree l=n+1 one has

    D_n(S_n)=-n zeta delta/2,
    D_n(J S_n)=2n l zeta e,
    J^2 S_n=-l^2 S_n,
    D^2(A S_n)=A''S_n+2A'(S_n'-tau J S_n)
                    +A(S_n''-tau'J S_n-2tau J S_n'-l^2tau^2S_n).

These formulas include derivatives of the varying wall coefficients. Applying (4.3)--(4.4) to the last two terms in (4.5) gives their combined normalized trace difference

    K A''+[K'+3(2n+3)tau T]A'
     +{(|kappa|^2 K+K'')/4
          +(3n+17/4)tau'T+(3n+9/2)tau T'
          -(n^2+3n+17/4)tau^2 K}A.                       (4.7)

For an intermediate sign check, the H_n term alone is

    K A''+(K'+tau T)A'
      +[(|kappa|^2/4-n^2tau^2)K
                    +(K''+tau'T+2tau T'-tau^2K)/4]A,

and the C_n term alone is

    2(3n+4)tau T A'+(3n+4)[tau'T+tau T'-tau^2K]A.

At the resonant degree n+3, adding a harmonic polynomial adjusts the cosine coefficient but not D_n. Thus the final compatibility is exactly the sum of (4.6) and (4.7), minus N_n times (3.2). Its fully expanded zero-order coefficient is

    (|kappa|^2 P+K'')/4-k^2delta+(n+1)delta''+g_n Lambda
      +(3n+17/4)tau'T+(3n+9/2)tau T'
      -4(2n+3)tau'e+8(n+1)^2tau e'
      -(n^2+3n+17/4)tau^2K-(n^2+3n+1)tau^2delta.          (4.8)

The A'' coefficient is K-delta=P. The A' coefficient is

    K'+2(n+1)delta'+(2n+3)tau(3T-8e)=P'+2nu_n F.

Using nu_n^2=(n+1)(n+2)+1/4 and P''=K''-delta'', the coefficient (4.8) equals exactly C+nu_n F'+g_n H with the definitions in section 1. This proves (1.1), with no discarded curvature, twist, wall or frequency term.

In the angular-integral normalization of the preserved all-q body, the complete scalar residual is -epsilon n(n+3)zeta/[8(n+1)(n+2)] times (1.1). Thus its subprincipal coefficient in that normalization is this same factor times P'+(2n+3)F. The factor is nonzero and independent of s, so the monodromy is identical. Its leading coefficient agrees with the preserved all-q G_alpha formula because G_alpha=-epsilon zeta P.
