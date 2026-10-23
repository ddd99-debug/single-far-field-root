# Frozen first-H optical moment: exact signed source and damping test

execution_backend: PHAROS. Worker closureadjoint, bounded assignment R6.
Status: AUTHOR_UNVERIFIED. One complete proposition and diagnosis.
No native verification is authorized or performed. Outcome (c): the signed
physical source margin below remains unevaluated. Neither a positive useful
divisor nor a vanishing divisor is asserted.

## 1. Fixed physical data and the executed path

Fix the preassigned k>0, d in S², and the sole plane p(x)=exp(ik d·x),
with coefficient one. A legal CB material is a nonempty bounded
path-connected open subset of R³ with compact connected embedded one-sided
C∞ boundary and connected complete exterior. For a material E, let
G_E=R³\closure(E), U_E=p+s_E, q_E=partial_nu_E U_E, where nu_E points
from material into its own fluid. The full sound-soft problem holds on
all G_E and all boundary(E), and s_E is outgoing. FF4 is

  w(r omega)=exp(ikr) F_w(omega)/(4pi r)+O(r^-2).

Use EXACTLY the finite positive-scale instance and first executed path of
fact_id ac6edaca56e3ddfa. Its initial outer solid torus B0 has major radius
32/k, minor radius 8/k, and axis d. Its unchanged inner material is D=D*.
Its finite real trigonometric profile f, gap delta, even integer n,
s=2pi/n, positive h=h*, rows, routes and six roots are all frozen.
Write Sigma_u=boundary(B_u), B_u=Psi_(u f)(B0), 0<=u<=a, where Psi is
the native complete collar diffeomorphism. Put

  v_u(Psi_(u f)y)=f(y) nu0(y)·nu_u(Psi_(u f)y),
  V_u=Obs E_Bu^+(q_u v_u), R_u=Obs(U_Bu-U_D),
  tau_u=F_(E_Bu^+(q_u v_u)), r_u=F_Bu-F_D.

Here E_E^+ is the COMPLETE outgoing Dirichlet solver and Obs contains
both components of the unchanged complex Hilbert product

  X=H²({50/k<|x|<52/k}) direct-sum H²(S²),
  Yplus=H²({46/k<|x|<54/k}) direct-sum H²(S²).

Each Cartesian multiindex through order two occurs once in the volume
norm. The angular norm includes value, covariant gradient and Hessian
with ordinary area. Inner products are conjugate-linear in the FIRST
entry, as in ac6; a subscript 0 denotes complete L²(S²). Real parts give
the real observation pairing. No angular mode or observer term is removed.

Define e0=||R0||X, e=||R_a||X>0, v0=||V0||X, A0=Re<V0,R0>_X,
t0=1/4. The already executed parameter is

  a=t0 A0/v0²>0,   R_a=R0-integral_0^a V_u du.                 (1)

The native bound is ||V_u-V_w||Yplus<=Lresp |u-w| on this path.
All current normals and physical areas belong to V_u. In particular
dS_u=det(DPsi_(u f)) |DPsi_(u f)^(-T)nu0| dS0.
Set B=B_a, Sigma=Sigma_a, R=R_a, r=r_a and gamma=k/(16pi²).

## 2. The actual optical divisor and the moment being tested

Let T_Bg=F_(E_B^+g), with adjoint T_B* for L² angular area and
physical wall area. Define the real smooth current-wall function

  b=2gamma Re(q_B conjugate(T_B* r)),
  M_a=Re<tau_a,r>_0,
  Pi=gamma||r||0²>0,
  ell_D(w)=Im F_w(d)-2gamma Re<F_D,F_w>_0.                    (2)

The functional ell_D is continuous on X. For every real smooth whole-wall
profile g on Sigma,

  ell_D(Obs E_B^+(q_B g))=integral_Sigma b g dS,
  integral_Sigma b v_a dS=2gamma M_a,
  ell_D(R)=Pi.                                               (3)

Thus the native profile supplies a sufficient test of b, but M_a=0 is
NOT equivalent to b=0. The exact far-field misfit derivative along the
executed path is (d/du)||r_u||0²=-2 Re<tau_u,r_u>_0. The accepted
full-X angle controls a different derivative.

## 3. A fixed source test which includes the full-X damping

Put Q0=||tau0||0²>0, T0=sqrt(Q0), chi0=Q0/v0². Let J:X->L²(S²)
be the map that takes the angular component with its underlying L² norm;
Qobs=J*J is the bounded positive operator of the DECLARED observer.
It is not a physical response inverse. Define

  xi0=(Qobs-t0 chi0 I)V0, C_A=||xi0||X,
  Acal(w)=<tau0,F_w>_0-t0 chi0<V0,Obs w>_X
          =<xi0,Obs w>_X.                                    (4)

Acal is complex-linear in w, fixed by B0 and the already selected f
before the inner finite design. For outgoing w in Yplus,
|Acal(w)|<=C_A||w||Yplus. Its exact norm and elementary bounds are

  C_A²=||Qobs V0||X²-(2t0-t0²) Q0²/v0²,
  (1-t0)Q0/v0<=C_A<=sqrt(Q0-(2t0-t0²)Q0²/v0²)<=T0.            (5)

For an observation x in X we also write Acal(x)=<xi0,x>_X;
Acal(w) for a field always means Acal(Obs w).

Let Delta_tau=tau_a-tau0, I_a=integral_0^a(tau_u-tau0)du, and

  T_path=Re<Delta_tau,r0-a tau0>_0-Re<tau_a,I_a>_0,
  p0=||r0-a tau0||0<=e0,
  E_path=a Lresp p0+(a² Lresp/2)(T0+a Lresp).                  (6)

Then the EXACT frozen moment decomposes as

  M_a=S_h+T_path,  S_h=Re Acal(U_B0-U_D),
  |T_path|<=E_path.                                          (7)

In particular S_h is NOT just the initial L² far-field pairing:
it includes the signed subtraction t0 chi0 A0 from the actual damping.
Every term of T_path is kept; no symmetry of the NEW B_a is assumed.

## 4. The exact positive-h physical source in S_h

Let C=C_delta be the frozen inner parallel torus, Gamma_C its entire
wall, W0 the native continuation of U_B0 on G_C, g_delta=W0|Gamma_C,
and P_y the complete physical-area Poisson kernel of C. This is only the
OLD paid continuation. The new U_Ba is never continued into its material.

At the actual six roots let w_h,j, j=1,2,3, be all three physical lifts,
v_h^bg the entire complementary original-plane field, and F_h the map of
their ORDINARY far fields (FF4 divided by 4pi). Put

  t_h=h³ exp(-mu_ch/h), G_h=F_h*F_h, b_h=4pi F_h(-d),
  Z_h=t_h² A_n-ikG_h, Z_h alpha_h=b_h,
  c_h=t_h alpha_h=(A_n-ik Ghat_h)^(-1) bhat_h,
  Ghat_h=t_h^-2 G_h, bhat_h=t_h^-1 b_h.                        (8)

A_n is the frozen real symmetric six-entry target, mu_ch is the original
channel exponent, and the six equations Re Z_h=t_h² A_n are the actual
open-body equations. No cavity, complementary or radiation mode is deleted.

Define the complex physical trace measures on Gamma_C, with zero density
off the actual apertures,

  mu_h,j=t_h^-1 Tr(w_h,j) dS,
  nu_bg=Tr(v_h^bg-U_C) dS,
  Xi_h=g_delta dS-nu_bg-sum_(j=1)^3 c_h,j mu_h,j.               (9)

The lifts and background separately are homogeneous on G_C; their full
sum cancels the internal forcing in the original problem. On G_C,

  U_B0-U_D=E_C^+ Xi_h.                                       (10)

For measures this notation means the actual separated Poisson integral
on the observer, not an atomic H¹ boundary solve. Define the fixed complex
test kernel kappa(y)=Acal(P_y). Then (7) has the exact source expression

  S_h=Re[ integral_GammaC kappa g_delta dS
          -integral_GammaC kappa dnu_bg
          -sum_j c_h,j integral_GammaC kappa dmu_h,j ].        (11)

More explicitly, if A_p,h are all original apertures, y_p their frozen
endpoints, m_pj=mu_h,j(A_p,h), and
d_pj=int_Ap,h [kappa(y)-kappa(y_p)] dmu_h,j(y), then

  S_h=Re[ integral kappa g_delta dS-integral kappa dnu_bg
                 -sum_(p,j) c_h,j (m_pj kappa(y_p)+d_pj) ].    (12)

Both masses and spreads can be complex. The third coefficient and the
background remain in the signed sum. This is one actual-source quantity,
not a freely prescribed density or a new set of rows.

## 5. A source-paid enclosure at the SAME finite n and h

Let H_n=(H_n,1,H_n,2,H_n,3), H_n,j=sum_p r_pj P_y_p be the frozen
complete finite real-row source; r_pj includes every frozen strength
multiplier. Its ordinary far-field map is F_n=H_n^infinity.
Put G_n=F_n*F_n, b_n=4pi F_n(-d), c_n=(A_n-ikG_n)^(-1)b_n.
For this seed c_n=rho_n(1,i,0)^t, with the original passive scalar
rho_n=-Im((1,i,0)* b_n)/(k||F_n(1,i,0)^t||²). This does not set c_h,3=0.

Write N_h,j=E_C^+mu_h,j, B_h=E_C^+nu_bg, Htest_j=Acal(H_n,j),
and delta_test_j=Acal(N_h,j-H_n,j). The exact signed source error is

  S_h-S_n=-Re[ Acal(B_h)+sum_j c_n,j delta_test_j
                  +sum_j(c_h,j-c_n,j)(Htest_j+delta_test_j) ],
  S_n=Re Acal(E_C^+g_delta-H_n c_n).                          (13)

All quantities below are the ALREADY qualified native moduli. Let g_K>0
be the full model Gram lower bound, C_c the model coefficient bound,
Delta_b and Delta_G the complete normalized load and Gram error bounds,
e_mass=max_j sum_p|m_pj-r_pj|, M_TV=max_j||mu_h,j||TV and d_ap the
largest native physical aperture diameter. K0plus,K1plus are the native
Yplus kernel/Lipschitz bounds, including their source chart metric factors.
Choose the same distance convention for K_kappa,1, so that

  K_kappa,0=sup_GammaC |kappa|<=C_A K0plus,
  |kappa(y)-kappa(y_p)|<=K_kappa,1 |y-y_p|,
  K_kappa,1<=C_A K1plus on all the native aperture patches.

Thus K_kappa,1 includes the same chord-to-chart factor as K1plus. Put

  e_c=2(Delta_b+k Delta_G C_c)/(k g_K),
  e_test=sqrt(3)(K_kappa,0 e_mass+K_kappa,1 d_ap M_TV),
  E_h^test=C_A C_bg K0plus h³+e_test C_c
                            +(|Htest|+e_test)e_c.            (14)

Here |Htest| is the Euclidean norm of its three complex entries.
The complementary observation bound is
||B_h||Yplus<=C_bg K0plus h³. The original total error is

  e_Hplus=sqrt(3)(K0plus e_mass+K1plus d_ap M_TV),
  Eplus=C_bg K0plus h³+e_Hplus C_c+(H_K+e_Hplus)e_c,            (15)

where H_K bounds the complete model source map into Yplus. Then

  |S_h-S_n|<=E_h^test<=C_A Eplus,
  |M_a-S_n|<=E_h^test+E_path.                                (16)

The exact coefficient error used here is

  c_h-c_n=(A_n-ik Ghat_h)^(-1)
                  [(bhat_h-b_n)+ik(Ghat_h-G_n)c_n].           (17)

It retains every Gram cross term and the load linked to the ORIGINAL
unit plane. No positive-h source or root derivative is used.

The native source expansion is E_Cg_delta-H_n c_n=s²L_delta+epsilon_src,
with ||epsilon_src||Yplus<=C_R s³. Define

  Gamma_delta=Re Acal(L_delta).

Then M_a equals s² Gamma_delta plus the exact signed error from (13),
Re Acal(epsilon_src), and T_path. In particular

  |M_a-s² Gamma_delta|
       <=C_A C_R s³+E_h^test+E_path.                          (18)

Let L_delta^- be the odd part for the native half-turn T=diag(-1,-1,1).
The known V0 and tau0 are odd, so Acal annihilates every even field.
With J_delta the native torus area factor and y_delta the frozen deleted
row point, the entire leading source is

  L_delta=J_delta(y_delta)g_delta(y_delta)P_y_delta
                                  +r_delta E_Cg_delta,
  L_delta^-=(J_delta g_delta/2)(P_y_delta-P_Ty_delta),
  Gamma_delta=Re[(J_delta g_delta/2)
                      (kappa(y_delta)-kappa(Ty_delta))].     (19)

r_delta is the actual passive derivative from ac6 S2, not an adjustable
scalar. Its even contribution vanishes in THIS initial test only. It
remains in R0, a, p0 and the exact path term (6).

More explicitly, use the fixed frame e3=d, put
rho_cyl(x)=sqrt(x1²+x2²), and let y0 be the normal projection of y_delta
onto Sigma0, so y_delta=y0-delta nu0(y0). Then
J_delta(y_delta)=(8/k-delta)rho_cyl(y_delta),
J0(y0)=(8/k)rho_cyl(y0), and the native limiting observation is

  Z0=-J0(y0)q0(y0) Obs(P_B0,y0-P_B0,Ty0)/2.

Put z0=||Z0||X>0 and d_delta=delta^-1 Obs L_delta^- -V0.
The native choices give
||d_delta||Yplus<=z0/4. Consequently

  Gamma_delta=delta[(1-t0)Q0+Re Acal(d_delta)],
  |Gamma_delta-delta(1-t0)Q0|<=delta C_A z0/4.                 (20)

This exposes the missing comparison: the actual radiative size Q0 must
be compared with its signed kernel discrepancy and the full source/path
debits. The accepted positive full-X alignment alone supplies no such
separate inequality. Neither (16) nor (18) is asserted to exclude zero.

## 6. What a passed signed test would pay, and what is open

For either sigma=+1 or sigma=-1, either of the frozen margins

  D_sigma=sigma S_n-E_h^test-E_path,
  D_sigma^lead=sigma s² Gamma_delta-C_A C_R s³-E_h^test-E_path  (21)

is a sufficient certificate when it is strictly positive. It then gives
sigma M_a>=D, where D is the positive margin chosen in (21), and

  ||b/e||L2(Sigma)>=2gamma D/(e||v_a||L2(Sigma)).              (22)

This is a useful normalized lower bound only to the extent that its
ACTUAL value D/e is useful. Nonzero M_a without a paid margin is a
qualitative statement. It is not a cost certificate.

If M_a is nonzero, the real profile

  f_B=-||r||0² v_a/(2M_a)                                   (23)

has ell_D(-Obs E_B(q_B f_B))=Pi. Use the physical H⁴ norm given by
the square-sum of the L² norms of covariant derivatives through four,
and C^j given by the sum of their suprema through j. For any such fixed
norm N, with zeta=||r||0/e<=1 and mu=|M_a|/e,

  ||f_B||N/e=zeta²||v_a||N/(2mu)
             <=||v_a||N/[2(D/e)]                            (24)

when (21) passes. All norms of v_a and its ambient-extension factors
are supplied by the actual native collar and geometry; COST_LEDGER.md
specifies them. This is only a priced scalar payment, not a new proof of
the general augmented range/price theorem and not a paid nonlinear update.

On the literal frozen first output, no sign of S_h+T_path, no positive
margin in (21), and no useful lower bound in (22) has been established.
There is also no proof b=0. Therefore the b=0 raw-distance alternative,
including its comparison with e/4, has not been evaluated. M_a=0 alone
could not decide that alternative. The supplied result is the exact
signed-source test (11)–(20) and its transparent conditional price (24).

The main exact CB problem, quarter-error augmented occupancy, physical
affordability and infinite renewal remain open. No parameter, seed,
incident field or residual norm has changed; no new physical step is taken.
