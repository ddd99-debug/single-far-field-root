# Complete resonant and complementary transfer of the polynomial local source test

## 1. Fixed physical and local hypotheses

Fix k>0 and a unit vector d in R^3 before the two obstacles, and put
p(x)=exp(ik d.x), with coefficient exactly one. For j=1,2, let D_j be a
nonempty bounded open set with compact embedded one-sided smooth complete
boundary Gamma_j. Retain connected material, connected complete boundary,
and connected own exterior G_j=R^3 minus closure(D_j). Here smooth means
C-infinity, and connected material is path connected. The original total
fields U_j=p+s_j solve (Delta+k^2)U_j=0 on G_j, U_j=0 on ALL Gamma_j,
and their scattered fields s_j are outgoing. Their complete complex FF4
far fields are equal: s_j(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2).
Write E for the unbounded component of G_1 intersect G_2. Only there is
U_1=U_2=:U. Write nu_j for the material-outward normal and
q_j=partial_nu_j U_j. All inner products below are conjugate-linear in
their first argument: <v,w>_B=integral_B conjugate(v)w; a missing
subscript means B=O. Sobolev spaces are complex, and H_0^1 is the
H^1 closure of smooth compactly supported functions. The outgoing
condition is partial_R s_j-ik s_j=o(R^-1) uniformly in direction;
fields are initially locally H^1 up to their own smooth walls.

The local hypotheses are EXACTLY those of fact 8648267cb5989c98, not
hypotheses inferred for a general smooth crossing. Here they are retained
explicitly. Fix R_c>0, kappa_c=1/R_c, a point o and an oriented orthonormal
frame (e_x,e_y,a_axis). Put e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y, theta in Theta=R/(2pi Z), and
Phi(theta,X,Y)=o+(R_c-X)e_r(theta)+Y a_axis. The entire circle X=Y=0
lies in Gamma_1 intersect Gamma_2 intersect boundary(E).

Let alpha be pi/3 or 2pi/3, eta_geo=cos(3alpha), zeta=sin(alpha),
v_1^wall=(1,0), v_2^wall=(cos(alpha),sin(alpha)), and w_i^wall the
positive pi/2 rotations of v_i^wall. The two actual original sheets,
with their actual material sides,
are exactly

    Gamma_1: (X,Y)=t v_1^wall+a_1 t^4 w_1^wall,
    Gamma_2: (X,Y)=t v_2^wall+[a_2 t^4+g(theta)t^5]w_2^wall,
    g(theta)=epsilon cos(r theta),

where a_1,a_2 are real, epsilon is real and nonzero, and r is a positive
integer. Put D_geo=a_2-eta_geo a_1<0,
b=-8D_geo/(kappa_c^3 zeta)>0 and
mu(t)=sqrt(1/4+b(t+1)(t+2)) for real t>=0. An existing n in {3,6,9,...} has mu(n) a
positive integer, and mu'(t)>=r/3+delta_slope for all t>=n, for a fixed
delta_slope>0. The actual transverse Taylor jet of
(1-kappa_c X)^(1/2)U vanishes in every degree below n.

Use the exact first-wall conformal coordinates

    X+iY=mathfrak F(xi),  mathfrak F(xi)=xi+i a_1 xi^4,
    xi=rho exp(i phi),  lambda=|mathfrak F'(xi)|,
    H=R_c-Re mathfrak F(xi).

The metric is lambda^2(d rho^2+rho^2 d phi^2)+H^2 d theta^2. Select a
second-wall branch t of sign tau in {+1,-1}; its unwrapped angle is
phi=beta(theta,rho), with beta_0=alpha+(1-tau)pi/2. Let sigma=+1 if the
actual own-fluid side of wall 2 is varphi_2<0, and sigma=-1 otherwise,
where varphi_2=w_2^wall.(X,Y)-a_2(v_2^wall.(X,Y))^4
-g(theta)(v_2^wall.(X,Y))^5.
The actual fluid sides select an adjacent interval I_sector(theta,rho) between
a constant first-wall ray and beta. Its complete-circle sector lies in E
for every sufficiently small rho>0 and contains no other original wall.
Define Omega_s by 0<rho<s in this sector, and Gamma_2^s as its wall-2 side.
Set V=-sigma rho partial_rho. Fact 8648267cb5989c98 gives V.nu_2>0 on Gamma_2^s.

Facts 24e75b775030b033 and 8648267cb5989c98 give a nonzero actual analytic
germ of least degree q>=n, q in 3N, and its leading physical coefficient
A_0(theta):

    U=rho^q A_0(theta)sin(q phi)+O(rho^(q+1)).             (1.1)

All following O estimates concern this ONE fixed actual field and its
fixed geometry; their constants need not be uniform over pairs or later
kernel arrays. The entire later actual jet remains. We use fact
652aba28e912217b only for its exact least-degree compatibility equation.

## 2. The polynomial test and the filled operator

Fix a nonnegative smooth chi supported in (1/2,1), nonzero on an open
interval, and the numerical test parameter eta=1/80, a=1-eta. These are
distinct from eta_geo, a_1 and a_2. For 0<s sufficiently small, write on
the wall annulus

    h_0=chi(rho/s)(V.nu_2),  delta=d.nu_2,  d_T=d-delta nu_2,
    Z=h_0[delta^2 nu_2-a delta d],
    h=Z.nu_2=eta h_0 delta^2,
    Z_T=-a h_0 delta d_T,  c=Z.d=h_0 delta(delta^2-a).      (2.1)

Extend the unit normal and h_0 in a tubular neighborhood T_s compactly
contained in G_1, meeting G_2 only in E, with a smooth cutoff in the
normal coordinate. A specific family of thickness proportional to s is
constructed in Section 5. It agrees with (2.1) on the wall and is zero
near every other original wall. In the tube use the SAME polynomial in
the extended unit normal. There is no division at zeros of delta.

On each own domain set L=Delta+k^2 and

    D_Z=Z.grad-ik c,  w_j=D_Z U_j,  v_j=(d.grad-ik)U_j,
    f_j=Lw_j=[L,D_Z]U_j
       =2(partial_i Z^l)partial_i partial_l U_j
          +(Delta Z^l)partial_l U_j
          -2ik(partial_i c)partial_i U_j-ik(Delta c)U_j.  (2.2)

All derivatives of the normal extension, angular factors and cutoffs
occur in this forcing. D_Zp=0 exactly, and v_j is outgoing with the
unchanged differentiated far field. No new illumination is used.

The bounded filled open set is

    O=G_1 minus closure(E).                              (2.3)

It contains the other side of the selected Gamma_2 annulus, and all
hidden common fluid on side 1. It may have corners, infinitely many
components and eigenmodes not coming from actual joint fields. Put
u=U_1|O, w=w_1|O, f=f_1|O and v=v_1|O. Let A=-Delta_D,O be the
self-adjoint operator defined by the form integral_O|grad z|^2 on
H_0^1(O). Its complete eigenspace at k^2 is

    E_fill=ker(A-k^2),  Pi=the L2(O)-orthogonal projector onto E_fill,
    Qop=Id-Pi,  Delta_gap=dist(k^2,spec(A) minus {k^2})>0,
    R=(k^2-A)^(-1)Qop.                                  (2.4)

The inverse is ONLY on the full orthogonal complement. The gap is a
fixed-geometry positive number, with no claimed uniformity or smallness.
In particular none of the eigenmodes at k^2 is inverted or discarded.

Define

    f_0=Pi f,  f_perp=Qop f,  z=R f_perp,  alpha_0=Pi w,
    ell=w-alpha_0-z,
    P=integral_Gamma2 h|q_2|^2,
    G=integral_Gamma2 h_0 delta^2(1-delta^2)|q_2|^2,
    J_d=Im(conjugate(q_2) d_T.grad_Gamma2 q_2),
    C_1=integral_Gamma2 h_0 delta^2 J_d,
    C_2=integral_Gamma2 h_0^2 delta^3 J_d,
    C_3=integral_Gamma2 h_0^2 delta^3(delta^2-a)|q_2|^2.    (2.5)

These surface integrals have precisely the support of the displayed
cutoffs, but are integrals on the complete original wall. All local
objects depend on s. The letter q in (1.1) is a degree; q_2 is a wall
density. The letter Q below will denote a leading angular coefficient,
not the projector Qop.

For clarity the entire weak outward conormal functional and the
complete far-field source quantities used in the conclusion are

    N_z(phi)=integral_O [f_perp phi+grad z.grad phi-k^2 z phi],
                            phi in H^1(O),             (2.6)
    Fwd=k^2/(8pi^2) integral_S2(1-d.omega)|F(omega)|^2 d omega,
    E_D=k^3/(16pi^2) integral_S2(1-d.omega)^2|F(omega)|^2 d omega,
    Fgap=Fwd-E_D/k.                                    (2.7)

Here S2 is the Euclidean unit sphere and d omega its area measure.
The functional is bilinear as written and descends to H^1(O)/H_0^1(O).
The smooth tube construction, the variational operator, and these
quantities are the definitions for all conclusions below.

## 3. Complete transfer statement

Under Section 1 and the construction in Section 2, the following is the
single conditional proposition proved in Sections 4--10, valid for
every fixed field and geometry satisfying those hypotheses and for all
sufficiently small s>0. All constants are independent of s.

First, u is a nonzero member of the ENTIRE E_fill, and

    Pi(d.grad u)=0,  Pi v=-ik u,
    <u,f_0>=-P,
    ||f_0||_L2(O)>=P/||u||_L2(O)>0.                     (3.1)

The reduced resolvent has a definite signed value on the actual
directional derivative, despite retaining both spectral sides:

    <d.grad u,R(d.grad u)>=-||u||_L2(O)^2/4<0.           (3.1a)

The normalized lift ell retains the nonzero resonant source:

    Pi ell=0,  Lell=f_0,  ell|boundary O=h q_2
       on the selected patch, and zero on the other boundary pieces.
                                                               (3.2)

Its trace assertion means that ell-w belongs to H_0^1(O), so it is
well defined even if the full boundary is not Lipschitz. The field ell
is not declared to be a homogeneous zero-wall solution.

The full mixed pairing on O decomposes as

    Im<v+w,f>=J_res+J_comp,
    J_res=Im<-ik u+alpha_0,f_0>=-kP+epsilon_res,
    J_comp=Im<d.grad u+ell,f_perp>
           =k(G-P)-(1-2eta)C_1+epsilon_lift,             (3.3)

where no term is missing: Im<z,f_perp>=0, and

    epsilon_res=Im<alpha_0,f_0>,
    epsilon_lift=-a eta C_2-k eta C_3-epsilon_res.        (3.4)

There are finite constants C_w,C_grad,C_f,C_0,C_self depending on the
fixed actual field, geometry, k and cutoffs, for which

    ||w||<=C_w s^(q+4),  ||grad w||<=C_grad s^(q+3),
    ||f||<=C_f s^(q+2),  ||f_0||<=C_0 s^(q+3),
    |epsilon_res|<=C_w C_0 s^(2q+7),
    |epsilon_lift|<=(C_self+C_w C_0)s^(2q+7).            (3.5)

Norms in (3.5) are over O. These estimates use no normal-trace
asymptotic for any arbitrary filled eigenfunction. The whole resolvent
response satisfies the explicit bounds

    ||z||<=Delta_gap^(-1) C_f s^(q+2),
    ||grad z||<=[Delta_gap^(-1)+k^2 Delta_gap^(-2)]^(1/2)
                                                    C_f s^(q+2). (3.6)

Let Q(theta)=-sigma tau q cos(q beta_0) A_0(theta),
n_d(theta)=sin(alpha)d.e_r(theta)+cos(alpha)d.a_axis and

    m_2=integral_Theta n_d^2|Q|^2,
    g_0=integral_Theta n_d^2(1-n_d^2)|Q|^2,
    K=3|D_geo|R_c integral_(1/2)^1 chi(t)t^(2q+2)dt,
    gamma_0=g_0/(eta m_2).                              (3.7)

Then m_2,g_0,K are strictly positive, 4<gamma_0<=80, and

    P=K eta m_2 s^(2q+3)+O(s^(2q+4)),
    J_res/(kP)=-1+O(s^4),
    J_comp/(kP)=gamma_0-1+O(s),
    Im<v+w,f>/(kP)=gamma_0-2+O(s).                      (3.8)

In particular, after decreasing s for this fixed actual field,

    J_res<0,  J_comp>3kP>0,
    I:=Im integral_G2 conjugate(v_2+w_2)f_2 <=-kP<0.    (3.9)

The exact opposite-interface relation is I=-(J_res+J_comp), whereas
the complete G_1 pairing has imaginary part zero. The negative G_2
cost is thus transferred to a computed positive complementary cost,
not removed by the reduced resolvent.

Finally the ENTIRE boundary response of z is retained by the conormal
functional N_z defined in (2.6). It obeys the exact evaluated equality

    Im N_z(conjugate(v))
       =k(G-P)-(1-2eta)C_1,                             (3.10)

with limiting ratio gamma_0-1>3 to kP. Contributions on all other
filled boundary portions, including the original own wall, are part
of N_z. In fact J_comp=Im N_z(conjugate(v+w)) exactly. A zero
Dirichlet correction does not have zero Neumann cost.

The original complete wall current outside the shrinking collar is
also retained. For the complete source quantities (2.7), Fgap>0 and

    integral_(Gamma2 minus Gamma_2^s) delta J_d
           =-k Fgap+O(s^(2q)),                         (3.11)

and its ratio to kP tends to minus infinity. Formula (3.11) is a
source-determined compensation estimate, not an independently proved
opposite-sign estimate. No independent lower bound for the complete
source remainder, matching-pair exclusion, or general uniqueness
conclusion is asserted. All exact cosine, strict-slope, lower-jet and
actual-fluid hypotheses remain essential to this statement.

