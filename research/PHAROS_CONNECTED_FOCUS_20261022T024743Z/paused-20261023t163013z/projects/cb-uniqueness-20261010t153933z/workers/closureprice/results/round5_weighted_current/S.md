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
