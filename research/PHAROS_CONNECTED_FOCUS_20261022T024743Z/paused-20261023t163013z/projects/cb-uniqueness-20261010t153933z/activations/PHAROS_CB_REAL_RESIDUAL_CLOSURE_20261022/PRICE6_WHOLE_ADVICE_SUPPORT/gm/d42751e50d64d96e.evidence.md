# Complete closureprice R6 actual-source covariance packet

execution_backend: PHAROS. AUTHOR_UNVERIFIED / PARTIAL.
No actual positive canonical sign or physical obstruction established.
Corrects R5 projected shifted-deletion estimate; old packets preserved.
No gate, new seed, actors, private memory, computation, Goal operation or successor.

<!-- BEGIN S.md -->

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

<!-- END S.md -->

<!-- BEGIN P.md -->

# Proof and signed-source diagnosis

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
This whole argument is internal to the current packet. Its accepted
inputs, at the scopes used below, are fact_id ac6edaca56e3ddfa,
affc6ad13adab66d, be009316fe50f7a8, 9c6765dbbdd8695f and
edce6d1507222d53. The R3/R4/R5 author packets are leads, not premises.
No external theorem is newly imported and no mathematical computation
is used. In this proof eta_h is always the physical error measure and
eta_angle is the fixed angle in native ac6.

## 1. Complete physical source and its exact coefficient dependence

The native same-root identities are

 Z_h=t_h² A_n-ik G_h, G_h=F_h*F_h,
 b_h=4pi F_h(-d), Z_h alpha_h=b_h,
 U_D=v_h^bg+w_h alpha_h.

Divide the field columns by t_h and put c_h=t_h alpha_h. This gives
(S3). Normalizing the coefficient equation divides b_h by t_h and G_h
by t_h²; it does not grant another t_h in the normalized error.
All three lift moments and the full complementary field occur in this
identity. Native be009 and affc cancel their volume forcings only in
the complete sum. Outside C_delta each lift is homogeneous and outgoing
with its actual aperture trace. The complete Poisson representation
therefore gives

 U_D=U_C+E_delta(nu_bg+sum_j c_h,j mu_h,j).

The comparison field is U_C+E_delta(sum_j c_n,j mu_n,j). Their difference
is exactly E_delta eta_h, with eta_h as in (S3). The observation annuli
and the whole current outer wall are outside C_delta: native ac6 keeps
the full path in the paid collar with gap greater than 15delta/16.
Thus restriction to Sigma and observation give (S4). In particular O T=K
follows by the complete exterior uniqueness for B. An outgoing column
with boundary trace tau_y has the same whole exterior field as P_delta,y.
No continuation of U_B into an unpaid part of its material is used.

The comparison coefficient satisfies (A_n-ikG_n)c_n=b_n, by the native
real symmetric target construction. Subtract this equation from the
actual one without discarding the off-diagonal Gram entries:

 (A_n-ikGhat_h)(c_h-c_n)=delta b+ik delta G c_n.          (P1)

This proves (S5). Since A_n is Hermitian and Ghat_h>=g_K I/2,
the imaginary part of v*(A_n-ikGhat_h)v has absolute value at least
k g_K |v|²/2. Cauchy-Schwarz gives the inverse norm bound 2/(k g_K),
and hence |delta c|<=e_c. Its third component is generally present.

For each aperture A_p,h, let m_pj=mu_h,j(A_p,h). At positive separation,

 int L d(mu_h,j|A_p,h)
 =m_pj L(y_p)+int_Ap,h [L(y)-L(y_p)]d mu_h,j(y).         (P2)

The first difference from r_pj L(y_p) costs a_0(L)e_mass after summing
over p. The second costs a_1(L)d_ap M_TV, using the fixed physical chart
comparison constants from the native source bounds. The sum over the
three columns gives |delta L|_2<=eps(L). Background costs
|L_bg|<=C_bg a_0(L)h³. Expanding c_h=c_n+delta c before taking absolute
values proves the bilinear transpose formula (S9), then (S10).
The procedure keeps every complex mass, zero-mass spread and background
term. It also shows that E is a finite, continuous, homogeneous seminorm
on smooth kernels with their C1 norm; in particular it is convex.

Applying this calculation to the complete Yplus Poisson columns and
their first source derivatives is exactly the native bound

 e_H^+=sqrt(3)(K_0^+e_mass+K_1^+d_ap M_TV),
 Eplus=C_bg K_0^+h³+e_H^+ C_c+(H_K+e_H^+)e_c.            (P3)

Here H_K bounds the full finite three-column observation map on the
original compact source box. Thus ||r||Yplus<=Eplus. The existing native
thresholds, before any present kernel is introduced, say

 Eplus<=s² ell min(eta_angle/32,1/64),
 e0>=(1-eta_angle/16)s²ell, e>=47e0/64.                 (P4)

Dividing these positive inequalities proves (S6). This is an original
paid inequality. No new multiplier has been inserted into its h test.

## 2. Evaluation under the actual dual, without a free wall functional

For a complex trace u, write its pointwise real and imaginary parts as
a vector in R². Multiplication by P_lambda is the real symmetric matrix
q_vec q_vec^T/d_lambda. It has eigenvalues |q|²/d_lambda and zero, with
the zero matrix at q=0. Consequently both P_lambda and I-P_lambda have
real Euclidean operator norm at most one.

The Poisson formula gives (v,O u)_R=Re int w_v u, with w_v=<v,p_x>.
Expanding

 q Re(u conjugate(q))/d_lambda
        =(|q|²u+q² conjugate(u))/(2d_lambda)

and moving the conjugation in the second real part proves exactly
(S8). The transpose of the real contraction just described gives
|chi_v^H|,|chi_v^D|<=|w_v|; this includes q=0.
Finite complex measures and the compact separated kernels justify
Fubini, so

 (v,M_lambda T eta_h)_R=Re I(A_v^M), M=H,D.              (P5)

The physical price of this expression is E(A_v^M), not a wall Sobolev
norm assigned to an arbitrary weight. In particular v=R/e belongs to
the original X and has norm one since e>0 is native. It is the actual
source-generated residual, not a replacement vector.

For each fixed source derivative order j, differentiate tau_y only:

 D_y^j A_v^M(y)=int_Sigma chi_v^M(x)D_y^j tau_y(x)dS_x.

An explicit forward constant is

 K_j^X=sup_y int_Sigma ||p_x||X |D_y^j tau_y(x)|dS_x,   (P6)

enlarged by the finitely many fixed source-chart comparison factors.
It is finite by the complete exterior kernel and the separation of
Sigma from Gamma. It is independent of lambda. Thus
a_j(A_v^M)<=K_j^X ||v||X. No derivative of chi_v in x has been estimated
in (P6). The distinction matters near a zero of q.

The exact sign of the physical contribution is already determined:
z-z_n=-T eta_h, so

 Pi_lambda=e²-(R,D_lambda z_n)_R+e Re I(A_(R/e)^D).      (P7)

This identity contains no error bound yet. It will be combined with a
constraint on this same eta_h, not with a generic conserved-current
estimate for a different field or weight.

## 3. Linked passivity removes one specific source-error moment

We first derive the lossless identity for the finite comparison model;
it does not follow merely by calling the model passive. Native edce's
complete own-exterior Green identity, applied to C_delta and an outgoing
field V=E_delta u, is, in the present FF4 convention,

 int_Gamma u conjugate(q_C)dS
 =F_V(d)-2i kappa <F_C,F_V>_L2, q_C=partial_nu U_C.     (P8)

Native be009's original bilinear reciprocity gives

 4pi V^infinity(-d)=int_Gamma u q_C dS.                 (P9)

Both identities hold for smooth complex traces. They also hold for a
finite complex atomic source: approximate each point measure by real
smooth physical-area mollifiers. The left sides of (P8),(P9) converge
by smoothness of q_C. All full far-field functions and their fixed
angular derivatives converge by smoothness of the separated kernel.
Thus the two displayed identities pass to the limit. This passage
never forms a product of two singular boundary traces or a quadratic
DtN energy of a Dirac measure.

Let V_n=H_n c0 and let gamma_n=sum_j c0,j mu_n,j be its complex source
measure. The mu_n,j are REAL measures. Consequently (P9) says

 int_Gamma conjugate(gamma_n) q_C=c0* b_n.

Taking the imaginary part of the conjugate of this formula and using
(P8), we obtain

 L_C(V_n):=Im F_Vn(d)-2kappa Re<F_C,F_Vn>
                  =-Im(c0* b_n).                         (P10)

By the full scalar quotient in (S2),

 rho L_C(V_n)=kappa rho²||F_Vn||L2².                     (P11)

Here k||V_n^infinity||²=kappa||F_Vn||²; the factor 4pi is retained.
U_C is an actual sound-soft field, so

 Im F_C(d)=kappa||F_C||L2².                              (P12)

One way to obtain (P12) directly from (P8) is to take V=s_C, whose
boundary value is -p. The representation of the actual scattering
field gives F_C(d)=-int conjugate(p) q_C. Thus the left side of (P8)
is conjugate(F_C(d)); rearranging (P8) gives (P12).

Since F_n=F_C+rho F_Vn and rho is REAL, (P10)-(P12) prove

 Im F_n(d)-kappa||F_n||L2²
   =rho L_C(V_n)-kappa rho²||F_Vn||L2²=0.                (P13)

This uses the finite model's exact full linked load and Gram. An
independently selected complex coefficient, an omitted feedback row,
or replacing rho by one would not justify (P11). The third column
remains in the native Schur equation even though c0 has third entry
zero. No claim that U_n satisfies a sound-soft boundary on Gamma is
needed or made.

The actual inner material D satisfies the same identity with F_D;
all its walls and fluid are included in its native exterior problem.
We have F_D=F_n+F_r exactly. Subtract (P13) from the actual identity:

 Im F_r(d)-2kappa Re<F_n,F_r>
                         =kappa||F_r||L2².                (P14)

As F_r=int F_y d eta_h, the left side is Re I(l_n), with l_n in (S11).
This proves (S12). The sign on the right is nonnegative and the base
field is the finite comparison field U_n. It is not U_B and not U_C.

For real alpha, split A_v^D=(A_v^D-alpha l_n)+alpha l_n in (P7).
Equations (S13) and its signed error radius follow from (P14),(S10).
Also

 |Re I(A_v^D)|
 <=E(A_v^D-alpha l_n)+|alpha|kappa||F_r||L2²
 <=E(A_v^D-alpha l_n)+|alpha|kappa Eplus².               (P15)

The last inequality uses the FULL FF4 component of the paid Yplus
norm, whose H² sphere norm dominates its L² sphere norm. Infimizing
over real alpha proves (S14). With Eplus>0 the objective in (P15)
is continuous and tends to infinity at least like
|alpha|kappa Eplus²; hence a minimizer exists. If a zero upper bound
Eplus were supplied, r=0 and the physical error is already zero.
There is no need to choose a nonzero alpha or divide by an unproved
optical divisor. The bound with alpha=0 is always available.

This is the exact improvement over a generic optical scalar: (P14)
constrains the SAME physical error measure occurring in E_D(R/e), and
(P15) subtracts its actual source kernel before taking absolute source
prices. It does not assert that the remaining kernel is small. No
bound for the original residual is improved by discarding that kernel.

## 4. Full finite-source covariance and all physical cross terms

Write H0=E_delta(Re g,Im g,cos(phi)). The equality H0 c0=E_delta g
is exact. There is a necessary correction to the prior R5 grid price.
Native affc uses theta_i=theta_*+(i+1/2)s, phi_j=(j+1/2)s and deletes
p0=(n/2-1,n/2-1). Thus its deleted raw node is

 (theta_del,phi_del)=(bar_theta-s/2,bar_phi-s/2),
 (bar_theta,bar_phi)=(theta_*+pi,pi).                      (P16a)

The leading source Ddel in ac6 is evaluated at the SECOND pair. Put
D_raw,n=J_delta(theta_del)P_delta,y_del,n
                 (Re g(y_del,n),Im g(y_del,n),cos(phi_del))^T.
Let H_raw be the complete shifted raw grid, let epsilon_p=r_p-v_p
be its real perturbations before deletion, and let H_fb be the final
horizontal feedback column at y_* with amplitude zeta. Then exactly

 Q_n=(H_raw-H0)+s²(Ddel-D_raw,n)
                 +sum_(p!=p0)P_delta,y_p epsilon_p^T+H_fb. (P16b)

The deleted perturbation has canceled from the surviving sum. This
formula includes the shifted deletion before any estimate. Native
affc P4.1-P4.3 explicitly has D_s=Ddel+O(s) and its resulting O(s³)
remainder; it does not replace the raw deleted row by s²Ddel exactly.

For any fixed v in X, and M=H or D, substitute the source kernel
A_v^M into (P16b). With F_v=J_delta g A_v^M o Y_delta the scalar
identity is

 (v,M_lambda Tr(Q_n c0))_R
 =Re{ s² sum_(all grid nodes) F_v(theta_i,phi_j)
                            -int_T² F_v(theta,phi)dtheta dphi
       +s²[F_v(bar_theta,bar_phi)-F_v(theta_del,phi_del)]
       +sum_(p!=p0)(epsilon_(p,1)+i epsilon_(p,2)) A_v^M(y_p)
       +zeta A_v^M(y_*) }.                                (P16c)

The exact fundamental-theorem-of-calculus identity on the short coordinate
segment is

 s²(F_v(bar_theta,bar_phi)-F_v(theta_del,phi_del))
  =(s³/2)int_0^1(partial_theta+partial_phi)F_v
                     (bar_theta-ts/2,bar_phi-ts/2)dt.      (P16d)

The full grid term is bounded by C_Q M_4(v)s^4 by the Fourier argument
given in P6. The surviving perturbation sum is <=sqrt(2)a_0(A_v^M)s^8,
and the feedback term is <=C_zeta a_0(A_v^M)s^8. This proves S17a-S17b
for the stipulated actual test v=R/e and M=D. Source derivatives through
four in P6 give lambda-uniform bounds for both M_1 and M_4.

This corrects the justification of R5 P15 and the s^4+s^8-only bound
for ||Q_n|| used after its P16. A valid bound at that point includes
the new s³ source-derivative term. The R5 exact algebra remains exact;
its pointwise chi bound and physical h-error price do not involve the
omitted grid estimate and are unaffected. No sign or nonvanishing of
P16d at the actual dual has been proved, so this is an omitted term,
not a demonstrated negative contribution or a refutation of an actual
signed inequality.

With this entire Q_n, and because rho is real,

 z_n=(1-rho)Tr E_delta g+rho s² Tr Ddel c0
                                  -rho Tr Q_n c0-W0|Sigma. (P16)

This is (S15). Every phi_i is smooth on Sigma by separation. Expanding
the real bilinear pairings of their complete observations proves
(S16)-(S17). In particular, if v=R/e, its weights also expand from
these SAME sources:

 w_v(x)=e^-1[sum_i b_i <O phi_i,p_x>-<r,p_x>].           (P17)

Because the b_i and e are real, the real-linear maps in (S8) obey the
same expansion. Thus no free v remains after the source is substituted.
Neither positive semidefiniteness of G nor the original one-dimensional
angle with f has evaluated the separate entries C_ij(lambda).

For a more direct evaluation, expand the full pairing using (S4):

 Pi_lambda=(R_n-r,H_lambda(z_n-T eta_h))_R
 =Pi_n-(R_n,H_lambda T eta_h)_R
       -(r,H_lambda z_n)_R+(r,H_lambda T eta_h)_R.       (P18)

The first cross term is Re I(A_Rn^H). The second equals
Re I(y -> <H_lambda z_n,k_y>), because the real pairing is symmetric.
Their SUM is Re I(B_n,lambda); neither term is deleted or assumed equal
to the other. Applying (P14) to this sum gives (S19).

Its complete linear source moment, for L=B_n,lambda-alpha l_n, is

 I(L)=int L d nu_bg+delta L^T c_n
 +(L_n+delta L)^T(A_n-ikGhat_h)^(-1)
                                  (delta b+ik delta G c_n). (P19)

This explicitly retains every mass, spread, all Gram cross entries,
original load correlation, background and the third coefficient.
In particular the last term is not replaced by an independent scalar
coefficient error. The quadratic term in (P18) remains the exact signed
Q_lambda(eta_h). If r!=0, apply (P5),(S10) with r/||r||X to get

 |Q_lambda(eta_h)|<=||r||X E(A_(r/||r||X)^H)
                        <=Eplus E(A_(r/||r||X)^H).      (P20)

This is an auxiliary bound for the second-order error only. The main
test is still (P7) at v=R/e and its improved physical error (P15).

As a check that every physical coefficient has actually been included,
write z using the seven real traces in (S20). Since each c_h,j has real
and imaginary parts and the fixed background has coefficient one,
z=sum_(j=0)^6 beta_j psi_j. Expanding both slots proves (S20) without
error. This representation involves all three complete lift functions,
not three selected observation modes. The sphere integration is over
all of S² and the Cartesian derivatives of the full fields are kept.

The two direct attempts have therefore made distinct progress. Substituting
both source slots resolves the dependence of the dual on the physical
error, producing (P18)-(P19). Substituting the linked load/Gram equation
removes exactly the l_n component via (P14). What neither attempt yet
does is estimate the SIGN of the remaining covariance at its actual
coefficient vector b or beta.

## 5. Positivity audit, with no substituted physical counterexample

This section tests only the inference that same-source Gram positivity
makes the canonical pairing positive. It does not test or refute the
original CB estimate by changing its physical data.

Regard L²(Sigma;C) as a real Hilbert space with inner product
Re int conjugate(u)v. The separated kernel makes O a bounded map to X.
Let K_B=O*O, using its REAL Hilbert adjoint. This operator is self-adjoint
and positive. P_lambda is the pointwise positive contraction of P2.
Its bounded self-adjoint positive square root S_lambda is defined at
q!=0 by sqrt(|q|²/d_lambda) times the real orthogonal projection onto
the line spanned by q, and by zero at q=0. No differentiability of this
square root is needed. Direct multiplication gives S_lambda²=P_lambda.

The canonical pairing is the symmetric product

 Pi_lambda=(z,(K_B P_lambda+P_lambda K_B)z/2)_L2,R.

Expanding the double commutator [S,[S,K]]=S²K-2SKS+KS² proves

 Pi_lambda=||O S_lambda z||X²
        +(z,[S_lambda,[S_lambda,K_B]]z)_L2,R/2.         (P21)

All operators in (P21) are the actual current ones. Thus the actual
seven-column covariance (S20) has a positive contribution plus a signed
commutator contribution; positivity of its factors does not by itself
evaluate their sum.

For an elementary algebraic check, take the real matrices
K=[[1,2],[2,5]], P=diag(1,0) and z=(1,-1)^T. The form
x^T K x=(x_1+2x_2)²+x_2² is strictly positive for x!=0;
P is an orthogonal projection. Nevertheless

 z^T K P z=1-2=-1, and z^T K z=2.

This explicitly invalidates the proposed positive-matrix inference.
It supplies no ac6 source, no linked plane load and no physical CB
pair; it is not evidence that the actual (S20) is negative. No different
incident field, scalar optical diagnostic or numerical trend is offered
as an actual signed obstruction. The source-specific possibility that
ac6 controls its own commutator remains open.

The linked relation (P14) supplies one real equality for eta_h. In the
actual formulas it identifies Re I(l_n), and nothing in the derivation
identifies B_n,lambda or A_(R/e)^D with a real multiple of l_n. To use
this cancellation further one must estimate their REMAINING actual
source moments. This is a location of the missing estimate, not a proof
that no further physical relation could exist.

## 6. Physical Cj prices and their unchanged parameter order

We reconstruct the source-relative trace price, rather than citing the
unverified R5 bound. Let K_delta={dist(x,Sigma0)<=delta/4}, which lies
outside C_delta and in the paid continuation collar. For each fixed j,
define finite forward constants k_j,0 and k_j,1 bounding respectively
||P_delta,y||Cj(K_delta) and its first physical source derivative.
The complete Poisson identity from native 9c is

 P_delta,y(x)=partial_nu_y Phi_k(x-y)
        -Lambda_C[Phi_k(x-.)|Gamma](y),
 Phi_k(t)=exp(ik|t|)/(4pi|t|).                           (P22)

Its fixed complete inverse and boundary regularity applied to the
separated loads give these constants and any higher fixed source
derivatives. This is a full exterior estimate, without a shell inverse
or a nonresonance assumption.

Use torus angles theta,phi on Gamma and its physical area density
J_delta(theta). The three-column Cj(K_delta)-valued periodic integrand
J_delta P_delta,Ydelta(Re g,Im g,cos(phi)) has four source derivatives.
For Fourier frequency l in Z², applying
(1-partial_theta²-partial_phi²)² under the integral bounds its Fourier
coefficient by M_j,4(1+|l|²)^(-2). The sequence is summable; its
absolutely convergent Fourier sum equals the integrand, as seen by
convolution with the product Fejer approximate identities. The actual
shifted n by n rule retains only l=nq, q in Z². Summing q!=0 gives
an error <=C_Q M_j,4 s^4. The shifts only insert unit-modulus factors.

The one removed row costs <=k_j,0 V_*s². The native perturbation sum
is <=s^8 and the exact feedback amplitude is <=C_zeta s^8. With s<=1,
there is a forward-defined D_j such that

 ||H_n-H0||_(C³->Cj(K_delta))<=D_j s²,
 D_j=C_Q M_j,4+k_j,0(V_*+1+C_zeta).                      (P23)

Do the same in the original product source norm N that controls the
full far field and its evaluation at -d. The quotient rho(H) has a
bounded first derivative C_rho on the native small source neighborhood
with denominator bounded below by k||H0^infinity c0||²/2. Differentiating
its numerator and denominator both gives this bound. Native be009 gives
rho(H0)=1, so

 |rho-1|<=C_rho D_N s²,
 ||E_delta g-H_n c_n||Cj(K_delta)
 <=s² A_j,
 A_j=C_rho D_N ||E_delta g||Cj(K_delta)
                                  +(5sqrt(2)/4)D_j.    (P24)

Here rho<5/4 is native. This estimate includes the passive even source;
no half-turn projection was performed.

Let H_j=k_j,0 sum_p |r_p|_2, enlarged to the native box supremum if
needed, and
L_j=max(1,k_j,0/K_0^+,k_j,1/K_1^+,H_j/H_K).
Repeat (P2),(P3) in Cj(K_delta), term by term, to obtain

 ||E_delta eta_h||Cj(K_delta)<=L_j Eplus.

Thus for S=W0-U_D,

 ||S||Cj(K_delta)<=s²A_j+L_j Eplus
 <=S_j e0,
 S_j=[A_j+L_j ell eta_angle/32]
                              /[(1-eta_angle/16)ell].  (P25)

Every constant in (P25) was constructed from positive source bounds;
none is defined by dividing an unknown trace by its observed error.
The path remains in K_delta. Along its reference normal lines,

 W0(Y_a(y))=int_0^a f(y)partial_nu0 W0(Y_u(y))du.

Fixed derivatives of f, W0, and Y_u on the compact paid collar bound
this pulled trace by C_W,j a. Native a<=e0/(4v0), e0/e<=64/47, and
the physical chart transformations yield

 ||z||Cj(Sigma)<=Z_j e,
 Z_j=(64/47)C_chart,j(S_j+C_W,j/(4v0)).                  (P26)

C_chart,j includes the actual inverse graph, normal and area formulas
det(DPsi)|DPsi^-T nu0| from ac6. These constants may be large and no
uniformity over future geometries or designs is asserted.

Here is an explicit derivative recursion for the regularized control.
In a finite actual physical atlas let Q_j bound derivatives of q through
order j. Let D_j^q bound derivatives of |q|² of exact order j, using the
product sums of Q_r Q_(j-r); chart/tensor factors are included. Put

 V_0(lambda)=lambda^-2,
 V_j(lambda)=lambda^-2 sum_(r=1)^j binom(j,r)
                                      D_r^q V_(j-r)(lambda). (P27)

Differentiating d_lambda d_lambda^-1=1 proves that V_j bounds the
j-th reciprocal derivative. If N_j=sum_(r=0)^j binom(j,r) Z_r Q_(j-r),
then, after the finite atlas conversion,

 B_j(lambda)=C_atlas,j max_(0<=l<=j)
                sum_(r=0)^l binom(l,r)N_r V_(l-r)(lambda) (P28)

is a valid constant in (S21). Lower-order terms and all rational-q
derivatives occur in this maximum. Uniform source-dual prices as
lambda tends to zero do not bound (P28) uniformly.

To make its physical meaning concrete, choose a fixed smooth normal
cutoff on a collar of the CURRENT Sigma, with width below one quarter
of its actual reach and one quarter of its distance to D. The collar
lies inside |x|<44/k. Extend m_lambda nu_B with this cutoff to V_lambda.
The finite product and chain rules give

 ||V_lambda||Cj<=L_ext,j B_j(lambda)e.                   (P29)

For a hypothetical scalar step t, |t| ||DV_lambda||infinity<1/2 gives
a global inverse of I+tV_lambda by contraction; a further
|t| ||V_lambda||infinity<gap/4 preserves separation. Higher inverse
derivatives are bounded recursively by differentiating
(I+tV_lambda) o Phi_t^-1=I: the order-j highest inverse derivative
is multiplied by I+tDV_lambda and all other terms contain derivatives
of V_lambda through order j and lower inverse derivatives. Its inverse
matrix norm is <=2. This explicitly pays every fixed derivative.
Normal and physical-area costs use D Phi_t^-T nu/|D Phi_t^-T nu| and
det(D Phi_t)|D Phi_t^-T nu| with the same denominators bounded away
from zero. Eligibility in the native outer C6 chart additionally needs
the actual C6 displacement to fit its remaining rB reserve. These are
separate conditions involving B_6(lambda)e, not consequences of (S6).

No t is selected and no step is performed in this packet. The true
ordinary first derivative of e²/2 is -Pi_lambda by native 9c. Without
its sign and the required second-order forward price, (P29) alone
does not certify a finite decrease or a future return.

## 7. Where both direct attempts stop

All physical choices precede this work: k,d,p; B0,W0 and f; delta and
the outer constants; the finite n, rows and feedback; positive h and
the six-root D; the executed a and current B,q. The mathematical tests
lambda, v=R/e and the scalar subtraction alpha are introduced only
after this freeze. They change no material or source.

The prior projected-grid estimate must first be corrected by P16d.
Native ac6 already paid the unprojected O(s³) error; it did not pay the
new actual-dual coefficient M_1(v) introduced here. No new n is chosen.
The finite model's removed-row/passive expression is now an explicit
same-source quadratic b^T C(lambda)b, and the full physical answer is
beta^T Cphys(lambda)beta. The physical correction to the comparison
quadratic is given by (S19),(P19), with an exactly quadratic optical
component and all other complex correlations intact. This goes beyond
inserting an arbitrary unit-dual upper bound into the old formula.

However the native qualifications control the unprojected finite-source
error, the original f angle, the complete forward maps and the physical
moduli. They have not been used here to prove a positive lower bound
for b^T C b, nor to dominate the remaining signed moment
Re I(B_n,lambda-alpha l_n) by that quadratic. The actual l_n-subtracted
price has not been shown small enough at ANY specific lambda. It is
possible that the exact moment is much smaller than its upper bound;
the upper bound cannot be called an actual obstruction.

The positivity audit in P5 rejects only one algebraic shortcut. The
optical calculation in P3 removes one real component and leaves the
actual source covariance in P4. Neither establishes a signed failure
for the physical family. No new h,n,delta, incident field, Fourier
profile or observation norm has been used to repair the missing sign.

The bounded deliverable is therefore a PARTIAL author result with a
precise remaining source pairing, not a successful canonical correction
or an impossibility theorem. A further attempt must evaluate that
covariance (or its actual l_n-subtracted source moment) using information
specific to the frozen source. Another scalar flux identity, a generic
positive Gram estimate, or another finite arbitrary-weight constant
would leave this same unresolved quantity.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# R6 result: one exact source-error cancellation; the canonical sign stays open

execution_backend: PHAROS. AUTHOR_UNVERIFIED / PARTIAL.
Same native ac6 first output, with all physical choices unchanged.

The requested positive lower bound for Pi_lambda at an actual lambda was
not obtained. No actual signed obstruction for this canonical family was
obtained either. The residual remains positive by native ac6; no new
residual floor or renewed correction is claimed.

The source audit also corrects R5 P15. The actual deleted raw grid point
is (theta_*+pi-s/2,pi-s/2), while native L_delta uses the reference point
(theta_*+pi,pi). The exact Q_n contains their difference, but R5's
s^4+s^8-only bound omitted it. S17a gives its actual signed contribution
as an s³ integral of (partial_theta+partial_phi)(J_delta g A_(R/e)^D).
The corrected bound includes this term. Its actual sign is not known.
The old packet is preserved, and its exact P14/P17 identities and uniform
dual-source/physical-error estimates are unaffected.

The new cancellation uses the exact finite passive model U_n and its
physical error r=U_D-U_n. Both the model's linked load/full Gram and the
actual field satisfy the lossless optical identity. With F_n their
comparison scattered FF4 and F_r the physical-error FF4,

 Im F_r(d)-2 kappa Re<F_n,F_r> = kappa ||F_r||²,
 kappa=k/(16pi²).

The left side is a specific source moment Re I(l_n) of the SAME complete
error measure that appears in E_D(R/e). This allows that kernel component
to be subtracted before taking source norms. The resulting exact signed
formula and no-worse physical-error price are S13-S14. The scalar
component costs the already paid Eplus². The remaining source component
still has a linear price, and that price is not proved small enough.

Substituting the complete source into both slots gives a four-trace
comparison covariance b^T C(lambda)b. It retains the removed row,
linked real passive factor, full shifted quadrature, feedback and changed
outer solver. The exact physical correction is

 Pi_lambda=b^T C(lambda)b-Re I(B_n,lambda-alpha l_n)
              +Q_lambda(eta_h)-alpha kappa||F_r||².

The moment I has its full six-root Schur formula, including delta b,
delta G, complex masses, all spreads, background and the third coefficient.
There is also an exact seven-real-column physical form beta^T Cphys beta
with no comparison remainder. These are full Cartesian/FF4 observations,
not truncated modes or independently chosen source vectors.

The source-specific covariance still lacks a sign estimate. An internal
two-dimensional algebra calculation rejects the inference that a positive
observation Gram and a positive pointwise projection have positive product.
It is only an audit of that inference; it is not a physical counterexample
and supplies no evidence that the actual frozen sign is unfavorable.

All lambda-dependent Cj prices of the actual real profile are retained,
including reciprocal-q derivatives, physical coordinate conversions and
ambient extension/inverse costs. Uniform dual-source prices do not make
these profile prices uniform as lambda decreases. No physical step was
selected or executed, and the original n,h,delta,f thresholds were not
changed to absorb a new constant.

Route worth continuing: uncertain. The narrowly useful next target is the
actual sign of the displayed covariance or the l_n-subtracted moment at
the frozen coefficients. Another scalar conservation identity or another
generic norm bound would not resolve it. The common continuation should
not treat this packet as a positive estimate or a canonical-family
obstruction. No automatic successor is launched.

<!-- END RESULT.md -->

<!-- BEGIN COST_SOURCE_LEDGER.md -->

# Source and cost ledger for the actual pairing

execution_backend: PHAROS. AUTHOR_UNVERIFIED.

| Quantity | Exact source or price | What is paid at the frozen instance |
|---|---|---|
| R, e, R/e | Actual U_B-U_D in native full X | e>0; this is the one main dual |
| U_n | U_C+rho H_n c0; original complete real rows and quotient | Comparison only; no fictitious wall |
| eta_h | nu_bg+sum c_n delta mu+sum delta c mu_h | All physical masses, spreads and background |
| delta c | (A_n-ikGhat_h)^-1(delta b+ik delta G c_n) | All three coefficients and full linked Gram/load |
| r=K eta_h | Complete outgoing physical-model error | ||r||Yplus<=Eplus and S6 |
| A_(R/e)^D | Actual current dual transposed to Gamma | Source derivatives uniform in lambda; sign not known |
| E_D(R/e) | E(A_(R/e)^D), S10 | Finite; old h does not make this entire new price small |
| l_n | -iF_y(d)-2kappa<F_n,F_y> | Re I(l_n)=kappa||F_r||², exactly |
| Optical-subtracted price | inf_alpha E(A_(R/e)^D-alpha l_n)+abs(alpha)kappa Eplus² | Never larger than E_D(R/e); strict improvement not proved |
| C(lambda) | Four complete trace covariance, S15-S17 | Removed row, passive term, all finite-grid/feedback correlations |
| Shifted deletion | S17a, exact short coordinate segment at the ACTUAL deleted node | New signed s³ term; omitted from R5 P15's bound, not from its exact Q definition |
| Corrected projected grid price | S17b | s³ M_1/2+s^4 C_Q M_4+s^8 terms; no new n threshold paid |
| B_n,lambda | A_Rn^H+<H_lambda z_n,k_y> | Both residual/projection cross slots retained |
| Q_lambda | (r,H_lambda T eta_h)_R | Signed; ancillary bound Eplus E_H(r/||r||) |
| Cphys(lambda) | Seven exact physical real source columns | beta^T Cphys beta is actual Pi; no spectral truncation |
| Z_j | P23-P26, positive native moduli and forward kernels | ||z||Cj<=Z_j e at every fixed j |
| B_j(lambda) | Reciprocal/product recursion P27-P28 | ||m_lambda||Cj<=B_j(lambda)e; can grow as lambda decreases |
| Physical extension | Fixed current collar and P29 | Every fixed derivative finite; no actual motion |
| Trial geometry/inverse | P29 and differentiation of inverse identity | Requires explicit step restrictions involving B_j(lambda)e |

The original source scale s, housing gap delta, channel parameter h,
regularization lambda and hypothetical step t have different roles.
Only lambda and the algebraic real scalar alpha may vary in this packet.
No t is executed. No estimate contains an additional beneficial t_h after
normalizing the complete three-lift system.

The sole newly paid small-order contribution is the optical source moment
of the physical error, which is quadratic in its far field. The remaining
linear source moment is neither set to zero nor declared an actual
obstruction from its upper bound. The physical source and comparison
source remain in every covariance; original-f alignment is not transferred
to the canonical density.

<!-- END COST_SOURCE_LEDGER.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_UNVERIFIED",
  "frozen_order": [
    "Preassigned k,d and coefficient-one plane p",
    "Old torus B0, actual paid W0, once-selected real polynomial f",
    "delta, full Ldel, ell, eta_angle, outer constants and e_star",
    "Finite even n, s=2pi/n, all real rows, feedback, routes and real symmetric A_n",
    "Positive h, all six roots and complete inner D",
    "Already executed a, current B, Sigma, q and complete outgoing Poisson solver"
  ],
  "new_test_parameters": [
    {"name": "lambda", "range": "positive", "role": "canonical real regularization only"},
    {"name": "v", "value": "actual R/e in original X", "role": "one main observation dual"},
    {"name": "alpha", "range": "real", "role": "exact optical-kernel subtraction, no physical control"}
  ],
  "already_paid": [
    "e0 >= (1-eta_angle/16) s^2 ell",
    "e >= 47 e0/64",
    "Eplus <= s^2 ell min(eta_angle/32,1/64)",
    "a <= e0/(4v0)",
    "actual path gap > 15delta/16",
    "complete full-root source and inner/outer inverse and geometry qualifications"
  ],
  "new_exact_constraint": "Re I(l_n)=kappa ||F_r||L2^2",
  "not_paid_by_reselection": [
    "new actual-dual coefficient of the exact shifted-deletion s^3 term",
    "sign of comparison covariance b^T C(lambda)b",
    "relative price of I(B_n,lambda-alpha l_n)",
    "useful value of the improved E_D(R/e) bound",
    "nonlinear affordability of B_j(lambda)e"
  ],
  "profile_price": "B_j(lambda) defined by P27-P28 at each fixed order",
  "physical_step": null,
  "uniform_renewal_claimed": false
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN SOURCE_LEDGER.md -->

# Sources, reading scope and documentary integrity

execution_backend: PHAROS. New mathematics remains AUTHOR_UNVERIFIED.
The native verifier was not called. A historical AUTHOR heading inside
an accepted fact does not change its current graph status.

## Controlling material

TASK.md was read at startup and again during final scope checking. It
requests one bounded author result at the existing first output and
forbids fact_submit, a gate, new actors/Goal calls, private memory, a new
seed and an automatic successor. This governs over the general outer-loop
instruction after the present bounded return. The supplied AGENTS contract
was read in the conversation. Private local-memory contents were not read
or written; an initial own-file listing showed their names only.

PROBLEM.md was read completely. The current direction headers of
OPERATOR.md (1-70) and expert_guidance/GUIDANCE.md (1-65) were read;
historical contradictory controls were not adopted. PARALLEL24_COMMON.md
and INTERFACE.md in the current activation were read completely. Their
historical pre-ac6 qualification wording does not override the fresh
native ac6 fact. The pinned PHAROS_LONG_TERM_TASK.md was read completely
across bounded displays. SOURCE_INDEX.md was consulted at its current
source-table and reading-scope sections; its long historical hash list was
not a mathematical input. READING_LEDGER.json was read at its documentary
scope. Linked papers and historical helper reports were not newly opened
or cited as mathematical premises.

## Native facts

Fresh fact_get(with_proof=true) retrieved ac6, affc, be009, edce, 9c and
34fb. The ten previously saved S/P files for the first five were compared
against those fresh native strings: every file equals its native string
with zero or one final LF, as recorded in NATIVE_READBACK.json. Retrieval
and exact binding do not assert a line-by-line reread of every long proof.

| fact_id | Substantive scope read this round | Carrying use |
|---|---|---|
| ac6edaca56e3ddfa | Complete S; P1-180,230-430,650-825 | Actual frozen first output; original f and leading source; exact norms; old parameter intersection; full physical Eplus; derivative and geometry costs |
| affc6ad13adab66d | Complete S; P1-236,300-355,435-655 | Actual shifted grid and deleted endpoint; exact passive quotient and complete Schur equation; physical aperture/Gram/load/background moduli; same-root scope |
| be009316fe50f7a8 | Complete S; P171-245 | Original bilinear reciprocity and linked-load identity; physical source meaning |
| edce6d1507222d53 | S1-145; P238-330,495-553 | Complete outgoing Green identity, actual source representation and optical/FF4 normalization; rotation conclusions unused |
| 9c6765dbbdd8695f | Complete S; P169-260; native ac6's full forward proof also read | Complete outgoing inverse and fixed-order boundary regularity, physical Poisson solver; no generic transversality conclusion used |
| 34fbf721b9d4334b | Statement in relevant search/retrieval context; proof retrieved but not newly reviewed | Awareness only; not a predecessor of the new argument |

fact_search preceded proof development. Indexed gm_search recalled R3-R5,
the prior obstacle c0aa61f5d76e2b83 and distinct budget/adjoint author lanes;
irrelevant historical matches were not used. The new adjoint R6 summary
c923c7d6ab535a71 was seen during the final duplicate check, not used as a
premise. No other worker's private memory was opened.

## Author inputs and corrections

The own R5 S/P, RESULT, source/cost/parameter ledgers, self-audit and complete
natural report were read, and its full GM entry af57d4bae59e0f4c was fetched.
The precise obstacle c0aa61f5d76e2b83 was fetched in full. Own R4 S was read
to retain the distinction between a phase coefficient and an actual sign.
All arguments needed here from those packets are rebuilt internally from
the listed native facts. The historical packets are preserved.

The current source audit found a specific R5 author omission: P15's
s^4+s^8 projected-Q bound omits the shift of the actual deleted grid node
from the limiting native reference point. Native affc already retains its
O(s³) contribution. The exact signed correction appears here in S17a and
P16a-P16d. GM ce5329a3cb66d161 records its scope. No actual sign of the term
is inferred; R5's exact Q identities and uniform physical error calculation
remain valid. No accepted fact is corrected or revoked by this finding.

## Skills and operational scope

Skills read and applied: query-memory, obtain-immediate-conclusions,
direct-proving and construct-counterexamples. The two proof attempts and
their remaining sign are described in P4/P7. The two-by-two algebraic test
in P5 only audits a proposed positive-product inference; it is not a
physical alternative-incident construction.

No external mathematical result was searched or imported. No mathematical
computation was needed or run. File comparison, JSON parsing and SHA-256
checks are documentary operations, not numerical evidence for the proof.
The optional `pharos --version` query returned usage with exit code 2
because this CLI has no such supported version flag; no version number
is invented and no actor or service was started. Actual PHAROS MCP
fact/global-memory calls supply the execution receipts.

Known input hashes are recorded in SOURCE_HASHES.sha256. Only the new R6
packet and the required worker_report/closureprice report are written.
No prior packet, truth store, credential, private runtime config, other
project, protected branch or other actor is changed.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->

# Author scope and sign audit

execution_backend: PHAROS. This is an author check, not verification.

1. The actual dual is R/e in the original full X. P17 substitutes the same
   finite and physical source into that dual; it is not a free wall weight.
2. eta_h is the error U_D-U_n, so z=z_n-T eta_h and R=R_n-r. P7 and P18
   check the signs independently. S13 has a plus optical term; S19 has a
   minus optical term because its symmetric source moment has a minus sign.
3. The passive comparison field has singular atomic boundary traces. P3
   uses smooth-linear Green identities and full far-field limits; it never
   integrates a product of two Dirac traces or a singular quadratic DtN term.
4. Optical constants are FF4 kappa=k/(16pi²); rho's denominator uses
   ordinary far field. P11 explicitly converts the two conventions.
5. The linked optical source kernel uses F_n, the finite MODEL scattered
   field. Substituting F_B or F_C would change P14 and is not allowed.
6. All coefficients remain tied by the complete Schur equation. The last
   term in P19 contains all Gram cross entries and the third component.
7. C(lambda) is a symmetric cross covariance, not the positive Gram G.
   The algebraic audit is not an actual CB counterexample or signed failure.
8. The optical-subtracted price is at most the old one. No strict gain,
   useful sign or residual-relative smallness of its remainder is asserted.
9. P23-P26 reconstruct the trace price internally. R5 is not a predecessor.
   The forward constants are not made small by redefining old thresholds.
10. P27-P29 keep the lambda-dependent physical Cj costs. No step, retuning,
    reseeding, new n/h/delta/f, angular truncation or observer change occurs.
11. Every new conclusion remains AUTHOR_UNVERIFIED. No fact_submit, gate,
    Goal mutation, helper, mathematical computation or private-memory read
    or write has been used in this round.
12. Final statement is PARTIAL. Neither requested sign alternative is
    settled. The required natural report and exact GM readback accompany
    the complete packet; the current assignment authorizes no successor.
13. The actual deleted grid node is shifted in BOTH coordinates. S17a and
    P16a-P16d retain its exact signed s³ term. R5 P15's shorter bound is
    explicitly corrected; its author original is preserved. Native ac6's
    already paid O(s³) residual estimate was never the erroneous s^4 claim.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN STATE_DELTA.json -->

{
  "execution_backend": "PHAROS",
  "worker": "closureprice",
  "round": "R6",
  "status": "AUTHOR_UNVERIFIED_PARTIAL",
  "new_result": "Corrected omitted shifted-deletion s^3 term in R5's projected grid bound; exact linked optical subtraction in the physical error of the actual residual-dual test; full same-source finite and physical canonical covariance formulas.",
  "positive_canonical_sign_established": false,
  "actual_canonical_family_obstruction_established": false,
  "original_problem_solved": false,
  "prior_author_correction": "R5 P15 and its later s^4+s^8-only Q_n norm bound omitted the difference between the shifted actual deleted node and the native leading-source reference. Exact R5 algebra and uniform source error estimates are unaffected.",
  "fact_submit_calls": 0,
  "physical_parameters_changed": [],
  "private_memory_used": false,
  "mathematical_computation_used": false,
  "new_actors_or_goals": false,
  "automatic_successor": false,
  "route_worth_continuing": "uncertain",
  "unresolved": "Sign of b^T C(lambda)b minus the actual l_n-subtracted same-source moment, with signed quadratic error, at the unchanged physical coefficients and an actual lambda."
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
  A["fact ac6: frozen first output and paid X/Yplus source bounds"] --> S["Exact complete physical/comparison source"]
  F["fact affc: all roots, rows, load, Gram and source moduli"] --> S
  B["fact be009: original bilinear source reciprocity"] --> O["Finite passive model optical identity"]
  E["fact edce: full Green/FF4 identities"] --> O
  S --> O
  O --> Q["AUTHOR: same-error optical moment is quadratic"]
  K["fact 9c: full Poisson solver and regularity"] --> D["Actual residual-dual source kernel and Cj costs"]
  S --> D
  D --> C["AUTHOR: exact same-source finite/physical covariance"]
  Q --> C
  C --> U["OPEN: useful sign at an actual lambda, with paid remaining moment"]

<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN NATIVE_READBACK.json -->

{
  "execution_backend": "PHAROS",
  "scope": "Fresh native payloads compared to prior saved captures; not a claim of complete proof rereading",
  "checks": [
    {
      "fact_id": "ac6edaca56e3ddfa",
      "part": "statement",
      "exact": true,
      "characters": 12844
    },
    {
      "fact_id": "ac6edaca56e3ddfa",
      "part": "proof",
      "exact": true,
      "characters": 47113
    },
    {
      "fact_id": "affc6ad13adab66d",
      "part": "statement",
      "exact": true,
      "characters": 15355
    },
    {
      "fact_id": "affc6ad13adab66d",
      "part": "proof",
      "exact": true,
      "characters": 46126
    },
    {
      "fact_id": "be009316fe50f7a8",
      "part": "statement",
      "exact": true,
      "characters": 7640
    },
    {
      "fact_id": "be009316fe50f7a8",
      "part": "proof",
      "exact": true,
      "characters": 51545
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "part": "statement",
      "exact": true,
      "characters": 5278
    },
    {
      "fact_id": "9c6765dbbdd8695f",
      "part": "proof",
      "exact": true,
      "characters": 146436
    },
    {
      "fact_id": "edce6d1507222d53",
      "part": "statement",
      "exact": true,
      "characters": 14212
    },
    {
      "fact_id": "edce6d1507222d53",
      "part": "proof",
      "exact": true,
      "characters": 46063
    }
  ]
}

<!-- END NATIVE_READBACK.json -->

<!-- BEGIN SOURCE_HASHES.sha256 -->

6a31fb9395d79cecfb4aa8be9a3444a4725e33e33b3fc2653980f0ec4803dda2  TASK.md
5fac2881775d14a685f2610335a2b20acda567da2d1acf752d25a2306f8094fb  ../../PROBLEM.md
fc78e8793879eb3c2cd7eef4d9d9e01f1abba876792404355619811d19d65514  ../../OPERATOR.md
ed37d27cbfdc7e452e13751adaef857a8be5113ecbec04cfd5dde5d6376e8230  ../../expert_guidance/GUIDANCE.md
c0c0a7f0f60fbcf06bc2e1a39d9a750a117e34262ac9fe7663c0f95381002cc8  ../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/PARALLEL24_COMMON.md
10ef3f80d24c4e39fd4021c3db5da07d2a8b6e53aeaaa210993d2fa8d5b08971  ../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md
d3a7f7a9a270ca8f072444eef2a81c7344229fe05a78342667e338381a54dea5  ../../materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/PHAROS_LONG_TERM_TASK.md
0f13d2832bb182ed798c94ee75e1380f5d034945b4b7ed4e32c950bb72955a4c  ../../materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/SOURCE_INDEX.md
9d4d77e655c32e6b3190f46ddbf59087e4d0683ba8eb17bf92d0f7ae2a763947  ../../materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/dc4f365a51aa19b283172bfefb050ddf2ba50858/READING_LEDGER.json
438f95713f5aef3b506224ec2aadbefb3c0f2f68fc07de19680e878868c66576  results/post_first_h_source/native/ac6edaca56e3ddfa.S.md
f4d203cfc60e6cce8a2c637875392faa07657be2713b01872aa4b5f0a6990661  results/post_first_h_source/native/ac6edaca56e3ddfa.P.md
72ade9f5a102004c020783abd9b8339eb3dc6f8ea66f00271022fa1389a09305  results/post_first_h_source/native/affc6ad13adab66d.S.md
5cfbe9d4f87c64858e016b09c99b540006d3c8953419b2c55b4f63e7f4390787  results/post_first_h_source/native/affc6ad13adab66d.P.md
9024d680f972eb47fca357231de0fa59bda329aa539046e0aefd0c84ab96ec4a  results/round3_exact_finite_source/native/be009316fe50f7a8.S.md
dfd7f0b7dca11e8fd1acaf9ad198c61ab746b9f661db8da127010095e7c71838  results/round3_exact_finite_source/native/be009316fe50f7a8.P.md
5cd392a9313ab6815e2f6c2d8082c87d92a1161dd86f15cd148797ab2009618b  results/post_first_h_source/native/edce6d1507222d53.S.md
83501890d4401a76a7e02fd3e7b319c1eb2832ec3742c2437e725c301a59c387  results/post_first_h_source/native/edce6d1507222d53.P.md
43ad986e4ee4dd6b42492cbf8e6cd26c59e0361fd1c674cdb267b8a4ae32969b  results/post_first_h_source/native/9c6765dbbdd8695f.S.md
10ddb888f2f27eb97e9dab842e8c636675e22152d7f53136e44e0bc460401f07  results/post_first_h_source/native/9c6765dbbdd8695f.P.md
54949f2f1a6ff858917adb49c1b450a033e956ab9c1f155ed2a5145be7ab1cff  results/round5_weighted_current/S.md
1123437be98c8213c8abadb66027f15b34f6ad2538fe76c41c1f017d89afd978  results/round5_weighted_current/P.md
0476eb612033b440cc270f3d8cf1b45f20b0ad7b60eb8b2a719b16c867092b88  results/round5_weighted_current/WHOLE.md

<!-- END SOURCE_HASHES.sha256 -->


