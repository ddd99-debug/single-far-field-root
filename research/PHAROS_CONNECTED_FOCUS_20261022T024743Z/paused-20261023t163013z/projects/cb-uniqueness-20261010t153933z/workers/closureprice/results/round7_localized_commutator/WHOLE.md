# Complete closureprice R7 localized actual-source commutator packet

execution_backend: PHAROS. AUTHOR_UNVERIFIED / PARTIAL.
The actual canonical sign and actual failure witness both remain open.
Frozen ac6 output; no native gate or automatic successor.

<!-- BEGIN S.md -->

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

<!-- END S.md -->

<!-- BEGIN P.md -->

# Proof, actual-source localization, and the remaining comparison

execution_backend: PHAROS. AUTHOR_UNVERIFIED / PARTIAL.
This is an internal proof attempt for the whole accompanying statement.
Accepted inputs, at their stated scopes, are ac6edaca56e3ddfa,
affc6ad13adab66d, be009316fe50f7a8, 9c6765dbbdd8695f,
edce6d1507222d53 and 2c98210dc59fde04. Earlier closureprice author
packets are not predecessors. All new arguments needed from them are
rebuilt here. No positive-matrix counterexample is repeated.

## P1. Exact source, quotient, and the fixed gap

The complete native six-root equation is
Z_h=t_h^2 A_n-ik F_h^*F_h, b_h=4pi F_h(-d),
Z_h alpha_h=b_h, U_D=v_h^bg+w_h alpha_h.
Divide the physical lifts by t_h and put c_h=t_h alpha_h. This proves
S(4); the normalized load and Gram are bhat_h and Ghat_h. In particular
there is no extra small t_h multiplying the normalized coefficient
error. The complete column sum cancels the volume forcings. On G_C,
each column is homogeneous and outgoing with its actual aperture trace.
The complete exterior uniqueness from native 9c therefore gives

 U_D=U_C+E_C(nu_bg+sum_j c_h,j mu_h,j).

Subtracting the native comparison field proves S(4)-(5). In S(5),
subtract (A_n-ik G_n)c_n=b_n from the exact normalized equation before
estimating. Since Ghat_h>=g_K I/2 and A_n is real symmetric,
the imaginary part of v^*(A_n-ikGhat_h)v bounds its inverse by
2/(kg_K), with g_K the unchanged native full-Gram margin. Thus
e_c=2(Delta_b+k Delta_G C_c)/(kg_K) is a valid coefficient bound.
Every off-diagonal Gram entry and all three components occur in it.

For a cap A_p,h, subtract L(y_p) inside its integral:

 int_Ap L dmu_h,j-L(y_p)r_pj
   =[mu_h,j(A_p,h)-r_pj]L(y_p)
       +int_Ap [L(y)-L(y_p)]dmu_h,j.

The second term includes the complete zero-mass spread, irrespective of
the complex sign of the measure. Its bound is
a_1(L)d_ap ||mu_h,j|Ap||TV. Sum over caps and over the three columns,
using Euclidean C^3 norm, and include the background bound. This gives
S(22) exactly. Bilinear transposes, not Hermitian adjoints, occur when
a complex source measure is integrated against L.

The current wall and normal segments in S(14)-(16) are outside C.
The old a||f||C0 and gap qualifications in ac6 imply
delta+a f(x0)>15delta/16. The sphere and observer are also outside C.
Consequently O T=K is an identity of complete outgoing solutions.
It invokes no continuation of the moved U_B into its material.

For H close to H0 in the native product norm controlling its full
observations and load evaluation, put
N(H)=-Im(c0^*b(H)), D(H)=k||H^infinity c0||^2. Direct differentiation
of rho=N/D, with rho(H0)=1, gives

 D rho(H0)[Ddel]
  ={-Im(c0^*b(Ddel))
     -2k Re<(H0)^infinity c0,Ddel^infinity c0>}
                     /(k||(H0)^infinity c0||^2).          (P1)

This is r_delta in S(17), including the passive radiation contribution.
The native neighborhood keeps D(H) at least half its positive value at
H0. Differentiating this quotient twice gives finite constants C_rho,1,
C_rho,2 there. Put DeltaH=-s^2 Ddel+Q_n. Taylor's integral identity is

 epsilon_rho=D rho(H0)[Q_n]
       +int_0^1(1-t)D^2rho(H0+t DeltaH)[DeltaH,DeltaH]dt.  (P2)

Hence |epsilon_rho|<=C_rho,1||Q_n||N+
C_rho,2||DeltaH||N^2/2. The linear Q_n term includes its shifted
deletion contribution. Nothing replaces that term by O(s^4).

## P2. Corrected grid and source-relative boundary regularity

Write bar_theta=theta_*+pi, bar_phi=pi. The actual native grid is
theta_i=theta_*+(i+1/2)s, phi_j=(j+1/2)s, and the deleted index is
(n/2-1,n/2-1). Its position is therefore
(bar_theta-s/2,bar_phi-s/2). Separating the unperturbed raw grid,
the deleted raw row, the surviving real perturbations and the actual
feedback row gives S(18), with no approximation.

If F is any C^1 periodic scalar or Banach-valued integrand, then

 s^2[F(bar_theta,bar_phi)-F(bar_theta-s/2,bar_phi-s/2)]
   =(s^3/2)int_0^1(partial_theta+partial_phi)F
                     (bar_theta-us/2,bar_phi-us/2)du.      (P3)

For the full grid take F=J_delta P_C,Ydelta f_delta^T, in the source
norm being estimated; after c0-projection f_delta^T c0=g. Four angular
derivatives give the periodic quadrature bound
C_Q M_4(F)s^4, where
C_Q=(4pi^2)^-1 sum_(m in Z^2, m!=0)|m|^-4 and
M_4(F)=||(1-partial_theta^2-partial_phi^2)^2 F||infinity.
Indeed its Fourier coefficient at l has norm at most
M_4(F)(1+|l|^2)^-2, and the shifted rule retains exactly l=nm;
the shift only multiplies those coefficients by unit scalars. Absolute
summability, obtained by this same bound, justifies the Fourier summation.

Let W_j be the following bound in C^j of a fixed compact collar K_delta
containing Sigma0 and all Y_u(Sigma0), 0<=u<=a:

 ||Q_n c0||Cj(K_delta)<=W_j
  :=(s^3/2)M_j,1+C_Q M_j,4 s^4
                          +(sqrt(2)+C_zeta)k_j,0 s^8.    (P4)

Here M_j,1 is the C^j(K_delta) norm supremum of the derivative in
(P3), M_j,4 the preceding fourth-derivative bound after c0 projection,
k_j,0 bounds the physical source Poisson column in C^j(K_delta), and
C_zeta bounds the native feedback amplitude divided by s^8. The real
row perturbation sum is the already declared native one. Identical
definitions, with the operator norm from C^3, give a bound W_j^col for
the complete three-column Q_n. The same formula in the original source
norm N defines W_N^col. This includes every term required in (P2).

The constants are available from native 9c's complete inverse, local
boundary regularity and the positive housing-to-collar separation.
For example
P_C,y(x)=partial_nu_y Phi_k(x-y)
 -Lambda_C[Phi_k(x-.)|Gamma](y)
for an observer x outside the housing. The smooth separated loads and
all their fixed observer/source derivatives are estimated by the same
complete outgoing inverse. Indexed physical-area columns have the normal
factor from ac6's pullback formula; their integration Jacobian is counted
once in J_delta. These bounds are not an inverse recovery of a boundary
trace from e.

For clarity one can obtain the needed relative constants without
expanding (P2) to high order. The full-grid estimate, one removed row,
and row/feedback bounds give
||H_n-H0||C3->Cj(K_delta)<=D_j s^2 for s<=1, with a positive
D_j formed from C_Q M_j,4, k_j,0 and the bounded row/feedback masses.
The quotient derivative gives |rho-1|<=C_rho,1 D_N s^2.
Consequently

 ||E_C g-rho H_n c0||Cj(K_delta)<=s^2 A_j,               (P5)

where, for example,
A_j=C_rho,1 D_N||E_C g||Cj+(5sqrt(2)/4)D_j,
using the native rho<5/4. This coarser s^2 estimate includes (P3);
it does not assert an s^4 remainder after removal of the reference row.

Repeat the cap calculation of P1 in C^j(K_delta). If K_0^+,K_1^+,H_K
are the positive native observer constants in Eplus, take
L_j=max(1,k_j,0/K_0^+,k_j,1/K_1^+,H_j/H_K), with
H_j=k_j,0 sum_p |r_p|. Then
||E_C eta_h||Cj(K_delta)<=L_j Eplus. Thus Sfield=W0-U_D obeys

 ||Sfield||Cj(K_delta)<=s^2 A_j+L_j Eplus.                (P6)

The exact normal integral for W0(Y_a x0), whose value at Sigma0 is zero,
bounds its C^j pullback by C_W,j a. Use (6), the actual fixed graph
coordinate bounds, and the estimate e>=c_*s^2ell. For example a valid
constant is

 Z_j=C_chart,j/c_* [A_j/ell+L_j min(eta_angle/32,1/64)
                    +C_W,j(1+eta_angle/16)/(4v0)].        (P7)

C_chart,j includes the finite covariant/coordinate transformations of
the actual wall; the map derivatives needed to form those transformations
are included at their proper orders. This proves ||z||Cj<=Z_j e.
Neither n nor h is changed for a new j. Constants can be large, but
they are constructed from source and forward bounds, not from an
unknown trace divided by its observed norm.

## P3. Complete kernel and the r^4 near-diagonal estimate

As a real map, S_lambda at a point with vector qvec has matrix
qvec qvec^T/(|q|sqrt(|q|^2+lambda^2)). Its eigenvalues are
b_lambda and zero, so ||S||<=1. At q!=0 differentiation of
S=b_lambda P_omega gives
|d b_lambda|<=|dq|/lambda and
b_lambda||dP_omega||<=2|dq|/lambda. The map of qvec is therefore
3/lambda-Lipschitz: integrate its derivative along a straight segment
in R^2, splitting once at zero if needed, and use continuity at zero.
Along a shortest wall geodesic this gives ||S_y-S_x||<=L d(x,y).

The separated Poisson map from L^2(Sigma;C) to X is bounded. Its real
adjoint product has kernel Kvec(x,y) and is self-adjoint and positive.
Expanding [S,[S,O^*O]]=S^2O^*O-2SO^*OS+O^*OS^2 proves S(8).
No implication about its sign is taken from this identity.

Let A=S_x, Delta=S_y-S_x, alpha=Re K_B(x,y), beta=Im K_B(x,y),
and let U=zvec(x), V=zvec(y). The alpha part of D_lambda is

 alpha([Delta,A]+Delta^2).                              (P8)

Since A and Delta are symmetric, [Delta,A] is antisymmetric, and
U^T[Delta,A]U=0. The beta part is

 beta{A^2J-2AJA+JA^2-2AJDelta
                             +J(A Delta+Delta A+Delta^2)}. (P9)

For A=b_lambda P with P a rank-one real orthogonal projection,
PJP=0 and PJ+JP=J, hence the first three terms in braces equal
b_lambda(x)^2 J. This too is antisymmetric.

The exact diagonal K_B(x,x)=||p_x||X^2 is real. Therefore
|alpha|<=P_0^2 and |beta|<=P_0 P_1 d(x,y), by integration of the
kernel derivative along a shortest geodesic. Also
|U|,|V|<=Z_0 e, |V-U|<=Z_1 e d(x,y).
Use V-U in the two antisymmetric pairings. The remaining terms have
norm at most ||Delta||^2 or 4||Delta||+||Delta||^2 as appropriate.
For d<=r_geo this yields precisely

 |U^T D_lambda(x,y)V|<=M_lambda e^2 d(x,y)^2.             (P10)

Finally, for each x,
int_(d<=r) d(x,y)^2 dS_y<=r^2 area(B_Sigma(x,r))<=C_area r^4.
Integrate over x and include the factor 1/2 from S(8). This proves
S(10). The proof uses the actual source regularity (P7), not arbitrary
uncontrolled L^2 boundary data. Its local cancellation survives q=0
because it used the Lipschitz matrix S, not a differentiated phase.

## P4. Exact phase decomposition and the regularization part

Native fact 2c applies to the actual smooth sound-soft outer body B
with the prescribed unit plane and its complete exterior. Its part 3
gives area{|q|<=t}<=C_q t^b: use any one phase in that part, since
{|q|<=t} is contained in the corresponding imaginary-component sublevel
set. This also proves that q=0 has area zero. No class-uniform version
of that estimate is used.

In the moving real frame omega, the kernels of O^*O are Ktilde.
P_lambda z=omega b_lambda^2 u and S_lambda z=omega b_lambda u.
Thus

 Pi_lambda=int int b_lambda(y)^2[
               K_R(x,y)u(x)u(y)+K_I(x,y)v(x)u(y)].        (P11)

The square in S(7) is
int int b_lambda(x)b_lambda(y)K_R(x,y)u(x)u(y).
Symmetrize the first term of (P11) in x,y. The same calculation with
any symmetric cutoff gives S(11). This derivation neither rotates the
observer norm nor deletes its imaginary part.

Put d_beta=1-b_lambda. Since d_beta>=0,
(b_lambda(x)-b_lambda(y))^2<=(d_beta(x)^2+d_beta(y)^2).
Moreover d_beta<=1 and d_beta<=lambda^2/(2|q|^2) when q!=0.
Consequently

 int d_beta^2 |u|<=Z_0e[C_q t^b+area(Sigma)lambda^4/(4t^4)].

Use |Ktilde|<=P_0^2 and int|u|<=area(Sigma)Z_0e. This proves S(12).
Taking t=lambda^(4/(b+4)) for sufficiently small lambda, so that
t<=t_q, gives an explicit rate O(lambda^(4b/(b+4)))e^2. These units
are fixed throughout; a fixed reference unit can equivalently be
inserted into t and lambda.

For the phase term use 1-b_lambda^2<=min(1,lambda^2/|q|^2).
The same split gives the error printed after S(13), of order
lambda^(2b/(b+2))e^2 with t=lambda^(2/(b+2)). The estimate

 ||O S_lambda z-O(omega u)||X
 <=P_0 Z_0e[C_q t^b+area(Sigma)lambda^2/(2t^2)]           (P12)

follows by the triangle inequality for the separated kernel. These
arguments are first identities for bounded measurable functions, via
the kernel integral; no DtN is applied to omega u at its possible
singular phase coordinates. All original densities for finite lambda
and all physical fields in the construction are smooth.

## P5. The real source tail and the actual passive trace

Away from ybar on Gamma, the Poisson column P_C,ybar has zero smooth
Dirichlet trace. For d0(x0)>=r, the whole normal segment in S(14) stays
off its boundary pole. The fundamental theorem of calculus gives

 Re tau(Y_a x0)=t(x0)int_0^1 partial_nu0 Re P_C,ybar
                      (Y_delta x0+u t(x0)nu0)du.         (P13)

Its absolute value is at most t_max N(r). On the complementary patch
use d0<=r without estimating the column by a point mass. Splitting
the exact moment M_1 proves (14). This is why the off-patch term is
present even though the housing source itself is a Dirac mass.

The quantities C_B,C_C in (16) are supplied by the complete fixed-domain
pullback and boundary estimates of ac6/9c on the already used compact
outer paths: respectively compare B_a with B0 and C_delta with B0.
Their proofs differentiate the full coefficients, invert the full
outgoing operator, and then use local boundary estimates for scalar
conormals. No h-uniform inverse of the drilled inner material is
claimed. The current dot product/normal conversions are inside C_B.

At the source point the exact Taylor integral for W0 gives
g(ybar)=-delta q0(xbar)+epsilon_g with |epsilon_g|<=C_g delta^2.
At x=Y_a x0, Im(conjugate(omega(x))q(x))=0. Therefore

 |Im(conjugate(omega(x))g(ybar))|
 <=delta Q_1^0 d0(x0)+delta C_B a+C_g delta^2.            (P14)

Separate tau into real and imaginary parts, multiply by Jbar and
integrate. This proves the first estimate in (16), once M_I is bounded
as in P6. It does not assume a fixed phase for the actual q.

Next E_Cg=W0-U_C wherever the old continuation W0 is defined outside C.
The outgoing difference has trace g and the same full exterior solution
by uniqueness. On the specified normal segments, Taylor integrals give

 W0(Y_a x0)=a f q0+a^2 f^2 int_0^1(1-u)
                     partial_nu0^2W0(x0+uafnu0)du,
 U_C(Y_a x0)=t(x0)q_C(Y_delta x0)
           +t(x0)^2 int_0^1(1-u)partial_nu0^2U_C
                      (Y_delta x0+ut(x0)nu0)du.          (P15)

Subtract these expressions, add and subtract t(x0)q0, and use
a f-t=-delta. The leading term of g_src is -delta q0, and its
remainder is bounded by
t_max C_C delta+t_max^2 M_C,2/2+a^2W_2.
Its phase perpendicular to current q is bounded by this expression
plus delta C_B a. The same calculation for W0 gives the last bound
in (16). Every bound uses physical area on Sigma.

## P6. Exact radiation formula for the imaginary Poisson tail

This step is derived from the accepted complete Green/FF4 mechanism,
not imported from a finite observation-sphere approximation. Let
G_C(x,y)=Phi_k(x-y)-E_C[Phi_k(x-.)|Gamma](y) be the symmetric outgoing
Dirichlet Green function. It solves
(Delta_y+k^2)G_C(x,y)=-delta_x(y). For distinct exterior x,y apply
the second Green identity to G_C(x,.) and conjugate(G_C(y,.)) on the
exterior, with small balls removed about their poles and then sent to
zero. The housing term is zero. The source terms give
G_C(x,y)-conjugate(G_C(x,y)). The outer sphere term, using the FF4
normalization, tends to

 (2ik/(16pi^2)) int_S2 F_Gx(omega')conjugate(F_Gy(omega'))domega'.

Thus
Im G_C(x,y)=kappa int F_Gx conjugate(F_Gy).
The separated far-field Green representation from native 9c identifies
F_Gx(omega')=U_C^(-omega')(x). All sphere modes are retained.
The identity also implies that this Hermitian integral is real.

Differentiate in the material normal at y on Gamma. Smooth boundary
regularity for these indexed test fields, and their full uniform
omega' bounds, justify that limit. The left side becomes
Im P_C,y(x), with the physical-area column and no second area factor.
The right side becomes S(15). This also explains directly why its
imaginary part has no boundary delta singularity: its housing trace in
x is zero and its derivative is a smooth integral of complete test
fields. In particular this formula is valid even as x approaches the
same housing point; the singular real Poisson part has already canceled.

Since U_C^(-omega') vanishes on Gamma,

 U_C^(-omega')(Y_a x0)=t(x0)int_0^1 partial_nu0
       U_C^(-omega')(Y_delta x0+ut(x0)nu0)du.

Cauchy-Schwarz in omega' and the stated G_1,Q_bar give S(15)'s M_I
bound. All relevant test loads exp(-ik omega'.x) and their fixed
derivatives are bounded on the compact truncated exterior; native
9c/ac6's complete inverse and boundary regularity bound G_1,Q_bar.
This is a mathematical kernel representation. It does not change the
single physical incident plane producing z, q, c_h or eta_h.

## P7. Both source slots, all errors, and the same optical subtraction

Combine H0c0=E_Cg, (3), and W0=U_C+E_Cg to obtain exactly

 z_n=(1-rho)g_src+rho s^2 d_src-rho Tr(Q_n c0)-W0|Sigma.

With (P2) and (P15) this is S(20). For each j a direct full price for
its error is

 ||epsilon_z||Cj(Sigma)
 <=s^2|rho-1|||d_src||Cj+|epsilon_rho|||g_src||Cj
       +|rho|C_chart,j W_j+a^2 W_j^W+C_chart,j L_j Eplus, (P16)

where W_j^W bounds the exact w2/a^2 Taylor integral and its pullback
derivatives. The constants of (P16) are finite and independent of a
new n or h choice; they are not asserted to meet a new relative budget.
Both (P4) and (P2) contain the shifted-deletion s^3 term.

Define, for real traces u_v=Re(conjugate(omega)v),
v_v=Im(conjugate(omega)v), the bilinear phase form
B_phase(v,w)=int int K_I(x,y)v_v(x)u_w(y). Then the EXACT expansion is

 J_phase=s^4 B_phase(zeta,zeta)
      +s^2[B_phase(zeta,epsilon_z)+B_phase(epsilon_z,zeta)]
      +B_phase(epsilon_z,epsilon_z).                    (P17)

The identical expansion holds with a symmetric spatial cutoff. Also

 A_lambda=s^4||O S_lambda zeta||X^2
  +2s^2(O S_lambda zeta,O S_lambda epsilon_z)_R
                             +||O S_lambda epsilon_z||X^2. (P18)

These expansions establish the exact same s^4 scale in S(21). They do
not treat the leading passive factor, the spent path or a/s^2 as free
parameters. The formulas remain true at the one old positive h. In
particular, calling epsilon_z small without its full price (P16) would
not settle the leading sign even if its errors were negligible.

For completeness reconstruct the optical identity of the comparison
field without assigning it a fictitious wall. Native edce/be009 give,
for V=E_C u and smooth complex u,

 int_Gamma u conjugate(q_C)dS
       =F_V(d)-2i kappa<F_C,F_V>_L2,
 int_Gamma u q_C dS=4pi V^infinity(-d).                 (P19)

For atomic u approximate by smooth physical-area bumps. Both identities
pass through their smooth separated far-field kernels and smooth q_C.
No product of two singular traces or Dirac DtN energy is formed.
For V_n=H_n c0, the native measures mu_n,j are real. Hence
int conjugate(sum_j c0,j mu_n,j)q_C=c0^* b_n. Taking imaginary parts
in (P19) gives

 Im F_Vn(d)-2kappa Re<F_C,F_Vn>=-Im(c0^* b_n).

The real rho in (3) therefore satisfies
rho[-Im(c0^*b_n)]=kappa rho^2||F_Vn||_L2^2.
The actual U_C obeys Im F_C(d)=kappa||F_C||_L2^2. Expanding
F_n=F_C+rho F_Vn proves this same optical identity for F_n.
Subtract it from the actual identity for F_D=F_n+F_r to get (23).

Pointwise P_lambda and I-P_lambda are real contractions. Their
transpose on the scalar kernel w_R produces chi_R^P,chi_R^D in S(24),
so |chi_R^D|<=|w_R|. Fubini gives
(v_R,D_lambda T eta_h)_R=Re I(A_R^D).
Every source derivative differentiates tau_y only, so

 ||D_y^j A_R^D||infinity
 <=sup_y int_Sigma ||p_x||X |D_y^j tau_y(x)|dS_x.         (P20)

These prices are uniform in lambda. They are not profile derivatives
on Sigma. Since z=z_n-T eta_h, the first equality in (24) follows by
Pi=e^2-(R,D_lambda z)_R and then subtracting alpha l_n. Taking absolute
values with (22)-(23) proves its final bound, including the quadratic
kappa Eplus^2. Alpha=0 shows that this price is no worse than the old
one. No strict improvement is asserted. The linear moment in (24)
keeps (5), so it retains the third coefficient and every mass/spread.

## P8. Honest comparison at the old instance and failed sign attempts

Here is the complete positive localization price actually produced by
P5-P6. Denote the three right sides of (16) by D_perp,G_perp,W_perp.
Let W_0^Sigma=C_chart,0 W_0 from (P4). Then

 p_perp(z)<= |rho|s^2 D_perp+|1-rho|G_perp
       +|rho|area(Sigma)W_0^Sigma+W_perp
       +area(Sigma)C_chart,0 L_0 Eplus.                  (P21)

Divide this stated upper bound by the ALREADY PAID c_*s^2ell from (6),
and call the result B_loc. This defines a positive source/forward
constant, not a constant obtained by dividing an unknown trace by e.
Its dependence on the old n,h and on the source-patch radius r is fully
displayed. In particular it contains

 |rho|Jbar delta Q_1^0
 [rM_0+diam(Sigma0)t_max area(Sigma)N(r)]/(c_*ell),        (P22)

as well as the full imaginary-kernel term
|rho|Jbar|g(ybar)| kappa t_max area(Sigma)G_1 Q_bar/(c_*ell),
the passive G_perp term, the spent-field term, and the exact s^3/s^4/s^8
and positive-h error terms of (P21). These are the physical source
terms that survive the localization bound. No chosen value of r is
proved to make their sum small enough at the frozen instance.

To record an honest comparison with the square, put
T=O(i omega v), H=O(omega u). Then R=H+T, ||T||X<=P_0 B_loc e,
J_phase=(T,H)_R and ||H||X>=e-||T||X. The exact regularized comparison
is additionally priced by (P12) and S(12). IF P_0 B_loc<1, the bound
would give
||H||X/e>=1-P_0 B_loc and
|J_phase|/||H||X^2<=P_0 B_loc/(1-P_0 B_loc).
This is ONLY an audit of what the computed upper certificate would
need to pay. It is not a new assumption or the advertised advance.
No such strict comparison is derived from the old qualifications.
When P_0 B_loc>=1, the same bound supplies no positive lower bound for
the square. One cannot use it to divide by a supposedly known positive
constant. In particular A_lambda is nonnegative; this packet does not
establish a quantitative positive lower bound for it at a chosen lambda.

Two direct attempts can now be assessed without generic matrix algebra:

1. Localize the actual double commutator in wall-pair distance. The
   source-relative C^1 estimate really pays the near term as r^4e^2.
   The complement still contains the actual separated phase product
   in (21). Shrinking r shrinks the controlled piece, not that complement.
   The amplitude-difference part can be made small by (12), but the
   limiting (13) has no extra lambda factor.
2. Localize the actual housing point source before observing it. The
   complete Green identity prices its imaginary tail and the fundamental
   theorem of calculus prices its real off-patch tail. The same estimates
   price the passive and spent traces in (16). At the frozen delta their
   comparison is exactly (P21)-(P22), and is not paid by (6). Its leading
   signed value is (21), with source order s^4 just like (P18).

The fixed original-f angle from ac6 is a pairing of R with a different
complete observation. It supplies e>0 and its own paid descent, but none
of its inequalities identifies (21) with that angle. The exact physical
optical subtraction removes one specified component of eta_h; it leaves
the linear source moment (24) and does not change the leading phase
coefficient in (21).

We also tested whether this analysis supplied an actual failure witness:
it does not determine the sign of (21), and none of the positive prices
is a lower bound for its magnitude. A vanishing or favorable weighted
phase is consistent with the recorded estimates. Replacing the physical
source or incident wave to manufacture a negative example is forbidden
and was not done. Thus the witness test is INCONCLUSIVE, not refuted.
No general physical obstruction follows from either failed comparison.

Further unsigned refinement of this same localization certificate is
not recommended without new actual source information. A useful further
step would have to value the signed leading phase (including its linked
passive/spent terms) or the optical-subtracted physical moment at the old
parameters. This is a task recommendation, not an automatic successor.

## P9. Correct derivative orders and split-only second variation

For fixed j, put Q_j=||q||Cj, let D_j bound the order-j derivatives of
|q|^2 through their finite product sums, and set
V_0(lambda)=lambda^-2,
V_j(lambda)=lambda^-2 sum_(r=1)^j binom(j,r)D_r V_(j-r)(lambda).
Differentiating d_lambda d_lambda^-1=1 proves these reciprocal bounds.
With N_j=sum_(r=0)^j binom(j,r)Z_r Q_(j-r), a valid B_j(lambda) is
the finite-atlas maximum of
sum_(r=0)^l binom(l,r)N_r V_(l-r)(lambda), 0<=l<=j,
including the covariant/coordinate factors. This proves the profile
bound in S6 and retains all rational q derivatives.

Extend m_lambda nu_B by a fixed cutoff in a current-wall collar smaller
than one quarter of its reach and one quarter of its distance to D.
For a hypothetical multiplier t_trial, the global map I+t_trial V is
invertible if |t_trial|||DV||infinity<1/2, and separation persists if
|t_trial|||V||infinity<gap/4. Higher inverse derivatives follow by
differentiating Phi o Phi^-1=I, multiplying the highest derivative by
(I+t_trial DV)^-1 and retaining all lower terms. A C^j displacement/
inverse bound uses map C^j and the C^1 reserve. The formula
nu_new=D Phi^-T nu/|D Phi^-T nu| and the area formula
det(D Phi)|D Phi^-T nu| depend on one map derivative, so C^j normals/
area need C^(j+1) map/profile data. Curvature differentiates the normal
once more and needs C^(j+2). The actual field and conormal prices use
their additional boundary regularity orders from native 9c. The old
C^6 response chart reserve is a separate inequality, not supplied by
small lambda or by a dual-source estimate. No t_trial is selected.

For precision about the inherited R4 terminology, along the OLD path
write the pulled phase density as j(u)=j^S(u)+j^W(u), where
Sfield=W0-U_D is fixed, and the second summand is the contribution of
-W0|Sigma_u. Let K_u denote the full changed observer/phase-density
map specified in S6, defined first on smooth densities. With
H0=div_Sigma0 nu0, the full first conormal derivative is
q1=-Lambda_0(q0 f)-H0 f q0 by native 9c's actual shape formula.
The old Dirichlet condition and its tangential derivatives imply
partial_nu0^2 W0=-H0 q0 at Sigma0. Hence
W0(Y_u)=u f q0-u^2 H0 f^2 q0/2+O(u^3),
q_u(Y_u)=q0+u q1+O(u^2), and J_area,u=1+u H0 f+O(u^2).
In -J_area,u Im(W0(Y_u) conjugate(q_u(Y_u))), the order-u product
and the curvature-only order-u^2 products are real. The remaining
order-u^2 coefficient is -f Im(q0 conjugate(q1)), which equals
-f Im(conjugate(q0)Lambda_0(q0 f)). Thus j^W(0)=0, (j^W)'(0)=0 and
(j^W)''(0)/2=c_f^W=-f Im(conjugate(q0)Lambda_0(q0 f)).
For the source part, set j_0=j^S(0), C_f(z_0)=(j^S)'(0),
and T^S(u)=K_u j^S(u). The product rule, with every area and Poisson
derivative inside K_u, gives exactly

 (K_u j(u))''|0/2
  =K_0 c_f^W+[K_0''j_0+2K_0'C_f(z_0)+K_0(j^S)''(0)]/2.

This defines the terms mentioned in S6 and shows why the old-field
coefficient is only a split contribution. No nonvanishing of the total
coefficient is used here. Any DtN form of K'_u is first an identity on
smooth j, involving -f Lambda_u, the rational-q derivative and the
physical-area derivative. An extension to rough densities is by the
complete separated observer kernel after those terms are combined;
it is not an L^1 boundary DtN assertion. This incorporates all three
PRICE4 review corrections without changing the preserved old packets.

## P10. Status

The result is a source-specific localization calculation and a precise
failed comparison, at one already qualified output. The requested
positive canonical sign and the alternative actual source witness are
both open. There is no mathematical computation, new seed, physical
step, native submission, actor, Goal operation or automatic successor.
All new mathematics remains within this one author proof attempt.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->

# R7 result: localization pays the local commutator, not the actual sign

execution_backend: PHAROS. AUTHOR_UNVERIFIED / PARTIAL.
The requested domination of the signed commutator by its nonnegative
square is still unproved at the frozen ac6 output. No actual source
witness of failure was found. The proof does not infer an obstruction
from an unsuccessful upper estimate.

The new calculation uses the actual full Cartesian/FF4 observer kernel
and the complete source-relative C^1 bound. Antisymmetry cancels the
first-order near-diagonal contributions, giving

 |C_lambda,near(r)| <= C_lambda r^4 e^2

at every fixed lambda. This is a localization estimate for the physical
source, with an explicit constant in S(9), not another positive-matrix
argument. The amplitude-difference part of the remaining commutator
vanishes with regularization, by the actual-q sublevel bound. The part
that remains is the full phase coupling

 J_phase=(O(i omega v),O(omega u))_R,
 omega=q/|q|, z=omega(u+i v).

The point-source calculation then separates its real off-patch Poisson
tail from its imaginary radiative tail. The latter is identified exactly
through the complete Green/FF4 identity, with all mathematical test
directions integrated. The passive source and the already spent outer
displacement are priced with the same current q and physical area.

The precise still unvalued LEADING term is S(21):

 s^4 int int_(d(x,y)>r) Im(conj(omega(x))K_B(x,y)omega(y))
                  Im(conj(omega(x))zeta(x))
                  Re(conj(omega(y))zeta(y)) dS_y dS_x,

 zeta=Jbar g(ybar)tau_ybar+r_delta(E_Cg)|Sigma
                              -(a/s^2)(f q0) o Y_a^-1.

It has the same source factor s^4 as the nonnegative square. Its actual
sign could be favorable, zero or unfavorable; this work does not choose
between them. The real off-patch tail and full radiative tail occur in
this coefficient, along with linked passive/spent cross terms. They
cannot be discarded just because the housing source is concentrated.

P8 compares the complete localization price B_loc to the old lower
bound e>=c_*s^2ell. It does not establish a useful lower bound for
A_lambda or a strict relative commutator bound. The original ac6
qualifications do not contain the newly derived tail constants. A new
delta, n or h was not chosen to force the comparison.

The corrected shifted-deletion O(s^3) contribution occurs explicitly in
the grid and in the linked quotient remainder. All three coefficients,
the full Gram, original load, aperture spreads, background and six roots
remain. The R6 identity Re I(l_n)=kappa||F_r||^2 is rederived, and its
quadratic error price is retained together with the remaining linear
source moment. Neither is substituted for the leading phase estimate.

The PRICE4 corrections are incorporated: C^j normals/area use C^(j+1)
maps/profiles, curvature uses C^(j+2); the old-field quadratic coefficient
is only a split contribution; DtN density formulas are smooth-first,
with rough observation extensions through the separated kernel.

Route worth continuing: **uncertain**. Further unsigned localization
using these same bounds is not recommended. Useful further work would
need a signed estimate of the displayed actual leading phase and its
optical-subtracted physical error, or an actual physical witness. No
automatic successor, native submission or physical update is launched.

<!-- END RESULT.md -->

<!-- BEGIN COST_SOURCE_LEDGER.md -->

# Complete source, localization and geometry cost ledger

execution_backend: PHAROS. AUTHOR_UNVERIFIED.
All quantities refer to the one old ac6 first output. Finite constants
are not automatically small compared with the original residual.

| Quantity | Source/definition | Paid scope and unresolved comparison |
|---|---|---|
| k,d,p | Preassigned k,d; p=exp(ikd.x), coefficient one | Unchanged physical experiment |
| X,Yplus | Exact annular Cartesian H^2 plus covariant H^2 full FF4 | No mode, derivative or norm-weight deletion |
| B0,C_delta,D,B_a | Native ac6/affc complete materials and executed first path | Same n,h,rows,routes,roots,f,delta,a; positive gap >15delta/16 |
| c_h | (A_n-ikGhat_h)^-1 bhat_h | All three components; complete original-plane load and Gram |
| delta c | S(5) | No extra t_h after normalization; no independent replacement coefficient |
| eta_h | S(4) | Background, all complex masses and zero-mass spreads |
| e_mass,d_ap,M_TV | Native aperture mass/diameter/TV moduli | No TV convergence to Dirac measures assumed |
| e_H | sqrt(3)(K_0^+ e_mass+K_1^+ d_ap M_TV) | Complete physical Yplus column error |
| Delta_b | C_emb e_H | Full FF4 point evaluation at -d, including finite vector factor |
| Delta_G | (2F_*+e_H/(4pi))e_H/(4pi) | Full radiation Gram; F_* bounds H_n^infinity in the native source box |
| e_c | 2(Delta_b+k Delta_G C_c)/(kg_K) | Old Delta_G<=g_K/2; C_c bounds c_n in that same box |
| Eplus | C_bg K_0^+ h^3+e_H C_c+(H_K+e_H)e_c | Already bounded by s^2ell min(eta_angle/32,1/64); no new h |
| K_0^+,K_1^+,H_K | Native Yplus kernel/source-derivative/column bounds | Positive reference constants in the transfer to the collar |
| Q_n | S(18) | Entire shifted grid, actual deletion, surviving row perturbations and feedback |
| Shifted deletion | S(19), P(3) | Exact signed s^3 integral; present in all refined grid estimates |
| W_j,W_j^col,W_N^col | P(4) in trace/column/native product norms | s^3 derivative+s^4 quadrature+s^8 row/feedback; not an s^4-only remainder |
| r_delta,epsilon_rho | P(1)-(2) | Both load and radiation denominator differentiated; Q_n enters linearly |
| L_j | Ratios of positive complete source-kernel bounds, P2 | Transfers Eplus to C^j collar; not proved to meet a new small relative budget |
| Z_j | P(7) | All fixed-order actual source-relative traces; no inverse observation recovery |
| P_0,P_1 | Supremum of actual full-X Poisson columns and source tangential derivative | Complete outer inverse and positive observer separation |
| L=3||nabla q||/lambda | Lipschitz bound for S_lambda | May diverge as lambda decreases; no differentiability at zeros required |
| C_lambda,near(r) | S(9)-(10) | Explicit O(r^4 e^2) at fixed lambda; far pairs retained |
| C_q,b,t_q | Actual q sublevel constants from accepted 2c, part 3 | Fixed-body constants only; used to price regularization, not ordinary control invertibility |
| Amplitude commutator | S(12) | Goes to zero with lambda; does not remove the phase term |
| J_phase | S(13), P(17) | Exact full signed phase coupling; sign unvalued |
| M_0,M_1,N(r) | Actual real point-Poisson column, S(14) | Near lobe and full off-patch tail; no compact support assumption |
| M_I,G_1,Q_bar | Exact imaginary-Poisson identity, S(15) | Full radiation/test sphere and actual housing inverse; no new physical illumination |
| D_perp,G_perp,W_perp | Right sides of S(16) | Linked point/passive/spent phase bounds; current conormal and area |
| zeta,epsilon_z | S(20), P(16) | Exact leading/spent decomposition; all mixed errors retained |
| Leading commutator scale | S(21), P(17)-(18) | Same s^4 as the leading square; no sign or nonzero lower bound inferred |
| B_loc | P(21) divided by old c_*s^2ell | Honest comparison in the existing scale; no strict domination proved |
| l_n,I(l_n) | S(22)-(24), P7 | Exact optical moment of SAME finite-model/physical error is quadratic |
| I(A_R^D-alpha l_n) | Exact full Schur/mass/spread expression S(22) | Remaining LINEAR source moment; uniform source derivatives do not pay it automatically |
| m_lambda,B_j(lambda) | Smooth canonical real profile; reciprocal/product recursion P9 | All rational-q derivatives and fixed atlas costs; can grow for small lambda |
| Trial displacement/inverse C^j | Fixed current collar extension and inverse identity | Needs C^j profile data plus C^1 invertibility reserve; no trial selected |
| Trial normals/physical area C^j | D Phi^-T normal and determinant formulas | Needs C^(j+1) maps/profiles; this corrects the prior author order wording |
| Trial curvature C^j | Derivative of normal | Needs C^(j+2) maps/profiles |
| Field/conormal prices | Complete fixed-domain elliptic estimates | Their additional boundary orders are retained; no field bound is silently a height bound |
| Old-field c_f^W,T_2^W | P9, split only | Not the total second derivative; all source/kernel cross terms retained |
| DtN density domains | Smooth actual densities first | Any rough-density observation extension is through the separated complete kernel |

K_0^+,K_1^+,F_*,H_K,C_bg,C_c,g_K are the already declared positive
native source-box constants; enlarging a displayed comparison constant
does not imply that old h meets a stricter inequality. The signed formulas
are prior to every triangle inequality in this ledger.

Diagnostic lambda, wall-pair radius r and source-patch radius r can be
varied independently; if used simultaneously they are two independent
positive localization parameters despite the common letter in their
separate sections. Neither is a physical radius change. The algebraic
alpha is an optical source-kernel subtraction, not a control. No trial
step is executed and no future recurrence is asserted.

<!-- END COST_SOURCE_LEDGER.md -->

<!-- BEGIN PARAMETER_LEDGER.json -->

{
  "execution_backend": "PHAROS",
  "status": "AUTHOR_UNVERIFIED_PARTIAL",
  "frozen_order": [
    "preassigned k,d and sole coefficient-one plane",
    "B0,W0,phase point theta_*,once-selected real polynomial f",
    "delta,full Ldel,ell,eta_angle,outer constants and old e_star",
    "finite even n,all real rows,feedback,routes and real symmetric A_n",
    "positive h,all six roots,complete D",
    "already executed amplitude a,current B,Sigma,q and physical observer"
  ],
  "diagnostic_parameters": [
    {"name":"lambda","range":"positive","role":"smooth canonical regularization; no geometry change"},
    {"name":"r_pair","range":"0<r_pair<=r_geo","role":"distance between two current-wall points in S10"},
    {"name":"r_source","range":"positive off-diagonal source patch radius","role":"real Poisson first moment in S14"},
    {"name":"t_sublevel","range":"0<t_sublevel<=t_q","role":"actual-q sublevel split"},
    {"name":"alpha","range":"real","role":"exact subtraction of the same optical source kernel"}
  ],
  "already_paid": [
    "e>=c_* s^2 ell, c_*=(47/64)(1-eta_angle/16)",
    "Eplus<=s^2 ell min(eta_angle/32,1/64)",
    "a<=e0/(4v0), e0<=s^2ell(1+eta_angle/16)",
    "current wall-to-housing gap>15delta/16",
    "complete full-root source,geometry and inverse qualifications"
  ],
  "not_paid": [
    "a useful positive lower bound for A_lambda at a chosen lambda",
    "domination of the actual separated leading phase term by A_lambda",
    "strict comparison of B_loc with the old residual scale",
    "relative size of the remaining optical-subtracted linear source moment",
    "nonlinear physical affordability and return of m_lambda"
  ],
  "corrected_orders": {
    "displacement_inverse_Cj":"map/profile Cj plus C1 invertibility reserve",
    "normal_area_Cj":"map/profile C(j+1)",
    "curvature_Cj":"map/profile C(j+2)",
    "field_conormal":"additional boundary orders of full elliptic estimate retained"
  },
  "physical_step": null,
  "new_seed_selection": false,
  "uniform_renewal": false,
  "actual_failure_witness": false,
  "automatic_successor": false
}

<!-- END PARAMETER_LEDGER.json -->

<!-- BEGIN SOURCE_LEDGER.md -->

# Sources, reading scope and dependency status

execution_backend: PHAROS. New mathematics is AUTHOR_UNVERIFIED.
No native verification was requested or run.

## Controlling material

TASK.md was read first and again after the mathematical draft. It freezes
the actual ac6 first output, requests a commutator/source-localization
analysis with a genuine comparison, and forbids a gate, new actors/Goal
operations, new seed selection and an automatic successor. Its bounded
return rule controls over the general free-continuation clause.

The fixed PROBLEM.md was read completely. The current headers of
OPERATOR.md (through line 65) and expert_guidance/GUIDANCE.md (through
line 80) were read; historical contradictory controls are not applied.
PARALLEL24_COMMON.md and INTERFACE.md were read in a combined call;
the returned display included their current controlling sections and
interface, with later inherited interface material partly truncated.
The complete pinned PHAROS_LONG_TERM_TASK.md was read. SOURCE_INDEX.md
was consulted at its source-table/entry sections; its long historical
hash inventory was not a proof input. READING_LEDGER.json was read in
full to preserve its retrieval-versus-proof-reading distinctions.

The complete DUAL_PRICE_RETURNS_1320.md and complete
PRICE4_WHOLE_ADVICE.md were read from the current activation. Their
three derivative/split/domain corrections are rebuilt in this packet.
The underlying helper's claimed full historical reading is attributed
to that helper; it is not adopted as this worker's reading or correctness
certificate. The separate R4 repair task was not duplicated.

## Accepted mathematical inputs

Fresh fact_get(with_proof=true) retrieved all six IDs below. The five
earlier native S/P captures were compared byte-for-byte against the
fresh native strings; all ten differ only by one final LF. The existing
2c statement likewise differs only by one final LF. See
NATIVE_READBACK.json. These are integrity checks, not full reread claims.

| fact_id | Carrying use | Substantive reading in this round |
|---|---|---|
| ac6edaca56e3ddfa | Frozen output, exact f/path, full-X lower residual and old budget, complete outer forward costs | S through first qualification and remaining scope recalled from R6; P sections 0-2.3 read, later source/cost restrictions checked through the preserved R6 reconstruction and fresh native binding |
| affc6ad13adab66d | Complete finite source, shifted deleted node, passive quotient, positive-h mass/Gram/load/background moduli | Full native object retrieved/bound; relevant exact formulas reconstructed in P1-P2, consistent with the R6 signed-deletion audit; no claim of a fresh line-by-line reread of its whole proof |
| be009316fe50f7a8 | Original torus continuation, actual source, bilinear reciprocity and linked plane load | Fresh S/P retrieved/bound; exact reciprocity statement consumed at P7, with source scope retained |
| 9c6765dbbdd8695f | Complete exterior inverse, physical Poisson/Green kernel, smooth separated kernel, full conormal/shape mechanism | P Part I sections 2-3 read directly, including normal sign, full FF4 kernel and imaginary DtN identity; shape scope checked against native/ac6 and the whole PRICE4 review |
| edce6d1507222d53 | Complete outgoing Green/FF4 normalization and actual optical identity | Fresh S/P retrieved/bound; paired Green formulas reconstructed in P6-P7 at their original normal/incident scope |
| 2c98210dc59fde04 | Actual fixed-q sublevel bound; area-zero q zero set | Complete S read; P section 6 read in full. Only its part 3 is a predecessor here |

The 9c generic transversality conclusion, 2c's loop/phase-current
classification, deep continuation and other conditional geometry
results are not used. All mathematical test directions in P6 are the
complete kernel representation supplied by 9c, not additional physical
incident data.

## Shared memory and preserved author packets

Indexed gm_search and fact_search preceded proof work. The search
recalled R5's current-localization obstacle and R6's same-source
commutator; it did not uncover an accepted answer to the current sign.
Main receipt 0258fa440c98981a was read in full. R6 whole finding
d42751e50d64d96e was fetched, remains unverified, and its full evidence
matches the existing R6 WHOLE.md exactly. Correction ce5329a3cb66d161
was fetched in full. The current R6 S/P/RESULT/cost/source/parameter
ledger and complete natural report were read. R4 S was read at the
phase/density definitions and reviewed corrections. No old packet was
edited, and no old author claim is cited as a mathematical predecessor.

## Narrow literature check

The Matlas query sought the imaginary exterior Dirichlet Green/Poisson
kernel identity. Its three returned statements did not match the needed
result; none is used. A web fallback found the primary paper by
Josselin Garnier, Houssem Haddar and Hadrien Montanelli, *The linear
sampling method for random sources*, arXiv:2210.15560v2 (20 March 2023).
The current arXiv version record and section 2 were read in HTML, then
the exact v2 PDF was saved at downloads/2210.15560v2.pdf and extracted
once to downloads/2210.15560v2.txt; the corresponding text section was
read. Its distant finite-surface formulas are not imported as exact
identities for this observer. P6 derives the exact infinite-sphere FF4
identity internally from the accepted native Green mechanism. Thus no
external theorem is a mathematical dependency, and there is no external
reference entry to submit to a gate. The paper is a literature check,
not a source for the new sign claim or its failure.

## Skills, operations and the startup exception

Skills read: query-memory, obtain-immediate-conclusions, direct-proving,
search-math-results and construct-counterexamples. The work used two
direct source-localization attempts, then a restricted witness check
that remained inconclusive. No alternate source/matrix counterexample
was produced. The current whole-object instruction overrides publishing
each internal algebraic observation as a separate fragment.

There was one startup instruction error: after TASK had been read, the
general continuation recall led to tail reads of this worker's own
local_memory/notes.jsonl and events.jsonl, despite TASK's specific
no-private-memory instruction. No other worker's memory was opened,
no private memory was written, and subsequent recall used shared memory
and public result packets. This exception is recorded rather than
claiming zero private-memory reads. It did not introduce a predecessor;
all carrying mathematical arguments were reconstructed from the public
native sources and the current complete draft.

No fact_submit/gate, Goal operation, actor, credential access, mathematical
computation, physical step or automatic successor was used. PDF extraction,
byte comparisons and hashes are documentary operations, not numerical
proof evidence. Only the new R7 packet, own downloaded paper and required
project worker report are written.

<!-- END SOURCE_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->

# Whole-object self-audit

execution_backend: PHAROS. AUTHOR_UNVERIFIED; this is not independent review.

The signed conclusion is deliberately limited: local and regularization
parts are priced, but no actual domination or physical failure witness
is claimed. The report states the unvalued physical term, rather than
promoting an unevaluated matrix or a sufficient inequality to success.

Checks performed in the written proof:

- The real-matrix double commutator is expanded with its full complex
  observer kernel. At the diagonal K_B(x,x) is real; both first-order
  antisymmetric terms are paired with z(y)-z(x). This accounts for the
  two powers of distance before the two-dimensional area integration.
- S_lambda is Lipschitz at q=0; the proof does not differentiate an
  undefined phase there. The phase-frame formulas use accepted actual-q
  area-zero/sublevel information and a separated observation extension.
- The real off-patch Poisson trace is integrated from zero boundary
  value only away from its pole. The imaginary part is given by the
  complete Green radiation identity, with k/(16pi^2) for FF4.
- Both source slots use the identical actual source. The leading phase
  and square both have factor s^4; all epsilon_z cross terms remain.
- The exact deleted node is shifted by (-s/2,-s/2). Its signed s^3
  integral occurs in Q_n, its derivative prices and epsilon_rho.
- The physical-error source retains all three coefficients, full Gram,
  original load, background, complex masses and spreads. l_n removes
  only its specified optical moment; the remaining linear term stays.
- B_loc is divided by the old native lower bound c_*s^2ell. There is no
  retrospective smallness condition on delta,n,h and no assumed lower
  bound for A_lambda. Failure to meet the upper certificate is not
  evidence that the physical term is adverse.
- All PRICE4 corrections are explicit: j+1 normal/area, j+2 curvature,
  split-only old-field coefficient and smooth-first DtN formulas.

Material limitations:

- The actual signed leading phase coefficient in S(21) is not evaluated.
- Neither a useful positive lower bound for A_lambda nor a strict
  relative estimate for the optical-subtracted linear moment is proved.
- The finite-lambda profile and geometry costs do not produce an actual
  next step, same-class return, trajectory or exact pair.
- Complete native retrieval/byte binding is not a fresh full-proof review.
- The startup own-private-memory read exception is disclosed in the
  source ledger; no zero-read assertion is made.

Old R4/R5/R6 files are preserved. Only one whole new mathematical object
will be published to GM, with exact readback. No verifier is invoked.

<!-- END SELF_AUDIT.md -->

<!-- BEGIN STATE_DELTA.json -->

{
  "execution_backend":"PHAROS",
  "status":"AUTHOR_UNVERIFIED_PARTIAL",
  "new_verified_facts":[],
  "new_author_content":[
    "source-relative near-diagonal commutator cancellation with r^4 e^2 bound at fixed lambda",
    "exact amplitude/phase decomposition and actual-q price for the regularization part",
    "physical real off-patch and imaginary radiation source-tail localization",
    "exact leading phase coefficient at the same s^4 scale as the square, retaining all source errors"
  ],
  "first_unproved_arrow":"signed domination of the actual leading phase coupling plus optical-subtracted physical error by the current canonical square at an actual lambda",
  "positive_sign_established":false,
  "actual_counterwitness_established":false,
  "source_parameters_changed":false,
  "physical_step_executed":false,
  "fact_submit_calls":0,
  "goal_operations":0,
  "spawned_actors":0,
  "mathematical_compute_jobs":0,
  "automatic_successor":false,
  "route_worth_continuing":"uncertain",
  "route_advice":"Do not repeat unsigned localization with the same information; require a signed actual-source advance.",
  "startup_exception":"Tail reads of own notes/events despite task-specific no-private-memory restriction; no other memory or private writes. Disclosed in source ledger."
}

<!-- END STATE_DELTA.json -->

<!-- BEGIN DEPENDENCY_GRAPH.mmd -->

flowchart TD
  ac6[ac6: frozen actual first output and old budgets] --> src[Complete actual source and corrected grid]
  affc[affc: all rows, roots, aperture and Gram moduli] --> src
  be009[be009: continuation and linked original load] --> src
  ninec[9c: complete inverse and physical Green kernel] --> loc[Actual kernel and source localization]
  src --> loc
  two_c[2c: actual q sublevels] --> reg[Regularization amplitude price]
  loc --> near[Local commutator: r^4 e^2]
  loc --> phase[Unvalued separated leading phase: s^4]
  reg --> phase
  edce[edce: complete Green and FF4 convention] --> opt[Same-error optical subtraction]
  src --> opt
  phase --> open[Canonical sign and physical witness both open]
  opt --> open

<!-- END DEPENDENCY_GRAPH.mmd -->

<!-- BEGIN NATIVE_READBACK.json -->

{
  "execution_backend": "PHAROS",
  "documentary_only": true,
  "checks": [
    {
      "file": "results/post_first_h_source/native/ac6edaca56e3ddfa.S.md",
      "fact_id": "ac6edaca56e3ddfa",
      "field": "statement",
      "exact": false,
      "one_final_lf": true,
      "truncated": false
    },
    {
      "file": "results/post_first_h_source/native/ac6edaca56e3ddfa.P.md",
      "fact_id": "ac6edaca56e3ddfa",
      "field": "proof",
      "exact": false,
      "one_final_lf": true,
      "truncated": false
    },
    {
      "file": "results/post_first_h_source/native/affc6ad13adab66d.S.md",
      "fact_id": "affc6ad13adab66d",
      "field": "statement",
      "exact": false,
      "one_final_lf": true,
      "truncated": false
    },
    {
      "file": "results/post_first_h_source/native/affc6ad13adab66d.P.md",
      "fact_id": "affc6ad13adab66d",
      "field": "proof",
      "exact": false,
      "one_final_lf": true,
      "truncated": false
    },
    {
      "file": "results/round3_exact_finite_source/native/be009316fe50f7a8.S.md",
      "fact_id": "be009316fe50f7a8",
      "field": "statement",
      "exact": false,
      "one_final_lf": true,
      "truncated": false
    },
    {
      "file": "results/round3_exact_finite_source/native/be009316fe50f7a8.P.md",
      "fact_id": "be009316fe50f7a8",
      "field": "proof",
      "exact": false,
      "one_final_lf": true,
      "truncated": false
    },
    {
      "file": "results/post_first_h_source/native/9c6765dbbdd8695f.S.md",
      "fact_id": "9c6765dbbdd8695f",
      "field": "statement",
      "exact": false,
      "one_final_lf": true,
      "truncated": false
    },
    {
      "file": "results/post_first_h_source/native/9c6765dbbdd8695f.P.md",
      "fact_id": "9c6765dbbdd8695f",
      "field": "proof",
      "exact": false,
      "one_final_lf": true,
      "truncated": false
    },
    {
      "file": "results/post_first_h_source/native/edce6d1507222d53.S.md",
      "fact_id": "edce6d1507222d53",
      "field": "statement",
      "exact": false,
      "one_final_lf": true,
      "truncated": false
    },
    {
      "file": "results/post_first_h_source/native/edce6d1507222d53.P.md",
      "fact_id": "edce6d1507222d53",
      "field": "proof",
      "exact": false,
      "one_final_lf": true,
      "truncated": false
    },
    {
      "file": "results/round5_weighted_current/native/2c98210dc59fde04.S.md",
      "fact_id": "2c98210dc59fde04",
      "field": "statement",
      "one_final_lf": true,
      "exact": false
    }
  ],
  "r6_whole_gm": "d42751e50d64d96e",
  "r6_whole_evidence_exact": true
}

<!-- END NATIVE_READBACK.json -->


