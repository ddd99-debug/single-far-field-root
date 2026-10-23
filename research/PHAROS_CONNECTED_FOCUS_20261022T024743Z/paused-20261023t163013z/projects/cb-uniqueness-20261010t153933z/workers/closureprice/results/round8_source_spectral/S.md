# Actual source discrepancy: real spectral terms, optical debit and the retained phase

execution_backend: PHAROS. Worker closureprice, continuation R8.
Status: AUTHOR_UNVERIFIED / PARTIAL. No native submission is made.

This is a complete source audit and quantitative reduction for ONE frozen
first-output pair. It does not prove a vanishing ordinary-control spectral
tail for its entire discrepancy. It identifies a positive, actual atomic
phase obstruction to a particular source-realification argument, and gives
the exact phase quantity left in a spectral/augmented-price estimate.
The atomic obstruction is a source-measure statement, NOT a lower bound
for an observed residual or for the full two-wall control price.

## Fixed experiment and operators

Fix k>0, d in S² and only p(x)=exp(ik d·x), with coefficient one. All
materials are the original legal CB bodies: bounded, nonempty, with
path-connected material, compact connected embedded one-sided C∞ entire
boundary, and connected entire own exterior. For a material E, U_E=p+s_E
is its actual sound-soft total field, q_E=partial_nu_E U_E, with normal
from material into fluid. For outgoing w use FF4
w(r omega)=exp(ikr)F_w(omega)/(4pi r)+O(r^-2).

Freeze precisely the executed first output of fact_id ac6edaca56e3ddfa:
D=D*, B=B_a, Sigma=partial B, and the entire path B_u=Psi_u B0,
0<=u<=a, Psi_u(Y0)=Y0+u f nu0. The original torus has radii 32/k,8/k,
axis d, and coordinates u=(theta,phi) in T². The same real finite
trigonometric polynomial f, gap delta, finite even n, s=2pi/n, positive
h, every row/route, six roots and real Schur target A_n stay fixed.
The housing C=C_delta has wall Gamma, embedding Y_delta=Y0-delta nu0,
area density J_delta=(8/k-delta)(32/k+(8/k-delta)cos(theta)), and actual
conormal q_C. The paid old continuation is W0, g=W0|Gamma.

The unchanged real Hilbert observation spaces are
X=H²({50/k<|x|<52/k};C) plus H²(S²;C), and
Yplus=H²({46/k<|x|<54/k};C) plus H²(S²;C).
All Cartesian multiindices through two occur once; sphere value, covariant
gradient and covariant Hessian use physical area. The sphere data are
the COMPLETE complex FF4. Inner products are conjugate-linear first.
Write E_E for the complete outgoing Dirichlet solver and P_E,y for its
column per unit physical area. Set

  k_u(y)=q_Bu(Psi_u y) Obs P_Bu,Psi_u y, y in Sigma0,
  K_u nu=integral_Sigma0 k_u dnu,
  Kplus mu=integral_Sigma q_B(x) Obs P_B,x dmu(x),
  K_C eta=integral_Gamma Obs P_C,y deta(y),
  V_u=Obs E_Bu(q_Bu v_u),
  v_u(Psi_u y)=f(y) nu0(y)·nu_u(Psi_u y),
  R=Obs(U_B-U_D), e=||R||X>0.                              (1)

K_u and Kplus act on real measures when a real actuator is meant; K_C
also acts on complex finite measures. All observations include Yplus
when that norm is displayed. Physical area is never included twice.

Retain the FIXED real ambient smoothing from the assignment:
H=L²(R³;R³) plus L²(R³;R³),
S_E v=chi_E exp(-tau_E <D>^(1/gamma))v, gamma>1, tau_E>0.
The real compact cutoffs equal one on neighborhoods of the complete
corresponding walls and are supported inside |x|<44/k. Put

  A(u_D,u_B)=Obs[E_D(q_D S_Du_D·nu_D)-E_B(q_B S_Bu_B·nu_B)],
  M>=max(1,||A||H->X), G=(A/M)(A/M)*,
  P_t=1_[0,t](G), 0<=t<=1.                                (2)

The SAME full two-wall M and P_t are used throughout. P0 includes the
entire kernel. No augmented spectral projector replaces P_t.

One supplied analytic interface, denoted (Gev), is isolated explicitly.
In the actual B coordinates, the whole source column q_B Obs P_B has
Gevrey-gamma derivative bounds with declared finite amplitude and growth
constants; the fixed analytic collar coordinates, reciprocal physical
area and Gevrey collar cutoff have declared bounds of the same order.
Their widths and constants precede target and t. This is the precise
all-order input proposed in AUTHOR05ec09b6977e8553, not an accepted
predecessor. P2 reconstructs its Fourier/extension/spectral consumer.
The conclusions below involving Omega are conditional on (Gev).
The atomic obstruction, optical reduction and logarithmic/phase estimate
do NOT require (Gev) and use accepted inputs and their internal proofs.
No all-order estimate is claimed from generic C∞ regularity.

Under (Gev), fixed C_app,C_pre,a_app,b_pre>0 give

  Omega(t)=inf_N>=1 [C_app exp(-a_app N^(1/gamma))
              +M C_pre sqrt(t) N exp(b_pre N^(1/gamma))],
  ||P_t Kplus mu||X <= ||mu||TV Omega(t), mu REAL.           (3)

Omega(0)=0 and Omega(t)<=C t^alpha log(1/t)^p for small t,
alpha=a_app/[2(a_app+b_pre)]>0 and
p=gamma a_app/(a_app+b_pre). The same approximant has input norm
<=C_pre ||mu||TV N exp(b_pre N^(1/gamma)) and actual ambient velocity
C^j norm <=C_j ||mu||TV N^(j+5/2), for each fixed integer j>=0.

## Exact source decomposition, including the shifted grid

Let all raw shifted grid nodes be y_p=Y_delta(u_p), with positive raw
weights w_p=s²J_delta(u_p). The deleted node is
u_del=(theta_*+pi-s/2,pi-s/2), while u_bar=(theta_*+pi,pi).
For surviving nodes write the actual real row
r_p=w_p(Re g_p,Im g_p,cos(phi_p))+epsilon_p. The actual feedback row
at y_* has first two entries Re zeta,Im zeta. Define the complex measure

  eps_n=sum_surv (epsilon_p1+i epsilon_p2) delta_y_p
                                      +zeta delta_y_*,
  H_n,j=sum_all_actual r_pj P_C,y_p,
  c0=(1,i,0)^T, G_n=(H_n^infinity)*H_n^infinity,
  b_n=4pi H_n^infinity(-d),
  rho=-Im(c0* b_n)/(k||H_n^infinity c0||²), c_n=rho c0,
  theta_n=dS_Gamma-rho sum_surv w_p delta_y_p.              (4)

Here infinity means FF4/(4pi). rho is the exact real passive scalar,
3/4<rho<5/4, not its leading approximation. The three columns and full
Gram/load remain present despite c_n,3=0.

At the same positive-h roots set t_h=h³ exp(-mu_ch/h), mu_ch>0 the
fixed channel constant, Hhat_h=w_h^phys/t_h,
mu_h,j=t_h^-1 Tr_Gamma(w_h,j^phys)dS, and

  Ghat=(Hhat_h^infinity)*Hhat_h^infinity,
  bhat=4pi Hhat_h^infinity(-d), c_h=(A_n-ik Ghat)^-1 bhat,
  delta c=(A_n-ik Ghat)^-1[(bhat-b_n)+ik(Ghat-G_n)c_n],
  nu_bg=Tr_Gamma(v_h^bg-U_C)dS,
  eta_h=nu_bg+sum_j c_n,j(mu_h,j-mu_n,j)
                         +sum_j delta c_j mu_h,j,
  mu_n,j=sum_all_actual r_pj delta_y_p.                    (5)

Thus U_D=v_h^bg+Hhat_h c_h, U_n=U_C+H_n c_n and
Obs(U_D-U_n)=K_C eta_h. The measures mu_h,j and nu_bg are absolutely
continuous at this fixed positive h. Complex aperture masses and all
zero-mass spreads are included, with all three coefficient errors.

Let pi0(Y_delta(u))=Y0(u), pia=Psi_a pi0. Define

  nu0=-delta (pi0)#theta_n,
  mu0=-s²delta[J_delta(u_bar) delta_Y0(u_bar)+r_delta dS0],
  nu_grid=nu0-mu0,
  mu=(Psi_a)#mu0-a v_a dS_a,
  Hgap(y)=g(y) Obs P_C,y+delta k0(pi0 y).                  (6)

For a self-contained definition, put f_delta=(Re g,Im g,cos(phi)),
H_delta,0=E_C f_delta, Ddel=J_delta(u_bar)P_C,Y_delta(u_bar)
f_delta(u_bar)^T, E_delta,0=||H_delta,0^infinity c0||L²²>0, and
r_delta=[-Im(c0*4pi Ddel^infinity(-d))
 -2k Re<H_delta,0^infinity c0,Ddel^infinity c0>]/(k E_delta,0).
Set L_delta=Ddel c0+r_delta E_C g, ell=||Obs L_delta||X,
eta_angle=(Obs L_delta,V0)_R/(ell ||V0||X) in (0,1].
These are precisely ac6 S2/S6, including the passive radiation cross term.
The original discrepancy in phaseR5 has the following finer EXACT split:

  R=Kplus mu+Delta,
  Delta=Kplus (Psi_a)#nu_grid + D_gap+D_row+D_phys
                                      +D_gridtr+D_geom,
  D_gap=integral_Gamma Hgap dtheta_n,
  D_row=-rho K_C eps_n, D_phys=-K_C eta_h,
  D_gridtr=(K0-Ka)nu_grid,
  D_geom=(K0-Ka)mu0+a V_a-integral_0^a V_u du.             (7)

This equality is in the entire original observation space, not a
small-gap or small-channel asymptotic. No gap, background, spread,
coefficient, optical cross term or executed-path term is omitted.

The whole term Kplus(Psi_a)#nu_grid satisfies (3). In particular its
deleted-node part is the real measure

  nu_sh=rho delta s²[J_delta(u_bar)delta_Y0(u_bar)
                         -J_delta(u_del)delta_Y0(u_del)]. (8)

Put F(u)=J_delta(u) k_a(Y0(u)), D_e=partial_theta+partial_phi,
Jmax=max J_delta, B2src=sup_u||D_e²F(u)||Yplus, and

  Omega_sh(t)=inf_0<r<=1 [2Jmax Omega(t)/r+B2src r/2].

The unchanged, genuinely shifted contribution obeys

  ||P_t Kplus(Psi_a)#nu_sh||X
                           <=rho delta s³ Omega_sh(t)/2. (9)

Hence it retains its s³ scale AND has a vanishing spectral bound;
Omega_sh=O(sqrt(Omega)) as t decreases (with the zero-B2src case
understood by the displayed infimum). It is not an O(s^4) deletion.
Equation (7) also retains the shifted contribution in Hgap; that
complex kernel difference is NOT covered by (9).

The real mass and executed geometry have independent native prices:

  ||mu||TV<=M1 e,
  ||D_geom||Yplus<=C_geom e²,                            (10)

where, with kappa0=47/64, t0=1/4, v0=||V0||X,
M0=delta[J_delta(u_bar)+|r_delta|area(Sigma0)]/
                         [(1-eta_angle/16)ell],
A_f=area(Sigma0)||f||infinity sup_[0,a]det DPsi_u,
M1=kappa0^-1(M0+t0 A_f/v0), and
C_geom=kappa0^-2[t0 C_K M0/v0+L_resp(t0/v0)²/2].
C_K bounds the complete derivative k'_u from real source measures to
Yplus; its forward inverse/load/normal recipe is reconstructed in P4.
The response constant L_resp is native. These finite upper bounds are
not an evaluated affordability test and contain no residual inverse.
D_gridtr has its own exact signed term; its price is not hidden inside
the quadratic D_geom bound.

## An actual source component cannot be made real by optical subtraction

Set a_p=sum_j c_n,j r_pj=rho(r_p1+i r_p2),
V=H_n c_n, Q_C=||q_C||infinity, and gamma0=k/(16pi²).
The full original load/Gram identity forces

  sum_p Im(a_p conjugate(q_C(y_p)))
                       =gamma0 ||F_V||L²(S²)²>0.          (11)

For EVERY real finite signed measure lambda on Gamma and EVERY complex
absolutely continuous finite measure zeta_ac on Gamma,

  ||eta_h-q_C lambda-zeta_ac||TV
                 >=gamma0 ||F_V||L²²/Q_C>0.              (12)

The same statement includes any smooth optical correction, including
the housing trace of the analytical field E_D(i q_D). No variation of
the actual source has been introduced. The forced atoms of eta_h are
exactly -a_p delta_y_p, irrespective of the finite-h c_h. At least one
of them has the nonreal conormal phase detected in (11).

This refutes the source-level assertion that the complete physical
error is a real q_C-weighted measure after a smooth optical subtraction.
It does NOT refute a different representation after transfer to Sigma,
does NOT show P0 Delta is nonzero for (2), and does NOT give an observed
error floor. The small physical error is weak concentration: its complex
aperture spreads cancel the atoms under smooth separated kernels.

For that SAME physical error, the exact optical subtraction available
without source realification is

  I(L)=integral_Gamma L deta_h,
  l_n(y)=-i F_(P_C,y)(d)-2gamma0 <F_n,F_(P_C,y)>L²,
  Re I(l_n)=gamma0 ||F_(K_C eta_h)||L²²,                  (13)

where F_n is the FF4 of U_n-p. Only this scalar is removed; all other
signed source moments, including their full coefficient formula (5),
remain. In particular a spectral test kernel may be replaced by
L-alpha l_n with its exact scalar alpha term added, never discarded.

## Full discrepancy optical debit, spectral phase quantity and price

Use the ACCEPTED native a29d2dae13ff679c at this same pair. Define

  ell_D(w)=Im F_w(d)-2gamma0 Re <F_D,F_w>L²,
  Pi=gamma0||F_R||L²²,
  b(x)=2gamma0 Re[q_B(x) conjugate(T_B* F_R(x))],
  m_D=||q_D||L²(partial D)²>0, W_D=Obs E_D(i q_D),
  sigma_D=Pi-integral_Sigma b dmu,
  Z=Delta-(sigma_D/m_D)W_D.                              (14)

T_B sends complete boundary data to FF4 and its adjoint uses physical
area. Then ell_D(Delta)=sigma_D and ell_D(Z)=0 EXACTLY. If
C_T=sup_x||F_(P_B,x)||L² and Q_B=||q_B||infinity, put
C_sig=gamma0+2gamma0 Q_B C_T M1. Native source/path bounds give a
forward L_* with ||R||Yplus<=L_*e (a29 S11-S12). With
K_* =sup_x||q_B(x)Obs P_B,x||Yplus one has

  |sigma_D|<=C_sig e²,
  ||Delta||Yplus<=(L_*+K_*M1)e,
  ||Z||Yplus<=M_Z:=(L_*+K_*M1)e
                          +(C_sig/m_D)||W_D||Yplus e².  (15)

All squares/cross terms in Pi use the actual full source. Neither (14)
nor (15) asserts the optical debit is affordable at the old e.

Fix the actual annular Q0 inside Q1 inside Q2 in the q_D chart and the
physical H4 spaces of native a29. In Q1, let V_f be real H4 profiles,
and V_r real H4 profiles with integral r dS=0, both supported there
in the native closure convention. On the square-sum Hilbert space put

  K_aug(f,r)=O_D f+J_D r,
  O_D f=Obs E_D(q_D f), J_D r=(i/4)Obs E_D(r/conjugate(q_D)). (16)

Only the supported nonzero-q quotient is formed. Native a29 supplies
C_Q and beta=2^(-J_chain-1)>0 for its full-X all-dual estimate.
Let C_ext,C_err be the fixed physical H4-to-ambient-H4 extension and
separated-observation trace constants explicitly defined in P6, and set

  omega_ord(t)=inf_L>=1 [C_err L^-3
                  +M C_ext sqrt(t) exp(tau_D <L>^(1/gamma))],
  theta_ph(t)=||P_t J_D||_(V_r->X).                       (17)

For v=P_t v of unit X norm put w_v(y)=<v,Obs P_D,y>_X. An exact
physical formula for the second quantity is

  theta_ph(t)=sup_(v=P_tv,||v||=1) sup_(r in V_r,||r||H4<=1)
     |-(1/4) integral Im(w_v/conjugate(q_D)) r dS|.        (18)

It is the nonconstant imaginary adjoint trace on the actual phase
annulus, in the mean-zero H4 dual norm. It is NOT determined by
smallness of Re(q_D w_v), which is the ordinary real constraint.

The complete source discrepancy obeys the explicit bound

  ||P_t[Delta-(sigma_D/m_D)W_D]||X
       <=C_Q M_Z [omega_ord(t)²+theta_ph(t)²]^(beta/2),
  ||P_t Delta||X
       <=C_Q M_Z [omega_ord(t)²+theta_ph(t)²]^(beta/2)
                         +|sigma_D| ||P_t W_D||X/m_D.    (19)

The first term omega_ord(t) is O(log(1/t)^(-3gamma)) as t decreases.
theta_ph(t) converges to ||P0 J_D||; neither its vanishing nor a decay
rate is proved. The optical term in the second line remains the exact
projected field, not an asserted constant floor. These statements hold
without (Gev). They locate the precise extra phase information needed
to turn this estimate into a vanishing ordinary spectral tail.

For any absolute d0>0 the same actual compatible Z has a constructive
augmented smooth-profile price, using native a29:

  Bprof=(C_Q M_Z)^(1/beta)(d0/2)^(-(1/beta-1)),
  sigma_sm=min(sigma0,d0/(2 C_sm Bprof)),
  ||K_aug(f,r)-Z||X<=d0,
  ||(f,r)||H4<=C_mol,4 Bprof,
  ||f||C²+||r||C²<=C_emb C_mol,4 Bprof,
  ||f||C^j+||r||C^j<=C_mol,j Bprof sigma_sm^(-j-1).        (20)

All these bounds apply to the SAME smooth profiles supported in Q2,
with exact physical-area mean zero for r. If M_Z=0 use zero profiles.
This is an effective augmented-profile price, not a finite realization
by the ordinary A, not a prescribed useful N37 step, and not renewal.

If the ACTUAL Bdiv=integral_Sigma b²dS is positive, an alternative
exact scalar payment is the real outer measure
mu_b=(sigma_D/Bdiv)b dS. Put Z_b=Delta-Kplus mu_b and
M_b=(L_*+K_*M1)e+K_*||mu_b||TV. Then ell_D(Z_b)=0 and, under (Gev),

  ||P_t Delta||X <= ||mu_b||TV Omega(t)
                 +C_Q M_b[omega_ord(t)²+theta_ph(t)²]^(beta/2). (21)

Here ||mu_b||TV=|sigma_D| ||b||L1/Bdiv. Bdiv>0 and a useful price
are NOT evaluated or granted. Equations (19)-(21), together with
(7)-(13), are the result. Ordinary vanishing for the complete actual
Delta, physical affordability and the exact original CB endpoint remain
open. No claim of the same Gevrey class after future smooth updates is made.
