# R8 — An independent full-density test and the cancellation it forces

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
One whole author proposition on the literal frozen ac6 first output.
No native gate, changed physical parameter, physical update or renewal.

## Physical state and native scope

Fix the original k>0, d in S² and p(x)=exp(ik d·x), with coefficient one.
Retain exactly the finite even n, s=2pi/n, positive h, gap delta, three
source columns, six roots, complete inner body D, original torus B0 and
executed outer path B_u, 0<=u<=a, from fact_id ac6edaca56e3ddfa.
B0 has major radius 32/k and minor radius 8/k, axis d. Its boundary is
Sigma0, material normal nu0 and actual conormal q0. The native real
finite trigonometric polynomial f is odd under T=diag(-1,-1,1).
The wall map is Y_u(y)=y+u f(y)nu0(y). Write Sigma_u=partial B_u,
q_u=partial_nu_u U_Bu, c_u(y)=nu0(y)·nu_u(Y_u y) and
j_u^S(y)=dS_u(Y_u y)/dS0(y). All areas are physical areas.

The sole physical fields are the complete original-plane total fields.
Each material is nonempty, bounded and path-connected, with compact,
connected, embedded, one-sided smooth complete boundary and connected
own exterior. The same D remains strictly nested in every B_u, with
the native positive gap and channel bounds; all physical walls are kept.
For an outgoing w, FF4 means
w(r omega)=exp(ikr)F_w(omega)/(4pi r)+O(r^-2).
The master X and Yplus are exactly H² of the full annuli
50/k<|x|<52/k and 46/k<|x|<54/k, respectively, plus full complex
FF4 H²(S²), with the native unaltered weights and derivative conventions.
Angular L² has ordinary sphere area and inner product
<A,B>_0=integral conjugate(A) B. Write Re<A,B>_0 for its real pairing.
For an integer j>=0, Cj is the sum of sup norms of the covariant
derivatives through order j on the stated physical wall; Hj is the
square root of the sum of their squared L² norms with physical area.

Let E_u be the complete outgoing Dirichlet solver on G_Bu,
P_u,y its Poisson column per unit physical area, and
Q_u(omega,y)=F_(P_u,y)(omega). Set

 V_u=Obs E_u(q_u v_u),  v_u(Y_u y)=f(y)c_u(y),
 R_u=Obs(U_Bu-U_D),     R=R_a, e=||R||X,
 r=F_R,                V=F_V0,
 b_a(y)=2gamma Re[q_a(y) conjugate(T_a^*r)(y)],
 T_a g=F_(E_a g),      gamma=k/(16pi²).                    (1)

The exact criterion from fact_id a29d2dae13ff679c is
raw strong-X augmented occupancy iff b_a is not identically zero.
This paper evaluates a new test of b_a, not that criterion again.

Let y=Y0(theta_*+pi,pi), J=J0(theta_*+pi)>0 and q0(y) != 0 be the
native selected point and physical area density. Put

 Z=-J q0(y) Obs(P_0,y-P_0,Ty)/2, A=F_Z, z=||Z||X,
 V0=Obs E_0(q0 f), v=||V0||X,
 L=Obs L_delta, ell=||L||X, gpair=Re<L,V0>_X,
 eta=gpair/(ell v), t0=1/4.                               (2)

Here L_delta is the COMPLETE native leading source, including its
passive term. Native ac6 gives

 ||V0-Z||Yplus<=z/8,  7z/8<=v<=9z/8,
 ||delta^-1 L^- - Z||Yplus<=C_Z delta<=z/8,
 R0=s²L+epsilon, ||epsilon||Yplus<=C_R s³+Eplus
                                      <=s²ell eta/16,
 a=t0 Re<R0,V0>_X/v².                                    (3)

Minus denotes the T-odd part. Eplus is expanded below, not omitted.
C_Z is the native complete odd-source gap majorant; C_R bounds the
complete finite-model remainder in Yplus by C_R s³ at this fixed delta.

## The positive angular Gram pencil and the executed coefficient

Define the real two by two matrix

 G11=||A||0², G12=Re<A,V>_0, G22=||V||0².

Then G22>0 and det G>0. This is a statement about the ACTUAL Poisson
column and actual smooth profile f, proved by their different wall
singularities. It is not inferred from the full-X angle.

For the actual already spent amplitude set

 kappa=a/(s²delta), I=[75/448,153/448],
 t_c=clamp(G12/G22,I),
 m_*²=G11-2t_c G12+t_c²G22>0,
 W_kappa=A-kappa V, m_kappa=||W_kappa||0>=m_*.              (4)

The native source and damping rules imply kappa in I. In particular
the finite executed coefficient is retained rather than replaced by t0.
The scalar m_* is a forward-defined integral of two explicit complete
FF4 functions. Its strict positivity is proved; no useful numeric lower
bound for m_*/z on this frozen state is supplied.

## One real smooth physical test

Choose a fixed nonnegative smooth angular bump beta of integral one
supported in the unit disk. For 0<sigma<=sigma0 choose the coordinate
disk about y disjoint from its half-turn and put

 N_sigma=integral beta(t)J0(theta_*+pi+sigma t1)dt,
 beta_sigma(theta,phi)=sigma^-2
   beta((theta-theta_*-pi)/sigma,(phi-pi)/sigma)/N_sigma,
 zeta_sigma=-J(beta_sigma-beta_sigma composed T)/2.         (5)

Thus integral beta_sigma dS0=1. The physical-area Poisson kernel gives
an explicit finite C_at such that

 A_sigma=F_(E_0(q0 zeta_sigma)), ||A_sigma-A||0<=C_at sigma.

Fix only this analytical test scale by

 sigma=min{sigma0,m_*/[8(1+C_at)]},
 g0=zeta_sigma-kappa f,
 g_u(Y_u y)=g0(y)c_u(y),
 H=A_sigma-kappa V, H_u=F_(E_u(q_u g_u)),
 M_kappa=Re<H,W_kappa>_0, T_kappa=||H||0.                  (6)

No physical parameter is reselected. These SAME real smooth profiles
satisfy

 M_kappa>=7m_kappa²/8>0,
 7m_kappa/8<=T_kappa<=9m_kappa/8,
 B1:=||g0||L1(Sigma0)<=J+kappa||f||L1(Sigma0).              (7)

The transported current test is genuinely independent of v_a.
Indeed proportionality would pull back to zeta_sigma being a multiple
of f. The former vanishes on an open set, while the native nonzero
analytic f has no open zero patch.

There are explicit fixed-chart constants, for each fixed j>=0, with

 ||g_u||Cj(Sigma_u)<=C_j[J sigma^(-j-2)+kappa||f||Cj],
 ||g_u||Hj(Sigma_u)<=C'_j[J sigma^(-j-1)+kappa||f||Hj],
 ||g_a||L2<=5/4[
       J C_beta sigma^-1/sqrt(2)+kappa||f||L2].            (8)

C_beta=sqrt(J_max)||beta||L2/J_min in the chosen angular chart.
The derivative costs of the fixed transport and coordinate charts are
included in C_j,C'_j. These are prices of a test, not a performed motion.

## Exact finite source: all three coefficients and the linked load

Let C=C_delta be the original housing, Gamma_C its wall, W0 the OLD paid
continuation of U_B0 on G_C, and g=W0|Gamma_C. Write infinity for the
ordinary far field FF4/(4pi). At the same six actual roots set

 t_h=h³exp(-mu_ch/h),
 F_h=(w_h,1^infinity,w_h,2^infinity,w_h,3^infinity),
 G_h=F_h^*F_h, b_h=4pi F_h(-d),
 Re Z_h=t_h² A_n, Z_h=Re Z_h-ikG_h,
 c_h=t_h Z_h^-1 b_h
       =(A_n-ik Ghat_h)^-1 bhat_h,
 Ghat_h=t_h^-2 G_h, bhat_h=t_h^-1 b_h,
 mu_h,j=t_h^-1 Tr_GammaC(w_h,j)dS,
 nu_bg=Tr_GammaC(v_h^bg-U_C)dS,
 Xi_h=g dS-nu_bg-sum_(j=1)^3 c_h,j mu_h,j.                 (9)

Exactly U_B0-U_D=E_C Xi_h on G_B0. Define the actual model columns and
coefficients by

 H_n,j=sum_p r_pj P_C,y_p,
 G_n=(H_n^infinity)^*H_n^infinity,
 b_n=4pi H_n^infinity(-d),
 c_n=(A_n-ikG_n)^-1b_n.

The full coefficient identity is

 c_h-c_n=(A_n-ik Ghat_h)^-1
           [(bhat_h-b_n)+ik(Ghat_h-G_n)c_n].              (10)

The standard finite-design quantities in native ac6 P8.2 mean:
g_K is the full Gram lower bound, C_c bounds |c_n| on its actual box,
Delta_b and Delta_G bound the linked load and full Gram errors,
e_mass bounds all complex aperture-mass errors, d_ap bounds their
physical spread, M_TV bounds each normalized trace's total variation,
K0plus,K1plus bound the full Yplus Poisson kernel and its spatial
source differences, H_K bounds the complete model map, and C_bg
bounds the entire complementary trace divided by h³. Thus

 e_c=2(Delta_b+k Delta_G C_c)/(k g_K),
 e_Hplus=sqrt(3)(K0plus e_mass+K1plus d_ap M_TV),
 Eplus=C_bg K0plus h³+e_Hplus C_c+(H_K+e_Hplus)e_c.        (11)

All these are the old quantities at the old positive h, not new
smallness choices. The shifted-deletion model remainder is C_R s³,
not s⁴. No C0 source transfer is differentiated.

## Complete current-kernel transport

Define the complete angular response kernel pulled to the OLD wall by

 K_u(y)=j_u^S(y)c_u(y)q_u(Y_u y)Q_u(.,Y_u y),
 C_dotK=sup_(0<=u<=a,y in Sigma0)||partial_u K_u(y)||0.    (12)

C_dotK is finite and forward-defined. P derives it from the complete
weak inverse, its derivative in the native f direction, actual
material conormals and indexed smooth Green loads. In particular

 ||H_a-H||0<=a C_dotK B1.                                (13)

This transport bound is uniform as sigma decreases: its cost uses
the test's physical L1 mass, not its diverging C6 norm. The Cj price
in (8) still applies to any physical use of the test.

Put I_path=integral_0^a(F_Vu-V)du. The actual full path satisfies

 r=F_(E_C Xi_h)-a V-I_path,
 ||I_path||0<=Lresp a²/2.                                (14)

The second term is the already executed complete outer motion.

## Exact cancellation identity and the quantitative bill

Set D_gap=delta^-1 F_(L_delta^-) - A and
k_H(y)=integral_S² conjugate(H(omega))Q_C(omega,y)domega.
Define the signed scalars

 E_gap=s²delta Re<H,D_gap>_0,
 E_disc=Re<H,F_(E_Cg-H_n c_n-s²L_delta)>_0,
 E_fin=Re<H,F_(E_C Xi_h)-F_(E_Cg-H_n c_n)>_0,
 E_path=-Re<H,I_path>_0,
 E_move=Re<H_a-H,r>_0.                                   (15)

Then the full current density obeys the EXACT identity

 I_a:=(2gamma)^-1 integral_Sigma_a b_a g_a dS
      =s²delta M_kappa+E_gap+E_disc+E_fin+E_path+E_move.   (16)

The complete initial even passive term cancels only in the OLD odd
test H. E_move pairs with the entire actual r, including every
even component and physical error.

An explicit majorant for the sum of absolute errors is

 E_total=T_kappa[
      s²delta C_Z delta+C_R s³+Eplus+Lresp a²/2]
                 +a C_dotK B1 ||r||0.                   (17)

A sharper finite-h scalar majorant is given in P using k_H and the
actual complex aperture masses, so (17) does not hide their signs.

Consequently, b_a identically zero would force the NEW evaluated
source-cancellation consequence

 E_gap+E_disc+E_fin+E_path+E_move=-s²delta M_kappa<0,
 E_total>=s²delta M_kappa>=7s²delta m_kappa²/8.            (18)

The leading right side is strictly positive by an evaluated Gram
formula. This is stronger than restating one unknown signed optical
moment. It is still only a NECESSARY consequence of zero density.

If the actual margin

 D_test=s²delta M_kappa-E_total                           (19)

is positive, the test pays the independent physical-area lower bound

 ||b_a/e||L2>=2gamma D_test/(e||g_a||L2)>0.               (20)

Native a29 then supplies raw strong-X occupancy and its conditional
profile-price formulas, with (20) inserted as a divisor lower bound.
No positive D_test is proved here.

## Comparison to the literal old qualifications

The old inequalities, WITHOUT any reselection, give

 C_Z delta+(C_R s³+Eplus)/(s²delta)
                     +Lresp a²/(2s²delta) <=201 z/1024.  (21)

Thus a sufficient fully displayed test using only that coarser source
certificate is

 7m_kappa²/8 >
       (201 z/1024)T_kappa+kappa C_dotK B1||r||0.         (22)

Neither (19) nor (22) has been established on the frozen state.
In particular det G>0, the full-X angle, and analytic regularity do
not supply a useful lower comparison of m_kappa with z, or pay the
complete kernel constant C_dotK. P gives an actual scaling diagnostic
showing why no k-independent X-to-angular fraction can be inferred
from these norms. That diagnostic changes no member of the present task.

Outcome: one independent real test, a strictly positive evaluated
leading Gram margin, an exact full-source cancellation identity, and
its complete error and test-price ledger. The frozen b_a nonvanishing,
a useful normalized divisor, physical nonlinear affordability and
the exact original CB pair remain unresolved.
