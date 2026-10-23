# Complete retuned control, physical polar, and resonant-moment compatibility

execution_backend: PHAROS. Worker closurebudget, continuation R5.
Status: AUTHOR_RESEARCH / UNVERIFIED. One coherent whole proposition.
No fact_submit, independent acceptance, actual contraction, or exact pair.

## 1. Frozen physical setting and conventions

Fix the preassigned k>0, d in S² and p(x)=exp(ik d·x) with coefficient one.
Use precisely the first-H output (D,B) of fact_id ac6edaca56e3ddfa:
the same finite n, positive h, source rows, cavity, routes, six numerical
roots, executed outer path and complete physical fields. A CB body has
nonempty bounded path-connected material, a compact connected embedded
one-sided C∞ complete boundary, and connected own exterior. Put
Gamma=partial D, Sigma=partial B, q=partial_nu U_D, q_B=partial_N U_B.
For E=D or B, U_E=p+s_E is the complete Helmholtz solution on
G_E=R3\closure(E), zero on its entire wall, with outgoing s_E.
All normals point into the body's own fluid. No fluid branch is removed.

X is the real Hilbert product H²(50/k<|x|<52/k;C) plus H²(S²;C);
Yplus replaces the annulus by 46/k<|x|<54/k. Obs includes the complete
FF4 field, with w(r omega)=exp(ikr)F_w(omega)/(4pi r)+O(r^-2).
Let R=Obs(U_B-U_D), e=||R||X>0. All maps are supported inside 44/k;
the complete outgoing weak form closes at 45/k with every sphere mode.

Fix an exposed nonzero-q annulus P in the native q-coordinate disk,
away from all mouths, reference moments, routes and tuning supports.
Use smooth compactly supported tensors in P. Let
J=Im(conjugate(q) grad q), Rq=|q|, vtheta=Im(grad q/q).
E_D and E_B denote the complete outgoing Dirichlet solvers.

For actual real normal velocities f on Gamma and g on Sigma define
W f=-Obs E_D(q f), W_B g=-Obs E_B(q_B g).
Our response is the CORRECTION to be subtracted from the raw residual:
an inner increment minus an outer increment. This accounts for the
ordinary signs, opposite to the ordinary labels in nativea29.
For a real smooth symmetric tangent tensor K supported in P put

  r_K=div_Gamma(KJ), S K=(i/4) Obs E_D(r_K/conjugate(q)).       (1)

Its area mean is zero. No exact finite-carrier balance is inferred.

The carrier cone Kplus consists of finite sums
a_j² Q(phi_j), Q(phi)=|grad phi|^-1(I-e_phi tensor e_phi),
with compactly supported real smooth amplitudes, phases affine in the
actual q chart, and all nonzero/mixed phase-gradient conditions of N37.
Its finite sums are again admissible after constant phase rescalings.
Its real linear span is all compactly supported smooth symmetric
tensors; the proof gives the local construction. A signed tensor is
used only for a linear-span statement, not claimed to be one physical
positive carrier.

## 2. The complete root differential and actual tuning profiles

Use the complete native reference zero-wall H¹ space V, its three
reference cavity moments ell_i, W0=intersection ker ell_i, complete
bilinear outgoing form B0, complement inverse Q0, moment-normalized
lifts w_i, Schur matrix Z=(B0(w_i,w_j)), and original-plane load Lp.
All subsequent reference moments use this same transport convention.

The exact physical identities are

  beta_j=Lp(w_j)=4pi F_lift,j(-d), alpha=Z^-1 beta,
  U_D=v+w alpha, v=Q0(Lp|W0),
  Z=Re Z-ik G, G=F_lift* F_lift.                            (2)

F_lift is the complete ORDINARY far-field column, namely FF4/(4pi).
All three alpha entries, every Gram cross term and the full complement
are retained. On P write kappa_j=partial_nu w_j.

Let V_a, a=1,...,6, be the original infinitesimal tuning vector fields
at the actual frozen root and t_a=V_a·nu their physical normal profiles.
Write T z=sum z_a t_a. Choose a linear complete-wall extension Ef
with normal trace f and E(t_a)=V_a. P supplies an explicit construction
and its finite Gram cost; thus no change of the native tuning convention
is hidden in an arbitrary extension. Define

  C f = D_f Re Z[Ef] in Sym_3(R), L=C T,
  Vt z=W(Tz), F_f(y)=-B'[Ef](U_D,y),
  N_f=(F_f(w_j))_(j=1)^3, N_t z=N_(Tz).                     (3)

Here B'[Ef] is the derivative of the FULL pulled form, including moment
transport implicit in the fixed reference definition. L is the actual
invertible six-root Jacobian. The symbol Vt is a six-column observation
map, not the space V. We identify Sym_3(R) with R^6 in the native
orthonormal Frobenius basis. On exposed profiles alone,

  (Cf)_ij=Re integral_P f kappa_i kappa_j dS.               (4)

For a tensor K define the full real root moment

  H(K)_ij=integral_P K:B_ij dS,
  B_ij=Re{Rq² grad(kappa_i/Rq) symtensor grad(kappa_j/Rq)
                          -kappa_i kappa_j vtheta tensor vtheta}. (5)

The total effective root debit is c(f,K)=Cf+H(K)/4. The COMPLETE
retuned correction map at this body is

  Aret(f,g,K)=W f-W_B g+S K-Vt L^-1 c(f,K).                 (6)

No component of the last term is omitted. The original-plane source
and all six root equations enter (3)--(6).

## 3. A control projection, its exact range, and its cost

On triples x=(f,g,K), let I_t z=(Tz,0,0) and let A0x=Wf-W_Bg+SK.
Then

  Pctl x=x-I_t L^-1 c(x), Pctl²=Pctl,
  image Pctl=ker c, ker Pctl=image I_t, Aret=A0 Pctl.        (7)

This is a projection of actual CONTROL PROFILES. It is not declared
a bounded projection on X. For every fixed j,

  ||f-TL^-1 c(f,K)||Cj
  <=||f||Cj+||T||_(R6->Cj)||L^-1||
                  (C_C ||Ef||C1+C_H ||K||L1),              (8)

where C_C bounds the complete form derivative paired with the full
lifts and C_H=(1/4) sup_P ||(B_ij)||. The root displacement at the
effective scale has the same explicit bound before multiplication
by the physical scale. Each tensor norm is with the actual metric.

For the SIGNED tensor space, write Mret=closure_X image Aret,
M0=closure_X image A0, and H_B for the closed outgoing observation
space generated from the entire B wall. Then

  M0=Mret+image Vt, dim(M0/Mret)<=6.                         (9)

Native fact_id a29d2dae13ff679c identifies M0 as H_B when b is not
identically zero, and as H_B intersect ker ell_D when b=0; b and ell_D
are defined below. Consequently codim_(H_B) Mret is at most six or
seven respectively. This is a bound and an exact sum, not a claim
that every possible new obstruction occurs.

## 4. Exact physical strong-X annihilator and positive-cone test

For every continuous real functional lambda on X, use the complete
incoming adjoint representation at Sigma from nativea29: its trace
density eta_lambda and its incoming solution on G_D have inner conormal
a_lambda satisfying

  lambda(Obs E_B z)=Re integral_Sigma z conjugate(eta_lambda),
  lambda(Obs E_D z)=Re integral_Gamma z conjugate(a_lambda). (10)

These quantities are smooth on the walls by separated kernels.
They are defined by the actual operators, not freely specified data.
Put

  s_lambda=L^{-*} Vt*lambda in Sym_3(R),
  B_lambda=Im(a_lambda/q) on P,
  Psi_lambda=-symtensor(J,grad B_lambda)-sum_ij(s_lambda)_ij B_ij.
                                                                  (11)

The sum over all ordered i,j is the Frobenius contraction.
Equivalently use the fixed orthonormal six-matrix basis with its
sqrt(2) off-diagonal weights and no extra manual factor.

The exact SIGNED annihilator equations are

  -Re(q conjugate(a_lambda)) dS = C* s_lambda on the WHOLE Gamma,
  Re(q_B conjugate(eta_lambda))=0 on the WHOLE Sigma,
  Psi_lambda=0 on P.                                      (12)

The first equality is an equality of real functionals on every smooth
complete-wall f, using the explicit full-form C in (3).
On P it reduces to
-Re(q conjugate(a_lambda))=sum_ij(s_lambda)_ij Re(kappa_i kappa_j).
Equations (12), modulo functionals vanishing on H_B, give ALL strong-X
annihilators of (6). In particular

  Ztarget in Mret iff lambda(Ztarget)=0 for every (12),
  dist_X(Ztarget,Mret)
   =sup{|lambda(Ztarget)|:lambda satisfies (12),||lambda||<=1}. (13)

For the actual positive carrier cone, let Cret be the strong closure of
{Aret(f,g,K): f,g real smooth, K in Kplus}. It is a closed convex cone.
Its polar consists exactly of (12)'s first two equations and

  Psi_lambda(x) is negative semidefinite for every x in P.   (14)

Therefore the exact PHYSICAL EFFECTIVE range test is

  Ztarget in Cret iff lambda(Ztarget)<=0 for every (14),
  dist_X(Ztarget,Cret)
   =sup{lambda(Ztarget):lambda satisfies (14),||lambda||<=1}. (15)

Unlike (9), (15) does not replace positivity by a signed span. These
statements concern effective limits. Their finite implementation still
has every error and geometry debit in section 8.

A useful budgeted version, with ||f||C2<=P_D, ||g||H4<=P_B and
integral tr K<=P_K, is

  lambda(R)<=d||lambda||+P_D||W*lambda-C*s_lambda||_(C2)*
    +P_B||Re(q_B conjugate eta_lambda)||H^-4
    +(P_K/4) max(0,sup_P lambda_max(Psi_lambda))              (16)

whenever ||Aret(f,g,K)-R||X<=d. This is a full actual-operator lower
test. No poor sufficient upper price is called a physical obstruction.

## 5. Evaluated actual-source and actual-kernel consequences

Set gamma=k/(16pi²), F_R=F_B-F_D, and use the ACTUAL source

  R=s² L_delta+epsilon0-integral_0^a V_u du,
  ||epsilon0||Yplus<=s²||L_delta||X eta/16, s=2pi/n.          (17)

L_delta, epsilon0 and V_u are the complete nativeac6 source and executed
outer path, with their signed fields and all original coefficients.
Here a is that path's executed final height, eta in (0,1] is its native
source alignment, and V_u=Obs E_Bu(q_u v_u) is its complete current
real outer response at height u with physical normal velocity v_u.
The full three-column definition of L_delta is restated in P1.
Define

  ell_D(Z)=Im F_Z(d)-2gamma Re integral F_Z conjugate(F_D),
  Pi=gamma||F_R||L2²>0,
  b=2gamma Re[q_B conjugate(T_B*F_R)], T_B z=F_(E_B z).       (18)

Then, without any tensor-rank premise,

  ell_D(Vt z)=0, ell_D(S K)=0,
  ell_D(Aret(f,g,K))=integral_Sigma b g dS, ell_D(R)=Pi.      (19)

Retuning cannot pay the actual optical deficit. For every proposed
error d, |Pi-integral b g|<=d||ell_D||. In particular the complete
inner retuned cone and its signed span miss R by at least
Pi/||ell_D|H_B||. With both walls, b=0 is an unconditional failure of
raw strong-range occupancy. Neither b=0 nor b!=0 is newly asserted.

There are also evaluated kernel tests on this SAME actual body:

(a) For every z!=0, Vt z!=0 but Aret(Tz,0,0)=0. Thus all six actual
tuning response directions are killed as input directions. The exact
ordinary inner ranges satisfy
image W=image(W(I-TL^-1C)) direct-sum image Vt.
This is exact range loss for the ordinary slot; it is not a claim of
positive X distance for the COMPLETE tensor-augmented map.

(b) For every nonzero smooth exposed carrier h_N,
eta_N=-L^-1 C h_N gives

  W h_N+Vt eta_N !=0.                                    (20)

The retuned first jet cannot cancel the exposed boundary trace with
disjoint tuning supports. Both h_N and eta_N use actual physical
profiles. For a fixed nontrivial admissible finite carrier list, (20)
holds for all sufficiently large N, and its X norm is superalgebraically
small but strictly positive. Thus an actual source-based retuned
amplitude sequence exists, distinct from the old unretuned sequence.

(c) A nonzero finite retuned inner update Delta=Obs(U_Dnew-U_D)
satisfies the exact identity ell_D(Delta)=gamma||F_Delta||L2²>0.
It cannot be an exact nonzero optically balanced effective output.
There is no finite-carrier deletion of this positive remainder.

(d) The six ACTUAL tensor weights B_ij in (5) cannot all vanish
identically on any nonempty exposed q-coordinate region. Consequently
there is an actual one-carrier positive K, with r_K not identically
zero, for which H(K)!=0 and

  Aret(0,0,K)-S K=-(1/4)Vt L^-1 H(K)!=0 in X.             (20a)

The proof uses all three independent radiation columns and their
complete outgoing continuation, not a generic six-moment rank
assumption. This proves a genuine physical drift for some positive
phase at THIS body. It neither proves rank six nor evaluates H on
the kernel of div(KJ) or on the residual-selected profile.

## 6. The complete resonant forcing test and its actual projection price

For the pulled inner effective change, the three complex modal
numerators are exactly

  mret(f,K)=N_f+(i/4) integral_P kappa r_K/conjugate(q) dS
                         -N_t L^-1(Cf+H(K)/4).            (21)

For an ordinary field,
N_f=integral_Gamma kappa(-q f)dS+Z ell(Ef·grad U_D);
the second term is the transported-moment contribution. In (21) the
phase is exposed and has no such transport; the knob term has its full
transport. The coefficient of the explicit lift contribution is
Z^-1 mret. Retuning Re Z does not itself set (21) to zero.

For pure tensors introduce the complex three-component tensor field

  Dcal_j=-i symtensor(J,grad(kappa_j/conjugate(q)))
                     -[N_t L^-1 Bcal]_j,                  (22)

where Bcal(x) sends a tangent tensor K(x) to the six entries
K(x):B_ij(x). Then mret(0,K)=(1/4) integral K:Dcal.
Let psi_1,...,psi_r, r<=6, be an actual real basis of the span of
Re Dcal_j and Im Dcal_j on an open region O compactly contained in P.
For chi>=0 smooth compactly supported in O and positive on the chosen
testing region, discard dependent functions on {chi>0} and form

  G_ab=integral chi psi_a:psi_b dS,
  Kperp=K-chi sum_ab psi_a (G^-1)_ab integral psi_b:K.        (23)

If r=0, set Kperp=K and omit the Gram inverse. Otherwise, for K
supported compactly inside {chi>0}, where this basis represents all six weights, G is
positive definite, Kperp has mret(0,Kperp)=0, and

  ||Kperp||Cj<=||K||Cj+
       ||chi psi||_(Rr->Cj)||G^-1|| |(integral psi_b:K)_b|.  (24)

Every tensor/profile in this formula is from the actual complete source.
The physical observation removed by (23) is the SAME finite linear
combination of the fields Aret(0,0,chi psi_a); its full X and Yplus cost
is retained. Positivity and preservation of a useful part of R do not
follow from (23).

A further exact test exposes what an observation-only projection would
require. For the inner unretuned map (f,K)->Wf+SK,

  ker A0_inner={(0,K):div(KJ)=0}.                           (25)

Consequently Aret_inner factors algebraically through A0_inner iff
H(K)=0 for every compactly supported tensor with div(KJ)=0.
If this holds, the induced map is idempotent; boundedness in X further
requires ||Aret_inner x||X<=C||A0_inner x||X. Neither condition is
assumed. Equation (25) follows from actual boundary traces and outgoing
uniqueness, not from a freely chosen rank matrix.

## 7. Exact finite-N root and field jets

For h_N and its COMPLETE compensator
g_N=H_Gamma h_N²+2h_N Re[Lambda_D(qh_N)/q], define
Lambda^c z=Lambda_D z-kappa^t Z^-1 integral kappa z.
The exact compensated Schur Hessian is

  D_N,ij=integral h_N{
    (kappa_i kappa_j/q)Lambda_D(qh_N)
   +(kappa_i kappa_j/conjugate q)conjugate(Lambda_D)
                                      (conjugate q h_N)
   -kappa_i Lambda^c(kappa_j h_N)
   -kappa_j Lambda^c(kappa_i h_N)}dS.                       (26)

In particular i=j=3 remains. At this fixed body,
N Re D_N=H(K)/2+O(C_K/N); the constant retains the full smoothing
correction, complete Gram inverse and all profile seminorms.
No small-h uniformity is inferred.

For rho(tau)=tau A+tau² C2/2 in the physical shape chart, the exact jets
of the real implicit root and original total field are

  eta=-L^-1 Re Z_f[A],
  zeta=-L^-1 Re{Z_f[C2]+Z_ff[A,A]+2Z_fu[A,eta]+Z_uu[eta,eta]},
  U1=U_f[A]+U_u eta,
  U2=U_f[C2]+U_ff[A,A]+2U_fu[A,eta]+U_uu[eta,eta]+U_u zeta. (27)

These produce (6), rather than the unretuned a29 map. Ordinary terms
use the full C; every mixed term is retained at finite frequency.

## 8. Inverse, physical costs, quantifiers, and remaining test

P gives a positive actual root/geometry neighborhood and the complete
Gram inverse certificate at the same frozen h. It separately enforces
the literal old cap ||R_V||<=2K_D; it is not replaced by a new cap.
For a fixed carrier list, sigma=sqrt(epsilon N), the entire exposed
path has the actual fixed-order debit

  A_j<=A_h,j sqrt(epsilon) N^(j+1/2)+A_g,j epsilon N^(j+4)
                              +epsilon E_j||f_exposed||Cj. (28)

An arbitrary ordinary component has B_j<=epsilon E_j||f_other||Cj.
Retuning adds C_tune,j C_root(t_h² A_1+B_1), with
t_h=h³exp(-mu_ch/h), and the outer path has its independent costs.
All constants depend on this actual finite body and chosen profiles.

For the pure phase, put m_N^obs=||W h_N+Vt eta_N||X>0 and
n_N=N_(h_N)+N_t eta_N. One valid JOINT sequence is
m_N=max(m_N^obs,|Z^-1 n_N|), epsilon_N=m_N,
sigma_N=sqrt(Nm_N). This includes the complete material modal first jet;
an observation-only scale is not used to assert modal convergence.
The proof checks every finite Taylor,
mixed-jet, geometry, root and literal-inverse condition along this
sequence. Every fixed positive-carrier triple, with its real ordinary
inner and outer profiles, is realized in X along such a sequence.
Each fixed Cj displacement tends to zero. This does not
give a prescribed useful epsilon=theta e or a summable trajectory.

The actual unfinished problem is now explicit: evaluate (12)/(14) and
(21), or construct positive feasible profiles with a useful raw-target
error and all (28)/old-cap debits at the SAME frozen body. The optical
moment in (19), inverse-Gram price in (24), transported moments and
surviving drift in (6) cannot be omitted. This packet proves no
affordable quarter-error update, favorable rank of H on divergence-free
tensors, observation-space projector, renewed class, or exact CB pair.
