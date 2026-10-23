# closureadjoint R6 — complete frozen-source optical diagnostic

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Outcome (c): exact signed source isolated; actual useful positivity unresolved.
One bounded whole object. No gate, reselection, new physical step or successor.


<!-- BEGIN S.md -->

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

<!-- END S.md -->

<!-- BEGIN P.md -->

# Proof of the complete frozen-source optical diagnostic

execution_backend: PHAROS. AUTHOR_UNVERIFIED. All new steps are internal
to this one S/P object. Carrying native facts are ac6edaca56e3ddfa,
9c6765dbbdd8695f and edce6d1507222d53, at the exact scopes in the source
ledger. The source facts underlying ac6 are consumed through its complete
source proof, not through any unverified author claim. R4 and R49 are
research leads only. No native gate is called.

## 1. Full optical identity and actual ordinary response

Native9c Part I §§0–2 constructs the complete outgoing Dirichlet problem
with all sphere DtN multipliers, the fixed unit-plane load and the physical
Poisson/FF4 kernels. Its actual shape derivative for a real wall velocity
g is U_E'=-E_E^+(q_E g). Native ac6 §5.3 applies it to the reference-vector
path, giving R_u'=-V_u with the true q_u and the normal component v_u.
This proves (1) by integration in Yplus, hence in X and complete L² FF4.

Native edce6 Part 2 gives Im F_E(d)=gamma||F_E||0² for each actual body.
Along any real smooth whole-wall motion of B with velocity g, the FF4
derivative is -T_B(q_B g). The native complete smooth shape and observation
bounds justify differentiating this scalar optical identity. Writing
tau_g=T_B(q_B g) gives

  Im tau_g(d)=2gamma Re<F_B,tau_g>_0.

Subtracting the term with F_D proves
ell_D(Obs E_B(q_B g))=2gamma Re<r,tau_g>_0.
The full angular kernel is smooth, so its L² adjoint maps r to a smooth
wall function. The adjoint identity, with the declared conjugation,

  Re<T_B(q_B g),r>_0
    =Re<q_B g,T_B* r>_L2(Sigma)
    =integral_Sigma g Re[q_B conjugate(T_B* r)] dS,

proves both moment identities in (3). The two single-body optical laws
also give

  ell_D(R)=gamma(||F_B||0²-||F_D||0²)
                     -2gamma Re<F_D,F_B-F_D>_0
           =gamma||F_B-F_D||0².

Since e>0, outgoing uniqueness forbids r=0. One way to see the needed
implication within the native full solver is to expand the outgoing field
outside an enclosing sphere: zero complete far field kills every angular
coefficient, hence the field there and throughout its connected exterior.
Thus Pi>0. Evaluation at d is continuous on H²(S²), so ell_D is a
continuous real functional of the unchanged master observer.

Finally r_u'=-tau_u gives the exact far-energy derivative in S §2.
The derivative of the full-X squared norm is instead
-2 Re<V_u,R_u>_X. Its volume, angular-gradient and angular-Hessian terms
do not occur in the optical moment. We never replace one derivative by
the other.

## 2. The damping-adjusted source functional and all transport terms

The map J taking an X observation to its L² angular part is bounded with
norm at most one. Therefore Qobs=J*J is self-adjoint, positive and has
0<=Qobs<=I. For every physical observation x=Obs w,

  <Qobs V0,x>_X=<JV0,Jx>_0=<tau0,F_w>_0.

This proves (4). It also shows the definition of Qobs involves only the
fixed Hilbert observer, not a control inverse or a physical boundary trace.
Expanding the norm of (Qobs-t0 chi0 I)V0 gives

  C_A²=||Qobs V0||X²-2t0 chi0 Q0+t0² chi0² v0²,

which is the equality in (5). Positivity and contraction imply
||Qobs V0||X²<=<V0,Qobs V0>_X=Q0. Pairing xi0 with V0 gives
<xi0,V0>_X=(1-t0)Q0, so Cauchy-Schwarz gives its lower bound.
The restriction X<-Yplus has norm at most one. Hence all source
error bounds stated with C_A follow in the stronger native norm too.

Put r0=F_B0-F_D. Integrating the actual path yields

  r=r0-a tau0-I_a,  tau_a=tau0+Delta_tau.

Taking the real pairing gives, with no term suppressed,

  M_a=Re<tau0,r0>_0-a Q0
       +Re<Delta_tau,r0-a tau0>_0-Re<tau_a,I_a>_0.             (P1)

The executed choice a=t0 Re<V0,R0>_X/v0² makes the first two terms
exactly Re Acal(U_B0-U_D). This is the source test in (7).
The damping is not recomputed using far-field data.

The native complete response estimate gives
||Delta_tau||0<=Lresp a,
||I_a||0<=integral_0^a Lresp u du=Lresp a²/2,
||tau_a||0<=T0+Lresp a. Cauchy-Schwarz in each of the two terms
in (P1) proves (6). For the paid bound p0<=e0, use

  ||R0-aV0||X²
    =e0²-t0(2-t0)A0²/v0²<=e0²,

then the contraction from X to angular L². No derivative of an aperture,
Schur root, normalized coefficient or background is needed. Lresp is
the native full outer forward constant proved using the whole inverse,
original load, moving normal/area and all angular modes.

This exact transport matters even though a is small. B_a need not have
the old half-turn symmetry. The error carries the complete r0, including
its passive even term and finite-h background. Dropping them after the
initial parity calculation would change (P1).

## 3. Reconstruct the complete finite-h source on its valid domain

The initial construction in ac6 §8.2 supplies, at one fixed n and one
positive h, the exact identities

  Z_h=Re Z_h-ikG_h, G_h=F_h*F_h,
  Re Z_h=t_h² A_n, Z_h alpha_h=b_h,
  b_h=4pi F_h(-d), U_D=w_h alpha_h+v_h^bg.                     (P2)

These are equations for the complete moment-normalized physical lifts
and complementary field at the same six real roots. Dividing the
matrix equation by t_h gives (8). In particular the factor t_h cancels
from the normalized equation; it is not a gain in the coefficient error.

Outside C, the lift volume sources have no support. Each w_h,j/t_h is
homogeneous, outgoing and has its actual trace measure mu_h,j on
Gamma_C. The trace is zero off the apertures. The background difference
v_h^bg-U_C is likewise homogeneous and outgoing on G_C, with trace
nu_bg. The complete Dirichlet representation of native9c gives

  w_h,j/t_h=E_C mu_h,j,
  v_h^bg-U_C=E_C nu_bg,
  W0-U_C=E_C g_delta                                     (P3)

on G_C, where the integrals are used on separated observation sets.
The last line uses only the original paid continuation of B0. These
equalities concern complete fields; the source-canceling relation (P2)
is retained when reconstructing the physical U_D. Subtracting them proves
(9)–(10).

The scalar functional Acal is continuous in Yplus. The full physical
kernel and its first source derivative are bounded into that space
on compact Gamma_C. Passing Acal through the finite measures and smooth
g_delta integral is legitimate by uniform kernel bounds and finite total
variation. This proves (11). Splitting each aperture integral into its
actual mass times kappa(y_p) and its exact remaining integral proves
(12). This is an identity, even when the aperture traces are complex.
It uses no first-mode approximation or limiting point source.

The complement and the three columns have no separately assigned sign.
In particular c_h,3 is the third row of the full inverse in (8) times
bhat_h. Even when c_n,3=0, (17) gives its complete generally nonzero
correction, which is not assumed zero. Its signed contribution in (11)
cannot be removed.

## 4. Scalar mass/spread, full load/Gram, and background debit

The exact native model is H_n,j=sum_p r_pj P_y_p. The roots target the
same real symmetric A_n at positive h. Subtract the full equations for
c_h and c_n:

  (A_n-ikGhat_h)(c_h-c_n)
       =(bhat_h-b_n)+ik(Ghat_h-G_n)c_n.                      (P4)

This proves (17), including its plus sign. Since G_n>=g_K I and
||Ghat_h-G_n||<=g_K/2, for every complex z,

  |z*(A_n-ikGhat_h)z|>=k z*Ghat_h z
                            >=(k g_K/2)|z|².

Here z*A_nz is real and Ghat_h is the full Hermitian radiation Gram.
Cauchy-Schwarz therefore gives inverse norm at most 2/(k g_K), without
discarding any mode. Applying this to (P4) gives ||c_h-c_n||<=e_c.
The two differences are the actual linked unit-plane load and all
radiation Gram entries. They are not independent freely chosen errors.

For each column, subtract its model atoms from its actual aperture
integrals. With the same physical source-distance/chart convention,

  |delta_test_j|
    <=K_kappa,0 sum_p|m_pj-r_pj|
       +K_kappa,1 sum_p integral_Ap,h |y-y_p| d|mu_h,j|(y)
    <=K_kappa,0 e_mass+K_kappa,1 d_ap M_TV.                  (P5)

Taking the Euclidean norm of the three scalar entries gives e_test.
The physical endpoint y_p lies in the closure of its native small patch;
the kernel Lipschitz constant includes the finite chart/chord comparison.
It is obtained by applying Acal to the accepted Yplus kernel difference,
so K_kappa,1<=C_A K1plus uses precisely the same convention as (15).
This is a spatial derivative of a complete Poisson kernel on a fixed
surface. It is not a parameter derivative of a thin-channel source.

From (P3), the exact initial residual differs from its model by

  (U_B0-U_D)-(E_Cg_delta-H_n c_n)
      =-B_h-(N_h-H_n)c_n-N_h(c_h-c_n).                      (P6)

All signs in (13) follow by applying Acal to (P6). Cauchy-Schwarz for
the complex three-vector coefficients, (P5), the full background bound
and ||c_h-c_n||<=e_c give E_h^test. The same kernel bounds give
e_test<=C_A e_Hplus and ||Htest||<=C_A H_K, hence
E_h^test<=C_A Eplus. This proves (14)–(16).

Thus the full signed error is retained first, then enclosed. No upper
bound is read as a positive lower source contribution. The complete
background, every aperture spread and coefficient all remain. The
original ac6 choices already give

  Eplus<=min(s² ell eta/32,s² ell/64),
  C_R s³<=min(s² ell eta/32,s² ell/64),
  e>=47e0/64,
  e0>=(1-eta/16)s² ell,                                    (P7)

where ell=||Obs L_delta||X and
eta=Re<V0,Obs L_delta>_X/(ell v0) is its native full-X angle. For example,
these imply the retained normalized physical-source upper debit

  E_h^test/e<=C_A min(32eta,16)/705.                         (P8)

This is an upper error certificate. It supplies no sign of S_n or M_a.
It introduces no new requirement on the already frozen n or h.

## 5. What the native half-turn construction actually gives in FF4

Let T=diag(-1,-1,1) in the fixed frame e3=d. The initial torus, housing,
original plane, g_delta and their complete solvers are T-invariant.
The native f is odd; therefore V0 and tau0 are odd. T is an isometry
for the EXACT X norm: each Cartesian derivative changes only its sign
and its argument; the sphere gradient/Hessian contractions and area are
preserved. It is also an L²(S²) isometry. Hence Acal kills every even
field, and kappa(Ty)=-kappa(y).

The native complete leading source has the stated passive derivative

  r_delta={-Im(c_*^* b(D_delta))
       -2k Re<F_delta^0 c_*,D_delta^infinity c_*>}
                         /(k||F_delta^0 c_*||²),
  c_*=(1,i,0)^t,
  D_delta=J_delta(y_delta)P_y_delta
                         (Re g_delta,Im g_delta,cos phi)(y_delta)^t,
  F_delta^0=(E_C(Re g_delta,Im g_delta,cos phi))^infinity.      (P9)

In (P9), c_*^* is the Hermitian transpose, and b(H)=
4pi H^infinity(-d); all superscripts infinity denote ordinary far fields.
This is ac6 S2 with the full linked load and full radiation derivative.
Because E_C g_delta is even, applying Acal to L_delta proves (19).
The passive term was not removed from the physical source, residual,
norm, damping or transport. It only has zero initial test pairing.

By ac6 §§3–4,
||delta^-1 Obs L_delta^- -Z0||Yplus<=z0/8 and
||V0-Z0||Yplus<=z0/8. Their difference gives ||d_delta||<=z0/4.
Since Acal(V0)=(1-t0)Q0 and Acal annihilates L_delta^+,
formula (20) follows by complex linearity and the norm bound in (5).
Applying Acal to the native complete model remainder epsilon_src and
combining (7), (13) proves (18), with all signed terms displayed.

The useful diagnostic is therefore not simply Re<F_Ldelta,tau0>>0.
The executed full-X damping also subtracts
t0(Q0/v0²) Re<V0,L_delta>_X at leading order. Even positivity of the
initial optical pairing would not by itself pay this subtraction and
the finite-h/path errors. Native ac6 proves the full-X number positive;
it does not provide a signed lower bound for the combination (19).

One explicit sufficient lower certificate from its printed norm estimates
would be

  s² delta[(1-t0)Q0-C_A z0/4]
                   -C_A C_R s³-E_h^test-E_path>0.            (P10)

The present frozen data have not been shown to satisfy (P10), and it is
not asserted necessary. In particular no unpriced comparison
Q0>C_A z0/3 is inserted when t0=1/4. Direct evaluation of the signed
kernel combination (19) can be stronger than this absolute-error test.

## 6. Normalized optical lower bound and the actual scalar price

The interval enclosures (16), (18) give (21). If a margin D is positive,
then |M_a|>=D with the stated sign. By (3),

  2gamma|M_a|=|integral_Sigma b v_a dS|
                         <=||b||L2(Sigma)||v_a||L2(Sigma).

The current v_a is not zero: f is not zero and nu0·nu_a>0 on the native
chart. Division gives (22). This is a physical-area lower bound for the
actual current b, not one for a substituted source or old q0.

When M_a is nonzero, put c_B=-||r||0²/(2M_a), f_B=c_B v_a.
Then the ordinary outer residual contribution is W_out=-c_B V_a.
Its optical pairing is -c_B(2gamma M_a)=gamma||r||0²=Pi,
so ell_D(R-W_out)=0 exactly. Since the coefficient c_B is real,
f_B is an allowed real whole-wall ordinary profile. For any homogeneous
wall norm N, its exact norm is |c_B| ||v_a||N. Dividing by e proves
(24). The full native geometry controls every fixed C^j seminorm of
v_a. Multiplying a fixed complete collar extension by c_B yields its
ordinary linear ambient cost with the same scalar multiplier.

No actual new displacement of that size is taken here. The remaining
outer chart, gap, inverse and mixed-response reserves must be compared
with it before a physical step. Likewise the separate R4 augmented
price argument remains an author object and is neither cited as a fact
nor reproved here. A scalar price is only one input to that later issue.

## 7. Direct attempts and precise failure of the shortcuts

First attempt: use the native source/profile proximity and first-return
angle. Equations (19)–(20) are the complete consequence needed for the
optical moment. They leave the signed Acal(d_delta) and the actual source
and transport errors. The available proximity is measured in Yplus/X;
no paid inequality compares its Acal-weighted error to Q0 on this member.
Replacing the existing f, shrinking its bump, increasing its Fourier
order, decreasing delta, or choosing a smaller h to force this comparison
would be a new initial qualification. It is forbidden by this assignment.

A small algebraic stress test shows why an inference using only the
printed norm-proximity information is unsafe. On R² with Euclidean
X norm, let Q=diag(1,epsilon^4), V=(epsilon,1) and Z=(-epsilon,1),
0<epsilon<1/32. Then ||V-Z||/||Z||<1/16,
(V,Z)>0, but (V,QZ)=-epsilon²+epsilon^4<0. The positive contraction
Q plays the abstract role of the weaker radiation pairing. Its damping
subtraction is positive, so subtracting it does not repair the sign.
This refutes only a general Hilbert-norm shortcut. These vectors are
not the actual CB source and prove no physical failure on the seed.

Second attempt: apply positivity of the radiation Gram or of T_B*T_B
directly. These give nonnegative self-pairings; the relevant number is
the cross-pairing of the actual residual with the current shape field.
If b=0, the condition is Re(q_B conjugate(T_B*r))=0 pointwise, not
T_B*r=0. On a nonzero-q_B patch it allows T_B*r=i beta q_B with
beta real and variable. A complete PDE realization is needed to decide
whether this occurs; assigning such a phase freely is not an adjoint
construction. Positivity therefore does not decide (21) or b=0 here.

The physical counterexample search is inconclusive. M_a=0 could occur
while b has other nonzero moments; no body with b=0 and raw distance
at least e/4 is produced. Conversely no successful frozen signed margin
has been obtained. R49's radial translation sign is for an additional
initially qualified member, not this ac6 pair; its new row bias and radial
access are not transplanted. No nonradiating mode or freely chosen wall
phase is promoted into an actual separator.

The completed bounded result is outcome (c): (11)–(20) isolate the full
signed physical quantity, including the specific full-X damping and the
already executed current-outer transport. Its useful positivity remains
open. This is neither an impossibility theorem nor a claim of paid
quarter-error target occupancy, infinite renewal, or an exact CB pair.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# Result: one exact frozen-source sign test, still unpaid

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No fact_submit.
Assignment R6 outcome: **(c)**. Route worth continuing: **uncertain**.

The actual divisor b on the frozen ac6 first-H output has not been
proved nonzero with a useful normalized bound, and has not been proved
zero. There is no conclusion about its b=0 raw-distance alternative at
e/4, no physical impossibility result, and no affordable next update.

The new whole calculation evaluates the proposed known-profile moment
in terms of the SAME complete source and the already executed motion.
It isolates a damping-adjusted source functional which was not exposed
by the previous current-moment formula alone:

  M_a=Re<F_Va,F_Ra>_L2=S_h+T_path,
  S_h=Re[<F_V0,F_R0>_L2
          -(1/4)(||F_V0||L2²/||V0||X²)<V0,R0>_X].

The second term is forced by the native full-X damping. It cannot be
dropped even if the initial FF4 pairing is positive. T_path is the
exact current-outer transport term in S6, bounded by

  E_path=a Lresp ||F_R0-aF_V0||L2
                 +(a² Lresp/2)(||F_V0||L2+a Lresp).

The source functional is fixed by the original outer body and profile.
Its exact physical-aperture expression is S11–S12. It contains all
complex aperture masses, their zero-mass spreads, the full positive-h
three-vector coefficient, the linked original load, all Gram cross
terms, the six actual root equations and the full complementary field.
The exact signed error (S13) is enclosed BEFORE any sign conclusion.
Its upper bound E_h^test is at most C_A times the ALREADY paid Eplus;
the sharper scalar kernel constants retain mass/spread information.
No source derivative or new small-h qualification is used.

At leading order, old half-turn parity cancels the passive even term
only in this one initial test. The remaining signed kernel quantity is

  Gamma_delta=Re[(J_delta g_delta/2)
                     (kappa(y_delta)-kappa(Ty_delta))],
  Gamma_delta=delta[(3/4)||F_V0||L2²+Re Acal(d_delta)],
  ||d_delta||Yplus<=z0/4.

The entire old passive term remains in the actual residual, executed
damping and transport. No parity is assumed at the new nonaxisymmetric
wall. The available upper errors do not certify that Gamma_delta beats
the finite-grid, finite-h and current-outer debits.

Either strict frozen inequality

  sigma S_n>E_h^test+E_path,
  sigma s² Gamma_delta>C_A C_R s³+E_h^test+E_path,
  sigma in {+1,-1},

would certify a margin D>0 and the physical lower bound

  ||b/e||L2(Sigma)>=2gamma D/(e||v_a||L2(Sigma)).

Neither inequality is established here. An interval containing zero is
inconclusive; a zero moment for v_a does not imply b vanishes everywhere.
The scalar real profile from the previous reduction has the transparent
normalized price

  f_B=-||F_R||L2² v_a/(2M_a),
  ||f_B||N/e=(||F_R||L2/e)² ||v_a||N/[2(|M_a|/e)].

All fixed physical Cj and H4 profile/extension costs are retained. This
records what a passed sign margin would pay; it does not repeat or
establish the general augmented price theorem. A small nonzero M_a
without its normalized size would still leave affordability open.

Two attempted shortcuts were audited. The native full-X proximity and
angle leave the missing optical comparison explicit in S20. Radiation
Gram positivity is a self-pairing fact and does not sign this cross term.
A two-coordinate stress test refutes only the abstract norm shortcut;
it is explicitly not a physical CB counterexample. No actual b=0
separator was produced. R49's newly qualified radial member was read
for its source-margin method and is not substituted for the frozen pair.

The next useful question is the sign and normalized magnitude of the
specific S_h+T_path, or an independently paid enclosure of S_n relative
to the displayed errors, on the literal frozen source. It should use
the full complex sums rather than another asymptotic or positive-norm
replacement. If this known profile fails, a different ACTUAL moment of
b could still succeed; failure would not decide the whole divisor.

This is the end of the bounded assignment, with no successor started.
The original exact distinct CB equality and infinite renewal remain
open. Main controls any independent whole review and sole native gate.

<!-- END RESULT.md -->

<!-- BEGIN COST_LEDGER.md -->

# Exact source, normalized divisor, and physical cost ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
No number in this ledger is a newly evaluated numerical sign certificate.

| Quantity | Definition and source | Paid scope |
|---|---|---|
| k,d,p | Preassigned k,d; coefficient-one exp(ikd·x) | Unchanged physical experiment |
| delta,n,h*,rows,routes,A_n,roots | Native ac6 fixed finite instance | No reselection, refinement, bias or retuning |
| f and all F_j | Native actual odd trigonometric profile | Chosen before n,h; held fixed |
| a | t0 Re<V0,R0>_X/v0², t0=1/4 | The already executed parameter, not a new FF4 damping |
| q_u,v_u,V_u,tau_u | Actual current outer solver, material normal and area | Native complete inverse and profile transport |
| Lresp | Native ac6 P5.3 complete Yplus response Lipschitz constant | Includes source, observer, normal/area and all radiation modes |
| p0 | ||r0-a tau0||L2<=e0 | Exact residual and native linear-step norm identity |
| E_path | S6 | Upper bound for the TWO exact transport terms; no parity deletion |
| Q0,chi0 | ||tau0||L2² and Q0/v0² | Fixed radiative size and full-X fraction, both actual |
| Qobs | J*J for the declared X->L² angular map | Fixed observer Riesz operator; no control inverse |
| C_A | ||(Qobs-t0 chi0 I)V0||X | Exact source-test norm, independently bounded by T0 |
| kappa | Acal applied to the COMPLETE old-housing Poisson column | Actual forward kernel, not a chosen source or incident column |
| K_kappa,0,K_kappa,1 | Supremum and full source Lipschitz bounds | <=C_A times the original native kernel bounds; physical metric factors retained |
| mu_h,j | Complete complex normalized aperture traces, j=1,2,3 | Actual masses AND all zero-mass spreads |
| nu_bg | Complete complementary original-plane trace | Actual signed term; observation norm <=C_bg K0plus h³ |
| Ghat_h,bhat_h | Full normalized Gram and linked unit-plane load | Every cross term and actual same-root physical lift |
| c_h-c_n | Exact full inverse expression S17 | e_c=2(Delta_b+kDelta_G C_c)/(kg_K); all three entries |
| e_mass,d_ap,M_TV | Native total mass error per column, physical diameter, full TV | First source derivative only; no first-mode substitute |
| E_h^test | S14 | Exact signed error S13 enclosed; <=C_A Eplus |
| C_R s³ | Native finite-grid/passive/feedback source remainder | Same already selected n; no new quadrature |
| Gamma_delta | Full damping-adjusted signed kernel S19 | Sign and useful lower bound OPEN |
| D/e | A positive source margin divided by actual updated e | Not certified positive on this member |
| b/e | Actual 2gamma Re(q_B conjugate(T_B*r))/e | Conditional lower bound S22; no evaluated useful divisor |

The complete original source debit is

  e_Hplus=sqrt(3)(K0plus e_mass+K1plus d_ap M_TV),
  Eplus=C_bg K0plus h³+e_Hplus C_c+(H_K+e_Hplus)e_c.

The accepted source choices include
Eplus<=min(s²ell eta/32,s²ell/64),
C_R s³<=min(s²ell eta/32,s²ell/64),
Delta_G<=g_K/2 and all original six-root/complementary thresholds.
With e>=47e0/64 and e0>=(1-eta/16)s²ell,
E_h^test/e<=C_A min(32eta,16)/705. These are upper debits only.

## Same-profile physical norms

For j>=0 define C^j(Sigma) by the sum of the suprema of induced covariant
derivatives through j. Define H4 by the square-sum of their L² norms
through four. Let A_Sigma be the actual physical area of Sigma_a.
Set N_j=sup_Sigma |nabla_Sigma^j v_a|. The native all-order chart,
inverse-map and normal estimates give finite explicit N_j from

  v_a(Psi_(a f)y)=f(y) nu0(y)·nu_a(Psi_(a f)y).

Each derivative is the finite Leibniz/chain sum in derivatives of f,
nu0, nu_a, Psi_(a f)^(-1) and the induced metric. All those data belong
to the already paid native outer chart; no norm of an unknown inverse
controller defines them. Consequently

  ||v_a||Cj<=sum_(i=0)^j N_i,
  ||v_a||L2<=sqrt(A_Sigma)N_0,
  ||v_a||H4<=sqrt(A_Sigma sum_(i=0)^4 N_i²).

The area is the integral of the exact native area Jacobian. In
particular N_0<=||f||infinity. A chosen CURRENT collar of positive
width r_col has the real ambient extension

  Ext_a g(y+r nu_a(y))=chi_a(r) g(y)nu_a(y).

Its Cj norm is at most E_a,j ||g||Cj, where E_a,j is the finite product
sum of derivatives through j of the current nearest projection,
normal, cutoff and collar coordinates. The factors include inverse
powers of the chosen positive collar width. They are finite
geometry constants, not asserted uniform across changes of state.

If the source margin D>0 is actually certified, the scalar correction
in S23 has every one of these normalized profile and linear-extension
costs multiplied by zeta²/[2(D/e)], zeta=||r||0/e<=1.
This is not permission to impose the strict margin after freezing.

## Remaining physical obligations

The outer first-H path has already spent a fixed part of the chart,
gap and response reserve. Its actual first output meets the native
five-input class tests, but the new hypothetical f_B has to be compared
with those REMAINING allowances. Its real extension, inverse, regraph,
full field and mixed ordinary/phase remainders would all be charged.
No such new comparison has passed in this packet.

The inner geometry is unchanged here, with every positive channel,
reach and complete inverse retained. No N37 carrier or retuning is
executed or priced anew. The general R4 strong-range/H4 conversion is
not a new predecessor. Useful augmented approximation at e/4 remains
open even if a qualitative nonzero divisor were later supplied.

<!-- END COST_LEDGER.md -->

<!-- BEGIN SOURCE_LEDGER.md -->

# Actual reading, source conventions, and scope ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Every new inference stays inside this single author object.

## Steering and continuity

TASK.md was read first. The controlling common file is
activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/PARALLEL24_COMMON.md;
it and INTERFACE.md were read in full. PROBLEM.md, the current opening
of OPERATOR.md and expert_guidance/GUIDANCE.md were read; long guidance
was displayed in overlapping bounded spans after output truncation.
The full pinned PHAROS_LONG_TERM_TASK.md was read. SOURCE_INDEX.md's
relevant physical/accepted-input rows and full READING_LEDGER.json were
read; no claim of rereading all historical linked sources is made.

The specific current TASK and common instructions prohibit fact_submit,
Goal operations, new actors and an automatic successor. The sole gate
is controlled by main. This packet follows that specific boundary.

Own R4 S, complete P, RESULT, source/cost/parameter ledgers, self-audit,
state/dependency/receipt files and complete natural report
worker_report/closureadjoint/20261023T121442Z.md were read. Its WHOLE
duplicates these components; its checksum is checked rather than
claiming an additional independent proof reading of the duplicate.
R4 AUTHOR0f7a52b8f864b0b5 and obstacle1f5a90d779c65ce4 are awareness,
not accepted predecessors. General range/price conversion is not redone.
Main reception2cea0052fb37fde1 was retrieved and read in full.

## Native facts personally checked at carrying scope

| Fact | Fresh retrieval and reading | Use |
|---|---|---|
| ac6edaca56e3ddfa | Full fresh statement; proof §§0–1,3–4,5.3–5.4,7–8 read. Fresh complete proof byte-compared to own prior snapshot. | Literal frozen initial and first output, true transported V_u, positive residual, complete Yplus Lipschitz and full finite-h source/choice order. Its later whole-inner freedom is not used. |
| 9c6765dbbdd8695f | Fresh statement/proof retrieved; incorporated rank statement and proof §§0–2 read through full kernel/FF4 formula. Main generic theorem is not invoked. | Entire outgoing inverse, original load, actual real shape derivative, physical-area Poisson and full angular kernels, all finite source derivatives. |
| edce6d1507222d53 | Fresh statement/proof retrieved; statement parts1–4 read, especially original optical law and complete source/Green conventions. | Optical law and correct FF4 normalization, full physical source and outgoing uniqueness. Rotational or matched-wall rigidity claims are not used. |

Fresh complete statement/proof snapshots are in native/. Preservation of
their historical AUTHOR headers does not override their fact-graph
membership; native fact_get supplied them. Snapshot bindings and reading
scope are separate: saving a full proof does not mean reading every part.
No new accepted fact is asserted by this packet.

Native affc6ad13adab66d and be009316fe50f7a8 source machinery is used
through the complete accepted ac6 P8 statement of its carrying
identities and bounds. There is no claim of a fresh full reading of
those longer predecessor proofs here. Native3079 and 91c179 are part
of the previous R4 context, not carrying inputs to this new source test.

## Author leads and exact nontransfer

GM search preceded the new proof. Fresh fact_search found nearby native
conditional endpoint and renewal objects, but no accepted evaluated
optical margin for this frozen source. The verification search returned
unrelated source/cavity outcomes; they are not verdicts on this packet.
Search relevance is not correctness evidence.

R49 AUTHOR5fb96e13946b0efa was retrieved as a whole; its fixed-member
statement§1 and P2 source-moment proof were read. Its signed transfer
method is credited. Its additional initial radial design and sign
qualification do NOT apply to the frozen ac6 first output. Native16b7's
radial/access scope is not adopted as a property of these old routes.

closureprice R4 AUTHOR7e058d027c562c79 was retrieved as a whole. P1,
the native mass/spread/coefficient passage of P2, and its full
COST_SOURCE_LEDGER were read. It is credited for making the exact
complex aperture mass-plus-spread bookkeeping especially explicit.
The corresponding identities are reconstructed here from native ac6
and the complete Poisson solver. Its phase-current theorem is not used.
R3 and newer R5 search summaries supplied scope awareness only; their
proofs are not claimed read and no result is adopted from them.

## Conjugations, finite-h source and domain

All Hilbert products are conjugate-linear in their first entry. Acal(w)
uses the fixed test in its first entry, so it is COMPLEX LINEAR in the
physical source. Therefore c_h,j appears without conjugation in S11–S13.
The real part is taken after the complete signed sum. T_B* is the
ordinary Hilbert adjoint for complete angular/physical wall areas.

F_h and F_n in the Schur equations are ORDINARY far fields. F_w, r_u and
tau_u in every observation/optical equation are FF4. The factors 4pi
and gamma=k/(16pi²) are retained. Kernel source tests preserve physical
surface measure and native source-distance/chart factors.

The old W0 on G_C is used solely for the initial native source identity.
Every new-outer response and path term is taken from its own actual
complete exterior. No inward continuation of U_Ba, artificial wall
measurement, extra physical incident direction, truncated Gram or
deleted resonant eigenspace enters the proof.

No aperture, root, coefficient or background derivative is taken.
The only source derivative is the fixed-surface Poisson-kernel
Lipschitz bound already paid by native ac6. The outer path Lipschitz
constant is the complete native forward estimate, not differentiation
of a C0 source error.

## Operational and literature scope

Skills applied: query-memory, direct-proving and construct-counterexamples.
The immediate-conclusions skill was consulted for orientation; no separate
claim from it is adopted as a fact. The two-coordinate stress test is
elementary algebra and expressly not a physical CB construction.
No new external result is used, so there are no external_refs.
No mathematical computation, gate, Goal call, new actor, private-memory
access, external message or publication is performed. Previous packets
are preserved. A timestamped natural report and exact GM evidence
readback complete this one bounded return.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closureadjoint",
  "assignment": "R6",
  "status": "AUTHOR_UNVERIFIED",
  "outcome": "c: isolated exact signed source quantity; positivity remains open",
  "frozen_fact": "ac6edaca56e3ddfa",
  "frozen": {
    "physical_data": "preassigned k,d, coefficient-one p=exp(ikd.x)",
    "pair": "D=D*, B=B_a actual first-H output",
    "design": "same delta, finite even n, n-dependent real rows and routes, positive h*, A_n and all six roots",
    "outer_profile": "same native odd finite trigonometric f and every derivative norm",
    "path": "already executed Psi_(u f), 0<=u<=a=t0 Re<V0,R0>_X/v0^2, t0=1/4",
    "new_parameter_choices": false
  },
  "observers": {
    "X": "H2(50/k<|x|<52/k) plus complete complex FF4 H2(S2)",
    "Yplus": "H2(46/k<|x|<54/k) plus complete complex FF4 H2(S2)",
    "optical_pairing": "complete L2(S2), distinguished from X",
    "inner_product": "conjugate-linear first; Acal linear in the physical source"
  },
  "dependency_order": [
    "Use native frozen B0,f and complete operators to define V0,tau0,v0,Q0,chi0,Qobs,xi0,C_A,Acal,kappa",
    "Keep actual positive-h lifts, all aperture measures, background, full Ghat_h,bhat_h and same-root c_h",
    "Evaluate exact signed source S_h or its model S_n with full error E_h^test",
    "Retain actual executed a, all current tau_u and exact T_path with native E_path",
    "Test frozen two-sided margins D_sigma or D_sigma^lead without changing any input",
    "Only if a strict margin is proved, read off normalized divisor lower bound and real scalar-profile costs"
  ],
  "source": {
    "identity": "R0=Obs E_C[g_delta dS-nu_bg-sum_j c_h,j mu_h,j]",
    "coefficients": "c_h=(A_n-ik Ghat_h)^(-1)bhat_h, all three entries",
    "coefficient_error": "full exact S17; no removed Gram cross term or unlinked load",
    "apertures": "all complex masses and zero-mass spreads in S12",
    "background": "full signed nu_bg; observation debit C_bg K0plus h^3",
    "native_error": "Eplus=C_bg K0plus h^3+e_Hplus C_c+(H_K+e_Hplus)e_c",
    "test_error": "E_h^test<=C_A Eplus; actual signed identity S13 retained",
    "finite_grid": "C_R s^3, same original n and passive/feedback source",
    "source_derivatives": "none; only native fixed-surface kernel source Lipschitz bounds"
  },
  "moment": {
    "exact": "M_a=S_h+T_path",
    "damping_adjustment": "S_h=Re(<tau0,r0>_L2-t0 chi0<V0,R0>_X)",
    "transport_bound": "E_path=a Lresp p0+(a^2 Lresp/2)(T0+a Lresp), p0<=e0",
    "leading": "Gamma_delta=Re Acal(L_delta) with explicit signed kernel S19",
    "parity_limit": "passive even term cancels only in initial Acal test; remains in whole R0,a and path"
  },
  "conditional_cost": {
    "margin": "D_sigma=sigma S_n-E_h^test-E_path, sigma=+1 or -1",
    "lower": "||b/e||L2>=2gamma D_sigma/(e||v_a||L2), only when D_sigma>0",
    "profile": "real f_B=-||F_R||L2^2 v_a/(2M_a)",
    "norm": "||f_B||N/e=zeta^2 ||v_a||N/(2mu), zeta=||F_R||L2/e, mu=|M_a|/e",
    "physical_extension": "full current collar extension constants E_a,j retained",
    "affordability": "not established"
  },
  "unresolved": [
    "actual signed margin and useful D/e",
    "b nonzero with paid useful normalized size, or genuine proof b=0",
    "b=0 raw-distance comparison with e/4",
    "whole augmented target occupancy and physical cost comparison",
    "infinite renewal and original exact distinct CB endpoint"
  ],
  "external_refs": [],
  "fact_submit_calls": 0,
  "mathematical_computations": 0,
  "new_actors": 0,
  "goal_calls": 0,
  "automatic_successor": false
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN SELF_AUDIT.md -->

# Author audit of the frozen optical source test

AUTHOR_UNVERIFIED. This is author checking, not an independent verdict.

1. The physical pair is exactly D*,B_a from ac6. The original k,d,p,
   finite n,h, gap, f, all rows and roots are unchanged.
2. The master X and Yplus retain their original volume and full complex
   H2 angular components. Optical pairings use full L² FF4 only, with
   its distinct norm explicitly marked.
3. Native inner products are conjugate-linear first. Acal is linear in
   the second/source argument. All complex source coefficients and
   signed background/spread terms use the resulting conjugations.
4. Differentiating the native optical law uses the actual real shape
   derivative. This rederives b and its known-profile moment without
   importing the unverified R4 strong range theorem.
5. The full-X damping produces the subtraction t0 chi0 A0. It is
   present in the source test, not absorbed in an unsigned remainder.
6. The current-outer transport has two exact terms. Both current tau_a
   and all intermediate tau_u remain. Their bound uses the native
   complete Yplus Lipschitz constant and p0<=e0.
7. Qobs is the fixed observer operator J*J. It contains no unknown
   target inverse. Its quadratic norm formula and contraction bound
   give C_A before evaluating a physical source sign.
8. All physical lift modes, the entire complement, three coefficients,
   six roots, linked original-plane load and full Gram entries remain.
   The exponentially small t_h cancels in the normalized equation.
9. Aperture mass errors are summed per column before the sqrt(3)
   vector bound. Spreads use complex measures with full TV and the
   actual physical diameter. The metric/chord factors agree with
   native K1plus. No hidden constant is set to one by norm identification.
10. The exact signed finite-h error appears before its absolute upper
    enclosure. C_A Eplus is an upper debit, not a source lower bound.
11. Half-turn cancellation is used only at the initial torus and test.
    The passive even term remains in the full residual, damping and
    path error. The new wall has no assumed half-turn symmetry.
12. The finite-source error and the already executed path are never
    removed by taking h to zero or selecting a new finite design.
13. A signed moment margin is sufficient for a lower bound on ||b/e||.
    A zero moment of this one profile is not proof b=0. The raw sharp
    distance/e comparison in that branch is therefore not evaluated.
14. The explicit real scalar profile has the exact normalized price
    S24, but it is conditional. No useful margin is claimed. Its full
    nonlinear geometry/response and remaining-reserve comparison is
    not replaced by finite linear seminorms.
15. The abstract positive-contraction example refutes only the norm
    shortcut. It is not a physical target, hidden adjoint or impossibility
    theorem. The physical counterexample screen remains inconclusive.
16. R49's extra initial sign qualification is not transplanted. R4's
    strong-range/price theorem and priceR4's phase law are method/context
    only; every new claim here is proved within this one author object.

First unpaid quantity: the sign and useful normalized magnitude of
S_h+T_path, equivalently a successful source enclosure (S21), for this
literal frozen source and executed profile. Two direct attempts have
isolated, but not paid, that signed comparison. No universal obstruction
is inferred from this failure.

The current task explicitly requires a bounded whole return and forbids
a gate or automatic successor. This return obeys that scope. The main
mathematical goal remains open; independent whole review belongs to main.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closureadjoint",
  "assignment": "R6",
  "status": "AUTHOR_UNVERIFIED",
  "accepted_new_facts": [],
  "new_author_result": "Complete frozen-source optical moment identity with full-X damping subtraction, exact aperture/background/three-coefficient signed test, paid native error enclosures and conditional normalized scalar price",
  "actual_positive_divisor": "unproved",
  "actual_zero_divisor": "unproved",
  "useful_margin": "unproved",
  "quarter_error_occupancy": "not established",
  "physical_counterexample": "not constructed; screen inconclusive",
  "route_worth_continuing": "uncertain",
  "recommended_next_step": "Evaluate the exact signed source test S_h and current path correction, or certify S_n against their complete native bounds, without another source or parameter selection.",
  "prior_R4": "preserved unchanged",
  "protected_state_mutated": false,
  "fact_submit_calls": 0,
  "goal_calls": 0,
  "new_actors": 0,
  "automatic_successor": false
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
  A["native ac6: same finite positive-h source and executed first path"]
  B["native 9c6765: full outgoing solver, actual shape and Poisson kernels"]
  C["native edce6: complete optical law and FF4 source conventions"]
  D["Internal: actual b and current profile moment"]
  E["Internal: full-X damping-adjusted source functional and exact transport"]
  F["Internal: complete mass/spread/background/Gram/load source enclosure"]
  G["Internal: old parity reduction and signed Gamma_delta"]
  H["Conditional normalized divisor and scalar profile price"]
  R["Outcome c: actual useful signed margin remains open"]
  L["AUTHOR R4, priceR4 and radial R49: methods/context only"]
  A --> D
  B --> D
  C --> D
  A --> E
  A --> F
  B --> F
  E --> F
  A --> G
  E --> G
  D --> H
  E --> H
  F --> H
  G --> H
  H --> R
  L -. "no accepted dependency" .-> R

<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN NATIVE_BINDINGS.json -->

{
  "execution_backend": "PHAROS",
  "status": "EXACT_NATIVE_SNAPSHOT_BINDINGS_NOT_NEW_VERIFICATION",
  "normalization": "Exact fresh fact_get text plus one terminal LF if absent",
  "snapshots": [
    {
      "fact_id": "ac6edaca56e3ddfa",
      "path": "native/ac6edaca56e3ddfa.statement.md",
      "sha256": "438f95713f5aef3b506224ec2aadbefb3c0f2f68fc07de19680e878868c66576"
    },
    {
      "fact_id": "ac6edaca56e3ddfa",
      "path": "native/ac6edaca56e3ddfa.proof.md",
      "sha256": "f4d203cfc60e6cce8a2c637875392faa07657be2713b01872aa4b5f0a6990661"
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "path": "native/9c6765dbbdd8695f.statement.md",
      "sha256": "43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b"
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "path": "native/9c6765dbbdd8695f.proof.md",
      "sha256": "10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07"
    },
    {
      "fact_id": "edce6d1507222d53",
      "path": "native/edce6d1507222d53.statement.md",
      "sha256": "5cd392a9313ab6815e2f6c2d8082c87d92a1161dd86f15cd148797ab2009618b"
    },
    {
      "fact_id": "edce6d1507222d53",
      "path": "native/edce6d1507222d53.proof.md",
      "sha256": "83501890d4401a76a7e02fd3e7b319c1eb2832ec3742c2437e725c301a59c387"
    }
  ]
}

<!-- END NATIVE_BINDINGS.json -->
