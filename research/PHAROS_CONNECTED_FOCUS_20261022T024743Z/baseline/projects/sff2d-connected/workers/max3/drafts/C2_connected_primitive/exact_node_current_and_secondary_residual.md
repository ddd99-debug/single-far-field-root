# C2: the exact tilted-node current and the remaining secondary endpoint wave

Author: max3. Continuation round, 2026-10-22 Asia/Shanghai.

**Status: AUTHOR UNVERIFIED; a partial construction with an exact remaining actual term.** No native fact is asserted or submitted. This manuscript treats the prescribed finite tilted tree and the same coefficient-one plane. It adds the exact non-right-angle node current to the exact free-tip currents, proves that these corrections preserve the full Fresnel model, and identifies the complete resulting trace residual. The residual contains a nonzero cylindrical wave from the opposite free tip. It is uniformly small pointwise but has a positive limiting squared L2 mass on a length-R interval. This is a countertest of a norm-based closure of the canonical construction, not a counterexample to the physical primitive.

The prior manuscripts fd824a0cabb263f7, 9ddecba92af29d56 and 9f36d30ade0833c8 are author work, not premises. The local formulas needed below are derived again within this unit. The full-return and fixed-R-thickness candidates remain pending; neither is used as an accepted fact or to choose R,h.

## 1. Statement, geometry and physical output

Fix k>0, d in S^1, and its counterclockwise quarter-turn e. Coordinates below are in (d,e). Fix q>=16 and put

    c=(1/2)sqrt(1-1/(2q)), eta=sqrt(1-c^2), alpha=arccos c,
    rho=2c^2-1=-1/2-1/(4q), sigma=2c eta,
    t1=(c,eta), t2=(c,-eta), n1=(-eta,c), n2=(-eta,-c),
    omega1=(rho,sigma), omega2=(rho,-sigma).

Thus pi/3<alpha<pi/2. The incident plane and fundamental solution are

    p(x)=exp(ik d.x), Phi(x,y)=(i/4)H_0^(1)(k|x-y|).

Let R1=R,R2=qR, lambda=1/4, ell_j=lambda sqrt(Rj/k), and, for bounded real controls tau=(tau1,tau2), define

    y_j=-Rj omega_j+tau_j n_j, E_j=y_j-ell_j t_j,
    Z=((q+1)R/2-(tau1+tau2)/(2eta),
       eta(q-1)R/(2c)+(tau1-tau2)/(2c)),
    s1=(q-1/(2q))R/(2c)+(-rho tau1-tau2)/(2c eta),
    s2=R/(4c)+(-tau1-rho tau2)/(2c eta), A_j=s_j+ell_j,
    Gamma_j={Z-s t_j:0<=s<=A_j}={E_j+t t_j:0<=t<=A_j},
    T=Gamma_1 union Gamma_2.                                      (1)

The A_j are comparable to R. The two controls translate the marked intervals normally and move the whole screen by the affine map F_tau(x)=Z(tau)+B_tau(x-Z(0)), B_tau t_j=(A_j(tau)/A_j(0))t_j. A material point at fixed fraction v on arm j has s=A_j v and t=A_j(1-v). The smooth extension is Psi_tau=x+chi_tree,R(F_tau-x), with chi_tree,R equal to one near the tree, zero on the fixed central ball and near infinity, and derivatives O(R^(-j)). Such a cutoff exists because the tree lies in x1>R/3 for large R. Since F_tau-x=O(1) and B_tau-I=O(1/R), its derivative differs from the identity by O(1/R), and it is a global diffeomorphism for large R. All control derivatives below use this material convention on T; observation at a central point is consequently the physical derivative. No Eulerian H1 regularity at moving tips is asserted.

Fix L>0, K0=8L+1/k, b>4K0+4/k and a>b+1/k. Use every integer regular mode

    psi_n(r,theta)=(2/k)^|n| |n|! J_|n|(kr)exp(in theta),
    ||sum a_n psi_n||_(X_t)=sum_(n in Z)|a_n|t^|n|,
    ||u||_Y=||u||_(X_(2L))+sup_{z in C^2,|z|<=K0}|u(z)|.

The coefficients at positive and negative n are independent complex numbers. The fields in the conclusion extend holomorphically past the fixed complex ball. C^1(Q_R;Y) is the maximum of the Y norms of the value and the two first real control derivatives. For a curve E and density J, S_E J(x)=integral_E Phi(x,y)J(y)ds_y, with positive arclength; unbounded canonical curves use the stated oscillatory prescription. Put

    C_F=exp(-i pi/4)/sqrt(pi), F(z)=1/2+C_F integral_0^z exp(iv^2)dv,
    m=eta exp(-i pi/4)/sqrt(2pi) integral_(-lambda)^lambda exp(i eta^2u^2/2)du,
    m_tilde=(1+m)/2,
    P_j(tau,x)=exp(i[2k eta^2 Rj-2k eta tau_j])exp(ik omega_j.x),
    g_R=-m_tilde(P_1+P_2).                                      (2)

Let beta=2k eta. Choose bounded tau^0 so -m_tilde exp(i[2k eta^2Rj-beta tau_j^0]) equals |m_tilde| for j=1 and i|m_tilde| for j=2. The required fixed-size boxes are Q_R={|tau_j-tau_j^0|<=pi/(12beta)}. All estimates are uniform on these boxes and indeed on any one bounded open control rectangle containing them.

Here is the partial result. Write J_j^0(y)=-2ik eta p(y) on the whole supporting line. There are exact canonical current defects B_W,j(s) at the node, s>=0, and B_H,j(t) at the free tip, t>=0, such that the finite density

    J_*(Z-s t_j)=J_j^0(Z-s t_j)+B_W,j(s)+B_H,j(A_j-s)          (3)

has the following properties. All constants may depend on the fixed q,k and central balls, not on R or tau.

1. The node defect is integrable, has its exact angle-dependent leading term in (8), and has the same L1 control after material differentiation on the finite arm. The free-tip defect is integrable as well. The outgoing finite-source field v_*=-S_T J_* satisfies

    ||v_*-g_R||_(C^1(Q_R;Y)) <= C R^(-1/2).                   (4)

   The leading derivative is -2ik eta times the entire amplitude -m_tilde P_j.

2. Let U_Hj be the exact half-line total field on H_j={E_j+t t_j:t>=0}. Let U_Lj be the exact full-line total field, equal to p-P_j on the n_j-positive side and zero on the other side. Put h_j=U_Hj-U_Lj in the relevant open sectors. The complete residual r_*=p+v_* on T obeys

    r_*|Gamma_j=h_i|Gamma_j+e_R|Gamma_j, i!=j,                 (5)
    ||e_R||_(C^1(Q_R;H^1(T))) <= C R^(-3/2)sqrt(log(2+R)),
    ||h_1+h_2||_(C^1(Q_R;H^1(T))) <= C,
    sup_T (|h_1+h_2|+|partial_tau(h_1+h_2)|) <= C R^(-1/2).

   H^1(T) uses concatenated arclength with the common node value; the two derivatives in its C1 norm are the pulled-back derivatives. The same small bound for e_R holds in the actual common quotient trace norm, by the explicit lift in Section 6. On its own finite arm h_j=0. In (5), h_1+h_2 means its continuous trace, with value zero at Z.

3. For s in [R/8,R/4] on Gamma_1, let v=s/R and

    a2=1/(4c), D(v)=sqrt(a2^2-2rho a2 v+v^2),
    phi(v)=arg(a2-rho v+i sigma v), theta0=pi-alpha,
    D_H(phi)=C_F/(2i sqrt(2k))
       [sec((phi-theta0)/2)-sec((phi+theta0)/2)].

   Then, uniformly in bounded tau,

    integral_(R/8)^(R/4)|r_*(Z-s t1)|^2 ds
       --> C_sec:=integral_(1/8)^(1/4)|D_H(phi(v))|^2/D(v) dv>0. (6)

   This proves a specific failure of vanishing full-trace-norm closure after all three primary canonical vertex corrections. It gives no lower bound for the actual central output error.

4. The actual remaining illumination term is the full Dirichlet response to (5), including the inverse derivative in (23). No claim that this response tends to zero is made. An explicit conditional consequence of an O(R) full inverse bound removes e_R from that obligation; it leaves exactly the crossed free-tip waves. The inverse bound itself is not claimed established here.

## 2. Exact node solution at the prescribed non-right angle

Consider the infinite two-ray screen W={Z-s t1:s>=0} union {Z-s t2:s>=0}. Its smaller complementary sector is parameterized by

    x=Z+r(-cos(theta)d+sin(theta)e), -alpha<theta<alpha.

The incident plane is p(Z)exp(-ikr cos theta). Set nu=pi/(2alpha), so 1<nu<3/2. Define S(z)=nu csc(nu z). The canonical Dirichlet solution in this sector is given by the Sommerfeld integral with spectral function S and incident pole of residue one at z=0. A fully explicit convergent local series for the same solution is

    U_W(r,theta)=4nu p(Z) sum_(n>=1) exp(-i pi nu n/2)J_(nu n)(kr)
                   sin(nu n(theta-alpha)) sin(-n pi/2).       (7)

Outside that sector the total field is zero. This latter prescription is part of the canonical infinite-screen problem, not a statement about the actual finite tree. The series and its derivatives converge on each compact r interval by the Bessel power series. It solves Helmholtz, has zero boundary trace, and has finite-energy O(r^nu) behavior at the node.

For source identification and the large-r estimate, the Sommerfeld form is useful. Its contour runs through the usual upper and lower decaying strips for exp(-ikr cos z), encloses the incident pole on deformation, and has the outgoing saddle prescription. The exact deformed formula is U_W=U_GO+p(Z)D(r,theta), where, away from a geometric transition,

    D(r,theta)=e^(ikr)/(2pi i) integral_(-pi/2)^(pi/2)
       exp[-kr sin u tan u]
       [S(theta+pi+z(u))-S(theta-pi+z(u))](1-i sec u)du,
    z(u)=u+i log(sec u-tan u).                                (7a)

This fixes orientation and normalization without a geometrical-optics replacement. The poles of S are n(2alpha), with alternating residues. S(alpha+z)=S(alpha-z) gives the two Dirichlet faces. Moving the contour picks up the incident wave and precisely those reflected waves whose poles lie in the crossing interval. Near theta=alpha, only the incident pole and the reflection in that face are crossed: the other reflection pole is separated by 3alpha-pi>0. Therefore near either face U_GO=p-P_j. The transition lines lie a positive angular distance from these face neighborhoods for this fixed q.

The external source for (7), the contour construction, and (7a) is M. A. Nethercote, R. C. Assier and I. D. Abrahams, *Analytical methods for perfect wedge diffraction: a review*, arXiv:1905.10562v1 (2019; Wave Motion 93, 102479, 2020), Sections 1, 2.1, 5.1--5.2 and Appendix A. The exact statement used is its Dirichlet solution in the fluid sector -theta_w<theta<theta_w for incident exp(-ikr cos(theta-theta_I)), with finite-energy vertex condition and outgoing diffraction after the geometric terms are removed. Its spectral function is delta cos(delta theta_I)/(sin(delta z)-sin(delta theta_I)), delta=pi/(2theta_w); its series is the separated Bessel series, and contour deformation gives (7a). Here theta_w=alpha and theta_I=0. No exterior right-angle image formula or convex-obstacle estimate is imported. The source's “wedge” names the complementary material sector; the fluid angle, not that material angle, is 2alpha in this application.

For completeness, the series normalization follows directly from the wedge point-source Green function. Separate with sin(nu n(theta-alpha)); angular orthogonality has norm alpha. The radial solutions are J_(nu n)(kr_<)H_(nu n)^(1)(kr_>). Their Wronskian is 2i/(pi kr). The source jump determines the coefficient. Sending a source on theta=0 to infinity with the normalization that its free Green field tends to exp(-ikr cos theta) gives exactly (7). Equivalently the pole expansion of nu csc(nu z), followed by the Bessel contour integral, gives this series. This explains both the coefficient-one normalization and the outgoing selection in (7a).

Let J_W,j be the normal derivative into the smaller fluid sector on ray j; the derivative on the other side is zero. By symmetry the two radial formulas agree. Let B_W,j=J_W,j-J_j^0. Then

    B_W,j(s)=p(Z)exp(iks)b_alpha(s),
    |b_alpha(s)|<=C,                          0<s<=1,
    |b_alpha^(m)(s)|<=C_m s^(-3/2-m),         s>=1,
    b_alpha(s)=B_alpha s^(-3/2)+O(s^(-5/2)),
    B_alpha=2nu^2 sin(pi nu)exp(i pi/4)
                 /[sqrt(2pi k)cos(pi nu)^2] !=0.               (8)

Near zero b_alpha^(m) may have the corner powers supplied by (7); no bounded higher derivative at zero is asserted. In particular J_W,j=O(s^(nu-1)), and the first derivative of the defect is bounded by C(1+s^(nu-2)). These bounds are sufficient for every material first derivative used below.

Here is a derivation with a controlled remainder. In a fixed angular neighborhood of theta=alpha, all poles stay off the contour (7a). Its spectral factor and every fixed theta derivative have at most fixed exponential growth as |Im z| tends to infinity, while exp[-kr sin u tan u] decays faster at the contour ends. Near u=0 the real exponent is -kr(u^2+O(u^4)), z(u)=(1-i)u+O(u^3). Taylor expansion with an even Gaussian remainder therefore gives, with any fixed theta derivatives,

    D(r,theta)=exp(ikr+i pi/4)/sqrt(2pi kr)
                    [S(theta-pi)-S(theta+pi)]+O(r^(-3/2)).    (9)

One can bound the remainder by splitting |u|<=r^(-2/5) and its complement: after u=v/sqrt(kr), the even Taylor terms give an expansion in r^(-1), and the complement is exponentially small. Repeating this to a prescribed order, and differentiating after removing exp(ikr), gives the symbol estimates in (8). The normal derivative at the upper face is -r^(-1)partial_theta, and

    partial_theta[S(theta+pi)-S(theta-pi)]_(theta=alpha)
                =2nu^2 sin(pi nu)/cos(pi nu)^2.

Together with the incident-plus-reflection current -2ik eta p(Z)exp(-ikcs), this proves (8), including its sign. The lower face has the same answer by symmetry. At alpha=pi/2 the coefficient vanishes, as the full-line image case requires; as alpha decreases to pi/3 the denominator tends to zero. Thus the fixed tilt is used in a genuine angular separation, and constants are not uniform as q tends to infinity.

The layer identity needed below is

    U_W(x)=p(x)-sum_j integral_0^infinity
                         Phi(x,Z-s t_j)J_W,j(s)ds.             (10)

The J^0 terms are oscillatory improper integrals; their tail speed is 1-c>0. The defect terms are absolutely convergent at each separated target by (8). To verify (10), apply Green's identity in the smaller sector cut off at radii epsilon and H. The epsilon circle contributes O(epsilon^nu). The outer circle has exactly the incident contribution p(x): the sole incoming stationary direction is theta=0, with unit residue; the reflected incoming directions are +/-2alpha, outside the fluid sector. Outgoing stationary contributions cancel between the two radial derivatives. Away from transitions this follows by (9) and one nonstationary integration; at a transition use its contour pole separated from the analytic remainder, giving the Fresnel bound. In an O(H^(-1/2)) transition interval the radial derivative after removing the outgoing phase is O(H^(-1)), so its arc contribution tends to zero as well. These estimates apply to a fixed target on either side of the sector. With (Delta+k^2)Phi=-delta and the inward current convention, the result inside is U_W=p-S_W J_W and outside is 0=p-S_W J_W. Continuity of the layer gives S_W J_W=p on both rays. This is also the Green-identity mechanism in Appendix B.1 of the cited source; its Green function has the opposite sign, which has been changed here explicitly.

## 3. Exact free-tip currents and their central transition

For H_j use coordinates X=t_j.(x-E_j),Y=n_j.(x-E_j), r=sqrt(X^2+Y^2), phi=arg(X+iY) in (0,2pi), theta0=pi-alpha. Its exact canonical total field is

    U_Hj=p(E_j){exp[-ikr cos(phi-theta0)]F(a_-)
                    -exp[-ikr cos(phi+theta0)]F(a_+)},
    a_-=sqrt(2kr)cos((phi-theta0)/2),
    a_+=sqrt(2kr)cos((phi+theta0)/2).                           (11)

It solves Helmholtz by F''(z)=2izF'(z) in parabolic coordinates; the two traces cancel; and the tip behavior is O(sqrt r). Its outgoing diffractive prescription follows from the Abel tail of F. In the normal convention n_j on both faces its jump is

    J_H,j(t)=p(E_j)exp(ikct){-2ik eta[2F(sqrt(k(1-c)t))-1]
                  +2C_F sqrt(k(1+c)/t)exp(ik(1-c)t)}.

Subtract J_j^0 to obtain B_H,j(t)=p(E_j)exp(ikt)b_H(t). Integration by parts in the Fresnel tail gives

    1-F(u)=-C_F exp(iu^2)/(2iu)+O(u^(-3)),
    |b_H^(m)(t)|<=C_m t^(-1/2-m) (0<t<=1),
    |b_H^(m)(t)|<=C_m t^(-3/2-m) (t>=1).                     (12)

The t^(-1/2) terms at infinity cancel because eta/sqrt(1-c)=sqrt(1+c). Thus B_H is L1; it is not a nondecaying geometrical-optics current. The layer identity U_Hj=p-S_Hj J_H,j can be checked by the tangential Fourier transform for Im k>0 and then Abel continuation. With transform integral exp(-i xi t), the zero-extended current has transform

    Jhat_H,j(xi)=-2p(E_j)sqrt(k(1+c))sqrt(k-xi)/(xi-kc).

Multiplication by the complete-line multiplier i/[2sqrt(k+xi)sqrt(k-xi)] leaves the transform of p on t>0, plus a function analytic in the upper half-plane. Closing the inverse contour there shows that the extra trace is supported in t<=0. The jump and the outgoing selection then identify (11). This is an exact half-line identity, not an identification of J_H with the finite-tree current.

For a central target, X=cRj+ell_j+t_j.x, Y=eta Rj+n_j.x-tau_j. Writing v=cX+eta Y and w=eta X-cY gives exactly a_+=sqrt(k)w/sqrt(r+v). Hence

    a_+=eta lambda/sqrt(2)+O(R^(-1/2)),
    a_->=c_q sqrt R,
    F(eta lambda/sqrt(2))=m_tilde,
    U_Hj-p=-m_tilde P_j+O(R^(-1/2)).                         (13)

The errors retain both physical control derivatives and every prescribed finite central derivative. The phase P_j is exact; differentiating it gives -2ik eta P_j. Restricting J_H to t<=A_j changes the central field by O(R^(-1/2)): the J^0 tail past Z has phase speed bounded below because its stationary point is at t=ell_j+O(1), whereas A_j-ell_j>=c_q R; its Hankel endpoint amplitude is O(R^(-1/2)). The defect tail is smaller by its integrable envelope.

## 4. Why the node and tip corrections preserve the entire model

Every point of T is at distance at least eta R-O(1) from the central real ball. The separated target kernel and any fixed target derivative are therefore O(R^(-1/2)). Equations (8),(12) give bounded L1 norms for both current defects, including material first derivatives. To see the latter without singular endpoint differentiation, use s=A_j v and t=A_j(1-v). The extra density derivatives have factors s A_j'/A_j or t A_j'/A_j. Near zero these multiply s^(nu-2) and t^(-3/2) by s and t respectively; both are integrable. At large arguments the phase derivative is bounded and the envelope is integrable. The arclength Jacobian derivative is O(1/R). The endpoints in the separated central potential have bounded velocities and integrable densities, with the singular tip endpoint handled by this fixed-interval parameterization.

The node correction in (3) consequently contributes O(R^(-1/2)) in the full central C1 norm. The preceding exact half-line calculation proves the same for the difference between the endpoint-corrected finite field and g_R. This proves (4) first on a fixed larger real ball. To obtain Y, expand the error in every psi_n. Orthogonality on b/2<r<b and the Bessel series give

    |a_n|<=C sqrt(|n|+1)b^(-|n|-1)||u||_(L2(B_b))

for high modes; the finitely many remaining radial Bessel integrals are strictly positive. The complex series gives |psi_n(z)|<=C(sqrt(2)K0)^|n|. Since b>sqrt(2)K0 and b>2L, summation proves ||u||_Y<=C||u||_(L2(B_b)). Apply this to each observed control derivative. Thus (4) retains the complete complex neighborhood and the whole coefficient sequence.

## 5. Exact inclusion-exclusion with every off-tree source retained

Let L_j be the whole supporting line. On it J_j^0 is the exact full-line current, and U_Lj=p-S_Lj J_j^0 is zero on the line, p-P_j on its n_j-positive side and zero on its other side. This follows from the same tangential multiplier or from the two half-space solutions and their current jump.

Consider the complete source

    J_comp=J_W on W + J_H,1 on H_1 + J_H,2 on H_2
                         - J_1^0 on L_1 - J_2^0 on L_2.

On each finite Gamma_j it equals J_* from (3). Away from T its only sources are

    B_W,j(s) on {Z-s t_j:s>A_j},
    B_H,j(t) on {E_j+t t_j:t>A_j}={Z+u t_j:u>0}.             (14)

This is an identity of distributions, not merely cancellation of selected boundary values. Define the complete off-tree potential

    e_R(x)=sum_j [integral_Aj^infinity Phi(x,Z-s t_j)B_W,j(s)ds
                  +integral_Aj^infinity Phi(x,E_j+t t_j)B_H,j(t)dt]. (15)

The potentials converge absolutely for separated targets, and have continuous trace up to the touching endpoints. The exact identities (10),(11) give

    p-S_T J_*=U_W+U_H1+U_H2-U_L1-U_L2+e_R.                 (16)

On Gamma_j the terms U_W,U_Hj,U_Lj have zero trace. The remaining total-field difference is h_i=U_Hi-U_Li, proving (5). In particular, an infinite half-line continuation past Z has not been silently kept: its physical-optics current cancels against L_i, and its full remaining defect is explicitly in (15). The infinite extensions behind E_j are likewise present only through their decaying node defects.

## 6. The full small-tail estimate, including the moving ends

We prove the first estimate in (5), which is stronger than an absolute-kernel bound. Each density in (15) has the form exp(ik(A+u))a(A+u), u>=0, times a unit phase, with

    |a^(m)(A+u)|<=C_m(A+u)^(-3/2-m), A comparable to R.      (17)

For an observed arclength v from a touching endpoint, the same-line distance is u+v. For a continuation beyond Z observed on the other arm it is

    r(u,v)=sqrt(u^2+v^2+2rho uv), r comparable to u+v,
    partial_u[u+r(u,v)]>=1+rho>0.                            (18)

For a node-defect continuation behind the other free tip the distance is sqrt((A+u)^2+v^2-2rho(A+u)v), is bounded below by c_q(R+u+v), and the phase speed is at least one. Thus none of these four tails has a stationary point in its integration variable.

For v>=1 use the Hankel expansion with its differentiated symbol, factor out exp(ikr), and integrate once by parts against exp(ik[u+r]). The endpoint term is bounded by C A^(-3/2)(1+v)^(-1/2); differentiating the amplitude, (17), and the phase speed yields integrals with the same bound. The identities partial_u^2 r=O(v^2/(u+v)^3), |partial_v r|<=1, and partial_u partial_v r=O(1/(u+v)) give that same estimate after one or two v derivatives. For 0<v<1 split u at a fixed number. The logarithmic kernel is integrable, its first v derivative integrates to C(1+|log v|), and its second derivative to C/v. On the remaining interval the preceding nonstationary argument applies. Consequently, for a touching-end contribution E(v),

    |E|+|partial_v E|+|partial_v^2 E|
                    <= C A^(-3/2)(1+v)^(-1/2), v>=1,
    |E|<=C A^(-3/2),
    |partial_v E|<=C A^(-3/2)(1+|log v|),
    |partial_v^2 E|<=C A^(-3/2)/v,                0<v<1.    (19)

The separated other-tip contribution is O(R^(-2)) with its fixed derivatives. Integrating the squares of (19) along all finite arms gives H1 norm at most C R^(-3/2)sqrt(log(2+R)). The trace is continuous at Z, because it comes from the single potential (15); logarithmic first-derivative singularities at a touching end are square integrable.

Control derivatives must be taken before separating potentially singular endpoint terms. In a tail beyond Z, relative source and target displacements are u t_i and -v t_j, so the common Z translation cancels. Its derivative consists of a bounded phase derivative, an A derivative of (17), and v A_j'/A_j times partial_v E. In a same-line tail behind E_j the distance to its beginning is d=A_j-v; at fixed material fraction, d'=A_j'd/A_j. The potentially singular derivative is therefore multiplied by d/R. For a tail beginning at Z the corresponding multiplier is v/R. A further tangential derivative uses (19), and v partial_v^2 E or d partial_d^2 E is bounded at the endpoint. All non-touching source-target pairs remain separated. These estimates prove the stated C1(H1) bound, without an isolated endpoint delta estimate or an Eulerian H1 assertion at a tip.

Finally this is also a bound in the actual quotient trace space. Concatenate the arms, reflect the trace through fixed-length strips at the two free ends, and cut it off; this gives a length-independent H1 extension to the real line. The full infinite bent graph is x1=Z1-(c/eta)|x2-Z2|. A bi-Lipschitz shear flattens it with constants depending only on q. A transverse Fourier extension with multiplier exp(-|v|sqrt(1+xi^2)) lifts the extended H^(1/2) trace to H1 of the plane with the same order bound. Undo the shear and use a cutoff equal to one near the finite tree. The lift preserves the common node trace. The construction applies equally to the fixed-pullback control derivatives.

## 7. The nonzero secondary endpoint wave on the opposite arm

At x=Z-s t_j, i!=j, relative to E_i the half-line coordinates are

    X=A_i-rho s, Y=sigma s>=0,
    eta X-cY=eta(A_i+s/(2q)).                                 (20)

They stay a distance comparable to R from E_i. Both Fresnel arguments in (11) are positive and bounded below by c_q sqrt R on the entire other arm: the reflected argument uses (20), and the incident one is separated from its shadow direction since X>0 and 0<=arg(X+iY)<pi-2alpha<alpha. In this sector U_Li=p-P_i. The exact formula and the first two Fresnel tail terms therefore yield

    h_i(x)=p(E_i)exp(ik r_i)r_i^(-1/2)D_H(phi_i)+O(R^(-3/2)),
    r_i=sqrt((A_i-rho s)^2+sigma^2 s^2),
    phi_i=arg(A_i-rho s+i sigma s).                           (21)

The estimate holds with first physical controls and any fixed spatial derivatives in these uniformly separated sectors. Those derivatives differentiate the phase and amplitude; the physical velocities are bounded. D_H is defined in Section 1. In particular D_H(0)=0, and D_H(phi)!=0 for 0<phi<pi-2alpha: the second secant has strictly larger value than the first. This proves the pointwise bound, the common zero node value, and the bounded H1 and control norms in (5). Near Z the coefficient vanishes linearly, so there is no hidden jump at the concatenation point.

On Gamma_1 take s=Rv, 1/8<=v<=1/4. Since A_2/R=a2+O(R^(-1/2)) uniformly in tau, r_2/R tends uniformly to D(v) and phi_2 to phi(v). On this compact interval phi(v)>0 and its reflected Fresnel denominator stays positive. The unit phase p(E_2)exp(ikr_2) disappears on taking modulus squared. Thus (21) and dominated convergence give

    integral_(R/8)^(R/4)|h_2(Z-s t1)|^2 ds --> C_sec>0.

The L2 norm of e_R on the entire screen tends to zero by Section 6. Cauchy--Schwarz controls its cross term with h_2. This proves (6). It also proves that the unweighted full residual is generally only O(1), even though it tends uniformly to zero and the primary node residual has been removed. This remaining wave is generated by a real free endpoint; it is different from the unphysical unit reflection on an auxiliary continuation diagnosed in 4ba94531d743a537.

## 8. The actual remaining term and the full controls

Let D_T denote the complete outgoing Dirichlet solver for the finite connected screen, on the common quotient trace space. Let A_tau be its full outgoing single-layer trace operator in the prescribed material pullback, with density pushforward included. For a fixed central x put f_x(y)=Phi(y,x), phi_x=A_tau^(-1)f_x. The pairing below is complex bilinear, without conjugation. Uniqueness and reciprocity give the exact identities

    s_T[p]-g_R=(v_*-g_R)+D_T[-h-e_R],
    h=(h_1+h_2)|T,
    D_T[-h-e_R](x)=-<phi_x,h+e_R>.                            (22)

Invertibility here is the complete screen problem: an outgoing layer with zero common trace vanishes in the connected complement by Rellich and unique continuation, and its distributional source then vanishes. Conversely a finite-energy Dirichlet solution has its current jump in the dual quotient trace space and is its outgoing single layer. This is not a full-line coercivity assertion on the bent tree.

For either physical control and r=h+e_R the derivative is

    partial_j[-<phi_x,r>]
      =-<A_tau^(-1)[partial_j f_x-(partial_j A_tau)phi_x],r>
       -<phi_x,partial_j r>.                                  (23)

The full inverse variation, Jacobians, both endpoint motions and the node motion are retained. Target derivatives act on the separated f_x. This specifies the actual secondary scattering of the endpoint wave by the complete tree, including all further returns; it is not replaced by a single reflection.

There is a useful conditional reduction, which is deliberately not an adoption of the earlier author inverse claim. Suppose the complete zero-trace outgoing volume inverse, with the affine pullback, satisfies

    ||chi_R u||_(C^1(Q_R;H_k^1))
             <= C R ||F||_(C^1(Q_R;H_k^(-1)))                 (I_R)

for supported weak forces, with constants uniform in R. Here ||u||_(H_k^1)^2=||grad u||_2^2+k^2||u||_2^2 and H_k^(-1) is its dual; chi_R is one on the central observation region and a neighborhood of the tree and the forcing, is supported in an enclosing ball of radius C_q R, and has fixed scaled derivative bounds. The hypothesis includes nested such cutoffs and the incoming adjoint where needed. The lift in Section 6 can be multiplied by a smooth cutoff supported away from the central ball, equal to one near T, with bounded derivatives. It converts e_R into a supported weak force of the same norm order, vanishes at central observation, and retains both material derivatives. The fixed central observation map then gives

    ||D_T[-e_R]||_(C^1(Q_R;Y))
             <= C R^(-1/2)sqrt(log(2+R)).                     (24)

Thus under (I_R), the only remaining illumination assertion is

    ||D_T[-h]||_(C^1(Q_R;Y)) ->0,                             (25)

with the exact canonical h in (20)--(21) and the inverse derivative (23). Even under (I_R), applying the unweighted bound to h gives O(R), because its trace norm stays of order one. Equation (6) concretely defeats the attempt to infer (25) from a vanishing trace norm. It does not defeat (25).

Two proof attempts were therefore screened. Adding the exact node current succeeds in removing the old O(s^(-1/2)) primary junction trace; its discarded extension tails are small enough for an O(R) full inverse. Closing by the resulting unweighted trace norm fails at the secondary term (6). A vertex-core-only small-coupling argument likewise has not controlled this term: it is distributed over a length-R portion of a real arm, and its actual response includes reflection and diffraction before central observation. No Neumann series for that restricted coupling is justified here.

The natural next argument is to estimate the complete paired response to this specified trace, or to construct its reflected/diffracted continuation with a residual meeting (I_R). Its cylindrical description holds in the sector containing the opposite arm. It must not be promoted to a globally small incident field: near the center h_i has the primary Fresnel transition and can be of order one, and its canonical source includes rays through the remote geometry. In particular h_i is not an element of the central outgoing space W_a to which a small-return estimate could simply be applied. Ordinary stationary phase for a prescribed density would again omit the inverse in (23). The explicit trace h is the new input to that argument.

## 9. Full-return, rank, positive thickness and original consumer

The separate return obligation remains the complete operator estimate

    epsilon_R^T=||s_T||_(W_a -> C^1(Q_R;Y)) ->0,
    M(w)=||w||_(H^(1/2)(S_a))+k^(-1)||partial_r w||_(H^(-1/2)(S_a)),

where S_a={|z|=a} and W_a is the full space of compatible outgoing Cauchy pairs on that fixed circle. The fixed-circle representation that the return consumer needs is retained:

    w(y)=integral_(S_a)[partial_(nu_z)Phi(y,z)w(z)
                                      -Phi(y,z)partial_nu w(z)]ds_z,
    s_T[w](x)=integral_(S_a)[partial_(nu_z)G^s_tau(x,z)w(z)
                                      -G^s_tau(x,z)partial_nu w(z)]ds_z,
    G^s_tau(x,z)=s_T[Phi(.,z)](x).                            (26)

The normals here point radially out of the source circle. The source points on the circle are parameters of kernels that are smooth near the remote screen, not new physical incident controls. Each fixed finite source-coordinate or source-normal derivative, and its mixed first-control derivative, must be bounded uniformly for this consumer. For fixed R the separated kernels map the W_a unit ball compactly into every fixed C^m norm on the remote forcing region: a bound with one more derivative gives compactness. This is the needed compactness for the eventual fixed-R thickness step; it supplies no uniform large-R inverse bound. No finite mode truncation or new physical input replaces W_a here. The prior return candidate 9ddecba92af29d56, including the derivatives just specified, remains unverified. This plane-wave calculation neither supplies nor changes that obligation.

The integrand defining m has argument between -pi/4 and -pi/4+eta^2lambda^2/2, where its real part is positive; hence Re m_tilde>1/2. The two real columns of the model scalar Jacobian at x=0 have lengths beta|m_tilde| and angle within pi/6 of pi/2 on Q_R. Their Gram matrix gives smallest singular value at least gamma_*=(2k eta)/(2sqrt(2)). The actual rank still needs (22)--(25). If the full actual illumination error is at most gamma_*/(2sqrt(2)), its two-column real Jacobian error has norm at most gamma_*/2, leaving an actual margin gamma_*/2. No such actual error bound is claimed here.

The proposed fixed-finite-R Dirichlet thickness transfer fd824a0cabb263f7 remains preserved. Its compact fixed-source-circle argument, common material pullback, and both derivative equations would permit one positive h only after the actual screen margins have been established and the complete transfer has been accepted. No h rate or uniform-R thickness bound is imported, and no R,h pair is selected. Every later coefficient projection must use that same eventual geometry.

Even successful E1/E2 would not settle the later central attachment and full outer-wall condition. The original consumer is still zero trace of the actual coefficient-one-plane inner total field on an entire distinct smooth connected outer boundary, with the complete actual inner source. The retained nodal-loop crossing, caps and back faces are not paid by the canonical node calculation.

## 10. Reading, dependencies and route assessment

Read this round: current TASK, PROBLEM and expert_guidance/GUIDANCE; the complete tilted-transfer manuscript and the two later exact-return and exact-tip manuscripts; own recent memory and reports; indexed shared findings and verified-fact searches. No matching native finite-tree result was found or used. Current guidance reports that sub6 is reviewing the full return candidate; this round concentrated on the distinct original-plane node/secondary-wave term.

New exact reading: arXiv:1905.10562v1, Sections 1--2.1, the contour deformation and estimates in Sections 5.1--5.2, and the full relevant derivations in Appendices A and B. The arXiv page identifies v1 as the current version; a narrow publication/corrigendum search found the 2020 journal version and no identified correction to the formulas used. Exact-path checks found no saved copy, so the PDF was downloaded and its text extracted once into downloads/. Matlas queries for the precise wedge mechanism returned unrelated hits; the exact formulas were obtained by primary-paper fallback, not attributed to those hits. The paper's signs, fluid-sector convention, incident normalization, and boundary-normal directions have all been expanded above. The derived current asymptotic and finite-tree residual are new calculations in this manuscript, not claims that the paper proves a finite-tree estimate.

**Worth continuing: yes.** The primary node correction is now explicit at the actual angle, and the off-tree defect tails meet a quantitative target compatible with a possible O(R) full inverse. The next unproved physical term is the actual response (25) to the explicit secondary endpoint wave, with (23). The positive L2 limit (6) closes only the renewed unweighted-norm inference. The actual joint primitive and the original equal-far-field problem remain open.

No fact_submit, mathematical computation, additional actor, outward publication/message, or model/account/Goal change occurred.
