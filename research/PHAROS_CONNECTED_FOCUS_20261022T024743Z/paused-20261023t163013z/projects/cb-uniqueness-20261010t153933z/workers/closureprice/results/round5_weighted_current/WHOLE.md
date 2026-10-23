# Complete closureprice R5 weighted-current author packet

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
Same frozen ac6 first output; no gate, reseeding, new actor, Goal operation or successor.

<!-- BEGIN S.md -->

# Observation-dual source bounds for the complete weighted shell current

execution_backend: PHAROS. Worker closureprice, continuation R5.
Status: AUTHOR_UNVERIFIED. One whole proof and diagnosis; no fact_submit.
The same qualified ac6 first output is used throughout. No n, h, delta,
profile, root, incident field or physical geometry is selected again.

## Physical objects and fixed source

Fix the preassigned k>0, d in S² and p(x)=exp(ik d·x) with coefficient one.
A legal CB material is nonempty, bounded and path connected, with complete
compact connected one-sided embedded C-infinity boundary and connected own
exterior. U_E=p+s_E is its actual sound-soft total field; s_E is outgoing,
with full complex FF4 convention s_E(r theta)=exp(ikr)F_E(theta)/(4pi r)
+O(r^-2). Normals point from material into its own fluid.

Freeze the instance of fact_id ac6edaca56e3ddfa and its executed first path.
The old outer body B0 is the origin-centered torus of major radius 32/k,
minor radius 8/k and axis d. Write Sigma0=boundary B0, W0 for its paid analytic continuation,
C_delta for the housing of minor radius 8/k-delta, Gamma=boundary C_delta,
g=W0|Gamma, and E_delta for the complete outgoing Dirichlet solver of
C_delta. The finite even n, s=2pi/n, positive h, all rows and six roots,
inner material D=D_*, real polynomial f and step a are the native ones.
Put Y_u(y)=y+u f(y)nu0(y), 0<=u<=a; let B_u be the native ambient-image
material with boundary Y_u(Sigma0). Put B=B_a and Sigma=boundary B.
Let E_B and Lambda_B be its outgoing Dirichlet and material-normal DtN
operators, q=partial_nu U_B, and P_B,x its Poisson column per physical area.

The original observers remain

 X=H²({50/k<|x|<52/k};C) direct-sum H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C) direct-sum H²(S²;C).

Volume H² counts each Cartesian multiindex through two once; the sphere
norm uses function, covariant gradient and Hessian. All FF4 is retained.
Inner products are conjugate-linear first. The subscript R means real part.
For Y equal to X or Yplus, write p_x^Y=Obs_Y P_B,x.
Write e=||Obs_X(U_B-U_D)||X, e0=||Obs_X(U_B0-U_D)||X,
q0=partial_nu0 U_B0, with nu0 the material normal of B0, and
v0=||Obs_X E_B0(q0 f)||X>0. The fixed positive native source scale ell
and angle eta, 0<eta<=1, satisfy
e0>=(1-eta/16)s²ell, e>=47e0/64 and a<=e0/(4v0).
Their values and the native eligibility threshold e_star are unchanged.

The complete physical normalized equations are

 Hhat_h=w_h/t_h, t_h=h³ exp(-mu_ch/h),
 Ghat_h=(Hhat_h^infinity)*Hhat_h^infinity,
 bhat_h=4pi Hhat_h^infinity(-d),
 c_h=(A_n-ik Ghat_h)^(-1)bhat_h,
 U_D=v_h^bg+Hhat_h c_h.                                      (S1)

Here mu_ch>0 is the native channel constant, w_h is the row of all three
complete moment-normalized physical lifts and v_h^bg is the complete
complementary field. Infinity is ordinary far field FF4/(4pi); all columns remain,
and A_n is the original real symmetric Schur target at the same six roots.
Let mu_h,j=t_h^-1 Tr_Gamma(w_h,j)dS, nu_bg=Tr_Gamma(v_h^bg-U_Cdelta)dS.
For each actual aperture A_p,h and its original node y_p define
m_pj=mu_h,j(A_p,h), sigma_pj=mu_h,j|A_p,h-m_pj delta_y_p. Thus

 Xi_h=g dS-nu_bg-sum_(p,j)c_h,j[m_pj delta_y_p+sigma_pj],
 S=E_delta Xi_h=W0-U_D, z=S|Sigma-W0|Sigma=-U_D|Sigma,
 R=Obs_X E_B z, e=||R||X>0, cD=q-Lambda_B z.                 (S2)

F_R denotes the full FF4 component of R. Every sigma_pj has zero mass
but is retained. Both masses and coefficients
can be complex. Equations (S1)-(S2) use all walls and all actual fluid.
The source is used only outside C_delta or in its separated outer collar.

## Exact current and the relevant observation tests

For lambda>0 set d_lambda=|q|²+lambda² and

 m_lambda=Re(z conjugate(q))/d_lambda,
 H_lambda=Obs E_B(q m_lambda),
 G_lambda=Obs E_B(lambda² z/d_lambda),
 T_lambda=Obs E_B[iq Im(z conjugate(q))/d_lambda],
 D_lambda=R-H_lambda=G_lambda+T_lambda.                     (S3)

Use the indicated Y observation for a Y norm. Let Omega=B\closure(D),
j_D=Im(conjugate(U_D) grad U_D), J=Im(z conjugate(q)),
b_z=Im(conjugate(z)Lambda_B z). The complete shell identity is

 integral_Sigma psi J
  =integral_Omega grad(psi_tilde)·j_D-integral_Sigma psi b_z (S4)

for every real smooth extension psi_tilde with boundary value psi.
Every inner boundary contribution is zero because U_D=0 there.
In particular integral J=-k||F_R||L²²/(16pi²).

The observation tests actually needed are, for v in the real Hilbert space Y,

 w_v(x)=<v,p_x^Y>Y,
 K_lambda^Y(x)=i q(x)p_x^Y/d_lambda(x),
 psi_v(x)=Re<v,K_lambda^Y(x)>Y.                            (S5)

They are smooth for lambda>0. An extension can be supported entirely in
a paid inward collar of Sigma contained in the old W0 collar and outside
C_delta. No field continuation into a new material is made. If Ktilde
is this Hilbert-valued extension, define

 B_lambda^Y=integral_Omega grad(Ktilde_lambda^Y)·j_D,
 Q_lambda^Y=integral_Sigma K_lambda^Y b_z.

Then, exactly and independently of the chosen extension,

                 T_lambda^Y=B_lambda^Y-Q_lambda^Y.         (S6)

P reconstructs source-specific ||z||Cj<=Z_j e at each fixed j from native
source moduli, without using R3/R4 as predecessors. Consequently
||Q_lambda^Y||Y<=C_Q(lambda)e² with its full DtN constant retained.
This estimate does not price C_Q(lambda)e against the old e_star.

## Uniform source prices after the signed expression is retained

The following are real-linear trace-to-observation maps, not inverses:

 M_T,lambda u=integral_Sigma p_x^Y iq Im(u conjugate(q))/d_lambda,
 M_D,lambda u=integral_Sigma p_x^Y[lambda²u+iq Im(u conjugate(q))]/d_lambda.

For M=T or D put

 chi_v^T=-i psi_v conjugate(q),
 chi_v^D=(lambda²/d_lambda)w_v-i psi_v conjugate(q),
 tau_y(x)=P_delta,y(x)|Sigma,
 A_v^M(y)=integral_Sigma chi_v^M(x) tau_y(x)dS_x.           (S7)

The main useful cancellation is

 |chi_v^T(x)|<=|w_v(x)|,  |chi_v^D(x)|<=|w_v(x)|            (S8)

for EVERY lambda>0, including at q=0. Thus for every fixed source
derivative order j there is a finite forward constant K_j^Y, independent
of lambda, such that

 sup_y |D_y^j A_v^M(y)|<=K_j^Y ||v||Y.                    (S9)

One explicit choice is the supremum, over the finite physical source atlas,
of integral_Sigma ||p_x^Y||Y |D_y^j tau_y(x)|dS_x, with the chart comparison
factors included. Only the actual observation-dual family is bounded.
No arbitrary-weight estimate or graph norm defined through an inverse is
introduced. In particular (S8)-(S9) remove the apparent lambda^-1 loss
from the COMPLETE observed phase/source discrepancy. They do not remove
that loss from separately estimated bulk and quadratic wall integrals.

For the real rows r_p in R³ put
mu_n,j=sum_p r_pj delta_y_p, H_n=sum_p P_delta,y_p r_p^T,
c0=(1,i,0)^T, c_n=rho_n c0, with the EXACT native passive quotient rho_n.
Define the comparison trace and observations on the CURRENT outer wall by

 z_n=Tr_Sigma E_delta(g dS-sum_j c_n,j mu_n,j)-W0|Sigma,
 T_lambda,n=M_T,lambda z_n, D_lambda,n=M_D,lambda z_n.      (S10)

These are comparison quantities, not replacement physical fields.
For v in Y define

 a_j(v)=sup_Gamma |D_y^j A_v^M(y)|, j=0,1,
 A_n(v)_j=sum_p r_pj A_v^M(y_p),
 epsilon_v=sqrt(3)[a_0(v)e_mass+a_1(v)d_ap M_TV],
 E_M(v)=C_bg a_0(v)h³+epsilon_v C_c
                          +(|A_n(v)|_2+epsilon_v)e_c.     (S11)

Here e_mass bounds the summed mass errors in each column, d_ap bounds
actual aperture diameters, M_TV bounds each normalized column's total
variation, C_bg h³ bounds ||nu_bg||TV, and C_c bounds |c_n|_2.
These and e_c are the original positive-h moduli;
e_c=2(Delta_b+k Delta_G C_c)/(k g_K) includes the full linked-load and
Gram perturbation: Delta_b>=|bhat_h-b_n|, Delta_G>=||Ghat_h-G_n||,
G_n>=g_K I, b_n=4pi H_n^infinity(-d), G_n=(H_n^infinity)*H_n^infinity.
Source derivatives and aperture distances use the
same physical chart convention. The exact error scalar is

 (v,M_lambda z-M_lambda z_n)_R
 =-Re{ int A_v^M dnu_bg + delta A(v)^T c_n
                          +(A_n(v)+delta A(v))^T(c_h-c_n)}, (S12)

where delta A(v)_j=int A_v^M d(mu_h,j-mu_n,j).
These are bilinear transposes, not Hermitian pairings. In particular the
actual third coefficient, every spread and every conjugate contribution
in the underlying real part are present. Its absolute value is <=E_M(v).

Let E_M^Y=sup_(||v||Y=1) E_M(v). A wholly explicit lambda-independent
majorant E_*^Y follows from (S11) by replacing a_j(v) by K_j^Y and
|A_n(v)| by K_0^Y sum_p|r_p|_2. If K_0^+,K_1^+,H_K are the native
positive observation bounds for the old Poisson columns, first source
derivatives and the full finite three-column map, put

 L_*^Y=max{K_0^Y/K_0^+, K_1^Y/K_1^+,
                         K_0^Y sum_p|r_p|_2/H_K}.

Then E_M^Y<=E_*^Y<=L_*^Y Eplus. The ALREADY paid native inequalities give

 Eplus/e <=min(2 eta,1)/[47(1-eta/16)]
          <=min(32 eta,16)/705,
 E_M^Y/e <=[min(32 eta,16)/705]L_*^Y.                     (S13)

The multiplier L_*^Y is a forward, source-to-observer quantity. It can be
large; it was not included in the old positive-h selection threshold.
Explicitly Eplus=C_bg K_0^+h³+e_H^+ C_c+(H_K+e_H^+)e_c, where
e_H^+=sqrt(3)(K_0^+ e_mass+K_1^+ d_ap M_TV), and its native bound is
Eplus<=s²ell min(eta/32,1/64). Equations (S6),(S12) also give the exact bulk
observation B_lambda=T_lambda,n+(T_lambda-T_lambda,n)+Q_lambda.

## Complete signed tests and the remaining estimate

All signed finite-grid, removed-row and passive contributions stay in
T_lambda,n and D_lambda,n. P gives their exact decomposition and a C4
quadrature error priced by A_v^M itself, uniformly in lambda. The tests are

 max(0,||D_lambda,n||Yplus-E_D^Yplus)
       <=||D_lambda||Yplus<=||D_lambda,n||Yplus+E_D^Yplus,   (S14)

 e²-(R,D_lambda,n)_R-e E_D(R/e)
       <=Pi_lambda:=(R,H_lambda)_R
       <=e²-(R,D_lambda,n)_R+e E_D(R/e).                  (S15)

In (S15) M=D and Y=X; it prices only the one ACTUAL test v=R/e.
This is sharper than using a supremum over arbitrary weights.
The derivative of e²/2 under the specified ordinary velocity m_lambda
is -Pi_lambda. No actual update is performed here.

The actual-q sublevel estimate of fact_id 2c98210dc59fde04 gives constants
C_zeta,b>0 with area{|q|<=t}<=C_zeta t^b for small t. Consequently the
observed operators M_T,lambda and M_D,lambda have the SAME lambda-down-to-0
limit on each smooth trace, namely the full Poisson kernel integral of its
pointwise phase component iq Im(u conjugate(q))/|q|² off {q=0}.
That set has area zero. This is an
observation limit, not a claim that the unregularized real profile is smooth.
For the actual trace the convergence error and ||G_lambda||Y are bounded by

 C_reg^Y e lambda^[2b/(b+2)]                              (S16)

for sufficiently small lambda. Source derivatives in (S9) have the analogous
rate. Thus the physical source price in (S13) does not blow up when paying
the regularization. Profile Cj prices can still grow with lambda^-1.

No estimate in this packet proves either right side of (S14) is <e or the
lower side of (S15) is positive on the frozen ac6 member. The exact missing
numbers are the signed finite-source observations in (S10), together with
their priced physical errors (S11), in the original norm. The scalar
passivity/optical identity does not evaluate these nonconstant dual weights.

A separate internally proved spherical-shell diagnostic obeys the entire
shell conservation law and uses these very Poisson observation weights,
yet its full canonical discrepancy/residual ratio tends to one. Its incident
field is an explicitly different entire two-mode field, NOT the original
unit plane, and it does not have the frozen ac6 source. It disproves only
the inference from conservation and these weights alone. It is not a CB
counterexample for the problem, nor a disproof of the desired ac6 estimate.

The new result is the uniform-in-lambda observation-dual source budget and
the full weighted-current diagnosis. There is no renewed contraction,
full two-wall obstruction, parameter refinement, trajectory or endpoint.

<!-- END S.md -->

<!-- BEGIN P.md -->

# Proof and diagnosis of the complete observation-weighted current

execution_backend: PHAROS. AUTHOR_UNVERIFIED. All new arguments are internal
to this whole packet. Native facts used at their exact scopes are ac6edaca56e3ddfa,
affc6ad13adab66d, be009316fe50f7a8, 9c6765dbbdd8695f, edce6d1507222d53,
and 2c98210dc59fde04. R3/R4 and historical advice are leads, not predecessors.
No external theorem is imported. All areas and normals below are physical.

## 1. Complete physical source and comparison error

Native affc and be009 give, at the same six real roots,
Z=t_h² A_n-ik G_h, G_h=F_h*F_h, b_h=4pi F_h(-d),
Z alpha_h=b_h, U_D=v_h^bg+w_h alpha_h. Dividing by t_h and setting
c_h=t_h alpha_h gives (S1). No normalized error gains another t_h.
The cancellation of complementary and lift volume forcings occurs only
in this complete sum. The proof never treats an individual resonant lift
as a free homogeneous field in its whole drilled exterior.

Outside C_delta, every lift is homogeneous and outgoing with its actual
aperture trace. The complementary difference v_h^bg-U_Cdelta has trace
nu_bg. The full exterior Poisson representation from native 9c gives

 U_D=U_Cdelta+E_delta(nu_bg+sum_j c_h,j mu_h,j),
 W0=U_Cdelta+E_delta(g dS).

Their difference is (S2). Splitting each aperture into its actual mass
and zero-mass spread is an identity of measures. For x in the paid collar,

 E_delta sigma_pj(x)
   =int_Ap,h [P_delta,y(x)-P_delta,y_p(x)]dmu_h,j(y).       (P1)

No spread is discarded and no singular atomic datum is inserted into an
H1 inverse: every atomic kernel evaluation here is at positive separation.

The finite real-row comparison retains G_n=F_n*F_n, b_n=4pi F_n(-d),
F_n=H_n^infinity. The native passive scalar is real and 3/4<rho_n<5/4;
c_n=rho_n(1,i,0)^T solves (A_n-ikG_n)c_n=b_n. Put
delta b=bhat_h-b_n and delta G=Ghat_h-G_n, distinguished from their
nonnegative bounds Delta_b and Delta_G in S11. Subtraction gives

 Delta c=c_h-c_n
  =(A_n-ikGhat_h)^(-1)[delta b+ik delta G c_n].             (P2)

Since G_n>=g_K I and ||delta G||<=Delta_G<=g_K/2, the imaginary part of
v*(A_n-ikGhat_h)v bounds the inverse by 2/(k g_K). This yields precisely
the e_c used in (S11). In particular c_h,3 is the third component of (P2),
not zero. All cross Gram entries and the original linked load remain.

The native bound, at this same n and positive h, is

 e_H^+=sqrt(3)(K_0^+ e_mass+K_1^+ d_ap M_TV),
 Eplus=C_bg K_0^+h³+e_H^+ C_c+(H_K+e_H^+)e_c
                          <=s² ell min(eta/32,1/64).      (P3)

It uses total-variation aperture bounds, summed mass errors for each
column and the complete background trace. This is not differentiation
of a C0 approximation. Native ac6 also gives
e0>=(1-eta/16)s²ell, e>=47e0/64, a<=e0/(4v0), and the whole path gap
>15delta/16. The comparison outer field is never used in place of U_B.

The actual outgoing difference U_B-U_D has trace -U_D=z on Sigma.
Complete exterior uniqueness therefore gives Obs E_B z=Obs(U_B-U_D).
The same uniqueness applies to every old column P_delta,y outside B.
It proves exact Poisson transfer to Sigma, with no short-gap substitution.

## 2. Derivation and localization of the full shell identity

On every component of Omega=B\closure(D), the actual U_D is smooth and
solves Helmholtz. Direct differentiation gives

 div Im(conjugate(U_D) grad U_D)
  =Im(|grad U_D|²-k²|U_D|²)=0.                            (P4)

Its flux on an inner wall is zero because U_D=0. The outward normal of
Omega on Sigma is nu_B. Since U_D=-z and
partial_nu U_D=q-Lambda_B z there,

 j_D·nu_B=Im[-conjugate(z)(q-Lambda_B z)]=J+b_z.           (P5)

Apply the divergence theorem to psi_tilde j_D on the COMPLETE shell,
including every channel wall and other actual inner fluid boundary. This
proves (S4). The diagonal outgoing Green identity of native edce, in FF4,
is Im int conjugate(z)Lambda_B z=k||F_R||²/(16pi²); psi=1 gives the
stated scalar optical identity. There is no extra sign inference from it.

For the actual path, Sigma lies within delta/16 of Sigma0. Choose a
positive inward collar width w smaller than the native outer reach,
delta/32 and the fixed chart separations, shrinking w by the finite
normal-chart constants if needed. This collar lies in
K_delta={dist(x,Sigma0)<=delta/4}, outside C_delta and outside D.
It uses the actual new normal coordinates x=y+r nu_B(y), -w<=r<=0.
Let chi(r) be real, equal to one near zero, and zero with all derivatives
near -w. Set

 Ktilde_lambda(x)=chi(r)K_lambda(y)

in this collar and zero in the rest of Omega. This is a smooth extension.
For each fixed lambda its gradient norm is bounded by the finite chart
constant times w^-1||K_lambda||C0+||K_lambda||C1. All current evaluations
in its support use the exact U_D=W0-S on a paid domain. No deep continuation
of U_B is needed, and no inner wall has been removed from (P4)-(P5).

Real Hilbert duality, applied to (S4), proves (S6). The Bochner integrals
exist because the collar and Sigma are compact and all integrands are smooth
for lambda>0. If two extensions have the same boundary value, their difference
has zero outer trace; applying (P4) and the zero inner flux proves that their
bulk integrals agree. Thus no extension choice changes the signed answer.

For completeness, a thin collar does not make the cross current small.
In it the exact identity is

 j_D=j_W0-Im(conjugate(W0)grad S+conjugate(S)grad W0)+j_S. (P6)

Each term is divergence free where W0 and S solve the same real-coefficient
Helmholtz equation. At the OLD wall W0=0 and partial_nu W0=q0. Its cross
flux is Im(S conjugate(q0)), while the j_S flux is
Im(conjugate(S)Lambda_0 S). Integrating a supported extension against the
cross current gives precisely that weighted linear phase for EVERY positive
collar width. The cutoff's normal derivative integrates to one. Hence a
factor of collar width cannot be inserted into this linear contribution.
This is an algebraic diagnosis, not a new physical family obtained by scaling S.

## 3. Internally reconstructing the source-relative wall bounds

This section pays the quadratic wall term and the regularization rate. It
does not import R3's unverified conclusion. For each fixed j let k_j,0 and
k_j,1 bound the Cj(K_delta) norm of P_delta,y and its first source derivative.
These are finite forward constants. The exact kernel is

 P_delta,y(x)=partial_nu_y Phi_k(x-y)
               -Lambda_Cdelta[Phi_k(x-·)|Gamma](y),
 Phi_k(t)=exp(ik|t|)/(4pi|t|).

Native 9c's complete fixed inverse and boundary regularity, applied to the
separated free-kernel loads and their fixed derivatives, give these bounds.
The corresponding full observer kernels and angular derivatives are bounded
by the same mechanism. No spherical harmonic is truncated.

In the fixed Cartesian frame with third axis d, write R0=32/k, b=8/k-delta,
Y_delta(theta,phi)=((R0+b cos(theta))cos(phi),
(R0+b cos(theta))sin(phi),b sin(theta)) and
J_delta(theta)=b(R0+b cos(theta)). Thus dS=J_delta dtheta dphi.
Put H0=E_delta(Re g,Im g,cos(phi)), G_j=||E_delta g||Cj(K_delta).
On the actual shifted periodic grid, the Cj(K_delta)-valued function
J_delta(theta)P_delta,Ydelta(theta,phi)(Re g,Im g,cos(phi)) has four
source derivatives. Its Fourier coefficient at l in Z² is bounded by
M_j,4(1+|l|²)^-2 by applying
(1-partial_theta²-partial_phi²)² under the integral. This
sequence is summable. Uniform Fejer approximation identifies its absolutely
convergent Fourier sum with the original function. The grid retains only
l=nq; summing q!=0 gives a bound C_Q M_j,4 s^4. Grid shifts have modulus-one
Fourier factors, so the bound applies to the actual shifted rule.

Native affc's row perturbation sum is <=s^8, the deleted row has size
<=V_*s² and the full feedback size is <=C_zeta s^8. Consequently, for
s<=1, there is an explicit finite D_j with

 ||H_n-H0||Cj(K_delta)<=D_j s²,
 D_j=C_Q M_j,4+k_j,0(V_*+1+C_zeta).                       (P7)

Use also the original product source norm N controlling the whole far
field and its linked evaluation at -d. The identical derivation supplies
D_N s². The passive quotient
rho(H)=-Im(c0*b(H))/(k||H^infinity c0||²) has bounded first derivative
C_rho on the native neighborhood where the denominator is >=kE0/2.
Both numerator and denominator derivatives enter this constant.
Native be009's actual-load identity gives rho(H0)=1. Thus

 |rho_n-1|<=C_rho D_N s²,
 ||E_delta g-H_n c_n||Cj(K_delta)
 <=s²[C_rho D_N G_j+(5sqrt(2)/4)D_j]=s² A_j.              (P8)

Let H_j=k_j,0 sum_p|r_p|_2, or the larger native box-bound if required,
and L_j=max(1,k_j,0/K_0^+,k_j,1/K_1^+,H_j/H_K).
Apply (P1), the background bound and (P2) BEFORE taking norms. Termwise
comparison with (P3) gives

 ||U_D-(U_Cdelta+H_n c_n)||Cj(K_delta)<=L_j Eplus.

Combining with (P8) and the lower bound on e0 proves

 ||S||Cj(K_delta)<=S_j e0,
 S_j=[A_j+L_j ell eta/32]/[(1-eta/16)ell].                 (P9)

This uses positive native source moduli, not inversion of a small observed
residual. All constants are forward-defined and can be large at fixed delta.

Along the straight old normal graph,
W0(Y_a(y))=int_0^a f(y)partial_nu0 W0(Y_u(y))du.
Finite chain/product rules, the paid continuation bounds and
a<=e0/(4v0) control every Cj pullback of this trace by C_W,j e0.
The normal/area transformations use det(DPsi)|DPsi^-T nu0| and its inverse;
their fixed derivatives are paid by native ac6. Applying these chart bounds
to (P9) gives ||z||Cj(Sigma)<=Z_j e using e0/e<=64/47.

In particular choose Z_1 for C1. Native 9c gives the complete bounded map
Lambda_B:H1(Sigma)->L2(Sigma), with norm C_Lambda. It follows from a boundary
lift, the full fixed outgoing inverse and local boundary regularity; no
bounded-shell inverse or nonresonance is used. By Cauchy-Schwarz,

 ||Q_lambda^Y||Y
 <=sup_Sigma ||K_lambda^Y||Y ||z||L2 ||Lambda_B z||L2
 <=[P_max^Y/(2lambda)] C_Lambda C_area Z_1² e².             (P10)

C_area is the explicit fixed conversion of C1 to H1 and L2 norms on Sigma,
and P_max^Y=sup||p_x^Y||. This proves the stated full quadratic estimate.
It is an upper bound, not a signed or lower estimate, and its new constant
does not occur in native ac6's e_star selection.

## 4. The cancellation in the actual dual weights

At a point with q!=0 decompose a complex number u, as a real two-vector,
into

 P_parallel u=q Re(u conjugate(q))/|q|²,
 P_perp u=iq Im(u conjugate(q))/|q|².

They are orthogonal real projections and sum to the identity. Put
t=|q|²/(|q|²+lambda²). The two trace multipliers in (S7) are

                 T: t P_perp,
                 D: P_perp+(1-t)P_parallel.              (P11)

Both have Euclidean real operator norm at most one. At q=0 they are,
respectively, zero and the identity, with the same bound. This is a
pointwise two-dimensional fact, not an assertion about the observer norm.

For v in Y put w_v=<v,p_x^Y>. Expanding the real part of (v,M u) gives

 (v,M_T u)_R=Re int[-i psi_v conjugate(q)]u,
 (v,M_D u)_R=Re int[(lambda²/d_lambda)w_v-i psi_v conjugate(q)]u.

This proves (S7). Alternatively direct calculation gives

 chi_v^D=[(lambda²+|q|²/2)w_v-conjugate(q)² conjugate(w_v)/2]/d_lambda.

The real transpose of a norm-at-most-one matrix also has norm at most one;
or the triangle inequality in the last display gives (S8). For T, the bound
is |chi_v^T|<=|q|²|w_v|/d_lambda<=|w_v|. The factor q in the phase has
canceled the apparent singularity of K_lambda. No bound on an arbitrary
psi or on an inverse-defined norm enters this argument.

Fubini is legitimate for the compact separated kernels and finite trace
measures. Differentiating only in the source variable y yields

 D_y^j A_v^M(y)=int_Sigma chi_v^M(x)D_y^j tau_y(x)dS_x.

Using |w_v|<=||v||Y ||p_x^Y|| proves (S9), with the explicit forward
integral there. In particular these constants are uniform in lambda for
EVERY fixed source derivative order. Derivatives of chi in x, which might
be singular as lambda decreases, were not used. This distinction is what
the direct observation-dual transfer gains over a Cj wall projection bound.

The same construction gives an exact vector formula, if desired. With
K=iq p/d_lambda, set

 A_plus(y)=(1/(2i))int_Sigma K tau_y conjugate(q),
 A_minus(y)=-(1/(2i))int_Sigma K conjugate(tau_y)q.

Then M_T Tr E_delta Xi=int A_plus dXi+int A_minus d(conjugate(Xi)).
The second integral is essential. This makes explicit why one cannot move
a complex c_h through this real-linear phase map as though it were complex
linear. The scalar formula (S12) retains it through the real part.

## 5. Exact physical error and original-residual prices

Fix v, M and lambda. By (S2), (S7),

 (v,M z)_R=Re int_Gamma A_v^M dXi_h
                  -Re int_Sigma chi_v^M W0.

Subtract the analogous expression for z_n. Write
delta A_j=int A_v^M d(mu_h,j-mu_n,j). In each aperture, add and subtract
the value at y_p. The mass-error part is bounded by a_0 e_mass; the
zero-mass spread is bounded by a_1 d_ap M_TV. The same physical chart
comparison as in native (P3) is included in a_1. Thus
|delta A|_2<=epsilon_v. The background contribution is <=C_bg a_0 h³.
Expanding c_h=c_n+Delta c gives (S12), then Cauchy-Schwarz in C³ gives
(S11). Its transpose is bilinear because the coefficient multiplies the
complex source; the outer Re is taken only after the full sum.

For unit v, (S9) gives a_j<=K_j^Y and
|A_n(v)|<=K_0^Y sum_p|r_p|_2. Substitution into (S11) gives E_*^Y.
Compare term by term with (P3). With L_*^Y as in S,
epsilon_v<=L_*^Y e_H^+ and
K_0^Y sum|r_p|+sqrt(3)(K_0^Y e_mass+K_1^Y d_ap M_TV)
 <=L_*^Y(H_K+e_H^+). Thus E_*^Y<=L_*^Y Eplus.

Real Hilbert duality proves
||M z-M z_n||Y<=E_M^Y<=E_*^Y. All inputs to E_*^Y are fixed positive-scale
forward quantities. Applying the native lower bound to (P3),

 Eplus/e <=64 min(eta/32,1/64)/[47(1-eta/16)]
         =min(2eta,1)/[47(1-eta/16)]
         <=min(32eta,16)/705.                            (P12)

No finite-h parameter was changed to obtain this bound. The factor L_*^Y
cannot be silently removed: the original source moduli were selected with
the unprojected observation kernels K_0^+,K_1^+,H_K, not these new kernels.
Uniformity in lambda has been proved; smallness in delta or in this
dimensionless multiplier has not.

For Y=X the same error proof can be run only at v=R/e. Its a_j(v), exact
A_n(v), and signed error (S12) may be substantially smaller than the uniform
majorant. They are a legitimate master-X test because v is an actual vector
of X and p_x^X is its full forward Poisson column. There is no assumed lift
of a separately prescribed wall functional.

## 6. Full signed finite-grid and passive structure before estimating

This section isolates the still-unestimated actual coefficient; it does
not replace the frozen model by a limiting measure. Put
D_delta=J_delta(theta_*+pi)P_delta,y_delta f_delta(y_delta)^T,
where f_delta=(Re g,Im g,cos(phi)) and y_delta is the native deleted node.
Define the ENTIRE comparison remainder as a three-column field

 Q_n=H_n-H0+s² D_delta.                                  (P13)

It is the actual shifted-grid quadrature error, the sum of all surviving
row perturbations and the complete feedback row. This definition retains
their signs. The one deleted unperturbed row is exactly s²D_delta;
any perturbation at a deleted row is included with its actual remaining
sign in Q_n. The perturbation total remains bounded by s^8.

Let M be either of the two maps on the CURRENT Sigma, and put
Z_M=M Tr E_delta g, A_M=M Tr(D_delta c0),
Q_M=M Tr(Q_n c0), W_M=M(W0|Sigma). Because rho_n is REAL,

 M z_n=(1-rho_n)Z_M+rho_n s² A_M-rho_n Q_M-W_M.           (P14)

This is an exact finite formula. The passive even term, feedback and
changed Poisson kernel remain in it. In particular, neither an old-wall
kernel nor q0 has been substituted for q on Sigma.

For the single test v the quadrature integrand is the complex periodic
function F_v(theta,phi)=J_delta(theta)g(theta,phi)A_v^M(Y_delta(theta,phi)).
With Fourier normalization (2pi)^-2, set
M_4(v)=||(1-partial_theta²-partial_phi²)² F_v||infinity and
C_Q=(4pi²)^-1 sum_(r in Z²\{0})|r|^-4<infinity.
The same justified Fourier summation as in Section 3 gives

 |(v,Q_M)_R|
 <=C_Q M_4(v)s^4+a_0(v)(sqrt(2)+C_zeta)s^8.              (P15)

The sqrt(2) is |c0|_2 for the three-component row perturbation. C_zeta
bounds the full complex feedback amplitude divided by s^8. By (S9), the
right side divided by ||v|| has a lambda-independent upper bound. It can
depend on delta and the current outer forward map. All source derivatives
here are of the observation-dual kernel itself.

For comparison with the native leading source L_delta=D_delta c0+
r_delta E_delta g, use the exact passive derivative r_delta=D rho(H0)[D_delta].
It equals the native complete expression

 [-Im(c0*b(D_delta))-2k Re< H0^infinity c0,D_delta^infinity c0>]
                                      /[k||H0^infinity c0||²].

Define epsilon_rho=rho_n-1+s²r_delta. Differentiating the quotient on the
native neighborhood gives finite bounds C_rho,1,C_rho,2, including both
load and denominator terms. Taylor's integral formula gives

 |epsilon_rho|<=C_rho,1||Q_n||N
                +(C_rho,2/2)||H_n-H0||N².               (P16)

The original full source norm N controls the linked evaluation at -d.
The segment from H0 to H_n is in the chosen native quotient neighborhood;
equivalently the same bounds follow by expanding its positive denominator
on the small convex kernel ball used for native source selection.
Equation (P15)'s unprojected counterpart bounds ||Q_n||N by
C_N,4 s^4+C_N,8 s^8, while (P7) bounds ||H_n-H0||N by D_Ns².

Substituting into (P14) yields the exact refinement

 M z_n=s² M Tr L_delta-W_M
       -epsilon_rho Z_M+(rho_n-1)s² A_M-rho_n Q_M.        (P17)

Equations (P14) and (P17), not the norms of their separate terms, are the
finite-source objects tested by (S14)-(S15). Formula (P15) can bound their
finite-grid remainder, but it does not supply a sign for the whole leading
sum. The native choice of n paid the unprojected source tolerance. It did
not pay the new M_4(v) or the projected leading coefficient in (P17).

The scalar passive identity involves the original load and radiation Gram.
The kernel A_v^M is a DIFFERENT, nonconstant bilinear source functional.
None of the preceding algebra identifies it with that one scalar functional.
This observation is a precise missing-identity statement, not a proof that
the actual value of (P14) is large or that no additional cancellation exists.

## 7. Regularization limit and the full signed comparison

Apply part 3 of native 2c98210dc59fde04 to the actual complete outer field
U_B. Its hypotheses hold by native ac6; no outer transverse zero is assumed.
Since {|q|<=t} is contained in {|Im q|<=t}, there are b>0, C_zeta,t_*>0
such that its area is <=C_zeta t^b for 0<t<=t_*. In particular {q=0}
has area zero. For 0<lambda<=min(1,t_*^((b+2)/2)), put
t=lambda^(2/(b+2)). Splitting the surface into {|q|<=t} and its complement,

 I_lambda:=int_Sigma lambda²/(|q|²+lambda²)
 <=(C_zeta+area(Sigma))lambda^(2b/(b+2)).                 (P18)

Define M_0 u=Obs E_B(P_perp u) off {q=0}, using zero there. This is a
well-defined Bochner kernel integral for bounded u; no smooth boundary
inverse is being invoked for a discontinuous datum. From (P11), away from
the null set,

 |(D_trace,lambda-P_perp)u|<=lambda²|u|/d_lambda,
 |(T_trace,lambda-P_perp)u|<=lambda²|u|/d_lambda.

The same bounds hold on the null set if needed for D, and integrations
are unaffected. Hence

 ||M_D,lambda u-M_0u||Y,
 ||M_T,lambda u-M_0u||Y,
 ||Obs E_B(lambda²u/d_lambda)||Y
                 <=P_max^Y ||u||infinity I_lambda.       (P19)

Use Section 3's ||z||infinity<=Z_0 e to obtain (S16). For the source
kernels, replace ||u||infinity by the uniform norm of D_y^j tau_y.
The bound is uniform over unit v. This proves strong observation convergence
with a rate and fixed source-derivative control, with no reselection of
physical parameters. It does not assert convergence of m_lambda in Cj.

The triangle and reverse triangle inequalities applied only AFTER the full
signed quantity D_lambda,n has been formed give (S14). Moreover

 Pi_lambda=(R,R-D_lambda)_R=e²-(R,D_lambda,n)_R
                                      -(R,D_lambda-D_lambda,n)_R.

Apply (S12) with v=R/e to prove (S15). This retains the current outer
ordinary-shape derivative -Obs E_B(q m_lambda), supplied by native 9c.

For reference, the exact scalar current test at v is

 (v,T_lambda)_R
  =integral_Omega grad(psi_tilde_v)·j_D
                                      -integral_Sigma psi_v b_z.

Replacing its first term by zero, or bounding it independently by a presumed
quadratic quantity, is not part of (S14)-(S15). From (S6),
||B_lambda||<=||T_lambda,n||+E_T^Y+C_Q(lambda)e²; its reverse triangle
counterpart has the same quantities. These are valid bulk bounds but are
weaker for the COMPLETE signed error than retaining the cancellation via
(S8). No positive lower remainder or residual floor is inferred.

The strongest resulting certificates are the actual computable bounds
||D_lambda,n||Yplus+E_D^Yplus<e, or
(R,D_lambda,n)_R+e E_D(R/e)<e². Neither has been established for the frozen
member. The uniform regularization/source control is a proved author advance;
the favorable original-X sign or useful strict fraction remains unpaid.

## 8. Stress test: an entire physical shell with a different incident field

This section tests ONLY the implication from the weighted conservation law
and the Poisson observation-dual family. It is not the frozen ac6 member and
does not use the stipulated unit plane. The distinction is essential.

Fix k>0, take A=1/k and B=A+pi/k, and let the inner and outer materials
be the balls of radii A and B. Put theta=k(r-A), Y1(omega)=omega·d and

 v(r)=sin(theta)/r,
 y1(r)=(1+1/(k²Ar))sin(theta)+(1/(kr)-1/(kA))cos(theta),
 w(r,omega)=y1(r)Y1(omega)/r.

Direct differentiation gives v''+2v'/r+k²v=0 and
y1''+(k²-2/r²)y1=0. Since Delta_S² Y1=-2Y1, both v and w solve Helmholtz
for r>A. Both vanish at r=A. At r=B,

 v(B)=0, q_*:=v'(B)=-k/B!=0,
 c_*:=y1(B)/B=[1/(kA)-1/(kB)]/B>0.

For a real epsilon>0 set U_epsilon=v+i epsilon w. This is an actual shell
solution, zero on its ENTIRE inner wall. It extends to the whole exterior
of that ball. For clarity, j_0(t)=sin(t)/t, y_0(t)=-cos(t)/t,
j_1(t)=sin(t)/t²-cos(t)/t and y_1^sph(t)=-cos(t)/t²-sin(t)/t.
Each radial mode is a real combination of these j_l and y_l functions,
with y_1 here denoting y_1^sph rather than the auxiliary y1(r) above.
The j_l times their indicated angular harmonics have removable values at
the origin and entire convergent Helmholtz series. The h_l^(1)=j_l+i y_l
terms are outgoing, as follows from their displayed sine/cosine formulas.
The identity
A_l j_l+B_l y_l=(A_l+iB_l)j_l-iB_l h_l^(1)
splits it into an entire regular incident field p_epsilon and an outgoing
field. This p_epsilon is a two-mode entire field; it is not exp(ik d·x).

Let z_epsilon=-i epsilon c_*Y1 on the outer sphere, r_epsilon=E_B z_epsilon,
and U_B,epsilon=U_epsilon+r_epsilon. It has zero outer trace, the SAME
p_epsilon and an outgoing scattered part, so exterior uniqueness makes
it the actual outer solution for this diagnostic incident field. Its
conormal is q_epsilon=cD_epsilon+Lambda_B z_epsilon=q_*+O(epsilon) in
every fixed smooth norm. In particular it is uniformly bounded away
from zero for small epsilon.

The entire shell flux satisfies

 J_c=Im(z_epsilon conjugate(cD_epsilon))
                   =-epsilon c_*q_*Y1,
 integral_Sigma J_c=0,
 integral_Sigma Y1 J_c
                   =-epsilon c_*q_* B² integral_S² Y1²!=0. (P20)

Thus the full weighted shell current is linear, despite the exact zero
inner trace and zero constant-weight flux. There is no missing inner wall.

This persists for the actual observation-dual weights. Let V=Obs_X E_B Y1;
V!=0 since its boundary trace is nonzero and exterior uniqueness/Rellich
exclude a zero observation. The observation annulus is the original one
and lies outside B. For any fixed lambda>0, expansion of the smooth
pointwise formula, using q_epsilon=q_*+O(epsilon), gives

 R_epsilon=-i epsilon c_* V,
 T_lambda,epsilon=[q_*²/(q_*²+lambda²)]R_epsilon+O_X(epsilon²),
 G_lambda,epsilon=[lambda²/(q_*²+lambda²)]R_epsilon+O_X(epsilon²),
 D_lambda,epsilon=R_epsilon+O_X(epsilon²).                (P21)

The last estimate is even uniform over lambda>=0, interpreted by the
pointwise limit at zero: Re(z_epsilon conjugate(q_epsilon))=O(epsilon²)
and |q_epsilon| has a fixed positive lower bound. Hence ||H_lambda||X
<=C epsilon², ||D_lambda||X/||R_epsilon||X tends to one uniformly, and
Pi_lambda=O(epsilon³). For the fixed unit dual v=-iV/||V||X, its weight
psi_v is exactly (S5); pairing (P21) with this v gives a nonzero linear
phase/current coefficient. The quadratic wall term is O(epsilon²) for
fixed lambda. This is a test using the required dual family itself, not
an arbitrary wall weight masquerading as a bounded master functional.

The balls are legal connected materials, but p_epsilon differs from the
original sole unit plane and the ac6 source/load/Gram equations are absent.
Therefore this is NOT a counterexample to the main problem or to the
desired frozen-source estimate. It refutes only a conservation-and-dual-
weights argument that omits that source-specific input. The present proof
keeps the source input explicitly in (P14)-(P17) and (S12).

## 9. Parameter order, exact limits, and the stopping point of this probe

The physical order is unchanged: k,d; old B0,W0 and polynomial f; the
selected delta and all initial outer constants; the finite n and all rows;
one positive h and its six physical roots; actual step a; actual new q and
Poisson map on B. Only then are lambda, v and the collar test extension
introduced. They are mathematical tests, not new physical parameters.

The full source transfer constants K_j^Y are finite and uniform in lambda
by direct forward kernels. They need not be small, uniform as delta tends
to zero, uniform in h across designs, or uniform after another physical
update. The ratio (P12) alone cannot pay their multiplier. The grid estimate
(P15) and quotient estimate (P16) carry the current full weights; their
new coefficients were not used to select the frozen n. Their finiteness
is not a strict-fraction estimate.

The sublevel constants belong to the ACTUAL q_B. They pay (P18)-(P19)
after the instance is frozen. All finite Cj prices of the smooth m_lambda
also exist and are source-relative: differentiate d_lambda d_lambda^-1=1
recursively, use d_lambda>=lambda², then the product rule with z and q.
This yields ||m_lambda||Cj<=B_j(lambda)e with finite forward B_j(lambda).
It gives no joint nonlinear affordability certificate, and none is claimed.

Two genuine attempts have therefore reached a precise boundary. The collar
conservation attempt preserves the linear cross current (P6); the direct
dual-source attempt removes the regularization blowup but still requires
the signed actual finite-source comparison (S14) or (S15). The spherical
test prevents upgrading the first attempt by conservation alone. It does
not reject the second source-specific target. No native fact is submitted,
no successor is launched, and no conclusion about the original endpoint
is changed by this author packet.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# R5 result: a uniform observation-dual price, with the actual sign still open

execution_backend: PHAROS. AUTHOR_UNVERIFIED. Frozen ac6 first output.
No native gate, new physical selection, actual update or automatic successor.

The weighted-current test produces a useful quantitative improvement but
does not establish the requested strict residual fraction or favorable
canonical master-X correlation.

The complete physical identity is T_lambda=B_lambda-Q_lambda. Its bulk
current can be tested in a paid outer collar, retaining all inner walls in
the conservation proof. The collar cross current has a linear source term;
shrinking the test collar does not introduce a small factor into that term.
The full quadratic DtN wall term has been retained throughout.

The substantive new estimate is for the ACTUAL observation-dual family.
Writing w_v(x)=<v,Obs P_B,x>, its phase and complete-discrepancy coefficients
chi_v satisfy |chi_v|<=|w_v| for every lambda>0. Therefore the transferred
source kernel A_v(y)=int_Sigma chi_v(x)P_delta,y(x)dS_x has every fixed
source derivative bounded by a forward constant times ||v||, UNIFORMLY
as lambda tends to zero. This avoids the artificial lambda^-1 loss from
estimating the bulk and wall pieces separately. It is a direct full
Cartesian/FF4 estimate, with no inverse-defined observation norm.

At the same positive h the exact finite physical error is

 -Re{int A_v dnu_bg+delta A(v)^T c_n
                           +(A_n(v)+delta A(v))^T(c_h-c_n)}.

Every complex aperture mass, zero-mass spread, coefficient (including the
third), full Gram/load term and background stays in this expression.
Its absolute value is <=E_M(v), explicitly priced in S11. On unit
observation duals it is <=E_*^Y<=L_*^Y Eplus, with L_*^Y independent of lambda.
The existing native qualifications alone pay

 Eplus/e <=min(2eta,1)/[47(1-eta/16)]<=min(32eta,16)/705.

They do not bound L_*^Y by a useful numerical constant. The full signed
finite-grid comparison D_lambda,n is retained; its current dual-kernel
quadrature remainder has the explicit s^4/s^8 estimate P15. The original
passive quotient and the removed row are combined exactly in P14/P17.

The strongest completed tests are

 max(0,||D_lambda,n||Yplus-E_D^Yplus)
   <=||D_lambda||Yplus<=||D_lambda,n||Yplus+E_D^Yplus,

 Pi_lambda in [ e²-(R,D_lambda,n)_R-e E_D(R/e),
               e²-(R,D_lambda,n)_R+e E_D(R/e) ].

The second test needs only the single actual master-X vector R/e. Native
actual-q sublevels additionally give an explicit regularization rate
C_reg e lambda^[2b/(b+2)] for the observed phase/discrepancy limit. This
does not control the Cj prices of the unregularized profile.

The remaining unpaid assertion is that one of these ACTUAL signed tests
passes on the frozen instance. No new constant has been inserted into the
old n, h or e_star thresholds. Finiteness, the scalar optical identity and
pointwise boundary projection contraction do not by themselves settle a
strict inequality in X or Yplus.

An internal spherical-shell countertest strengthens the scope check: it
has zero trace on the entire inner wall, the full shell identity, legitimate
Poisson master-dual weights and a canonical discrepancy/residual ratio
tending to one. Its incident is a different entire two-mode field, not the
original unit plane, and its source is not ac6. Thus it rejects only the
conservation-only inference. It is not an original CB counterexample or an
actual-pair obstruction.

Route worth continuing: uncertain. Another conservation-law-only estimate
is not promising after this exact localization. The concrete remaining
source question is the sign/size of P14 or P17 under the true dual kernel,
especially at v=R/e, together with its actual S11 error. Any new work should
target that quantity rather than assume a pointwise quadratic phase or
repeat a scalar flux argument. No new assignment is launched here.

The original exact distinct-CB/unit-plane/full-FF4 endpoint remains open.

<!-- END RESULT.md -->

<!-- BEGIN COST_SOURCE_LEDGER.md -->

# Complete source, cost and quantifier ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED; constants below are forward
definitions and inequalities within the whole proof, not new native facts.

| Quantity or operation | Complete input retained | Bound and limitation |
|---|---|---|
| Physical state | Native ac6 instance, same delta, finite n, positive h, six roots, D, f and a | No physical selection or update this round |
| Observer | Original full annulus Cartesian H² and complete FF4 H²(S²), X and Yplus | No inward/complex observer or angular average |
| Current shell | Every component of B minus closure(D), every inner wall, actual U_D | div j_D=0; inner flux zero from actual zero trace |
| Observation tests | psi_v=Re<v,iq p_x/(|q|²+lambda²)> for actual p_x | Genuine bounded observation dual; no arbitrary prescribed wall functional |
| Collar extension | Positive width from paid reach, gap and old W0 collar | Test-only choice, no new body or unsupported U_B continuation; answer independent of extension |
| Quadratic wall term | Full Lambda_B and b_z=Im(conjugate(z)Lambda_B z) | C_Q(lambda)e²; C_Q includes full DtN/area/kernel bounds and is not in old e_star |
| Source trace S | g dS, whole background and all three exact physical aperture measures | P7-P9 reconstruct ||S||Cj<=S_j e0 by signed quadrature plus positive source moduli |
| Moving trace z | S minus old W0 evaluated on actual Sigma; exact normal/area charts | ||z||Cj<=Z_j e, using a<=e0/(4v0) and e0/e<=64/47 |
| Dual coefficient | chi_v^T and chi_v^D, full phase plus regularization | Pointwise modulus <=|<v,p_x>| uniformly in lambda; not a contraction claim in X |
| Transferred source kernel | A_v^M(y)=int chi_v^M(x)P_delta,y(x)dS_x | K_j^Y from separated forward kernels, uniform in lambda at every fixed source derivative order |
| Source geometry | Current outer Sigma, old source Gamma separated by the paid gap | K_j^Y can grow with inverse gap; no new delta limit or uniform class claim |
| Aperture masses | Every m_pj, including complex corrections | a_0(v)e_mass per column |
| Aperture spreads | Every sigma_pj and exact kernel difference | a_1(v)d_ap M_TV per column; physical chart factors included |
| Complementary field | Exact nu_bg | C_bg a_0(v)h³ |
| Coefficients | c_h=(A_n-ikGhat_h)^(-1)bhat_h; full three-vector | e_c=2(Delta_b+kDelta_G C_c)/(kg_K), no further t_h factor |
| Gram/load | All cross entries, ordinary far-field normalization and linked value at -d | Actual delta b and delta G occur before their norm bounds Delta_b and Delta_G; no free illumination column |
| Third coefficient | Third component of full inverse applied to delta b+ik delta G c_n, with actual differences delta b=bhat_h-b_n and delta G=Ghat_h-G_n | Retained in A_n(v)^T Delta c and delta A(v)^T Delta c; c_n,3=0 does not set c_h,3=0 |
| Exact finite passive model | Real rho_n, c_n=rho_n(1,i,0), entire H_n | P14 and P17 retain its signed sum; no phase-reality inference |
| Grid/removed row/feedback | Actual shifted grid, deleted row, every perturbation, actual feedback | P15 uses C4 of J_delta g A_v^M; s^4+s^8 price uniform in lambda, not newly paid by original n |
| Passive remainder | Exact quotient at H_n, full numerator and radiation denominator | P16 includes the whole first/second derivative constants; no h-only or delta-refinement limit |
| Physical observed error | Background + mass/spread + coefficient interaction | S11-S12 exact scalar and E_M(v); E_*^Y<=L_*^Y Eplus |
| Already paid fraction | Original Eplus<=s²ell min(eta/32,1/64), e>=47(1-eta/16)s²ell/64 | Eplus/e<=min(32eta,16)/705, before multiplication by the new forward L_*^Y |
| One actual master-X correlation | v=R/e, Y=X | S15 retains signed (R,D_lambda,n) and uses only E_D(R/e), not a uniform wall weight norm |
| Regularization | Actual q_B finite-jet sublevel theorem, native 2c part 3 | S16 rate lambda^[2b/(b+2)] after instance freeze; no assumed transverse outer zero |
| Real profile Cj costs | m_lambda=Re(z conjugate(q))/(|q|²+lambda²) | Finite B_j(lambda)e from reciprocal/product recurrence; may grow as lambda decreases |
| Nonlinear execution | No new profile was executed | No new nonlinear affordability, geometric summability or class renewal claim |
| Diagnostic shell | Two balls, complete actual shell and observation Poisson kernel | Different entire incident field; excluded from original unit-plane/ac6 conclusions |

All relevant input comparisons are at the same h and same six-root state.
No inequality divides an unknown trace error by e to define its own bound.
The only residual divisions are the native positive lower-bound conversion
and the final tests whose values remain unknown. S14/S15 are retained as
quantitative diagnostics, not declared satisfied premises for a new step.

<!-- END COST_SOURCE_LEDGER.md -->

<!-- BEGIN SOURCE_LEDGER.md -->

# Source and reading ledger

execution_backend: PHAROS. Documentary retrieval, mathematical author work
and native verification are distinct. This round made zero fact_submit calls.

TASK.md was read at startup and again after writing S/P. Its explicit bounded
R5 question and no-gate/no-new-actor/no-Goal/no-successor instruction govern.
The supplied AGENTS contract was read in the conversation. The current
PARALLEL24_COMMON.md was read completely. PROBLEM.md was read completely;
OPERATOR.md lines 1-65 and GUIDANCE.md lines 1-46 were recovered in bounded
displays after an initial overlarge GUIDANCE display truncated. Historical
conflicting guidance outside those current headers was not adopted.

The pinned PHAROS_LONG_TERM_TASK.md was read completely in ranges 1-125 and
126-270. SOURCE_INDEX.md lines 1-50 and all READING_LEDGER.json were read at
their documentary scope. INTERFACE.md was read completely. Its historical
unqualified-H headers do not override the fresh native ac6 statement.

RETHLAS_ERROR_IDENTITY_ADVICE.md and its complete direct
RETHLAS_ERROR_IDENTITY_READ_LEDGER.json were read. The direct ledger lists
the historical 427-line attachment and exact R019 proof ranges; that
historical attachment and R019 were not newly opened. No historical result
is used as a mathematical premise. The current shell identity is independently
derived from the actual PDE and native Green convention in P2.

METHOD_RETURNS_SYNTHESIS_1158.md was initially partially displayed; its
current body was then read in bounded ranges 1-69, 70-154 and 155-EOF,
restoring the substantive middle that had truncated. Its complete attached
METHOD_RETURNS_SYNTHESIS_1158_READ_LEDGER.md became available and was read.
No result of that synthesis,
its listed primary papers, its four helper reports or its source-review claims
is used as a predecessor. No reading of those unvisited source bodies is claimed.

Fresh fact_get(with_proof=true) retrieved all six native objects below.
The ten existing S/P captures for the first five were compared exactly to
the fresh native strings, each plus one LF. The sixth complete statement
was saved in this packet and compared after removing one surplus documentary
LF. NATIVE_READBACK.json records all eleven successful comparisons.
Retrieval/binding of a whole proof is not a claim of rereading every line.

| Native fact | Fresh substantive reading this round | Carrying use |
|---|---|---|
| ac6edaca56e3ddfa | Complete S; P 340-430 and 755-825 | Same first output and executed path, full norms, positive residual lower bound, original source/geometry/inverse qualifications and Eplus thresholds |
| affc6ad13adab66d | P 1-236 and 435-570 | Exact real-row model, quadrature cancellation, passive quotient, finite feedback, same-root physical transfer and all mass/spread/background/coefficient moduli; also read from ac6 P8.2 |
| be009316fe50f7a8 | P 171-205; own old full-source P 1-220 revisited as a lead only | Original linked plane-load identity and passive energy identity; exact physical source scope also supplied by ac6/affc |
| edce6d1507222d53 | P 238-322 and 500-552 | Complete own-exterior Green/source representation, outgoing paired and diagonal FF4 flux. The unrelated rotation conclusions are not used |
| 9c6765dbbdd8695f | Complete S; P 169-430 | Complete fixed outgoing inverse, fixed-order boundary regularity, actual shape derivative, full Poisson kernel and transpose reciprocity. No generic transversality theorem is invoked |
| 2c98210dc59fde04 | Complete native statement; proof retrieved but not newly reviewed | Part 3 for actual-q sublevel area and its fixed-field constants only |

Fact_search preceded proof development; targeted GM searches recalled R3,
R4 and the distinct adjoint lane and checked for duplicate weighted-current
work. Broad ranked results were not treated as relevant proof inputs. Raw
global-memory or fact-graph stores were never scanned. Only own local memory
and known local source files were read directly.

Own R4 S was read completely; own R4 P 1-260 and source ledger were read;
own earlier full-source P 1-220 was read for notation and possible leads.
These AUTHOR packets were preserved. Every reused source-bound argument
needed here is rebuilt internally in P3. No R3/R4 statement is a predecessor.

Skills read/applied: query-memory, obtain-immediate-conclusions, direct-proving,
construct-counterexamples. The two actual proof attempts and their common
remaining sign test are recorded in P9. The spherical-shell test is internal,
explicit, and uses a different incident field; no search theorem is imported.
No external mathematics search or mathematical computation was needed.

Source hashes bind the exact local/native and advice files read. Hashing a
file is not reading its proof. No other worker-private memory, credentials,
other project, protected branch or truth-store file was opened or edited.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->

# Whole author self-audit

Status: AUTHOR_UNVERIFIED, not an independent review or native verdict.

The full proof was checked for the following carrying points.

- The material normal gives j_D·nu=J+Im(conjugate(z)Lambda z). Thus
  T=B-Q and the scalar optical sign is negative for integral J.
- A collar-supported test is defined on actual inner-obstacle fluid and
  uses W0 only in its original paid collar. Every actual inner wall remains
  in the divergence proof. No new-outer inward field is assumed.
- Complex phases are not moved through a real-linear map. The scalar source
  expression is a bilinear transpose followed by Re; the vector formula
  explicitly contains both Xi and conjugate(Xi).
- The uniform lambda estimate concerns chi_v and source derivatives of A_v.
  It does not claim uniformly bounded arbitrary weights, K_lambda itself,
  physical profile derivatives or a contraction in the observer norm.
- The true new q_B, new Poisson map and physical areas occur in every test.
  The original grid/source still lies on Gamma_delta and is transferred
  exactly. No small-gap approximation enters the main inequalities.
- Every original positive source modulus enters the comparison, including
  the full background, zero-mass spreads, all Gram/load errors and c_h,3.
- The stronger native h threshold Eplus<=s²ell/64 is retained alongside
  eta/32. The resulting bound is min(32eta,16)/705 before L_*^Y.
- P14/P17 are exact signed finite expressions. The C4 grid bound and the
  passive Taylor bound do not assert those new constants were included
  in the old n/h/e_star choices.
- Native 2c is applied to the actual complete outer field, not an assumed
  transverse q chart. The zero set has area zero; M_0 is an observation
  integral, not a smooth unregularized shape profile.
- S14 uses the original e=||R||X on its right-hand test, even though the
  error is measured in Yplus. S15 uses exactly v=R/e in X.
- The auxiliary two-ball construction solves its radial equations and all
  shell walls explicitly. Its different entire incident excludes it from
  any claim about the original fixed plane or frozen ac6 source.
- No positive coefficient, upper remainder, failure of an upper certificate,
  or diagnostic incident is relabeled as an actual residual floor or a
  two-wall impossibility theorem.

The actual strict comparison is deliberately not checked as true: it is
the open mathematical arrow. Neither a native fact nor an independent
correctness opinion has been created by this audit. Any later consumer must
receive a whole independent read and main's authorized native gate first.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_UNVERIFIED",
  "physical_order_unchanged": [
    {"quantity":"k,d,p", "scope":"preassigned wavenumber/direction, coefficient-one plane"},
    {"quantity":"B0,W0,f", "scope":"original torus, paid collar and once-selected real polynomial"},
    {"quantity":"delta,ell,eta,e_star", "scope":"original ac6 initial selection, never tightened here"},
    {"quantity":"n,s,rows,routes,A_n", "scope":"same finite native grid, removed row, perturbations, feedback and three-column Schur target"},
    {"quantity":"h,roots,D", "scope":"same positive h and all six physical roots, full geometry and complementary inverse"},
    {"quantity":"a,B,Sigma,q,Lambda_B,P_B", "scope":"the already executed first outer path/output and its actual complete forward operators"}
  ],
  "test_choices_after_freeze": [
    {"quantity":"lambda>0", "purpose":"regularized real projection and observed phase test", "physical_change":false},
    {"quantity":"v", "purpose":"genuine observation dual, especially v=R/e in X", "physical_change":false},
    {"quantity":"collar extension", "purpose":"represent same exact weighted current using paid actual fluid", "physical_change":false}
  ],
  "paid_native_inequalities": [
    "e0 >= (1-eta/16)s^2 ell",
    "e >= 47e0/64",
    "a <= e0/(4v0)",
    "Eplus <= s^2 ell min(eta/32,1/64)",
    "complete path gap >15delta/16"
  ],
  "new_forward_constants": [
    {"quantity":"K_j^Y", "definition":"direct separated Poisson kernel integral in S9", "uniform_lambda":true, "smallness_proved":false},
    {"quantity":"L_*^Y", "definition":"S13 source-modulus transfer ratio", "uniform_lambda":true, "old_threshold_contains_it":false},
    {"quantity":"E_M(v)", "definition":"S11 complete physical error for the actual dual kernel", "relative_price":"<=L_*^Y Eplus/e for unit duals"},
    {"quantity":"M_4(v)", "definition":"C4 periodic norm of J_delta g A_v in P15", "uniform_lambda":true, "old_n_selected_for_it":false},
    {"quantity":"C_Q(lambda)", "definition":"P10 full DtN/area/kernel quadratic wall bound", "uniform_lambda":false, "old_e_star_contains_it":false},
    {"quantity":"C_reg,b", "definition":"actual-q sublevel and actual source-relative trace", "purpose":"observed regularization rate only"},
    {"quantity":"B_j(lambda)", "definition":"reciprocal/product derivative cost of m_lambda", "purpose":"finite profile price, not new nonlinear affordability"}
  ],
  "unpaid_tests": [
    "||D_lambda,n||Yplus + E_D^Yplus < e",
    "(R,D_lambda,n)_R + e E_D(R/e) < e^2"
  ],
  "no_uniform_renewal_assertion": true,
  "no_next_step_executed": true
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closureprice",
  "round": 5,
  "status": "AUTHOR_UNVERIFIED",
  "frozen_instance": "ac6edaca56e3ddfa first executed outer output",
  "new_author_advance": "Uniform-in-lambda direct observation-dual source-kernel price for the full signed phase/discrepancy, exact complete-source error scalar and original-X/Yplus brackets",
  "first_unproved_arrow": "A strict useful frozen-instance fraction or favorable actual canonical master-X sign for the signed finite-source model plus its paid full physical error",
  "route_worth_continuing": "uncertain",
  "native_fact_submit_calls": 0,
  "new_facts": [],
  "new_physical_parameter_choices": [],
  "actual_new_updates": 0,
  "new_actors": 0,
  "goal_operations": 0,
  "mathematical_compute_calls": 0,
  "automatic_successor": false,
  "exact_original_endpoint": "open"
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
  AC6["native ac6: frozen first H, current B, e lower bound, source moduli"]
  AFFC["native affc and be009: complete physical source, grid, passive load/Gram"]
  GREEN["native edce: full Green and FF4 flux"]
  SHAPE["native 9c: full inverse, Poisson, shape response"]
  JET["native 2c part 3: actual-q sublevel bound"]
  CURRENT["internal: complete shell current and collar localization"]
  DUAL["internal: actual dual coefficients are uniformly bounded in lambda"]
  SOURCE["internal: exact finite-source signed comparison and full physical price"]
  LIMIT["internal: observed regularization limit with rate"]
  TEST["AUTHOR whole R5: S14 norm bracket and S15 actual-X sign bracket"]
  OPEN["OPEN: useful frozen-instance strict fraction or favorable canonical sign"]
  AC6 --> CURRENT
  GREEN --> CURRENT
  SHAPE --> DUAL
  CURRENT --> DUAL
  AFFC --> SOURCE
  AC6 --> SOURCE
  DUAL --> SOURCE
  JET --> LIMIT
  SOURCE --> LIMIT
  SOURCE --> TEST
  LIMIT --> TEST
  TEST -. "not established" .-> OPEN

<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN NATIVE_READBACK.json -->

{
  "execution_backend": "PHAROS",
  "status": "DOCUMENTARY_BINDING_NOT_VERIFICATION",
  "fact_get_with_proof_calls": 6,
  "readback": [
    {
      "id": "ac6edaca56e3ddfa",
      "kind": "statement",
      "path": "results/post_first_h_source/native/ac6edaca56e3ddfa.S.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 12844
    },
    {
      "id": "ac6edaca56e3ddfa",
      "kind": "proof",
      "path": "results/post_first_h_source/native/ac6edaca56e3ddfa.P.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 47113
    },
    {
      "id": "affc6ad13adab66d",
      "kind": "statement",
      "path": "results/post_first_h_source/native/affc6ad13adab66d.S.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 15355
    },
    {
      "id": "affc6ad13adab66d",
      "kind": "proof",
      "path": "results/post_first_h_source/native/affc6ad13adab66d.P.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 46126
    },
    {
      "id": "be009316fe50f7a8",
      "kind": "statement",
      "path": "results/round3_exact_finite_source/native/be009316fe50f7a8.S.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 7640
    },
    {
      "id": "be009316fe50f7a8",
      "kind": "proof",
      "path": "results/round3_exact_finite_source/native/be009316fe50f7a8.P.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 51545
    },
    {
      "id": "edce6d1507222d53",
      "kind": "statement",
      "path": "results/post_first_h_source/native/edce6d1507222d53.S.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 14212
    },
    {
      "id": "edce6d1507222d53",
      "kind": "proof",
      "path": "results/post_first_h_source/native/edce6d1507222d53.P.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 46063
    },
    {
      "id": "9c6765dbbdd8695f",
      "kind": "statement",
      "path": "results/post_first_h_source/native/9c6765dbbdd8695f.S.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 5278
    },
    {
      "id": "9c6765dbbdd8695f",
      "kind": "proof",
      "path": "results/post_first_h_source/native/9c6765dbbdd8695f.P.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 146436
    },
    {
      "id": "2c98210dc59fde04",
      "kind": "statement",
      "path": "results/round5_weighted_current/native/2c98210dc59fde04.S.md",
      "exact_native_plus_one_LF": true,
      "native_characters": 10374
    }
  ]
}

<!-- END NATIVE_READBACK.json -->
