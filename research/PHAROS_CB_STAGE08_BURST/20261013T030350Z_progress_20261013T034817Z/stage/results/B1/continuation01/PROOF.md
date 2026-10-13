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
