# Frozen compatible discrepancy: an actual source phase Gram test

execution_backend: PHAROS. Worker closureprice, continuation R9.
AUTHOR_UNVERIFIED / PARTIAL. No fact_submit is authorized or made.

This result gives a target-specific ordinary spectral bound and an exact
zero-spectrum test for the literal frozen compatible discrepancy. The
test uses eight complete physical source fields, including the optical
field, and retains all their cross terms. Its value on the frozen instance
is NOT evaluated. Neither vanishing nor a nonzero separating witness is
claimed. This is not a replacement of the ordinary map by the augmented map.

## 1. The unchanged physical objects

Fix the preassigned k>0, d in S² and only p(x)=exp(ik d·x), with coefficient
one. A legal CB material is bounded, nonempty and path connected, with
compact connected embedded one-sided C∞ complete boundary and connected
complete own exterior. For such E, U_E=p+s_E is its actual sound-soft total
field, q_E=partial_nu_E U_E, with the normal from material into fluid.
Outgoing fields use the complete complex FF4 convention
w(r omega)=exp(ikr)F_w(omega)/(4pi r)+O(r^-2).

Freeze exactly the FIRST OUTPUT of fact_id ac6edaca56e3ddfa: inner D=D*,
outer B=B_a, Sigma=partial B. The old torus B0 has radii 32/k and 8/k,
axis d and embedding Y0(theta,phi). The executed path has wall map
Psi_u(Y0)=Y0+u f nu0, 0<=u<=a, with the SAME real finite trigonometric
polynomial f. The gap delta, finite even n, s=2pi/n, positive h, routes,
rows, feedback, real symmetric Schur target A_n and six roots are unchanged.
The housing C=C_delta has wall Gamma, embedding Y_delta=Y0-delta nu0,
and physical area density
J_delta(theta)=(8/k-delta)(32/k+(8/k-delta)cos(theta)).
W0 is the old, paid continuation of U_B0; g=W0|Gamma. W0 is used only
on this existing domain, which includes Sigma. No continuation of the
new U_B into its material is assumed.

The fixed real Hilbert observation spaces are

 X=H²({50/k<|x|<52/k};C) direct-sum H²(S²;C),
 Yplus=H²({46/k<|x|<54/k};C) direct-sum H²(S²;C).

All Cartesian multiindices through order two occur once. Sphere norms
include value, covariant gradient and Hessian with physical area. Inner
products are conjugate-linear first, and (.,.)_R denotes their real part.
Obs includes the complete complex FF4. E_E is the complete outgoing
Dirichlet solver, P_E,y its column per unit PHYSICAL area. Put

 O z=Obs E_B z, q=q_B, p_x=Obs P_B,x,
 Kplus mu=integral_Sigma q(x)p_x dmu(x),
 tau_y=P_C,y|Sigma, T_C eta=integral_Gamma tau_y deta(y),
 K_C eta=Obs E_C eta=O T_C eta.                         (1)

Kplus acts on real finite signed measures. K_C and T_C also act on
complex finite measures using separated smooth kernels. On bounded or
integrable boundary densities, O means its corresponding separated
kernel integral; no H¹ solution with a Dirac trace is asserted.

Retain the original ordinary real map, smoothing, normalization and spectrum:

 H=L²(R³;R³) direct-sum L²(R³;R³),
 S_E u=chi_E exp(-tau_E<D>^(1/gamma))u, gamma>1, tau_E>0,
 A(u_D,u_B)=Obs[E_D(q_D S_Du_D·nu_D)-E_B(q S_Bu_B·nu_B)],
 M>=max(1,||A||), G=(A/M)(A/M)*, P_t=1_[0,t](G), 0<=t<=1. (2)

Each fixed real smooth cutoff equals one on a neighborhood of the complete
corresponding wall and is supported inside |x|<44/k. All adjoints and
spectral projections in (2) are REAL Hilbert operators. In particular
P_t is NOT assumed to commute with multiplication by i.

## 2. Literal source and compatible discrepancy

Let mu_n,j=sum_p r_pj delta_y_p, H_n,j=E_C mu_n,j, c0=(1,i,0)^T,
G_n=(H_n^infinity)*H_n^infinity, b_n=4pi H_n^infinity(-d),
rho=-Im(c0*b_n)/(k||H_n^infinity c0||²), c_n=rho c0.
Here infinity is FF4/(4pi), 3/4<rho<5/4, and the three real row
coordinates are the native ones. At the fixed positive-h roots define

 t_h=h³ exp(-mu_ch/h), Hhat_h=w_h^phys/t_h,
 mu_h,j=t_h^-1 Tr_Gamma(w_h,j^phys)dS,
 Ghat=(Hhat_h^infinity)*Hhat_h^infinity,
 bhat=4pi Hhat_h^infinity(-d), c_h=(A_n-ik Ghat)^-1 bhat,
 nu_bg=Tr_Gamma(v_h^bg-U_C)dS,
 eta_h=nu_bg+sum_j c_n,j(mu_h,j-mu_n,j)
                         +sum_j(c_h-c_n)_j mu_h,j.       (3)

Thus U_D=v_h^bg+Hhat_h c_h and U_D-U_n=E_C eta_h, where
U_n=U_C+H_n c_n. In particular the EXACT coefficient change is

 delta c=(A_n-ik Ghat)^-1[(bhat-b_n)+ik(Ghat-G_n)c_n].     (4)

All three coefficients, the complementary background, aperture complex
masses and zero-mass spreads, and every full radiation Gram entry occur.
No additional factor t_h multiplies this normalized error.

For completeness fix the SAME real measure used in R8, by its original
native leading quantities. Put u_bar=(theta_*+pi,pi), y_bar=Y_delta(u_bar),
f_delta=(Re g,Im g,cos phi), H_delta,0=E_C f_delta,
Ddel=J_delta(u_bar)P_C,y_bar f_delta(u_bar)^T and

 r_delta={-Im[c0*4pi Ddel^infinity(-d)]
  -2k Re<H_delta,0^infinity c0,Ddel^infinity c0>}
                      /(k||H_delta,0^infinity c0||²),
 mu0=-s²delta[J_delta(u_bar)delta_Y0(u_bar)+r_delta dS0],
 v_a(Psi_a y)=f(y)nu0(y)·nu_B(Psi_a y),
 mu=(Psi_a)#mu0-a v_a dS,
 R=Obs(U_B-U_D), e=||R||X>0, Delta=R-Kplus mu.             (5)

The scalar r_delta is real and includes the passive radiation cross term.
Define, using accepted fact_id a29d2dae13ff679c,

 gamma0=k/(16pi²), Pi=gamma0||F_R||L²²,
 ell_D(w)=Im F_w(d)-2gamma0 Re<F_D,F_w>,
 b=2gamma0 Re[q conjugate(T_B*F_R)],
 m_D=||q_D||L²(partial D)²>0, W_D=Obs E_D(iq_D),
 sigma_D=Pi-integral_Sigma b dmu, alpha_D=sigma_D/m_D,
 Z=Delta-alpha_D W_D, tau_D=(E_D(iq_D))|Sigma.             (6)

T_B is the complete boundary-to-FF4 map with physical-area adjoint.
Exactly ell_D(Z)=0. The entire scalar sigma_D is retained, not replaced
by Pi. Native source/path lower bounds give ||mu||TV<=C_mu e and hence
|sigma_D|<=C_sig e², with the forward constants in the cost ledger.
No smallness of C_sig e or affordability is inferred from finiteness.

The complete smooth current-wall trace

 z_star=-U_D|Sigma-alpha_D tau_D
       =-U_C|Sigma-T_C nu_bg-sum_j c_h,j T_C mu_h,j
                                                -alpha_D tau_D           (7)

satisfies Z=O z_star-Kplus mu exactly. This is an identity at the
already moved B. The zero trace of U_B, not the old trace of W0, is used.

## 3. Target-specific ordinary spectral bound without (Gev)

Physical H^m norms below are the square root of the sum of the integrals
of squared covariant derivatives through m; C^j is the sum of their
suprema through j, using the fixed physical metric.
For any lambda>0 let d_lambda=|q|²+lambda² and define REAL-linear maps
on complex boundary values by

 f_lambda(z)=Re(z conjugate(q))/d_lambda,
 D_lambda z=z-q f_lambda(z), h_lambda=D_lambda z_star.     (8)

No division by a zero of q occurs. At q=0, D_lambda z=z. D_lambda
has real pointwise eigenvalues 1 and lambda²/d_lambda, so it is a
contraction in the complex modulus.

There are fixed forward constants C_ext,C_err,C_mol,C_k and epsilon0>0,
defined in P from complete kernels, finite collars and physical charts,
such that, with the original tau_B,gamma,M,

 omega4(t)=inf_L>=1[C_err L^-3
             +M C_ext sqrt(t) exp(tau_B<L>^(1/gamma))],
 Xi(t)=inf_0<epsilon<=epsilon0
                [C_k epsilon+C_mol epsilon^-5 omega4(t)],              (9)

one has for EVERY real H⁴ profile f and real finite signed measure nu,

 ||P_t O(qf)||X<=omega4(t)||f||H4(Sigma),
 ||P_t Kplus nu||X<=||nu||TV Xi(t).                       (10)

Set omega4(0)=Xi(0)=0. For small positive t,
omega4(t)<=C log(1/t)^(-3gamma) and
Xi(t)<=C log(1/t)^(-gamma/2). These are finite-Sobolev approximation
bounds for the FIXED ordinary smoothing. They use no analytic/Gevrey
occupancy assertion and no inner augmented phase control.

The requested actual target satisfies the two-sided estimate

 | ||P_t Z||X-||P_t O h_lambda||X |
 <= E_lambda(t):=omega4(t)||f_lambda(z_star)||H4
                                      +||mu||TV Xi(t).    (11)

Every term on the right is a forward quantity of this frozen source.
For 0<lambda<=1 and each fixed integer j>=0,

 ||f_lambda(z_star)||Cj
 <=C_j (1+||q||Cj)^(2j+1)||z_star||Cj lambda^(-2j-2),
 ||f_lambda(z_star)||H4
 <=C_4 area(Sigma)^(1/2)(1+||q||C4)^9
                                      ||z_star||C4 lambda^-10.         (12)

All chart conversion factors are included in C_j. Finite costs of
the actual ordinary approximants realizing (10) appear in P and the
cost ledger. Neither (11) nor (12) certifies a useful physical step.

## 4. Eight actual fields, not a uniform phase norm

Define the following EIGHT complete smooth traces on the current Sigma:

 psi_0=-U_C|Sigma-T_C nu_bg,
 psi_(2j-1)=-T_C mu_h,j, psi_(2j)=-i T_C mu_h,j, j=1,2,3,
 psi_7=-tau_D,
 beta=(1,Re(c_h)_1,Im(c_h)_1,Re(c_h)_2,Im(c_h)_2,
                          Re(c_h)_3,Im(c_h)_3,alpha_D)^T. (13)

Here (c_h)_j is the j-th complex entry of c_h; beta has eight real
entries. Let

 chi_i^lambda=O(D_lambda psi_i),
 C_t^lambda[i,j]=(P_t chi_i^lambda,P_t chi_j^lambda)_R.    (14)

These matrices are positive semidefinite because they are actual
complete-field Gram matrices. They are not independent model data,
nor angular/PDE truncations. The coefficients beta are the original
Schur solution and the exact optical debit, not optimization variables.

For all t and lambda,

 ||P_t O h_lambda||X²=beta^T C_t^lambda beta,
 | ||P_t Z||X-sqrt(beta^T C_t^lambda beta) |<=E_lambda(t).  (15)

For each fixed lambda, C_t^lambda decreases in positive-semidefinite
order as t decreases, and converges in matrix norm to C_0^lambda.
In fact C_0^lambda is INDEPENDENT OF lambda>0; write it C_0. Then

 P0 Z=sum_i beta_i P0 chi_i^lambda,
 ||P0 Z||X²=beta^T C_0 beta,
 lim_(t downarrow0)||P_t Z||X=0
       if and only if beta belongs to ker C_0.            (16)

Equivalently Z belongs to closure_X Ran A exactly when this SAME
physical coefficient vector is killed by this SAME physical matrix.
Thus a uniform phase-operator norm need not vanish: only the quadratic
form in (16) matters for this target. We have NOT established its
vanishing, nor any positive lower bound for it.

If one eliminates regularization, D_lambda z converges in L¹ to

 D_0 z=i q Im(z conjugate(q))/|q|²  where q!=0,
 D_0 z=z                              where q=0.           (17)

For r>0,

 ||O(D_lambda-D_0)z||X
 <=K_B,0[ integral_(0<|q|<=r)|z|dS
                         +(lambda/r)²||z||L1].           (18)

This tends to zero by first decreasing lambda and then r. No assumption
that the q-zero set has zero area is needed. In particular (16) can
equally be evaluated with the actual measurable phase trace D_0 z_star.
The matrix version avoids paying singular derivatives at those zeros.

## 5. The exact source test and the optical scalar it retains

For v=P_t v, ||v||X=1, put w_v(x)=<v,p_x>_X and

 kappa_v,lambda(x)=[(|q|²+2lambda²)w_v
                                  -conjugate(q)² conjugate(w_v)]/(2d_lambda),
 L_v,lambda(y)=integral_Sigma kappa_v,lambda(x)tau_y(x)dS_x.             (19)

Then |kappa_v,lambda|<=|w_v|. Every fixed SOURCE derivative of
L_v,lambda has a finite complete-kernel bound independent of lambda
and t. No analogous lambda-independent profile derivative is asserted.

Let the actual raw shifted nodes be y_p=Y_delta(u_p), w_p=s²J_delta(u_p).
The deleted node is u_del=u_bar-(s/2,s/2), not u_bar. On surviving nodes
r_p=w_p(Re g_p,Im g_p,cos phi_p)+epsilon_p; the actual feedback's first
two coordinates at y_* are Re zeta, Im zeta. Put

 theta_n=dS_Gamma-rho sum_surv w_p delta_y_p,
 eps_n=sum_surv(epsilon_p1+i epsilon_p2)delta_y_p+zeta delta_y_*.

For a smooth complex kernel L on Gamma write

 L_n,j=sum_p r_pj L(y_p),
 delta L_j=integral_Gamma L d(mu_h,j-mu_n,j),
 I(L)=integral L dnu_bg+delta L^T c_n+(L_n+delta L)^T delta c.           (20)

All transposes in (20) are bilinear. Let F_n be the FF4 of U_n-p,
F_y that of P_C,y, F_r that of E_C eta_h and define

 l_n(y)=-i F_y(d)-2gamma0<F_n,F_y>,
 Q_phys=gamma0||F_r||L²².                                 (21)

Full original-plane reciprocity and the linked passive Gram give
Re I(l_n)=Q_phys EXACTLY. Define the signed source scalar

 C_v,lambda=Re integral_Gamma L_v,lambda g dtheta_n
     -rho Re integral_Gamma L_v,lambda deps_n
     -Re integral_Sigma kappa_v,lambda W0 dS
     -alpha_D Re integral_Sigma kappa_v,lambda tau_D dS.    (22)

For EVERY real xi the exact target phase pairing is

 (v,O h_lambda)_R=C_v,lambda-xi Q_phys
                                  -Re I(L_v,lambda-xi l_n).           (23)

The term xi Q_phys is NOT discarded. Nor is the alpha_D optical field
in (22). Native mass/spread bounds supply the explicit source seminorm

 eps(L)=sqrt(3)[a0(L)e_mass+a1(L)d_ap M_TV],
 E_nat(L)=C_bg a0(L)h³+eps(L)C_c+(|L_n|2+eps(L))e_c,nat,
 a_j(L)=sup_Gamma |D_source^j L|, j=0,1,
 e_c,nat=2(Delta_b,nat+k Delta_G,nat C_c)/(k g_K).          (24)

Here the native actual Delta_b,nat,Delta_G,nat, their paid Gram threshold
and native e_c,nat keep their original meanings. Larger load/Gram
envelopes are not substituted into old qualified inequalities. Thus

 sqrt(beta^T C_t^lambda beta)
 <=sup_(v=P_tv,||v||=1) inf_(xi real)
       [|C_v,lambda-xi Q_phys|+E_nat(L_v,lambda-xi l_n)].  (25)

An empty unit sphere gives zero. The bound in (25) may be large and is
not a lower obstruction. It is an actual-source certificate retaining
all original linked coefficients and every signed cross term.

The shifted deletion in (22) contributes, for
F_v(u)=J_delta(u)g(Y_delta(u))L_v,lambda(Y_delta(u)), exactly

 rho s² Re F_v(u_del)
 =rho s² Re F_v(u_bar)
  -(rho s³/2) Re integral_0^1 (partial_theta+partial_phi)F_v
                                (u_bar-t(s/2,s/2))dt.     (26)

The last term is retained at its s³ scale. The spent geometry is exactly
the W0|Sigma term in (22), equivalently the full executed outer path in
the observation identity R=R0-integral_0^a V_u du.

## 6. What has, and has not, been determined

For the raw discrepancy the VECTOR identity remains

 P_t Delta=P_t Z+alpha_D P_t W_D.                         (27)

At t=0 its squared norm is

 ||P0 Delta||²=beta^T C_0 beta
      +2alpha_D(P0 Z,P0 W_D)_R+alpha_D²||P0 W_D||².        (28)

The signed cross term in (28) prevents interpreting the scalar debit as
an automatic floor. Conversely compatibility projection is not proved
to preserve ordinary reachability: if P0 R=0, then P0 Z=-alpha_D P0 W_D,
since P0 Kplus mu=0. This is an exact conditional diagnostic for this
source, not an assertion that its antecedent or nonzero conclusion holds.

Equations (11), (15), and (23)-(26) are the new TARGET-SPECIFIC bound.
Equation (16) is its exact vanishing test. They do not imply that
beta^T C_0 beta=0, or exhibit a physical annihilator with a nonzero
pairing. The literal source-TV obstruction from R8 supplies neither:
the complete observation kernel and both real wall slots remain between
that source and P0. No new ordinary profile implementing the balanced
phase at useful cost, no physical renewal, and no exact CB pair is obtained.
