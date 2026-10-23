# closureadjoint R8 — complete frozen optical Gram packet

execution_backend: PHAROS. AUTHOR_UNVERIFIED / PARTIAL.
One bounded whole S/P/RESULT. No native gate or physical reselection.
Plan finding 324c64298f2c7c5c. Frozen useful comparison remains open.


<!-- BEGIN S.md -->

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

<!-- END S.md -->


<!-- BEGIN P.md -->

# Proof — independent atomic Gram test on the unchanged first output

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Every new assertion below is internal to this single whole author object.
Native dependencies are a29d2dae13ff679c, ac6edaca56e3ddfa,
9c6765dbbdd8695f, edce6d1507222d53 and affc6ad13adab66d.
No author finding is used as a premise.

## 1. What zero density means for the proposed test

Fact a29d2dae13ff679c S2 gives the exact current formula
b_a=2gamma Re(q_a conjugate(T_a^*r)). Its Poisson adjoint uses
physical area on Sigma_a and ordinary angular area. Thus for every
real smooth g_a,

 (2gamma)^-1 integral b_a g_a dS
   =Re integral conjugate(T_a(q_a g_a))r
   =Re<H_a,r>_0.                                        (P1)

This identity is global on the complete wall. It holds through every
zero of q_a and every nodal crossing. We do not form H_a/q_a or an
analytic real quotient, and impose no fictitious incoming extension.
The exact criterion and all incoming-source compatibility needed for
that criterion belong to accepted a29 at their stated scope.

Zero b_a implies (P1) is zero for our test. The converse from one
vanishing test is not used. All plane-direction families below are
mathematical Green kernels, not additional physical illumination data.

The actual outer shape derivative is R'_u=-V_u, by ac6 P5.3. Therefore

 r=F_R0-aV-I_path,
 I_path=integral_0^a(F_Vu-V)du,
 ||I_path||0<=Lresp a²/2.                                (P2)

This is an exact integration of the already executed path. In
particular the parameter a will never be chosen from an angular
inner product.

## 2. Strict Gram positivity from the actual point singularity

The atomic field underlying A is
w_Z=-J q0(y)(P_0,y-P_0,Ty)/2.
The points y and Ty are distinct, J>0 and q0(y) != 0, by the native
selection. Both this field and E_0(q0 f) are outgoing and homogeneous
on the connected G_B0.

Suppose A=cV for a complex constant c. Complete far-field uniqueness
would give w_Z=c E_0(q0 f) on G_B0: the outgoing spherical expansion
outside an enclosing sphere has all coefficients zero for the
difference, and unique continuation propagates this through G_B0.
The right-hand side has a smooth conormal on the complete wall,
since q0 f is smooth and the complete exterior solver has smooth
boundary regularity.

Take the normal trace at wall points z' near y but distinct from y
and Ty. Native 9c Part I §§2–4 gives the physical-area kernel

 partial_nu P_0,y(z')=K(z',y),
 Re K(z',y)=(2pi)^-1|z'-y|^-3+O(|z'-y|^-2),
 Im K(z',y) smooth.

K(z',Ty) is smooth near y. Multiplication by the fixed nonzero
complex coefficient -J q0(y)/2 leaves a nonzero order-three
singularity. It cannot equal the smooth conormal of c E_0(q0 f).
This contradicts the exterior identity. The same argument covers c=0.
Moreover V cannot vanish, since v>=7z/8>0 and vanishing complete FF4
would force its entire observed field to vanish.

The two angular vectors A and V are consequently complex linearly
independent, hence real linearly independent. For real x1,x2,

 (x1,x2)G(x1,x2)^t=||x1 A+x2 V||0²

is positive for every nonzero real pair. In particular G22>0 and
det G>0. Completing the square yields

 ||A-tV||0²=G22(t-G12/G22)²+det(G)/G22>0.                 (P3)

Minimization over the explicit compact interval I gives exactly the
clamp formula in S4. This proves a strict, source-specific margin,
not a full-X-to-angular norm conversion.

## 3. The actual damping coefficient lies in a fixed interval

Put Lhat=delta^-1 L^- and
A_delta=Re<Lhat,V0>_X/v². By the TWO native approximation bounds,

 ||Lhat-V0||X<=z/4, v>=7z/8,
 |A_delta-1|<=2/7.

Hence 5/7<=A_delta<=9/7. Odd-even orthogonality is valid in the
exact master X because its individual Cartesian derivative terms
are invariant under T; the same is true on the sphere. Thus

 gpair=delta A_delta v².

For the actual epsilon in R0=s²L+epsilon, (3) gives

 |Re<epsilon,V0>_X|/(s²delta v²)<=A_delta/16.

Substitute the ACTUAL ac6 rule for a, obtaining

 kappa=t0[A_delta+
            Re<epsilon,V0>_X/(s²delta v²)]
       in [(1/4)(15/16)(5/7),(1/4)(17/16)(9/7)]
       =[75/448,153/448].                               (P4)

No asymptotic replacement of kappa by 1/4 is made. These rational
bounds are evaluated consequences of the old source and first-step
predicates. They do not imply an angular alignment.

## 4. Physical-area smoothing and its price

Use the angular coordinate disk in S5, with radius sigma0 small
enough that its closure and its half-turn are disjoint. J0 is positive
on its compact closure. Direct change of variables gives

 integral beta_sigma dS0
 =N_sigma^-1 integral beta(t)J0(theta_*+pi+sigma t1)dt=1,
 J_min<=N_sigma<=J_max.

Rotational invariance of B0 and p gives q0(Tz)=q0(z) and
P_0,Tz(x)=P_0,z(Tx). The exact Poisson formula therefore yields

 A_sigma=-J/2 integral beta_sigma(z)q0(z)
                         [Q_0(.,z)-Q_0(.,Tz)]dS0(z).    (P5)

The bracketed vector multiplied by q0 is C1 from the coordinate
disk into angular L². This follows directly from native 9c's
complete smooth FF4 kernel, or ac6 P2 with the indexed plane loads.
Let C_at be J/2 times a Lipschitz majorant of this vector in those
angular coordinates. Since every point in the bump is at angular
distance at most sigma, (P5) gives ||A_sigma-A||0<=C_at sigma.

The selection in S6 ensures ||A_sigma-A||0<=m_*/8<=m_kappa/8.
Set H=W_kappa+(A_sigma-A). Cauchy-Schwarz gives

 Re<H,W_kappa>_0
 >=m_kappa²-||A_sigma-A||0 m_kappa>=7m_kappa²/8,
 7m_kappa/8<=||H||0<=9m_kappa/8.                         (P6)

Both zeta_sigma and f are real and T-odd. Thus H is exactly odd.
The real profile g0=zeta_sigma-kappa f has L1 norm at most
J+kappa||f||L1. No complex multiplier was used to improve the pairing.

For a multiindex of order l, angular derivatives of beta_sigma
are bounded by J_min^-1 sigma^(-l-2) times the corresponding fixed
derivative of beta. Their L² bounds have power sigma^(-l-1),
because the support area is O(sigma²). The fixed metric and chart
conversion matrices give the Cj and Hj estimates on Sigma0.
The surface map Y_u and its inverse have bounded derivatives of
every fixed order on this one paid compact path. Leibniz applied to
g_u composed Y_u=c_u g0 gives (8), including derivatives of c_u and
all metric conversions.

The old global derivative bound 3/4<=singular values(DPsi)<=5/4
implies j_u^S<=25/16. Also |c_u|<=1. Thus
||g_a||L2<=5||g0||L2/4. The two lobes have disjoint support and equal
L² norms, so
||zeta_sigma||L2=J||beta_sigma||L2/sqrt(2).
Another change of variables gives
||beta_sigma||L2<=sigma^-1 sqrt(J_max)||beta||L2/J_min.
These prove the explicit L² price.

The scale sigma is chosen only for a mathematical test on the
already fixed body. It neither shrinks a physical channel nor
modifies n,h,delta,a or the original f.

## 5. Kernel transport without a concentration-dependent derivative loss

The exact current response, pulled to Sigma0, is

 H_u=integral_Sigma0 K_u(y)g0(y)dS0(y),                  (P7)
 K_u=j_u^S c_u (q_u composed Y_u)(Q_u composed Y_u).

This retains the actual normal, area, conormal and full FF4 kernel.
A point column still means a unit mass with respect to CURRENT
physical area. The displayed j_u^S is the one necessary change of
integration measure; it is not incorporated a second time in Q_u.

Here are forward definitions that certify C_dotK and its finiteness.
On the fixed truncated exterior, use the complete weak operator
A_u from ac6 P5.2, with all outgoing sphere DtN multipliers. Its
inverse norm is at most K_B. The original plane load ell_p and the
mathematical indexed loads ell_omega for exp(-ik omega·x) on S45
are independent of u, because the ambient map is the identity there.
Write

 L_p=||ell_p||, L_Q=(integral ||ell_omega||²domega)^(1/2),
 B_f=c_A1||f||C1,

where the weak dual norms and c_A1 are the native ones.
The matrix coefficient formula in ac6 P5.2 yields a finite C_coef
such that coefficient derivatives in u through W3,infinity are
bounded by C_coef||f||C6 on the compact path. This constant is a
maximum of derivatives of det F and det(F)F^-1F^-T on the paid
matrix ball, times the fixed collar extension bounds.

For either load ell, differentiation gives

 u_ell=A_u^-1 ell,
 dot u_ell=-A_u^-1(dot A_u)u_ell,
 ||dot u_ell||H1<=K_B² B_f ||ell||.                      (P8)

The native local Dirichlet H4 estimate on nested COMPLETE outer
collars has a uniform constant C_E. Since u_ell is homogeneous
there, enlarge this constant to include the finite overlap factors:

 ||u_ell||H4<=C_E K_B||ell||,
 ||dot u_ell||H4<=
 C_E[C_coef||f||C6 C_E K_B+K_B² B_f]||ell||
                    =:D4||ell||.                       (P9)

Indeed dot u has zero Dirichlet trace and its collar equation is
L_u dot u=-(dot L_u)u. Differentiating its divergence expression
through two spatial orders uses coefficients through W3,infinity
and u through H4, giving the first term in (P9). Its global H1
term is the second. This supplies a parameter derivative by the
complete weak inverse; no thin-source C0 convergence is differentiated.

Let a_u^N=|DPsi_u^-T nu0|. The scalar material conormal identities are

 q_u composed Y_u=a_u^N partial_nu0 u_p,
 Q_u(omega,Y_u .)=a_u^N partial_nu0 u_omega.

Let a0N and a1N bound a_u^N and its u derivative, and let C_tr
bound the H4-to-continuous-normal-trace map. Then valid bounds are

 Qp0=C_tr a0N C_E K_B L_p,
 Qp1=C_tr(a1N C_E K_B+a0N D4)L_p,
 KQ0=C_tr a0N C_E K_B L_Q,
 KQ1=C_tr(a1N C_E K_B+a0N D4)L_Q.                        (P10)

These bound respectively the sup norms of the original conormal
and its pullback derivative, and the uniform-in-y angular L²
norms of Q_u and its pullback derivative. All angular modes occur
in L_Q; no extra measured incident direction is required.

Let S0,S1 be the sup norms of j_u^S c_u and its u derivative.
They are finite algebraic geometry constants. In fact j_u^S c_u
equals det DPsi_u on the wall, by the exact normal identities in
ac6 P5.3, but no simplification is needed. The product rule gives

 C_dotK<= S1 Qp0 KQ0+S0 Qp1 KQ0+S0 Qp0 KQ1.              (P11)

Equations (P8)–(P11) are an independent complete-forward majorant,
not a target inverse norm. They contain the fixed original f,
but no derivative of the concentrated test.

Integrate (P7) in u and use its L1 mass:
||H_a-H||0<=a C_dotK||g0||L1.
This proves (13). A cruder mixed shape Hessian estimate in
||g0||C6 would introduce a false need to pay sigma^-8 in this
particular transport bound. Physical higher profile costs have
not disappeared; they remain explicitly in (8).

## 6. Reconstruct the exact finite source and its signed scalar

Native affc P6 and ac6 P8.2 give the complete lift/complement
decomposition at the same six roots. Dividing its matrix equation
by the indicated powers of t_h proves (9). On G_C the lift volume
sources have no support, so the complete outgoing Dirichlet
representation gives

 w_h,j/t_h=E_C mu_h,j,
 v_h^bg-U_C=E_C nu_bg,
 W0-U_C=E_C g.

The finite lift forcings cancel the complementary forcing in the
full physical field. Hence U_B0-U_D=E_C Xi_h on G_B0.
All hidden fluid and every physical wall entered the solver that
produced these quantities. Only W0, the OLD outer continuation,
is used here. No continuation of the moved U_Ba is asserted.

Subtracting the two complete coefficient equations gives (10).
The imaginary part of z^*(A_n-ik Ghat_h)z, with A_n real symmetric,
has absolute value k z^*Ghat_h z. Since Ghat_h>=g_K I/2,

 ||(A_n-ik Ghat_h)^-1||<=2/(k g_K),
 ||c_h-c_n||<=e_c.                                      (P12)

This includes the linked original-plane load and every Gram cross
term. In particular a zero third MODEL coefficient would not
justify dropping the third PHYSICAL coefficient.

For the specific scalar kernel k_H from (15), put

 K_H0=sup_GammaC |k_H|,
 K_H1=a Lipschitz majorant in the actual source-distance convention,
 h_H,j=sum_p r_pj k_H(y_p),
 delta_H,j=integral k_H dmu_h,j-h_H,j,
 k_h,j=integral k_H dmu_h,j.

The actual aperture decomposition is
integral k_H dmu_h,j =
 sum_p k_H(y_p)mu_h,j(aperture p)
 +sum_p integral_aperture_p [k_H(y)-k_H(y_p)]dmu_h,j(y).
It is exact for complex measures, without a chosen first mode.
Thus

 ||delta_H||C3<=e_Htest
   :=sqrt(3)[K_H0 e_mass+K_H1 d_ap M_TV].                 (P13)

The exact finite-h signed correction is

 E_fin=-Re[
    integral k_H dnu_bg
    +sum_j c_n,j delta_H,j
    +sum_j(c_h,j-c_n,j)k_h,j].                           (P14)

Here the sums are complex bilinear products as written; the
Euclidean Cauchy-Schwarz inequality still bounds their moduli.
The background has total variation at most C_bg h³. Consequently

 |E_fin|<=C_bg K_H0 h³+e_Htest C_c
                       +(||h_H||+e_Htest)e_c.           (P15)

The complete Yplus kernel bounds imply
K_H0<=T_kappa K0plus, K_H1<=T_kappa K1plus and
||h_H||<=T_kappa H_K. Therefore (P15)<=T_kappa Eplus.

The native finite source model includes the shifted missing row,
the fixed feedback, every real-row perturbation and the full
passive quotient. Its remainder is bounded by C_R s³ in Yplus.
This proves |E_disc|<=T_kappa C_R s³ without assigning an
independent sign to any one physical coefficient.

Parity gives integral k_H g dS=0, since g, C and E_C g are even,
whereas H is odd. Thus a completely equivalent exact evaluation
of the initial scalar is

 Re<H,F_R0>_0
   =-Re[integral k_H dnu_bg
                  +sum_(j=1)^3 c_h,j integral k_H dmu_h,j]. (P16)

Equation (P16) makes explicit the source cancellation being tested.
It is not a replacement of the linked physical source by arbitrary
coefficients or arbitrary densities.

## 7. Evaluate the leading signed term and keep every error

Insert (P2) into (P1), first adding and subtracting H:

 I_a=Re<H,F_R0>_0-a Re<H,V>_0
                    -Re<H,I_path>_0+Re<H_a-H,r>_0.     (P17)

The definition of E_disc and E_fin replaces the first term by
s²Re<H,F_Ldelta>_0+E_disc+E_fin.
Because H is odd, the EVEN passive term in L_delta drops from
this ONE original-wall pairing. Its exact odd part is
J_delta g_delta(y_delta)(P_C,y_delta-P_C,Ty_delta)/2.
The native gap estimate rewrites its angular field as
delta(A+D_gap). Finally a=kappa s²delta exactly, so the two
leading terms in (P17) combine into

 s²delta Re<H,A-kappa V>_0=s²delta M_kappa.               (P18)

This is the central evaluated term. It is positive by (P6)
regardless of the unknown sign of the R6 single-f optical moment.

Bounds for E_gap, E_disc, E_fin and E_path follow from their
definitions, (P2), (P15) and the native gap/source bounds.
For the last term use the complete r, not its odd leading part:

 |E_move|<=a C_dotK B1||r||0.                            (P19)

The moved body need not have the old half-turn symmetry.
This is why E_move carries the passive term, physical third
coefficient and all finite-source errors through the exact r.

Adding these estimates proves (16)–(18). If b_a were zero,
the sum of the five SIGNED physical corrections would have to
equal the strictly negative number -s²delta M_kappa. Its
absolute magnitude is bounded below by 7s²delta m_kappa²/8.
This is a definite necessary cancellation for this source;
it is not merely the instruction to evaluate b somewhere.

If D_test>0, (P1) and Cauchy-Schwarz on the CURRENT physical wall
give 2gamma D_test<=||b_a||L2||g_a||L2. This proves (20).
All test prices were fixed in §4. For reference, the current
smooth kernel also gives, at any fixed j,

 ||b_a/e||Cj
 <=2gamma (||r||0/e)
   sum_(l=0)^j binom(j,l)||q_a||Cl
       sup_y||nabla_y^(j-l)Q_a(.,y)||0,

after enlarging by the fixed tensor/product constants and summing
orders through j. Area then bounds its H4 norm. Together with
(20), these are forward-defined numerator and denominator inputs
for the conditional scalar payer in native a29. That observation
does not verify D_test or any subsequent nonlinear step.

## 8. Compare the positive margin with the old error reserves

The combined source restriction in (3) gives

 (C_R s³+Eplus)/(s²delta)
 <=ell eta/(16delta)
 =gpair/(16delta v)
 =A_delta v/16
 <=||Lhat||X/16<=9z/128.                                (P20)

The old gap restriction contributes at most z/8. For the remaining
path part, use a<=t0 e0/v, e0<=e_* and the native threshold

 e_*<=v_-²/(64t0 C_*)=v²/(256t0 C_*),
 v_-=v/2, C_*>=Lresp.

It follows that Lresp a<=v/256, and therefore

 Lresp a²/(2s²delta)<=kappa v/512
 <=(153/448)(9z/8)/512
 =1377 z/1835008 < z/1024.                              (P21)

Combining z/8+9z/128+z/1024 gives exactly 201z/1024.
The sharper literal bound e0<=17e_*/128 is available but unnecessary
for this comparison. We have not inserted any new n or h predicate.

Since a/(s²delta)=kappa, (17), (P20)–(P21) give the sufficient test
(22). This is the required comparison of the signed leading term
and the FULL error. Its last term includes the complete current
forward-kernel derivative from §5. Neither this term nor the
angular Gram fraction is bounded by declaring them finite.

In particular the positive-definite Gram matrix cannot simply be
replaced by the X pairing matrix. Its determinant has been proved
positive, not proved large enough for (22). Exact signed evaluation
via (P14), (P16) and (P17) could improve the majorant. That exact
frozen evaluation also remains open here.

## 9. Stress test of the missing norm inference

This is a diagnostic of a proposed inference, not a reselection
of the current physical member. Consider the geometrically scaled
reference tori at frequency k, obtained from the reference at k=1.
For corresponding points and a fixed dimensionless angular
profile f, direct substitution in Helmholtz and its boundary
condition gives

 q_k(x/k)=k q_1(x), P_k,x/k(z)=k² P_1,x(kz), J_k=k^-2 J_1,
 Z_k(z)=k Z_1(kz), V0,k(z)=k V0,1(kz).

Consequently their FF4 functions A and V are independent of k.
Let A_j be the sum of the squared L² norms of derivatives of
EXACT order j of the nonzero Z_1 on 50<|x|<52, and let B_ang
be its full angular H² norm squared. The native norm is exactly

 ||Z_k||X²=k^-1 A_0+k A_1+k³ A_2+B_ang.                  (P22)

A_0>0, and A_2>0: if every second derivative vanished on the
annulus, Z_1 would be affine there, and Helmholtz with positive
frequency would make it zero, a contradiction. Hence z(k)
tends to infinity as k tends to zero or infinity, while the
angular norms of A-tV remain bounded uniformly for t in I.

If an approximation hypothesis is desired for the same angular
f in this diagnostic, choose the smooth atomic approximation and
then its finite real Fourier approximation sufficiently accurately
in each of the finitely many nonzero volume-order and angular
components separately. Native ac6's Poisson smoothing proves all
these convergences. The resulting componentwise bounds imply
||V0,k-Z_k||Yplus<=||Z_k||X/8 for all k after using the appropriate
fixed component norms of Z on A and Aplus in the choice.
Only finitely many positive comparison constants are involved.

Thus no positive k-independent angular fraction m_kappa/z can
follow from these complete observer conventions and the native
profile approximation alone. This does not show failure at the
preassigned current k, and does not disprove a source-specific
comparison using its actual constants. It explains precisely why
an X angle is not the missing optical lower bound.

We also tested the global phase-collinearity route: the condition
Re(q_a conjugate(T_a^*r))=0 gives a local real proportionality only
away from zeros. A contradiction would require a global incoming
source extension and compatibility theorem. None was proved, and
the present argument neither assumes that theorem nor repeats
R52's local nodal analysis.

## 10. Exact scope

The new independent test is a real smooth complete-wall test,
with explicitly paid physical-area and fixed-order profile norms.
Its positive leading margin comes from the actual point-source
singularity and a two-dimensional full-FF4 Gram matrix, with the
literal spent amplitude. The exact finite source and all old
physical errors enter a signed identity.

This whole argument is AUTHOR_UNVERIFIED. It proves at author
scope the cancellation that b_a=0 would require; it does not
prove that this cancellation fails for the frozen physical
coefficients. No positive useful D_test, actual b_a=0 example,
nonlinear profile budget, repeated return, exact pair or new
accepted fact is claimed. No new incident measurement, inward
continuation of B_a, lost node or discarded resonance occurs.


<!-- END P.md -->


<!-- BEGIN RESULT.md -->

# Result — partial full-density diagnosis

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Route worth continuing: uncertain.

A new independent real optical test is constructed on the actual frozen
outer wall. It uses the native odd point-source response and the literal
already-spent Fourier response. Their real full-FF4 Gram matrix is strictly
positive, because a boundary point Poisson singularity cannot equal a smooth
Dirichlet response.

The actual coefficient kappa=a/(s²delta) is proved to lie in
[75/448,153/448]. A physical-area normalized smooth test gives the evaluated
leading term M_kappa>=7||A-kappa V||L2²/8>0. Its current transport costs only
a complete kernel derivative times its L1 mass; all fixed Cj/Hj profile
costs are separately displayed.

The exact full-density implication is
b_a≡0 => E_gap+E_disc+E_fin+E_path+E_move=-s²delta M_kappa<0.
The finite-source correction retains all three physical coefficients,
the linked original-plane load, every Gram entry, six roots, complementary
trace, complex aperture masses and spreads. The moved-wall term retains
the whole residual. This is an evaluated positive leading cancellation
bill, not a proof that actual cancellation is impossible.

The literal native source/path allowance is at most 201z/1024 after
division by s²delta, before the separately charged complete-kernel
transport. A sufficient positive-margin test is S22. It is NOT established
on the frozen instance. No useful comparison of the angular Gram margin
with z=||Z||X has been paid, and no numerical enclosure for the exact signed
source terms was available or fabricated. A scaling diagnostic explains
why the observer conventions alone supply no uniform angular fraction.

Therefore b_a nonvanishing and a useful lower bound for ||b_a/e||L2 remain
unresolved. Positive D_test would pay that bound by S20 and feed accepted
a29's conditional price, but this packet does not assert that premise,
physical nonlinear affordability, renewal or an exact CB pair.

Recommendation: a further round is useful only if it actually evaluates
the two-dimensional angular Gram data and complete signed frozen source/
transport, or derives a genuinely source-specific domination estimate.
Another unspecialized test family or finiteness assertion would not close
the same gap. New initial qualification is a different task and cannot
be transferred to this frozen state.

One whole S/P/RESULT and the ledgers are supplied for main's independent
review. No fact_submit, Goal operation, new actor, mathematical computation,
private-memory read, physical parameter change or automatic successor.


<!-- END RESULT.md -->


<!-- BEGIN SOURCE_LEDGER.md -->

# Source, reading and correctness ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

TASK.md was read first and reread before packet completion; it still assigns
R8. The specific no-gate, no-private-memory, no-actors, no-Goal, no-reselection
and no-successor instructions control this bounded return. In particular
the default verify-proof workflow was read but not executed: TASK.md says
"No fact_submit/gate". No approval question or gate request was made.

Read: complete current PROBLEM.md; current GUIDANCE.md first75 lines
(the initial larger read was truncated, and no full historical reread is
claimed); OPERATOR.md first65 lines; complete activation PARALLEL24_COMMON.md
and INTERFACE.md; pinned PHAROS_LONG_TERM_TASK.md in overlapping outputs;
SOURCE_INDEX.md first65 lines and complete READING_LEDGER.json. The missing
initial guesses ../../GUIDANCE.md and expert_guidance/PARALLEL24_COMMON.md /
INTERFACE.md were corrected to their actual named activation paths.
No parent-directory scan was used.

The complete previous natural report
worker_report/closureadjoint/20261023T141557Z.md was read.
The public R7 SOURCE_LEDGER and S through its source section, and R6 P1–P4,
were consulted for exact notation and prior failure scope. Their mathematical
claims are not premises. R6's single-f moment and R7's projection/reserve
calculation were not repeated. Prior source packets remain unchanged.

Global and fact searches preceded proof work. Searches included current
optical density, source cancellation, incoming collinearity, the accepted
a29 verification, and possible atomic/Gram duplicates. No hit provided
the frozen optical comparison. The native a29 verification hit was correct;
unrelated search hits were not verdicts on this packet.

## Native facts and carrying scopes

Fresh fact_get(with_proof=true) retrieved all five objects and saved their
complete statements/proofs under native/. NATIVE_BINDINGS.json records ten
exact comparisons, allowing one added terminal LF for file serialization.
Retrieval and fresh reading are distinguished below.

- a29d2dae13ff679c: complete statement personally read; proof §2 read.
  Used for the actual b formula, physical-area adjoint pairing, raw strong-X
  range dichotomy and the conditional price scope. Its quantitative Runge
  proof is not reproved or claimed freshly read throughout here.
- ac6edaca56e3ddfa: statement through the full effective-class scope read;
  proof §§2.1–2.3, 3–4, 5.2–5.3, 8.1–8.2 read closely. Used for the exact
  frozen source, odd atomic limit, native f, complete mixed forward
  inverse, first step, parameter reserves and all finite-source errors.
- 9c6765dbbdd8695f: statement retrieved; proof Part I §§2–3 read.
  The specific off-diagonal conormal singularity is also read through
  ac6's accepted proof §3, which cites and states it. Used for complete
  Poisson/FF4 kernels, physical-area convention, smooth regularity,
  reciprocity and outgoing uniqueness at that native scope.
- edce6d1507222d53: statement retrieved; complete proof §2 read.
  Used for the original complete source/Green/FF4 convention. No
  independent extra incidence or whole Green measurement is imported.
- affc6ad13adab66d: statement retrieved; complete proof §6 read, with
  ac6 P8.2 as the carrying finite-source consumer. This supplies the
  normalized complex aperture measures, background trace, all linked
  loads/Gram coefficients and actual six-root branch.

Every new Gram, kappa-interval, smoothing, transport, cancellation and
scaling calculation is internal to this ONE author proof. No author
result from R49, R52, newinitial phaseR6, helper90, price or budget lanes
is a predecessor. No local nodal classification is attempted.

## Skills and external literature

Skills read at their developer-declared paths: query-memory, verify-proof,
obtain-immediate-conclusions, propose-subgoal-decomposition-plans,
direct-proving, construct-counterexamples. The mathematical argument uses
memory retrieval, direct proof and a norm-inference stress test. All new
steps remain internal rather than being separately submitted.

No new external result is invoked. No mathematical computation was needed.
File generation, textual comparisons and SHA-256 checks are documentary
integrity operations, not numerical mathematical evidence.

No worker-private local_memory or copied private recall artifact was read.
All consulted old objects were public source packets, exact fact snapshots,
shared findings, or the complete public natural report.

## Preservation checks

All 20 R7 payload checks and all 19 R6 payload checks passed unchanged when
run from their packet directories. The first checksum invocation used the
worker directory although the lists had packet-relative names; its missing
file errors were a working-directory mistake, not changed payloads.
The corrected results are preserved in INTEGRITY_LOG.txt.


<!-- END SOURCE_LEDGER.md -->


<!-- BEGIN COST_LEDGER.md -->

# Complete cost and unproved-comparison ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

| Quantity | Definition/source | Paid scope | Remaining comparison |
|---|---|---|---|
| G,m_* | Complete angular Gram of actual A=F_Z and V=F_V0 | Strict det G>0 and explicit compact minimum | No useful frozen lower bound relative to z |
| kappa | Literal a/(s²delta), not a newly chosen damping | [75/448,153/448] from native source and X rules | No angular-angle inference |
| sigma | min(sigma0,m_*/[8(1+C_at)]) | Analytical test; M_kappa>=7m_kappa²/8 | Can be small; no physical actuator claim |
| C_at | Spatial Lipschitz norm of q0(Q_y-Q_Ty) | Complete original forward kernel | No empirical substitute |
| test Cj,Hj | S8 and P4, physical covariant norms | Same smooth test, sigma^(-j-2) and sigma^(-j-1) | Physical finite step not performed |
| test L2 | Explicit normalized bump/area bound S8 | Supports b lower bound if D_test>0 | D_test positivity unpaid |
| complete kernel transport | C_dotK and P11 | Actual inverse, indexed Green loads, area and true q; uniform in test concentration | Its product in S22 not paid by mere finiteness |
| gap error | s²delta T_kappa C_Z delta | Native C_Z delta<=z/8 | Its sign remains in E_gap |
| model error | T_kappa C_R s³ | Shifted deletion/full passive finite model | No s⁴ substitution |
| finite-h error | P14 signed and P15 bounded | All complex masses/spreads, background, three coefficients | Exact favorable cancellation not claimed |
| coefficients | Full (A_n-ikGhat_h)^-1 linked load | e_c from full Gram margin g_K | No free independently chosen errors |
| outer path | T_kappa Lresp a²/2 | Native complete source/shape path | Only leading aV is combined into the test |
| current residual in transport | a C_dotK B1||r||0 | Whole r, including even passive part | Never replaced by odd leading part |
| normalized divisor | 2gamma D_test/(e||g_a||L2) | Conditional on D_test>0 | Not evaluated positive |
| downstream scalar payer | Native a29 S13–S15 | Conditional linear-profile price | No nonlinear price/reserve intersection |

The unaltered complete source bound is
Eplus=C_bg K0plus h³+e_Hplus C_c+(H_K+e_Hplus)e_c,
e_Hplus=sqrt(3)(K0plus e_mass+K1plus d_ap M_TV),
e_c=2(Delta_b+k Delta_G C_c)/(k g_K).
The associated load is 4pi times the ORDINARY far field at -d.
The optical calculations instead use full FF4 and gamma=k/(16pi²).
All four-pi conversions are retained.

The old reserves enter the actual comparison:
C_Z delta+(C_Rs³+Eplus)/(s²delta)+Lresp a²/(2s²delta)
<=201z/1024. The complete sufficient test is S22, which still contains
the angular margin and full kernel transport. Failure to prove that test
is not a lower bound on the best physical price. A large upper majorant
cannot demonstrate actual impossibility.

All higher geometry/field constants are for the same frozen smooth bodies,
whole exterior inverse and old compact path. No constant is claimed uniform
in n,h,analytic width or repeated states. The inner body, channels and six
roots have zero drift in this already executed outer-only path.


<!-- END COST_LEDGER.md -->


<!-- BEGIN PARAMETER_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_UNVERIFIED",
  "round": "R8",
  "physical_state": "literal ac6 first output, unchanged",
  "frozen": [
    "k",
    "d",
    "p coefficient 1",
    "B0",
    "theta_*",
    "f and Fourier order",
    "delta",
    "finite even n",
    "s=2pi/n",
    "positive h",
    "all rows/routes",
    "three columns",
    "A_n",
    "six roots",
    "D",
    "a",
    "full outer path",
    "X",
    "Yplus"
  ],
  "derived_in_order": [
    {
      "quantity": "A,V,G",
      "definition": "Complete FF4 of native atomic Z and native smooth V0; real Gram",
      "new_physical_selection": false
    },
    {
      "quantity": "kappa",
      "definition": "a/(s²delta)",
      "range": "[75/448,153/448]",
      "selection": "none; exact spent value"
    },
    {
      "quantity": "m_*",
      "definition": "sqrt(min_t_in_I ||A-tV||L2²)",
      "status": "strictly positive; useful numerical lower bound absent"
    },
    {
      "quantity": "sigma0,beta",
      "definition": "fixed analytical old-wall chart/bump, physical-area normalization",
      "selection": "test only"
    },
    {
      "quantity": "sigma",
      "definition": "min(sigma0,m_*/(8(1+C_at)))",
      "selection": "test only; does not modify frozen source"
    },
    {
      "quantity": "g0,g_a",
      "definition": "zeta_sigma-kappa f and exact native normal transport",
      "price": "S8; all fixed j"
    },
    {
      "quantity": "C_dotK",
      "definition": "complete actual path kernel derivative or P11 majorant",
      "status": "finite and independently forward-defined"
    },
    {
      "quantity": "E_total",
      "definition": "S17 including all five errors",
      "status": "actual complete upper certificate"
    },
    {
      "quantity": "D_test",
      "definition": "s²delta M_kappa-E_total",
      "status": "positivity unproved"
    }
  ],
  "paid_inequalities": [
    "det G>0",
    "kappa in I",
    "M_kappa>=7m_kappa²/8",
    "||H_a-H||L2<=a C_dotK||g0||L1",
    "old normalized gap/model/finite-h/path majorant<=201z/1024"
  ],
  "unpaid": [
    "D_test>0",
    "S22",
    "useful ||b_a/e||L2 lower bound",
    "physical nonlinear realization/budget",
    "renewal",
    "exact CB pair"
  ],
  "quantifiers": "All quantities refer to this one actual frozen state. The same smooth test has all fixed-order prices. No result is claimed uniformly across states or at h=0."
}


<!-- END PARAMETER_LEDGER.json -->


<!-- BEGIN SELF_AUDIT.md -->

# Self-audit of the whole R8 object

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
This is an author audit, not an independent correctness verdict.

1. The full b_a density is the target. The proof uses b_a≡0 only to force
   the independent moment to vanish; it never infers b_a≡0 from one zero.
2. Point/smooth response independence is proved with the complete wall
   conormal singularity and outgoing uniqueness. det G>0 is not inferred
   from analyticity, the X angle or a finite sample.
3. The actual coefficient a/(s²delta) is kept. Its interval is derived from
   the old accepted inequalities; a is not set to t0 s²delta.
4. The atom is only a mathematical source kernel. The actual test is a
   real smooth physical-area normalized profile. It is independent of f.
5. No q division occurs, at either original or moved wall. All zeros,
   nodes, crossings and complete boundary components are retained.
6. The source c_h retains three entries and the full load/Gram. All six
   roots remain the old actual ones. The complementary trace and complex
   aperture spreads appear explicitly in P14–P16.
7. The old passive term cancels only in the old odd pairing. The moved
   kernel error pairs with the complete actual residual.
8. The path term is actual -integral_0^a V_u du. The leading aV term is
   combined into W_kappa; the full remainder is charged.
9. C_dotK comes from the full weak inverse and indexed Green loads. Its
   L1 test estimate is independent of sigma, but physical derivative
   prices are not discarded.
10. The leading signed term is evaluated as a positive real Gram
    expression. The FULL error is compared in S17–S22. The sign of
    D_test is explicitly unresolved.
11. The scaling diagnostic concerns a possible universal norm inference.
    It is not a physical counterexample to b!=0 or a new selected state.
12. No full-X angle is silently treated as angular L2. X and Yplus are
    unchanged and include all derivative terms and full complex FF4.
13. No inward continuation of moved B_a, free incoming solution, extra
    measurement or shell nonresonance is used.
14. New findings remain one complete unverified author proposition;
    no gate, actors, Goal changes or automatic successor occur.
15. Earlier R6 and R7 packets are preserved and their payload checks pass.
    The new conclusion is not a repetition of their single-f or projection
    statements: it is the positive two-dimensional angular Gram pencil
    and its forced complete physical-source cancellation.

Current outcome: partial. There is no verified or author-claimed positive
frozen divisor. Another round must resolve the stated signed physical
comparison to add more than another conditional test.


<!-- END SELF_AUDIT.md -->


<!-- BEGIN STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closureadjoint",
  "round": "R8",
  "status": "AUTHOR_UNVERIFIED_PARTIAL",
  "fact_id": null,
  "plan_id": "324c64298f2c7c5c",
  "new_author_content": [
    "independent actual real test built from the full-FF4 atomic Gram pencil",
    "strict positive leading margin with actual spent kappa in explicit interval",
    "concentration-uniform kernel transport via physical L1 mass",
    "exact complete-source cancellation forced by b≡0",
    "full frozen error comparison and explicit unpaid inequality"
  ],
  "not_established": [
    "b not identically zero",
    "positive useful normalized divisor",
    "physical affordability",
    "renewal",
    "exact CB pair"
  ],
  "route_worth_continuing": "uncertain",
  "next_step": "Evaluate the frozen Gram and signed full source/transport or derive a genuinely source-specific domination bound.",
  "fact_submit_calls": 0,
  "goal_calls": 0,
  "new_actors": 0,
  "mathematical_computations": 0,
  "physical_reselections": 0,
  "automatic_successor": false
}


<!-- END STATE_DELTA.json -->


<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
  a29["native a29: current b and strong-X criterion"] --> R8["R8 whole AUTHOR: Gram test and exact source cancellation"]
  ac6["native ac6: frozen source, f, first path and budgets"] --> R8
  n9c["native 9c: complete Poisson kernel and singularity"] --> R8
  edce["native edce: original Green and FF4 conventions"] --> R8
  affc["native affc: three-column finite source and all errors"] --> R8
  R8 --> unpaid["Unpaid: positive frozen D_test and physical budget"]


<!-- END DEPENDENCY_GRAPH.mmd -->


<!-- BEGIN NATIVE_BINDINGS.json -->

{
  "execution_backend": "PHAROS",
  "note": "Fresh native fact_get snapshots. Exact content equality, allowing one added terminal newline for filesystem text serialization. Retrieval does not imply all proofs freshly read in full.",
  "bindings": [
    {
      "fact_id": "a29d2dae13ff679c",
      "field": "statement",
      "exact_text_with_at_most_one_added_terminal_LF": true,
      "native_chars": 13496,
      "local_chars": 13497
    },
    {
      "fact_id": "a29d2dae13ff679c",
      "field": "proof",
      "exact_text_with_at_most_one_added_terminal_LF": true,
      "native_chars": 42341,
      "local_chars": 42342
    },
    {
      "fact_id": "ac6edaca56e3ddfa",
      "field": "statement",
      "exact_text_with_at_most_one_added_terminal_LF": true,
      "native_chars": 12844,
      "local_chars": 12845
    },
    {
      "fact_id": "ac6edaca56e3ddfa",
      "field": "proof",
      "exact_text_with_at_most_one_added_terminal_LF": true,
      "native_chars": 47113,
      "local_chars": 47114
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "field": "statement",
      "exact_text_with_at_most_one_added_terminal_LF": true,
      "native_chars": 5278,
      "local_chars": 5279
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "field": "proof",
      "exact_text_with_at_most_one_added_terminal_LF": true,
      "native_chars": 146436,
      "local_chars": 146437
    },
    {
      "fact_id": "edce6d1507222d53",
      "field": "statement",
      "exact_text_with_at_most_one_added_terminal_LF": true,
      "native_chars": 14212,
      "local_chars": 14213
    },
    {
      "fact_id": "edce6d1507222d53",
      "field": "proof",
      "exact_text_with_at_most_one_added_terminal_LF": true,
      "native_chars": 46063,
      "local_chars": 46064
    },
    {
      "fact_id": "affc6ad13adab66d",
      "field": "statement",
      "exact_text_with_at_most_one_added_terminal_LF": true,
      "native_chars": 15355,
      "local_chars": 15356
    },
    {
      "fact_id": "affc6ad13adab66d",
      "field": "proof",
      "exact_text_with_at_most_one_added_terminal_LF": true,
      "native_chars": 46126,
      "local_chars": 46127
    }
  ]
}

<!-- END NATIVE_BINDINGS.json -->

