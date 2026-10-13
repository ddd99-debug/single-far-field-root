# B1 continuation03 — the complete second curved third-angle row

AUTHOR-UNVERIFIED. Same Stage08, original T0/account/model; the original
30-minute cutoff is cancelled, with no replacement. No Goal, descendant,
submission, physical construction, or mathematical computation is used.
The original and continuation01/02 bodies are preserved.

## First saved formulas

Use the complete curved q=3 geometry of continuation01 and R2 continuation02.
Let n in 3N, m=n+3, j=n+6, zeta=sqrt(3)/2, epsilon=cos(3alpha),
sigma_n=cos(n alpha), and N_m=8(m+1)(m+2)/(m zeta). The conjugated actual
jet W=(1-rho)^(1/2)U obeys

    Delta_perp W + sum_(a>=0) Q_a W = 0,
    rho=kappa1 X+kappa2 Y, D=partial_s-tau J,
    J=-Y partial_X+X partial_Y, beta=D rho, gamma=D beta.

The ENTIRE bulk coefficient list needed at the second resonance is

    Q0=D^2+k^2+|kappa|^2/4,
    Q1=2rho D^2+2beta D+|kappa|^2 rho/2+gamma/2,
    Q2=3rho^2 D^2+6rho beta D+3|kappa|^2 rho^2/4
                                      +3rho gamma/2+5beta^2/4,
    Q3=4rho^3 D^2+12rho^2 beta D+|kappa|^2 rho^3
                                      +3rho^2 gamma+5rho beta^2,
    Q4=5rho^4 D^2+20rho^3 beta D+5|kappa|^2 rho^4/4
                                      +5rho^3 gamma+25rho^2 beta^2/2.

All products are ordered differential operators; D differentiates every
coefficient in the operand. The k^2 part is retained in Q0 at every use.

Write each fixed wall as

    f_i=b_i t^2+c_i t^3+d_i t^4+u_i t^5+v_i t^6+w_i t^7+O(t^8).

Let A=A_n and let B=A_m be the free harmonic H_m coefficient in W_m,
using the canonical mixed-monomial inverse of Delta_perp defined below.
The degree-j compatibility has the exact form

    L_m B + R_m[A] = 0,
    L_m=P partial_s^2+(P'+2nu_m F)partial_s+C+nu_m F'+g_m H.

The older load is independent of B. Its seventh-wall-jet part is already
explicit, before expanding the rest:

    R_m[A] = epsilon*n*N_m*(w_2-w_1)*A + R_m^[<=6][A].       (S1)

The remainder uses both walls through degree six and all curvature/twist
and k terms. No w_i or derivative of w_i occurs in that remainder. The
coefficient epsilon*n*N_m is nonzero for EVERY n in 3N; it equals

    8epsilon*n*(n+4)*(n+5)/((n+3)*zeta).

For regular P and every periodic adjoint kernel psi_m, the forced row
therefore requires

    epsilon*n*N_m*int psi_m*A*(w_2-w_1)
                         = -int psi_m*R_m^[<=6][A].        (S2)

This is an actual necessary old-state/source pairing, not a homogeneous
replacement for B. The complete finite load and its quantitative comparison
are being expanded below. No sign or nonvanishing of the displayed pairing
is inferred from general CB geometry.
