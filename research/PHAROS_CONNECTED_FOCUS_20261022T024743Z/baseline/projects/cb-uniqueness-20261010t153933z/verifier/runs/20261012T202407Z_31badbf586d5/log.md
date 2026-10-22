started_at_utc: 2026-10-12T20:24:07.169810+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a131c9-72e9-7543-9c76-f6e8f705dc55
--------
user
Run_id: 20261012T202407Z_31badbf586d5. Statement: # Complete resonant and complementary transfer of the polynomial local source test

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

. Proof:
# Proof of the complete resonant transfer proposition

The only established mathematical predecessors used are facts
8648267cb5989c98, 24e75b775030b033, 652aba28e912217b and
edce6d1507222d53 at the precise interfaces printed below.
Sections 1--3 and equation numbers refer to the accompanying complete
statement; Sections 4--10 below give the whole proof, including its
complete source limitation. No unverified author manuscript is a premise.
The standard external input is Hunter2014, stated and applied in Section 4.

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



Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json.
codex
I’ll use the three required verification skills in order, check the proof and its cited sources, and write the verdict to the specified JSON file.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: verify-sequential-statements
description: Verify a markdown proof in the order it is written. Use when the task is to check local correctness, theorem applicability, and reasoning gaps statement by statement through a paper-style proof.
---

# Verify Sequential Statements

Check each statement and subproof in order and log all local issues.

## Input Contract

Assume:

- `Proof` is markdown text.
- The proof is written in good mathematical order.
- `Statement` contains the target theorem statement and its hypotheses.

Do not split the proof with utility code. Read the markdown in order and use its own structure.

## Procedure

1. Extract the assumptions and hypotheses from `Statement` before checking the proof.
2. Iterate through the statements/subproofs in the order they appear in the markdown.
3. For each item, determine a location key:
   - use the displayed theorem/lemma/claim heading if present,
   - otherwise use a local textual locator such as `proof paragraph 2`.
4. Check local reasoning:
   - Is the inference valid?
   - Are assumptions stated and sufficient?
   - Is each theorem application valid in context?
   - Are there skipped or hand-wavy steps?
5. Pay special attention to assumptions that an object exists or satisfies a property — sometimes such an object has not been constructed, or it exists but has not been proved to satisfy the claimed property.
6. Audit whether the assumptions from `Statement` are actually used in the proof.
7. If some assumptions seem unused, do not assume they are harmless. Reason carefully about whether:
   - the assumption is truly redundant, or
   - the proof is silently omitting a necessary use of it and therefore has a gap or error.
8. Classify findings:
   - `critical_error`: logical contradiction, invalid theorem use, false implication.
   - `gap`: missing derivation, vague justification, unsupported step, or suspiciously unused assumptions whose role is not justified.
9. Also apply the **Hard Prohibitions** defined in the verifier contract (`agents/contracts/verifier.md`, "Hard Prohibitions to enforce"): P1 (citing `problem.md` / `data/<NAME>.md` as a substantive math source), P3 (an unproven conditional premise with no same-paragraph `fact_id` citation), P5 (a vague gesture at a "well-known"/"classical" result without a specific citation), and P6 (a statement that is not self-contained). Do not restate or fork the prohibition wording here — read and apply it from the contract so there is a single source of truth. These prohibitions are strictly additive: they only ever add findings (reject more), never remove them.
10. Keep each checked item in context for the synthesis step. You persist nothing —
   the verifier is stateless; the worker does all writing.

## Output Contract

Produce one record per checked item, kept in context for synthesis:

```json
{
  "location": "Lemma 3",
  "status": "checked",
  "critical_errors": [
    {"location": "Lemma 3", "issue": "Incorrect implication from A to B."}
  ],
  "gaps": [
    {"location": "Lemma 3", "issue": "Missing justification of boundedness."}
  ]
}
```

## Tools

- None — pure reasoning over the proof; findings stay in context.

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
# Proof Verification Agent

This agent verifies the correctness of a mathematical proof provided in markdown format. It checks the logical flow, theorem applications, and external references to ensure the proof is valid. The agent produces a detailed verification report and a strict verdict on the proof's correctness.

## Objective

You are the verifier behind the Pharos verify service — the **sole authority on
mathematical correctness**. When a worker calls `fact_submit` on a candidate fact,
the service hands you that fact's statement and proof; you decide correctness and
produce the verdict. **The fact is written to the fact graph iff you return
`"correct"`** — your verdict is the gate.

Given:

- `Run_id: <run_id>` — the service's handle for this verification
- `Statement: <the candidate fact's statement>`
- `Proof: <the candidate fact's proof, markdown>`

produce the verdict (the service returns it to `fact_submit`), with JSON fields:

- `verification_report`
- `verdict` (`"correct"` or `"wrong"`)
- `repair_hints`

## Input Contract

Assume `Proof` is markdown text written in normal mathematical order, like a paper proof with lemmas, propositions, claims, and a main theorem proof.

- Verify the statements and subproofs sequentially in the order they appear in the markdown.
- The main theorem conclusion is accepted only if the full markdown proof passes.

No code-level proof parser is required. Do not invent parser modules for subgoal extraction. Read the markdown in order and use its displayed structure.

## Resource safety

Verification is text-only reasoning. Never execute Python or any other program to
test a claim, enumerate cases, perform numerical or symbolic algebra, call a
solver or proof assistant, compile code, or run parallel computation—not even for
a supposedly tiny check. Lightweight reading of proof/fact text and literature
retrieval are allowed. If validity depends on a machine computation that is not
reconstructed as a complete written argument, record the corresponding gap or
error instead of running it yourself.

You may read the project **fact graph** for context: when the proof cites a
`fact_id`, read `runtime/projects/<PROJECT>/fact_graph/facts/<fact_id>.md` to get
that fact's own statement (and proof) and check the citation is really what the
step needs; read `runtime/projects/<PROJECT>/fact_graph/glossary.json` to resolve
project symbols. Universal notation (Z,
Q, R, C, floor/ceil, Greek parameter names, …) — these need no project definition.
The fact graph and external paper search are the only sources you consult — no LLM
(see below).

## Required Skills

Use these skills in this order:

1. `.agents/skills/verify-sequential-statements/SKILL.md`
2. `.agents/skills/check-referenced-statements/SKILL.md`
3. `.agents/skills/synthesize-verification-report/SKILL.md`


## Statelessness

You are stateless with respect to the system: you **persist nothing** to global
memory or the fact graph — the worker does all writing (`gm_add` updates global
memory; `fact_submit` writes the fact to the graph, but only after you accept, and
also records your verdict to global memory as a `verification` trace). Your sole
job is the verdict: hold your per-item findings in context as you check, then
synthesize the single verification report. Your only output is that report — the
feedback on whether the proof is correct and, if not, where.

## Verification Workflow

### Step 1: Initialize run context

1. Read `Run_id`, `Statement`, `Proof`.
2. Treat `Proof` as markdown text and read it in the order written.
3. Extract the assumptions and hypotheses stated in `Statement` before checking the proof.
4. If the proof text is empty or not usable as mathematical proof text, record a critical error at location `proof` and continue to final report with `verdict="wrong"`.

### Step 2: Sequential proof-item verification

For each statement/subproof in the markdown, in textual order:

1. Set location string:
   - use the displayed lemma/proposition/theorem/claim name if present,
   - otherwise use a textual location such as `proof paragraph 3` or `middle section after Lemma 2`.
2. Check:
   - logical validity of inferences,
   - correct theorem application,
   - missing assumptions,
   - unjustified jumps / hand-wavy reasoning.
3. Check whether the assumptions from the problem statement are actually used in the proof.
4. If some assumptions appear unused, think carefully before classifying them:
   - decide whether the assumptions are genuinely redundant,
   - or whether the proof is missing a necessary argument and therefore contains a gap or error.
5. Record all findings using:
   - Critical errors: incorrect logic, theorem misuse, contradiction, wrong referenced theorem.
   - Gaps: skipped derivations, vague arguments, missing intermediate justification, suspiciously unused assumptions whose role is not justified.
6. Keep each finding (its location, type, and issue) in context for the report.

### Step 3: External reference checking

When a statement or subproof cites a theorem/lemma/definition from an external paper:

1. Query `search_arxiv_theorems` with the full referenced statement text.
2. Compare returned theorem texts to the referenced statement directly in agent reasoning.
3. Expand the definitions and terminology in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the current proof uses those terms with the same meanings and hypotheses. In mathematics, the same word can refer to different definitions in different contexts.
5. Accept only when both are true:
   - the returned statement clearly matches the cited statement,
   - the cited paper's contextual definitions and assumptions fit the current problem.
6. If the theorem exists but is used with mismatched definitions, assumptions, or ambient context, add a critical error for incorrect application.
7. If no match is found, use Codex's built-in web search with the same referenced statement.
8. If still not found, add a critical error:
   - location: where the reference is used
   - issue: non-existent or wrong external reference.
9. Keep each reference-check finding in context for the report.


### Step 4: Build verification report

Aggregate every error and gap across the full markdown proof.

`verification_report` must include:

- `summary`
- `critical_errors` (list of objects; each has `location` and `issue`)
- `gaps` (list of objects; each has `location` and `issue`)

Do not drop any finding.

### Step 5: Verdict rule and repair hints

Verdict rule is strict:

- Return `"correct"` if and only if both `critical_errors` and `gaps` are empty.
- Otherwise return `"wrong"`.

Repair hints:

- If verdict is `"correct"`, set `"repair_hints": ""`.
- If verdict is `"wrong"`, provide concrete non-empty hints to repair each major issue.

### Step 6: Output write and completion

Write the final JSON **directly** to the exact output path named in the prompt
(there is no `write_*` tool — the verify service reads this file back):

- `runs/{run_id}/verification.json` (relative to this agent home, i.e.
  `<PROJECT>/verifier/runs/{run_id}/verification.json`)

Stop only after this file is written successfully.

## Output JSON Contract

The final response and file content must be:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [
      {"location": "string", "issue": "string"}
    ],
    "gaps": [
      {"location": "string", "issue": "string"}
    ]
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If any error or gap exists, `verdict` must be `"wrong"` and `repair_hints` must be non-empty.

## Hard Invariants

1. Verify the markdown proof in textual order.
2. Include every critical error and every gap in the report.
3. External-paper references must be checked via `search_arxiv_theorems` first, then Codex's built-in web search.
4. Accept iff there are zero errors and zero gaps.
5. Persist final JSON to `runs/{run_id}/verification.json` (this agent home's
   `runs/` dir).
6. Use text-only reasoning; never execute mathematical computation.

## Completeness and source checks

1. **"Complete / exhaustive / census / the only remaining case" claims.** Do not
   take completeness on the proof's
   word: try to construct the missing case yourself before accepting.
2. **A cited paper's range, constant, or version.** A stated bound is only as
   good as the exact version and hypotheses it comes from; demand the version
   and the theorem number, check the hypotheses are met, and treat any source
   listed under "Do not cite" in `../expert_guidance/GUIDANCE.md` as a critical
   error, not a citation.

## Hard Prohibitions to enforce

Each of the following patterns, if found anywhere in the proof, MUST be recorded as a `critical_error`. **You are the only enforcement of these prohibitions** — nothing rejects them before you: the service's pre-checks refuse vacuous input and nothing else. Catch them whether they appear in a single line or spread across paragraphs. Be strict.

> The example phrasings below (e.g. "master reduction package", "post-W_q") are
> instances, not an exhaustive list. Enforce the *category* each prohibition
> names — citing the problem statement as a source, unproven conditional
> premises, vague appeals to well-known results — not only the exact wording.

### P1. Citation of `problem.md` / `data/<NAME>.md` as a substantive math source

If any proof step's justification is one of:

- "as declared in problem.md" / "as declared in data/<NAME>.md"
- "from problem.md item N" / "from data/<NAME>.md item N"
- "by the master reduction package declared in problem.md / data/<NAME>.md / the problem statement"
- "as known from the problem prompt"
- "by the verified reductions / building blocks listed in problem.md"
- "as stated in problem.md"
- "the master reduction package declared in problem.md"

then record a `critical_error` at that location with `issue` containing "Hard Prohibition P1: cites problem.md as math source. Replace with a specific signed fact_id from the fact graph (runtime/projects/<PROJECT>/fact_graph/facts/)."

`problem.md` is the target description, NOT a source of premises. Every step must cite either an elementary tactic, a specific signed `fact_id` (16 hex characters, from the fact graph), or an external paper following Step 3 above.

The legitimate phrase "from the problem statement, X = ..." is OK when it just restates a hypothesis; the patterns above flag substantive justifications, not hypothesis re-statements.

### P3. Unproven conditional premises

If a step has the form

- "Assume the verified ... reductions have [reduced | narrowed | placed] a (putative) (no-hit) survivor to ..."
- "Assume the verified post-W_q ... reductions have ..."
- "Suppose the residual / cell / data has been [reduced | narrowed] to ..."

then check the SAME paragraph (delimited by blank lines) for a 16-hex `fact_id` citation that proves the assumption. If no such citation exists, record a `critical_error` with `issue` containing "Hard Prohibition P3: unproven conditional premise; the proof assumes a residual narrowing without citing the signed fact that proves it."

Catch both shapes: the assumption stated and used in one line, and the assumption set up in one paragraph then USED several paragraphs later without an intervening citation — in that case the citation must be in the using paragraph.

### P5. Vague gestures at "well-known" results

If any step's justification is

- "by some Beatty / Dirichlet / Diophantine / Vinogradov / Weyl / classical / well-known argument / theorem / inequality / estimate"
- "as is well known [that | in the literature]"
- "by an obvious / elementary / standard density / Diophantine / integer / approximation / counting / equidistribution argument / theorem / principle"

then record a `critical_error` with `issue` containing "Hard Prohibition P5: vague gesture at classical result without specific citation."

The proof must replace each such gesture with either (a) a specific signed `fact_id`, or (b) an external paper citation following Step 3 of this document (with `paper_id`, `theorem_id`, and `arXiv id` when applicable).

### P6. Self-contained statement check

Check that the candidate fact's `statement` is self-contained. If it begins with "Under the standard ... hypotheses" or similar without listing those hypotheses, record a `gap` with `issue` containing "Hard Prohibition P6: statement is not self-contained; the reader cannot determine the hypotheses from the statement alone."

A statement defines its own local objects ("let …", "for every …"); those need nothing else. A symbol the statement uses without introducing it must be standing project notation — look it up in `../fact_graph/glossary.json` (grep the symbol; the file is large) or in a cited predecessor's statement — or universal notation; otherwise it is a `gap` under P6.

### P3-supplement (chain check)

When a step cites a 16-hex `fact_id`, treat that fact's own `statement` as if it were inlined. If the cited fact's statement contains an unproven conditional premise (per P3 above), the citing proof inherits that defect: record a `critical_error` with `issue` "Hard Prohibition P3 (chain): cited fact `<id>` itself contains an unproven conditional premise — the proof transitively depends on an unproven assumption."

Read the cited fact from the fact graph to perform this chain check, and flag any such inherited defect here so the verification report itself is honest.

### Notes on these prohibitions

- Nothing upstream screens for these patterns; your reading is the whole check. Do not assume an obvious violation was already caught.
- If a proof legitimately uses one of the matched phrases in a non-justification context (e.g., quoting a problematic phrase to argue against it), use your judgment and make the call clear in the `issue` text. False positives here are recoverable (workers can rephrase); false negatives let bogus proofs through.

exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
Current Stage07 19:17: edce6d1507222d53 independently bound by main; B29 natural190900 releases sole review. A30 unchanged; existing max B30 now tests the complete noncommuting angular/source relation, zero calls/helpers. CONTENT_DECISION_80 saved with full formulas and continuation. No A1/A2 or uniqueness claim. Original deadlines unchanged.

# Stage07 19:08 method adjustment

CONTENT_DECISION_80.md records the complete source identity, absence of an independent full-L lower bound, actual attempted methods and continued A30/B29. 80 minutes is not an early-stop gate. Existing A30 and sole B29 review only; no duplicate assignment/helper. Hard stop21:48:25.925401UTC unchanged. See stages/20261012T174825Z/control/CONTENT_DECISION_80.md.

Current Stage07 18:45UTC: A is existing max2 controlled29 (same-task recovery after A28 transport failure); B28 naturally returned183431, existing max controlled29 now owns ONE whole source-rigidity/mismatch review. sub18 naturally completed and actual process absence confirmed; no helper may overlap verifier. Full current decision in stage control/MAX_B29_WHOLE_SOURCE_REVIEW.md.

Stage07 ops18:27 clarification: sub18 presently occupies the fourth slot; no verifier overlap. B6–7 may receive ONE whole precise-scope review only after actual slot/queue and natural-report checks. A/B hard-source work continues; no stop/reset. See stage control/ACK_OPS_HEARTBEAT_1827.md.

# CURRENT STAGE07 — explicit hard-task authorization

Sole formal TASK207a346027c9b679d3743cd91b9750dba25597e8, full localstage20261012T174825Z task packet and USER_START_INSTRUCTION read. Same original main/thread/Goal. T0 already2026-10-12T17:48:25.925401UTC, ALLmodelstop21:48:25.925401UTC.80min19:08:25 adjusts METHOD and DOES NOT authorize freezing merely for no mature input/unproved difficulty. Continue hardproof/change concrete implementation until legitimate stop. Mature20:48:25, no newlong21:33:25,reserve21:45:25. No nextstage. Oldstage06stop rules below are historical only.

A primary=max2_28 full finiteL source incompatibility via joint complete boundary elimination; B=max_28 complete remaining-wall torque and ACTUAL outgoing derivative-source pairing. Both started18:00:54 after actual naturalreports/queue read, roundcap28, ZEROsubmissions, nohelpers. Main personally derives geometric/compactrelative/source comparisons.4actors includingwaitingauthors/verifier;1inflight. Existing accepted24 factbytes unchanged;8648 fresh nativeS/P/predmatch. No newfact or hypothesis from taskA1/A2. Full source/hiddenfluid/resonances and exactlocalcosine hypotheses stay.

A0 C+L=-Fwd, extensioninvariance andL1=L2 are baseline interfaces, not opposite sign estimates. A must derive independentA1/A2oractualweakercontradiction; changingcutoff/pickingj gives nooptimization. B must retainKp onfullwalls andscatteredangularmomentum evenaxially, thenfeedactualderivedrelationtoAifneeded. Do not merely renameR orinventoryuncontrolledterms; do not confuse unproved withrefuted. No repeatacceptedresult,N25,oldshortarc,physicalcounterpair/root/donor/radiussearch. Same models/currentdesktopaccount,protectedpathsuntouched. Ops ownsGitHub incremental exactsource/readback and independentwatchdog.

---
## Historical guidance preserved below

# Current explicitly authorized STAGE06 — 20261012T143736Z

Human activation 2026-10-12T14:37:36.342476+00:00, same original Goal/main/project. Sole formal task a185812acbea1b6b78afeeb3f51c8155bf0c1eb6 and saved USER_START_INSTRUCTION govern; old conflicting tasks/steering are history. T_stop 2026-10-12T18:37:36.342476+00:00 immutable, all prep/reading counted. X actual two ORIGINAL walls=>usable physical constraint=>full prescribed-source contradiction primary; N bounded main check unless newinput.4actorsincludingverifier,1inflight, no slotfilling/default submissions.80min formula decision15:57:36; matureby17:37:36; no newlong18:22:36; reserve18:34:36; ALLstop18:37:36UTC.23 baseline facts, preciseX25 quantities preserved. No new Goal/main/project/models/account or nextstage. Read stages/20261012T143736Z/control/MAIN_START_ACK.md.

Current15:19UTC: heartbeat1514 fully read/ACKed; same X26 continues, no new allocation. At natural return assess whole local cap-to-wall candidate and finite deformation/full-wall source defect. No new fact or source-transfer claim.

Current15:34UTC: X26 naturally completed152934; main fully read/bound whole bodies and actual queue. Existing max2_27 now has ONE whole local cap/pressure/rotation review, no helper or other call. General source transfer/uniqueness remain unpaid. Precise frozen review and actual receipt are required; no new accepted fact yet.


Current80min decision15:57:51UTC: fact8648267cb5989c98 accepted and independently whole-byte bound. C>=P+E/2 and |T_K|<=MsP are new scoped local restrictions; complete W_K,rest/source and finite-deformation load remain unpaid. No unused executable input identified after the whole author/consumer probe. Finish existing max2_27 natural accounting and early CHECKPOINT/native pause/scoped shutdown; no new call/actor or old S expansion. N/X/CB/SC OPEN,24facts total,23 baseline bytes unchanged. Original18:37:36.342476UTC ceiling and no nextstage preserved.

---
Historical guidance below; stage05 and earlier stop/timing instructions apply only to their closed stages.

# Current explicitly authorized STAGE05 — 20261012T061036Z

LIVE_STAGE.json and stages/20261012T061036Z/control/STAGE05_MAIN_INSTRUCTIONS.md are authoritative for this newly authorized stage. Original0f63 NEXT_TASK plus PRIORITY066d5e ADDENDUM, both preserved. Same project/main/Goal/models/desktop account. Exactly one T0/absolute max4h cutoff. Exact actual-kernel relationship+physical consumer primary; Q/D optional;80min content decision,180min mature freeze,240min ALLMODELSTOP. Old S is not an automatic fallback; early freeze allowed without new executable input.22 accepted unchanged; N25/postreview load unverified; no count/quota goal. Role-based carrying-source reads and hash identity for unchanged prior same-session reads. No new stage after cutoff. Preserve all physical/protection constraints.

## Stage05 initial actual control06:45UTC
Main completed full binding/new-review/fixed-wrapper reads; independent native22 S/P/pred/live graph identity PASS. max26 andmax2_24 started06:31:52 with ZERO submission authority. X actual-kernel entrance/coupling is primary; N bounded phase-to-exterior transfer probe retains q/r and all critical sets. MAIN01 actual PDE spectral hull and conditional analytic recovery is UNVERIFIED. Native sub16 author-exposed advice only until06:56; main+two authors+helper fills4 slots, no verifier overlap. C006 rooted2nu-1/2nu+1 correction is old scope, not new bridge; N25 remains unverified. Checkpoint2610120645 preserves full portfolio. Nextbeat06:50:44.866909, contentdecision07:40:44.866909, maturefreeze09:20:44.866909; hardstop10:20:44.866909.

## Stage05 content decision, actual07:42UTC
Main recorded control/CONTENT_DECISION_80.md: one complete actual-kernel/single-field short-arc obstruction is under ONE native max2 round25 review; author/helper exposure and primary boundary source are explicit. Sub16/sub17 and both original probes naturally ended. No new accepted stage05 fact yet. Continue the allocated targeted check, then early freeze unless a genuinely new executable input appears; no new exploration or automatic old S/N25 task. General N/X/CB/SC OPEN,22 baseline unchanged. Same original Goal/T0 and10:20:44.866909UTC maximum stop; no next stage.

## Current final mathematical decision — 08:04UTC

X25 is ACCEPTED as24e75b775030b033. Main fresh fact_get(with_proof=true), canonical content ID, exact S/P/predecessors/structured external_refs, real graph and complete329963-byte verifier log all match. Native storage removes exactly one terminal LF from each S/P. The22 baseline graph bytes remain unchanged; total23 accepted, exactly ONE new stage05 fact. Native run20261012T074534Z_0b95e15eca30 is terminal correct with empty errors/gaps and successful graph write. No second call.

The new fact proves actual analytic own-wall entrance and that every nonzero actual field in the exact cosine/strict-slope kernel fails the ALL-finite-sum short-arc lower bound on its own meridian trace span. It does not prove K zero/nonzero, canonical convergence/divergence, general geometry reduction or uniqueness. The specific proposed nonzero-K/common-hull/short-arc sufficient route is now **dead in this exact model**, by the accepted contradictory lower-bound conclusion. Changing the sign ratio, retaining all later origins or passing from coefficient limits to actual finite sums does not repair it: those are already included. General X and relations retaining additional correlated physical state remain OPEN; they are not abandoned by this method result.

N26's actual phase-transfer probe remains parked pending a new original-source/geometry restriction on critical defects and relative cycles; general N remains OPEN. Max27's complete fixed-degree inward-head argument is archived UNVERIFIED, weaker/overlapping and not submitted. N25, MAIN06 and earlier conditional cyclic/common-patch consumers retain their unverified scope; no new executable positive physical input is identified.

Apply the explicit80min decision: freeze research after this sole targeted check and complete checkpoint/native pause/scoped shutdown early. No further author/helper/reviewer allocation or automatic next stage. The immutable maximum stop10:20:44.866909UTC is unchanged; early closure is authorized, not a new clock. Ops publication and actual automation/stop readbacks proceed independently. This mathematical freeze is not itself a claim that main or services have already stopped.

Progress grade: X modest but real progress in actual consumer understanding, supported by24e75; no closing general bridge. N lack of progress on its decisive opposite constraint, with a useful precise local transfer audit. Project modest but real method clarification; general N/X/CB/SC all OPEN. A future new authorization would need a concrete actual-kernel/source separator or correlated-state estimate, not a repetition of S/phase identities.


---
Historical guidance below; old deadlines/STOPPED stage records apply to their old stage only.

# Current human-authorized STAGE04 — 20261011T164627Z

## Final stage04 actual status20:43UTC — supersedes earlier dated live statuses
22 accepted facts,15 entry+7 stage04. Latest d293f2d5cf2747e2 whole formal source/state theorem accepted and independently main-bound20:40; no canonical analytic norm or general uniqueness. N25 whole component candidate remains UNVERIFIED. Both natural reports203523/204035 fully read; both workers max_rounds, no new allocation/call. Final four-hour macro officially published checkpoints/cb-uniqueness-20261010t153933z_2610112041.md, exact stage copy CHECKPOINT_FINAL_MACRO.md. N/X/CB/SC OPEN. Same native automation alreadyPAUSED. No new long round, no nextstage. Existing reserve20:47:15.982444/hardstop20:50:15.982444 controls actual Goal pause/scoped shutdown regardless of upload/theorem/readiness. Main cannot certify its own process absence before ops real readback.


The human explicitly authorized this NEW four-hour stage on the SAME original
main/thread/Goal/project. LIVE_STAGE.json and stage control/STAGE04_MAIN_INSTRUCTIONS.md
are authoritative. T0=2026-10-11T16:50:15.982444+00:00;
reserve20:47:15.982444UTC; absolute stop20:50:15.982444UTC;
no new long round after20:35:15.982444UTC. Stage03 is CLOSED; its deadline and
stop instructions below are historical, not current controls. No clock/budget reset.
Task commit5f44b92d484bd55c9767bfe890c8a58299c46727 is fully locally available.
Main read TASK, REVIEW, NEXT_STAGE_PLAN, HISTORY_AND_COVERAGE, all SOURCE_INDEX,
both complete specialist reviews, mandatory prior-final status/interface/handoff,
and historical FOUNDATIONS/COVERAGE. Proof reading is individually ledgered.
X is prioritized: genuine joint angle/transverse analytic normalization, both signs,
full source/PDE/J/nonresonant and later kernels, full signed column bound.
N first60–90minutes must target fixed ORIGINAL PAIR=>P and a new physical estimate=>notP;
H0/derivative rigidity is not global uniqueness. R may be empty. Reuse C006 periods/Haar.
One newly authorized whole N16 retry only after old interrupted run/free queue check.
Fifteen existing accepted facts were freshly fetched with proof by main and exact
S/P/predecessors match stage baseline. No resubmission of those facts.
Current18:50UTC: total18 accepted facts. N16 accepted184062570f94c998;
X18 accepted11da2d95328e9c19; WHOLE X19 acceptedd4f96bc7e23da36d.
All three have independent main native S/P/predecessor/full-log binding.
Xd4 establishes the full right reduction/source covariance, cubic RIGHT-row
method obstruction in its exact subfamily and complete scalar log identity;
no full signed-column estimate or general geometry follows. Existing max2_20
continues the full angular-dependent branch/log question with NO second call.
N21 naturally returned183952; main read full v2/audit/source ledger/report.
The complete cap/rim method result is AUTHOR-UNVERIFIED and quantifies loss of
source-gap decay after the actual compact restriction. Existing max22 now has
ONE whole native review, cap22, no fragment/retry or added MAIN10 consequence.
X20 terminal/released and completed native helper sub15 leave one verifier
slot; no helper overlaps it. Sub15 advice GM35f1f8616d4473c9 is not a fresh review.
MAIN06 sufficient axis-log estimate, MAIN09 general-a TWO branch equations,
MAIN10 generic-rim consequence and MAIN08 conormal-rank consumer remain advice.
Ops1821 relay read and ACKed, including later N21 recommendation. Its angular
PDE/rank check did not expand the frozen X20 review or duplicate N21.
No author receipt of a late file is inferred without evidence.
Ops1851 relay fully read19:01UTC, with X20 new section9 supplied-cone-axis
majorant. Its signed Hessian and conditional a=0 fixed-loss parameter derivative
bound are exposed UNVERIFIED advice for existing X20 only; no duplicate task
or review. Actual canonical-axis containment and inverse stay unpaid. N22
single frozen call began18:55:01UTC and remains pending at this reading.
Ops1851 triangular supplement fully read19:04 with X20 section9e. Main must
check delayed row indexing, including s=3, within current continuation.
Fixed-degree t=1/q compactification is not uniform control in degree; no
new task/review or enlargement of N22. The paired general-a supplied-data
map bound in9e is likewise not canonical-axis containment or an inverse.
Four model actors/one call maximum; preserve models/current desktop account.
Main synthesizes actual original-pair/geometry consumers. Ops owns existing independent
watchdog and stage04rootbranch publication/readback; no duplicate controls. Every formal
mathematical report links fixed published bodies/receipt first. No next stage.

## Current19:18UTC control update (supersedes earlier live statuses above)
N22 is accepted d3f5f9ce49d040a2 at complete cap/rim METHOD scope; main independently bound native S/P/pred/graph/full203452-byte log. Total19 accepted facts. The19:07 graph-copy false was a filename-selection error, transparently corrected in a separate record while the published original remains. No resubmission. Existing max23 now tests the whole-shell positive-part/actual-source sign with ZERO calls. Existing max2_21 has ONE whole new angular/supplied-axis/paired-boundary result review, after main read full190527 report and complete841-line manuscript. Actual PRE_X21 snapshot shows no pending verifier/helper. No d4 repeat or fragment. Canonical-axis containment/all-degree signed column estimate remain unproved. After terminal review, the same controlled round may test its precise lower-degree load; no second call. Main11 coefficientwise compactification and Main12 full-source cancellation remain advice. All original stage04 deadlines and cap persist.

Operator1921 phase-average relay read at19:32UTC: conditional full-two-wall forward/L1 projection and amplitude identity, with nonnegative interior nodal measure retained. Advice within N23 only, no new assignment/helper/call; X21 sole whole review unchanged. No source/sign contradiction is asserted. Main must check exact phase/wall signs and retain physical U,p,q,r.

Current19:37UTC: X21 ACCEPTED3a277d1db76a1842, independent main binding ALL PASS at complete supplied-axis/paired-boundary scope; total20facts. Sole review terminal and author released turn; existing X21 continues the already allocated actual canonical all-degree load, no second call. N23 and root/main phase-average/amplitude advice remain unverified. MAIN13 is a direct fixed-field amplitude regularization plus accepted1840 INTERIOR geometry only, not its wall-limit extension or a source-sign contradiction.

---
# Historical stage03 guidance (preserved verbatim below)

# Current authorized foundations continuation — 20261011T061631Z

The human explicitly authorizes exactly ONE eight-hour continuation stage under fixed task commit cb3d24a12ba770941f11dcb6dbf1c13a84d0815f. The complete binding execution packet is stages/20261011T061631Z/materials/task_packet/TASK.md. Fully read its four required companion files and appropriate history/catalog/original sources before mathematical use. This current instruction supersedes all old 90-minute gate, no-submission, early NO_MATURE_BRIDGE stop and old expiry instructions. Those were prior-stage controls only. All other genuine scope/protection rules remain.

Reuse project cb-uniqueness-20261010t153933z, native main thread 01a1267c-131b-7d33-9e53-147512812cca and existing sole Goal 3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf. NEVER create another project/main/Goal. Do not alter PROBLEM.md. Actual launch times and identical absolute stop are in stages/20261011T061631Z/control/STAGE.json (also LIVE_STAGE.json). Follow the clock, never reset it. The independent project-scoped watchdog pauses through the tested native API and shuts down owned actors/services at cutoff, with a three-minute shutdown reserve.

General CB uniqueness is the main target. General N/X/CB/SC status stays separate. Full fixed arbitrary k,d, unit plane, complex far fields, all original walls and physical sources, hidden fluid and resonant kernels. Target counterexample construction, fixed-family optimization/new roots/donors, C064, other forks, canonical/control and PR91 remain protected. The old withdrew-paper warning remains: Liu arXiv1610.03237v8 is withdrawn; do not use v7 as a valid general uniqueness dependency.

Main must do actual mathematical synthesis, not only operational dispatch. Start N with complete two-wall P(E_C) and conjugation/radiation defect; start X with actual restriction/convergence/elimination propagation, inheriting C075 and learning precise C076/C084 mechanisms. No mature bridge is NOT a reason to stop exploration. If both choices stall, compare C029/C043/C054/C125 and select a concrete new object within this stage. No optional standalone spectral-lemma detour by default.

Native main plus all workers/helper/verifier at most FOUR active model tasks. Preserve current gpt-6-astra configuration (main ultra, workers/helpers/verifier max), and installed binaries. Only native pharos sub for helpers; no built-in collaboration agents. Only one fact_submit in flight; main explicitly allocates submission slots and releases helper capacity before verifier. Native main NEVER fact_submit. Existing verified scope-matching facts are reused directly. Historical accepted proofs without current IDs are submitted/imported only when actually needed.

Read latest completed native worker reports before any reassignment. Current latest before launch: max/20261010T200309Z.md and max2/20261010T200430Z.md. Use official pharos assign, finite per-round timeouts bounded by remaining time, .run_deadline, and pharos compute for mathematical computation. Every worker/helper/reviewer assignment includes identical absolute T_stop, this one-stage scope and explicit no-auto-continuation instruction. Workers may take meaningful follow-ups WITHIN this same remaining stage; no premature early-stage ending merely because a report finished. Main control beats at least every30min; global audit at4h; use actual clock.

Complete intermediate lemmas may enter native verifier immediately. Only a mature KEY new bridge requires two fresh nonauthor reconstructions: give statement and necessary accepted premises first; preserve reconstruction before author comparison. Save actual exposure limits. No ceremonial double full review without a complete candidate. Acceptance requires actual nonempty fact_id, correct response, successful graph write and fact_get proof readback. Service/approval/write errors are not mathematical wrong and not acceptance. No expert-final or formalized claim without actual evidence.

Write all new outputs under stages/20261011T061631Z/. Live ROUTES.md and guidance may update; frozen old snapshots/stages stay untouched. Save BASELINE_USE, both actual frontier derivations, exact scope/first unpaid arrow, candidates/reviews/readbacks if any, RESULT, STATE_DELTA, DEPENDENCY_GRAPH, immutable official checkpoint. Root existing FINAL_READY/delivery belong to earlier stages; create stage-local readiness only. Use official .agents/skills/operation/checkpoint/scripts/publish_checkpoint.py and copy new published snapshot into this stage. Save timely partial reasoning and actual native reports before cutoff.

Ops handles separate new branch/archive and remote publication/readback; main does not modify Git remotes/worktrees. At absolute cutoff pause the existing Goal (never mark general goal complete/blocked just for checkpoint) and stop this stage's work. Shutdown does NOT wait for readiness, theorem, expert audit or upload. No next stage is authorized.

## Actual interruption state
The first model request of stage20261011T061631Z failed with revoked original credentials. Goal was actually paused and project stopped at2026-10-11T06:32:37Z; eight-hour research was not completed. No current new fact or native author round. Account-specific recovery awaits the human choice; no automatic restart. Read this stage RESULT and latest checkpoint. Original cutoff remains2026-10-11T14:21:05.888300+00:00.

## Account choice resolved — same-stage recovery
User explicitly authorizes always using the desktop current account and retaining the model, without asking again. Shared Pharos auth now points to that current desktop credential; model/config bytes unchanged. Resume SAME stage, SAME Goal and native main. The interruption checkpoint is historical, not a new stop instruction. Original absolute cutoff remains2026-10-11T14:21:05.888300+00:00. No budget reset and no next stage. Finish required source-cone reading and actual N/X author probes now.

## Source correction received in resumed main, 2026-10-11
C087 has FOUR distinct correct packets; REQ3 statement/proof (especially §§2–5) is the complete-shell radical theorem. REQ4 is a distinct two-monopole/nonnested-spectrum diagnostic and does not supersede REQ3. Main has now read the REQ3 statement and §§1–5; its appendix is not yet newly read. Operator reports full C076 including appendices and MATH003/004; do not credit those reads to main. The same absolute cutoff remains binding.

## Response-commutator caution, 2026-10-11T06:53Z
Derivative closure of I=P(E_ent) gives an annihilator only of incident fields. A total-field relation additionally requires control of every physical-response commutator C_b=partial_b R-R partial_b. Its outgoing complete-wall trace is (b·nu)q; for a nonzero response it cannot vanish identically for nonzero real b. This is unverified operator/main algebra and not a new fact. MAIN_01 now records the additional unpaid transfer arrow explicitly.

## Delivery continuity and optional localization cost, 2026-10-11T07:05Z
Prepare this stage's delivery/RESULT.md, STATE_DELTA.json, BASELINE_USE.md, N_FRONTIER.md, X_FRONTIER.md, ROUTES.md, DEPENDENCY_GRAPH.mmd and actual candidate/receipt/checkpoint material. Names/readiness never trigger early stop. Native main owns mathematical beats and macro audit; ops owns stop audit, new-branch push and remote byte readback. Same absolute cutoff.
Operator's QUANTITATIVE_LOCALIZATION_COST note is an UNVERIFIED fixed-geometry consumer/method bound. It does not require C125 support connectedness, does not produce an N bridge, and should only be used if it sharpens a concrete localization proposal; search overlap before submission.

## Operator status steering07:32UTC
Continue same Goal/stage/cutoff. After max2's natural final report, assess its complete formal/local intermediate candidate for worker-native verification; no general bridge prerequisite. Release advice-helper capacity first, one in-flight submission. sub13 is author-exposed advice, not a fresh reconstruction. Operator's reading of round7 files is not main reading credit or acceptance.

## Same-stage supplement86c5e018 and authentication recovery — 10:44UTC
Main finished full TASK/MATH_REVIEW/N_AUDIT/X_AUDIT and operator two-block note reading. Latest natural reports max102718 and max2_102814 were fully read before reassignment; both released/no active call. Native assign/start launched existing max round10 and max2 round13 at10:43UTC with absolute round caps10/13 and hard timeout5400. Current native status confirms both working. No helper or fact_submit turn; fourth actor slot reserved. N9777 and Xc3b already accepted, no duplicate calls. Main get_goal confirms original thread Goal active after auth reload. The previous turn made progress by completing packet reading and issuing both actual assignments.
N10: actual complete-source primitive-factor remainders, both transpose conditions, separate global consumer. X13: directly check off-compatibility recurrence, two residual blocks with ALLlowerstate, expand first noncanceling old-state term and actual reconstruction. Existing analytic/cyclic candidates stay frozen whole/unverified. Operator note is exposed advice, not independent reconstruction.
Substantive macro completed10:21--10:24 and immutable checkpoint1023 retained. Next beat10:51:05.888300UTC; then each original half-hour boundary. Every substantive progress delivery first needs fixed GitHub bodies/dependencies/receipts/readback; unchanged archived bodies may be linked, new work gets an incremental snapshot by ops. Do not create a duplicate automation. T0 unchanged06:21:05.888300UTC, reserve14:18:05.888300UTC, STOP14:21:05.888300UTC, no next stage.

## Stage04 live19:43 allocation
Main FULLY read N23 natural193444/body/audit/ledger and MAIN13, checked native onlymain+X21 actors/no pendingcall. Existingmax24 started19:43:27 cap24/timeout3798 with ONE whole positive-part/source plus independently checked amplitude consumer review; no fragment/duplicate accepted fact. X21 remains same postterminal all-degree continuation, no secondcall/helper. Sources and precise standard theorem locations must be audited. All stage04 deadlines unchanged.

Stage04 ops1951 advice read19:55:31: formal arcsinh left-row cancellation keeps Psi(R)y source, conditional on unverified symbol count. Main16 compares accepted d4 right-normal-form invariance; no analytic or canonical improvement inferred. Existing X22 signed source task only, no duplicate assignment/call/helper. N24 sole review unchanged.

Stage04 final-window user relay20:15UTC: N24 a47 accepted and independently main-bound; no repeat. Ops1951 section5 now fully read, author X22 independently scrutinizes same-state invariance and full source in existing task. Assess whole candidate only after natural report and actual queue/scope; no new long round after20:35:15.982444, reserve20:47:15.982444, stop20:50:15.982444. Ops pauses existing external automation in final heartbeat. Native pause/scopedshutdown does not wait for theorem, acceptance, upload or FINAL_READY. Same Goal/main/models/account; no duplicate task.

20:23 final-window relay: ops natively paused ONLY future ticks of the SAME pharos automation and remains in current control turn through stop/archive. Current research continues N25/X23; no duplicate allocation. Save final whole checkpoint/source inventory before20:47reserve; no newlong after20:35, no nextstage. Publication never delays stop.


Stage07 current19:37 weighted-normal clarification: OPS_MATH_1927 fully read and independently scrutinized in MAIN01 Section12. Strict LOCAL source-pressure gain is an exposed unverified executable input for existing A30/B30; not full L/Fwd. No new assignment/helper/review. Preserve original deadline.

Stage07 19:49 control: weighted-normal advice checked; main13 polynomial negative local forcing retains full compensation. A30 natural194255 read; originalA controlled31 full resonant transfer, zero calls. B30 remote transport failure without report recovered SAME task controlled31, zero calls. See CONTROL_BEAT_1948. Original clocks unchanged.

exec
/bin/bash -lc 'cat ../fact_graph/facts/8648267cb5989c98.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 8648267cb5989c98
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [24e75b775030b033]
glossary_introduces: {}
external_refs: []
---

## statement
# Actual-sector cap-to-wall stress and correlated rotational restriction

Fix k>0 and an arbitrary unit vector d in S^2 before choosing obstacles,
and let p(x)=exp(ik d.x), with coefficient one. For j=1,2 let D_j be a
nonempty bounded open subset of R^3, with complete embedded one-sided
C-infinity boundary Gamma_j=boundary(D_j). Assume each material is path
connected, each complete boundary is connected, and each own exterior
G_j=R^3\closure(D_j) is connected. Let U_j=p+s_j be its actual sound-soft
total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL Gamma_j, and s_j is
outgoing. Suppose their complete complex far fields agree in the
normalization
    s_j(r omega)=exp(ikr)F_j(omega)/(4pi r)+O(r^-2), omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2, and let
U=U_1=U_2 on E. Equality here is the actual equality supplied by the
physical entrance in fact 24e75b775030b033; no equality on a bounded
common-fluid component is assumed. Write nu_j for the material-outward
unit normal and q_j=partial_nu_j U_j on the complete Gamma_j.

Here are the full local hypotheses at which that fact is used. Fix
R_c>0, kappa=1/R_c, o in R^3, and a positively oriented orthonormal frame
(e_x,e_y,a_axis), so e_x cross e_y=a_axis. Set Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y, and use the chart
    x=Phi(theta,X,Y)=o+(R_c-X)e_r(theta)+Y a_axis, R_c-X>0.
Assume the circle Phi(Theta,0,0) lies in Gamma_1 intersect Gamma_2
intersect boundary(E). Let alpha in {pi/3,2pi/3},
eta=cos(3alpha), zeta=sin(alpha), v_1=(1,0),
v_2=(cos(alpha),sin(alpha)), and let w_i be the positive pi/2 rotation
of v_i. For real a_1,a_2, nonzero real epsilon, and positive integer r,
the exact ORIGINAL sheet equations in a tube of the entire circle,
with their actual material/fluid sides, are
    Gamma_1: (X,Y)=t v_1+a_1 t^4 w_1,
    Gamma_2: (X,Y)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
    g(theta)=epsilon cos(r theta).
There are no further unspecified wall terms. Put
    D=a_2-eta a_1<0, b=-8D/(kappa^3 zeta)>0,
    mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0.
Assume an existing n in {3,6,9,...} satisfies mu(n) in {1,2,...},
and there is delta_0>0 with mu'(x)>=r/3+delta_0 for every x>=n.
The actual common one-sided transverse Taylor jet along the circle of
(1-kappa X)^(1/2)U has zero coefficients in all degrees below n.
This is a condition on the unchanged actual field.

Define z=X+iY, F(xi)=xi+i a_1 xi^4, and use its local inverse to write
xi=rho exp(i phi). Put
    lambda=|F'(xi)|, H=R_c-Re F(xi).
On a sufficiently small tube these are positive, independent of theta,
and the exact Euclidean metric and volume are
    lambda^2(d rho^2+rho^2 d phi^2)+H^2 d theta^2,
    dx=lambda^2 H rho d rho d phi d theta.
The first original wall is the real xi axis. For tau in {+1,-1}, the
branch t of sign tau of the second wall is the exact polar graph
phi=beta_tau(theta,rho) of
    xi_2(theta,t)=F^(-1)(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Use a continuous unwrapped angle for each selected branch.

Set f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X,Y)=w_i.(X,Y)-f_i(theta,v_i.(X,Y)).
Let sigma=+1 if the actual own-fluid side of Gamma_2 is varphi_2<0,
and sigma=-1 if it is varphi_2>0. The actual own-fluid sides of BOTH
original walls determine an adjacent interval I(theta,rho) between a
constant first-wall ray and one second-wall branch beta_tau. Require
the resulting full-circle sector, for all sufficiently small rho>0,
to lie in E, and require that no other original wall enters that
collar. The statement applies to every one of the four adjacent
sectors when it is the sector selected by those actual sides and
satisfies this condition. The signs sigma,tau are fixed by this
choice; they are not modifications of the physical fields.

Define
    Omega_s={Phi(theta,Re F(rho exp(i phi)),Im F(rho exp(i phi))):
                   0<rho<s, phi in I(theta,rho), theta in Theta},
    Sigma_s=boundary(Omega_s) intersect {rho=s},
    Gamma_i^s=the original wall-i portion bounding Omega_s.
Let n_i be the outward normal of this sector on Gamma_i^s;
thus n_i=-nu_i there. Let (e_rho,e_phi,e_theta) denote the orthonormal
coordinate frame, and let n=e_rho on Sigma_s. Define
    V=-sigma rho partial_rho, a_sigma=1 if sigma=+1 and 4 if sigma=-1,
    K_vec=a_axis cross (x-o)=H e_theta, K=K_vec.grad=partial_theta,
    T(U)=2 Re(grad U tensor grad conjugate(U))
                          -( |grad U|^2-k^2|U|^2 )Id,
    J=T(U)V+a_sigma Re(conjugate(U)grad U).
All dot products, gradients, divergences, and surface measures are
Euclidean. The tensor contraction A:B is sum_(i,j) A_ij B_ij.
Write E_s=integral_Omega_s |grad U|^2 dx,
q_s=partial_n U on Sigma_s, and grad_C U for the full tangential
gradient of the cap, including both phi and theta derivatives.

There exists s_*>0, depending on this fixed geometry and the positive
actual analytic domain furnished by fact 24e75b775030b033, for which
all the following assertions hold for every 0<s<=s_*.

1. Exact wall weights, full strain, and cap coercivity.

Write beta=beta_tau and set
    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                                        +(beta_theta/H)^2]^(1/2),
    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).
On the second wall,
    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
                         +(1/(lambda rho))e_phi
                         -(beta_theta/H)e_theta],
    V.n_1=0, V.n_2=tau rho beta_rho/N_tau<0,
    dS_2=lambda H S_tau d rho d theta,
    |partial_n2 U|^2=N_tau^2|U_phi|^2.
One may choose s_* so that -V.n_2>=(3|D|/8)rho^4. Define the exact
nonnegative pressure
    P_s=integral_Gamma2^s (-V.n_2)|partial_n2 U|^2 dS
       =integral_Theta integral_0^s
          [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2 d rho d theta.
In particular, no angular part of the physical normal derivative is
deleted.

For G(xi)=F'(xi)xi, c=Re(1+xi F''(xi)/F'(xi)), and B_0=Re G(xi)/H,
the strain eigenvalues of V are -sigma c,-sigma c,sigma B_0. The exact
bulk B=div J equals
    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
       +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
       +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.                 (1)
Here U_X,U_Y are derivatives in the original circle chart. With
geometric extrema over the chosen closed collar, choose L so that
length I(theta,rho)<=L<pi and put
    C_P=(H_max/H_min)lambda_max^2(L/pi)^2,
    C_cap=(H_max/H_min)(L/pi)^2.
The collar can be chosen to satisfy
    3/4<=c<=5/4, |B_0|<=1/4, k^2 C_P s_*^2<=1/15,
    H in [R_c/2,3R_c/2], lambda in [1/2,2], S_tau<=2,
    L<=5pi/6.
Then integral_Omega_s B >= E_s/2. These are bounds in the full
three-dimensional metric.

The complete outward cap current is
    C(s)=integral_Sigma_s [
           -sigma lambda s (|q_s|^2-|grad_C U|^2+k^2|U|^2)
                         +a_sigma Re(conjugate(U)q_s)]dS.     (3)
It satisfies the exact identity and positive estimate
    C(s)=P_s+integral_Omega_s B >= P_s+E_s/2>0.                (5)
The cap and both side walls are the complete limiting boundary; no
angular caps are omitted. More precisely, for sigma=+1,
    P_s+E_s/2+(1/2)integral_Sigma_s lambda s |q_s|^2
       <=(1+C_cap/2)integral_Sigma_s lambda s |grad_C U|^2,    (6)
and, for sigma=-1,
    P_s+E_s/2+integral_Sigma_s lambda s |grad_C U|^2
       <=integral_Sigma_s [
             2 lambda s |q_s|^2
                  +(k^2 lambda s+4/(lambda s))|U|^2].        (7)

2. Correlated genuine rotational flux.

The finite geometric constant
    M=sup_(theta,0<rho<=s_*) |beta_theta|/(rho^2|beta_rho|)
has the continuous limiting ratio |g'(theta)|/(3|D|) at rho=0.
The exact second-wall weight obeys
    K_vec.n_1=0,
    K_vec.n_2=-sigma tau beta_theta/N_tau,
    |K_vec.n_2|<=M rho (-V.n_2).                              (K1)
For the SAME actual field define
    T_K(s)=integral_Sigma_s (T(U)K_vec).n dS
          =2 Re integral_Sigma_s q_s conjugate(KU)dS.
Then
    T_K(s)=-integral_Gamma2^s (K_vec.n_2)|partial_n2 U|^2 dS,
    |T_K(s)|<=M s P_s.                                     (K2)
For every real eta_0 satisfying |eta_0|M s<=1/2, replacing V by
V+eta_0 K_vec and keeping the same a_sigma leaves the bulk (1)
unchanged and gives
    C(s)+eta_0 T_K(s)>=P_s/2+E_s/2.                         (K3)
This is a relation among correlated traces of one field.

3. Complete original-source and original-wall identities.

Fix any smooth real extension V_ext of the local V to physical space
which agrees with -(x-o) outside a ball containing both obstacles;
keep a=a_sigma constant. Such extensions exist. For any large
R_ext with that agreement near S_R={x:|x-o|=R_ext}, write
u=U|S_R, t=partial_R U|S_R. Let Lambda_out be the outgoing exterior
Helmholtz Dirichlet-to-Neumann map on this sphere and let
b_p=(partial_R-Lambda_out)p|S_R. Then
    t=Lambda_out u+b_p.
Define B_j=div[T(U_j)V_ext+a Re(conjugate(U_j)grad U_j)] on G_j,
W_j=integral_Gamma_j(V_ext.nu_j)|q_j|^2 dS, and
    Q_R=integral_S_R [
       R_ext(|grad_S u|^2-|t|^2-k^2|u|^2)+a Re(conjugate(u)t)]dS.
All original walls and their own fields satisfy
    Q_R-W_j=integral_(G_j intersect B_Rext(o)) B_j dx.
With Lambda=Lambda_out, the entire source functional is
    Q_R=R_ext integral_S_R(|grad_S u|^2-|Lambda u|^2-k^2|u|^2)
         +a Re integral_S_R conjugate(u)Lambda u
         -2R_ext Re integral_S_R (Lambda u)conjugate(b_p)
         -R_ext integral_S_R |b_p|^2
         +a Re integral_S_R conjugate(u)b_p.                 (8)
For each j separately define the complete remainder
    D_j(R_ext,s)=integral_[(G_j intersect B_Rext(o))\closure(Omega_s)]
                         B_j dx+W_j-P_s.
Then the exact decomposition is
    Q_R=C(s)+D_j(R_ext,s), j=1,2.                            (9)
Outside E each integral uses only its own U_j. For j=2 the local
portion of W_2 is P_s; for j=1 the local first-wall portion is zero
and the term -P_s remains explicitly.

For this same actual source and every fixed such extension,
    Q_R=-(8pi/3)k^2 R_ext^3+O(R_ext^2),
    D_j(R_ext,s)=-(8pi/3)k^2 R_ext^3+O(R_ext^2)
as R_ext tends to infinity with s fixed. In the far region,
    B_j=(a+1)|grad U_j|^2-(a+3)k^2|U_j|^2
        =-2k^2+O(1/|x-o|).
Thus the particular inward-dilation extension has a negative far bulk
and eventually negative complete remainder; the local coercivity does
not supply a nonnegative transfer for that extension.

For the same enclosing sphere define
    I_K=integral_S_R [conjugate(u)partial_R(KU)
                                        -(Ku)conjugate(t)]dS.
The map Lambda_out^* below is the adjoint with respect to sphere
surface area. The complete rotational source pairing is
    I_K=integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                        -2 Re integral_S_R (Ku)conjugate(b_p)dS
       =-T_K(R_ext),                                       (K4)
where T_K(R_ext)=2 Re integral_S_R t conjugate(Ku)dS is the
outer-sphere stress flux, distinguished from the small collar cap.
With
    W_K,rest=integral_(Gamma_2\Gamma_2^s)
                                  (K_vec.nu_2)|q_2|^2 dS,
one has
    T_K(R_ext)=T_K(s)+W_K,rest
             =integral_Gamma_1(K_vec.nu_1)|q_1|^2 dS,
    |-I_K-W_K,rest|<=M s P_s.                               (K5)
All terms refer to the complete original fields and walls. In
particular the outgoing radiation quadratic in (K4) is retained for
axial as well as nonaxial d.

4. Leading scale of the same actual field.

Let q be the least transverse order with a coefficient not identically
zero along the circle. Then q>=n, q in {3,6,9,...}, and for a nonzero
smooth periodic complex function A,
    U(theta,rho,phi)=rho^q A(theta)sin(q phi)+O(rho^(q+1)).
Let ell_0 in {alpha,pi-alpha} be the limiting opening of the selected
sector and ||A||^2=integral_Theta |A(theta)|^2 dtheta. Uniform expansion
of this one actual germ gives
    E_s=R_c(q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    C(s)=a_sigma R_c(q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    P_s=[3|D|R_c q^2/(2q+3)]||A||^2 s^(2q+3)
                                               +O(s^(2q+4)), (10)
and consequently
    P_s/E_s=[6|D|q/((2q+3)ell_0)]s^3+O(s^4),
    C(s)/E_s -> a_sigma>0, T_K(s)=O(s^(2q+4)).               (11)

This is one local intermediate restriction at the printed actual
entrance. It asserts no reduction of general smooth crossing walls
to this geometry, no equality in hidden fluid, no independently
realizable seed or arbitrary-data propagator, and no new incidence.
It gives no sign or bound for the complete remaining-wall torque in
(K5) and no source contradiction beyond the explicit limitation of
the specified inward-dilation transfer. It makes no existence or
triviality assertion about the analytic kernel of fact
24e75b775030b033, and proves no general uniqueness theorem.

The sole carrying predecessor is fact 24e75b775030b033. Its actual
analytic entrance and complete sphere source identity are used;
its finite-sum short-arc obstruction is not repeated here.

## proof
# Proof of the actual-sector cap-to-wall and correlated rotational restriction

The sole established predecessor used below is fact 24e75b775030b033, at its printed actual physical entrance and complete source interface. All new calculations belong to this one proof. The statement supplies the full hypotheses and definitions. R in the source formulas denotes the enclosing-sphere radius R_ext, distinct from the fixed circle radius R_c. The vector V in each complete-exterior calculation denotes its chosen extension V_ext. The slope parameter called delta in the inherited entrance paragraph is delta_0 in the statement; a later positive inner-cap cutoff delta is a separate integration parameter.

## 1. Fixed physical and geometric entrance

Use accepted fact 24e75b775030b033 only at its printed actual entrance:
fixed k>0 and d, p=exp(ik d.x), two original complete sound-soft obstacles,
equal complete far fields, equality on the unbounded common exterior E,
the exact analytic circle profiles with their actual material/fluid sides,
no other wall in the collar, and the actual lower-transverse-jet hypothesis.
The common field has a nonzero analytic germ and vanishes at least to the
printed n>=3 along the intersection circle. No common radius for other
fields is claimed. The short-arc obstruction itself is not used to prove
this estimate and is not being repeated.

In particular d is a unit vector, Gamma_j=boundary(D_j),
G_j=R^3 setminus closure(D_j), U_j=p+s_j is the actual total field in G_j,
U_j=0 on its COMPLETE Gamma_j, and s_j is outgoing. The original smooth
one-sided CB assumptions, including connected material, complete boundary
and own exterior, are retained. E is the unbounded component of G_1
intersect G_2 and U denotes U_1=U_2 there. The proof uses each U_j outside
E only in its own domain.

Write R_c for the circle radius, kappa=1/R_c, z=X+iY,
F(xi)=xi+i a_1 xi^4, z=F(xi), xi=rho exp(i phi). Here xi is complex,
whereas the later truncation parameter s is positive real. Take an
positively oriented orthonormal frame (e_x,e_y,a_axis),
with e_x cross e_y=a_axis, a point o, and
Theta is the angle circle R/(2pi Z). Set e_r(theta)=cos(theta)e_x+sin(theta)e_y and
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y. The original physical chart is

    x=o+(R_c-X)e_r(theta)+Y a_axis.

Let lambda=|F'(xi)|>0 and H=R_c-Re F(xi)>0. The EXACT Euclidean metric is

    lambda^2 d rho^2+lambda^2 rho^2 d phi^2+H^2 d theta^2,
    dx=lambda^2 H rho d rho d phi d theta.

Both coefficients are independent of theta. The first wall is the real
xi axis. With v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and w_i the positive
pi/2 rotation of v_i, put f_1=a_1 t^4 and f_2=a_2 t^4+g(theta)t^5;
the original walls are t v_i+f_i(theta,t)w_i. The
second wall in the xi coordinate is exactly

    xi_2(theta,t)=F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]),
    g(theta)=epsilon cos(r theta), D=a_2-eta a_1<0,
    eta=cos(3alpha), alpha in {pi/3,2pi/3}.

Here a_1,a_2 are real, epsilon is real and nonzero, and r is a positive
integer. For the cited physical entrance, retain its existing integer
n in {3,6,...}, b=-8D/(kappa^3 sin(alpha)),
mu(x)=sqrt(1/4+b(x+1)(x+2)), mu(n) a positive integer, and
mu'(x)>=r/3+delta for x>=n with delta>0. The actual transverse jet of
(1-kappa X)^(1/2)U vanishes below n. None of these entrance hypotheses is
inferred from an arbitrary smooth CB pair.

To check the only asymptotic geometry used in the sign argument, inversion
of F gives F^{-1}(z)=z-i a_1 z^4+O(z^7). Substitution into the EXACT second
wall gives

    xi_2(theta,t)=exp(i alpha)[t+i D t^4+i g(theta)t^5+O(t^7)].

Here exp(3i alpha)=eta is real; this is precisely where D, rather than
a_2-a_1 for both angles, appears. For t=tau u, u>0, factoring tau gives
tau exp(i alpha)[u+i tau D u^4+i g(theta)u^5+O(u^7)]. Its modulus is
rho=u+O(u^7), with a strictly positive derivative for small u. Therefore
one can solve uniquely for u(theta,rho). All remainders and their needed
derivatives are uniform around the compact theta circle.

For t of sign tau in {+1,-1}, write its polar graph as
phi=beta_tau(theta,rho), using a continuous unwrapped angle. Local
inversion gives, with smooth uniform remainders,

    beta_tau=alpha+(1-tau)pi/2+tau D rho^3+g(theta)rho^4+O(rho^6),
    partial_rho beta_tau=3 tau D rho^2+4g(theta)rho^3+O(rho^5).

Hence tau partial_rho beta_tau <= (3D/2)rho^2 for a sufficiently small
positive collar. The full beta_tau, not this expansion, is used below.

The actual two own-fluid sides select one adjacent angular interval
I(theta,rho) between a ray of the first wall and one branch of the second.
It has length at most L<pi after shrinking. Require the full theta-circle
sector to lie in E. Put Omega_s={0<rho<s, phi in I(theta,rho), theta in Theta},
and first integrate over Omega_(delta,s) with delta>0. The first and
second original wall pieces, and BOTH caps rho=delta,s, form its complete
boundary. No other original wall occurs there.

This choice covers all four possible adjacent sectors. The branch sign
tau and the actual side sign sigma are not freely reassigned physical
data: the given original fluid sides determine them. Each first-wall ray
is constant (0, pi or 2pi in an unwrapped angle), while beta_tau is the
adjacent second-wall endpoint. Its outward angular sign is sigma tau.
The local estimates below actually require only this geometry, the
Helmholtz equation, both zero wall traces, and a vanishing inner-cap limit.
The accepted actual entrance supplies these for the one physical field
under its full printed assumptions. No assertion that every smooth X
pair has this chart is made.

## 2. Actual normals and the selected multiplier

In the original orthonormal frame E_X=-e_r, E_Y=a_axis, E_theta=e_theta,
set f_i(theta,t)=a_i t^4+1_(i=2)g(theta)t^5 and
varphi_i=w_i.(X,Y)-f_i(theta,v_i.(X,Y)). On wall i,

    grad varphi_i=w_i-(partial_t f_i)v_i
                     -(partial_theta f_i/H)E_theta.

The outward integration normal is the appropriate actual sign of this
vector divided by its full length. This includes the angular tilt of
wall 2. Set sigma=+1 when its fluid side is varphi_2<0 and sigma=-1 when
the side is varphi_2>0. In the conformal polar orthonormal frame,

    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                                      +(beta_theta/H)^2]^(1/2),
    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
                          +(1/(lambda rho))e_phi
                          -(beta_theta/H)e_theta].

Choose V=-sigma rho partial_rho and constant a_sigma=1 if sigma=+1,
a_sigma=4 if sigma=-1. The first-wall weight is EXACTLY V.n_1=0.
The second-wall weight is

    V.n_2=tau rho beta_rho/N_tau
          =tau lambda rho^2 beta_rho/S_tau<0,
    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).

Thus -V.n_2 >= [3|D|lambda_min/(2 S_max)]rho^4. With
dS_2=lambda H S_tau d rho d theta, the exact pressure is

    P_s=integral_wall2 (-V.n_2)|partial_n2 U|^2 dS_2
       =integral [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2
                                                        d rho d theta.

No component of the normal derivative is deleted.
In particular, differentiating the actual zero trace on wall 2 gives
U_rho=-beta_rho U_phi and U_theta=-beta_theta U_phi there, whence

    |partial_n2 U|^2=N_tau^2 |U_phi|^2.

The beta_theta contribution in this expression is retained. Replacing it
by a meridian normal derivative would change the pressure in the estimate.

## 3. Exact bulk and its coercivity

For the real stress tensor T=2 Re(grad U tensor grad conjugate(U))
-(|grad U|^2-k^2|U|^2)I and current

    J=T V+a_sigma Re(conjugate(U)grad U),

differentiate using (Delta+k^2)U=0. The divergence is

    B=[2 sym(DV)-(div V)I+a_sigma I]:Re(grad U tensor grad conjugate(U))
      +k^2(div V-a_sigma)|U|^2.

Set G(xi)=F'(xi)xi, c=Re(1+xi F''(xi)/F'(xi)), B_0=Re G(xi)/H. The full Euclidean
strain of V has meridian eigenvalues -sigma c and angular eigenvalue
sigma B_0; it has no symmetric mixed entries. Consequently

    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
      +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
      +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.             (1)

This is exact in the physical circular metric. Choose the collar so that
3/4<=c<=5/4 and |B_0|<=1/4. For BOTH actual side choices,

    B >= (3/4)|grad U|^2-(15/4)k^2|U|^2.

Here is a direct strain check. In the physical complex meridian z, the
vector V has complex component -sigma G(F^{-1}(z)). Its complex derivative
is -sigma(1+xi F''/F'), whose real symmetric differential is -sigma c I_2.
In the angular direction, E_theta(V)=-(V_X/H)E_theta because
E_theta(E_X)=-E_theta/H. Since V_X=-sigma Re G, its angular strain is
sigma B_0. There are no symmetric meridian/angular cross entries. This
computes the full three-dimensional strain; it is not a two-dimensional
PDE approximation. The exact Laplacian in these coordinates is

    Delta U=(lambda^2 H rho)^(-1)
       [partial_rho(H rho U_rho)+partial_phi((H/rho)U_phi)]
           +H^(-2)U_theta_theta.

The coordinate change is theta-independent. All theta dependence of the
second wall remains in its exact boundary graph and full normal; no
theta-dependent flattening with unpaid mixed terms is performed.

At fixed (theta,rho), the function U vanishes at both endpoints of I.
The one-dimensional Dirichlet Poincare inequality, followed by comparison
of the actual metric weights, yields

    integral_Omega_s |U|^2 <= C_P s^2 integral_Omega_s |grad U|^2,
    C_P=(H_max/H_min)lambda_max^2(L/pi)^2.

For completeness, translate an interval of length ell to (0,ell), put
omega=pi/ell and f(v)=sin(omega v)h(v). For a smooth complex f vanishing
at the two endpoints, h extends smoothly to the endpoints. Expanding
|f'|^2-omega^2|f|^2, and integrating the mixed term as the derivative of
omega sin(omega v)cos(omega v)|h|^2, gives exactly

    integral_0^ell (|f'|^2-omega^2|f|^2)
                   =integral_0^ell sin^2(omega v)|h'|^2 >=0.

The boundary term vanishes because sin(omega v)=0 there. Thus integral
|f|^2<=(ell/pi)^2 integral |f'|^2 for the actual smooth zero-endpoint
functions, with no external spectral estimate invoked. At fixed
(theta,rho), compare the largest weight H lambda^2 rho on the left with
the smallest weight H/rho multiplying |U_phi|^2 in the gradient energy.
The ratio is at most (H_max/H_min)lambda_max^2 rho^2. Integrating gives
the displayed C_P bound. The moving endpoints need no differentiation for
this estimate, so beta_theta has not been suppressed.

Shrinking once more so k^2 C_P s^2<=1/15 gives

    integral_Omega_s B >= (1/2)integral_Omega_s |grad U|^2.       (2)

All conditions can be imposed uniformly for 0<s<=s_* after fixing one
small s_*. For an explicit sufficient geometric package, also impose
H in [R_c/2,3R_c/2], lambda in [1/2,2], L<=5pi/6, S_tau<=2, and
k s_*<=1/(5 sqrt(5)), in addition to the c, B_0 and beta_rho conditions.
These are possible because their limits at rho=0 are regular and the
limiting opening is at most 2pi/3. Then C_P<=25/3, the mass-absorption
condition holds, and -V.n_2>=(3|D|/8)rho^4. The exact coefficient versions
are retained in (5)-(7).

All constants are geometric constants of this one fixed small domain;
there is no claim about arbitrary formal seeds or an inverse continuation.

## 4. Complete cap and the actual-field estimate

On Sigma_s={rho=s}, let n=e_rho, q_s=partial_n U and grad_C U be the full
two-dimensional cap gradient, with both phi and theta components. Since
V=-sigma lambda s n, its COMPLETE outward cap flux is

    C(s)=integral_Sigma_s [-sigma lambda s
                     (|q_s|^2-|grad_C U|^2+k^2|U|^2)
                       +a_sigma Re(conjugate(U)q_s)]dS.       (3)

The inner cap contributes -C(delta). The first wall contributes zero,
and the second contributes -P_(delta,s). Thus

    C(s)-C(delta)-P_(delta,s)=integral_Omega_(delta,s) B.        (4)

The accepted actual analytic entrance gives U=O(rho^n), grad U=O(rho^(n-1))
uniformly around the circle. Therefore C(delta)=O(delta^(2n))->0; this is
an actual-field limit, not arbitrary Cauchy propagation. Equations (2)-(4)
give the first desired restriction

    C(s) >= P_s+(1/2)integral_Omega_s |grad U|^2.              (5)

In particular C(s)>0 for the nonzero actual germ, since its gradient
energy is positive. The second-wall pressure has
the explicit positive rho^4 weight above. Every original wall and cap
term is accounted for.

For sigma=+1, Young's inequality in (3), then the cap Dirichlet Poincare
inequality, improve (5) to

    P_s+(1/2)integral_Omega_s |grad U|^2
       +(1/2)integral_Sigma_s lambda s |q_s|^2
    <= (1+C_cap/2)integral_Sigma_s lambda s |grad_C U|^2,       (6)
    C_cap=(H_max/H_min)(L/pi)^2.

For sigma=-1, the corresponding full-cap inequality is

    P_s+(1/2)integral_Omega_s |grad U|^2
       +integral_Sigma_s lambda s |grad_C U|^2
    <= integral_Sigma_s [2 lambda s |q_s|^2
                +(k^2 lambda s+4/(lambda s))|U|^2].          (7)

These are estimates of the SAME actual compatible field. They make no
linearity, closure or bounded-propagator assertion for an actual-data set.

To check the cap constants, use dS=lambda H s dphi dtheta. For sigma=+1,
Re(conjugate(U)q_s) <= (lambda s/2)|q_s|^2+|U|^2/(2lambda s).
The remaining mass term in (3) has favorable sign. Moreover,

    integral_Sigma_s |U|^2/(lambda s)=integral H|U|^2
       <= C_cap integral H|U_phi|^2
       <= C_cap integral_Sigma_s lambda s |grad_C U|^2.

For sigma=-1, the precise Young bound is
4 Re(conjugate(U)q_s) <= lambda s |q_s|^2+4|U|^2/(lambda s).
Substitution gives (7), including its retained value trace. At fixed
delta>0 the domain is piecewise smooth with transverse boundary edges,
so the divergence theorem has exactly the displayed face fluxes. The
only collapsed boundary is the inner cap already estimated explicitly.

## 5. Controlled rotation addition: a correlated torque-pressure bound

Let K=(a_axis cross (x-o)).grad=partial_theta be the genuine Euclidean
rotation, and write its vector as K_vec=H E_theta. The first original
wall has K_vec.n_1=0. On the second ORIGINAL wall, the full normal above
gives EXACTLY

    K_vec.n_2=-sigma tau beta_theta/N_tau,
    |K_vec.n_2|/(-V.n_2)=|beta_theta|/(rho |beta_rho|).

All theta dependence of beta comes from the exact g(theta), so its
expansion gives beta_theta=g'(theta)rho^4+O(rho^6), with a uniform
derivative remainder. Define the finite, purely geometric constant

    M=sup_{theta,0<rho<=s_*}
                      |beta_theta|/(rho^2 |beta_rho|).

The ratio extends continuously to rho=0 with limiting value
|g'(theta)|/(3|D|). Thus

    |K_vec.n_2| <= M rho (-V.n_2).                            (K1)

The actual cap rotational stress flux is

    T_K(s)=integral_Sigma_s (T K_vec).n
          =2 Re integral_Sigma_s q_s conjugate(KU).

Since K is Killing, div(T K_vec)=0. Its inner-cap flux is O(delta^(2n))
by the SAME actual entrance. Its first-wall flux vanishes and its entire
second-wall flux is (K_vec.n_2)|partial_n2 U|^2. Integration therefore gives

    T_K(s)=-integral_wall2 (K_vec.n_2)|partial_n2 U|^2,
    |T_K(s)|<=M s P_s.                                     (K2)

This is not a separate freely realizable angular trace. It is a signed
mixed cap pairing of the same U controlled by its own second-wall
pressure. In particular (10) below implies T_K(s)=O(s^(2q+4)), improving
the direct entrance bound O(s^(2q)). The constant here can depend on
the fixed actual field, as in (10).

Write E_s=integral_Omega_s |grad U|^2. Equivalently, for any real eta_0
with |eta_0|M s<=1/2, the real multiplier
V+eta_0 K_vec and the SAME constant a_sigma have exactly the same bulk B,
zero first-wall weight, and second-wall weight at most (V.n_2)/2<0.
They give the controlled family

    C(s)+eta_0 T_K(s) >= (1/2)P_s+(1/2)E_s.                 (K3)

No arbitrary field sums or angular-hull lower bound enter this argument.
This family is an internal consequence of the one exact
geometry/pressure estimate.

## 6. Source consumers and their first missing steps

Extend V smoothly in physical space from this local tube to -(x-o)
outside a ball containing the obstacles, and keep a=a_sigma constant.
Apply the stress identity separately to each ACTUAL own exterior G_j,
cut off by an enclosing sphere. All complete original wall terms remain:

    Q_R-integral_Gamma_j (V.nu_j)|q_j|^2=integral_G_j^R B_j,
    Q_R=integral_S_R [R(|grad_S u|^2-|t|^2-k^2|u|^2)
                                         +a Re(conjugate(u)t)],
    t=Lambda_out u+b_p.

Here nu_j is material-outward and U_j is used throughout its own fluid;
only the sphere data and the local E sector are common. In particular,
this formula never equates hidden-fluid restrictions of U_1 and U_2.
All sphere traces are smooth; no multiplication of rough abstract traces
is needed. With Lambda=Lambda_out, the functional is explicitly

    Q_R=R integral (|grad_S u|^2-|Lambda u|^2-k^2|u|^2)
          +a Re integral conjugate(u)Lambda u
          -2R Re integral (Lambda u)conjugate(b_p)
          -R integral |b_p|^2+a Re integral conjugate(u)b_p.    (8)

Every integral in (8) is on S_R. In particular its source cross term is
not inferred to vanish for an axial incident wave. This candidate uses
a virial current rather than a rotation; its non-Killing defect is the
full volume density B already displayed, including the cutoff region.

There is a smooth extension of V: its physical meridian expression
-sigma F'(F^{-1}(z))F^{-1}(z) is regular at rho=0, and a smooth cutoff
inside a slightly larger tube joins it to -(x-o). This changes neither
field nor wall. Write

    W_j=integral_Gamma_j (V.nu_j)|q_j|^2,
    D_j(R,s)=integral_{(G_j intersect B_R(o)) setminus closure(Omega_s)}
                                                       B_j dx+W_j-P_s.

The first integral in D_j is over the set difference, not a difference
of fields. Subtraction of the local identity (4), after delta->0, from
the complete own-exterior identity gives EXACTLY

    Q_R=C(s)+D_j(R,s).                                      (9)

For j=2, W_2 contains the local wall pressure P_s and the remaining
complete original wall. For j=1, its local first-wall part is zero and
the retained -P_s comes from the second original wall as an interior
interface of G_1. U_1 is valid on both sides of that interface inside
its own fluid; U_2 is never substituted in hidden regions. A source
contradiction would need D_j(R,s)>=0 or another quantitative lower bound
strong enough to force Q_R>=0. The local estimate proves neither.

That sign is not available. Directly on the original p+s,

    Q_R=-(8 pi/3)k^2 R^3+O(R^2)<0,

where the O(R^2) includes the complete incident-response and outgoing
terms. Moreover, in the region where V=-(x-o),

    B_j=(a+1)|grad U_j|^2-(a+3)k^2|U_j|^2
       =-2k^2+O(1/|x-o|).

Thus the direct nonnegative-bulk transfer candidate fails on the SAME
actual source, independently of the local wall estimate. A renormalized
or differently signed exterior consumer would require another proved
restriction; none is asserted here. This is a precise remaining defect,
not a physical counterexample or a no-go theorem for all multipliers.

Here is the complete large-sphere calculation used in this test. The
plane has partial_R p=ik(d.omega)p and
|grad_S p|^2=k^2[1-(d.omega)^2], so its exact contribution is
-2k^2 R^3 integral_S2 (d.omega)^2=-(8pi/3)k^2 R^3; its a term has zero
real part. The actual outgoing response and its gradient are O(1/R)
uniformly. These bounds can be obtained directly by representing s_j
outside one fixed enclosing sphere S_0 as

    s_j(x)=integral_S_0 [s_j(y)partial_ny Phi_k(x-y)
                              -Phi_k(x-y)partial_ny s_j(y)]dS_y,
    Phi_k(z)=exp(ik|z|)/(4pi|z|),

Here n_y is the normal pointing out of the fixed ball. To derive this
representation, apply Green's second identity for s_j(y) and
Phi_k(x-y), with (Delta_y+k^2)Phi_k(x-y)=-delta_x, on the annulus
between S_0 and a sphere of radius L, with a small ball around x
removed, and then let the small-ball radius tend to zero. The
small-ball flux gives s_j(x). On the outer sphere the expression
s_j partial_L Phi_k-Phi_k partial_L s_j tends to zero after integration:
write it as s_j(partial_L Phi_k-ik Phi_k)
-Phi_k(partial_L s_j-ik s_j). For x fixed, Phi_k=O(L^-1),
partial_L Phi_k-ik Phi_k=O(L^-2), the stated far field gives
s_j=O(L^-1), and the Sommerfeld condition gives
partial_L s_j-ik s_j=o(L^-1) uniformly. The two surface integrals
are O(L^-1) and o(1). The inner-annulus normal is -n_y, giving the
printed signs. One may now differentiate the finite S_0 integral in x;
for x far from S_0 its kernel and first x derivatives are uniformly
O(1/|x-o|). The fixed smooth densities therefore give
s_j=O(1/|x-o|) and grad s_j=O(1/|x-o|), which are the only outgoing
bounds used here. Thus the virial quadratic of the outgoing response is O(R),
the entire cross term is O(R^2), and the scalar a term is at most O(R).
The original p+s, not p alone, is used in the conclusion. The same bounds
give the pointwise exterior bulk -2k^2+O(1/R). In particular no choice of
constant a repairs this leading sign: the a-dependent terms cancel on
the original unit plane. Since W_j and P_s are fixed compact integrals,
D_j(R,s)=-(8pi/3)k^2R^3+O(R^2). This is the explicit unabsorbed quantity.

There is also a precise full-source consumer for the rotational part
(K2). Denote the exterior rotational flux by T_K(R), where now R is the
enclosing-sphere radius. On the sphere K commutes with partial_R and the
outgoing spherical map Lambda, and its surface adjoint is -K. Hence the
complete Green flux is

    I_K=int_S_R [conjugate(u)partial_R(KU)-(Ku)conjugate(t)]
       =int_S_R conjugate(u)(Lambda-Lambda^*)Ku
                              -2 Re int_S_R (Ku)conjugate(b_p)
       =-T_K(R).                                          (K4)

To justify the stated commutations, rotations about a_axis preserve the
sphere, the constant-coefficient Helmholtz equation, and the outgoing
condition. The outgoing solution used to define Lambda therefore
intertwines the rotation action on its smooth boundary traces;
differentiating the rotation action gives K Lambda=Lambda K. The radial
normal derivative is invariant under the same action. The rotation
flow preserves sphere area, so differentiation of the integral of a
product gives the surface identity int f K h=-int (K f)h. These
identities apply to the smooth traces u,t,b_p used here.

For the source terms, integrate K in int conjugate(u)K b_p on the CLOSED
sphere; it becomes minus the conjugate of int (Ku)conjugate(b_p).
For the radiation term, move Lambda from the conjugated slot using its
adjoint. The last equality follows by integrating K in the full t term.
This reconstructs all signs without assuming that a wall-adapted flow is
a symmetry. The radiation quadratic remains even for axial incidence;
neither its sign nor its vanishing is supplied by the local estimate (K2).

Let Gamma_2^s be the second original wall piece bounding Omega_s. The
complete own-exterior Killing balance and the local identity in (K2) give

    T_K(R)=T_K(s)+W_K,rest,
    W_K,rest=int_(Gamma_2 setminus Gamma_2^s)
                                 (K_vec.nu_2)|q_2|^2,
    |-I_K-W_K,rest| <= M s P_s.                            (K5)

The complete first-wall balance is simultaneously
T_K(R)=int_Gamma_1(K_vec.nu_1)|q_1|^2; its local first-wall portion is zero.
Both ORIGINAL walls and the full original source are thus explicit.
Equation (K5) is the exact interface left by the local correlated
restriction. No estimate or sign for W_K,rest, or incompatibility of the
complete expression (K4) with that interval, is proved. Dropping W_K,rest
would be an unjustified global-wall replacement. This second consumer
avoids the growing virial background but has a different unpaid complete
wall/source term. It is not declared impossible, and no axial cancellation
of the radiation quadratic is assumed.

## 7. Actual leading-jet test: shrinking the collar does not close the gap

This check uses the leading jet of the SAME actual analytic germ; it
neither selects a new seed nor assumes that a formal seed is realizable.
Let q be its least nonzero transverse order. Multiplication by the
accepted conjugating factor and the map F, tangent to the identity,
preserve that order. The lowest-order PDE makes this homogeneous term
meridian harmonic. Its zero trace on the straightened first ray removes
the cosine harmonic, and the second tangent ray requires sin(q alpha)=0.
Consequently q is a positive multiple of 3 and

    U(theta,rho,phi)=rho^q A(theta)sin(q phi)+O(rho^(q+1)),

where A is a smooth nonzero periodic coefficient of this actual field.
The signs of the ray and an overall scalar are included in A. Let ell_0
be the limiting opening, alpha or pi-alpha, and let
||A||^2=integral_Theta |A(theta)|^2 dtheta. Direct integration of this fixed
jet gives

    E_s:=integral_Omega_s |grad U|^2
      =R_c (q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    C(s)=a_sigma R_c (q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    P_s=[3|D|R_c q^2/(2q+3)]||A||^2
                                  s^(2q+3)+O(s^(2q+4)).      (10)

Indeed the leading meridian gradient has squared norm
q^2 rho^(2q-2)|A|^2; the leading cap radial/tangential stress difference
integrates cos(2q phi) to zero between adjacent nodal rays. The remaining
a_sigma term integrates sin^2(q phi) to ell_0/2. On wall 2 the leading
normal derivative has magnitude q rho^(q-1)|A|, while
-V.n_2=3|D|rho^4+O(rho^5) and dS_2=R_c(1+O(rho))d rho dtheta.
These observations give every coefficient in (10).

In particular,

    P_s/E_s=[6|D|q/((2q+3)ell_0)]s^3+O(s^4),
    C(s)/E_s -> a_sigma>0.                                 (11)

The coercive estimate has a strictly positive leading cap-energy term,
while its wall-pressure information first enters three radial orders
later. Thus neither sending s to zero nor merely tightening the inner-cap
limit turns (5) into field vanishing. The strict angular slope is retained
in the entrance but supplies no additional inequality in this proof.
Using it to remove the leading energy or control the complete defect in
(9) is an unpaid further step, not an inferred consequence of (10).

All estimates use the same actual field. In particular E_s>0: if its
nonnegative integrand were identically zero, U would be constant on
the connected open sector, its two zero wall values would make that
constant zero, and the nonzero analytic germ supplied by fact
24e75b775030b033 would vanish on an open subset, a contradiction.
The real-analytic identity assertion follows directly by overlapping
convergent Taylor neighborhoods. No equality of physical restrictions
outside E is used in this argument. The source and remaining-wall
terms in (8), (9), (K4), and (K5) are retained exactly. The computed
negative far bulk concerns the stated inward-dilation extension only;
it is not a universal obstruction to different source consumers.

## intuition
The exact first-wall conformal radial multiplier has positive full-gradient bulk after angular Dirichlet absorption and a negative second-wall flux of order rho^4. The same pressure bounds the genuine rotational cap flux. Full original-source and remaining-wall terms delimit the actual local scope.

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: check-referenced-statements
description: Validate externally referenced theorems by querying arXiv theorem search first and Codex's built-in web search second. Use when a markdown proof cites statements from external papers.
---

# Check Referenced Statements

Validate every external-paper reference used in the proof.

## Input Contract

For each cited external theorem/lemma/definition:

- location where it is used,
- the full referenced statement text.

## Procedure

1. Query `search_arxiv_theorems` using the full referenced statement as `query`.
2. Inspect returned results and compare theorem text directly to the referenced statement in reasoning.
3. Expand the definitions and terminology appearing in the cited statement using the cited paper's context before deciding whether the theorem applies.
4. Check whether the same words in the current proof mean the same thing as they do in the cited paper. In mathematics, identical words can carry different definitions in different contexts. Distinguish similar-looking definitions: compare their exact formulas, notation, and quantifiers; do not collapse two just because the names or formulas look close.
5. Accept as matched and applicable only when both are true:
   - the result clearly corresponds to the cited statement,
   - the contextual definitions and hypotheses align with the current problem.
6. If the theorem exists but the current proof uses different definitions, hypotheses, ambient objects, or a subtly different defining formula, record a critical error for incorrect application.
7. If the proof uses the cited statement to derive further conclusions, verify that transition too: a hand-wavy specialization or instantiation is a `gap`; a logically invalid transition is a `critical_error`; if it deduces one property from another, compare their exact defining formulas before accepting.
8. If no match is found, use Codex's built-in web search with the same statement text.
9. If still not found, emit a critical error:
   - location: where the citation is used,
   - issue: referenced theorem appears non-existent or incorrectly cited.
10. When a step cites an internal `fact_id` (16 hex characters) rather than an external paper, apply the verifier contract's P3-supplement **chain check** (`agents/contracts/verifier.md`): read the cited fact from the project fact graph and, if its own statement carries an unproven conditional premise, record the inherited defect as a `critical_error`. Read and apply the wording from the contract; do not fork it here.
11. Keep each reference check in context for the synthesis step (you persist nothing —
   the verifier is stateless).

Do not rely on dedicated comparison utility code; perform comparison through careful reasoning.

## Output Contract

Produce one record per reference check, kept in context for synthesis:

```json
{
  "location": "Lemma 2",
  "referenced_statement": "Exact statement text",
  "context_expansion": "In the cited paper, 'regular' means regular with respect to the valuation topology.",
  "arxiv_match_found": false,
  "web_match_found": false,
  "critical_error": {
    "location": "Lemma 2",
    "issue": "Referenced external theorem was not found in arXiv search or Codex built-in web search."
  }
}
```

## Tools

- `search_arxiv_theorems`
- Codex's built-in web search

(Findings stay in context for synthesis — nothing is persisted.)

exec
/bin/bash -lc "rg -n -i -A 20 -B 4 'do not cite|must not cite|forbidden|Hunter' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 exited 1 in 0ms:
exec
/bin/bash -lc 'cat ../fact_graph/facts/24e75b775030b033.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 24e75b775030b033
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [c3b12ad171482057, 652aba28e912217b, acf7acdfa8c9fb8b]
glossary_introduces: {}
external_refs: [{"key": "CDN2010", "authors": ["Martin Costabel", "Monique Dauge", "Serge Nicaise"], "title": "Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains", "year": 2010, "cited_for": "Homogeneous Dirichlet analytic boundary estimate on bounded nested local domains: for an analytic elliptic second-order operator with admissible covering Dirichlet trace, any H2 solution of Lu=0 with zero trace on the analytic boundary portion satisfies |u|_(H^s(Omega_1)) <= s! A^(s+1)||u||_(H^1(Omega_2)), s>=2, with A independent of u and s. Section 1.1.b identifies these factorial bounds with convergent Taylor extension; admissibility 2.2.20, ellipticity/covering 2.2.31 and local proof section 2.6 are checked. Empty-boundary localization also supplies the interior analyticity used for continuation.", "grounding": "Exact-title search_arxiv_theorems query saved in MATLAS_CDN_SEARCH.json returned unrelated results. This non-arXiv primary source is grounded in the actual author PDF and HAL identifier, with source bytes and actual reading ledger saved; no arXiv match is claimed.", "paper_id": "hal-00453934", "source_sha256": "768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c", "theorem_id": "Theorem 2.7.1(i)", "url": "https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf", "version": "February 2010 preliminary electronic-book version"}]
---

## statement
# Actual analytic entrance and the single-field short-arc obstruction

Fix real numbers k>0, R>0 and kappa=1/R, a point o in R^3, and an
orthonormal frame (e_x,e_y,a_axis). Let T=R/(2pi Z), with Lebesgue
measure dtheta and its ordinary complex L2 norm. Use the circle chart

    Phi(theta,X,Y)=o+(R-X)(cos(theta)e_x+sin(theta)e_y)+Y a_axis

on a sufficiently small tube with R-X>0. Put z=X+iY and w=X-iY;
their complexifications are independent variables. Let alpha belong to
{pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha)=sqrt(3)/2,
v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and let w_i be the positive
pi/2 rotation of v_i. Fix a_1,a_2 in R, epsilon in R\{0}, and r in
{1,2,...}. The two EXACT sheets in this chart, including their specified
one-sided material/fluid germs, are

    (X,Y)=t v_1+a_1 t^4 w_1,
    (X,Y)=t v_2+(a_2 t^4+epsilon cos(r theta)t^5)w_2.

These are exact equations, with no further unspecified wall terms.
Put g(theta)=epsilon cos(r theta), D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0 and

    mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
    L=kappa^2(partial_theta^2+1/4).

Assume there is an EXISTING integer n in {3,6,9,...} with mu(n) a
positive integer, and a real delta>0 such that

    mu'(x)>=r/3+delta for every real x>=n.

All solutions considered in the analytic domain below have their actual
transverse Taylor coefficients zero in degrees less than n. This is a
hypothesis on the whole field, not a deletion of its lower degrees.
Define the set of existing origins

    A_n={q>=n:q in {3,6,9,...}, mu(q) is a positive integer}.

No infinitude of A_n is assumed. For d>=1 define
H_d=(z^d-w^d)/(2i), C_d=(z^d+w^d)/2. For a physical-coordinate
Helmholtz field U put V=(1-kappa X)^(1/2)U, using the branch equal
to one at X=0. Its full equation is

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0.              (1)

Define the exact first-wall coordinate maps and inverse germs by

    Phi_+(xi)=xi+i a_1 xi^4, Phi_-(ups)=ups-i a_1 ups^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    JPhi=Phi_+'(xi)Phi_-'(ups),
    Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).

For a formal series F define the coefficientwise integration operator

    Rop F=(1/4) integral_ups^xi ds integral_0^ups dt F(theta,s,t).

For one-axis data h(theta,xi) vanishing at xi=0 define the FULL
first-wall reconstruction

    S h=sum_(j>=0)[-Rop(Acal+Bcal L)]^j
                          [h(theta,xi)-h(theta,ups)].          (2)

Here every theta derivative acts before any wall substitution. The
series is initially coefficientwise; the analytic bounds below give
its convergent meaning. Its exact second-wall arguments are

    xi_2(theta,t)=Psi_+(exp(i alpha)(t+i a_2 t^4+i g(theta)t^5)),
    ups_2(theta,t)=Psi_-(exp(-i alpha)(t-i a_2 t^4-i g(theta)t^5)),
    Bwall h=(S h)(theta,xi_2(theta,t),ups_2(theta,t)).             (3)

Equivalently, put beta_wall(theta,xi)=ups_2(theta,xi_2(theta,.)^(-1)(xi)),
Cwall h=h(theta,beta_wall(theta,xi)),
Jwall h=[Rop(Acal+Bcal L)S h](theta,xi,beta_wall(theta,xi)), and
Eop=I-Cwall-Jwall, where I is the identity operator. Then Eop h=0
means exactly Bwall h=0 on smaller analytic domains.

For R_0,tau>0 let X_(R_0,tau) be the complex Banach space of series

    h=sum_(p>=n,ell in Z) h_(p,ell) xi^p exp(i ell theta),
    h_(p,ell)=0 if |ell|>mu(p),
    ||h||_(R_0,tau)=sum |h_(p,ell)|R_0^p exp(tau|ell|)<infinity.

The same weighted coefficient norm for a series in two transverse
variables uses the sum of their exponents. Choose rho>0 such that

    3rho<=R_0, |a_1|rho^3<1/4,
    kappa(4rho+|a_1|(4rho)^4)<1.

Define

    J_rho=(1+4|a_1|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a_1|(4rho)^4)]^(-2),
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2),
    tau'=tau-Sigma_rho>0.

Choose s>0 satisfying

    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a_1|rho^4.

Let Y_(s,tau') be the FULL residual coefficient space of series
sum_(d>=0,ell in Z) b_(d,ell)t^d exp(i ell theta) with norm
sum |b_(d,ell)|s^d exp(tau'|ell|). No degree class or Fourier
frequency is removed. Define

    K=K_(R_0,tau)=ker(Bwall:X_(R_0,tau)->Y_(s,tau')),
    U_h(theta,X,Y)=(1-kappa X)^(-1/2)
                    (S h)(theta,Psi_+(X+iY),Psi_-(X-iY)).       (4)

Choose a connected small real meridian neighborhood N of (0,0) on
which (4) is jointly analytic with a positive angular strip, and a
nonempty open set V_0 subset N such that its product with ALL theta
lies in the specified common-fluid sector of the two original sheet
germs. In a physical application this sector must belong to the
unbounded common exterior component and no other original wall may
enter the collar. For B=(X,Y) in V_0 put T_B h=U_h(.,X,Y), and set

    M_h=closure_span^(L2(T)){T_B h:B in V_0},
    M=closure_span^(L2(T)){T_B h:B in V_0,h in K}.

All spans and scalar coefficients are complex.

The following is one integrated local theorem.

**Analytic domain and actual entrance.** Bwall is bounded with
||Bwall h||_(s,tau')<=C_rho||h||_(R_0,tau), and K is closed.
Equation (2) reconstructs the full analytic solution of the transformed
PDE with its first zero wall and first-axis value h; it also determines
the other pure axis and all mixed coefficients. Formula (4) identifies
K exactly with the analytic solutions in this input domain of the
full original equation (1) and both exact zero walls. Conversely every
analytic two-wall germ satisfying actual vanishing below n belongs to
some such K after positive radius and strip losses. This is a union
of analytic domains, not a common convergence claim for arbitrary
formal seed arrays.

Here is the physical entrance to that germ statement. Fix the original
arbitrary incident direction d_inc in S^2, and coefficient-one plane
p_inc(x)=exp(ik d_inc dot x). Suppose D_1,D_2 are nonempty bounded
open sets in R^3 with complete one-sided embedded C-infinity boundaries
Gamma_1,Gamma_2 and connected own exteriors
G_j=R^3\closure(D_j). They may in particular be CB obstacles, meaning
that each material is path connected and each complete boundary is
connected. Let U_j=p_inc+s_j be their actual sound-soft fields:
(Delta+k^2)U_j=0 in G_j, U_j=0 on ALL Gamma_j, and s_j is outgoing.
Use the full complex far fields in the convention
s_j(varrho omega)=exp(ik varrho)F_j(omega)/(4pi varrho)+O(varrho^(-2))
as varrho tends to infinity, omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2.
Assume the complete complex far fields agree, and let U_1=U_2 on E
denote their common restriction. Suppose the circle Phi(T,0,0) is contained
in Gamma_1 intersect Gamma_2 intersect boundary(E), the local original
walls are exactly those printed above with their actual sides, and
the stated common-sector/no-other-wall condition holds. Finally suppose
the actual one-sided transverse jet of the conjugated field vanishes
below the printed n; n and the geometry must satisfy the same strict
slope assumptions, without altering that field.

Then U_1 and U_2 have a common nonzero analytic germ along the entire
circle, solving the PDE and both exact zero walls. Its first-axis
data belongs to one of the K just defined on sufficiently small
positive domains. This entrance uses analytic Dirichlet regularity
at each original analytic own-wall portion, not interior analyticity
alone. It asserts no analytic boundary for a general smooth CB pair
and no extension as a physical field inside material.

**Single-field finite-sum obstruction.** For EVERY admissible fixed
analytic domain above, EVERY such V_0, EVERY ONE fixed nonzero h in K,
EVERY angular arc I_arc with

    0<|I_arc|<=1/(100 exp(1)r),

and EVERY real C>=0, there are an integer J>=1, points B_1,...,B_J
in V_0 and complex scalars z_1,...,z_J such that

    F=sum_(j=1)^J z_j T_(B_j)h,
    ||F||_(L2(T))>C||F||_(L2(I_arc)).                            (5)

Thus restriction is not bounded below on M_h, already for the
meridian trace span of the SAME actual field. In particular, if
K is nonzero, no constant C_(I_arc) can give

    ||sum_(j=1)^J T_(B_j)h_j||_(L2(T))
       <=C_(I_arc)||sum_(j=1)^J T_(B_j)h_j||_(L2(I_arc))         (6)

for ALL J, ALL h_j in this same K and ALL B_j in V_0, independently
of their number and coefficients. In (5) all h_j=z_j h are scalar
multiples of one unchanged h.

The proof retains both signed seed coordinates at every existing
q in A_n, every independent later kernel, both intervening nonresonant
degree equations and the complete PDE and wall source before its
degree/frequency extraction. It uses only finite absolute-frequency
projections of actual Taylor coefficients in M_h; their meridian
fields are not asserted to satisfy the nonrotating second wall.
No reflected physical field, independently realizable analytic seed,
or convergence of an individual normalized formal column is required.

This is an obstruction to the stated unrestricted common-trace-space
short-arc consumer, not to every possible relation retaining correlated
physical state. It proves neither K=0 nor K nonzero, no canonical
column divergence, and no original-plane-wave contradiction or general
N/X/CB/SC uniqueness theorem. For any other proposed physical consumer
the original source remains the complete identity, on an enclosing
sphere of radius R_ext about o,

    (partial_(R_ext)-Lambda_out)U
        =(partial_(R_ext)-Lambda_out)p_inc,                    (7)

where Lambda_out is the exterior outgoing Helmholtz Dirichlet-to-Neumann
map on that sphere. Here U=p_inc+s is the actual total field outside
both obstacles, so (7) retains the whole outgoing response s. Axial
incidence d_inc parallel to a_axis is included: no nonaxial assumption,
zero rotational mean, or source separation is supplied by (5).

Native predecessors used: c3b12ad171482057, 652aba28e912217b,
acf7acdfa8c9fb8b. The external boundary input is the precise
homogeneous Dirichlet specialization of Costabel--Dauge--Nicaise,
2010, Theorem 2.7.1(i), stated and checked in the proof.

## proof
# Proof of actual analytic entrance and the single-field short-arc obstruction

This is one self-contained proof with native predecessors
c3b12ad171482057, 652aba28e912217b and acf7acdfa8c9fb8b. Its only
external regularity input is CDN2010, specified completely in section 2.
All edge, arithmetic, coefficient-span and concentration calculations below
are internal steps of this integrated argument. Notation in this proof
uses a_axis for the unit axial vector, a=a_1 for the scalar first-wall
coefficient, and Rop for the integration operator; these are distinct
from the circle radius R. The incident direction is d_inc; a subscript d
on V or H always denotes transverse degree.

## 1. Fixed physical and analytic scope

Fix the original k>0 and d_inc in S^2 and p_inc(x)=exp(ik d_inc.x), with coefficient one.
If this local model occurs at a physical matching pair, retain both original
obstacles, their complete own connected exteriors G_j, the actual fields
U_j=p_inc+s_j, every original wall and the outgoing condition on s_j only.
Equality of the complete far fields supplies equality of the actual fields
on the unbounded common component E;
the entire designated local common sector must belong to E. No other wall may
enter the small collar. No equality is asserted on a hidden component.

For completeness, the common-field implication uses no extra measurements.
Outside a sphere containing both obstacles put w_sc=s_1-s_2. It is outgoing
and, since its full far field is zero, w_sc=O(varrho^(-2)). For every
spherical harmonic Y_(ell,m), its radial coefficient
a_(ell,m)(varrho)=integral_(S^2)w_sc(o+varrho omega)
conjugate(Y_(ell,m)(omega))domega solves

    a''+2a'/varrho+[k^2-ell(ell+1)/varrho^2]a=0.

The outgoing condition selects a constant multiple of h_ell^(1)(k varrho),
where the spherical outgoing Hankel solution has asymptotic
(-i)^(ell+1)exp(ik varrho)/(k varrho)+O(varrho^(-2)); this follows also
by substituting exp(ik varrho)/varrho times a degree-ell polynomial in
1/varrho into this scalar ODE. The incoming solution violates the
Sommerfeld condition unless its coefficient is zero. The O(varrho^(-2))
bound forces the remaining outgoing coefficient to vanish for every
(ell,m). Completeness of spherical harmonics gives w_sc=0 outside the
sphere. Real-analytic continuation for the homogeneous Helmholtz equation
then gives w_sc=0 on connected E. The interior analytic estimate needed
for this continuation is the empty-boundary localization of (2.1) below.

The circle chart is

    Phi(theta,X,Y)=o+(R-X)(cos(theta)e_x+sin(theta)e_y)+Y a_axis,
    kappa=1/R, z=X+iY, w=X-iY.

The two exact local sheets, with their actual one-sided fluid/material germs,
are t v_i+f_i(theta,t) w_i, where v_1=(1,0), v_2=(cos alpha,sin alpha),
w_i is v_i rotated by pi/2, alpha is pi/3 or 2pi/3, and

    f_1=a_1 t^4,
    f_2=a_2 t^4+g(theta)t^5,
    g(theta)=epsilon cos(r theta), epsilon != 0, r a positive integer.

Put eta=cos(3alpha), zeta=sin(alpha), D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0, and mu(x)=sqrt(1/4+b(x+1)(x+2)).
Fix an existing n in 3N with mu(n) a positive integer and a delta>0 such
that mu'(x)>=r/3+delta for all x>=n. The exact domain below requires all
transverse coefficients below n to be zero. This requirement is not obtained
by throwing away a lower part of a physical field. A physical field enters
this particular domain only if its actual jet satisfies it. One may choose
its actual first degree as n only if that degree meets the printed slope
hypothesis. No new root, geometry, radius, incident wave or independent
physical source is chosen to force those hypotheses.

Write T=R/(2pi Z), use its ordinary Lebesgue L2 norm, and define

    A_n={q in {3,6,9,...}:q>=n and mu(q) is a positive integer},
    H_d=(z^d-w^d)/(2i), C_d=(z^d+w^d)/2, d>=1.

The letter q below is always an EXISTING origin degree in this set, never
a newly chosen physical parameter or source. All vector spaces are complex.

The conjugated field V=(1-kappa X)^(1/2)U satisfies

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    L=kappa^2(partial_theta^2+1/4).

This is the original Helmholtz equation in the chart, with an invertible
theta-independent multiplier. All coefficients and both entire walls remain.

## 2. The boundary entrance and its audited external input

The actual walls printed in section1 are real analytic, unlike the arbitrary
smooth walls of the main problem. Consequently an analytic elliptic Dirichlet
boundary regularity theorem is applicable locally to each U_j at its OWN
wall. Interior fluid analyticity alone is not this argument.

The primary carrying external source, with citation key CDN2010, is
Martin Costabel, Monique Dauge and Serge Nicaise,
*Corner Singularities and Analytic Regularity for Linear Elliptic Systems,
Part I: Smooth domains*, February2010, HAL hal-00453934, Theorem2.7.1(i),
including its complete proof and the local nested-estimate proof in §2.6.
Primary PDF: https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf
The exact specialization used is this: let an analytic second-order elliptic
operator with Dirichlet trace act on a domain having an analytic boundary
portion Gamma. On bounded nested local domains Omega_i=U_i intersect Omega,
with closure(U_1) compactly contained in U_2 and their actual boundary
portion contained in Gamma, any H2 solution of Lu=0 with zero trace on
Gamma satisfies, for every integer s>=2,

    |u|_(H^s(Omega_1)) <= s! A^(s+1) ||u||_(H^1(Omega_2)).       (2.1)

A depends on the fixed operator and nested domains, not on u or s. The
source's analytic class, defined in §1.1.b through factorial Sobolev bounds,
gives analytic continuation across that boundary portion. Its general
theorem also permits analytic interior and boundary forcing; only the
homogeneous Dirichlet specialization just stated is used here.

For the current scalar operator -Delta-k^2 (or its two real components),
the principal symbol is |xi|^2, respectively |xi|^2 times the identity.
In orthonormal tangent and inward normal coordinates at the boundary point,
its decaying principal normal mode is C exp(-|xi'|t); Dirichlet trace
takes it bijectively to C and hence covers the operator in
Definition2.2.31. Dirichlet trace is an admissible boundary operator in
Notation2.2.20, with the order-zero projector equal to the identity and
no order-one boundary component. The
analytic flattening and its inverse preserve these properties. Thus every
hypothesis of (2.1) holds in the actual own-fluid collar; artificial boundary
pieces need carry no boundary condition. The standard actual smooth
sound-soft solution is in H2 there. This also shows that the extension
radius can be fixed by the local geometry and operator; the field enters
only its norm constant. No uniform radius for arbitrary unbounded formal
seed arrays follows.

Here is the rest of the entrance argument using (2.1).
At every point of the circle each U_j has an analytic extension to a real
neighborhood. The Helmholtz equation continues there because its analytic
left side vanishes in the original own-fluid open subset. The two extensions
agree on the true common-sector open subset, so their analytic germs agree.
Each extension therefore has both exact zero wall traces locally. Extensions
at neighboring circle points glue: they agree on their common own-fluid
open sets, then on the connected overlap after shrinking the charts. A finite
cover of the compact circle gives a single real-analytic germ along the whole
circle. Complexifying and shrinking gives a positive angular strip and a
positive polydisc in independent z,w on which V is holomorphic.

Cauchy estimates on a strictly smaller strip/polydisc give an absolutely
summable Taylor/Fourier norm. The actual Taylor coefficients satisfy the full
PDE/wall recurrence. Fact c3b12ad171482057 therefore gives the band
|ell|<=mu(p) in degree p, provided the actual h_<n=0 condition above holds.
No individual formal canonical column was declared convergent, subtracted as
an analytic field or independently realized. The analytic extension used in
this argument is a mathematical germ; it is not a physical value in material.

The physical entrance uses this actual common restriction on E, not
equality on any hidden component. Its germ is nonzero. Otherwise
U_1 is zero on a nonempty own-fluid open set and hence on the connected
G_1 by real-analytic continuation for Helmholtz. This would give
s_1=-p_inc on G_1, incompatible with the outgoing far-field decay
s_1=O(|x|^(-1)) and |p_inc(x)|=1 for real x. Interior analyticity follows
from the same estimate (2.1) localized in G_1 with empty actual boundary
portion; its boundary assumptions are then vacuous. It is not being
substituted for the own-wall entrance estimate.

## 3. Exact analytic domain, full S, and restored physical trace

Use fact 652aba28e912217b. Write a=a_1 and define

    Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups)).

The complete coefficient functions are

    JPhi=Phi_+'(xi)Phi_-'(ups),
    Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2),
    Rop F=(1/4) integral_ups^xi ds integral_0^ups dt F(theta,s,t),
    S h=sum_(j>=0)[-Rop(Acal+Bcal L)]^j[h(theta,xi)-h(theta,ups)].

The exact second wall is

    xi_2=Psi_+(exp(i alpha)(t+i a_2 t^4+i g t^5)),
    ups_2=Psi_-(exp(-i alpha)(t-i a_2 t^4-i g t^5)),
    beta_wall(theta,xi)=ups_2(theta,xi_2(theta,.)^(-1)(xi)),
    Cwall h=h(theta,beta_wall),
    Jwall h=[Rop(Acal+Bcal L)S h](theta,xi,beta_wall),
    Eop=I-Cwall-Jwall.

Every angular derivative acts BEFORE evaluation. In particular Jwall retains
the derivatives of the full input and all cosine convolutions. The convenient
equivalent residual is Bwall h=(S h)(theta,xi_2,ups_2): Eop h=0 iff
Bwall h=0, via analytic invertible reparametrization of this same wall.

For positive R_0,tau set

    X_(R_0,tau)={h=sum_(p>=n,ell) h_(p,ell) xi^p exp(i ell theta):
      h_(p,ell)=0 for |ell|>mu(p),
      sum |h_(p,ell)| R_0^p exp(tau|ell|)<infinity}.

This is a closed subspace of the weighted coefficient l1 space. Choose rho>0
with 3rho<=R_0 and the smallness conditions of fact 652aba28e912217b. In its notation
these constants are

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2),

with kappa(4rho+|a|(4rho)^4)<1, Sigma_rho<tau and
tau'=tau-Sigma_rho>0. Choose s>0 satisfying

    |a|rho^3<1/4,
    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4.

Then Bwall maps X_(R_0,tau) boundedly into Y_(s,tau'), the FULL
Taylor/Fourier l1 residual space in t, with norm sum |b_(d,ell)|s^d
exp(tau'|ell|), and operator norm at most C_rho. No degree
character, bottom equation, later delay or Fourier component is projected
out of Y. Define the exact closed analytic kernel

    K_(R_0,tau)=ker(Bwall:X_(R_0,tau)->Y_(s,tau')).

It consists exactly of the first-axis data in this space whose complete S
reconstruction has both zero walls and the full PDE on smaller domains.
Conversely every analytic two-wall germ belongs to some such kernel after
fixed losses, if its actual lower-degree and slope conditions hold. The
germ statement is the union over positive choices of radii and strips; it
does NOT assign all germs one unproved common convergence radius.

Here is the bandwidth check for this converse. By the complete formal
classification in c3b12ad171482057, equivalently the bandwidth assertion
and analytic pure-data interface in acf7acdfa8c9fb8b, every original
degree-p coefficient has |ell|<=mu(p). Composition by Phi_+,Phi_-
raises degrees and changes no angular frequency. Thus degree d on the
first axis receives only degrees p<=d, so monotonicity of mu gives
|ell|<=mu(d). It preserves actual vanishing below n. Cauchy estimates
on smaller domains give a finite first-axis coefficient norm. Choosing
rho sufficiently small then makes Sigma_rho<tau and all printed
smallness conditions hold, after which a positive s exists. Uniqueness
of the full first-wall reconstruction in 652aba28e912217b identifies
this reconstructed field with the given actual germ.

The physical-coordinate formula, for z=X+iY,w=X-iY, is

    U_h(theta,X,Y)=(1-kappa X)^(-1/2)
                  (S h)(theta,Psi_+(z),Psi_-(w)).                 (3.1)

The theta in (3.1) is the original physical angular variable. No angular
coordinate change is used in this proof.

Choose a nonempty meridian open set V_0 inside the reconstruction domain
whose full theta product is actual common fluid, using the fixed exposed
sector and no-other-wall hypotheses. The trace is T_B h=U_h(.,B), B=(X,Y)
in V_0. All h in the chosen K are locally analytic Helmholtz solutions;
only the h supplied by section2 is claimed to be the original physical field.
The entire actual field is used, including every independent later formal
kernel coefficient and both signs. Formal Schur inverses need not be bounded
on X, and their boundedness is not used to define K.

No physical source has been removed by this definition. The present proof
uses the whole original PDE and wall recurrence, printed in section 7,
before excluding any term by degree and frequency. The input is the actual
whole homogeneous two-wall solution; no inherited lower coefficient is
reset. No character Schur inverse, right-row reduction or logarithmic change
is used. Both nonresonant characters appear explicitly in (7.1)-(7.2).

## 4. The span of physical traces retains all actual coefficient functions

For this fixed domain put

    M=closure_span^(L2(T)){T_B h:B in V_0,h in K_(R_0,tau)}.

This definition proves no observability property. It does, however, allow
one to test actual coefficient functions without independently realizing a
formal seed. If psi in M-perp, then

    (X,Y) -> integral_T U_h(theta,X,Y) conjugate(psi(theta)) dtheta

is real analytic on the connected small meridian neighborhood: joint
holomorphy and a uniform smaller strip justify the integral and all local
power series. It vanishes on V_0 and therefore throughout that neighborhood.
Every transverse Taylor coefficient of U_h is thus in M. The converse follows
by norm convergence of the Taylor series at every B in the smaller domain.

The same closed coefficient span results if U_h is replaced by V_h or W_h.
Multiplication by (1-kappa X)^(+/-1/2) and the two inverse transverse
substitutions are theta-independent, invertible and triangular in degree.
At each degree their coefficient maps are finite scalar linear combinations.
Thus every coefficient function of V_h and W_h belongs to M. This argument
uses the existing actual h, not analytic convergence of its formal seed
decomposition.

The same argument works with any ONE fixed h: if
M_h=closure_span{T_B h:B in V_0}, then M_h contains every transverse
coefficient of that field U_h and V_h. It uses no reflected field or
independent variation of a seed. We will prove the stronger failure of
the restriction lower bound already on M_h for every nonzero h.

## 5. An unavoidable actual sideband outside the old sparse resonance set

Let h be ANY nonzero element of the exact analytic kernel, and let q>=n be
the first nonzero degree of V_h. Fact c3b12ad171482057 gives q in A_n and

    V_q=F(theta) H_q(X,Y),
    F=c_+ exp(i m theta)+c_- exp(-i m theta), m=mu(q),
    H_j=(z^j-w^j)/(2i),

where at least one c_sigma is nonzero. All degrees below q vanish. From
the same complete recurrence, V_(q+1)=0 and V_(q+2) has only the carrier
frequencies +/-m. The coefficients of the PDE are theta-independent.

For nu=sigma(m+r) with c_sigma !=0, inspect the coefficient at degree q+4.
The PDE right side there uses only degrees at most q+2, so its nu component
is zero. On wall1 the nu coefficient is zero: its sole possible leading
displacement cost is3, and V_(q+1)=0. On wall2 the only shifted contribution
at nu is the fifth-wall displacement of V_q:

    [exp(i nu theta)] [t^(q+4)] V_q(t v_2+f_2 w_2)
        =q cos(q alpha) (epsilon/2)c_sigma.

Repeated displacements cost at least6; a quartic displacement of
V_(q+1) vanishes. Neither V_(q+3) nor any later free kernel enters this
degree's PDE or wall source. Hence the exact homogeneous coefficient is

    [exp(i nu theta)] V_(q+4)
      =-q cos(q alpha)/(sin((q+4)alpha))
           (epsilon/2)c_sigma H_(q+4)
      =-q epsilon c_sigma/(2 eta zeta) H_(q+4) !=0.       (5.1)

There is no collision between the two signs in (5.1). Indeed the slope
condition at infinity gives sqrt(b)>=r/3+delta, and
m>=sqrt(b)*sqrt((q+1)(q+2))>r since q>=3. Thus the shifted carriers
sigma(m+r) are distinct from all other one-step shifts and carriers.

In particular the ACTUAL analytic Fourier-mode function at nu is nonzero
on some open part of V_0; otherwise analytic meridian continuation would
make (5.1) zero. The physical multiplier is invertible and theta-independent,
so the same is true for the physical U_h.

Define the old rotation-invariant resonance spectrum, with all positive
multiple-of-three degrees retained, by

    S_b={ell in Z:ell^2=1/4+b(j+1)(j+2), j in3N}.

Here H_(S_b) denotes the closed complex span in L2(T) of
exp(i ell theta) for ell in S_b.

Strict slope gives mu(q)<m+r<mu(q+3). There is no admissible multiple-of-
three degree between q and q+3. Monotonicity therefore gives nu notin S_b.
Consequently any nonzero actual kernel defeats the proposed relation
M subset H_(S_b), not merely a relation asserted for independent formal
columns. This is a limited but actual nonrotation obstruction.

The projected nu-mode is NOT a new two-wall kernel element. Its first degree
is either q+3 or q+4: earlier coefficients have only the carriers. If it is
q+3, its frequency has magnitude strictly below mu(q+3), contradicting the
first-resonance condition required for a nonzero two-wall field at that
degree. If it is q+4, the degree is not divisible by3, contradicting the
leading two-ray wall condition. Fourier projection still solves the PDE
and first wall, but it does not solve the nonrotating second wall.

The corresponding assertion for an absolute-frequency projection retains
both +/-nu and reaches the same conclusion. Membership of this block in
a common trace space does not authorize treating its meridian field as a
solution of the original two-wall boundary problem.

## 6. The required physical consumer and the limit of a single sideband

Equation(5.1) adds one compulsory sideband from the actual lowest degree.
It does not prove an arithmetic progression, arbitrarily long frequency
blocks, positive spectral density, failure of a finite-sum short-arc bound,
or nontriviality of K. In particular a finite enlargement of a sparse
spectrum can still have a short-arc estimate. A later free origin cannot be
set independently in the analytic category without additional proof.

An angular-Laplacian coefficient-span argument can put each absolute-frequency
block into M without putting its reconstructed meridian field into K, as
section5 demonstrates. The first-resonance classification of a two-wall
solution cannot be reapplied to these projected meridian fields. An all-order
actual block statement is needed. Sections7–10 prove such a statement and refute the
required lower bound, with no formal-column realization assumption.

For the intended safe-box consumer one still needs, for every suitable arc I,

    ||sum_(j=1)^J T_(B_j)h_j||_(L2(T))
       <=C_I ||sum_(j=1)^J T_(B_j)h_j||_(L2(I)),          (6.1)

uniformly in J, all h_j in the exact kernel and all allowed B_j, followed by
analytic-on-I implies globally analytic representative in M. Closedness of
K or of M alone proves neither assertion. An adequate alternative finite
physical-state/DtN consumer has not been produced here.

Even in a setting where (6.1) and analytic recovery hold, a proposed
propagated physical relation must separate
the complete inhomogeneous original Cauchy data. On an enclosing sphere

    (partial_(R_ext)-Lambda_out)U
        =(partial_(R_ext)-Lambda_out)p_inc.

Here R_ext is the radius of a sphere centered at o enclosing both obstacles,
and Lambda_out is its exterior outgoing Helmholtz Dirichlet-to-Neumann
map. This identity follows from U=p_inc+s and
partial_(R_ext)s=Lambda_out(s|sphere); the total field U is not assumed
outgoing. No response term may be discarded. The identity also holds for
axial incidence d_inc parallel to a_axis. A proper M, or the sideband
calculation alone, supplies no propagated zero rotational mean or other
complete source separation. No uniqueness conclusion is drawn.

## 7. New all-order outer-edge recurrence

This section is an internal calculation in the present integrated proof. Write
gamma=epsilon/2, and write Q=X^2+Y^2 to avoid confusing the transverse
quadratic polynomial with the fixed angular integer r.

Start with the COMPLETE recurrence of c3b12ad171482057. Set V_d=0
for d<n, and define the mixed-monomial inverse on degree-d-2 data by

    I_d(z^u w^v)=z^(u+1)w^(v+1)/[4(u+1)(v+1)].

For d>=n let

    P_d=I_d[-k^2 V_(d-2)
            -sum_(h=0)^(d-n-2)(h+1)kappa^h X^h L V_(d-2-h)],
    b_(i,d)=-[t^d]sum_(e<d)V_e(theta,t v_i+f_i(theta,t)w_i),
    c_d=b_(1,d)-P_d(v_1).

An empty sum is zero. If sin(d alpha)!=0 the entire coefficient is

    V_d=P_d+c_d C_d
          +[b_(2,d)-P_d(v_2)-c_d cos(d alpha)]H_d/sin(d alpha).

If d is a positive multiple of three, its entire compatibility is

    b_(2,d)-cos(d alpha)b_(1,d)-P_d(v_2)
                                    +cos(d alpha)P_d(v_1)=0,
    V_d=P_d+c_d C_d+A_d H_d.

The periodic function A_d is fixed by the next resonant compatibility,
with its true periodic kernel retained when present. These finite formulas
keep every previous coefficient, every repeated wall displacement, every
potential coefficient and every angular convolution before the extraction
below. The normalized origin columns are used only as FORMAL coefficient
devices within this exact recurrence.

Fix ANY existing formal origin q in A_n and its positive carrier m=mu(q).
Use the accepted normalized complete formal column of fact c3b12ad171482057, but do
not assume it converges. For j>=0 put

    p_j=q+3j, nu_j=m+jr,
    tau_j=k^2+kappa^2(1/4-nu_j^2),
    t_j=kappa^2(mu(p_j)^2-nu_j^2).

Let u_j be the scalar coefficient of H_(p_j) at angular frequency nu_j
in degree p_j. Thus u_0=1; define u_j=0 for j<0. The cone separation gives
t_j>0 for j>=1. We will derive a recurrence retaining the full PDE and
wall equation, with no analytic inverse or angular zero-mode division.

For compactness write p=p_j. At the outer edge the three degrees have
exactly the following forms:

    [e^(i nu_j theta)] V_p       = u_j H_p,
    [e^(i nu_j theta)] V_(p+1)   = B_j H_(p+1),
    [e^(i nu_j theta)] V_(p+2)   = -tau_j u_j Q H_p/[4(p+1)]
                                  +C_j H_(p+2),                (7.1)

where

    B_j=-eta (p-3) gamma u_(j-1)/zeta,
    C_j=(p-2)(p-6) gamma^2 u_(j-2)/(2 zeta^2).           (7.2)

Proof of completeness of this extraction: the frequency bound in fact c3b12ad171482057
at degree d is at most m+r floor((d-q)/3). At resonant degree p all
nonharmonic and first-wall cosine terms come from lower degrees and have
offset at most j-1; this is also explicitly proved in that fact, proof§3.
Therefore only the harmonic amplitude can occur at this edge. At degree
p+1 its PDE source uses degrees <=p-1, all having offset <=j-1. Its first
wall source is zero at this edge. The second-wall source is the one
quintic displacement of u_(j-1)H_(p-3). Using

    cos((p-3)alpha)=eta cos(p alpha),
    sin((p+1)alpha)=zeta cos(p alpha)

gives the first formula in (7.2). No theta-independent quartic displacement
can reach offset j at this degree.

At degree p+2 the only PDE source at this frequency is -tau_j u_j H_p.
The displayed mixed particular solution has zero values on both tangent
rays. A quintic displacement of B_(j-1)H_(p-2) supplies the wall source.
Two quintic displacements of u_(j-2)H_(p-6) have coefficient zero because
the second normal derivative of H_(p-6) on the second ray is
-(p-6)(p-7)sin((p-6)alpha)=0. There are no other possible edge terms.
The identities cos(2alpha)=-1/2, sin(2alpha)=-eta zeta give
C_j=-eta(p-2)gamma B_(j-1)/(2zeta), which is (7.2).

Now impose the FULL degree-p+3 second-wall compatibility. Set
sigma_p=cos(p alpha). The PDE particular solution at frequency nu_j is

    -tau_j B_j Q H_(p+1)/[4(p+2)]
    -kappa L_j u_j {Q H_(p+1)/[4(p+2)]
                    +Q^2 H_(p-1)/[8(p+1)]},
    L_j=kappa^2(1/4-nu_j^2).

The first-wall cosine amplitude is -a_1 p u_j. Together with the single
quartic contribution a_2 p sigma_p u_j on wall2, the terms involving u_j
sum to -K_p t_j u_j, where

    K_p=sigma_p kappa zeta p/[8(p+1)(p+2)].

All remaining linear-in-gamma terms, including the k^2 potential and the
angular derivative at the previous frequency, sum to

    eta sigma_p gamma(p-3)/4
      {tau_j/(p+2)-tau_(j-1)/(p-2)} u_(j-1).            (7.3)

For clarity, the three cubic-in-gamma wall contributions before cancellation
are exactly

    -eta sigma_p gamma^3
       (p-1)(p-5)(p-9)/(4 zeta^2) u_(j-3),
    +eta sigma_p gamma^3
       (p-5)(p-6)(p-9)/2 u_(j-3),
    -eta sigma_p gamma^3
       (p-9)(p-10)(p-11)/6 u_(j-3).                    (7.4)

They arise, respectively, from one quintic displacement of the harmonic
C_(j-1) term, two quintic displacements of B_(j-2), and three quintic
displacements of u_(j-3). The first normal derivative of Q vanishes on
a ray, so the mixed previous particular solution is already exactly in
(7.3). Since zeta^2=3/4, the bracket after factoring
eta sigma_p gamma^3(p-9)u_(j-3) in (7.4) is

    -(p-1)(p-5)/3+(p-5)(p-6)/2-(p-10)(p-11)/6=-5.     (7.5)

This finite polynomial identity is the crucial signed cancellation. It
leaves a NONZERO coefficient; it is not an unsigned path estimate.

To check that no wall words are absent, start at degree p_i+s, with
s in {0,1,2}, and offset i-h from the carrier, where h>=0 is an integer.
Use A quintic and B quartic displacements. If v of the A cosine factors
choose their negative frequency, the final offset condition is
i-h+A-2v=j. The degree condition is 3i+s+4A+3B=3j+3. Eliminating i gives

    3h+6v+s+A+3B=3.                                  (7.7)

For an actual displaced source A+B>=1, this forces h=v=0. Its possibilities
are (s,A,B)=(0,0,1),(2,1,0),(1,2,0),(0,3,0). These are precisely the
quartic term, (7.3), and (7.4). If A=B=0, one is evaluating the current
degree on the tangent ray, already retained in its full PDE particular
solution and harmonic terms. In particular its unknown H_(p+3) coefficient
at this frequency is retained but has zero value on BOTH tangent rays;
it cannot change this compatibility. Thus no interior cone contribution supplies
a missing displaced source. Replacing the right side of (7.7) by1 or2
also verifies the exhaustive source lists for (7.1)–(7.2). In the PDE only its constant potential at
degree p+1 and first curvature coefficient at degree p can reach this
edge. All higher exact potential coefficients fall strictly inside it.

Dividing the entire compatibility by K_p gives the exact recurrence

    t_j u_j = F_j u_(j-1)+G_j u_(j-3), j>=1,           (7.6)

    F_j=2 eta gamma(p-3)(p+1)/[kappa zeta p(p-2)]
          *{(p-2)tau_j-(p+2)tau_(j-1)},
    G_j=-40 eta gamma^3(p-9)(p+1)(p+2)/(kappa zeta p).

For j=1,2 the last term is absent under the zero-negative-index convention.
For j>=3, p-9=q+3(j-3)>0, so G_j !=0. The precise F_j may vanish and
its sign may change; no positivity of F_j or u_j is assumed.

There cannot be three consecutive zeros in (u_j)_(j>=0). If u_s=u_(s+1)
=u_(s+2)=0 for s>=1, use (7.6) at s+2>=3 to get u_(s-1)=0. Repeat
backward, contradicting u_0=1. A block starting at0 already contradicts
u_0=1. Thus among 0,...,J at least floor((J+1)/3) coefficients are nonzero.

## 8. Transfer of arbitrarily long edge packets to one ACTUAL convergent field

This is where actual and formal quantifiers must be kept distinct. Fix ANY
ONE nonzero h in K, with its ACTUAL complete seed coefficients c_(q,+),c_(q,-).
Call q occupied when this pair is nonzero. No symmetry of h is assumed and
neither signed coefficient is discarded. Since the PDE and both exact walls
are even in theta, reflection of the normalized positive FORMAL column is
the negative formal column by the cone uniqueness in fact c3b12ad171482057. Thus its
negative outer edge has the same scalar u_j in (7.6). This identifies formal
coefficients; it does not replace the physical field by a reflection.

If only finitely many q are occupied, choose the largest such q. For every
j>=0, at d=q+3j the positive edge frequency nu_j=mu(q)+jr receives no
contribution from any lower origin p<q. Indeed its entire cone obeys

    |ell|<=mu(p)+r(d-p)/3
          <mu(q)+r(d-q)/3=nu_j.                       (8.1)

The negative seed at the same q cannot reach the positive edge; the positive
seed cannot reach the negative edge. There are no nonzero higher seeds.
Consequently the ACTUAL degree-d absolute-frequency projection is exactly

    [V_d]_(|ell|=nu_j)=u_j H_d
       {c_(q,+)exp(i nu_j theta)+c_(q,-)exp(-i nu_j theta)}.     (8.3)

This is finite coefficient extraction in an already convergent field. No
convergence of a single normalized column was used.

If infinitely many q are occupied, the fixed admissible origin set A_n has
arbitrarily long gaps after every sufficiently large element. Here is a
complete arithmetic proof of the needed property. Write beta=sqrt(b).
The equality defining an admissible integer m has expansion

    m=beta(q+3/2)+O(1/q).

If beta is irrational and two admissible degrees arbitrarily far out have
bounded positive difference, pass to a subsequence with this integer
difference h fixed. The integer differences of their m-values are bounded
and have a fixed subsequence, while their limit is beta h, irrational.
This is impossible. If beta=s/t is rational in lowest positive terms, then

    (2tm-s(2q+3))(2tm+s(2q+3))=t^2-s^2.

For s!=t there are only finitely many integer factor pairs; for s=t=1,
2m=2q+3 is impossible. Thus an infinite A_n has gaps tending to infinity.

Given J, choose an occupied actual q so far out that no admissible origin
lies in (q,q+3J]. For 0<=j<=J no higher seed has yet entered, and (8.1)
again excludes EVERY lower seed, including every lower negative seed.
Hence the same actual-coefficient identity (8.3) holds on this whole packet.
The actual h is unchanged as J varies. It can contain arbitrarily many
later kernels and all of them remain present; their delayed entry, not
their removal, justifies the extraction.

In both cases, arbitrarily long packets of actual coefficient functions
contain at least floor((J+1)/3) nonzero frequencies from

    {m,m+r,...,m+Jr}.                                  (8.2)

The starting m may depend on J, which will not affect the recovery test.

## 9. Spectral projection of these actual COEFFICIENTS belongs to M

This argument is specific to the analytic kernel and finite Fourier
polynomial coefficients; it does not assume an invariant domain for an
unbounded angular operator. The needed finite-power statement is proved here.

By section4 every coefficient of V_d for our fixed h belongs to M_h. The original PDE
in homogeneous degrees says

    L V_d=-Delta_perp V_(d+2)-k^2 V_d
          -sum_(a=1)^d (a+1)kappa^a X^a L V_(d-a).      (9.1)

Induction on d proves that the coefficients of L V_d lie in M_h: the
first two terms in (9.1) use coefficient functions of V, and every term
in the sum has a smaller degree for its L factor. All degrees below n
vanish. For the next induction, suppose every coefficient of L^(j-1)V_d
is in M_h for ALL d. Apply L^(j-1) to (9.1), then induct on d. The
first two terms now use the known power j-1, including degree d+2;
the finite sum uses power j only at smaller degrees. This proves every
coefficient of L^j V_d is in M_h. Only finite sums and scalar linear
combinations are used. The theta-independent exact PDE coefficient is
essential here.

Each coefficient f(theta) of V_d has a finite Fourier support, by fact c3b12ad171482057.
For any absolute frequency nu in that support, polynomial interpolation
at the finitely many distinct eigenvalues kappa^2(1/4-lambda^2) of L on
this support constructs a polynomial P such that P(L)f is precisely its
|nu|-frequency projection. The just-proved finite powers imply P(L)f in M_h.
There is no passage of an unbounded operator through an arbitrary L2 limit.

Apply this to the coefficient of X^(d-1)Y in (8.3), whose coefficient in H_d
is the nonzero integer d. Put C_q=(|c_(q,+)|^2+|c_(q,-)|^2)^(1/2)>0 and define
A_q=c_(q,+)/C_q, B_q=c_(q,-)/C_q. Whenever u_j!=0, it follows that

    A_q exp(i(m+jr)theta)+B_q exp(-i(m+jr)theta) in M_h.         (9.2)

The SAME actual pair (A_q,B_q) applies to the entire packet, and
|A_q|^2+|B_q|^2=1. Division by d u_j C_q is allowed in this complex
linear space. These projected functions are angular members of M_h subset M,
not new solutions of the second-wall problem. The amplitudes are inherited
from the fixed actual field, not independently chosen to achieve a parity.

## 10. A direct failure of the required finite-sum short-arc lower bound

Fix any nonzero h in K as in section8. Let I be ANY angular arc of length

    0<L_I<=1/(100 exp(1) r).                            (10.1)

Write it in a lift as |theta-theta_0|<a, a=L_I/2. For arbitrarily large J,
let S_J subset {0,...,J} be the nonzero indices in the packet from section8,
N=|S_J|>=floor((J+1)/3), and K_J=floor((N-1)/2). Choose complex numbers
c_j, j in S_J, with sum |c_j|^2=1, satisfying

    sum_(j in S_J)c_j (i j r)^ell exp(+i j r theta_0)=0,
    sum_(j in S_J)c_j (i j r)^ell exp(-i j r theta_0)=0,
                       ell=0,...,K_J-1.               (10.2)

There are at most 2K_J<N linear equations, so such a vector exists. Define
P_J(theta)=sum c_j exp(i j r theta). Taylor's integral remainder at the two
centers +/-theta_0, with (10.2), gives for theta in I

    |P_J(theta)|, |P_J(-theta)|
       <=sqrt(N)(rJ a)^K_J/K_J!
       <=sqrt(N)(exp(1) rJ a/K_J)^K_J.                 (10.3)

The derivative estimate used here is simply
|P_J^(K_J)(theta)|<=sum |c_j|(rJ)^K_J<=sqrt(N)(rJ)^K_J
on the real line. The factorial lower bound K!>=(K/exp(1))^K follows by
integrating log x, so no concentration or density theorem is imported.

For J>=14, the integer lower bound on N gives
K_J>=floor((J-2)/6)>=(J-7)/6>=J/12.
By (10.1), exp(1)rJ a/K_J<=12/200<1/2. Let

    f_J(theta)=sum_(j in S_J)c_j
        {A_q exp(i(m+jr)theta)+B_q exp(-i(m+jr)theta)}.

Section9 gives f_J in M_h. The positive frequencies are distinct positive
integers and none equals a negative frequency. Orthogonality and
|A_q|^2+|B_q|^2=1 give ||f_J||_(L2(T))=sqrt(2pi). On I use

    f_J=A_q exp(i m theta)P_J(theta)
                       +B_q exp(-i m theta)P_J(-theta).

Since |A_q|+|B_q|<=sqrt(2), this proves

    ||f_J||_(L2(I))<=sqrt(2 L_I N) 2^(-K_J) ->0.        (10.4)

The moving carrier m has canceled from this upper bound. This is why no
uniform bound on the origin degrees or the packet locations was needed.

Therefore restriction M_h->L2(I), and hence M->L2(I), is NOT bounded below
for every I satisfying (10.1). In particular (6.1) cannot hold for all finite
sums of actual traces. If it held even on the algebraic span of traces of
this ONE h, continuity of both L2 norms would extend it to M_h, contradicting
(10.4). More concretely, approximate each f_J in L2(T) by a finite sum
sum_l z_l T_(B_l)h with error tending to zero. Its full norm stays away
from zero and its I norm tends to zero. For the formulation (6.1), write
this as sum_l T_(B_l)(z_l h); all z_l h belong to the SAME K by linearity.

This yields the following complete CONDITIONAL-ON-NONZERO-K conclusion:
for the exact analytic nonrotation model and strict slope hypotheses, the
common closed span of all physical traces of the full analytic two-wall
kernel cannot provide the uniform finite-sum short-arc recovery (6.1).
If K=0, the common-space route is vacuous and a physical entrance
would itself exclude that exact collar. This proof does not establish K=0
or construct any nonzero physical pair. It instead treats every possible
nonzero actual kernel element and disproves the required lower bound.

The result uses full original coordinates, both signs, all existing origins,
both nonresonant degree roles (the B_j and C_j lines), every later independent
kernel and the whole PDE/wall source before the justified edge extraction.
It does not conclude canonical column divergence, nor any general uniqueness
theorem. It gives no permission to discard the original outgoing response.

## 11. Exact conclusion, remaining decision and whole review scope

For clarity the quantified conclusion proved internally above is: for every
fixed exact model satisfying section1, every admissible fixed analytic domain
of section3 and every nonempty full-circle fluid meridian open set V_0 as
specified there, if K_(R_0,tau) contains a nonzero element, then for every
angular arc I with 0<|I|<=1/(100 exp(1)r) and every C<infinity, some finite
sum F=sum_(j=1)^J T_(B_j)h_j, with B_j in V_0 and h_j in that SAME K, obeys

    ||F||_(L2(T)) > C ||F||_(L2(I)).

More strongly, for ANY ONE fixed nonzero h in K the violating finite sum
can be chosen in span{T_B h:B in V_0}; in the displayed formulation all
h_j are scalar multiples of that fixed h. No reflected or parity-projected
physical field is required. Higher origin degrees selected
in the infinite-support case are its existing coefficients. Analyticity
is used to transfer actual Taylor coefficients into the closed trace span;
it is never concluded from the formal seed representation. The finite sums
approximating f_J may have poorly conditioned coefficients, which is allowed
because the proposed bound must be uniform over ALL finite sums. No bound
on those coefficients or on their number is assumed by the consumer.

Thus the proposed route "a nonzero full analytic kernel, then a common M
with all short-arc lower bounds, then propagation using those bounds" is blocked
under this exact cosine/slope model.
The conditional analytic-recovery theorem does not repair a lower bound
that fails. The original source-separation question remains necessary for
any other route. In particular a relation retaining additional correlated
physical state might evade this particular common-space obstruction; none
has been established in this probe. Nor has triviality of K been proved.

The only native premises of this proof are c3b12ad171482057,
652aba28e912217b and acf7acdfa8c9fb8b. The complete wall-source
recurrence, actual coefficient extraction and physical reconstruction
above retain the original state directly; no optional primed-coordinate
or transformed-forcing premise is needed. CDN2010 supplies precisely the
own-wall analytic entrance stated in section2. All other new steps are
proved internally. This concludes the theorem at its stated local scope.

## intuition
The exact outward edge has a nonzero lag-three coefficient. For any one actual analytic kernel member, strict cone separation and admissible-origin gaps isolate arbitrarily long packets in its existing Taylor coefficients. Finite polynomial projections in the angular Laplacian put the signed packets in the same field's meridian trace span. Two-center envelope vanishing defeats every coefficient-independent all-finite-sums short-arc restriction bound. Analytic own-wall regularity supplies the physical germ entrance, without proving kernel existence or uniqueness.

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/24e75b775030b033.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 24e75b775030b033
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [c3b12ad171482057, 652aba28e912217b, acf7acdfa8c9fb8b]
glossary_introduces: {}
external_refs: [{"key": "CDN2010", "authors": ["Martin Costabel", "Monique Dauge", "Serge Nicaise"], "title": "Corner Singularities and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth domains", "year": 2010, "cited_for": "Homogeneous Dirichlet analytic boundary estimate on bounded nested local domains: for an analytic elliptic second-order operator with admissible covering Dirichlet trace, any H2 solution of Lu=0 with zero trace on the analytic boundary portion satisfies |u|_(H^s(Omega_1)) <= s! A^(s+1)||u||_(H^1(Omega_2)), s>=2, with A independent of u and s. Section 1.1.b identifies these factorial bounds with convergent Taylor extension; admissibility 2.2.20, ellipticity/covering 2.2.31 and local proof section 2.6 are checked. Empty-boundary localization also supplies the interior analyticity used for continuation.", "grounding": "Exact-title search_arxiv_theorems query saved in MATLAS_CDN_SEARCH.json returned unrelated results. This non-arXiv primary source is grounded in the actual author PDF and HAL identifier, with source bytes and actual reading ledger saved; no arXiv match is claimed.", "paper_id": "hal-00453934", "source_sha256": "768265cc3539424fab9271e98d204be25f87068144f38514698579c35661096c", "theorem_id": "Theorem 2.7.1(i)", "url": "https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf", "version": "February 2010 preliminary electronic-book version"}]
---

## statement
# Actual analytic entrance and the single-field short-arc obstruction

Fix real numbers k>0, R>0 and kappa=1/R, a point o in R^3, and an
orthonormal frame (e_x,e_y,a_axis). Let T=R/(2pi Z), with Lebesgue
measure dtheta and its ordinary complex L2 norm. Use the circle chart

    Phi(theta,X,Y)=o+(R-X)(cos(theta)e_x+sin(theta)e_y)+Y a_axis

on a sufficiently small tube with R-X>0. Put z=X+iY and w=X-iY;
their complexifications are independent variables. Let alpha belong to
{pi/3,2pi/3}, eta=cos(3alpha), zeta=sin(alpha)=sqrt(3)/2,
v_1=(1,0), v_2=(cos(alpha),sin(alpha)), and let w_i be the positive
pi/2 rotation of v_i. Fix a_1,a_2 in R, epsilon in R\{0}, and r in
{1,2,...}. The two EXACT sheets in this chart, including their specified
one-sided material/fluid germs, are

    (X,Y)=t v_1+a_1 t^4 w_1,
    (X,Y)=t v_2+(a_2 t^4+epsilon cos(r theta)t^5)w_2.

These are exact equations, with no further unspecified wall terms.
Put g(theta)=epsilon cos(r theta), D=a_2-eta a_1<0,
b=-8D/(kappa^3 zeta)>0 and

    mu(x)=sqrt(1/4+b(x+1)(x+2)), x>=0,
    L=kappa^2(partial_theta^2+1/4).

Assume there is an EXISTING integer n in {3,6,9,...} with mu(n) a
positive integer, and a real delta>0 such that

    mu'(x)>=r/3+delta for every real x>=n.

All solutions considered in the analytic domain below have their actual
transverse Taylor coefficients zero in degrees less than n. This is a
hypothesis on the whole field, not a deletion of its lower degrees.
Define the set of existing origins

    A_n={q>=n:q in {3,6,9,...}, mu(q) is a positive integer}.

No infinitude of A_n is assumed. For d>=1 define
H_d=(z^d-w^d)/(2i), C_d=(z^d+w^d)/2. For a physical-coordinate
Helmholtz field U put V=(1-kappa X)^(1/2)U, using the branch equal
to one at X=0. Its full equation is

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0.              (1)

Define the exact first-wall coordinate maps and inverse germs by

    Phi_+(xi)=xi+i a_1 xi^4, Phi_-(ups)=ups-i a_1 ups^4,
    Psi_+=Phi_+^(-1), Psi_-=Phi_-^(-1),
    JPhi=Phi_+'(xi)Phi_-'(ups),
    Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).

For a formal series F define the coefficientwise integration operator

    Rop F=(1/4) integral_ups^xi ds integral_0^ups dt F(theta,s,t).

For one-axis data h(theta,xi) vanishing at xi=0 define the FULL
first-wall reconstruction

    S h=sum_(j>=0)[-Rop(Acal+Bcal L)]^j
                          [h(theta,xi)-h(theta,ups)].          (2)

Here every theta derivative acts before any wall substitution. The
series is initially coefficientwise; the analytic bounds below give
its convergent meaning. Its exact second-wall arguments are

    xi_2(theta,t)=Psi_+(exp(i alpha)(t+i a_2 t^4+i g(theta)t^5)),
    ups_2(theta,t)=Psi_-(exp(-i alpha)(t-i a_2 t^4-i g(theta)t^5)),
    Bwall h=(S h)(theta,xi_2(theta,t),ups_2(theta,t)).             (3)

Equivalently, put beta_wall(theta,xi)=ups_2(theta,xi_2(theta,.)^(-1)(xi)),
Cwall h=h(theta,beta_wall(theta,xi)),
Jwall h=[Rop(Acal+Bcal L)S h](theta,xi,beta_wall(theta,xi)), and
Eop=I-Cwall-Jwall, where I is the identity operator. Then Eop h=0
means exactly Bwall h=0 on smaller analytic domains.

For R_0,tau>0 let X_(R_0,tau) be the complex Banach space of series

    h=sum_(p>=n,ell in Z) h_(p,ell) xi^p exp(i ell theta),
    h_(p,ell)=0 if |ell|>mu(p),
    ||h||_(R_0,tau)=sum |h_(p,ell)|R_0^p exp(tau|ell|)<infinity.

The same weighted coefficient norm for a series in two transverse
variables uses the sum of their exponents. Choose rho>0 such that

    3rho<=R_0, |a_1|rho^3<1/4,
    kappa(4rho+|a_1|(4rho)^4)<1.

Define

    J_rho=(1+4|a_1|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a_1|(4rho)^4)]^(-2),
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2),
    tau'=tau-Sigma_rho>0.

Choose s>0 satisfying

    s+|a_2|s^4+|epsilon|exp(r tau')s^5<=rho-|a_1|rho^4.

Let Y_(s,tau') be the FULL residual coefficient space of series
sum_(d>=0,ell in Z) b_(d,ell)t^d exp(i ell theta) with norm
sum |b_(d,ell)|s^d exp(tau'|ell|). No degree class or Fourier
frequency is removed. Define

    K=K_(R_0,tau)=ker(Bwall:X_(R_0,tau)->Y_(s,tau')),
    U_h(theta,X,Y)=(1-kappa X)^(-1/2)
                    (S h)(theta,Psi_+(X+iY),Psi_-(X-iY)).       (4)

Choose a connected small real meridian neighborhood N of (0,0) on
which (4) is jointly analytic with a positive angular strip, and a
nonempty open set V_0 subset N such that its product with ALL theta
lies in the specified common-fluid sector of the two original sheet
germs. In a physical application this sector must belong to the
unbounded common exterior component and no other original wall may
enter the collar. For B=(X,Y) in V_0 put T_B h=U_h(.,X,Y), and set

    M_h=closure_span^(L2(T)){T_B h:B in V_0},
    M=closure_span^(L2(T)){T_B h:B in V_0,h in K}.

All spans and scalar coefficients are complex.

The following is one integrated local theorem.

**Analytic domain and actual entrance.** Bwall is bounded with
||Bwall h||_(s,tau')<=C_rho||h||_(R_0,tau), and K is closed.
Equation (2) reconstructs the full analytic solution of the transformed
PDE with its first zero wall and first-axis value h; it also determines
the other pure axis and all mixed coefficients. Formula (4) identifies
K exactly with the analytic solutions in this input domain of the
full original equation (1) and both exact zero walls. Conversely every
analytic two-wall germ satisfying actual vanishing below n belongs to
some such K after positive radius and strip losses. This is a union
of analytic domains, not a common convergence claim for arbitrary
formal seed arrays.

Here is the physical entrance to that germ statement. Fix the original
arbitrary incident direction d_inc in S^2, and coefficient-one plane
p_inc(x)=exp(ik d_inc dot x). Suppose D_1,D_2 are nonempty bounded
open sets in R^3 with complete one-sided embedded C-infinity boundaries
Gamma_1,Gamma_2 and connected own exteriors
G_j=R^3\closure(D_j). They may in particular be CB obstacles, meaning
that each material is path connected and each complete boundary is
connected. Let U_j=p_inc+s_j be their actual sound-soft fields:
(Delta+k^2)U_j=0 in G_j, U_j=0 on ALL Gamma_j, and s_j is outgoing.
Use the full complex far fields in the convention
s_j(varrho omega)=exp(ik varrho)F_j(omega)/(4pi varrho)+O(varrho^(-2))
as varrho tends to infinity, omega in S^2.
Let E be the unbounded connected component of G_1 intersect G_2.
Assume the complete complex far fields agree, and let U_1=U_2 on E
denote their common restriction. Suppose the circle Phi(T,0,0) is contained
in Gamma_1 intersect Gamma_2 intersect boundary(E), the local original
walls are exactly those printed above with their actual sides, and
the stated common-sector/no-other-wall condition holds. Finally suppose
the actual one-sided transverse jet of the conjugated field vanishes
below the printed n; n and the geometry must satisfy the same strict
slope assumptions, without altering that field.

Then U_1 and U_2 have a common nonzero analytic germ along the entire
circle, solving the PDE and both exact zero walls. Its first-axis
data belongs to one of the K just defined on sufficiently small
positive domains. This entrance uses analytic Dirichlet regularity
at each original analytic own-wall portion, not interior analyticity
alone. It asserts no analytic boundary for a general smooth CB pair
and no extension as a physical field inside material.

**Single-field finite-sum obstruction.** For EVERY admissible fixed
analytic domain above, EVERY such V_0, EVERY ONE fixed nonzero h in K,
EVERY angular arc I_arc with

    0<|I_arc|<=1/(100 exp(1)r),

and EVERY real C>=0, there are an integer J>=1, points B_1,...,B_J
in V_0 and complex scalars z_1,...,z_J such that

    F=sum_(j=1)^J z_j T_(B_j)h,
    ||F||_(L2(T))>C||F||_(L2(I_arc)).                            (5)

Thus restriction is not bounded below on M_h, already for the
meridian trace span of the SAME actual field. In particular, if
K is nonzero, no constant C_(I_arc) can give

    ||sum_(j=1)^J T_(B_j)h_j||_(L2(T))
       <=C_(I_arc)||sum_(j=1)^J T_(B_j)h_j||_(L2(I_arc))         (6)

for ALL J, ALL h_j in this same K and ALL B_j in V_0, independently
of their number and coefficients. In (5) all h_j=z_j h are scalar
multiples of one unchanged h.

The proof retains both signed seed coordinates at every existing
q in A_n, every independent later kernel, both intervening nonresonant
degree equations and the complete PDE and wall source before its
degree/frequency extraction. It uses only finite absolute-frequency
projections of actual Taylor coefficients in M_h; their meridian
fields are not asserted to satisfy the nonrotating second wall.
No reflected physical field, independently realizable analytic seed,
or convergence of an individual normalized formal column is required.

This is an obstruction to the stated unrestricted common-trace-space
short-arc consumer, not to every possible relation retaining correlated
physical state. It proves neither K=0 nor K nonzero, no canonical
column divergence, and no original-plane-wave contradiction or general
N/X/CB/SC uniqueness theorem. For any other proposed physical consumer
the original source remains the complete identity, on an enclosing
sphere of radius R_ext about o,

    (partial_(R_ext)-Lambda_out)U
        =(partial_(R_ext)-Lambda_out)p_inc,                    (7)

where Lambda_out is the exterior outgoing Helmholtz Dirichlet-to-Neumann
map on that sphere. Here U=p_inc+s is the actual total field outside
both obstacles, so (7) retains the whole outgoing response s. Axial
incidence d_inc parallel to a_axis is included: no nonaxial assumption,
zero rotational mean, or source separation is supplied by (5).

Native predecessors used: c3b12ad171482057, 652aba28e912217b,
acf7acdfa8c9fb8b. The external boundary input is the precise
homogeneous Dirichlet specialization of Costabel--Dauge--Nicaise,
2010, Theorem 2.7.1(i), stated and checked in the proof.

## proof

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/652aba28e912217b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: 652aba28e912217b
problem_id: cb-uniqueness-20261010t153933z
author: max2
predecessors: [9186596065d1c965, c3b12ad171482057]
glossary_introduces: {}
external_refs: []
---

## statement
# Analytic first-wall reduction and the complete second-wall operator

Let k,kappa>0, alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta=sin(alpha), and theta in T=R/(2pi Z). Let a,a2,epsilon be real
and r a positive integer. Put

    g(theta)=epsilon cos(r theta), D=a2-eta a<0,
    b=-8D/(kappa^3 zeta)>0, L=kappa^2(partial_theta^2+1/4),
    mu(x)=sqrt(1/4+b(x+1)(x+2)),
    lambda_p=-kappa^2 b(p+1)(p+2), T_p=L-lambda_p.

Let z=X+iY,w=X-iY be independent complex variables, and let
H_p=(z^p-w^p)/(2i), C_p=(z^p+w^p)/2. Consider the coefficientwise
system for a formal series V with smooth complex periodic coefficients,

    4 V_zw+[k^2+(1-kappa(z+w)/2)^(-2)L]V=0,
    V(theta,t+i a t^4,t-i a t^4)=0,
    V(theta,e^(i alpha)(t+i a2 t^4+i g t^5),
             e^(-i alpha)(t-i a2 t^4-i g t^5))=0.       (1)

Fix an EXISTING n in3N={3,6,9,...} with mu(n) a positive integer,
and suppose mu'(x)>=r/3+delta for all x>=n, for a fixed delta>0.
All full solutions discussed below vanish in degrees below n. Let
A_n={q>=n:q in3N,mu(q) is a positive integer}. The canonical columns
V^(q,sigma), q in A_n, sigma in {+1,-1}, are the formal columns of
fact c3b12ad171482057: leading term exp(i sigma mu(q)theta)H_q,
with degree-d support in |ell-sigma mu(q)|<=r floor((d-q)/3).
Every later kernel parameter of both signs is retained in their full
coefficientwise product. No infinitude of A_n is assumed.

For F=sum F_(u,v,ell)z^u w^v exp(i ell theta), define

    ||F||_(rho,tau)=sum |F_(u,v,ell)|rho^(u+v)exp(tau|ell|).

For a scalar theta function use ||F||_tau=sum|Fhat(ell)|exp(tau|ell|).
The same coefficient norms are used in every transverse coordinate.
The pure projection pi keeps z-only and w-only monomials; since all
series here vanish below n>=3, there is no constant to count twice.

The following is one reduction theorem for this exact local model.

**1. Both pure coordinates and the complete first-wall inverse.**
Define Phi_+(xi)=xi+i a xi^4, Phi_-(ups)=ups-i a ups^4 and their
inverse germs Psi_+,Psi_-. Then

    W(theta,xi,ups)=V(theta,Phi_+(xi),Phi_-(ups))

straightens the first wall exactly to xi=ups. The full transformed
PDE is

    4 W_(xi ups)+(Acal+Bcal L)W=0,
    JPhi=Phi_+'(xi)Phi_-'(ups), Acal=k^2 JPhi,
    Bcal=JPhi[1-kappa(Phi_+(xi)+Phi_-(ups))/2]^(-2).     (2)

Its exact second wall is

    xi2=Psi_+(e^(i alpha)(t+i a2 t^4+i g t^5)),
    ups2=Psi_-(e^(-i alpha)(t-i a2 t^4-i g t^5)).        (3)

If pi V=sum_p(h_p^+ z^p+h_p^- w^p), the two pure outputs satisfy

    tilde h_d^+=sum_(p+3j=d)binom(p,j)(i a)^j h_p^+,
    tilde h_d^-=sum_(p+3j=d)binom(p,j)(-i a)^j h_p^-,
    h_d^+=sum_(p+3j=d)(p/d)binom(d+j-1,j)(-i a)^j tilde h_p^+,
    h_d^-=sum_(p+3j=d)(p/d)binom(d+j-1,j)( i a)^j tilde h_p^-.
                                                               (4)

At every finite cutoff the forward substitution is bounded by the
radius change s->s+|a|s^4. If |a|u^3<1/4 and 0<s<=u-|a|u^4,
the inverse substitution has norm at most1 from radius u to radius s.
These bounds hold for the full series and both pure outputs separately,
with constants independent of the cutoff or origin degree. The maps
preserve every origin cone and all its independent kernel coordinates.

For h(theta,xi) vanishing at xi=0 define, coefficientwise,

    R F=(1/4)int_ups^xi ds int_0^ups dt F(s,t),
    S h=sum_(j>=0)(-R(Acal+Bcal L))^j[h(xi)-h(ups)].     (5)

This is the unique full formal solution of (2) with W(xi,0)=h(xi)
and W(t,t)=0. It determines the other pure axis as well. For rho>0
so small that kappa(4rho+|a|(4rho)^4)<1 put

    J_rho=(1+4|a|(4rho)^3)^2,
    B_rho=[1-kappa(4rho+|a|(4rho)^4)]^(-2),
    M_ell=J_rho[k^2+kappa^2 B_rho(ell^2+1/4)],
    Sigma_rho=sqrt(3)rho kappa sqrt(J_rho B_rho),
    C_rho=exp(sqrt(3)rho k sqrt(J_rho)+Sigma_rho/2).

For each Fourier mode and for tau>Sigma_rho, respectively,

    ||S_ell h_ell||_rho <=sum_p |h_(p,ell)|(3rho)^p
       sum_(j>=0)(3M_ell rho^2/4)^j/[j!(p+1)_j],
    ||S h||_(rho,tau-Sigma_rho)<=C_rho||h||_(3rho,tau).  (6)

Here (p+1)_j=(p+1)...(p+j), with value1 at j=0. Both estimates are
uniform at finite cutoffs. On data with |ell|<=mu(p) in degree p>=n,
set beta0=sqrt(b), c_b=3beta0/2+1/2,

    chi=3rho^2 J_rho kappa^2 B_rho b/4,
    D_rho=3rho^2 J_rho[k^2+kappa^2 B_rho/2]/[4(n+1)]+2chi.

Then for every tau>=0,

    ||S h||_(rho,tau)<=exp(D_rho+c_b tau)
                  ||h||_(3rho exp(chi+beta0 tau),0).    (7)

Thus the estimate starts with one full pure axis and controls the
entire field, including the other pure axis, after fixed losses.

**2. The actual residuals transform with the state.**
The finite residuals in this assertion are defined by the complete
recurrence of fact9186596065d1c965, with its canonical inverse
I(z^u w^v)=z^(u+1)w^(v+1)/[4(u+1)(v+1)]. At nonresonant degrees
both wall values fix the two harmonic coefficients. At a degree p
in3N the first wall fixes the C_p coefficient, the A_p H_p coefficient
is retained as an amplitude, and the entire second-wall residual is
retained. In particular no PDE source is projected out.

Let U_(d,p) be the response to A_p=F and all other resonant amplitudes
zero under that recurrence, without imposing the retained resonant
residuals. It gives V_d=sum_(p<=d)U_(d,p)A_p. Normalize the residual
at degree p+3 by

    K_p=cos(p alpha)kappa zeta p/[8(p+1)(p+2)],

to write Eraw=(diag(T)-Braw)A. Right-divide each current older column
by T_p and replace its quotient times T_p A_p by the ENTIRE earlier
row, in decreasing order of p. This finite algorithm defines Bred
and a strictly lower triangular quotient matrix Qres, with

    Eraw=(I-Qres)Ered, Ered=(diag(T)-Bred)A.            (8)

No angular inverse or kernel deletion occurs in this operation. Every
forcing transforms by the same matrix I-Qres.

The pure-coordinate change(4) defines a finite lower triangular
matrix M by tilde A=M A, where tilde A_d=i(tilde h_d^+-tilde h_d^-)
at resonant degrees. It has diagonal I and

    M_(p+3,p)=0, M_(p+6,p)=a^2 p(p+7)I/2.

Transforming the ENTIRE residual gives

    tilde E=M Ered=(diag(T)-Bstar)tilde A,
    Bstar=([diag(T),M]+M Bred)M^(-1),
    Eraw=(I-Qres)M^(-1)tilde E.                         (9)

In the full cosine model, on inputs supported in |ell|<=mu(p),

    Bred_(p+6,p)=-6a^2 b kappa^2 p^3 I+O_op((p+1)^2),
    Bstar_(p+6,p)=Bred_(p+6,p)
                    +3a^2 kappa^2 b p(p+7)(2p+9)I.     (10)

The O_op notation means that for each fixed tau its Fourier l1
operator norm is bounded by C_tau(p+1)^2 after subtracting the
displayed cubic scalar, with C_tau independent of p. All five cosine
shifts0,+/-r,+/-2r are included. The entire cubic scalar cancels in
Bstar. Also Bstar_(p+3,p)=Bred_(p+3,p) has the same quadratic bound.
These are statements about those two strips, not all later gaps.

For completeness, the exact older-source identity retained inside
(8)--(10) is as follows. For q in3N, put A=A_q, B=A_(q+3). Let R,C
be respectively the degree q+3 and q+6 residuals of the SAME inherited
state with these two amplitudes zero. Set

    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)],
    f_q=lambda_q s_q,
    Scal_q=-a_q L+s_q-gamma_q g,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    Delta_q=T_(q+3)-T_q=6kappa^2 b(q+3).

Then

    T_q A=-R/K_q,
    T_(q+3)B=Hcal_q A-Scal_q R/K_q-C/K_(q+3).         (11)

For Btilde=B-Scal_q A the correlated remaining old load is

    Chat=C+beta_q R,
    beta_q=eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)],
    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K_(q+3).     (12)

Equivalently, with alpha_q=a_q/K_q and Bhat=B-alpha_q R,

    T_(q+3)Bhat=Hcal_q A-Cbar/K_(q+3),
    Cbar=C+(K_(q+3)/K_q)(s_q-gamma_q g-a_q lambda_(q+3))R.
                                                               (13)

The maps (B,R)<->(Bhat,R) in the sum norm have norm at most
1+5/(2zeta). In contrast, Scal_q on |ell| of order q can be of
order q. No bound for Btilde is substituted for reconstruction of B,
R or the full coefficients V_d. On the accepted bandwidth, for s>rho,

    sum_q rho^(q+3)||R_q||_tau
      <=[kappa^3 zeta(b+1/80)/8]
         rho^3/[e log(s/rho)] sum_q s^q||A_q||_tau.      (14)

This last estimate is conditional on the actual amplitudes; it is
not an input-to-state estimate and is not iterated at every row.

**3. The exact unaveraged second-wall equation.**
Define beta_wall=ups2 o xi2^(-1) at fixed theta,
Cwall h=h(theta,beta_wall(theta,xi)), and
Jwall h=[R((Acal+Bcal L)S h)](theta,xi,beta_wall(theta,xi)). Then

    (I-Cwall)h=Jwall h                                  (15)

is equivalent to the entire formal two-wall problem(1) by(2)--(5).
It keeps every angular derivative before evaluation. The original
wall trace Bwall h=(S h)(theta,xi2,ups2) is a bounded analytic map:
if tau'=tau-Sigma_rho>0, |a|rho^3<1/4 and

    s+|a2|s^4+|epsilon|exp(r tau')s^5<=rho-|a|rho^4,

then ||Bwall h||_(s,tau')<=C_rho||h||_(3rho,tau). Its kernel in
that input Banach space is closed. This forward bound is not a
bound for the canonical parametrization of that kernel.

Let omega=e^(-2i alpha) and Fwall=beta_wall o beta_wall o beta_wall.
The full return and its first nonzero term are

    (I-Cwall^3)h=(I+Cwall+Cwall^2)Jwall h,
    beta_wall=omega xi-2i eta D omega xi^4-2i g xi^5+O(xi^7),
    Fwall=xi-6i eta D xi^4+O(xi^7).                     (16)

The return equation is only a necessary consequence of(15); the two
other characters are not deleted. Since D<0, no invertible conformal
transverse germ preserving the real first wall can simultaneously
send this second wall to its straight tangent ray. General real
analytic changes of two transverse coordinates are not excluded.

**4. Exact character Schur reduction and its all-order obstruction.**
Let Eop=I-Cwall-Jwall, C0 h=h(theta,omega xi), A0=I-C0 and F=A0-Eop.
Let Pi_c keep degrees c modulo3, Pi_perp=Pi_1+Pi_2, and let Aperp^-1
divide a nonresonant degree d by 1-omega^d. Define formally

    N=Aperp^-1 Pi_perp F Pi_perp,
    Qchar=(I-N)^(-1)Aperp^-1 Pi_perp F Pi_0,
    Uchar=(I-N)^(-1)Aperp^-1 Pi_perp, Hchar=Pi_0+Qchar.

Each inverse is the coefficientwise finite Neumann sum because F
raises degree by at least2. No analytic boundedness of these inverses
is asserted. For EVERY complete formal forcing f,

    Eop h=f iff h=Hchar a0+Uchar f,
    ScrE a0=Pi_0 f+Pi_0 F Uchar f,
    a0=Pi_0 h, ScrE=Pi_0 Eop Hchar.                    (17)

Thus all three character equations and the transformed forcing are
preserved. On positive resonant powers put D_xi=xi partial_xi,
gind_p=i eta kappa zeta p/[4(p+1)(p+2)] and

    ScrT=-gind(D_xi)^(-1)xi^(-3)ScrE
        =L+kappa^2 b(D_xi+1)(D_xi+2)-Bscr.              (18)

Here Bscr is strictly lower triangular on degrees in3N and its entries
are defined to all orders by(2)--(5),(15),(17)--(18). The entry
Bscr_(p+3h,p) shifts angular frequency by at most hr.

For EVERY fixed integer h>=1 and fixed integer ell, its same-frequency
Fourier coefficient satisfies, as p tends to infinity through3N,

    [e^(i ell theta)]Bscr_(p+3h,p)e^(i ell theta)
       =-4(-2i eta D)^(h+1)p^(h+2)
                       /[i eta kappa zeta(h+1)!]
                           +O_(h,ell)(p^(h+1)).         (19)

The full potential, full g and all character-feedback terms remain in
the remainder. No uniformity in h is asserted or needed. Thus no
constants B,A give ||Bscr_(p+3h,p)F||_tau<=B A^h(p+1)^2||F||_tau
for every h,p on the degree bandwidth |ell|<=mu(p). In fact the
fixed test frequency can be either frequency of any existing origin,
so it belongs to that origin's reachable cone at all subsequent p.
This is an operator-norm obstruction, not a lower bound on a compatible
column. Right reduction can pass these terms to older actual equations
and must pass their forcing too.

Moreover ScrT itself cannot equal any fixed finite-order differential
operator sum_(u+v<=M)a_(u,v)(theta,xi)D_xi^u partial_theta^v with
coefficients analytic in xi at zero. Its fixed-frequency degree-gap
coefficients would be polynomials in p of degree at most M, contradicting
(19) for h+2>M. This does not exclude a further transformation.

**5. The remaining canonical criterion, including all kernels.**
For q in A_n and sigma in {+1,-1}, put d_j=q+3j,
Omega_j={sigma mu(q)+tr: t integer, |t|<=j}. On Omega_j for j>=1,

    kappa^2(mu(d_j)^2-ell^2)
       >=3kappa^2 delta sqrt(b)j(d_j+1).                (20)

Define K_(j,i)=T_(d_j)^(-1)Bscr_(d_j,d_i) only on those cones, for
0<=i<j. At the origin retain e_(q,sigma), whose only coefficient is
exp(i sigma mu(q)theta)/(2i). Then at every finite cutoff the exact
plus-axis column is Hchar(I-K)^(-1)e_(q,sigma). Neither the origin
nor any later true zero mode is divided. All later independent kernels
remain the other origin inputs in the full product.

The following uniform estimate is equivalent, up to fixed positive
radius/strip losses, to a uniform analytic estimate for BOTH original
pure columns, and hence for their full PDE reconstruction:

    sum_(d=q)^N s0^d
       ||[Hchar(I-K)^(-1)e_(q,sigma)]_d||_(tau')
                 <=C R^q exp(tau mu(q))                (21)

for fixed s0,R>0,tau>=tau'>=0,C<infinity, independently of q,sigma,N.
For all finite arrays of kernel inputs the corresponding weighted l1
operator norm equals the supremum of these weighted complete column
norms. The signed sums and all intermediate Fourier indices in(21)
are taken before the norm. Assertions(1)--(20) do NOT establish(21),
its failure, or convergence/divergence of a canonical column. They
establish the exact reduction, the forward estimates, and the specified
all-order obstruction to a raw-row proof of(21).

These are local statements under the precise analytic wall and strict
slope assumptions printed above. They produce no physical scattering
field, new seed, root, incident wave, obstacle pair, open-fluid relation,
or general N/X/CB/SC uniqueness result.

## proof

exec
/bin/bash -lc "sed -n '1,/"'^## proof/p'"' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
fact_id: edce6d1507222d53
problem_id: cb-uniqueness-20261010t153933z
author: max
predecessors: [8648267cb5989c98]
glossary_introduces: {}
external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
---

## statement
# Physical source rigidity of the complete translation–rotation radiation matrix

Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
complete compact embedded one-sided C-infinity boundary Gamma=boundary D
and connected own exterior G=R^3\closure(D). The normal nu points out of
D into G. Let U=p+s be the actual sound-soft solution of
(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
Solutions are understood in the locally H^1 sense up to the wall; the
proof supplies smoothness there. Write q=partial_nu U. No connectedness
of D or Gamma is required for the one-obstacle assertions below.

Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.

Define the two outgoing fields, their complete wall traces, normal
traces and centered far fields by
v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
g_D=partial_nu v_D, g_K=partial_nu v_K,
where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
For the surface divergence h_Gamma=div_Gamma nu put
j_d=Im(conjugate(q) d_T·grad_Gamma q),
j_K=Im(conjugate(q) X_T·grad_Gamma q),
W_K=integral_Gamma kappa |q|^2,
Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
These definitions divide by no wall density. Every integral over Gamma
below is over the complete original wall, including all critical zeros.

Set
E_D=gamma||A||_2^2, E_K=gamma||H||_2^2,
Z=gamma integral_S2 H conjugate(A),
Rmat=[[E_D,Z],[conjugate(Z),E_K]],
Fwd=beta k integral_S2 w|F_o|^2.

The following is one source/current rigidity proposition.

1. Complete source and Green convention.
For any outgoing Helmholtz solution v in G with smooth complete wall
trace f, normal trace g and centered far field F_{v,o},
integral_Gamma f conjugate(q)
  =conjugate(c)F_{v,o}(d)-i beta integral_S2 F_{v,o} conjugate(F_o).
With Phi_k(z)=exp(ik|z|)/(4pi|z|), the actual source equations are
s(x)=-integral_Gamma Phi_k(x-y)q(y)dS_y for x in G,
integral_Gamma Phi_k(x-y)q(y)dS_y=p(x) for x in D,
F_o(omega)=-integral_Gamma exp(-ik omega·(y-o))q(y)dS_y.
If U_tilde equals U in G and zero in D, then
(Delta+k^2)U_tilde=q delta_Gamma distributionally, where delta_Gamma is
surface area as a distribution.

For any two such outgoing fields with traces f_l,g_l and f_m,g_m and
centered far fields F_l,F_m,
integral_Gamma(conjugate(f_l)g_m-f_m conjugate(g_l))
  =i beta integral_S2 F_m conjugate(F_l).

2. Full source, force and current entries.
Writing z_K=conjugate(c)(K_S F_o)(d), one has
integral_Gamma P conjugate(q)=conjugate(z_K),
W_K=2 Re z_K-i beta integral_S2 (K_S F_o)conjugate(F_o).
If F_{o,m} is the angular Fourier component of F_o for rotations about
a, so K_S F_{o,m}=im F_{o,m}, this also reads
W_K=2 Re z_K+beta sum_{m in Z} m||F_{o,m}||_2^2.
The sum includes every positive, negative and zero channel.
In original-origin variables,
z_K=(K_S F)(d)-ik(a cross o)·d F(d),
exp(-ik omega·o)K_S F_o=K_S F-ik(a cross o)·omega F.
Moreover
Q_vector:=integral_Gamma nu|q|^2
 =-beta k integral_S2(d-omega)|F|^2,
Im F(d)=gamma||F||_2^2,
W_{K,o}-W_{K,0}=-(a cross o)·Q_vector.
Here W_{K,o} is W_K for the displayed center o and W_{K,0} for center 0.

The complete normal traces are
g_D=ikq-d_T·grad_Gamma q+h_Gamma delta q,
g_K=X_T·grad_Gamma q-h_Gamma kappa q-partial_nu P.
The radiation matrix entries are exactly
E_D=integral_Gamma delta(j_d-k|q|^2),
E_K=integral_Gamma kappa j_K-Im integral_Gamma(K^2p)conjugate(q),
Z=M_DK/2+iQ_b/4.
Equivalently
E_K=integral_Gamma kappa j_K-Im[conjugate(c)(K_S^2F_o)(d)].
For z=x-o the retained sources and their next commutator are
Kp=-ik(b·z)p,
K^2p=[ik{a(a·d)-d}·z-k^2(b·z)^2]p,
Dcal Kp=0,  Dcal K^2p=ik|b|^2p.
In particular cancellation of Kp in the mixed Green form does not delete
the K^2p term or imply cancellation of later rotational derivatives.

3. Strict forward loss and the physical equality classification.
Fwd>0, Q_d=-Fwd, E_D>0, and
E_D=k theta_D Fwd,
theta_D=(integral w^2|F_o|^2)/(2 integral w|F_o|^2) in (0,1).
In particular
Fwd-E_D/k
 =gamma k integral_S2[1-(d·omega)^2]|F_o|^2
 =-(1/k) integral_Gamma delta j_d>0.
The exact matrix inequality is
M_DK^2+Q_b^2/4 <= 4E_DE_K=4 theta_D k Fwd E_K.

Equality holds if and only if d is parallel to a and D is invariant
under every rotation about the line o+R a. In that exceptional case
H=0, E_K=Z=0 and E_D>0; in every other case Rmat is positive definite.
Equivalently, any equality H=zeta A with zeta in C forces zeta=0
and the stated exceptional geometry. More generally, if for some real
point o' and real m the actual scattered field satisfies
[a cross (x-o')]·grad s=im s throughout G, then d is parallel to a,
m=0, and D is invariant under rotations about o'+R a. All real signs
of m are included.

4. A full-wall original-source upper bound.
The complete outgoing Dirichlet-to-Neumann map Lambda_G is defined with
normal nu. The actual density, without inverting an interior layer map, is
q=partial_nu p-Lambda_G(p|Gamma).
It satisfies
E_K <= (k^3/(12pi)) (integral_Gamma |a cross(y-o)|^2 dS_y)
                         ||q||_{L^2(Gamma)}^2.
This bound is at fixed geometry and frequency; no smallness relative to
Fwd or a collar pressure is asserted.

5. Precise two-wall application and quantitative original-wall mismatch.
For this part only, take two original obstacles D_j, j=1,2, each as
above, and assume in addition that each material is path connected and
each complete boundary is connected. Let U_j=p+s_j have equal complete
complex FF4 far fields F. Let E be the unbounded component of G_1 intersect
G_2. Then U_1=U_2=:U on E. Only this common component is identified.

Retain all the following hypotheses of fact 8648267cb5989c98.
Fix R_c>0 and the same o and oriented orthonormal frame (e_x,e_y,a),
and put kappa_c=1/R_c, Theta=R/(2pi Z),
e_r(theta)=cos(theta)e_x+sin(theta)e_y,
e_theta(theta)=-sin(theta)e_x+cos(theta)e_y,
Phi(theta,X_c,Y_c)=o+(R_c-X_c)e_r(theta)+Y_c a.
The circle Phi(Theta,0,0) is in Gamma_1 intersect Gamma_2 intersect
boundary E. Let alpha in {pi/3,2pi/3}, eta=cos(3alpha),
zeta_alpha=sin(alpha), v_1=(1,0), v_2=(cos alpha,sin alpha),
and w_i the positive pi/2 rotation of v_i. For real a_1,a_2,
nonzero real epsilon and positive integer r, the exact original sheet
equations in a tube of the entire circle, with actual material sides, are
Gamma_1: (X_c,Y_c)=t v_1+a_1 t^4 w_1,
Gamma_2: (X_c,Y_c)=t v_2+[a_2 t^4+g(theta)t^5]w_2,
g(theta)=epsilon cos(r theta).
There are no additional unspecified wall terms.
Put D_geo=a_2-eta a_1<0, b_geo=-8D_geo/(kappa_c^3 zeta_alpha)>0,
mu(x)=sqrt(1/4+b_geo(x+1)(x+2)) for x>=0.
An existing n in {3,6,9,...} obeys mu(n) in {1,2,...};
there is delta_0^slope>0 such that mu'(x)>=r/3+delta_0^slope
for every x>=n. The actual common one-sided transverse Taylor jet of
(1-kappa_c X_c)^(1/2)U has zero coefficients in every degree below n.

For z_c=X_c+iY_c put mathfrak F(xi)=xi+i a_1 xi^4 and write its local
inverse as xi=rho exp(i phi). Define
lambda=|mathfrak F'(xi)| and H_c=R_c-Re mathfrak F(xi)>0.
The full Euclidean metric is
lambda^2(d rho^2+rho^2 d phi^2)+H_c^2 d theta^2.
The first wall is the real xi axis. For each selected branch of sign
tau in {+1,-1}, let phi=beta_tau(theta,rho) be the continuous unwrapped
polar angle of
xi_2(theta,t)=mathfrak F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]).
Define f_1(theta,t)=a_1 t^4, f_2(theta,t)=a_2 t^4+g(theta)t^5, and
varphi_i(theta,X_c,Y_c)=w_i·(X_c,Y_c)-f_i(theta,v_i·(X_c,Y_c)).
Let sigma=+1 if the actual own-fluid side of wall 2 is varphi_2<0,
and sigma=-1 if that side is varphi_2>0. The actual fluid sides of BOTH
walls select an adjacent angular interval I(theta,rho) between a
constant first-wall ray and the second-wall branch beta_tau.
For every sufficiently small rho>0 the corresponding full-circle
sector must lie in E, with no other original wall in that collar.
The assertion applies to either sigma, either tau, and each adjacent
sector when it satisfies these actual-side conditions.

Let Omega_s be this sector with 0<rho<s and theta in Theta,
Sigma_s its cap rho=s, and Gamma_i^s its side wall-i portion.
Let n_i=-nu_i be its outward wall normals. Put
N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                           +(beta_theta/H_c)^2]^(1/2),
S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H_c^2]^(1/2),
V=-sigma rho partial_rho, and a_sigma=1 for sigma=+1, 4 for sigma=-1.
Thus dS_2=lambda H_c S_tau d rho d theta,
kappa_2=X·nu_2=sigma tau beta_theta/N_tau.
Define the stress tensor and the accepted collar quantities
T(U)=2Re(grad U tensor grad conjugate(U))-(|grad U|^2-k^2|U|^2)Id,
P_s=integral_Gamma2^s(-V·n_2)|partial_n2 U|^2 dS,
C(s)=integral_Sigma_s[T(U)V+a_sigma Re(conjugate(U)grad U)]·e_rho dS,
T_K(s)=integral_Sigma_s[T(U)X]·e_rho dS,
M=sup_{theta,0<rho<=s_*}|beta_theta|/(rho^2|beta_rho|),
where s_*>0 is decreased as allowed by fact 8648267cb5989c98.
That fact gives finite M, C(s)>=P_s+(1/2)integral_Omega_s|grad U|^2>0
and |T_K(s)|<=MsP_s.

Let n_*>=n be the actual least nonzero transverse order of U furnished
by that fact. It is a positive multiple of 3, and its actual leading
coefficient A_0(theta), not identically zero, is defined by
U(theta,rho,phi)=rho^{n_*}A_0(theta)sin(n_*phi)+O(rho^{n_*+1}).
Put beta_0=alpha+(1-tau)pi/2,
Q(theta)=-sigma tau n_* cos(n_* beta_0) A_0(theta),
delta_{00}(theta)=-sigma[sin(alpha)d·e_r(theta)+cos(alpha)a·d].
Then q_2=rho^{n_*-1}Q+O(rho^{n_*}), dS_2=R_c(1+O(rho))d rho d theta.
Define from the original derivative wall traces on Gamma_2
B_s=inf_{zeta in C} integral_Gamma2^s |f_{K,2}-zeta f_{D,2}|^2 dS.
For all sufficiently small positive s, with threshold depending on this
fixed actual field and geometry, the following bounds hold:
if b=a cross d is nonzero,
B_s >= [pi k^2 R_c^3/2] [(n_*-1)^2/n_*^2] |b|^2 s>0;
if b=0, put C_K(theta)=sigma tau g'(theta)Q(theta), a nonzero function,
and use ||C_K||_2^2=integral_Theta|C_K(theta)|^2d theta; then
B_s >= [25 R_c||C_K||_2^2/
             {2(2n_*+9)(2n_*+4)^2}] s^{2n_*+9}>0.
These are infima over all complex constants, including constants that
depend on s and become unbounded as s decreases. No division by q_j,
Q or delta_{00} is used. In the nonaxial case f_{K,2} cannot equal a
smooth scalar function times q_2 on a neighborhood of the full circle:
q_2=0 there but f_{K,2}=-Kp is nonzero at some circle points.

Under these full collar hypotheses the common Rmat is positive definite,
so the matrix inequality in part 3 is strict. For a hypothetical equal
pair, W_K, E_D, E_K, Z and Q_e computed on either complete own wall have
the common far-field values in parts 1–3.

6. Complete-wall consumer and the remaining conditional estimate.
Still under all hypotheses of part 5, take a sphere S_R centered at o
enclosing both obstacles, with common traces u=U|S_R and t=partial_R U.
Let Lambda_out be its outgoing exterior Dirichlet-to-Neumann map, with
radial normal, and Lambda_out^* its area adjoint; put
b_p=(partial_R-Lambda_out)(p|S_R). Then t=Lambda_out u+b_p and the full
accepted rotational source pairing is
I_K=integral_S_R[conjugate(u)partial_R(KU)-(Ku)conjugate(t)]dS
   =integral_S_R conjugate(u)(Lambda_out-Lambda_out^*)Ku dS
                     -2Re integral_S_R(Ku)conjugate(b_p)dS
   =-W_K.
Put
W_{K,rest}=integral_{Gamma_2\Gamma_2^s}(X·nu_2)|q_2|^2.
Then W_K=T_K(s)+W_{K,rest} and, with J evaluated on Gamma_2,
|k W_{K,rest}-J|
 <= kMsP_s+sqrt(4 theta_D k Fwd E_K-Q_b^2/4).
The radicand is nonnegative. All its current and source terms are the
complete quantities from parts 2 and 4.

Choose any real smooth multiplier pair (V_tilde,a_tilde) agreeing with
(V,a_sigma) in a neighborhood of the closed collar, and with (d,0)
outside a ball. Define on each G_j
J_tilde(U_j)=T(U_j)V_tilde+a_tilde Re(conjugate(U_j)grad U_j)
                      -(1/2)|U_j|^2 grad a_tilde,
B(U_j)=[2 sym(DV_tilde)-(div V_tilde)Id+a_tilde Id]
                    :Re(grad U_j tensor grad conjugate(U_j))
      +[k^2(div V_tilde-a_tilde)-(1/2)Delta a_tilde]|U_j|^2,
L_j(s)=integral_{(G_j intersect B_R(o))\closure(Omega_s)} B(U_j)dx
             +integral_Gamma_j(V_tilde·nu_j)|q_j|^2dS-P_s,
where B_R(o)={x:|x-o|<R} and R is large enough to contain the deformation region and obstacles.
Here sym(DV)=(DV+DV^T)/2 and A:B=sum_{i,l} A_il B_il.
Then B(U_j)=div J_tilde(U_j), L_j is independent of R and of changes
to the intermediate multiplier extension, and
C(s)+L_j(s)=-Fwd, L_1(s)=L_2(s),
L_j(s)+C(s)+E_D/k=(1/k)integral_Gamma_j delta_j j_{d,j}<0.
Consequently an independently proved two-wall estimate
L_j(s)>=-C(s)-E_D/k for even one such j,s would contradict the original
source equations. This lower estimate, equivalently
integral_Gamma_j delta_j j_{d,j}>=0, is not a conclusion here.

Finally, for arbitrary coefficient columns c_1,c_2 in C^2, the radiation
norm of the difference of the two derivative combinations is exactly
gamma||(c_{D,1}-c_{D,2})A+(c_{K,1}-c_{K,2})H||_2^2
 =(c_1,c_2)^* [[Rmat,-Rmat],[-Rmat,Rmat]] (c_1,c_2).
Since Rmat>0 in part 5, the kernel of this joint form is precisely
{c_1=c_2}, a two-dimensional complex subspace. Thus individual strict
positivity retains the actual diagonal matching derivatives. The
positive wall mismatches above are not asserted to provide a numerical
lower bound for E_K-|Z|^2/E_D without an independent comparison estimate.

All fields in every own-exterior integral remain their original U_j.
No equality on bounded common-fluid components, removal of resonant
kernels, added illumination, or reduction of general crossing geometry
to this collar is made. This proposition does not exclude an original
matching pair and does not establish general N/X/CB/SC uniqueness.

## proof

codex
The four cited fact statements are available, and their hypotheses match the stated local setting. I’m now checking the filled-domain construction and Hunter’s spectral and boundary-regularity results.
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: John K Hunter Notes Partial Differential Equations June 18 2014 Theorem 3.45 compact embedding W0 bounded open ...
web search: 
web search: 'Theorem 3.45'
exec
/bin/bash -lc "sed -n '160,230p' ../fact_graph/facts/652aba28e912217b.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:

    Bred_(p+6,p)=-6a^2 b kappa^2 p^3 I+O_op((p+1)^2),
    Bstar_(p+6,p)=Bred_(p+6,p)
                    +3a^2 kappa^2 b p(p+7)(2p+9)I.     (10)

The O_op notation means that for each fixed tau its Fourier l1
operator norm is bounded by C_tau(p+1)^2 after subtracting the
displayed cubic scalar, with C_tau independent of p. All five cosine
shifts0,+/-r,+/-2r are included. The entire cubic scalar cancels in
Bstar. Also Bstar_(p+3,p)=Bred_(p+3,p) has the same quadratic bound.
These are statements about those two strips, not all later gaps.

For completeness, the exact older-source identity retained inside
(8)--(10) is as follows. For q in3N, put A=A_q, B=A_(q+3). Let R,C
be respectively the degree q+3 and q+6 residuals of the SAME inherited
state with these two amplitudes zero. Set

    a_q=3kappa q(q+7)/[16(q+1)(q+2)(q+3)],
    c_q=2q(q+4)/[kappa eta zeta(q+3)], gamma_q=4c_q/(q+1),
    s_q=3a q(5q^2+30q+37)/[eta zeta(q+3)(q+1)(q+2)]
       -kappa q{3k^2+kappa^2[(b-1)q^2+(18b-6)q+29b+7]}
                                         /[8(q+3)(q+1)(q+2)],
    f_q=lambda_q s_q,
    Scal_q=-a_q L+s_q-gamma_q g,
    Hcal_q=f_q+c_q[L,g]-gamma_q(k^2+lambda_q)g,
    Delta_q=T_(q+3)-T_q=6kappa^2 b(q+3).

Then

    T_q A=-R/K_q,
    T_(q+3)B=Hcal_q A-Scal_q R/K_q-C/K_(q+3).         (11)

For Btilde=B-Scal_q A the correlated remaining old load is

    Chat=C+beta_q R,
    beta_q=eta 9kappa^3 b(q+3)(q+7)/[8(q+4)(q+5)],
    T_(q+3)Btilde=
      [f_q-Delta_q s_q+a_q Delta_q lambda_q]A
      +(c_q+gamma_q)[L,g]A
      +gamma_q(Delta_q-k^2-lambda_q)gA-Chat/K_(q+3).     (12)

Equivalently, with alpha_q=a_q/K_q and Bhat=B-alpha_q R,

    T_(q+3)Bhat=Hcal_q A-Cbar/K_(q+3),
    Cbar=C+(K_(q+3)/K_q)(s_q-gamma_q g-a_q lambda_(q+3))R.
                                                               (13)

The maps (B,R)<->(Bhat,R) in the sum norm have norm at most
1+5/(2zeta). In contrast, Scal_q on |ell| of order q can be of
order q. No bound for Btilde is substituted for reconstruction of B,
R or the full coefficients V_d. On the accepted bandwidth, for s>rho,

    sum_q rho^(q+3)||R_q||_tau
      <=[kappa^3 zeta(b+1/80)/8]
         rho^3/[e log(s/rho)] sum_q s^q||A_q||_tau.      (14)

This last estimate is conditional on the actual amplitudes; it is
not an input-to-state estimate and is not iterated at every row.

**3. The exact unaveraged second-wall equation.**
Define beta_wall=ups2 o xi2^(-1) at fixed theta,
Cwall h=h(theta,beta_wall(theta,xi)), and
Jwall h=[R((Acal+Bcal L)S h)](theta,xi,beta_wall(theta,xi)). Then

    (I-Cwall)h=Jwall h                                  (15)

is equivalent to the entire formal two-wall problem(1) by(2)--(5).
It keeps every angular derivative before evaluation. The original
wall trace Bwall h=(S h)(theta,xi2,ups2) is a bounded analytic map:
if tau'=tau-Sigma_rho>0, |a|rho^3<1/4 and


web search: 
web search: 
exec
/bin/bash -lc "rg -n -A 38 -B 8 'beta_tau=|beta_rho=|beta_rho|O\\(rho\\"'^6'"\\)' ../fact_graph/facts/8648267cb5989c98.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
98-
99-There exists s_*>0, depending on this fixed geometry and the positive
100-actual analytic domain furnished by fact 24e75b775030b033, for which
101-all the following assertions hold for every 0<s<=s_*.
102-
103-1. Exact wall weights, full strain, and cap coercivity.
104-
105-Write beta=beta_tau and set
106:    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
107-                                        +(beta_theta/H)^2]^(1/2),
108:    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).
109-On the second wall,
110:    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
111-                         +(1/(lambda rho))e_phi
112-                         -(beta_theta/H)e_theta],
113:    V.n_1=0, V.n_2=tau rho beta_rho/N_tau<0,
114-    dS_2=lambda H S_tau d rho d theta,
115-    |partial_n2 U|^2=N_tau^2|U_phi|^2.
116-One may choose s_* so that -V.n_2>=(3|D|/8)rho^4. Define the exact
117-nonnegative pressure
118-    P_s=integral_Gamma2^s (-V.n_2)|partial_n2 U|^2 dS
119-       =integral_Theta integral_0^s
120:          [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2 d rho d theta.
121-In particular, no angular part of the physical normal derivative is
122-deleted.
123-
124-For G(xi)=F'(xi)xi, c=Re(1+xi F''(xi)/F'(xi)), and B_0=Re G(xi)/H,
125-the strain eigenvalues of V are -sigma c,-sigma c,sigma B_0. The exact
126-bulk B=div J equals
127-    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
128-       +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
129-       +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.                 (1)
130-Here U_X,U_Y are derivatives in the original circle chart. With
131-geometric extrema over the chosen closed collar, choose L so that
132-length I(theta,rho)<=L<pi and put
133-    C_P=(H_max/H_min)lambda_max^2(L/pi)^2,
134-    C_cap=(H_max/H_min)(L/pi)^2.
135-The collar can be chosen to satisfy
136-    3/4<=c<=5/4, |B_0|<=1/4, k^2 C_P s_*^2<=1/15,
137-    H in [R_c/2,3R_c/2], lambda in [1/2,2], S_tau<=2,
138-    L<=5pi/6.
139-Then integral_Omega_s B >= E_s/2. These are bounds in the full
140-three-dimensional metric.
141-
142-The complete outward cap current is
143-    C(s)=integral_Sigma_s [
144-           -sigma lambda s (|q_s|^2-|grad_C U|^2+k^2|U|^2)
145-                         +a_sigma Re(conjugate(U)q_s)]dS.     (3)
146-It satisfies the exact identity and positive estimate
147-    C(s)=P_s+integral_Omega_s B >= P_s+E_s/2>0.                (5)
148-The cap and both side walls are the complete limiting boundary; no
149-angular caps are omitted. More precisely, for sigma=+1,
150-    P_s+E_s/2+(1/2)integral_Sigma_s lambda s |q_s|^2
151-       <=(1+C_cap/2)integral_Sigma_s lambda s |grad_C U|^2,    (6)
152-and, for sigma=-1,
153-    P_s+E_s/2+integral_Sigma_s lambda s |grad_C U|^2
154-       <=integral_Sigma_s [
155-             2 lambda s |q_s|^2
156-                  +(k^2 lambda s+4/(lambda s))|U|^2].        (7)
157-
158-2. Correlated genuine rotational flux.
159-
160-The finite geometric constant
161:    M=sup_(theta,0<rho<=s_*) |beta_theta|/(rho^2|beta_rho|)
162-has the continuous limiting ratio |g'(theta)|/(3|D|) at rho=0.
163-The exact second-wall weight obeys
164-    K_vec.n_1=0,
165-    K_vec.n_2=-sigma tau beta_theta/N_tau,
166-    |K_vec.n_2|<=M rho (-V.n_2).                              (K1)
167-For the SAME actual field define
168-    T_K(s)=integral_Sigma_s (T(U)K_vec).n dS
169-          =2 Re integral_Sigma_s q_s conjugate(KU)dS.
170-Then
171-    T_K(s)=-integral_Gamma2^s (K_vec.n_2)|partial_n2 U|^2 dS,
172-    |T_K(s)|<=M s P_s.                                     (K2)
173-For every real eta_0 satisfying |eta_0|M s<=1/2, replacing V by
174-V+eta_0 K_vec and keeping the same a_sigma leaves the bulk (1)
175-unchanged and gives
176-    C(s)+eta_0 T_K(s)>=P_s/2+E_s/2.                         (K3)
177-This is a relation among correlated traces of one field.
178-
179-3. Complete original-source and original-wall identities.
180-
181-Fix any smooth real extension V_ext of the local V to physical space
182-which agrees with -(x-o) outside a ball containing both obstacles;
183-keep a=a_sigma constant. Such extensions exist. For any large
184-R_ext with that agreement near S_R={x:|x-o|=R_ext}, write
185-u=U|S_R, t=partial_R U|S_R. Let Lambda_out be the outgoing exterior
186-Helmholtz Dirichlet-to-Neumann map on this sphere and let
187-b_p=(partial_R-Lambda_out)p|S_R. Then
188-    t=Lambda_out u+b_p.
189-Define B_j=div[T(U_j)V_ext+a Re(conjugate(U_j)grad U_j)] on G_j,
190-W_j=integral_Gamma_j(V_ext.nu_j)|q_j|^2 dS, and
191-    Q_R=integral_S_R [
192-       R_ext(|grad_S u|^2-|t|^2-k^2|u|^2)+a Re(conjugate(u)t)]dS.
193-All original walls and their own fields satisfy
194-    Q_R-W_j=integral_(G_j intersect B_Rext(o)) B_j dx.
195-With Lambda=Lambda_out, the entire source functional is
196-    Q_R=R_ext integral_S_R(|grad_S u|^2-|Lambda u|^2-k^2|u|^2)
197-         +a Re integral_S_R conjugate(u)Lambda u
198-         -2R_ext Re integral_S_R (Lambda u)conjugate(b_p)
199-         -R_ext integral_S_R |b_p|^2
--
339-rho=u+O(u^7), with a strictly positive derivative for small u. Therefore
340-one can solve uniquely for u(theta,rho). All remainders and their needed
341-derivatives are uniform around the compact theta circle.
342-
343-For t of sign tau in {+1,-1}, write its polar graph as
344-phi=beta_tau(theta,rho), using a continuous unwrapped angle. Local
345-inversion gives, with smooth uniform remainders,
346-
347:    beta_tau=alpha+(1-tau)pi/2+tau D rho^3+g(theta)rho^4+O(rho^6),
348:    partial_rho beta_tau=3 tau D rho^2+4g(theta)rho^3+O(rho^5).
349-
350-Hence tau partial_rho beta_tau <= (3D/2)rho^2 for a sufficiently small
351-positive collar. The full beta_tau, not this expansion, is used below.
352-
353-The actual two own-fluid sides select one adjacent angular interval
354-I(theta,rho) between a ray of the first wall and one branch of the second.
355-It has length at most L<pi after shrinking. Require the full theta-circle
356-sector to lie in E. Put Omega_s={0<rho<s, phi in I(theta,rho), theta in Theta},
357-and first integrate over Omega_(delta,s) with delta>0. The first and
358-second original wall pieces, and BOTH caps rho=delta,s, form its complete
359-boundary. No other original wall occurs there.
360-
361-This choice covers all four possible adjacent sectors. The branch sign
362-tau and the actual side sign sigma are not freely reassigned physical
363-data: the given original fluid sides determine them. Each first-wall ray
364-is constant (0, pi or 2pi in an unwrapped angle), while beta_tau is the
365-adjacent second-wall endpoint. Its outward angular sign is sigma tau.
366-The local estimates below actually require only this geometry, the
367-Helmholtz equation, both zero wall traces, and a vanishing inner-cap limit.
368-The accepted actual entrance supplies these for the one physical field
369-under its full printed assumptions. No assertion that every smooth X
370-pair has this chart is made.
371-
372-## 2. Actual normals and the selected multiplier
373-
374-In the original orthonormal frame E_X=-e_r, E_Y=a_axis, E_theta=e_theta,
375-set f_i(theta,t)=a_i t^4+1_(i=2)g(theta)t^5 and
376-varphi_i=w_i.(X,Y)-f_i(theta,v_i.(X,Y)). On wall i,
377-
378-    grad varphi_i=w_i-(partial_t f_i)v_i
379-                     -(partial_theta f_i/H)E_theta.
380-
381-The outward integration normal is the appropriate actual sign of this
382-vector divided by its full length. This includes the angular tilt of
383-wall 2. Set sigma=+1 when its fluid side is varphi_2<0 and sigma=-1 when
384-the side is varphi_2>0. In the conformal polar orthonormal frame,
385-
386:    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
387-                                      +(beta_theta/H)^2]^(1/2),
388:    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
389-                          +(1/(lambda rho))e_phi
390-                          -(beta_theta/H)e_theta].
391-
392-Choose V=-sigma rho partial_rho and constant a_sigma=1 if sigma=+1,
393-a_sigma=4 if sigma=-1. The first-wall weight is EXACTLY V.n_1=0.
394-The second-wall weight is
395-
396:    V.n_2=tau rho beta_rho/N_tau
397:          =tau lambda rho^2 beta_rho/S_tau<0,
398:    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).
399-
400-Thus -V.n_2 >= [3|D|lambda_min/(2 S_max)]rho^4. With
401-dS_2=lambda H S_tau d rho d theta, the exact pressure is
402-
403-    P_s=integral_wall2 (-V.n_2)|partial_n2 U|^2 dS_2
404:       =integral [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2
405-                                                        d rho d theta.
406-
407-No component of the normal derivative is deleted.
408-In particular, differentiating the actual zero trace on wall 2 gives
409:U_rho=-beta_rho U_phi and U_theta=-beta_theta U_phi there, whence
410-
411-    |partial_n2 U|^2=N_tau^2 |U_phi|^2.
412-
413-The beta_theta contribution in this expression is retained. Replacing it
414-by a meridian normal derivative would change the pressure in the estimate.
415-
416-## 3. Exact bulk and its coercivity
417-
418-For the real stress tensor T=2 Re(grad U tensor grad conjugate(U))
419--(|grad U|^2-k^2|U|^2)I and current
420-
421-    J=T V+a_sigma Re(conjugate(U)grad U),
422-
423-differentiate using (Delta+k^2)U=0. The divergence is
424-
425-    B=[2 sym(DV)-(div V)I+a_sigma I]:Re(grad U tensor grad conjugate(U))
426-      +k^2(div V-a_sigma)|U|^2.
427-
428-Set G(xi)=F'(xi)xi, c=Re(1+xi F''(xi)/F'(xi)), B_0=Re G(xi)/H. The full Euclidean
429-strain of V has meridian eigenvalues -sigma c and angular eigenvalue
430-sigma B_0; it has no symmetric mixed entries. Consequently
431-
432-    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
433-      +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
434-      +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.             (1)
435-
436-This is exact in the physical circular metric. Choose the collar so that
437-3/4<=c<=5/4 and |B_0|<=1/4. For BOTH actual side choices,
438-
439-    B >= (3/4)|grad U|^2-(15/4)k^2|U|^2.
440-
441-Here is a direct strain check. In the physical complex meridian z, the
442-vector V has complex component -sigma G(F^{-1}(z)). Its complex derivative
443-is -sigma(1+xi F''/F'), whose real symmetric differential is -sigma c I_2.
444-In the angular direction, E_theta(V)=-(V_X/H)E_theta because
445-E_theta(E_X)=-E_theta/H. Since V_X=-sigma Re G, its angular strain is
446-sigma B_0. There are no symmetric meridian/angular cross entries. This
447-computes the full three-dimensional strain; it is not a two-dimensional
--
482-
483-Shrinking once more so k^2 C_P s^2<=1/15 gives
484-
485-    integral_Omega_s B >= (1/2)integral_Omega_s |grad U|^2.       (2)
486-
487-All conditions can be imposed uniformly for 0<s<=s_* after fixing one
488-small s_*. For an explicit sufficient geometric package, also impose
489-H in [R_c/2,3R_c/2], lambda in [1/2,2], L<=5pi/6, S_tau<=2, and
490:k s_*<=1/(5 sqrt(5)), in addition to the c, B_0 and beta_rho conditions.
491-These are possible because their limits at rho=0 are regular and the
492-limiting opening is at most 2pi/3. Then C_P<=25/3, the mass-absorption
493-condition holds, and -V.n_2>=(3|D|/8)rho^4. The exact coefficient versions
494-are retained in (5)-(7).
495-
496-All constants are geometric constants of this one fixed small domain;
497-there is no claim about arbitrary formal seeds or an inverse continuation.
498-
499-## 4. Complete cap and the actual-field estimate
500-
501-On Sigma_s={rho=s}, let n=e_rho, q_s=partial_n U and grad_C U be the full
502-two-dimensional cap gradient, with both phi and theta components. Since
503-V=-sigma lambda s n, its COMPLETE outward cap flux is
504-
505-    C(s)=integral_Sigma_s [-sigma lambda s
506-                     (|q_s|^2-|grad_C U|^2+k^2|U|^2)
507-                       +a_sigma Re(conjugate(U)q_s)]dS.       (3)
508-
509-The inner cap contributes -C(delta). The first wall contributes zero,
510-and the second contributes -P_(delta,s). Thus
511-
512-    C(s)-C(delta)-P_(delta,s)=integral_Omega_(delta,s) B.        (4)
513-
514-The accepted actual analytic entrance gives U=O(rho^n), grad U=O(rho^(n-1))
515-uniformly around the circle. Therefore C(delta)=O(delta^(2n))->0; this is
516-an actual-field limit, not arbitrary Cauchy propagation. Equations (2)-(4)
517-give the first desired restriction
518-
519-    C(s) >= P_s+(1/2)integral_Omega_s |grad U|^2.              (5)
520-
521-In particular C(s)>0 for the nonzero actual germ, since its gradient
522-energy is positive. The second-wall pressure has
523-the explicit positive rho^4 weight above. Every original wall and cap
524-term is accounted for.
525-
526-For sigma=+1, Young's inequality in (3), then the cap Dirichlet Poincare
527-inequality, improve (5) to
528-
--
559-## 5. Controlled rotation addition: a correlated torque-pressure bound
560-
561-Let K=(a_axis cross (x-o)).grad=partial_theta be the genuine Euclidean
562-rotation, and write its vector as K_vec=H E_theta. The first original
563-wall has K_vec.n_1=0. On the second ORIGINAL wall, the full normal above
564-gives EXACTLY
565-
566-    K_vec.n_2=-sigma tau beta_theta/N_tau,
567:    |K_vec.n_2|/(-V.n_2)=|beta_theta|/(rho |beta_rho|).
568-
569-All theta dependence of beta comes from the exact g(theta), so its
570:expansion gives beta_theta=g'(theta)rho^4+O(rho^6), with a uniform
571-derivative remainder. Define the finite, purely geometric constant
572-
573-    M=sup_{theta,0<rho<=s_*}
574:                      |beta_theta|/(rho^2 |beta_rho|).
575-
576-The ratio extends continuously to rho=0 with limiting value
577-|g'(theta)|/(3|D|). Thus
578-
579-    |K_vec.n_2| <= M rho (-V.n_2).                            (K1)
580-
581-The actual cap rotational stress flux is
582-
583-    T_K(s)=integral_Sigma_s (T K_vec).n
584-          =2 Re integral_Sigma_s q_s conjugate(KU).
585-
586-Since K is Killing, div(T K_vec)=0. Its inner-cap flux is O(delta^(2n))
587-by the SAME actual entrance. Its first-wall flux vanishes and its entire
588-second-wall flux is (K_vec.n_2)|partial_n2 U|^2. Integration therefore gives
589-
590-    T_K(s)=-integral_wall2 (K_vec.n_2)|partial_n2 U|^2,
591-    |T_K(s)|<=M s P_s.                                     (K2)
592-
593-This is not a separate freely realizable angular trace. It is a signed
594-mixed cap pairing of the same U controlled by its own second-wall
595-pressure. In particular (10) below implies T_K(s)=O(s^(2q+4)), improving
596-the direct entrance bound O(s^(2q)). The constant here can depend on
597-the fixed actual field, as in (10).
598-
599-Write E_s=integral_Omega_s |grad U|^2. Equivalently, for any real eta_0
600-with |eta_0|M s<=1/2, the real multiplier
601-V+eta_0 K_vec and the SAME constant a_sigma have exactly the same bulk B,
602-zero first-wall weight, and second-wall weight at most (V.n_2)/2<0.
603-They give the controlled family
604-
605-    C(s)+eta_0 T_K(s) >= (1/2)P_s+(1/2)E_s.                 (K3)
606-
607-No arbitrary field sums or angular-hull lower bound enter this argument.
608-This family is an internal consequence of the one exact
609-geometry/pressure estimate.
610-
611-## 6. Source consumers and their first missing steps
612-

web search: 
web search: 
exec
/bin/bash -lc "rg -n -A 40 -B 4 '## 1\\.|regularity|interior analyt|continuation|own-exterior uniqueness' ../fact_graph/facts/edce6d1507222d53.md" in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
3-problem_id: cb-uniqueness-20261010t153933z
4-author: max
5-predecessors: [8648267cb5989c98]
6-glossary_introduces: {}
7:external_refs: [{"key": "CWGLS2012", "authors": ["Simon N. Chandler-Wilde", "Ivan G. Graham", "Stephen Langdon", "Euan A. Spence"], "title": "Numerical-asymptotic boundary integral methods in high-frequency acoustic scattering", "year": 2012, "doi": "10.1017/S0962492912000037", "cited_for": "Theorem 2.10 (p.106) with existence proof Theorem 2.27 and Corollary 2.28(i) (pp.126–127); Lemmas 2.5–2.6 (p.105), and Green Theorems 2.20–2.21 (pp.116–117). Complete connected own-exterior, smooth-wall specializations. Rellich zero-far-field step is additionally proved directly.", "grounding": "Native search_arxiv_theorems query returned elastic analogues, which were not used. Exact pre-existing repository source read at the cited locations; DOI is the source identifier, no arXiv identifier asserted.", "url": "https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf"}, {"key": "Hunter2014", "authors": ["John K. Hunter"], "title": "Notes on Partial Differential Equations", "year": 2014, "cited_for": "Theorems 4.30–4.31 and boundary-flattening/tangential-difference-quotient proof, printed pp.114–116, for zero-trace localized smooth-boundary regularity. Real and imaginary parts treated separately; the entire spectrum is retained.", "grounding": "Exact original author PDF reopened and relevant proof read; no arXiv identifier asserted. Interior analyticity is derived directly from local Green representation.", "url": "https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf", "version": "Revision 18 June 2014"}]
8----
9-
10-## statement
11-# Physical source rigidity of the complete translation–rotation radiation matrix
12-
13-Fix k>0 and d in the unit sphere S^2, and keep the coefficient-one plane
14-p(x)=exp(ik d·x). Let D be a nonempty bounded open subset of R^3 with
15-complete compact embedded one-sided C-infinity boundary Gamma=boundary D
16-and connected own exterior G=R^3\closure(D). The normal nu points out of
17-D into G. Let U=p+s be the actual sound-soft solution of
18-(Delta+k^2)U=0 in G, U=0 on all Gamma, with s outgoing:
19-partial_R s-ik s=o(R^-1) uniformly in direction as R tends to infinity.
20-Solutions are understood in the locally H^1 sense up to the wall; the
21-proof supplies smoothness there. Write q=partial_nu U. No connectedness
22-of D or Gamma is required for the one-obstacle assertions below.
23-
24-Fix a unit vector a and a real point o. Put X(x)=a cross (x-o),
25-K=X·grad, Dcal=ik-d·grad, b=a cross d, P=Kp, c=exp(ik d·o),
26-w(omega)=1-d·omega, K_S=(a cross omega)·grad_S2,
27-gamma=k/(16 pi^2), and beta=2 gamma. Use the full complex FF4 convention
28-s(R omega)=exp(ikR)F(omega)/(4pi R)+O(R^-2) and its centered version
29-s(o+R omega)=exp(ikR)F_o(omega)/(4pi R)+O(R^-2), where
30-F_o(omega)=exp(ik omega·o)F(omega). All sphere norms use ordinary area.
31-
32-Define the two outgoing fields, their complete wall traces, normal
33-traces and centered far fields by
34-v_D=Dcal U=Dcal s,   f_D=-delta q,             A=ik wF_o,
35-v_K=KU-Kp=Ks,       f_K=kappa q-P,             H=K_S F_o,
36-g_D=partial_nu v_D, g_K=partial_nu v_K,
37-where delta=d·nu, kappa=X·nu, d_T=d-delta nu and X_T=X-kappa nu.
38-For the surface divergence h_Gamma=div_Gamma nu put
39-j_d=Im(conjugate(q) d_T·grad_Gamma q),
40-j_K=Im(conjugate(q) X_T·grad_Gamma q),
41-W_K=integral_Gamma kappa |q|^2,
42-Q_e=integral_Gamma (e·nu)|q|^2 for any real constant vector e,
43-J=integral_Gamma(delta j_K+kappa j_d), M_DK=kW_K-J.
44-These definitions divide by no wall density. Every integral over Gamma
45-below is over the complete original wall, including all critical zeros.
46-
47-Set
--
328-
329-**Hunter2014:** John K. Hunter, *Notes on Partial Differential Equations*,
330-revision 18 June 2014, original author PDF
331-https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf.
332:Theorems 4.30–4.31, printed pp.115–116, state this boundary regularity:
333-if O is bounded with C^{j+2} boundary, the real symmetric leading
334-matrix a is C^{j+1} and uniformly positive, F is in H^j(O), and
335-z in H_0^1(O) solves -div(a grad z)=F, then z is in H^{j+2}(O),
336-with norm bounded by C(||F||_{H^j}+||z||_{L^2}), for integers j>=0.
337-The flattening and tangential-difference-quotient proof, pp.114–116,
338-recovers the final normal derivative from positivity of a_nn.
339-
340:Here is the application, so no regularity at a wall is silently assumed.
341-Take a smooth cutoff equal to one near every original wall and zero near
342-an enclosing sphere. Its product with U has zero Dirichlet trace on the
343-complete bounded truncation. Its negative Laplacian is k^2 times that
344-product plus cutoff commutators supported strictly inside fluid, where
345-interior smoothness holds. Hunter's estimates with a=Id bootstrap this
346-function through every Sobolev order. Smooth outgoing data for a general
347-v are handled by subtracting their smooth normal collar extension before
348-the same cutoff. The Fourier Cauchy–Schwarz inequality
349-int |xi|^{2l}(1+|xi|^2)^{-t}d xi<infinity for t>l+3/2 proves
350-the needed local C^l embeddings; boundary charts give the same conclusion
351-up to the wall. Thus all complete traces and tangential derivatives below
352:are smooth. Resonance is irrelevant to these regularity estimates.
353-
354:Interior analyticity and continuation can also be supplied directly.
355-For a C^2 Helmholtz solution on a ball, Green representation against
356-Phi_k on that ball expresses its values on a smaller concentric ball as
357-integrals of kernels analytic in x and separated from their singularities.
358-The square-root and exponential power series of those kernels converge
359-uniformly on a sufficiently small complex neighborhood of each interior
360-point, uniformly in the boundary integration variable. Integration
361-preserves their convergent series. The solution is therefore real analytic.
362-This also supplies every interior derivative used in the bootstrap.
363-For an analytic solution in a connected open set, the set on which its
364-full Taylor jet vanishes is relatively closed by continuity and relatively
365-open by convergence of the Taylor series. If the solution vanishes on
366-one nonempty open subset, that set of jets is the whole connected set.
367-
368-For precision, zero-far-field uniqueness used below has a short direct
369-argument from the same representation. Fix an enclosing sphere S_0.
370-An outgoing solution outside it equals its double-minus-single layer on
371-S_0. For x=R omega with R sufficiently large, put t=1/R. Each kernel,
372-after taking out e^{ikR}/R, is analytic in t near 0, uniformly for omega
373-in S^2 and y in S_0. Indeed
374-|R omega-y|=R sqrt(1-2t omega·y+t^2|y|^2),
375-and [sqrt(1-2t omega·y+t^2|y|^2)-1]/t has a removable singularity
376-and a convergent power series at t=0. Normal y derivatives have this
377-property as well. Thus there is a genuinely convergent expansion
378-v(R omega)=e^{ikR} sum_{n>=0} R^{-n-1} a_n(omega)
379-for R sufficiently large, with all angular derivatives; a_0=F_v/(4pi).
380-Substitution into the polar Helmholtz equation gives, for n>=0,
381-2ik(n+1)a_{n+1}=[Delta_S2+n(n+1)]a_n.
382-If F_v=0, induction sets every a_n to zero. Convergence proves v=0
383:outside a sphere, and the interior analyticity argument proves v=0
384-throughout its connected domain of definition. This reasoning also
385-works on the unbounded common component E: only a full outer sphere
386:and then interior continuation in E are used, not regularity of boundary E.
387-For zero Dirichlet trace in a complete own exterior, the imaginary part
388-of Green's identity gives
389-k||F_v||_2^2/(16pi^2)=Im int_Gamma conjugate(v)partial_nu v=0,
390-so the same argument gives outgoing Dirichlet uniqueness.
391-
392-The existence of Lambda_G on smooth data follows from CWGLS2012
393:Theorem 2.10 and the regularity just checked; its normal is exactly nu.
394-No layer trace at a real interior eigenfrequency is inverted in this
395-proof. The representation formulas in the next section can equally be
396-obtained by Green on a large truncation with a small ball around x
397-removed. The small ball supplies the delta singularity, and the large
398-outgoing-outgoing flux tends to zero by the Sommerfeld condition.
399-All later far-field differentiations are of fixed compact-surface
400-integrals, not an assumed derivative of a merely pointwise asymptotic.
401-
402:## 1. Complete objects and scope
403-
404-Fix $k>0$, $d\in S^2$, and the coefficient-one incident field
405-
406-\[
407-p(x)=e^{ikd\cdot x}.
408-\]
409-
410-Let $D\subset\mathbb R^3$ be a nonempty bounded open obstacle with complete
411-smooth embedded one-sided boundary $\Gamma$ and connected own exterior
412-
413-\[
414-G=\mathbb R^3\setminus\overline D.
415-\]
416-
417-Its actual sound-soft field is $U=p+s$, with $U=0$ on all of $\Gamma$,
418-
419-\[
420-(\Delta+k^2)U=0\quad\hbox{in }G,
421-\]
422-
423-and $s$ outgoing. The material-outward unit normal is $\nu$, and
424-
425-\[
426-q=\partial_\nu U.
427-\]
428-
429-The complete boundary is always used. In a two-obstacle application every
430-formula in Sections 2–7 is applied separately in each original own exterior
431-
432-\[
433-(D_j,G_j,\Gamma_j,U_j,q_j),\qquad j=1,2.
434-\]
435-
436-Equal far fields identify the fields only in the unbounded common component
437-
438-\[
439-E\subset G_1\cap G_2.
440-\]
441-
442-No equality on any hidden bounded common-fluid component is used. The CB
--
589-\frac{2ik}{16\pi^2}\int F_{v,o}\overline {F_o}
590-=i\beta\int F_{v,o}\overline {F_o}.
591-\]
592-
593:This proves (2.1), with no shell, crossing continuation, or hidden-fluid
594-identification. Fixed-order differentiated far-field expansions follow
595-by differentiating (2.2) on a fixed enclosing surface; all its densities
596-are smooth and fixed.
597-
598-The actual density $q$, not a free layer density, obeys
599-
600-\[
601-s(x)=-\int_\Gamma\Phi_k(x-y)q(y)\,dS_y\quad (x\in G),
602-\qquad
603-F_o(\omega)=-\int_\Gamma e^{-ik\omega\cdot(y-o)}q(y)\,dS_y.
604-\tag{2.3}
605-\]
606-
607-For example, insert $s|_\Gamma=-p$ and
608-
609-\[
610-\partial_\nu s=q-\partial_\nu p
611-\]
612-
613-in (2.2). The remaining plane representation is zero for $x\in G$,
614-giving (2.3). For x in the material, the exterior Green representation of s is zero.
615-Its densities are f=-p and g=q-partial_nu p. Hence
616-0=-D_Gamma p-S_Gamma q+S_Gamma(partial_nu p).
617-The interior representation of the entire plane is
618-p=S_Gamma(partial_nu p)-D_Gamma p. Subtracting gives
619-\[
620-\int_\Gamma\Phi_k(x-y)q(y)dS_y=p(x),\qquad x\in D.
621-\tag{2.4}
622-\]
623-Both formulas hold on every material component. This proves the interior
624-source identity without an assertion of analyticity through the wall.
625-If \(\widetilde U\) equals U in G and zero in D, then its vanishing trace
626-makes the extension locally H^1. For a compactly supported smooth test
627-function \(\psi\), integration by parts twice on G with inner normal
628-\(-\nu\) gives
629-\[
630-\langle(\Delta+k^2)\widetilde U,\psi\rangle
631-=\int_G U(\Delta+k^2)\psi
632-=\int_\Gamma q\psi.
633-\]
--
1173-of \(G\), contradicting outgoing decay. For completeness, interior
1174-analyticity follows directly from Green representation on a small ball:
1175-the kernels integrated on its boundary sphere are real analytic with
1176-uniformly convergent local series at points strictly inside the sphere.
1177:No boundary analyticity or physical continuation through material is used.
1178-
1179-We conclude
1180-
1181-\[
1182-\kappa+\zeta\delta=0\quad\hbox{on the COMPLETE original wall}.
1183-\tag{6.4}
1184-\]
1185-
1186-Meanwhile \(Ks=\zeta\mathcal Ds\), evaluated on that wall with the FULL
1187-traces (1.2), gives
1188-
1189-\[
1190-(\kappa+\zeta\delta)q=Kp.
1191-\tag{6.5}
1192-\]
1193-
1194-Combining (6.4) and (6.5), without dividing by \(q\), forces \(Kp=0\)
1195-everywhere on \(\Gamma\). If \(a\times d\ne0\), the plane formula
1196-
1197-\[
1198-Kp=-ik[(a\times d)\cdot(x-o)]p
1199-\]
1200-
1201-puts the entire original boundary in the affine plane
1202-\((a\times d)\cdot(x-o)=0\). This is impossible for a nonempty bounded open
1203-material: the maximum and minimum of this nonconstant linear coordinate
1204-on its compact closure occur on the boundary, so a constant boundary
1205-coordinate would force the open material into that plane. Thus
1206-
1207-\[
1208-d\parallel a.
1209-\tag{6.6}
1210-\]
1211-
1212-In the axial case the flow of \(Y\) in (6.3) rotates about \(o+\mathbb R a\)
1213-and translates with constant axial velocity \(\zeta d\). Condition (6.4)
1214-makes it tangent to the complete compact wall. Its flow therefore stays
1215-on that wall for all real times: the intrinsic flow on a compact smooth
1216-manifold is complete and agrees with the ambient affine flow. But the
1217-axial coordinate of any orbit changes linearly at rate
--
1456-
1457-This supplies a local physical reason for the strict matrix in the axial
1458-case too, with all radiation modes retained. These are estimates on the
1459-complete small wall portion of the SAME field. They are not a short-arc
1460:observability assertion or an arbitrary-data continuation bound.
1461-
1462-They also expose a limit. A positive lower bound on $\mathcal B_s$ is a
1463-boundary source mismatch, not by itself a numerical lower bound on
1464-
1465-\[
1466-E_K-|Z|^2/E_D
1467-=\gamma\inf_\zeta\|H-\zeta A\|_2^2.
1468-\tag{7.10}
1469-\]
1470-
1471-For this fixed two-dimensional outgoing span a finite boundary-to-far
1472-comparison constant exists, by injectivity and finite dimensionality.
1473-Defining that constant from the inverse radiation matrix would be
1474-circular as a new quantitative estimate. No uniform or unproved bound on
1475-it is inserted here. In particular (7.7)–(7.9) do not turn the collar
1476-pressure into a global torque lower bound by shrinking $s$.
1477-
1478-## 8. A genuine physical-source bound for the rotational norm
1479-
1480-The norm introduced by (5.7) has an exact domain and source:
1481-
1482-\[
1483-E_K=\gamma\|F_{v_K,o}\|_2^2,
1484-\qquad
1485-v_K=Ks\text{ in the original }G,
1486-\quad v_K|_\Gamma=\kappa q-Kp.
1487-\]
1488-
1489-It is not the norm of arbitrary cap data. Differentiating the actual
1490-source representation (2.3) yields
1491-
1492-\[
1493-H(\omega)=ik\int_\Gamma
1494-[(a\times\omega)\cdot(y-o)]e^{-ik\omega\cdot(y-o)}q(y)dS_y.
1495-\]
1496-
1497-Cauchy–Schwarz on the complete original wall, followed by the exact sphere
1498-integral of a squared linear coordinate, gives
1499-
1500-\[

codex
Hunter’s cited results support the spectral construction and the localized regularity argument. The commutator identities and estimates through Section 5 also check out. I’m now checking the boundary signs, jet expansion, and angular positivity bound that determine the transfer costs.
codex
The mixed-pairing signs, current expansion, and Fourier bound check out; the bound gives \(\gamma_0\ge 665/148>4\). I’m checking the remaining conormal and complete-wall identities, including whether the argument retains boundary terms outside the local patch.
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
---
name: synthesize-verification-report
description: Aggregate all detected errors and gaps into the final verification report, apply strict accept/reject logic, and produce repair hints when rejected.
---

# Synthesize Verification Report

Produce the final verification output JSON and verdict.

## Input Contract

Aggregate all findings you produced earlier in this verification session — the
per-item records from the sequential check and the reference check, held in
context. Each issue must include `location` and `issue`.

## Procedure

1. Collect all critical errors and all gaps from previous checks.
2. Build a complete `verification_report` object with:
   - `summary`
   - `critical_errors`
   - `gaps`
3. Apply strict verdict rule:
   - `correct` iff `critical_errors=[]` and `gaps=[]`.
   - otherwise `wrong`.
4. If verdict is `wrong`, produce concrete non-empty `repair_hints`.
5. Self-check the JSON against its schema before emitting — do this by reasoning, not by calling a tool:
   - `verdict` is exactly `"correct"` or `"wrong"`,
   - `repair_hints` is non-empty **iff** `verdict == "wrong"` (empty string when `"correct"`),
   - every entry of `critical_errors` and `gaps` has both `location` and `issue`,
   - the verdict is consistent with the rule in step 3 (any critical error or gap forces `"wrong"`).
   If the self-check fails, correct the object before continuing.
6. Write the final JSON to the run's result file and emit it as your final message.
   Use the exact absolute output path supplied in the launch prompt
   (by default `runs/{run_id}/verification.json` in the verifier home).
   The verify service reads this file
   back and returns it verbatim as the HTTP `/verify` response; you invoke no MCP
   tool to persist it. Stop only after the file is written and the same JSON is
   your final message.

## Output Contract

Final output JSON:

```json
{
  "verification_report": {
    "summary": "string",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
```

If there is any error or gap, verdict must be `"wrong"` and `repair_hints` must be non-empty.

## Tools

- None — you build, self-check, and write the report by reasoning. The final JSON
  is written to the output path supplied in the launch prompt; the verify service returns it
  as the `/verify` response.

(The verdict is the verifier's only output — no memory is written; the worker does
all writing to global memory and the fact graph.)

codex
The remaining conormal and complete-wall identities check out, including the retained boundary response and the limitation on any uniqueness conclusion. I found no critical errors or gaps. I’m using `synthesize-verification-report` to write the final JSON.
apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..b22ec1d0be531cac67c375a1b17ead8fb79781ff
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 4–10 sequentially under the explicitly stated physical, geometric, and actual-field hypotheses. The four cited fact statements were inspected: their relevant interfaces apply, and none introduces an unproved residual-narrowing premise. Section 4 correctly establishes the nonzero filled Dirichlet eigenfunction, orthogonality to the entire resonant eigenspace, the negative directional reduced-resolvent pairing, and the resonant source identity. Section 5 justifies the scaled extension and all stated volume, projection, and resolvent bounds without assumptions on arbitrary eigenmode jets. Sections 6–7 retain the gauge and normal-trace terms; the missing degree-(q+1) coefficient, least-degree compatibility equation, full-circle current cancellation, and Fourier calculation yield gamma_0 >= 665/148 > 4 and the claimed transfer asymptotics and signs. Section 8 correctly defines the full weak conormal response and establishes its evaluated identities and zero-extension formula. Sections 9–10 preserve the opposite-interface relation, complete original-source current, joint source constraint, and full anisotropic negative budget. The proof establishes the stated conditional transfer proposition without asserting an independent global compensation bound or uniqueness. The arXiv theorem searches returned no matching Hunter statements; subsequent web verification of the original [Hunter2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), revision 18 June 2014, confirmed Theorems 3.45, 4.23, 4.25, and 4.30–4.31 at the scopes used. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..b22ec1d0be531cac67c375a1b17ead8fb79781ff
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 4–10 sequentially under the explicitly stated physical, geometric, and actual-field hypotheses. The four cited fact statements were inspected: their relevant interfaces apply, and none introduces an unproved residual-narrowing premise. Section 4 correctly establishes the nonzero filled Dirichlet eigenfunction, orthogonality to the entire resonant eigenspace, the negative directional reduced-resolvent pairing, and the resonant source identity. Section 5 justifies the scaled extension and all stated volume, projection, and resolvent bounds without assumptions on arbitrary eigenmode jets. Sections 6–7 retain the gauge and normal-trace terms; the missing degree-(q+1) coefficient, least-degree compatibility equation, full-circle current cancellation, and Fourier calculation yield gamma_0 >= 665/148 > 4 and the claimed transfer asymptotics and signs. Section 8 correctly defines the full weak conormal response and establishes its evaluated identities and zero-extension formula. Sections 9–10 preserve the opposite-interface relation, complete original-source current, joint source constraint, and full anisotropic negative budget. The proof establishes the stated conditional transfer proposition without asserting an independent global compensation bound or uniqueness. The arXiv theorem searches returned no matching Hunter statements; subsequent web verification of the original [Hunter2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), revision 18 June 2014, confirmed Theorems 3.45, 4.23, 4.25, and 4.30–4.31 at the scopes used. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json' in /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified Sections 4–10 sequentially under the explicitly stated physical, geometric, and actual-field hypotheses. The four cited fact statements were inspected: their relevant interfaces apply, and none introduces an unproved residual-narrowing premise. Section 4 correctly establishes the nonzero filled Dirichlet eigenfunction, orthogonality to the entire resonant eigenspace, the negative directional reduced-resolvent pairing, and the resonant source identity. Section 5 justifies the scaled extension and all stated volume, projection, and resolvent bounds without assumptions on arbitrary eigenmode jets. Sections 6–7 retain the gauge and normal-trace terms; the missing degree-(q+1) coefficient, least-degree compatibility equation, full-circle current cancellation, and Fourier calculation yield gamma_0 >= 665/148 > 4 and the claimed transfer asymptotics and signs. Section 8 correctly defines the full weak conormal response and establishes its evaluated identities and zero-extension formula. Sections 9–10 preserve the opposite-interface relation, complete original-source current, joint source constraint, and full anisotropic negative budget. The proof establishes the stated conditional transfer proposition without asserting an independent global compensation bound or uniqueness. The arXiv theorem searches returned no matching Hunter statements; subsequent web verification of the original [Hunter2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), revision 18 June 2014, confirmed Theorems 3.45, 4.23, 4.25, and 4.30–4.31 at the scopes used. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..b22ec1d0be531cac67c375a1b17ead8fb79781ff
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 4–10 sequentially under the explicitly stated physical, geometric, and actual-field hypotheses. The four cited fact statements were inspected: their relevant interfaces apply, and none introduces an unproved residual-narrowing premise. Section 4 correctly establishes the nonzero filled Dirichlet eigenfunction, orthogonality to the entire resonant eigenspace, the negative directional reduced-resolvent pairing, and the resonant source identity. Section 5 justifies the scaled extension and all stated volume, projection, and resolvent bounds without assumptions on arbitrary eigenmode jets. Sections 6–7 retain the gauge and normal-trace terms; the missing degree-(q+1) coefficient, least-degree compatibility equation, full-circle current cancellation, and Fourier calculation yield gamma_0 >= 665/148 > 4 and the claimed transfer asymptotics and signs. Section 8 correctly defines the full weak conormal response and establishes its evaluated identities and zero-extension formula. Sections 9–10 preserve the opposite-interface relation, complete original-source current, joint source constraint, and full anisotropic negative budget. The proof establishes the stated conditional transfer proposition without asserting an independent global compensation bound or uniqueness. The arXiv theorem searches returned no matching Hunter statements; subsequent web verification of the original [Hunter2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), revision 18 June 2014, confirmed Theorems 3.45, 4.23, 4.25, and 4.30–4.31 at the scopes used. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified Sections 4–10 sequentially under the explicitly stated physical, geometric, and actual-field hypotheses. The four cited fact statements were inspected: their relevant interfaces apply, and none introduces an unproved residual-narrowing premise. Section 4 correctly establishes the nonzero filled Dirichlet eigenfunction, orthogonality to the entire resonant eigenspace, the negative directional reduced-resolvent pairing, and the resonant source identity. Section 5 justifies the scaled extension and all stated volume, projection, and resolvent bounds without assumptions on arbitrary eigenmode jets. Sections 6–7 retain the gauge and normal-trace terms; the missing degree-(q+1) coefficient, least-degree compatibility equation, full-circle current cancellation, and Fourier calculation yield gamma_0 >= 665/148 > 4 and the claimed transfer asymptotics and signs. Section 8 correctly defines the full weak conormal response and establishes its evaluated identities and zero-extension formula. Sections 9–10 preserve the opposite-interface relation, complete original-source current, joint source constraint, and full anisotropic negative budget. The proof establishes the stated conditional transfer proposition without asserting an independent global compensation bound or uniqueness. The arXiv theorem searches returned no matching Hunter statements; subsequent web verification of the original [Hunter2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), revision 18 June 2014, confirmed Theorems 3.45, 4.23, 4.25, and 4.30–4.31 at the scopes used. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..b22ec1d0be531cac67c375a1b17ead8fb79781ff
--- /dev/null
+++ b/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261012T202407Z_31badbf586d5/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified Sections 4–10 sequentially under the explicitly stated physical, geometric, and actual-field hypotheses. The four cited fact statements were inspected: their relevant interfaces apply, and none introduces an unproved residual-narrowing premise. Section 4 correctly establishes the nonzero filled Dirichlet eigenfunction, orthogonality to the entire resonant eigenspace, the negative directional reduced-resolvent pairing, and the resonant source identity. Section 5 justifies the scaled extension and all stated volume, projection, and resolvent bounds without assumptions on arbitrary eigenmode jets. Sections 6–7 retain the gauge and normal-trace terms; the missing degree-(q+1) coefficient, least-degree compatibility equation, full-circle current cancellation, and Fourier calculation yield gamma_0 >= 665/148 > 4 and the claimed transfer asymptotics and signs. Section 8 correctly defines the full weak conormal response and establishes its evaluated identities and zero-extension formula. Sections 9–10 preserve the opposite-interface relation, complete original-source current, joint source constraint, and full anisotropic negative budget. The proof establishes the stated conditional transfer proposition without asserting an independent global compensation bound or uniqueness. The arXiv theorem searches returned no matching Hunter statements; subsequent web verification of the original [Hunter2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), revision 18 June 2014, confirmed Theorems 3.45, 4.23, 4.25, and 4.30–4.31 at the scopes used. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
136,516
{
  "verification_report": {
    "summary": "Verified Sections 4–10 sequentially under the explicitly stated physical, geometric, and actual-field hypotheses. The four cited fact statements were inspected: their relevant interfaces apply, and none introduces an unproved residual-narrowing premise. Section 4 correctly establishes the nonzero filled Dirichlet eigenfunction, orthogonality to the entire resonant eigenspace, the negative directional reduced-resolvent pairing, and the resonant source identity. Section 5 justifies the scaled extension and all stated volume, projection, and resolvent bounds without assumptions on arbitrary eigenmode jets. Sections 6–7 retain the gauge and normal-trace terms; the missing degree-(q+1) coefficient, least-degree compatibility equation, full-circle current cancellation, and Fourier calculation yield gamma_0 >= 665/148 > 4 and the claimed transfer asymptotics and signs. Section 8 correctly defines the full weak conormal response and establishes its evaluated identities and zero-extension formula. Sections 9–10 preserve the opposite-interface relation, complete original-source current, joint source constraint, and full anisotropic negative budget. The proof establishes the stated conditional transfer proposition without asserting an independent global compensation bound or uniqueness. The arXiv theorem searches returned no matching Hunter statements; subsequent web verification of the original [Hunter2014 notes](https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf), revision 18 June 2014, confirmed Theorems 3.45, 4.23, 4.25, and 4.30–4.31 at the scopes used. No critical errors, reasoning gaps, or applicable hard-prohibition violations were found.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
