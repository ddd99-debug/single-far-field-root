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
