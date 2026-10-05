# Actual source-distance and normalized-row bounds on the shared U

Author derivation, not a protected-region or inverse certificate. The
geometry, t interval, sources and retained widths are exactly those of
ACTUAL_TUBE_AND_SOURCE.md. Constants below are explicit geometric or
complete-forward quantities; unpaid ones are identified, not replaced
by an unspecified global Lipschitz constant.

## 1. A useful exact geometric identity, including both poles

Write P_+=Phi(r exp(i theta)), P_-=Phi(r exp(-i theta)). The literal
shared meridian chart has Z=(P_++P_-)/2 and
r M sin(theta)=(P_+-P_-)/(2i). Therefore, identically,

    X_r . X_r=P_+ P_-.                              (10)

The dot product is bilinear on complex points, not a Hermitian norm.
The identity extends across both removable pole charts. In the
uncentered frame its positive real square root is distance from the
ACTUAL regular-source expansion center 0. After the one barycenter
translation the same quantity is |X_r_centered+z e3|. No independent
center derivative, changed radius, or geometry surrogate is used.

Fix a comparison angular width T_i within the retained domains. For
B take r=1 and a width at most Hc+eta; for A take r=Q and a width at
most sigma(Q)+eta. Require |log(Q/Q*)|<=eta so anchor and candidate
arguments and the intervening real log-radius segment remain inside
H_infinity. The shared definition leaves 4eta reserve. The analytic
root branches and their bounds below are explicit tests, not assumed
on arbitrary U. Both signs of complex theta are retained.

Let L0,L1 bound respectively |Phi*| and |w Phi*'| on the retained
closed annulus; these are actual known-anchor quantities, not seed
values. Put

    d_B=rho_Phi,
    d_A=rho_Phi+L1 |log(Q/Q*)|,
    d_A<=rho_Phi+L1 rho_Q/Q_min, Q_min=min I>0.        (11)

The last inequality follows by integrating 1/Q along the real modulus
segment. Direct integration of w Phi*' and the shared map norm show
|P_+-P_+*|,|P_--P_-*|<=d_i. Consequently

    |P_+P_--P_+*P_-*|<=Delta_i:=2L0 d_i+d_i^2.     (12)

Let m_i=inf_(used ellipse)|r_i*|>0, with r_i* the branch of
sqrt(P_+*P_-*) continued from the positive real radius. If
s_i=Delta_i/m_i^2<1, the SAME branch is continued without crossing
zero and

    sup|r_i-r_i*|<=D_i:=Delta_i/
                        [m_i(1+sqrt(1-s_i))].        (13)

Proof: write r_i=r_i* sqrt(1+z_i), |z_i|<=s_i. On the branch
with positive real part, Re sqrt(1+z_i)>=sqrt(1-s_i), and
sqrt(1+z_i)-1=z_i/(1+sqrt(1+z_i)). This proves (13).
The actual m_i must be read from the paid anchor domain; mere real
source-center clearance would not establish this complex-ellipse test.

## 2. BOTH actual eta/t terms, with no copied t factor

Let eta_A=r_A-a, eta_B=r_B-b and let E_i* bound |eta_i*| on
the same used ellipses. On the candidate t interval,

    sup |eta_i/t| <= (2/t0)(E_i*+D_i).               (14)

At the old anchor E_i*=t0 W_i* is lawful with W_i* the actual
old graph quotient bound. Thus (14) can be written

    sup |eta_i/t| <=2 W_i*+2D_i/t0.                  (15)

The term D_i/t0 is genuine for independently varied geometry. In
particular the phase-source t factor supplies no bound independent of
this term. Formula (15) is a new explicit candidate-radius estimate
relative to the fixed anchor, not a claim of a new zero-control state.
It does not shrink the old sufficient domain for a coverage comparison.

The exact monopole from this source is

    V_m=e^(i(chi-z))[-sin(r_z-a)/(a r_z)],
    V_m-q_m=e^(i(chi-z)) i j0(a)H0(r_z).

Its singular comparison center remains inside A. Actual exterior
uniqueness, with the complete outgoing remainder, gives

    M q_m/t=e^(i(chi-z))[-(eta_B/t)A_b(eta_B)
                                +E((eta_A/t)A_a(eta_A))],
    A_r(e)=sinc(e)/[a(r+e)], r=a,b.                  (16)

This reconstructs C112 B004 directly and fixes the signs. Both actual
wall deviations and the whole A-to-B transfer E remain present.

For e_i=E_i*+D_i<r_i_seed (r_A_seed=a,r_B_seed=b), scalar complex
power series give the explicit sup bound

    sup|A_(r_i_seed)(eta_i)| <=
      V_i:=sinh(e_i)/[e_i a(r_i_seed-e_i)],           (17)

with sinh(e_i)/e_i=1 at zero. This is a sup bound; use the next
conversion before treating it as an analytic Hilbert multiplier.

## 3. Complete coefficient conversion and actual source cost

If f is holomorphic and bounded by B on the closed Bernstein ellipse
of width T=tau+delta>tau>0, Chebyshev truncation below degree l gives
uniform real-interval error <=2B exp(-Tl)/(1-exp(-T)). Orthogonality
therefore proves, in normalized spherical coefficients,

    ||f||_(tau,p) <= L_(tau,delta,p) B,
    L=2 sqrt(4pi)/(1-exp(-T))
                   [sum_(l>=0)exp(-2delta l)(l+1)^(2p)]^(1/2). (18)

This bounds all degrees; no truncation is used as a physical solve.
The unnormalized Legendre coefficient is also bounded by
2B(2l+1)exp(-Tl)/(1-exp(-T)). Combining this with the complete
bandwidth multiplier estimate gives the valid multiplier bound

    ||M_f||_(A_tau^p->A_tau^p)<=M_(tau,delta,p) B,
    M=2/(1-exp(-T)) sum_(l>=0)(2l+1)^2
                              (l+1)^|p| exp(-delta l). (19)

Use the supplied eta reserve for delta and keep input/output widths
matched: inner sigma=H-D(Q), outer H, where H is a paid smaller
width than Hc if required for (18)--(19). If E0 denotes the actual
whole transfer norm A_sigma^p->A_H^p, (14)--(19) give the concrete
source estimate

    ||M q_m/t||_(H,p) <=
       M_B V_B L_B (2/t0)(E_B*+D_B)
       +E0 M_A V_A L_A (2/t0)(E_A*+D_A).             (20)

Here M_i,L_i mean the explicit sums at the respective widths. On the
real parameter slice the phase has modulus one. A complex parameter
version must pay exp(|Im(chi-z)|). Multiplication by 1/zeta for the
u-source is performed BEFORE any real inverse and has scalar modulus
at most 10 on the real candidate interval. The factor (1-t) remains.

UNPAID INPUT in (20): a uniform critical-width actual E0 on U, and the
same-domain anchor m_i,E_i* enclosures, have not been numerically or
symbolically enclosed here as usable values. Real scattering uniqueness
does not supply E0 at this complex width. Thus (20) is a source-specific
complete inequality with its explicit geometric error, not an
instantiated joint certificate or unknown-Lipschitz assertion.

## 4. Exact cancellation in the state-dependent row coordinates

Set p=1/4, H=Hc fixed and sigma(Q)=H+log Q. Write
d_n(u)=D_n(u)/qbar^(n+1), using every original head exception and
the original tail formula. For a physical scalar output f in normalized
Y_l0 coefficients, the weighted high-row map is exactly

    [calN_(Q,u) f]_n=
      exp(H n)(n+1)^p sqrt((2n+7)/(2n+1))
                         f_(n+3)/[Q d_n(u)].         (21)

Indeed exp(sigma n)/Q^(n+1)=exp(H n)/Q. Thus its true differential is

    [DcalN f]_n= -[dQ/Q+(d_n'(u)/d_n(u))du]
                                         [calN f]_n. (22)

There is NO n dQ/Q term in these linked coordinates. Differentiating
the raw denominator while freezing sigma incorrectly would create one.
Conversely (22) does not control changes in the actual transfer,
source, geometry, normals or their input identification. The complete
all-degree bound on d_n'/d_n is required, and is supplied only in the
old normalizer domain. The constant mode and physical rows 1,2 are
not divided by these high denominators.

Reproduction: (10) is a literal chart product; (11)--(13) are elementary
analytic difference estimates; (16) is the exact radial outgoing
identity; (18)--(19) are all-degree coefficient bounds; (21)--(22)
use the original row convention, not a surrogate principal limit.

First open arrow: pay the same-U complete critical forward and real
joint finite-feedback constants, including the off-zero coordinate
terms, to turn the explicit bound (20) into protection. State increment
0; no enlarged interval confirmed; auxiliary incident remains.
