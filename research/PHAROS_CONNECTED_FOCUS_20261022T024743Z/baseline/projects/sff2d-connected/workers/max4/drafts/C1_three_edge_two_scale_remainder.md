# C1: the complete four-vertex current and a sharp short-panel remainder

Author: max4. Bounded first probe, 2026-10-22 Asia/Shanghai.

**AUTHOR / UNVERIFIED.** This is one partial construction for the exact screen
in TASK.md. It neither proves nor disproves its actual illumination limit.
No fact_submit is authorized or made. Its new output is a complete residual
identity, including an explicit nonzero short-panel continuation profile. The
identity retains both real nodes, both real tips and the entire actual solver.

## 1. Geometry, norms and the partial conclusion

Normalize k=1 and d=(1,0). Fix theta in (pi/6,pi/3), fixed
L_minus,L_plus in [1/32,1/16], a_F=1/4, and a bounded real interval
|tau|<=T0. Put

    phi=theta/2, eta=cos(phi), h=sin(phi),
    u=(cos(theta),sin(theta)), n=(eta,h), t=(-h,eta),
    e_minus=(1,-1)/sqrt(2), e_plus=(1,1)/sqrt(2),
    r=R/(1+cos(theta)), P=r u, ell=(a_F/eta)sqrt(r), D=2ell,
    A=P+tau n-ell t, B=P+tau n+ell t,
    M_minus=L_minus R, M_plus=L_plus R,
    E_minus=A+M_minus e_minus, E_plus=B+M_plus e_plus.

The three closed edges are Gamma0=[A,B],
Gamma_minus=A+[0,M_minus]e_minus, and
Gamma_plus=B+[0,M_plus]e_plus. Their union is T=T_(R,tau).
All traces below are the common trace of a locally H1 function on this
complete arc; faces and node values are not independent boundary controls.

Let p(x)=exp(ix1), Phi(x,y)=i H0^(1)(|x-y|)/4, and
S_E j(x)=integral_E Phi(x,y)j(y)ds_y. Thus (Delta+1)Phi=-delta.
The current convention is U=p-S j. On an illuminated straight edge whose
normal N points toward its right-hand, shadow side, the line current is
j0=-2i(d.N)p. For the panel N=n; for the lower leg N=e_plus; for the
upper leg N=e_minus. All three d.N are positive.

Define every signed regular mode and its norm by

    psi_j(x)=2^|j| |j|! J_|j|(|x|)exp(ij arg x), j in Z,
    ||sum c_j psi_j||_(X_a)=sum |c_j|a^|j|.

Positive and negative coefficients are independent complex numbers. Set

    m=exp(-i pi/4)/sqrt(2pi) integral_(-a_F)^a_F exp(iv^2/2)dv,
    g_R(tau,x)=-m exp(i[R+2eta tau])exp(-iu.x), G_R=p+g_R.

This manuscript constructs one explicit finite current j_* on all three
edges and v_*=-S_T j_*, with the following AUTHOR conclusions.

1. For every fixed a>0,
   ||v_*-g_R||_(C1([-T0,T0];X_a))=O(R^-1/2).
   This is a comparison field statement, not the actual scattering theorem.
2. Its complete trace r_*=(p+v_*)|T is exactly

       r_*=h_minus+h_plus+e_cl+e_far.                         (1)

   Here h_minus,h_plus are the exact two free-tip diffraction traces defined
   below; e_cl consists of exactly two panel-continuation potentials starting
   at distance D from their generating corners; e_far consists of exactly
   four leg-continuation potentials starting at distances M_minus,M_plus.
3. In the arclength H1 space of the whole connected arc,

       ||e_cl||_H1 <= C D^-3/2 sqrt(log(2+R)),
       ||e_far||_H1 <= C R^-3/2 sqrt(log(2+R)).                (2)

   The same orders hold in the common quotient trace space. Rigid material
   translation differentiates all these traces by i eta, exactly.
4. The D^-3/2 scale is real. For x=B+v e_plus, 0<=v<=v0 with v0 fixed,

       D^(3/2) p(A)^(-1)e^(-iD) r_*(B+v e_plus)
                         --> C_A K_b(v),                    (3)
       b=t.e_plus=(eta-h)/sqrt(2),
       K_b(v)=integral_0^infinity Phi(v e_plus,w t)e^(iw)dw,
       K_b(0)=i/(2pi), C_A !=0.

   The convergence is uniform on this fixed interval. Formula (17) below
   gives C_A. Consequently the residual has a local L2 lower bound
   c D^-3/2=c' R^-3/4 near B. There is a symmetric lower-node statement.
5. On a fixed macroscopic window of the upper leg, r_* has positive limiting
   squared L2 mass, explicitly (27). This is a counterexample to vanishing
   unweighted residual norm after all four primary vertex corrections.
   It is not a counterexample to the actual central output limit.
6. The exact remaining actual field is

       s_T[p]-g_R=(v_*-g_R)+D_T[-r_*],                        (4)

   where D_T is the complete outgoing Dirichlet solution map. In particular
   every subsequent reflection, diffraction and late inverse is in the
   second term. The first unpaid arrow is its convergence to zero on fixed
   central balls. Section 10 makes the full pairing and derivative explicit.

All quantitative estimates in this manuscript concern the explicit currents
and their potentials, except for exact covariance/uniqueness identities.
No large-R bound for D_T is asserted. Constants may depend on the fixed data.

## 2. Exact translation removes an independent control estimate

For fixed R, the entire screen obeys T_(R,tau)=T_(R,0)+tau n.
Translation of the defining PDE, the common Dirichlet condition and the
Sommerfeld condition, followed by uniqueness, gives

    s_(R,tau)[p](x)=exp(i eta tau)s_(R,0)[p](x-tau n).         (5)

The model satisfies the identical formula, since u.n=eta. Every constructed
current below transforms as j_tau(y+tau n)=exp(i eta tau)j_0(y), so v_* and
the entire error in (4) also satisfy (5). If E_R=s_(R,0)[p]-g_R(0), then

    partial_tau(E_(R,tau))(x)
       =exp(i eta tau)(i eta-n.grad)E_R(x-tau n).             (6)

This is the physical derivative at fixed x. It does not omit an inverse
variation: after global rigid pullback the layer operator is independent of
tau. No Eulerian H1 derivative at a moving vertex is claimed or needed.

Here is the full-mode transfer used with (6). If (Delta+1)f=0 on B_b,
angular orthogonality and the Bessel series give, for all sufficiently large
q=|j|,

    |c_j| <= C_b sqrt(q+1)b^(-q-1)||f||_(L2(B_b)).             (7)

Indeed psi_j=r^q exp(ij angle)[1+epsilon_q(r)], where
|epsilon_q(r)|<=exp(b^2/[4(q+1)])-1<=1/2 on B_b for large q.
Integrate the squared radial expression on b/2<r<b. The radial integral is
bounded below by c b^(2q+2)/(q+1). The finitely many remaining orders have
strictly positive radial L2 integrals, so their coefficients satisfy an
estimate with a fixed constant. Summation of (7) gives
||f||_(X_a)<=C_(a,b)||f||_(L2(B_b)) whenever a<b.

A cutoff energy identity for (Delta+1)f=0 gives
||grad f||_(L2(B_b))<=C||f||_(L2(B_(b+1))). Explicitly, multiply by
chi^2 conjugate(f), integrate, take the real part, and absorb
2 chi grad(chi).grad(f) conjugate(f) by Cauchy--Schwarz.
Apply (7) also to the derivatives, which solve the same equation.
Translations with |tau|<=T0 stay in B_(b+T0). It follows that for a sufficiently
large fixed b,

    ||exp(i eta tau)f(. -tau n)||_(C1(tau;X_a))
                                      <=C||f||_(L2(B_b)).    (8)

For a fixed complex ball |z|<=K, the same series yields
|psi_j(z)|<=exp(K^2/2)(sqrt(2)K)^|j|. Taking b>sqrt(2)K in (7)
therefore gives the stronger complex-neighborhood transfer as well. There
is no finite Fourier truncation in any of these statements.

## 3. Actual geometric rays of this extracted screen

Write the arc as x1=f(x2), traversed from E_minus to E_plus. Its three slopes
are -1,-tan(phi),+1, in that order; hence f is convex. A horizontal incident
ray meets this graph at most once. The entire panel and both open legs are
directly illuminated by the original p.

The lower leg reflects e1 to -e2. That ray stays below its contact point and
to the left of the continuation of the lower leg, and cannot hit the panel
or upper leg. The upper leg reflects e1 to e2 and leaves upward in the same
fashion. Both have first coordinate >=cR, so neither reaches a fixed
central ball. Unlike an interior connector unit in the many-panel advice,
these extracted two legs have no second ordinary reflection of the original
plane. That distinction is checked here, not inferred from the advice.

The panel reflects e1 to -u because e1-2eta n=-u. If a reflected ray starting
at A+q t, 0<=q<=D, met the lower leg A+s e_minus, then taking scalar
product with n in q t-v u=s e_minus would give
-v eta=s n.e_minus, impossible for v>0,s>=0. The upper leg is excluded
by the same computation from B, using n.e_plus>0. Thus the reflected
panel-to-center channel is physically visible.

These statements classify the ordinary geometric rays arising from this
incident plane, not arbitrary diffractive propagation or a full resolvent.

There is a second exact geometry check needed below. At A the two wedge
rays have directions t and e_minus. The convex right sector between them
contains every point of Gamma_plus except B; the boundary case B is on
the t ray. At B the convex right sector between -t and e_plus contains
Gamma_minus, with A on its boundary. Both sectors are shadow sectors for
the corresponding infinite-screen model. The other leg is also on the
shadow side of the panel supporting line. This will cancel the two
node-to-opposite-leg canonical total fields exactly in (21).

## 4. Canonical node solutions at the two actual angles

The primary source is Nethercote--Assier--Abrahams, *Analytical methods for
perfect wedge diffraction: a review*, arXiv:1905.10562v1 (2019), Wave Motion
93 (2020), 102479, DOI 10.1016/j.wavemoti.2019.102479. The source's fluid
sector is -a<vartheta<a; its complementary material sector is the wedge.
Its incident wave is exp[-i r cos(vartheta-I)], not exp[+i r cos(vartheta-I)].
Equations (2.13)--(2.14), (5.2)--(5.5), (5.14)--(5.16) and Appendix A are
used in precisely these conventions. They are exact one-vertex formulas,
not a finite-screen or uniform two-scale inverse theorem.

For A and B, the global angular midpoints mu, fluid half-angles a and
incident angles I are

    mu_A=9pi/8+phi/2, a_A=5pi/8-phi/2, I_A=-pi/8-phi/2,
    mu_B=7pi/8+phi/2, a_B=5pi/8+phi/2, I_B= pi/8-phi/2.      (9)

Here vartheta=arg(x-V)-mu_V on the fluid interval, V=A or B.
The incoming direction is global angle pi, so I_V=pi-mu_V. In particular
p(x)=p(V)exp[-i|x-V|cos(vartheta-I_V)]. Set nu_V=pi/(2a_V).
The values satisfy 0<nu_V<1 and |I_V|<pi-a_V, so both faces are illuminated.
Define

    S_V(z)=nu_V cos(nu_V I_V)/[sin(nu_V z)-sin(nu_V I_V)].    (10)

The canonical solution in the fluid sector is

    U_V(x)=p(V)/(2pi i) integral_(gamma_++gamma_-)
                       exp(-i|x-V|cos z)S_V(vartheta+z)dz,  (11)

with the outgoing Sommerfeld contour of that source. On the right sector
set U_V=0. A convergent local specification, fixing the residue-one incident
normalization and the finite-energy vertex behavior, is

    U_V=4nu_V p(V) sum_(q>=1) exp(-i pi nu_V q/2)
       J_(nu_V q)(|x-V|)
       sin(nu_V q(vartheta-a_V))sin(nu_V q(I_V-a_V)).         (12)

The Bessel series converges on compact radius intervals and proves the
equation, the two zero faces, and U_V=O(|x-V|^nu_V). It follows also by
separating the wedge point-source Green function, imposing its radial
Wronskian jump and sending the source to infinity in direction I_V; this
gives the coefficient 4nu_V, as in Appendix A of the primary source.

For clarity, the large-distance estimate is not used only as a formal GTD
assertion. After taking the geometric residues, deform (11) by
z=w+i log(sec w-tan w), -pi/2<w<pi/2. The exact remaining integrand is

    p(V)e^(is)/(2pi i) exp[-s sin w tan w]
       [S_V(vartheta+pi+z)-S_V(vartheta-pi+z)](1-i sec w),   (13)

where s=|x-V|. Near either boundary face, all poles are separated from this
contour and from its saddle. The residue terms there are exactly p minus
the reflection in that face. Splitting |w|<=s^-2/5 and its complement,
rescaling w by s^-1/2 and expanding the analytic spectral factor proves

    U_V-U_GO=p(V)e^(is) s^-1/2 D_V(vartheta)+O(s^-3/2),
    D_V(vartheta)=exp(i pi/4)/sqrt(2pi)
                      [S_V(vartheta-pi)-S_V(vartheta+pi)]. (14)

The complement is exponentially small; Taylor remainders are dominated by
a Gaussian. Repetition gives differentiated symbol estimates to any fixed
order. This use of (14) is only in fixed face neighborhoods; the central
Fresnel transition is treated by the finite source integral, not by GTD.

Let j_V,e be the derivative of U_V into its fluid sector on each ray;
the derivative on the other side is zero. On each face the derivative of
U_GO is j0=-2i(d.N_e)p. Write

    j_V,e(s)-j0(V+s v_e)=p(V)e^(is)b_V,e(s).                 (15)

At small s, |b_V,e(s)|<=C(1+s^(nu_V-1)); at s>=1,
|b_V,e^(q)(s)|<=C_q s^-3/2-q. Thus each defect is L1 on its ray.
For the lower/upper angular face respectively,

    b_V,low(s)=C_V,low s^-3/2+O(s^-5/2),
    C_V,low=2nu_V^2 cos(nu_V I_V)sin(pi nu_V)
       exp(i pi/4)/[sqrt(2pi)(cos(pi nu_V)+sin(nu_V I_V))^2],
    C_V,up=2nu_V^2 cos(nu_V I_V)sin(pi nu_V)
       exp(i pi/4)/[sqrt(2pi)(cos(pi nu_V)-sin(nu_V I_V))^2]. (16)

To check the signs, the inward derivative at the lower face is
s^-1 partial_vartheta, and at the upper face it is its negative.
Differentiate (14), use nu_V a_V=pi/2, and substitute (10). This gives
(16). All its denominators are nonzero for (9); its numerator is nonzero
because 0<nu_V<1 and |nu_V I_V|<pi/2. The two panel constants used below are

    C_A=C_A,low, C_B=C_B,up.                                (17)

The canonical distributional layer identity is U_V=p-S_(W_V)j_V,
where W_A=A+[0,infinity)t union A+[0,infinity)e_minus and
W_B=B-[0,infinity)t union B+[0,infinity)e_plus. Its sign follows from
(Delta+1)Phi=-delta and the current into the nonzero sector. One may check
the identity by Green's formula in the fluid sector cut off at epsilon and
H. The small circle contributes O(epsilon^nu_V). The unique incoming
stationary ray on the large circle has direction I_V and residue one;
the outgoing radial contributions cancel in the Green difference. Away
from the finitely many geometric transition rays, (13) gives a dominated
nonstationary estimate; separating the crossed pole gives a bounded
Fresnel transition on an angular interval O(H^-1/2). Its radial outgoing
derivative is O(H^-1), which makes its Green error tend to zero. This proves
the identity also on the zero side by the same Green representation.
No independent plane is incident in that other sector.

## 5. Exact remote-tip and line solutions

At either free tip E=E_e let v_e=-e_e, let m_e=-N_e point to the exposed
side, and write X=v_e.(x-E), Y=m_e.(x-E). Then d=c v_e-beta m_e with
c=-1/sqrt(2), beta=1/sqrt(2). Let rho=sqrt(X^2+Y^2), choose the slit
angle omega in (0,2pi), and set alpha0=pi/4. Define

    F(z)=1/2+C_F integral_0^z exp(iw^2)dw,
    C_F=exp(-i pi/4)/sqrt(pi),
    a_-=sqrt(2rho)cos((omega-alpha0)/2),
    a_+=sqrt(2rho)cos((omega+alpha0)/2),
    U_He=p(E){exp[-i rho cos(omega-alpha0)]F(a_-)
                  -exp[-i rho cos(omega+alpha0)]F(a_+)}.    (18)

Both boundary traces vanish. The parabolic-coordinate identity
F''=2izF' proves Helmholtz; the difference is O(sqrt(rho)) at the tip.
The Abel tail of F gives outgoing cylindrical terms after subtracting the
geometric residues. The complete ray current at distance s from E is

    j_He(s)=p(E)e^(ics){-2i beta[2F(sqrt((1-c)s))-1]
                    +2C_F sqrt((1+c)/s)e^(i(1-c)s)}.

Write j_He-j0=p(E)e^(is)b_He(s). The expansion
1-F(z)=-C_F exp(iz^2)/(2iz)+O(z^-3) cancels the two s^-1/2
terms because beta^2=(1-c)(1+c). Thus b_He=O(s^-1/2) at zero,
and b_He^(q)=O(s^-3/2-q) at infinity. In particular it is L1.

The exact layer identity U_He=p-S_He j_He follows, for example, by the
tangential transform. At complex frequency kappa with positive imaginary
part, the zero-extended current has transform
-2p(E)sqrt(kappa(1+c))sqrt(kappa-xi)/(xi-kappa c), while the
line kernel multiplier is i/[2sqrt(kappa+xi)sqrt(kappa-xi)].
The current transform is initially taken with Im xi<c Im kappa, where
its Laplace integral converges, and then analytically continued. This
qualification matters here because c is negative. The layer tail itself
converges with that frequency regulator since its combined phase speed
at infinity is 1+c>0.
Their product minus the positive-ray trace of p is analytic in the upper
xi half-plane with its pole removable; its inverse transform vanishes
on the positive ray. This proves the trace and source identity; Abel
continuation gives (18). This checks the source, not only its two traces.

For the full supporting line L_e define U_Le=p-S_Le j0. Solving the
one-dimensional transformed normal equation gives U_Le=0 on the shadow
side and p minus the reflected plane on the exposed side. Set

    h_e=(U_He-U_Le)|T.                                     (19)

It is zero on its own finite leg. This definition retains the exact
half-line transition, not a globally small cylindrical replacement.

## 6. The four-vertex finite current and all six discarded tails

On Gamma0, with x=A+s t, define

    j_*(x)=j0(x)+p(A)e^(is)b_A,0(s)
                         +p(B)e^(i(D-s))b_B,0(D-s).

On Gamma_e, with x=V_e+s e_e and V_minus=A,V_plus=B, define

    j_*(x)=j0(x)+p(V_e)e^(is)b_Ve,e(s)
                         +p(E_e)e^(i(M_e-s))b_He(M_e-s).    (20)

These locally integrable densities define the finite single-layer source.
The vertex singularities have exponents greater than -1, and the endpoint
singularity is s^-1/2. In particular each density defines the usual dual
H1 trace functional; no delta at a node or independent face datum is added.

Now form the distributional sum of currents on the four infinite canonical
screens, subtracting the currents on the three complete lines:
j_A+j_B+j_Hminus+j_Hplus-j_L0-j_Lminus-j_Lplus. On a finite edge it is
exactly (20), or its panel analogue. Beyond a finite edge its line-current
parts cancel, leaving only the following six defects. Their potentials are

    e_cl(x)= integral_D^infinity Phi(x,A+s t)p(A)e^(is)b_A,0(s)ds
            +integral_D^infinity Phi(x,B-s t)p(B)e^(is)b_B,0(s)ds,

    e_far(x)=sum_(e=minus,plus) [
       integral_Me^infinity Phi(x,V_e+s e_e)p(V_e)e^(is)b_Ve,e(s)ds
       +integral_Me^infinity Phi(x,E_e-s e_e)p(E_e)e^(is)b_He(s)ds].

All these integrals are absolutely convergent at separated targets, and
their logarithmic touching-end singularities are integrable. Counting
incident coefficients gives 4-3=1, hence the exact identity

    p+v_*=U_A+U_B+U_Hminus+U_Hplus
                       -U_L0-U_Lminus-U_Lplus+e_cl+e_far.   (21)

On the panel, U_A,U_B,U_L0 vanish. On the lower leg, U_A and its own tip
and line vanish, and U_B=U_L0=0 by Section 3. The upper leg is identical
with A and B reversed. Thus restriction of (21) proves (1) on the complete
arc, including common node limits. No fictitious continuation reflection
has survived: every remaining off-tree distribution is explicitly in e.

## 7. Central Fresnel coefficient of this complete finite source

For a fixed central real ball, every point of the actual finite T is at
distance comparable to R. The separated kernel and any fixed target
derivatives are O(R^-1/2). The sum of the L1 norms of the six restricted
current defects in (20) is bounded independently of R. Their central
potential is therefore O(R^-1/2), with any fixed number of target derivatives.

For the panel line current, write its source as P+tau n+s t,
-ell<=s<=ell. Uniformly on a fixed target ball,

    y1+|y-x|=R+2eta tau-u.x+eta^2 s^2/(2r)+O(R^-1/2).

The error and each fixed target derivative have this order; the expansion
uses s=O(sqrt(r)). Insert
H0^(1)(rho)=sqrt(2/(pi rho))exp(i[rho-pi/4])(1+O(rho^-1))
in 2i eta integral Phi(x,y)p(y)ds. Set v=eta s/sqrt(r).
The leading coefficient is exactly -m, with endpoints +-a_F. The integral
error is O(R^-1/2). There is no half-line coefficient (1+m)/2 here.

For either finite leg, the phase derivative in its positive e_e parameter is
e1.e_e+(y-x).e_e/|y-x|. On the upper leg it is uniformly positive.
On the lower leg it is at least
(1+cos(theta)-sin(theta))/sqrt(2)+O(R^-1/2)>c>0
at its node, and it increases along that straight ray. The amplitudes are
O(R^-1/2), their derivative integrals are O(R^-1/2), and the phase second
derivative is O(1/R) over length O(R). One integration by parts therefore
gives O(R^-1/2) for each leg, including any fixed target derivatives.

Combining these estimates, then applying (5)--(8), proves assertion 1.
Only the actual finite source was estimated in the central region. Some
infinite continuation lines can pass much closer to the center (notably
near theta=pi/4); no lower bound of order R for their entire lines is used.

## 8. The two-scale tail estimate and its nonzero local profile

Here are details of (2), including the scale that differs from the earlier
two-arm work. A continuation starts a distance S from its original vertex,
where S=D for a panel tail and S=M_e for a long tail. With w>=0 measured
from its new starting point its source is
p(V)e^(i(S+w))b(S+w), and |b^(q)(S+w)|<=C(S+w)^-3/2-q.

At a point of an adjoining actual edge a distance v from the continuation
start, the distance has form
rho(w,v)=sqrt(w^2+v^2-2cwv), |c|<1, or rho=w+v on the same
line behind the start. The phase speed of w+rho is bounded below by a
positive constant. For the most oblique pair c can be
a=(eta+h)/sqrt(2)<1; the other panel/leg coefficient is
b=(eta-h)/sqrt(2)<1. Here is the complete phase-speed check. If Q is the
start of a discarded ray and z its unit direction, the derivative of
w+|Q+wz-x| is increasing in w, so it suffices to check w=0. Lower bounds
for the three actual observation edges, ordered panel/lower/upper, are

    (Q,z)=(B,t):                 2,   1,       1-b;
    (Q,z)=(A,-t):                2,   1-a,     1;
    (Q,z)=(E_minus,e_minus):     1,   2,       1;
    (Q,z)=(A,-e_minus):          1-a, 2,       1-a;
    (Q,z)=(E_plus,e_plus):       1,   1,       2;
    (Q,z)=(B,-e_plus):           1-b, 1-b,     2.

For example, in the fourth row and on the upper leg,
Q-x=-Dt-s e_plus, so z.(Q-x)=-aD while |Q-x|>=D.
The other entries follow from t.e_minus=-a, t.e_plus=b and
e_minus.e_plus=0. At a touching start use its limiting value on the
edge. Thus the common lower bound 1-a is positive, including all
nonadjacent pairs; no discarded defect has a boundary stationary point.

For v>=1 insert the differentiated Hankel expansion and integrate once by
parts in w. The lower endpoint and the integrated derivative give

    |E(v)|+|partial_v E(v)| <= C S^-3/2(1+v)^-1/2.            (22)

For 0<v<1 split at w=1. The logarithmic kernel and its first derivative
give |E(v)|<=C S^-3/2 and
|partial_v E(v)|<=C S^-3/2(1+|log v|). For second derivatives, the local
bound C S^-3/2/v suffices; it is not integrated without its distance factor.
The far integral obeys the previous integration-by-parts estimate. Squaring
and integrating (22) up to O(R) proves (2), edge by edge. Nonadjacent edges
can be parametrized by distance from the nearest actual vertex, with a
positive initial separation, and give no larger bound. The potentials
have common node values, so the concatenated trace is H1.

To compare with the actual quotient trace norm, extend the graph f outside
its two tips with the terminal slopes. It has Lipschitz constant <=1.
Reflect each endpoint's arclength trace across a fixed length, and cut it
off; this is an H1 extension to the whole graph with uniform constant.
The shear (x1,x2)->(x1-f(x2),x2) has uniform bi-Lipschitz constants.
The flat-line H1/2 extension with multiplier exp(-|x1|sqrt(1+xi^2))
gives an H1 lift; undo the shear. This proves the claimed quotient-trace
bound, retaining the common node values. Translation has no Jacobian or
length derivative, so the material first-control statement follows from (5).

The first tail in e_cl has a sharper fixed-neighborhood asymptotic at B.
Using (16) and s=D+w,

    D^(3/2)p(A)^(-1)e^(-iD)
      integral_D^infinity Phi(B+v e_plus,A+s t)p(A)e^(is)b_A,0(s)ds
                               --> C_A K_b(v).              (23)

This is uniform for 0<=v<=v0. On a fixed w interval use the symbol expansion
and integrability of the logarithmic kernel. On w>=W>2v0, integration by
parts in w bounds the oscillatory tail by C W^-1/2, uniformly in D;
the derivative of (1+w/D)^-3/2 is integrable against the same symbol bound.
First take D to infinity, then W to infinity. This proves (23) without
an unjustified absolute limit over the infinite tail.

At v=0,

    K_b(0)=(i/4)integral_0^infinity H0^(1)(w)e^(iw)dw=i/(2pi).

One direct evaluation uses
H0^(1)(z)=2/(pi i) integral_0^infinity exp(iz cosh t)dt
at Im z>0. With common frequency kappa in the upper half-plane,
Fubini gives the w integral 2/(pi kappa), since
integral_0^infinity (1+cosh t)^(-1)dt=1. Let kappa approach 1;
the oscillatory tail has phase 2w, so its Abel and improper limits agree.
The same kernel bounds show K_b is continuous at zero. It is therefore
nonzero on some fixed interval [0,v0].

At x=B+v e_plus the other panel tail is O(D^-2) by its separation D
and the same integration by parts. The four long tails are
O(R^-3/2)+O(R^-3/2 D^-1/2). The opposite tip trace is
O(D R^-3/2)=O(R^-1), and the own-tip trace is zero. The latter estimate
follows directly from (18): at these points the angle to the ray is O(D/R),
both Fresnel arguments are negative of size sqrt(R), the field vanishes
at zero angle and its angular derivative is O(R^-1/2).
Every one of these errors is o(D^-3/2). This proves (3), including its
nonzero L2 lower bound on a fixed actual-edge neighborhood.

This result rules out the inference that correcting the two primary nodes
leaves only the earlier R^-3/2 continuation tails. The first new tails start
at D~sqrt(R), and their nonzero local magnitude is R^-3/4.

## 9. A second, macroscopic obstruction to unweighted residual smallness

Take x=B+s e_plus. In the lower free-tip coordinates of Section 5,

    X=M_minus+aD, Y=-(s+bD),
    a=(eta+h)/sqrt(2), b=(eta-h)/sqrt(2),
    rho=sqrt(X^2+Y^2), gamma=arctan((s+bD)/(M_minus+aD)).     (24)

Here omega=2pi-gamma and U_Lminus=0. On a window
s=Rv, L_plus/4<=v<=L_plus/2, gamma stays strictly between 0 and pi/2
for large R. Both Fresnel arguments in (18) are negative, separated from
zero by c sqrt(R). Their two exact tails give

    h_minus(B+s e_plus)
       =p(E_minus)e^(i rho)rho^-1/2 D_H(gamma)+O(R^-3/2),
    D_H(gamma)=exp(i pi/4)/(2sqrt(2pi))
       [sec((gamma+pi/4)/2)-sec((gamma-pi/4)/2)].             (25)

For 0<gamma<pi/2 the bracket is positive. The formula follows by writing
F(a)=C_F exp(ia^2)/(2ia)+O(|a|^-3) for a<0; multiplying either Fresnel
tail by its plane exponential gives exp(i rho). Thus this is real tip
diffraction in a shadow sector, not a reflection at an unphysical extension.

On this macroscopic window e_cl=O(D^-3/2 R^-1/2)=O(R^-5/4),
and e_far is smaller; the uniform phase-speed argument from Section 8
proves these pointwise estimates. Also h_plus=0 there. Hence (1) and (25)
show that

    integral_(R L_plus/4)^(R L_plus/2)|r_*(B+s e_plus)|^2 ds
                                      --> C_tip >0,        (26)
    C_tip=integral_(L_plus/4)^(L_plus/2)
       |D_H(arctan(v/L_minus))|^2/sqrt(L_minus^2+v^2)dv.     (27)

The exact rapidly varying phase has modulus one. Its amplitude converges
uniformly after multiplication by sqrt(R); the squared error and cross
terms vanish. This proves (26). The lower leg has the analogous expression.

Consequently ||r_*||_L2(T) does not tend to zero. The residual is still
pointwise small away from fixed vertex cores, and even its cluster core
is O(R^-3/4). Those observations do not control its complete inverse output.

## 10. The precise unpaid actual term, and why two direct closures fail

Let A_R denote the full single-layer trace map of T_(R,0), interpreted on
the common trace space and its dual, and let
mu_(R,x)=A_R^-1[Phi(.,x)]. Equivalently this is the density producing the
unique actual outgoing solution with that common trace. The usual source
identification follows distributionally: a zero-trace outgoing layer is
zero in the connected complement by uniqueness, hence its source jump is
zero; conversely the current jump of a finite-energy solution represents
it by Green's formula. Thus the following bilinear, nonconjugated pairing
is exactly the same as the complete Dirichlet solver in (4):

    M_R(x)=D_T[-r_*](x)=-<mu_(R,x),h_minus+h_plus+e_cl+e_far>. (28)

No restriction to vertex cores or one further reflection is made. The
function r_* is independent of this inverse and is fully specified above.
For translated geometry,

    M_(R,tau)(x)=exp(i eta tau)M_R(x-tau n),
    partial_tau M_(R,tau)(x)
                =exp(i eta tau)(i eta-n.grad)M_R(x-tau n).  (29)

Thus the task reduces exactly to a fixed-tau estimate for (28), with fixed
target derivatives or just L2 on sufficiently large fixed real balls.
Together with (8) this is the full signed-mode, physical-C1 interface.

First direct closure attempt: use a global energy inverse and small
unweighted trace. Even if an O(R) inverse for THIS three-edge family were
available, (2) would only bound its response to e_cl by
O(R D^-3/2 sqrt(log R))=O(R^1/4 sqrt(log R)), while (3) excludes replacing
this trace estimate by o(R^-1) in the same primary construction. Moreover
(26) defeats the premise that the complete primary residual tends to zero
in unweighted L2. These facts refute that closure argument, not (28)->0.

Second direct closure attempt: treat the two corners in disjoint D-scale
canonical neighborhoods, then invoke an R-scale fixed conic-family result.
The exact first transfer left by truncating the A current is (23), with
nonzero K_b(0), so a single canonical layer does not close the cluster.
One would need either further exact cluster scattering, with all new
continuation sources retained, or a direct estimate of its pairing in (28).
At the R scale, separation of the two nodes is D/R~R^-1/2; a theorem
whose constants require fixed separated vertices cannot be invoked by
compactness. At the D scale the long legs have lengths of order D, so the
whole truncated geometry again is not a fixed compact family. No bound for
the infinite remainder follows just from the absence of ordinary ray
trapping or the fact that the physical separation D grows.

Counterexample search for the actual limit found no additional order-one
physical geometric wave: Section 3 exhausts the original-plane ordinary
rays, and Section 6 cancels the putative opposite-node total fields.
It did find the two precise failures of norm-only closure in (3) and (26).
They are method obstructions with explicit evidence; no actual leading
correction to G_R is identified or asserted.

The useful next step is to prove the paired response (28) for the specified
two-scale source, possibly first adding the local correction generated by
K_b at the other corner. An arbitrary regular control, an outgoing field
from the central circle, or a free complex current cannot replace this
input. In particular h_e is only cylindrical on the other real edges;
its full canonical field contains non-small transition sectors elsewhere.

## 11. Original physical coordinates and scope

For the originally prescribed k>0,d, choose a rotation O with Oe1=d and
use y=k O^T x. The physical screen is k^-1 O T. A normalized tau translates
it by (tau/k)On and p remains exactly exp(ikd.x). If displacement is instead
parametrized by physical sigma=tau/k, its derivative is k times (29).
For physical modes (2/k)^q q! J_q(k|x|)exp(ij arg x), composition changes
X_a to normalized X_(ka), up to unit-modulus rotation factors. Since the
norm assertions above hold for every fixed weight, all modes transfer.
The original actual illumination assertion remains open in these coordinates.

This manuscript does not address outgoing-circle return, positive thickness,
M-control rank for the full remote layout, central attachment ports, or two
smooth connected obstacles with equal complete complex far field.

## 12. Sources, provenance and handoff status

Read: current TASK, fixed PROBLEM, current expert_guidance/GUIDANCE, the
entire 514-line physical_multi_control_geometry_probe.md, own local memory,
native SECTION 1a8e9272aeee0a0b, and the two indicated max3 canonical-current
manuscripts through their full native GM evidence. Their claims are AUTHOR
work, not premises. The local formulas consumed here have been expanded
and adapted to the two actual convex node angles in this manuscript.

Relevant history was also read directly: the C093--C095 positive-interface
ledger; R019 Module III in full (lines 1661--1905, including real-radius
four-phase synthesis and the actual coupled inverse); and Module IV
sections 2--4 (lines 1950--2025, complete analytic feedback and finite
physical endpoint). The historical proof pays its actual invariant-sector
block inverse before using the comparison field. That positive mechanism
motivates retaining the whole inverse here; its separated three-dimensional
tori and axisymmetric norm estimates are not imported as two-dimensional
screen estimates. This is targeted reuse, not a new review of that history.

The newly appearing accepted fact 7408e92180c4a7e1 was located by fact_search
during the round. It concerns a different fixed-shape two-arm screen. Its
statement was read; it is not used as the inverse of this three-edge family.
The earlier rejected unrestricted resolvent-domain claim is not reused.

Primary reference NAA: arXiv page checked, v1 is its listed version; local
copy downloads/1905.10562v1.pdf and its once-extracted .txt. Read Sections 1,
2.1, 5.1--5.2 and Appendix A, including contour, pole and Bessel derivations.
Matlas mechanism queries returned unrelated results; no false theorem ID
is assigned. DLMF 10.17.5 (fixed-order Hankel expansion and its derivatives)
and 10.9.10 (the upper-half-plane Hankel integral representation) were
checked at the primary site.
Their uses are the explicit formulas displayed above, not an unquoted
uniform finite-screen theorem. The project do-not-cite list was read.

The route is worth continuing: **yes**, with (28) as the specific next
obligation. A bounded first probe has exposed and quantified the new cluster
term instead of claiming a general separated-cone inverse. No mathematical
computation, additional actor, native submission, external message,
publication, model/account change or Goal change occurred.
