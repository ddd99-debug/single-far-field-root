# Localization of the actual canonical commutator at the frozen first output

execution_backend: PHAROS. Worker closureprice, R7.
Status: AUTHOR_UNVERIFIED / PARTIAL. This is one whole author calculation,
not a fact or a successful canonical update. No gate is invoked.

The result localizes two parts of the commutator, derives a physical
source-lobe estimate, and identifies the still unvalued leading phase
coupling. Neither domination by the nonnegative square nor an actual
source witness against domination has been obtained. All estimates below
are evaluated at the old instance; no new smallness assumption is imposed
on its gap, grid or channels.

## 1. The fixed physical instance and complete source

Fix the prescribed k>0 and d in S^2, with the sole incident field
p(x)=exp(ik d.x), coefficient one. A legal CB material is nonempty,
bounded and path connected, with compact connected embedded one-sided
C-infinity complete boundary and connected own exterior. Its sound-soft
total field is U_E=p+s_E, with material normal directed into its fluid.
The full FF4 convention is
s_E(r omega)=exp(ikr)F_E(omega)/(4 pi r)+O(r^-2).

Use precisely the first output of fact_id ac6edaca56e3ddfa. B0 is its
torus, Sigma0=boundary B0, q0=partial_nu0 U_B0, W0 its paid continuation,
and C=C_delta its inner parallel housing, Gamma=boundary C. Its source
trace is g=W0|Gamma. The old polynomial f, delta, even n, s=2pi/n,
positive h, real source rows, feedback, routes, real Schur target A_n,
six roots, actual inner material D and executed amplitude a are frozen.
The current outer wall is Sigma=Y_a(Sigma0),
Y_a(x0)=x0+a f(x0)nu0(x0), with B=B_a and q=partial_nu U_B.
Write x0=Y_a^-1(x) on Sigma. All integrations on either wall use its
actual physical area. The housing-to-current-wall gap exceeds 15delta/16.
Choose the original orthonormal frame with e3=d. The torus has major
radius R0=32/k and minor radius a0=8/k, and its coordinates are
Y_0(theta,phi)=((R0+a0 cos(theta))cos(phi),
(R0+a0 cos(theta))sin(phi),a0 sin(theta)). The parallel map is
Y_delta(x0)=x0-delta nu0(x0), or the same coordinate formula with
a0 replaced by a0-delta. Its area density is
J_delta(theta)=(a0-delta)(R0+(a0-delta)cos(theta)).
The phase point theta_* is ac6's original once-chosen point.

Use the unchanged real Hilbert observation spaces

 X=H^2({50/k<|x|<52/k};C) direct-sum H^2(S^2;C),
 Yplus=H^2({46/k<|x|<54/k};C) direct-sum H^2(S^2;C).       (1)

The second component is complete complex FF4. The volume norm counts
each Cartesian multiindex through order two once; the sphere norm counts
the function and covariant derivatives through order two. Inner products
are conjugate-linear first, and a subscript R means real part.

Let E_C,E_B be the complete outgoing Dirichlet maps, P_C,y,P_B,x their
physical-area Poisson columns, and define

 O u=Obs_X E_B u, p_x=Obs_X P_B,x,
 tau_y=P_C,y|Sigma, k_y=Obs_X P_C,y,
 T mu=int_Gamma tau_y dmu(y), K mu=int_Gamma k_y dmu(y).     (2)

These separated kernels act on finite complex measures; O T=K.
For the native real rows r_p in R^3 at y_p in Gamma, put
mu_n,j=sum_p r_pj delta_y_p, H_n,j=E_C mu_n,j and c0=(1,i,0)^T.
Superscript infinity means ordinary far field FF4/(4pi). Retain

 G_n=(H_n^infinity)^*H_n^infinity, b_n=4pi H_n^infinity(-d),
 rho=-Im(c0^*b_n)/(k||H_n^infinity c0||_2^2), c_n=rho c0,
 U_n=U_C+H_n c_n.                                       (3)

The exact passive quotient is real. U_n is a comparison field, not the
field of an invented obstacle. At the actual six roots, t_h=h^3 exp(-mu_ch/h),
Hhat_h=w_h/t_h and

 Ghat_h=(Hhat_h^infinity)^*Hhat_h^infinity,
 bhat_h=4pi Hhat_h^infinity(-d),
 c_h=(A_n-ik Ghat_h)^-1 bhat_h,
 mu_h,j=t_h^-1 Tr_Gamma(w_h,j)dS,
 nu_bg=Tr_Gamma(v_h^bg-U_C)dS,
 eta_h=nu_bg+sum_j c_n,j(mu_h,j-mu_n,j)
                    +sum_j(c_h,j-c_n,j)mu_h,j.            (4)

All three columns, complex aperture masses, zero-mass spreads, full
background, original plane load and every Gram cross entry remain. In
particular

 delta c=(A_n-ikGhat_h)^-1(delta b+ik delta G c_n),
 delta b=bhat_h-b_n, delta G=Ghat_h-G_n.                    (5)

Set z_n=-U_n|Sigma, z=z_n-T eta_h=-U_D|Sigma,
R=O z=Obs_X(U_B-U_D), e=||R||X>0, r_h=K eta_h. The native moduli give

 ||r_h||Yplus<=Eplus,
 e>=c_* s^2 ell, c_*=(47/64)(1-eta_angle/16),
 Eplus<=s^2 ell min(eta_angle/32,1/64),
 a<=e0/(4v0), e0<=s^2 ell(1+eta_angle/16).                (6)

Here e0=||Obs_X(U_B0-U_D)||X, V0=Obs_X E_B0(q0 f), v0=||V0||X,
and ell,eta_angle are the unchanged leading-source norm and angle
defined in (17) below. These positive facts are inherited from ac6.

## 2. Full observer kernel and a quantitative local cancellation

For lambda>0 set d_lambda=|q|^2+lambda^2. As real operators on complex
traces define

 P_lambda u=q Re(u conjugate(q))/d_lambda,
 S_lambda u=q Re(u conjugate(q))/(|q| sqrt(d_lambda))       (q!=0),
 S_lambda u=0                                              (q=0).
 H_lambda=O P_lambda, Pi_lambda=(R,H_lambda z)_R,
 A_lambda=||O S_lambda z||X^2.                             (7)

Thus S_lambda^2=P_lambda. S_lambda is bounded and Lipschitz, even at a
zero of q; it need not be differentiable there. The actual physical
profile remains the smooth real m_lambda=Re(z conjugate(q))/d_lambda.

Let K_B(x,y)=<p_x,p_y>_X and let J=[[0,-1],[1,0]], so multiplication
by a complex scalar c is the real matrix Re(c) I+Im(c) J. Write this
matrix as Kvec(x,y). With zvec=(Re z,Im z)^T and S_x=S_lambda(x), put

 D_lambda(x,y)=S_x^2 Kvec(x,y)-2S_x Kvec(x,y)S_y
                                      +Kvec(x,y)S_y^2.
 C_lambda=(1/2)int_Sigma int_Sigma
                  zvec(x)^T D_lambda(x,y)zvec(y) dS_y dS_x.
 Pi_lambda=A_lambda+C_lambda.                            (8)

K_B is the COMPLETE Cartesian/FF4 Gram kernel, not the radiation-only
Gram. In particular its imaginary part is not discarded.

There are constants Z_0,Z_1, constructed in P2 from the linked source
and corrected finite grid, such that ||z||C^j(Sigma)<=Z_j e for j=0,1.
Define P_j=sup_x ||nabla_Sigma^j p_x||X, j=0,1,
L=3||nabla_Sigma q||infinity/lambda, and fix a geometric radius r_geo
with area(B_Sigma(x,r))<=C_area r^2 for 0<r<=r_geo. Set

 M_lambda=P_0^2(2L Z_0 Z_1+L^2 Z_0^2)
       +P_0 P_1[Z_0 Z_1+(4L+L^2 r_geo)Z_0^2].            (9)

If C_lambda,near(r) denotes (8) restricted to d_Sigma(x,y)<=r, then

 |C_lambda,near(r)|<= (area(Sigma) C_area M_lambda/2) r^4 e^2.
                                                                  (10)

This estimate uses source-relative C^1 control and the antisymmetry of
the first-order matrix terms. Bounding the kernel norm alone would miss
that cancellation. It is a fixed-lambda estimate; its constant is not
uniform as lambda decreases. It values the local part only.

## 3. The remaining term is phase coupling, not a positive Gram

Off the area-zero set q=0, put omega=q/|q| and write
z=omega(u+i v), u=Re(conjugate(omega)z), v=Im(conjugate(omega)z).
The zero set has area zero by fact_id 2c98210dc59fde04, part 3; choose
omega=1 there without changing any integral. Define

 b_lambda=|q|/sqrt(|q|^2+lambda^2),
 Ktilde(x,y)=conjugate(omega(x))K_B(x,y)omega(y),
 K_R=Re Ktilde, K_I=Im Ktilde.

K_R is symmetric and K_I antisymmetric in x,y. For any symmetric
measurable cutoff chi(x,y), the contribution of (8) with that cutoff is

 C_lambda[chi]
  =(1/2)int int chi (b_lambda(x)-b_lambda(y))^2 K_R u(x)u(y)
       +int int chi b_lambda(y)^2 K_I v(x)u(y).             (11)

Thus (10) can be subtracted exactly by choosing chi=1_{d>r}. No term is
discarded between the two expressions. The second integral in (11) is
the complete, spatially separated phase coupling of THIS physical z.

For the actual q, let C_q,t_q,b>0 satisfy
area{|q|<=t}<=C_q t^b for 0<t<=t_q, supplied by fact 2c part 3.
For any such t, the first integral in (11), with chi=1, has absolute value
at most

 P_0^2 area(Sigma) Z_0^2 e^2
                 [C_q t^b+area(Sigma)lambda^4/(4t^4)].     (12)

It tends to zero as lambda decreases, using only a diagnostic parameter,
not a new seed. The phase integral converges to

 J_phase=int int K_I(x,y)v(x)u(y)dS_y dS_x
        =(O(i omega v),O(omega u))_R.                     (13)

Its convergence error is bounded by
P_0^2 area(Sigma) Z_0^2 e^2[C_q t^b+area(Sigma)lambda^2/t^2].
Also O S_lambda z converges to O(omega u). These are observations of
bounded densities through the separated kernel, not claims that the
unregularized profile is a smooth physical velocity.

Consequently decreasing lambda removes the amplitude-difference part of
the commutator but does not supply an additional factor in (13). The
finite-lambda profile costs in section 6 remain mandatory.

## 4. Localization of the actual point source, including its radiative tail

Let xbar=Y_0(theta_*+pi,pi), ybar=Y_delta(theta_*+pi,pi),
Jbar=J_delta(theta_*+pi), and d0(x0)=d_Sigma0(x0,xbar).
Let t(x0)=delta+a f(x0)>0 and t_max=delta+a||f||infinity.
Put tau=tau_ybar, M_0=int_Sigma |Re tau|dS and
M_1=int_Sigma d0(x0)|Re tau|dS. For a source-patch radius r>0, define
N(r) as the supremum of |partial_nu0 Re P_C,ybar| on the normal segments
Y_delta(x0)+u t(x0)nu0(x0), 0<=u<=1, with d0(x0)>=r.
It is a finite OFF-DIAGONAL complete-kernel constant. Then

 M_1<=r M_0+diam(Sigma0)t_max area(Sigma)N(r).              (14)

This keeps the whole off-patch tail; shrinking a patch does not set it
to zero. M_0 itself is bounded by the separated kernel bound times area.

Here is the exact physical imaginary-kernel identity used to price the
other tail. For each omega' in S^2 let U_C^(-omega') be the total test
field with incident exp(-ik omega'.x) and q_C^(-omega') its conormal.
These are indexed mathematical Green tests, not extra physical data or
actuators. With kappa=k/(16pi^2),

 Im P_C,y(x)=kappa int_S2 U_C^(-omega')(x)
                                 conjugate(q_C^(-omega')(y))domega'.
                                                                  (15)

It follows, by integrating the test field from its zero housing trace,
that M_I=int_Sigma |Im tau|dS satisfies
M_I<=kappa t_max area(Sigma)G_1 Q_bar, where Q_bar is the L^2(S^2)
norm of q_C^(-omega')(ybar), and G_1 is the supremum over the displayed
normal segments of the corresponding L^2(S^2) norm of their normal
derivatives, with the supremum along each segment inside the integral
if necessary. Both constants come from the complete fixed-housing
inverse and the full sphere of smooth Green loads. Formula (15) is
proved internally in P6 with the exact FF4 factor.

For a trace w define p_perp(w)=int_Sigma |Im(conjugate(omega)w)|dS.
The following constants refer to actual forward fields on the paid
collars: ||q o Y_a-q0||infinity<=C_B a,
||q_C o Y_delta-q0||infinity<=C_C delta,
|g(ybar)+delta q0(xbar)|<=C_g delta^2,
Q_1^0=||nabla_Sigma0 q0||infinity, and M_C,2,M_W,2 bound the respective
second derivatives along the normal segments of U_C,W0. Put
W_2=||f||infinity^2 M_W,2/2. For
d_src=Jbar g(ybar)tau and g_src=(E_C g)|Sigma, one has

 p_perp(d_src)<=Jbar{delta Q_1^0 M_1
             +delta(C_B a+C_g delta)M_0+|g(ybar)|M_I},
 p_perp(g_src)<=area(Sigma){delta C_B a+t_max C_C delta
                                    +t_max^2 M_C,2/2+a^2 W_2},
 p_perp(W0|Sigma)<=area(Sigma)a^2(||f||infinity C_B+W_2).
                                                                  (16)

These are genuine source localization estimates. They are not a new
qualification of delta. Their comparison to the nonnegative square,
including the unchanged grid and physical errors, is made in P8.

## 5. Exact corrected grid, leading phase, and optical subtraction

Use H0=E_C(Re g,Im g,cos(phi)), Ddel=Jbar P_C,ybar
(Re g(ybar),Im g(ybar),cos(pi))^T, and let rho(H) denote (3).
Define r_delta=D rho(H0)[Ddel],

 Ldel=Ddel c0+r_delta E_C g,
 ell=||Obs_X Ldel||X,
 eta_angle=(Obs_X Ldel,V0)_R/(ell v0)>0,
 Q_n=H_n-H0+s^2Ddel.                                     (17)

The derivative in r_delta differentiates BOTH the linked load and the
full radiation denominator; its explicit quotient is in P1. The actual
deleted raw point is (theta_*+pi-s/2,pi-s/2), not (theta_*+pi,pi).
If Hraw is the full shifted grid, epsilon_p its surviving row
perturbations, and Hfb its complete feedback row, then exactly

 Q_n=Hraw-H0+s^2(Ddel-D_raw,n)
                    +sum_(p!=p0)P_C,y_p epsilon_p^T+Hfb.  (18)

For any complete source test L(y), its complex c0-projection contains

 (s^3/2)int_0^1(partial_theta+partial_phi)(J_delta g L o Y_delta)
                   (theta_*+pi-us/2,pi-us/2)du.            (19)

The remaining quadrature is O(s^4), and row/feedback terms are O(s^8),
with the explicit derivative constants in P2. This O(s^3) term is kept
in EVERY price or expansion below. Native ac6/affc already retain it.

Set w1(Y_a x0)=f(x0)q0(x0), w2=W0|Sigma-a w1,
epsilon_rho=rho-1+r_delta s^2, and

 zeta=d_src+r_delta g_src-(a/s^2)w1,
 epsilon_z=(rho-1)s^2 d_src-epsilon_rho g_src
                 -rho Tr_Sigma(Q_n c0)-w2-T eta_h.
 z=s^2 zeta+epsilon_z.                                   (20)

This is an identity at the fixed output, not a limit family. With
u_zeta=Re(conjugate(omega)zeta) and v_zeta=Im(conjugate(omega)zeta),
the leading contribution to (13), outside d_Sigma(x,y)<=r, is exactly

 s^4 int int_(d>r) K_I(x,y) v_zeta(x)u_zeta(y)dS_y dS_x,

 v_zeta(x)=Im{conjugate(omega(x))[
      Jbar g(ybar)tau(x)+r_delta g_src(x)-(a/s^2)w1(x)]}.  (21)

All epsilon_z cross terms are retained in P7. The nonnegative square
has the same leading factor s^4, namely
s^4||O(b_lambda omega u_zeta)||X^2, with its exact cross terms.
No factor from grid refinement or smaller h suppresses the displayed
LEADING phase coefficient relative to that leading square. This is an
order comparison, not proof that the signed coefficient is nonzero or
unfavorable. Formula (15) explicitly identifies the radiative part of
tau inside (21); (14) retains its real off-patch part. The passive term
and the already spent displacement are not independently adjustable.

For any smooth source kernel L, define I(L)=int_Gamma L d eta_h. Write
L_n,j=sum_p r_pj L(y_p), delta L_j=int L d(mu_h,j-mu_n,j),
L_bg=int L d nu_bg. The exact formula and its positive native price are

 I(L)=L_bg+delta L^T c_n+(L_n+delta L)^T delta c,
 eps(L)=sqrt(3)[a_0(L)e_mass+a_1(L)d_ap M_TV],
 E(L)=C_bg a_0(L)h^3+eps(L)C_c+(|L_n|+eps(L))e_c.         (22)

Here a_j(L) are physical source derivative suprema, C_c>=|c_n|, and
e_c bounds (5) using the full positive radiation Gram. Thus |I(L)|<=E(L).
Let F_n be the full scattered FF4 of U_n, F_y that of P_C,y, and F_r
that of U_D-U_n. The exact R6 subtraction is preserved:

 l_n(y)=-iF_y(d)-2kappa<F_n,F_y>_L2,
 Re I(l_n)=kappa||F_r||_L2^2.                             (23)

For v_R=R/e, w_R(x)=<v_R,p_x>, define
chi_R^P=(|q|^2 w_R+conjugate(q)^2 conjugate(w_R))/(2d_lambda),
chi_R^D=w_R-chi_R^P, A_R^D(y)=int_Sigma chi_R^D tau_y dS.
With D_lambda=O-H_lambda and every real alpha,

 Pi_lambda=e^2-(R,D_lambda z_n)_R
       +e alpha kappa||F_r||_L2^2+e Re I(A_R^D-alpha l_n),
 |(v_R,D_lambda(z-z_n))_R|
 <=inf_alpha{E(A_R^D-alpha l_n)+|alpha|kappa Eplus^2}.       (24)

The last price is no larger than E(A_R^D). Its remaining LINEAR source
moment is not set to zero. This quadratic identity concerns the SAME
physical-minus-finite-model error; it does not make (21) quadratic in
that error or small relative to the leading square.

## 6. Correct cost and scope qualifications

For every fixed j, the complete source calculation gives
||z||C^j<=Z_j e and ||m_lambda||C^j<=B_j(lambda)e by the explicit
reciprocal/product recursion in P9. The costs can grow as lambda falls.
Ambient displacement and inverse-map C^j costs use map/profile C^j
and the necessary C^1 invertibility reserve. Normals and physical area
in C^j require map/profile C^(j+1); curvature requires C^(j+2).
Field/conormal estimates use the additional boundary orders required
by their complete elliptic estimates. No order is silently dropped.

Any earlier coefficient c_f=-f Im(conjugate(q0)Lambda_0(q0 f)) and
its observed image T_2^W are OLD-FIELD SPLIT contributions only.
Here Lambda_0 is the complete exterior DtN map at B0, and K_u is the
full current observer map for the pulled phase density along Y_u.
Specifically, if Y_u^*dS_u=J_area,u dS0, then
j^S(u)=J_area,u Im((W0-U_D)(Y_u) conjugate(q_u(Y_u))) and
j^W(u)=-J_area,u Im(W0(Y_u) conjugate(q_u(Y_u))). For fixed lambda,
K_u j=int_Sigma0 Obs_X P_Bu,Yu(y) [i q_u(Y_u(y))/(|q_u(Y_u(y))|^2
 +lambda^2)] j(y)dS0. Define T_2^W=K_0 c_f, j_0=j^S(0) and
C_f(z_0)=(j^S)'(0), where z_0=-U_D|Sigma0. Then
the total half-second derivative is
T_2^W+(K_0''j_0+2K_0'C_f(z_0)+K_0(j^S)''(0))/2.
The total coefficient is not claimed nonzero. This identity is rebuilt
in P9 only to delimit the current source expansion; it is not an input
to a sign estimate. Boundary-DtN density identities are smooth-first;
any nonsmooth observation extension is through the separated kernel.

The actual unpaid object after the localization is the signed physical
phase term (21), with its full passive/spent-field correlations and the
remaining optical-subtracted physical error (24). A quantitative
comparison of these terms with A_lambda at an actual lambda is not
established. An upper estimate that fails that comparison is not a
lower bound or a physical obstruction. No actual witness of failure,
new correction, renewal, exact pair or solution of the original CB
problem is claimed.
