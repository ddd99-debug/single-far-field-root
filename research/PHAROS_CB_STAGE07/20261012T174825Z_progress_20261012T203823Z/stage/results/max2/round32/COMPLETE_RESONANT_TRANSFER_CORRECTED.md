# Complete resonant transfer of a negative local source cost

AUTHOR / UNVERIFIED pending the sole authorized native whole review.
Stage07, max2 controlled32. This is the complete corrected A31 source;
the original A29/A30/A31 manuscripts and reports remain unchanged.
The original coefficient-one incident field and every actual own-fluid
component remain fixed. No general uniqueness conclusion is asserted.

The new result below is a complete evaluation of the filled resonant block
AND its spectral complement for the polynomial weighted test. In particular,
the complement has a positive leading cost larger than three times the
pressure, while the resonant block contributes minus one pressure. The sign
is calculated, not assigned to an unnamed remainder. This does not establish
the opposite full-source bound A2 or exclude an original matching pair.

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

## 4. The full filled space and the coordinate commutator

The set O is bounded because E contains the exterior of a large ball.
It is nonempty by the local crossing and chosen actual sector. Its
boundary is contained in Gamma_1 union Gamma_2 and has zero volume.
The own-wall smoothness and interior continuation used here are supplied
by fact edce6d1507222d53 at its complete original-field interface.
On boundary O inside G_1, the E-side equality to U_2 shows U_1=0;
on its own wall U_1=0 by the original boundary condition. At intersections
the same assertion follows by continuity.

The zero extension of U_1 across its own smooth zero wall is locally
Lipschitz. A compact neighborhood of closure(O) therefore gives
|u(x)|<=C dist(x,boundary O). Cut u off at distance epsilon from
boundary O. The derivative of this cutoff costs C/epsilon, canceled
by the displayed bound; the volume of the boundary strip tends to
zero. The H1 difference tends to zero because grad u is locally
bounded. Interior mollification proves u in H_0^1(O). Testing its
Helmholtz equation on compactly supported functions gives Au=k^2u.
If u were zero, continuation in connected G_1 would give U_1=0
throughout G_1, incompatible with p plus an outgoing field.

Here are the precise standard spectral inputs. Hunter2014 denotes
John K. Hunter, Notes on Partial Differential Equations, revision
18 June 2014, original author source
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
Theorem 3.45, printed pp.73--74, gives compactness of
W_0^(1,p)(B) into L^t(B) for bounded open B in R^N,
1<=p<N and 1<=t<Np/(N-p). Section 4.10/Theorem 4.25,
printed pp.108--109, applied to a real symmetric uniformly elliptic
Dirichlet form with bounded coefficients on a bounded open set, gives
a complete orthonormal eigenbasis, finite multiplicities and eigenvalues
tending to infinity. We use only these spectral conclusions, not the
source display's strict first-eigenvalue inequality.

For the present O, Theorem 3.45 with N=3,p=t=2 gives the required
compact embedding directly. Alternatively its zero extension is an
isometry into H_0^1 of a containing ball. The ball Poincare inequality
restricts to O. The coercive form integral grad(conjugate(v)).grad w
therefore has a bounded inverse A^(-1):L2(O)->H_0^1(O), compact as an
L2 map and self-adjoint. The operator domain is exactly
D(A)={z in H_0^1(O): -Delta z in L2(O) distributionally}; this is
the variational realization, not a claimed global H^2 domain.
Hunter's compact self-adjoint construction (Section 4.8/Theorem 4.23
and Section 4.10/Theorem 4.25) now applies with principal coefficients
Id and zero lower coefficient. Complexification preserves the
Hermitian realization. Positivity follows from the Poincare inequality.
Consequently spec(A) consists of positive eigenvalues tending to
infinity, each with its full finite multiplicity. No connectedness of O,
simplicity of its first eigenvalue, global boundary regularity or
finite component count is required. This proves the finite dimension
of E_fill and positivity of Delta_gap. All filled modes remain.

For any e in E_fill, multiplication by the bounded affine coordinate
x_d=d.(x-o) preserves H_0^1(O). The distribution product rule gives

    L(x_d e)=2 d.grad e in L2(O).

Consequently x_d e is in D(A). For every e' in E_fill, self-adjointness
and the fact that L_D=k^2-A annihilates e' give

    2<e',d.grad e>=<e',L_D(x_d e)>=<L_D e',x_d e>=0.      (4.1)

This proves Pi(d.grad e)=0 for the WHOLE eigenspace, not only the
actual restriction or a basis with favorable local jets. Apply it to
u to obtain Pi v=-ik u. Also

    R(d.grad u)=(1/2)Qop(x_d u).                        (4.2)

Neither (4.1) nor (4.2) says that a directional derivative satisfies
the original zero-wall condition or belongs to the joint field space.
The derivative is orthogonal to E_fill as an L2 function.

There is also an exact source-specific sign check on this inverse.
Multiplication by x_d^2 has the same form-domain property, and
L(x_d^2 u)=2u+4x_d(d.grad u). Pairing with u in E_fill gives
<u,x_d(d.grad u)>=-||u||^2/2 as a complex equality. Conjugating it
and using (4.2) proves

    <d.grad u,R(d.grad u)>=-||u||^2/4.                  (4.2a)

Thus a positive quadratic form for this convention of the reduced
resolvent cannot be imported even on the actual derivative direction.
The conclusion is not merely that an unspecified lower spectrum
could have the wrong sign; the signed value is explicitly evaluated.

Let e_l be a real orthonormal basis of all of E_fill, possible because
the form has real coefficients. On the selected smooth patch its outward
O-normal is nu_2. The needed local normal trace has a separate regularity
justification; it is not obtained from compactness. Hunter2014,
Theorems 4.30--4.31 and their boundary-chart argument, printed
pp.114--116, state that a weak zero-Dirichlet solution of
-div(B grad y)=F on a bounded C^(j+2) domain is H^(j+2) when
B is C^(j+1), real symmetric and uniformly elliptic, F is H^j,
and j is a nonnegative integer, with bound
||y||_(H^(j+2))<=C(||F||_(H^j)+||y||_L2).
For each point of the selected patch choose a smooth cutoff supported
in a boundary chart disjoint from all other boundary portions. Close
that chart to a smooth bounded domain outside the cutoff support.
The cutoff product of e_l has zero trace on that domain and forcing
k^2 times the product plus -2 grad(cutoff).grad e_l-(Delta cutoff)e_l,
initially in L2. Apply the estimate with j=0. Nested smaller charts
and cutoffs then bootstrap the same equation through every integer
order; the commutators use one fewer derivative than the order gained.
This proves smoothness up to this patch, for real and imaginary parts
separately. No estimate uniform as the patch approaches the crossing
is used. In particular r_l=partial_nu2 e_l exists there, and the
compactly supported local Green calculation gives

    <e_l,f>=-integral_Gamma2 h q_2 r_l.                 (4.3)

These are all the coordinates of f_0. No analytic continuation of an
arbitrary e_l around the circle, least-order assumption on e_l, or
uniform trace constant at the corners is used. Putting u itself in
this Green calculation gives <u,f>=-P. Since u is resonant,
<u,f_0>=-P, which proves the lower estimate in (3.1).

## 5. A scaled tubular extension and estimates without eigenmode jets

The two actual sheets have a nonzero limiting transverse angle. On
the second-wall annulus rho in [s/2,s], its distance from Gamma_1 is
at least c_*s for all small s, for a fixed positive c_*. The complete
smooth wall 2 has a fixed tubular radius, and the branch radial
coordinate is a smooth wall coordinate. Choose a number c_t>0 smaller
than the separation and coordinate constants. The tube with normal
coordinate |t_n|<c_t s over a slightly enlarged radial annulus lies
in G_1, contains no other original sheet, and meets G_2 only in the
selected component E. Its volume is at most C_T s^2.

Extend h_0 from the wall constantly along its unit-normal lines and
multiply by a fixed smooth function of t_n/(c_t s), equal to one near
zero. Use the analogous constant-normal extension of nu_2 and the
formula in (2.1). The exact wall expansion from fact 8648267cb5989c98 is

    beta_rho=3tau D_geo rho^2+4g(theta)rho^3+O(rho^5),
    h_0=3|D_geo|chi(rho/s)rho^4+O(rho^5).               (5.1)

All Cartesian derivatives of Z of order a=0,1,2 are bounded by
C_Z,a s^(4-a); the same holds for c=Z.d. Derivatives of chi and the
normal cutoff produce precisely these powers. The normal geometry
and all angular derivatives are bounded in the fixed analytic tube.

The actual analytic germ of U_1 from its own fluid agrees on the
E-side with the common germ and continues into the part of this
tube lying in D_2, because that part is actual G_1. Thus, on T_s,
its Cartesian derivatives of order a<=3 have bounds
C_U,a s^(q-a). This uses ONLY the actual germ of U_1; it is not an
assertion about the other filled eigenmodes or a physical field inside
D_1. Substitution into (2.2) and the volume bound yields

    ||w||<=C_w s^(q+4),
    ||grad w||<=C_grad s^(q+3),
    ||f||<=C_f s^(q+2).                                 (5.2)

Here and below s is at most a fixed s_*<=1. Constants include k, so
terms carrying k or k^2 have not been set to zero.

There is a stronger bound for the FULL resonant projection than the
last estimate alone. Every e in E_fill with ||e||=1 satisfies
||grad e||=k. Density of compactly supported tests in H_0^1(O) gives

    <e,f>=-integral grad(conjugate(e)).grad w+k^2<e,w>,
    |<e,f>|<=k||grad w||+k^2||w||.

Take the supremum over the entire unit sphere of E_fill, without
selecting a basis or assuming local trace estimates. Then

    ||f_0||<=C_0 s^(q+3),
    C_0=k C_grad+k^2 s_* C_w.                           (5.3)

It follows that |Im<Pi w,f_0>|<=C_w C_0 s^(2q+7).

Choose a complete real orthonormal eigenbasis (phi_l,lambda_l) of A,
including all the modes at k^2. The spectral expansion of z gives

    ||z||^2=sum_(lambda_l!=k^2) |<phi_l,f>|^2/(k^2-lambda_l)^2,
    ||grad z||^2=sum_(lambda_l!=k^2)
                         lambda_l |<phi_l,f>|^2/(k^2-lambda_l)^2.

Since lambda_l<=|lambda_l-k^2|+k^2, these identities prove (3.6).
There is no lower-spectrum sign assumption: eigenvalues both below
and above k^2 remain. The spectral quadratic <z,f_perp> is real
by its displayed expansion, even though it can have either sign.

## 6. Exact mixed pairing, with every normal trace

On the selected Gamma_2 patch, write H_2=div_Gamma2 nu_2. The actual
zero-wall Helmholtz equation and ordinary differentiation give

    v=delta q_2,
    partial_nu2 v=d_T.grad q_2-H_2 delta q_2-ik q_2,
    w=h q_2,
    partial_nu2 w=Z_T.grad q_2
             +(nu_2.DZ.nu_2-H_2 h-ik c)q_2.             (6.1)

The real curvature and normal-DZ terms cancel from the imaginary
Wronskian, not from the original data. Thus

    Im[conjugate(v)partial_nu2 w-w partial_nu2 conjugate(v)]
       =delta J_q.Z_T+h J_q.d_T-k(delta c+h)|q_2|^2,
    J_q=Im(conjugate(q_2)grad_Gamma2 q_2).                (6.2)

This formula divides by neither q_2 nor d_T and includes their zeros.
Similarly

    Im[conjugate(w)partial_nu2 w]
                  =h J_q.Z_T-k h c|q_2|^2.             (6.3)

For clarity the directional derivative without the gauge has the
normal trace d_T.grad q_2-H_2 delta q_2, so its mixed boundary
pairing contains -k delta c|q_2|^2 and does NOT contain -kh|q_2|^2.
Substituting the polynomial values (2.1) into this latter pairing gives

    Im<d.grad u,f>=k(G-P)-(1-2eta)C_1.                  (6.4)

The equality follows from the local Green formula on O; w and all
its derivatives are zero near every other boundary portion. In
particular the normal direction is nu_2, outward from O on this patch.
The self-pairing is exactly

    Im<w,f>=-a eta C_2-k eta C_3.                       (6.5)

Equations (6.2)--(6.5) prove the COMPLETE local identity

    I=2kP-kG+(1-2eta)C_1+a eta C_2+k eta C_3.            (6.6)

No gauge term has been discarded although D_Zp=0. The displayed
calculation derives the identity from the full Green data.

The decomposition w=alpha_0+z+ell is orthogonal between its resonant
and complementary terms. Since Lz=f_perp and L alpha_0=0,
Lell=f_0 and Pi ell=0. Also ell-w is in H_0^1(O), so it has precisely
the stated boundary data. Any two choices of the interior extension
with the same boundary value yield the same ell: their difference
h_diff is in D(A), Pi L_D h_diff=0 and R L_D h_diff=Qop h_diff.
Subtracting these identities gives equality of their normalized lifts.

Orthogonality, Pi v=-ik u, and the reality of <z,f_perp> give

    Im<v+w,f>
      =Im<-ik u+alpha_0,f_0>+Im<d.grad u+ell,f_perp>.

Because <u,f_0>=-P, the first original-source term is EXACTLY -kP.
Because d.grad u is orthogonal to E_fill, its complementary pairing
equals (6.4). Finally (6.5) is the sum of the resonant self term and
the lift self term, proving (3.3)--(3.4) without replacing either by
an inverse-Gram constant.

On the wall |q_2|<=C_q s^(q-1) and |J_d|<=C_J s^(2q-2), as also
derived in Section 7. Its annular area is at most C_Sigma s and
|h_0|<=C_h s^4. The exact (6.5) gives, for example,

    |Im<w,f>|<=C_self s^(2q+7),
    C_self=eta C_Sigma C_h^2(a C_J+k C_q^2).            (6.7)

Here |delta|, |delta^2-a| and |d_T| are at most one; no density is
divided. Combining (6.7) with (5.3) proves the lift estimate in (3.5).

## 7. Checking the actual jet and the uniform angular sign

The needed current expansion is proved here rather than taken from
the unverified A30 body. Set f_g=H^(1/2)U in conformal coordinates.
Because H is harmonic in the flat transverse xi-plane and
|grad_flat H|^2=lambda^2, direct substitution in the Laplacian gives

    (f_g)_rhorho+rho^(-1)(f_g)_rho+rho^(-2)(f_g)_phiphi
       +(lambda^2/H^2)(f_g)_thetatheta
       +lambda^2[k^2+1/(4H^2)]f_g=0.                    (7.1)

The angular and zeroth-order terms begin two transverse degrees after
the leading Laplacian equation. The moving second wall differs from
beta_0 first at order rho^3. Since sin((q+1)ell_0)!=0 for the limiting
opening ell_0 in {pi/3,2pi/3} and q in 3N, the degree-(q+1)
coefficient of f_g is zero by the two-endpoint homogeneous angular
equation. Expanding H^(-1/2) and the exact original normal therefore gives

    q_2=rho^(q-1)Q(theta)(1+a_0 rho)+O(rho^(q+1)),
    a_0=cos(beta_0)/(2R_c) in R.                        (7.2)

The derivatives of the remainder have the corresponding analytic
orders. This statement keeps all coefficients from degree q+2 onward.
In particular it remains valid at zeros of Q, and

    Im(conjugate(q_2)partial_rho q_2)=O(rho^(2q-1)),
    Im(conjugate(q_2)partial_theta q_2)
                        =j_0 rho^(2q-2)+O(rho^(2q-1)). (7.3)

At the actual LEAST degree there are no lower occupied coefficients
or older forcing. The exact first row of fact 652aba28e912217b,
equation (11), applied through the entrance of fact 24e75b775030b033, gives

    Q''+mu(q)^2 Q=0,
    Q=a_plus exp(im theta)+a_minus exp(-im theta), m=mu(q) in N,
    j_0=Im(conjugate(Q)Q')=m(|a_plus|^2-|a_minus|^2), constant. (7.4)

a_plus,a_minus are the actual two signed leading amplitudes; they are
not chosen or balanced. The real proportionality from A_0 to Q was defined in
Section 3. No analogous homogeneous equation is imposed on later
amplitudes. At the least degree the older state in equation (11) of
fact 652aba28e912217b is zero, hence its R is zero and T_q A_q=0.
Since T_q=kappa_c^2(partial_theta^2+mu(q)^2) and the changes to the
leading coefficient here are nonzero real constant factors, (7.4)
holds for the physical Q.

Put d_r=d.e_r and d_theta=d.e_theta=d_r'. The full induced wall metric
and (7.2)--(7.3) give

    delta=-sigma n_d+O(rho^3),
    J_d=(d_r'/R_c)j_0 rho^(2q-2)+O(rho^(2q-1)),
    dS_2=R_c(1+O(rho))d rho d theta.                   (7.5)

For example, the theta contravariant component of d_T is
d_theta/H+O(rho^5); its radial component is bounded, and the radial
imaginary current has the better order in (7.3). Thus the complete
surface derivative, not a purely angular replacement, gives (7.5).

The leading coefficient of C_1 is proportional to
j_0 integral_Theta n_d^2 d_r' d theta. Since n_d is an affine function
of d_r, this is the integral of a periodic exact derivative and equals
zero. Equations (5.1), (7.2), (7.5) consequently prove

    P=K eta m_2 s^(2q+3)+O(s^(2q+4)),
    G=K g_0 s^(2q+3)+O(s^(2q+4)),
    C_1=O(s^(2q+4)), C_2=O(s^(2q+7)), C_3=O(s^(2q+7)). (7.6)

No assertion j_0=0 is used. The full circle is essential to this
cancellation; an angularly truncated test has not been substituted.

Here is the explicit positivity check.
Let t=(d.a_axis)^2. After shifting the angular origin,
n_d=b_0 cos(theta)+c_0 with b_0^2=3(1-t)/4 and c_0^2=t/4.
For w_g=n_d^2(1-n_d^2) its constant and relevant complex Fourier
coefficients are

    (w_g)_0=(21-34t+37t^2)/128 >=61/592,
    (w_g)_2=3(1-t)(1-3t)/64,
    (w_g)_4=-9(1-t)^2/256.                              (7.7)

They follow by expanding (b_0 cos(theta)+c_0)^2 and its fourth power.
Odd-frequency coefficients do not pair with the cross frequency 2m
of |Q|^2. The constant quadratic has minimum at t=17/37; the two
absolute coefficient bounds are 3/64 and 9/256. A shift of angular
origin changes phases but not those bounds. Since
2|a_plus a_minus|<=|a_plus|^2+|a_minus|^2, direct Fourier integration yields

    g_0/||Q||_2^2 >=61/592-3/64=133/2368>1/20.          (7.8)

Also 0<m_2<=||Q||_2^2 and 0<g_0<=m_2. The first strict positivity
can alternatively be checked because n_d is not identically zero
for any unit d at the two allowed alpha. Thus 4<gamma_0<=80;
in fact (7.8) gives gamma_0>=665/148. Equations (3.3)--(3.5),
(7.6) now prove (3.8)--(3.9). In particular the complement is
strictly larger than 3kP for each fixed actual field at small s.

For explicit relative error bounds, decrease s until
P>=p_* s^(2q+3), p_*=K eta m_2/2>0. Then

    |epsilon_res|/P<=(C_w C_0/p_*)s^4,
    |epsilon_lift|/P<=((C_self+C_w C_0)/p_*)s^4,
    |C_1|/P<=(C_current/p_*)s,

where |C_1|<=C_current s^(2q+4) is the proved remainder estimate
in (7.6). Every nonzero spectral term in (3.3) is therefore compared
to the SAME positive P. The only terms of leading pressure order
are the exact -kP and the explicit k(G-P).

## 8. The reduced resolvent's complete boundary response

The lift cannot be omitted after solving on Qop L2. Its exact forcing
is f_0, which has the positive lower cost in (3.1). Likewise the
Neumann trace of z cannot be omitted just because its Dirichlet trace
is zero. Define its entire weak outward conormal functional by

    N_z(phi)=integral_O [f_perp phi+grad z.grad phi-k^2 z phi],
                 phi in H1(O).                         (8.1)

This is a complex-bilinear definition. It vanishes on H_0^1(O), by
the equation Lz=f_perp, so it is a functional on the full trace quotient
H1(O)/H_0^1(O). It does not require this quotient to be identified
with a standard Sobolev space on a globally Lipschitz boundary.
On each smooth boundary patch where normal traces are classical,
N_z(phi) is integral phi partial_n z. On the rest, (8.1) is the
definition; it retains any singular boundary response.

Since v is an actual smooth own-fluid Helmholtz field on O and belongs
to H1(O), testing Lv=0 against z in H_0^1(O) gives

    N_z(conjugate(v))=<v,f_perp>=<d.grad u,f_perp>.

Its imaginary part is (6.4), proving (3.10). The support of f is
local, but f_perp=f-f_0 generally is not: the complete resonant
projection extends throughout every filled component it occupies.
Both z and its boundary response retain these components. The identity
does not restrict N_z to the forcing patch. In particular the actual
trace of v on a smooth original-own-wall portion of boundary O is
delta_1 q_1, which need not vanish.

The self part of this full boundary response is retained as well.
Testing Lell=f_0 against z, and using <f_0,z>=0, gives

    N_z(conjugate(ell))=<ell,f_perp>,
    N_z(conjugate(alpha_0))=N_z(conjugate(z))=0,
    J_comp=Im N_z(conjugate(v+w)).                      (8.1a)

The second equality also follows because alpha_0 and z belong to
H_0^1(O). Thus (3.4)--(3.5) separately pay the response to the new
trace hq_2, while (3.10) evaluates the response to the original
derivative trace. There is no omitted Neumann data in the mixed split.

Concretely, replacing v+w by y=v+w-z on O produces

    Ly=f_0,  y-(v+w) in H_0^1(O),
    Im<y,f_0>=-kP+epsilon_res.                         (8.1b)

This replacement removes the complementary volume forcing, but its
outward boundary conormal data decrease by the entire N_z. The
imaginary mixed boundary decrement is exactly J_comp, not an error
controlled by epsilon_res. To glue this repair back to the original
common fluid requires restoring that boundary source. Removing f_0
as well by subtracting ell changes the Dirichlet data by -hq_2:
the remaining field is v+alpha_0 and the geometric wall displacement
has disappeared. These statements identify the actual changes of
equation and Cauchy data in both repair steps.

There is a paid finite functional estimate with the complete gap.
Use ||phi||_H1^2=||phi||^2+||grad phi||^2. From (8.1) and (3.6),

    |N_z(phi)|<=C_gap ||f_perp|| ||phi||_H1,
    C_gap=1+[Delta_gap^(-1)+k^2 Delta_gap^(-2)]^(1/2)
                                                       +k^2/Delta_gap.
                                                               (8.2)

There is also the stronger bound on the particular homogeneous v,

    |N_z(conjugate(v))|
       <=||d.grad u|| ||f_perp||<=k||u|| C_f s^(q+2).    (8.3)

The energy identity ||grad u||=k||u|| proves its second inequality.
Neither (8.2) nor (8.3) is small relative to P: their known upper
scale divided by P is of order s^(-q-1). This observation is not a
lower bound deduced from an upper bound. The independent exact lower
scale is (3.10), whose ratio tends to gamma_0-1>3. Thus the relevant
boundary compensation is quantitatively non-small, regardless of
whether these norm bounds can be sharpened.
Using <f_perp,R f_perp> as though R were a positive energy would not
repair this comparison: (4.2a) has the strict opposite sign already
on d.grad u. The absolute spectral bounds (3.6) and (8.2) are the
bounds actually proved here; none replaces the full signed pairing.

The zero-extension identity, interpreted by (8.1), is

    L(z extended by zero)=1_O f_perp-N_z.                (8.4)

Here N_z is the boundary distribution acting on restrictions of smooth
ambient test functions. Thus extending the repaired field does not
solve the old equation: it inserts the full boundary source N_z.
Equation (8.4) is a weak identity; it does not assume a classical
normal everywhere or omit intersection terms.

## 9. The same actual source and the remaining original wall

The compact tube lies in G_1. There w_1 is supported away from Gamma_1,
Lv_1=0, and its self Green pairing is real. Consequently

    Im integral_G1 conjugate(v_1+w_1)f_1=0.

Within the support, the two parts of G_1 are O and E; the G_2 support
is exactly E and the fields agree there. Hence

    Im integral_O conjugate(v+w)f + I=0.                (9.1)

On G_2 its complete integration normal is -nu_2, explaining the sign.
There is no equality assumption in any hidden common-fluid component.
The quantities there remain in O, E_fill, f_0, z and N_z.

For the outgoing derivative v_j, fact edce6d1507222d53 gives

    Fwd=k^2/(8pi^2) integral_S2(1-d.omega)|F|^2>0,
    E_D=k^3/(16pi^2) integral_S2(1-d.omega)^2|F|^2,
    Fgap=Fwd-E_D/k>0,
    integral_Gamma_j(d.nu_j)|q_j|^2=-Fwd,
    integral_Gamma_j(d.nu_j)
       Im(conjugate(q_j)d_(T,j).grad_Gamma_j q_j)=-k Fgap. (9.2)

Although that fact uses the opposite sign for its named derivative,
its quadratic E_D and wall current are unchanged for v_j as defined
here. Let Y=d+Z. The full forced own-wall identity is

    E_D=integral_Gamma_j (Y.nu_j)
           [J_(q_j).Y_T-k(Y.d)|q_j|^2]
              +Im integral_Gj conjugate(v_j+w_j)f_j.    (9.3)

It follows by integrating the imaginary Helmholtz Green identity for
v_j+w_j; at infinity its far field is exactly that of v_j. On Gamma_2
the increment of the displayed wall phase is -I by (6.6); on Gamma_1
both increments vanish. Thus (9.3) alone is a complete Green identity,
not an independent estimate of the original load.

The remaining-source estimate can be made explicit. From (7.2)--(7.5),
on the whole shrinking original side Gamma_2^s,

    delta J_d dS_2=-sigma j_0 n_d d_r' rho^(2q-2)
                  d rho d theta+O(rho^(2q-1))d rho d theta.

The leading circle integral is zero, because n_d is affine in d_r.
The remainder integrates absolutely for q>=3. Therefore

    |integral_Gamma_2^s delta J_d|<=C_cur s^(2q),
    integral_(Gamma2 minus Gamma_2^s)delta J_d
                        =-k Fgap+epsilon_cur(s),
    |epsilon_cur(s)|<=C_cur s^(2q).                     (9.4)

For this same physical source choose s small enough that
C_cur s^(2q)<=k Fgap/2. Its untouched wall current is then at most
-k Fgap/2, a fixed negative quantity. Since P has the strictly positive
power in (3.8), its ratio to kP tends to minus infinity. The polynomial
test changes only the small wall annulus and its forced counterpart;
all such increments are O(P), with the signed block values already
computed. No estimate of this unchanged wall current by o(Fgap) or
by a uniformly small multiple of P follows by shrinking the test.

For reference the finite-dimensional source vector is unchanged as
well. Fix an enclosing sphere S_R={x:|x-o|=R}, with both obstacles strictly
inside. Let H_joint be the complex space of pairs of smooth Helmholtz
solutions on the closures of G_j intersect B_R(o), j=1,2, with zero
original walls and equal value and radial derivative on S_R. Restriction to O injects H_joint into E_fill:
the distance-cutoff argument of Section 4 applies to each such field,
and continuation in the connected own exterior proves injectivity.
Thus it is finite dimensional. In a real basis Psi_a write
u_a,t_a for its outer traces, b_a=t_a-Lambda_out u_a, and
b_p=(partial_R-Lambda_out)p. The b_a are independent, because a zero
combination glues to an outgoing zero-wall solution, which vanishes
by the complete own-exterior uniqueness proved in fact edce6d1507222d53. Their finite Gram matrix
Gsrc_ab=<b_a,b_b> is positive definite. On the actual matching state,

    c_p=Gsrc^(-1)g_p,  (g_p)_a=<b_a,b_p>,
    U_j=sum_a(c_p)_a Psi_(j,a).                         (9.5)

Use smooth traces on the enclosing sphere, so these L2 Gram products
are finite. Equation (9.5) is the original source equation. Every
quantity in (3.1)--(9.4) is evaluated at this same actual c_p. We have not replaced
the entire E_fill by the smaller image of H_joint.

## 10. Full anisotropic consumer and the precise first unpaid inference

Retain C(s), E_s and P_s from fact 8648267cb5989c98, with the original
V and a_sigma (1 if sigma=+1, 4 if sigma=-1). They satisfy
C(s)>=P_s+E_s/2. Here P_s is the original full-sector pressure;
P in this manuscript is its smaller, polynomially weighted annular
pressure. Neither is the global Fwd.

For a real smooth multiplier extension (V_ext,a_ext) agreeing with
(V,a_sigma) near the collar and (d,0) outside a ball, set

    M=2sym DV_ext+(a_ext-div V_ext)Id,
    W=k^2(div V_ext-a_ext)-Delta a_ext/2,
    B(U_j)=grad(conjugate(U_j)).M grad U_j+W|U_j|^2,
    L_j=integral_(G_j minus closure(Omega_s)) B(U_j)
         +integral_Gamma_j(V_ext.nu_j)|q_j|^2-P_s.

Fact edce6d1507222d53 gives C+L_j=-Fwd and extension invariance.
Let M_- be the positive semidefinite negative part of M,
W_-=max(-W,0), and h_j^-=max(-V_ext.nu_j,0). The complete negative
budget is

    N_j=integral_(G_j minus closure(Omega_s))
             [grad(conjugate(U_j)).M_- grad U_j+W_-|U_j|^2]
          +integral_Gamma_j h_j^-|q_j|^2.               (10.1)

Pointwise matrix order, without dropping any actual-fluid region,
gives L_j>=-N_j-P_s; hence

    C+L_j>=E_s/2-N_j.                                  (10.2)

An independent upper bound N_j<=E_s/2+E_D/k would imply A2 and
contradict the original source, since E_D/k<Fwd. It has not been
derived. The accepted source instead imposes the lower demand
N_j>=E_s/2+Fwd. These are the old correct interfaces, reproduced to
identify the consumer and not labeled a new contradiction.

Two direct transfer attempts have now been evaluated more fully.
First, removing the resonant projection is impossible by (3.1), and
the actual resonant contribution to the complete mixed pairing is
-kP+O(s^4 P). Second, solving the complement and retaining its boundary
response gives a POSITIVE cost (gamma_0-1)kP+O(sP), with gamma_0>4,
not a small error. Its complete conormal realization is (3.10).
The remaining original wall is fixed at the negative source value
(9.4), up to a quantified vanishing collar term. The negative local
forcing in (6.6) is therefore fully compatible with all retained
responses; it is not an outgoing energy of a homogeneous solution.

The minimal logical test of a proposed bound J_comp<=theta kP with
theta<=3 identifies its precise status: under the SAME conditional
actual-pair hypotheses (3.8) gives the opposite strict inequality at
small s. Thus such an upper bound would itself be a new independent
source contradiction; it is not supplied by complement inversion or
the positive spectral distance. This is NOT a counterexample to a
conditional theorem, because no matching physical pair has been shown
to exist. The counterexample check is inconclusive in that literal
sense. It exposes the compensation that a valid opposite estimate
would have to defeat. No physical counterexample, donor, radius, free
density or new incident direction has been constructed.

What remains open is an independent global geometric/source inequality
which controls (10.1), or pays the actual complete wall current with
all responses included, strongly enough to contradict (9.2). The
present result supplies the exact non-small compensation for this
test and closes its local spectral bookkeeping. It does not assert
that every other source-dependent comparison is impossible.

## 11. Dependencies, overlap and review status

Accepted carrying facts are 8648267cb5989c98 (all exact local and actual
scope), 24e75b775030b033 (actual analytic entrance), 652aba28e912217b
(least-degree row only), and edce6d1507222d53 (complete source/current,
actual own-wall regularity and exterior uniqueness interfaces).
No new fact is claimed before a successful native terminal verification.
One whole review is authorized in controlled32; no retry is authorized.

A29 JOINT_BOUNDARY_ELIMINATION.md, SHA256
2e71c3e61e9c74a0962948f9dd123319606b976297be397441c7458cd212b13d,
and A30 FULL_ANISOTROPIC_SOURCE_COMPARISON.md, SHA256
7e124a4786b74d09665caa16868564ac884c817dffa66aadc6afe37cc70900ab,
are preserved author sources. A30 Sections 2,6--8,10--11,14--15 are
overlap: their needed arguments were reconstructed here in Sections
4--7 and 9. A30 is not cited as a verified predecessor. The local
polynomial test and its sign are exposed MAIN01 Sections 12--13 advice,
checked here explicitly. MAIN01 Section 11 overlaps A30 Section 16;
its finer first correction is not needed for this proposition.

B30 NONCOMMUTING_SOURCE_COMPARISON.md Sections 6--9 were read as
advice. Its separate angular adjoint and hidden-fluid finite estimates
are neither duplicated nor used as accepted premises here. In
particular the symbols H_21-C_21 from that work are not substituted
for this resolvent's computed boundary response.

For context only, the coordinate commutator is the elementary mechanism
discussed in Harrell--Stubbe, *Trace identities for commutators, with
applications to the distribution of eigenvalues*, arXiv:0903.0563v1
(2009), Introduction and Section 2, printed pages 2--6. The exact PDF
and the proofs of Theorems 2.1--2.2 were read in this round. The abstract
trace theorems are NOT applied as black boxes: (4.1) is proved directly
with the form-domain check required for the possibly nonsmooth O.
The arXiv landing page listed v1 as its sole/current version at this
reading. Two Matlas searches returned unrelated hits; they do not
ground a claimed theorem match. The necessary compactness and spectral
inputs are now explicitly Hunter2014 Theorems 3.45, 4.23 and 4.25;
local smooth-patch regularity is paid separately by its Theorems
4.30--4.31, with the application reconstructed in Section 4. These
interfaces and the exact original-source reading are recorded in the
structured external_refs. No arXiv identifier is asserted for Hunter.

This is one complete conditional intermediate transfer proposition
submitted only as a whole. It is not a proof of an independent opposite
source bound, strict original-source residual, exact-collar exclusion,
or general CB/SC uniqueness. All scope limitations remain in the statement
and proof. No separate B result or MAIN15/16 calculation is included.
