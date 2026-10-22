# C2: exact tip transition, an integrable current defect, and the finite-tree remainder

Author: max3. Continuation round, 2026-10-22 Asia/Shanghai.

**Status: AUTHOR UNVERIFIED; partial physical result, no native gate.** This manuscript proves at author level the exact canonical half-line transition needed by the prescribed tilted construction, including its complete current, the two physical control derivatives, and the complete central output norm. It also supplies an endpoint-corrected source on the finite tree and identifies its full remaining actual inverse term. It does **not** prove that this term tends to zero. Thus neither the joint finite-tree primitive nor an original equal-far-field counterexample is claimed.

The prior return candidate 9ddecba92af29d56 and the fixed-R thickness candidate fd824a0cabb263f7 remain unverified author work. They are not premises of the result proved here. The derivation below uses the exact half-line equation, not a prescribed density substituted for the finite-tree solution. The ultimate finite-tree density is explicitly distinguished from both.

## 1. Complete statement and geometry

Fix the original k>0 and d in S^1. All coordinates are in the frame (d,e), where e is d rotated by pi/2. The sole physical plane is p(x)=exp(ik d.x), and Phi_k(x,y)=(i/4)H_0^(1)(k|x-y|). Fix q>=16 and set

    c=(1/2)sqrt(1-1/(2q)), eta=sqrt(1-c^2), alpha=arccos(c),
    rho=2c^2-1=-1/2-1/(4q), sigma=2c eta,
    t1=(c,eta), t2=(c,-eta), n1=(-eta,c), n2=(-eta,-c),
    omega1=(rho,sigma), omega2=(rho,-sigma).

Each (t_j,n_j) is an orthonormal coordinate frame; its orientation need not be positive. We have d=c t_j-eta n_j and omega_j=c t_j+eta n_j.

Let R1=R, R2=qR, lambda=1/4, ell_j=lambda sqrt(Rj/k), and

    y_j=-Rj omega_j+tau_j n_j, E_j=y_j-ell_j t_j,
    Z=((q+1)R/2-(tau1+tau2)/(2eta),
       eta(q-1)R/(2c)+(tau1-tau2)/(2c)),
    s1=(q-1/(2q))R/(2c)+(-rho tau1-tau2)/(2c eta),
    s2=R/(4c)+(-tau1-rho tau2)/(2c eta), A_j=s_j+ell_j.

The actual finite screen, and the two auxiliary canonical half-lines, are

    Gamma_j={E_j+t t_j:0<=t<=A_j}={Z-s t_j:0<=s<=A_j},
    T=Gamma_1 union Gamma_2,
    H_j={E_j+t t_j:t>=0}.                                      (1)

Only T is the assigned connected screen. H_j continues past Z and is an auxiliary exact model. All controls lie in a fixed bounded open rectangle, independent of R; the closed boxes Q_R below lie in that rectangle.

Fix L>0, K0=8L+1/k, and b>4K0+4/k. For n in Z, put

    psi_n(r,theta)=(2/k)^|n| |n|! J_|n|(kr) exp(in theta),
    ||sum a_n psi_n||_(X_t)=sum_(n in Z)|a_n|t^|n|,
    ||u||_Y=||u||_(X_(2L))+sup_{z in C^2, |z|<=K0}|u(z)|.

The functions considered in Y solve complex Helmholtz and are holomorphic on a neighborhood of the indicated complex ball. All positive and negative integer modes are included, with independent complex coefficients. C^1(Q_R;Y) includes the value and each first physical control derivative.

Define

    C_F=exp(-i pi/4)/sqrt(pi),
    F(z)=1/2+C_F integral_0^z exp(i v^2)dv,
    m=eta exp(-i pi/4)/sqrt(2pi)
           integral_(-lambda)^lambda exp(i eta^2 u^2/2)du,
    m_tilde=(1+m)/2,
    P_j(tau,x)=exp(i[2k eta^2 Rj-2k eta tau_j])exp(ik omega_j.x),
    g_R(tau,x)=-m_tilde(P_1+P_2).                              (2)

F is entire; its definition at real infinity is by Abel convergence. Put beta=2k eta. Choose bounded centers tau^0 so the two amplitudes -m_tilde exp(i[2k eta^2 Rj-beta tau_j^0]) are respectively |m_tilde| and i|m_tilde|. Let

    Q_R={|tau_j-tau_j^0|<=pi/(12beta), j=1,2}.                 (3)

The following is the coherent partial result.

**Canonical transition and finite-source reduction.** There are exact limiting-absorption Dirichlet half-line fields U_Hj=p+s_Hj with complete current jumps J_j(t), given in Sections 2--3, such that

    ||s_Hj + m_tilde P_j||_(C^1(Q_R;Y)) <= C R^(-1/2).         (4)

The same bound holds after any fixed finite collection of physical target derivatives, on fixed real central balls. In particular the leading physical derivative is -2ik eta times the full reflected amplitude; it does not involve only m.

On each finite Gamma_j restrict J_j, without introducing another control, and let

    v_ep(x)=-sum_j integral_0^Aj Phi_k(x,E_j+t t_j)J_j(t)dt.

Then

    ||v_ep-g_R||_(C^1(Q_R;Y)) <= C R^(-1/2).                   (5)

The original full-arm comparison current J_j^0(t)=-2ik eta p(E_j+t t_j) obeys the same central estimate (5) when substituted for J_j. Thus the previous weak comparison remainder can be improved to O(R^(-1/2)); this is still a comparison-source statement.

Let r_ep be the **complete** trace p+v_ep on T. For x=Z-s t_j on Gamma_j,

    r_ep(x)=B_j(x)-C_ij(x), i!=j,
    B_j(x)=integral_Aj^infinity Phi_k(x,E_j+t t_j)J_j(t)dt,
    C_ij(x)=integral_0^Ai Phi_k(x,E_i+t t_i)J_i(t)dt.           (6)

The tail integrals have their limiting-absorption meaning. The value estimate

    |r_ep(Z-s t_j)| <= C[(1+s)^(-1/2)+R^(-1/2)]                (7)

holds for all 0<=s<=A_j. In particular it is O(R^(-1/2)) at both free tips. Formula (7) is not asserted to be a small full inverse-output estimate.

If D_T is the actual outgoing Dirichlet solution map, with the common trace space on the full bent arc, the exact identity is

    s_T[p]-g_R=(v_ep-g_R)+D_T[-r_ep].                          (8)

Both control derivatives of the second term are retained in (25) below. The still-unproved illumination obligation is precisely that this term tends to zero in C^1(Q_R;Y).

There is also a concrete obstruction to a different, tempting approximation: U_H1+U_H2-p has a trace of modulus at least 1/2 on a length R/8 interval of Gamma_1 for large R. Its trace L2 norm there is at least sqrt(R)/(4sqrt(2)). This is a failure of adding untruncated canonical half-line fields, not a lower bound for the actual error in (8).

## 2. Exact half-line field, including its radiation prescription

Consider one ray H={E+t t0:t>=0}, with unit perpendicular n0, d=c t0-eta n0 and omega=c t0+eta n0. For x outside H, set X=t0.(x-E), Y=n0.(x-E), r=sqrt(X^2+Y^2), and choose the slit-plane polar angle phi in (0,2pi). Put theta0=pi-alpha. Define

    a_-(x)=sqrt(2kr) cos((phi-theta0)/2),
    a_+(x)=sqrt(2kr) cos((phi+theta0)/2),
    U_H(x)=p(E){
       exp(-ikr cos(phi-theta0))F(a_-)
       -exp(-ikr cos(phi+theta0))F(a_+)}.                     (9)

The first exponential equals p(x)/p(E); the second equals exp(ik omega.(x-E)). At phi=0 the two terms coincide. At phi=2pi they again coincide, with both Fresnel arguments changing sign. Thus the complete trace is zero on both faces.

Here is a direct equation check. In parabolic coordinates a=sqrt(r)cos(psi/2), b=sqrt(r)sin(psi/2), a term in (9) has the form

    exp(-ik(a^2-b^2))F(sqrt(2k)a),
    Delta=[4(a^2+b^2)]^(-1)(partial_a^2+partial_b^2).

Since F''(z)=2izF'(z), differentiating this expression gives (Delta+k^2)u=0. For r near zero the constant 1/2 terms in the difference (9) cancel and U_H=O(sqrt(r)), with gradient O(r^(-1/2)). This is the Dirichlet finite-energy behavior at the tip.

For real u>=1, integration by parts twice in the Abel tail gives

    1-F(u)=-C_F exp(iu^2)/(2iu)+O(u^(-3)), F(-u)=1-F(u).       (10)

The remainder can be differentiated to any fixed order after its oscillatory factor is removed. In (9), multiplying the oscillatory tail exp(ia_+^2) or exp(ia_-^2) by its associated exponential produces exp(ikr). Hence the non-geometric terms are outgoing cylindrical waves. The geometric terms are exactly the incident and reflected waves in their illuminated sectors, with their Fresnel transitions included.

This is not a claim that s_H satisfies the compact-obstacle Sommerfeld condition uniformly in every direction: a half-line has reflected and shadow geometric sectors. Its precise prescription is limiting absorption. Replace k by kappa=k+i epsilon, epsilon>0, throughout (9), using the continuous square-root branches and the same entire F. Then s_H=U_H-p belongs to H^1 of the slit plane and has trace -p on H. To check decay, away from a transition use (10) in its complex-sector form. The remaining geometric reflected or shadow-cancellation terms occur only in sectors where their propagation direction has positive radial scalar product, bounded below by c at the boundary faces. Near a transition the corresponding radial scalar product is close to one; the entire Fresnel expression has the same exponential damping there. This gives exponential decay for each epsilon>0. At the tip the preceding square-root estimate gives H^1 integrability.

The zero-trace homogeneous H^1 problem is unique: the imaginary part of its variational identity is -Im(kappa^2)||u||_2^2=0. Thus (9) is the unique damped Dirichlet solution. The limit epsilon decreasing to zero gives the canonical real-frequency field. The current calculation next independently identifies its entire layer source and its trace.

## 3. Complete current and its integrable defect

Use the same n0 as physical derivative direction on both faces of H. Define

    J(t)=partial_Y U_H(t,0+)-partial_Y U_H(t,0-), t>0.

This is the source convention for U_H-p=-S_H J, because (Delta+k^2)Phi=-delta. At both faces partial_Y=t^(-1)partial_phi. Let a(t)=sqrt(k(1-c)t). Differentiating (9) at phi=0 and phi=2pi yields

    J(t)=p(E)e^(ikct){
       -2ik eta[2F(a(t))-1]
       +2C_F sqrt(k(1+c)/t) exp(ik(1-c)t)}.                   (11)

Thus, with J^0(t)=-2ik eta p(E)e^(ikct),

    J(t)-J^0(t)=p(E){
       2C_F sqrt(k(1+c)/t) exp(ikt)
       +4ik eta exp(ikct)[1-F(a(t))]}.                        (12)

The leading t^(-1/2) terms in (12) cancel. Indeed, substituting (10), their combined coefficient is

    2C_F sqrt(k(1+c))
      -2k eta C_F/sqrt(k(1-c))=0

because eta^2=(1-c)(1+c). Consequently, for fixed k,c,

    |J(t)-J^0(t)| <= C t^(-1/2), 0<t<=1,
    |J(t)-J^0(t)| <= C t^(-3/2), t>=1,
    integral_0^infinity |J-J^0|dt <= C.                       (13)

More precisely, J-J^0=p(E)exp(ikt)b(t), where each fixed derivative b^(m)(t) is O(t^(-3/2-m)) for t>=1. For t<=1 it is O(t^(-1/2-m)). The latter bound follows by differentiating the convergent power series for F at zero. The former follows by repeating the tail integration by parts. Translation derivatives of E only multiply p(E) by bounded constants.

For clarity, the layer representation does not rest on a guessed geometric-optics source. It follows directly from the following Fourier check. Work first with kappa=k+i epsilon and use the Fourier convention hat(f)(xi)=integral exp(-i xi t)f(t)dt. Extend J by zero to t<0. If f(t)=2F(sqrt(kappa(1-c)t))-1, then f(0)=0 and

    f'(t)=C_F sqrt(kappa(1-c)/t) exp(i kappa(1-c)t).

Its Laplace transform gives, in the lower half xi-plane,

    hat(J)(xi)/p(E)
      =-2 sqrt(kappa(1+c))sqrt(kappa-xi)/(xi-kappa c).          (14)

One way to verify the algebra is to write

    J/p(E)=2sqrt((1+c)/(1-c))exp(i kappa c t)
                            [f'(t)-i kappa(1-c)f(t)].

The transform of the shifted f' is sqrt(kappa(1-c))/sqrt(kappa-xi), and the transform of the shifted f is this divided by i(xi-kappa c). This gives (14).

The complete line single-layer multiplier follows by Fourier transforming its equation in X:

    hat(Phi_kappa(.,0))(xi)=i/[2sqrt(kappa+xi)sqrt(kappa-xi)].

Multiplication by (14) gives the trace transform

    -i p(E)sqrt(kappa(1+c))/[sqrt(kappa+xi)(xi-kappa c)].

The transform of 1_(t>0)p(E)exp(i kappa c t) is -i p(E)/(xi-kappa c). Their difference has a removable pole at xi=kappa c, is analytic in the upper half-plane, and decays there as O(1/xi). The square-root branch point is at -kappa, strictly below that half-plane. Its inverse transform is supported in t<=0, as follows by closing the contour upwards for t>0. Therefore S_H J=p on the entire positive ray.

The potential -S_H J is the damped H^1 solution with trace -p, hence equals s_H by uniqueness. Passing to real k is legitimate locally: the J^0 tail is an oscillatory integral with nonzero asymptotic phase speed 1+c, and the defect in (13) is absolutely integrable against a separated target kernel. This proves the exact complete-current identity

    s_H(x)=-integral_0^infinity Phi_k(x,E+t t0)J(t)dt.          (15)

No density in (11)--(15) is claimed to be the density on the joined finite tree.

## 4. The transition at the prescribed marked endpoints

For H_j and a fixed real central target x, its local coordinates are

    X=cRj+ell_j+t_j.x,
    Y=eta Rj+n_j.x-tau_j.

Let v=cX+eta Y=omega_j.(x-E_j) and w=eta X-cY. In the central neighborhood the positive/negative branch is fixed, and the reflected Fresnel argument is exactly

    a_+(x)=sqrt(k) w/sqrt(r+v),
    w=eta ell_j+eta t_j.x-c n_j.x+c tau_j.                    (16)

This follows from a_+^2=k(r-v) and (r-v)(r+v)=w^2; the sign is that of w. Since ell_j=lambda sqrt(Rj/k),

    a_+(x)=eta lambda/sqrt(2)+O(R^(-1/2)).                    (17)

The error and its first physical control derivatives are O(R^(-1/2)), uniformly on fixed real target balls. The same conclusion holds after any fixed number of target derivatives. The incident argument a_- is positive and bounded below by c_0 sqrt(R), so (10) gives F(a_-)-1=O(R^(-1/2)). Physical derivatives of this tail remain of that order: derivatives of a_- are O(R^(-1/2)), and the differentiated oscillatory factors have bounded physical phase derivatives.

The reflected phase has the exact value

    p(E_j)exp(ik omega_j.(x-E_j))=P_j(tau,x),

because (d-omega_j).E_j=2eta^2 Rj-2eta tau_j; the tangential displacement ell_j cancels from this phase. Finally,

    F(eta lambda/sqrt(2))
       =1/2+eta exp(-i pi/4)/sqrt(2pi)
                  integral_0^lambda exp(i eta^2u^2/2)du
       =(1+m)/2.                                             (18)

Substitute (17)--(18) into the exact field (9). It proves (4) on real central balls, together with

    partial_(tau_j)[-m_tilde P_j]=-2ik eta[-m_tilde P_j],
    partial_(tau_i)s_Hj=0 for i!=j.                          (19)

There is no new incident amplitude, no free density, and no omitted half-arm term.

To pass from a real-ball bound to Y, use the regular Bessel expansion of the error, which solves Helmholtz near B_b. Orthogonality on b/2<r<b gives for all sufficiently large |n|

    |a_n|<=C sqrt(|n|+1)b^(-|n|-1)||u||_(L2(B_b)).

This follows from the leading Bessel series term; its remaining absolute relative sum is at most exp(k^2 b^2/[4(|n|+1)])-1. For the finitely many remaining modes, the positive radial integral of |J_|n|(kr)|^2 supplies a finite constant. On the complex target ball,

    |psi_n(z)|<=C(sqrt(2)K0)^|n|.

Because b>sqrt(2)K0 and b>2L, summing the coefficient bounds yields ||u||_Y<=C||u||_(L2(B_b)). This applies to every observed control derivative, since all screens stay outside that real ball. It proves the complete norm assertion, not only finitely many coefficients.

## 5. Restricting the exact currents to the finite arms

Every full supporting line is at distance eta Rj+O(1) from the center. Thus Phi_k(x,E_j+t t_j), together with any fixed target derivatives and first endpoint-translation derivatives, is bounded by C R^(-1/2) for t>=0 and x in a fixed real central ball. Equation (13) consequently implies

    ||S_(Gamma_j)(J_j-J_j^0)||_(C^1(Q_R;Y)) <= C R^(-1/2).     (20)

Moving the finite upper endpoint produces a term bounded by
C |A_j'| R^(-1/2) A_j^(-3/2)=O(R^(-2)). Thus both prescribed controls, including their effect on the intersection, are included in (20).

We also need the full-current tail past Z. For J_j^0, after the Hankel asymptotic the real phase derivative on t>=A_j is

    c+(E_j+t t_j-x).t_j/|E_j+t t_j-x|.

It is strictly increasing and positive there. The stationary point is at t=ell_j+O(1), whereas A_j-ell_j=s_j>=c_q R. Since all rescaled arm lengths and perpendicular distances lie in fixed compact ranges, the derivative at A_j has a positive lower bound depending only on q,k and the chosen target ball. Its limiting value is 1+c. Integration by parts bounds the entire tail by C R^(-1/2): the endpoint amplitude is O(R^(-1/2)), its derivative integrates to that order, and the phase second derivative is O(Rj^2/r^3). Differentiation in either control adds bounded phase factors and the finite endpoint term; it gives the same estimate.

The defect tail is smaller. From (13), its L1 norm beyond A_j is O(R^(-1/2)), so its central potential and first controls are O(R^(-1)); differentiating the tail endpoint is smaller still. Hence

    ||B_j||_(C^1(Q_R;Y))<=C R^(-1/2).                        (21)

By (15), the finite-current field is s_Hj+B_j. Equations (4) and (21) prove (5). Equation (20) proves the same rate for the original finite full-arm comparison current.

Here is the value estimate for its complete boundary residual. Use s for distance from Z on the observed arm. In the J_j^0 diagonal tail B_j the distance to the missing continuation is s+u. Its nonstationary phase speed is at least 1-c, so integration by parts for s>=1 gives C s^(-1/2). For s<=1 split off the integrable logarithmic Hankel singularity and integrate the rest by parts. The defect part of this tail is O(R^(-1)): its amplitude is bounded by C(A_j+u)^(-3/2), and

    integral_0^infinity (A_j+u)^(-3/2)(1+u)^(-1/2)du<=C/A_j.

The fixed logarithmic interval at u=0 obeys the same upper bound after increasing C.

For the cross J_i^0 contribution, use source coordinate t measured back from Z. The phase is

    -ct+sqrt(s^2+t^2-2rho st),

and its source derivative is at least -c-rho>=1/(4q). The same integration-by-parts argument gives C(1+s)^(-1/2), with a bounded logarithmic integral for s<=1.

For the cross defect J_i-J_i^0, split its tip coordinate at A_i/2. The first part has bounded L1 norm, and its distance from every point of the other finite arm is at least c_q R, giving C R^(-1/2). On the second part its density is O(R^(-3/2)); the absolute Hankel-kernel integral on a length O(R) segment is at most C(1+sqrt(R)), even when the two segments meet at Z. This part is O(R^(-1)). This proves (7) and the exact expression (6).

The comparison source therefore pays both free-end boundary layers exactly before truncation. It has not paid the junction and cross-arm response. Its remaining trace is largest near the common node and includes cylindrical waves traveling between the real arms.

## 6. A concrete failure of the untruncated half-line sum

Take x=Z-s t1, with R/8<=s<=R/4. Its coordinates relative to E_2 are exactly

    X=A2-rho s, Y=sigma s.

The specular foot for incidence d on the full supporting line 2 is at the half-line coordinate

    t_*=X-(c/eta)Y=A2-(rho+2c^2)s=A2+s/(2q).                 (22)

It lies a distance at least R/(16q) **past the actual node**, for every bounded pair of controls. This geometric ray exists on H_2 but not on Gamma_2.

Both Fresnel arguments in (9) are positive and comparable to sqrt(R) on this entire window. For the reflected one, this follows directly from

    eta X-cY=eta(A2+s/(2q))>=c_q R.

For the incident one, the angle of (X,Y) stays in a compact subinterval near zero, separated from its direct shadow boundary. Formula (10), including uniform bounded controls, therefore gives

    U_H2(x)=p(x)-P_2(tau,x)+O(R^(-1/2)).

On Gamma_1, U_H1=0. Consequently

    (U_H1+U_H2-p)|_(Gamma_1)
       =-P_2+O(R^(-1/2)), R/8<=s<=R/4.                       (23)

For real physical x, |P_2|=1. For all sufficiently large R the absolute trace is at least 1/2; the interval has arclength R/8. Its L2 norm is at least sqrt(R)/(4sqrt(2)).

This is a rigorous countertest of the naive sum of two exact canonical solutions. The failure persists after the assigned tilt. It is different from the old untilted stationary-endpoint half-wave defect: here the spurious unit wave is generated on an auxiliary continuation past Z. Neither calculation defeats the actual finite-tree geometry.

It also explains why canonical subtraction must include current jumps, not only boundary values. A wedge/half-line/full-line inclusion-exclusion can cancel some geometric traces, but it must still remove the off-tree distributions on every unused continuation. Formula (22) identifies a concrete order-one wave that an incomplete surgery would retain.

## 7. The complete actual remainder and both control derivatives

The finite layer density J_j restricted to Gamma_j defines a legitimate functional on the common H^1 trace space of the bent arc. Near a free tip it is O(t^(-1/2)), hence locally L^(4/3); pairing with the L^4 trace of H^1 functions is bounded. At the node it is finite on each arm. The potential is continuous at the node, and r_ep is the restriction of the single function p+v_ep. Thus no independent edge-space node values are introduced.

By the defining Dirichlet traces and outgoing condition, linearity and uniqueness give (8). This retains all multiple scattering. Equivalently, let A_tau be the complete single-layer trace operator in a common material pullback, with density pushforward included in the dual pairing. Let f_x(y)=Phi_k(y,x), phi_x=A_tau^(-1)f_x, and use the complex bilinear, nonconjugated trace-density pairing. Reciprocity gives

    M_R(tau,x):=D_T[-r_ep](x)=-<phi_x,r_ep>.                   (24)

For completeness, the invertibility statement used to write this identity is the full screen problem, not straight-line coercivity. A homogeneous outgoing layer with zero common trace vanishes in the connected complement by Rellich and unique continuation, and then its distributional source vanishes. Conversely the actual finite-energy Dirichlet field has a distributional source on the arc in the dual trace space and is its outgoing single-layer potential. These facts identify A_tau with the complete Dirichlet solver.

Differentiate (24) in either physical control, in that common pullback:

    partial_j M_R
      =-<A_tau^(-1)[partial_j f_x-(partial_j A_tau)phi_x],r_ep>
       -<phi_x,partial_j r_ep>, j=1,2.                       (25)

All arclength Jacobians, both endpoint motions, the moving junction, and the full inverse variation are in (25). It is not permissible to replace it by -<phi_x,partial_j r_ep>. Physical target derivatives, including any fixed mixed target/control derivatives, differentiate the separated f_x kernels. The underlying screen solution's material derivative need not be an Eulerian H^1 field at a moving tip.

The affine material map is the specified one: F_tau(x)=Z(tau)+B_tau(x-Z(0)), where B_tau t_j=(A_j(tau)/A_j(0))t_j. It can be extended smoothly to the plane, identically on the fixed central ball. Hence the derivatives in the observed central field are physical derivatives. The same map is used if (24)--(25) are written in quotient trace spaces.

Combining (5) and (8), the unproved actual estimate is now

    Delta_R<=C R^(-1/2)+||M_R||_(C^1(Q_R;Y)),
    required: ||M_R||_(C^1(Q_R;Y)) ->0.                       (26)

The residual r_ep in this exact pairing has the explicit tail-minus-cross representation (6). Its value envelope (7) does not estimate its paired output through A_tau^(-1). No smallness of that inverse is inferred.

The separate required return norm is

    epsilon_R=||s_T||_(W_a -> C^1(Q_R;Y)),
    M(w)=||w||_(H^(1/2)(S_a))+k^(-1)||partial_r w||_(H^(-1/2)(S_a)),

where W_a is the full space of compatible outgoing Cauchy pairs on the fixed circle S_a, a>b+1/k. This manuscript does not replace W_a by finitely many modes or by the single plane. The previous full-return candidate remains pending whole review. Its source-coordinate and source-normal derivatives, and their mixed control derivatives, remain required for its fixed-circle consumer. They are not supplied by (4), which concerns only the original plane.

## 8. Attempts to close the remaining term and their exact limits

Two direct approaches were screened.

First, use the exact half-line transition in a canonical sum. The local transition itself now closes with the exact full coefficient and the integrable-current estimate. The global sum fails by (22)--(23). Truncating the complete currents instead gives (6), which repairs both free-end traces but leaves the full node and cross-arm inverse response in (24)--(25). This approach is not a proof of small M_R.

Second, import the geometric-diffraction wave-kernel description and assemble the finite-tree output. The new primary source is G. Austin Ford, Andrew Hassell and Luc Hillairet, *Wave propagation on Euclidean surfaces with conical singularities. I: Geometric diffraction*, arXiv:1505.01043v1 (2015), Theorem 3.1, Proposition 3.3, Corollary 3.4, and the Section 4 composition proof. The paper treats the Friedrichs sine/half-wave kernels on exact Euclidean cones; geometric propagation and the diffracted front meet when the cone-link angular separation is pi. Its theorem places the sine kernel in the corresponding intersecting-Lagrangian class, and its 4pi-cone formula retains the entire transition, rather than an away-from-transition diffraction coefficient. Proposition 3.3 compares different cone angles by a purely diffractive remainder. Section 4 composes two such interactions using an explicit nondegenerate transverse stationary-phase Hessian.

A tip of the doubled Dirichlet slit has cone angle 4pi, so that exact local model is applicable. The original-plane observation lies within O((kR)^(-1/2)) of its reflected geometric transition. The elementary formula (9) resolves precisely that local issue.

What is **not** a statement of the cited theorem is a uniform, twice-parameter-differentiated outgoing resolvent expansion for this entire varying finite tree, acting on a coefficient-one plane. A finite-time local kernel modulo smooth errors does not automatically control the plane-driven complete response: the smooth errors, repeated vertex interactions, and late-time outgoing inverse must be estimated at sufficient frequency orders. Nor does the strictly diffractive return estimate for central source/target points by itself bound the boundary density phi_x consumed in (24). The exact current calculation avoids those issues locally but does not erase them globally.

The geometric data make a sharper next attempt possible. Direct plane rays reach each finite side without first crossing the other; reflected rays move away from the opposite supporting line with normal speed eta/(2q). The primary reflected tip transitions are therefore the two exact fields in Section 4. A contribution traveling from a first vertex to a distinct vertex cannot simply be declared absent: the diffraction kernel has such directions even though the designated reflected plane does not. Those waves, and their subsequent ordinary reflections and vertex interactions, belong in M_R. They must be bounded as paired oscillatory outputs or included in a global parametrix with a complete small residual.

There is no actual-output or inverse obstruction to the selected geometry proved here. The exact counterexample (23) concerns only a proof method. The full return, actual scalar rank, one finite R, one positive thickness, later connected attachment, and the complete outer wall are not earned by this partial result.

## 9. Rank, thickness, history and handoff

Since Re(m)>0, |m_tilde|>1/2. On Q_R the two model Jacobian columns at evaluation x=0 have length beta|m_tilde| and angle within pi/6 of pi/2. Their smallest singular value is therefore at least gamma_*=beta/(2sqrt(2)). This remains a **model** margin. From (26), an actual rank margin would follow only after controlling M_R and both derivatives.

The earlier fixed-R Mosco/Dirichlet transfer is intentionally not used to choose h here. Its compact fixed-circle input map and both material derivatives remain part of the eventual whole argument. Constants may depend on one finite R, and h is to be chosen only after both actual screen margins are established. No R,h pair has been selected, and no coefficient projection changes the geometry.

History preserved: 47732144c8f68a64 is the first whole connected probe; eb9b01538fd73bb6 is the old untilted grazing defect; fd824a0cabb263f7 supplies the tilt and proposed full fixed-R thickness transfer; 9ddecba92af29d56 is the later proposed actual return theorem. None is a native predecessor here. The C093--C095 mechanisms remain the design reference: realize local input using the same original plane, retain the full returned source, and freeze one geometry with strict margins before projections. No three-dimensional result is used as a planar premise.

The original consumer still requires the trace of the actual same-plane inner total field to vanish on an entire distinct outer connected smooth boundary. This partial result supplies an exact original-plane local transition and an explicit finite-tree residual, not that complete compatibility equation.

Reading ledger: current TASK, PROBLEM and expert_guidance/GUIDANCE; all 359 lines of the tilted-transfer candidate and all 393 lines of the actual-return candidate; own latest report and local memory; indexed GM/fact retrieval. New primary 1505.01043v1 was checked as the current arXiv version, downloaded and text-extracted once. Read its 4pi-cone formulas and moving-cone construction, the full Theorem 3.1/Proposition 3.3 proof, Corollary 3.4, Section 3.2, and Section 4 through the composition amplitude (4.13). The paper's corrections to the Cheeger--Taylor sign and the half-wave factor two were noticed. The exact Theorem 3.1 was also returned by Matlas. No complete finite-tree theorem is falsely attributed to that source.

**Route assessment: yes, with the remaining scope sharply stated.** The local Fresnel transition is no longer only a prescribed-density calculation. Its complete exact current has an integrable defect, and the free-end correction can be transferred to the finite arms with all physical output derivatives. The next unpaid term is exactly (24)--(26), with the explicit node/cross-arm residual (6). A whole finite-tree oscillatory propagation argument remains necessary.

No fact_submit, mathematical computation, new actor, outward publication/message, or model/account/Goal change was used. The original target remains open.
