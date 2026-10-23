# The actual residual covariance and its linked finite-source error

execution_backend: PHAROS. Worker closureprice, bounded continuation R6.
Status: AUTHOR_UNVERIFIED / PARTIAL. No fact_submit is authorized or made.
The requested favorable sign at the frozen first output is NOT settled.
This packet corrects the missing shifted-deletion term in R5's projected
grid price, identifies the remaining same-source covariance, and removes
one linked optical component from its physical-error price exactly.

## Fixed instance and conventions

Fix the preassigned k>0 and d in S² and the coefficient-one incident
p(x)=exp(ik d·x). A legal CB material is a nonempty bounded path-connected
open subset of R³ with compact connected embedded one-sided smooth complete
boundary and connected own exterior. Its actual total field is U_E=p+s_E,
zero on the whole wall, with s_E outgoing. Material normals point into the
own fluid. The complete FF4 convention is
s_E(r omega)=exp(ikr)F_E(omega)/(4pi r)+O(r^-2).

Use exactly the first output supplied by fact_id ac6edaca56e3ddfa. The old
outer torus B0 has major radius 32/k, minor radius 8/k and axis d; W0 is
its actual paid continuation. C_delta is its concentric housing torus of
minor radius 8/k-delta, Gamma=boundary C_delta, g=W0|Gamma, and U_C is the
actual total field of C_delta. E_delta and P_delta,y are its complete
outgoing Dirichlet solver and physical-area Poisson columns. Write
Sigma0=boundary B0 and Y_u(x)=x+u f(x)nu0(x), 0<=u<=a, for the already
executed native outer path. The current material is B=B_a, Sigma=boundary B,
q=partial_nu U_B, with complete outgoing solver E_B. The real polynomial
f, delta, finite even n, s=2pi/n, positive h, routes, rows, feedback,
Schur target A_n, six roots, inner material D, and a are all frozen.
Write q0=partial_nu0 U_B0, V0=Obs_X E_B0(q0 f), v0=||V0||X>0 and
e0=||Obs_X(U_B0-U_D)||X. The positive native leading-source norm ell
and angle eta_angle used below have their definitions in (S15).

The observers are exactly
X=H²({50/k<|x|<52/k};C) direct-sum H²(S²;C) and
Yplus=H²({46/k<|x|<54/k};C) direct-sum H²(S²;C).
Their sphere component is full FF4, with function, covariant gradient
and covariant Hessian norms. Each Cartesian multiindex through order two
occurs once in the volume norm. Inner products are conjugate-linear first;
(u,v)_R means their real part. Set

 O u=Obs_X E_B u, p_x=Obs_X P_B,x,
 tau_y=P_delta,y|Sigma, k_y=Obs_X P_delta,y,
 T eta=int_Gamma tau_y d eta(y), K eta=int_Gamma k_y d eta(y).       (S1)

These last two maps apply to finite complex source measures. All kernels
are evaluated at positive separation. Exterior uniqueness gives O T=K.

For the original real source rows r_p in R³ at y_p in Gamma put
mu_n,j=sum_p r_pj delta_y_p, H_n,j=E_delta mu_n,j, c0=(1,i,0)^T,
G_n=(H_n^infinity)*H_n^infinity and b_n=4pi H_n^infinity(-d).
Here infinity is ordinary far field FF4/(4pi), and matrix adjoints are
Hermitian. The entire native passive factor and comparison field are

 rho=-Im(c0* b_n)/(k||H_n^infinity c0||²), c_n=rho c0,
 U_n=U_C+H_n c_n.                                             (S2)

U_n is an exterior comparison field; it is not declared the total field
of another material. All three columns are retained even though c_n,3=0.
Let F_n be the FF4 of U_n-p, and put kappa=k/(16pi²).

At the actual six roots, let t_h=h³ exp(-mu_ch/h), where mu_ch>0 is the
fixed channel constant, and Hhat_h=w_h/t_h be the three complete physical
lifts. With Ghat_h=(Hhat_h^infinity)*Hhat_h^infinity and
bhat_h=4pi Hhat_h^infinity(-d), set

 c_h=(A_n-ik Ghat_h)^(-1)bhat_h,
 mu_h,j=t_h^-1 Tr_Gamma(w_h,j)dS,
 nu_bg=Tr_Gamma(v_h^bg-U_C)dS,
 delta mu_j=mu_h,j-mu_n,j, delta c=c_h-c_n,
 eta_h=nu_bg+sum_j c_n,j delta mu_j+sum_j delta c_j mu_h,j.       (S3)

The complete field is U_D=v_h^bg+Hhat_h c_h. Thus

 r=K eta_h=Obs_X(U_D-U_n), z_n=-U_n|Sigma,
 z=z_n-T eta_h=-U_D|Sigma, R_n=O z_n,
 R=R_n-r=Obs_X(U_B-U_D), e=||R||X>0.                         (S4)

No small aperture is replaced by a point in (S3). If m_pj is its actual
complex mass, mu_h,j|aperture p=m_pj delta_y_p+sigma_pj, then every
zero-mass spread sigma_pj remains in mu_h,j. The exact coefficient error is

 delta c=(A_n-ik Ghat_h)^(-1)(delta b+ik delta G c_n),
 delta b=bhat_h-b_n, delta G=Ghat_h-G_n.                       (S5)

The native positive moduli give ||r||Yplus<=Eplus and

 Eplus/e <= min(2eta_angle,1)/[47(1-eta_angle/16)]
          <=min(32eta_angle,16)/705.                         (S6)

Here eta_angle is ac6's fixed angle, not the source eta_h. Nothing in
(S6) is reselected in this packet.

## The one actual dual and the source price

For lambda>0 let d_lambda=|q|²+lambda² and define the real-linear maps

 P_lambda u=q Re(u conjugate(q))/d_lambda,
 H_lambda u=O P_lambda u, D_lambda u=O u-H_lambda u,
 m_lambda=Re(z conjugate(q))/d_lambda,
 Pi_lambda=(R,H_lambda z)_R.                                (S7)

The only main observation test here is v=R/e. Its weight is
w_v(x)=<v,p_x>_X. Define

 chi_v^H=(|q|²w_v+conjugate(q)² conjugate(w_v))/(2d_lambda),
 chi_v^D=w_v-chi_v^H,
 A_v^M(y)=int_Sigma chi_v^M(x)tau_y(x)dS_x, M=H,D.           (S8)

Then (v,M_lambda T eta_h)_R=Re int A_v^M d eta_h, and
|chi_v^H|,|chi_v^D|<=|w_v|. Every fixed source derivative of A_v^M
is therefore bounded by a direct forward kernel integral, uniformly in
lambda. This statement concerns source derivatives, not derivatives of
m_lambda on Sigma.

For a smooth complex kernel L on Gamma define L_n,j=sum_p r_pj L(y_p),
delta L_j=int L d(delta mu_j), L_bg=int L d nu_bg, and

 I(L)=L_bg+delta L^T c_n+(L_n+delta L)^T delta c
     =int_Gamma L d eta_h.                                  (S9)

Transposes in (S9) are bilinear. The original linked load, full Gram,
third coefficient and complex masses enter (S5),(S9) without alteration.
Let a_j(L)=sup_Gamma |D^j L|, j=0,1, in the fixed physical source charts.
For the native bounds e_mass, d_ap, M_TV, C_bg, C_c and e_c, define

 eps(L)=sqrt(3)[a_0(L)e_mass+a_1(L)d_ap M_TV],
 E(L)=C_bg a_0(L)h³+eps(L)C_c+(|L_n|_2+eps(L))e_c.         (S10)

Here C_c>=|c_n|, e_c=2(Delta_b+k Delta_G C_c)/(k g_K),
Delta_b>=|delta b|, Delta_G>=||delta G||, G_n>=g_K I, and
Delta_G<=g_K/2. The native mass and total-variation bounds use the same
finite physical design. We have |I(L)|<=E(L). In particular the R5 price
E_D(R/e) is exactly E(A_v^D), reconstructed here from the native source.

## A quadratic identity for THIS physical error

Let F_y be the FF4 of P_delta,y and F_r that of r. Define

 l_n(y)=-i F_y(d)-2kappa <F_n,F_y>_L2(S²).                    (S11)

The finite passive model (S2) itself obeys the exact lossless optical
identity Im F_n(d)=kappa||F_n||L2². This follows from its linked
original-plane load and full radiation Gram; no physical wall is assigned
to its atomic traces. Subtracting its identity from the actual identity
of D proves

                 Re I(l_n)=kappa||F_r||L2².                 (S12)

Thus one SPECIFIC component of the physical error is quadratic. It is
not an assertion that the entire canonical discrepancy is quadratic.
For the actual v=R/e and every real alpha, the signed evaluation is

 Pi_lambda=e²-(R,D_lambda z_n)_R
            +e alpha kappa||F_r||L2²
            +e Re I(A_v^D-alpha l_n).                      (S13)

Consequently, at the unchanged h, the center in (S13) without its last
term has rigorous error radius e E(A_v^D-alpha l_n). If alpha>=0 its
displayed optical term is favorable. With no knowledge of the sign of
alpha or of F_r, one also has the improved absolute physical-error price

 |(v,D_lambda(z-z_n))_R|
 <= inf_(alpha real){E(A_v^D-alpha l_n)+|alpha|kappa Eplus²}
 <= E_D(R/e).                                               (S14)

The infimum is a one-variable forward price, not a physical control or
new seed qualification. Its value need not be strictly smaller. The
rightmost inequality uses alpha=0. The known h pays Eplus²; it does not
pay the remaining linear seminorm E(A_v^D-alpha l_n) relative to e.

## Substitution of the same source into BOTH covariance slots

Here is an explicit finite representation of the signed term left in
(S13). Put H0=E_delta(Re g,Im g,cos(phi)), where phi is the torus azimuth.
Let bar_theta=theta_*+pi, bar_phi=pi, where theta_* is the native phase
point. The torus coordinates are
Y_delta(theta,phi)=((32/k+(8/k-delta)cos(theta))cos(phi),
(32/k+(8/k-delta)cos(theta))sin(phi),(8/k-delta)sin(theta)),
with J_delta(theta)=(8/k-delta)(32/k+(8/k-delta)cos(theta)).
The native leading-source point is y_bar=Y_delta(bar_theta,bar_phi),
J_bar=J_delta(bar_theta). The ACTUAL deleted grid node is
y_del,n=Y_delta(bar_theta-s/2,bar_phi-s/2); these are different points.
Set Ddel=J_bar P_delta,y_bar (Re g(y_bar),Im g(y_bar),cos(bar_phi)) and

 rdel={-Im(c0* b(Ddel))
       -2k Re<H0^infinity c0,Ddel^infinity c0>}
                                      /(k||H0^infinity c0||²),
 Ldel=Ddel c0+rdel E_delta g,
 ell=||Obs_X Ldel||X,
 eta_angle=(Obs_X Ldel,V0)_R/(ell v0), 0<eta_angle<=1,

where b(Ddel)=4pi Ddel^infinity(-d). These are the unchanged native
source and angle, including the passive radiation term. Next put

 Q_n=H_n-H0+s²Ddel,
 (phi_1,phi_2,phi_3,phi_4)
   =(Tr_Sigma E_delta g,Tr_Sigma Ddel c0,
                         Tr_Sigma Q_n c0,W0|Sigma),
 b=(1-rho,rho s²,-rho,-1)^T.                               (S15)

The symbol phi_i here denotes one of four complete smooth traces, not
an angular variable. Q_n includes the actual shifted quadrature, the
difference between y_del,n and y_bar, every surviving row perturbation
and the entire feedback row. Let

 G_ij=(O phi_i,O phi_j)_R,
 C_ij(lambda)=[(O phi_i,H_lambda phi_j)_R
                         +(O phi_j,H_lambda phi_i)_R]/2.  (S16)

Then z_n=sum_i b_i phi_i, R_n=sum_i b_i O phi_i, and

 Pi_n:= (R_n,H_lambda z_n)_R=b^T C(lambda)b,
(R,D_lambda z_n)_R
      =b^T(G-C(lambda))b-(r,D_lambda z_n)_R.                (S17)

For the actual v=R/e and M=D, define the complex periodic integrand
F_v(theta,phi)=J_delta(theta)g(Y_delta(theta,phi))
                                      A_v^D(Y_delta(theta,phi)).
The exact omitted endpoint-shift contribution to
(v,D_lambda Tr_Sigma(Q_n c0))_R is

 J_del(v)=(s³/2) Re int_0^1 (partial_theta+partial_phi)F_v
                   (bar_theta-ts/2,bar_phi-ts/2)dt.        (S17a)

The rest is the actual signed full-grid error, surviving row
perturbations and feedback. In particular, with
M_1(v)=||(partial_theta+partial_phi)F_v||infinity and
M_4(v)=||(1-partial_theta²-partial_phi²)²F_v||infinity,

 |(v,D_lambda Tr(Q_n c0))_R|
 <=(s³/2)M_1(v)+C_Q M_4(v)s^4
                    +a_0(A_v^D)(sqrt(2)+C_zeta)s^8.       (S17b)

C_Q=(4pi²)^(-1)sum_(l in Z², l!=0)|l|^(-4) is finite and C_zeta
is the native bound for the complex feedback amplitude divided by s^8.
Both M_1 and M_4 have lambda-uniform forward bounds by (S8). Their
smallness relative to the paired term is NOT established. R5 P15 omitted
the first term; its s^4+s^8-only estimate is unsupported without a further
actual cancellation. Its exact P14/P17 identities remain valid because
Q_n was defined exactly there. No nonzero sign for (S17a) is asserted.

All these matrices use the current q, current complete Poisson solver,
physical area and the entire master X. They do not use an old-wall
kernel, a far-field-only norm, a deleted coefficient or a limiting grid.

For the full physical error define the SAME-source symmetric kernel

 B_n,lambda(y)=A_Rn^H(y)+<H_lambda z_n,k_y>_X,
 Q_lambda(eta_h)=(r,H_lambda T eta_h)_R.                     (S18)

The subscript Rn in A_Rn means (S8) with the actual comparison residual
R_n, without unit normalization. Expanding both slots, rather than
regarding v as independent of the source, gives exactly

 Pi_lambda=b^T C(lambda)b-Re I(B_n,lambda-alpha l_n)
                 +Q_lambda(eta_h)-alpha kappa||F_r||L2².   (S19)

The linear moment in (S19) has the explicit full Schur formula (S9),(S5).
The quadratic term keeps its sign. A valid ancillary bound is
|Q_lambda(eta_h)|<=Eplus E_H(r/||r||X) when r!=0, with
E_H(v)=E(A_v^H); it is zero when r=0. This uses the same physical error
in both slots. It does not make the linear term quadratic.

There is also a finite exact form with no comparison error: take the
seven fixed traces psi_0=-U_C|Sigma-T nu_bg and, for j=1,2,3,
psi_(2j-1)=-T mu_h,j, psi_(2j)=-i T mu_h,j. With
beta=(1,Re(c_h)_1,Im(c_h)_1,Re(c_h)_2,Im(c_h)_2,
Re(c_h)_3,Im(c_h)_3)^T, the real vector of length seven, form Gphys and
Cphys by (S16) with psi.
Then

        e²=beta^T Gphys beta, Pi_lambda=beta^T Cphys(lambda)beta. (S20)

This is a finite list of exact physical source columns, not an angular
or PDE truncation. No new freely chosen source coefficient is introduced.

## Scope of the result and prices

The source-relative trace estimates and all profile costs are proved
internally in P6: for each fixed integer j>=0,

       ||z||Cj(Sigma)<=Z_j e,
       ||m_lambda||Cj(Sigma)<=B_j(lambda)e.                 (S21)

Z_j is built from positive native moduli, finite quadrature and separated
forward kernels. B_j(lambda) includes every derivative of
(|q|²+lambda²)^(-1), physical chart and normal-area conversion. It can
grow as lambda decreases. Finite ambient extension/inverse costs and
their separate trial-step restrictions are in P6. No update is executed.

The direct positivity attempt ends at the SIGN of (S19), equivalently
(S20), for the frozen actual coefficients. The fact that the observation
Gram and the pointwise projection are positive does not establish the
sign of their symmetric product; P5 records the exact operator identity
and a finite algebraic test of this inference only. No alternative
incident-field or physical counterexample is substituted.

No lambda with a paid Pi_lambda>=c e², c>0, is exhibited here, and no
lambda-family obstruction is established. The useful new cancellation
is (S12)-(S14) for the actual residual-dual physical error. The remaining
unresolved source pairing is b^T C b together with the optical-subtracted
moment I(B_n,lambda-alpha l_n) and the signed Q_lambda in (S19), all at
the old n,h,delta,f. Positivity of ac6's pairing with its transported f
does not give this covariance. This bounded author result does not
establish renewed contraction, a residual floor, an exact pair, or a
completion of the main problem.
