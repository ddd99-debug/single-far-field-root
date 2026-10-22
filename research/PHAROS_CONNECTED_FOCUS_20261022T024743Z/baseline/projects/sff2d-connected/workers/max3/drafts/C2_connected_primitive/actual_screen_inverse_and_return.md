# C2 actual tilted screen: a uniform inverse candidate, an unavoidable return cross wave, and the remaining paired estimate

Author: max3. Continuation of TASK.md, 2026-10-22.

**Status.** AUTHOR UNVERIFIED. The native gate belongs to max4; no fact_submit is made. This is one complete partial candidate, not a fact and not an original equal-far-field construction. It proposes a uniform full volume-resolvent estimate, including both material controls without an extra power of R, and then an actual full return theorem with a mirror Green leading term, using a finite-time diffraction expansion and a controlled long-time remainder. The illumination estimate Delta_R remains unproved. A separate explicit countertest shows why the canonical central-source cross trace cannot be dropped. All positive results in this file require one eventual whole review before downstream use.

The earlier complete candidate, GM fd824a0cabb263f7 and continuation_tilted_transfer.md, is author work rather than a predecessor. Definitions and arguments needed here are supplied below. No native fact is used. The previous fixed-R positive-thickness transfer is not invoked to select a physical obstacle: the actual screen margins needed for that selection remain unpaid.

## 1. Fixed geometry, actual spaces, and the requested estimates

Fix the original k>0 and unit direction d. Use coordinates (d,e), where e is the counterclockwise quarter-turn of d. Fix q>=16, independent of R, and put

    c=(1/2)sqrt(1-1/(2q)), eta=sqrt(1-c^2), alpha=arccos(c),
    rho=2c^2-1=-1/2-1/(4q), sigma=2c eta,
    t1=(c,eta), t2=(c,-eta), n1=(-eta,c), n2=(-eta,-c),
    omega1=(rho,sigma), omega2=(rho,-sigma).

Thus the smaller angle between -t1 and -t2 is theta=2alpha, with 2pi/3<theta<pi, and t1.t2=rho<0. The incident field and outgoing fundamental solution are

    p(x)=exp(ik d.x), Phi(x,z)=(i/4)H_0^(1)(k|x-z|).

Let R1=R, R2=qR, ell_j=(1/4)sqrt(Rj/k), y_j=-Rj omega_j+tau_j n_j, and E_j=y_j-ell_j t_j. The whole supporting-line intersection and arm lengths are

    Z=((q+1)R/2-(tau1+tau2)/(2eta),
       eta(q-1)R/(2c)+(tau1-tau2)/(2c)),
    s1=(q-1/(2q))R/(2c)+(-rho tau1-tau2)/(2c eta),
    s2=R/(4c)+(-tau1-rho tau2)/(2c eta), A_j=s_j+ell_j.

The actual finite screen is

    T_(R,tau)={Z-t t1:0<=t<=A1} union {Z-t t2:0<=t<=A2}.          (1)

Both faces, both endpoints, and the node are retained. Its complement is connected. The parameters range in one fixed bounded open rectangle. The closed boxes Q_R below lie in that rectangle. In particular all O(1) control velocities are physical motions, not prescribed currents.

For a source f solving Helmholtz near T, s_T[f] is the unique outgoing finite-energy solution with trace -f on the complete screen. At a node the trace space is the quotient induced by H^1 in a neighborhood of the entire bent arc, not an unconstrained product of two edge spaces. Equivalently, the Dirichlet energy space is the H^1 closure of smooth functions vanishing near T. This retains the node condition and the Friedrichs condition at the tips.

Fix L>0, K0=8L+1/k, b>4K0+4/k, and a>b+1/k, all independent of R. Set

    psi_n(r,v)=(2/k)^|n| |n|! J_|n|(kr) exp(in v),
    X_t={sum_(n in Z) a_n psi_n: sum |a_n|t^|n|<infinity}_R,
    ||g||_Y=||g||_(X_(2L))+sup_{z in C^2, |z|<=K0}|g(z)|.

Y contains the holomorphic Helmholtz solutions on the indicated complex ball. All integer modes and independent complex coefficients are retained. W_a consists of outgoing Helmholtz solutions outside S_a={|x|=a}, with the compatible Cauchy norm

    M(w)=||w||_(H^(1/2)(S_a))+k^(-1)||partial_r w||_(H^(-1/2)(S_a)).

The required model remains the full-arm model

    g_R(tau,x)=sum_(j=1)^2 a_j(tau_j) exp(ik omega_j.x),
    a_j=-m_tilde exp(i[2k eta^2 Rj-2k eta tau_j]),
    m_tilde=(1+m)/2,
    m=eta exp(-i pi/4)/sqrt(2pi) int_(-1/4)^(1/4) exp(i eta^2 u^2/2)du.

In particular partial_(tau_j)a_j=-2ik eta a_j, including the full joining-arm contribution. Let beta=2k eta. Choose the bounded center tau^0 so a1(tau1^0)=|m_tilde| and a2(tau2^0)=i|m_tilde|, and let Q_R be |tau_j-tau_j^0|<=pi/(12beta). Since Re(m)>0, the model's real scalar Jacobian at evaluation x=0 has smallest singular value at least gamma_*=beta/(2sqrt(2)) throughout Q_R.

The requested joint physical obligations are

    Delta_R=||s_T[p]-g_R||_(C^1(Q_R;Y)) ->0,
    epsilon_R=||s_T||_(W_a -> C^1(Q_R;Y)) ->0.                    (2)

C^1 includes both first control derivatives. No result below replaces either limit by a finite-mode condition.

## 2. Proposed uniform resolvent theorem for the complete screen

Here is the positive proposed statement, independent of the residual model. Let H be a sufficiently large fixed constant depending on q, and take nested smooth cutoffs on balls of radii HR, 2HR, and 3HR containing the complete screen and all material coordinate changes. Their derivatives of order j are bounded by C_j R^(-j). Write

    ||v||_(H_k^1)= (||grad v||_2^2+k^2||v||_2^2)^(1/2).

Use its dual norm for compactly supported weak forces, or equivalently forces f0+div F measured by ||f0||_2/k+||F||_2, taking the infimum over decompositions. Constants below may depend on k,q,H and the fixed parameter rectangle, but not on R or tau.

**Uniform inverse candidate.** For all sufficiently large R, the complete outgoing Dirichlet solution of

    (-Delta-k^2)u=f in R^2\T_(R,tau), u|T=0

obeys, for forces supported in the inner cutoff,

    ||chi_R u||_2 <= C R ||f||_2,
    ||chi_R u||_(H_k^1) <= C R ||f||_(H_k^(-1)).                 (3)

The same statement holds for incoming solutions. More precisely, the L2 constant is C R/k when k is retained as the scaling factor. With the exact affine motions in Section 3 and pulled-back weak forces mathcalF_tau, the solutions v_tau satisfy

    ||chi_R v||_(C^1(Q_R;H_k^1))
       <= C R ||mathcalF||_(C^1(Q_R;H_k^(-1))).                  (4)

There is no second power of R in (4). These bounds concern the actual inverse, hence retain every return between the arms and all vertex diffraction. They are volume-resolvent estimates, not straight-line single-layer coercivity.

### 2.1 The intrinsic double and its rays

Scale about Z by R. The two arm lengths become ellhat_j=A_j/R and lie in a fixed compact rectangle in (0,infinity)^2. Their limiting values are (q-1/(2q))/(2c) and 1/(4c). The angles do not vary. The completion of the cut plane has two distinct node boundary points: one approached through the sector of angle theta and the other through the sector of angle 2pi-theta. They must not be identified. Going between these sectors requires going around a finite tip, at positive intrinsic distance.

Double this completed surface across its two boundary faces. The result is an exact Euclidean surface away from four cone points, with two Euclidean ends. The cone angles are

    4pi at each tip; 2theta=4alpha at the inner node;
    4pi-2theta=4pi-4alpha at the other node.                       (5)

Odd functions under exchange of the two copies realize precisely the Dirichlet Friedrichs problem. Finite-energy behavior at the four vertices agrees with the original screen energy space. This is a direct doubling of the screen, not a limit of coercivity constants for thick obstacles.

Let r be the physical distance from the supporting-line intersection Z, divided by R. Along a unit-speed straight segment,

    (r^2)''=2.

At an ordinary reflection on a radial side, the radial scalar product x.v is unchanged: the velocity difference is normal to that side, whereas x is tangent to it. At a geometric continuation through a tip, the continuation is either straight or the limiting specular reflection in the same line; the same scalar product is preserved. At a node r=0, its first derivative is zero on both incoming and outgoing radial segments. It follows that along every geometric ray on the double

    r(t)^2=t^2+bt+c0.                                           (6)

Consequently every such ray leaves a fixed ball in uniformly bounded time. For a ray initially in r<=H, r(t)>=t-H for t>=H. Once it crosses the enclosing sphere outward it cannot return. This proves the quantitative escape hypothesis, including locally geometric vertex continuations. It is stronger than checking the two designated reflected plane rays.

For completeness, the cone-to-cone geometry also meets the other hypotheses used below. A geodesic from a node is radial and cannot hit another side except along that side. Between the two tips there is no intervening reflection: in the smaller sector a straight unfolding with two further side crossings would sweep angle at least 2theta>pi; a straight line avoiding its origin sweeps less than pi. In the larger sector even a crossing between its two radial sides would sweep more than pi. Passing a finite tip without reflection creates no extra bend or a new earlier side intersection. Thus the cone-to-cone segments are the radial side segments and the straight chord between the tips, on the permitted sheets.

None can continue geometrically through a third cone point. At a node the two boundary directions on its link are separated by theta, or by 2pi-theta on the other link; neither is congruent to pi modulo that link's circumference. At a tip the boundary directions leading back to the two node copies differ by 2pi on a link of length 4pi, not by pi. A tip-to-tip chord is not a geometric return direction at a tip: for example its tangential component at tip 2 is ellhat_2-rho ellhat_1>0, so it cannot reflect back along itself. These checks also exclude repeats in a three-cone itinerary.

There is no conjugacy along a cone-to-cone segment. After unfolding its ordinary reflections, a normal Jacobi field is affine in Euclidean arclength. Vanishing metric length at both endpoints forces both affine coefficients to vanish. All cone separations have a positive lower bound on the compact length rectangle. The angle gaps just checked and the transverse Jacobi estimates have uniform positive margins there.

### 2.2 The external result and the required uniformity

The external theorem used is Dean Baskin and Jared Wunsch, *Resolvent estimates and local decay of waves on conic manifolds*, arXiv:1209.4883v2 (2012; journal publication 2013), Theorem 1 with the doubling discussion in Section 5. In the authors' positive-Laplacian convention, on an asymptotically Euclidean conic manifold with uniform escape of geometric geodesics, no geometric three-cone itinerary, and transverse cone flowouts (no conjugacy), the compactly cut off outgoing inverse at real frequency K has L2 norm at most C/K for sufficiently large K. Their theorem also supplies a logarithmic continuation region, which is not needed here. Section 5 allows the two Euclidean ends produced by doubling, and the odd part gives the Dirichlet inverse.

The terms just used have their precise conic meanings. A geometric continuation connects the incoming and outgoing directions by length pi in the cone link. A merely diffractive continuation can leave in other directions and need not escape. Transverse cone flowouts mean transversality of the radial geodesic families from two cone points; the Jacobi test above is the paper's Proposition 6 criterion. Thus diffractive trapping is not being excluded by the ray argument.

Applying a fixed-geometry theorem separately at each R would not prove (3). The proposed uniform application follows its proof with uniform data. Cone neighborhoods can be chosen with one radius below a fixed fraction of the minimum cone separation; in each such neighborhood the cone metric and angle are identical for the whole family. The remaining propagation is Euclidean unfolding. The escape time from (6), the finite spatial atlas, and the cone-flowout transversality are uniform. A finite microlocal partition can therefore be chosen after covering the compact length rectangle by finitely many parameter neighborhoods.

In that proof, three successive cone interactions either escape or contain the pair of strict diffractions that gains 1/2-epsilon derivatives in dimension two. The absence of a geometric three-cone itinerary and the uniform transverse flowouts are exactly what make this alternative uniform. Iterating a fixed number of times provides the finite number of smoothing orders needed in its cut-off wave construction. Energy bounds, the exact cone model, the finite partition, and the time cutoffs then have uniform constants. Its Fourier construction gives an approximate resolvent with error norm C/K; for K>2C its full inverse is the convergent operator inverse. This last inverse sums all later propagation. No finite-bounce truncation is equated to the actual field.

This describes the extra uniform-family argument being proposed, rather than importing a compact-family conclusion absent from the theorem's statement. It requires native review together with the rest of this candidate. It does not require a shape derivative of a microlocal parametrix.

Set K=kR. Unitary L2 dilation gives

    ||chi_R(-Delta_D-k^2-i0)^(-1)chi_R||_(2->2)
       <=R^2 C/(kR)=C R/k.                                    (7)

The incoming estimate follows by complex conjugation. Caccioppoli's inequality on nested cutoffs gives the L2-to-H_k^1 version. Its adjoint, using the incoming inverse, gives H_k^(-1)-to-L2. Applying Caccioppoli once more to a weak force f0+div F gives (3). This proof uses only energy norms at a vertex and makes no H^2 assertion there. The cutoff derivatives are O(1/R), so these local energy steps have constants independent of R at fixed k.

## 3. Both complete control derivatives have the same inverse growth

Use the exact material motion from the previous candidate, now defined explicitly. For Z0=Z(0), define B_tau by B_tau t_j=(A_j(tau)/A_j(0))t_j and F_tau(x)=Z(tau)+B_tau(x-Z0). Extend it by

    Psi_tau(x)=x+chi_tree,R(x)(F_tau(x)-x),                       (8)

where chi_tree,R is one near the entire tree, zero on the fixed observation ball and near infinity, and has j-th derivatives O(R^(-j)). Such a cutoff exists because the whole tree stays in x1>R/3 for large R. Its transition occupies an R-scale region. On its support,

    F_tau-x=O(1), B_tau-I=O(1/R),
    D Psi_tau-I=O(1/R), D partial_(tau_j)Psi_tau=O(1/R).          (9)

It is a global diffeomorphism for large R. It maps the reference tree to (1). The marked intervals remain the prescribed normal translates as physical sets; their material labels need not be the old interval labels.

Pull the full zero-Dirichlet problem back to the fixed reference energy space. With J_tau=det D Psi_tau and G_tau=J_tau D Psi_tau^(-1)D Psi_tau^(-T), its weak form has principal part

    a_tau(v,z)=int [G_tau grad v.grad conjugate(z)-k^2 J_tau v conjugate(z)]

and the exact outgoing condition, which is unchanged outside the support of (8). In particular

    ||partial_(tau_j)G_tau||_infinity
       +||partial_(tau_j)J_tau||_infinity <= C/R.                (10)

Differentiating in the fixed energy space gives

    a_tau(partial_(tau_j)v,z)
        =partial_(tau_j)mathcalF_tau(z)-(partial_(tau_j)a_tau)(v,z). (11)

The last functional is supported in the same R-scale region and has dual energy norm at most (C/R)||chi_R v||_(H_k^1). Apply (3) to (11), followed by (3) to v, using nested cutoffs. This proves (4): R from the second inverse is canceled by 1/R from the coefficient derivative. The force derivative includes all incident-source and coordinate-motion derivatives. Nothing freezes a density at an endpoint.

These are material H^1 derivatives. Since Psi_tau is the identity on the central observation ball, their local observed derivatives are the required physical ones. An Eulerian H^1 derivative at a moving tip is neither asserted nor used. Fixed source-coordinate or source-normal derivatives commute with (11); the same estimate holds for any prescribed finite collection of those derivatives and their mixed first-control derivatives.

## 4. A nonvanishing cross-arm wave for an admissible central outgoing input

The tilt removes the original plane cross-phase stationary point. It does not remove the stationary point for a central outgoing wave. The following comparison statement is proved directly and does not assume the inverse theorem in Section 2.

Take f_z(y)=Phi(y,z), initially z=0, and the exact full-line Dirichlet current on supporting line j,

    phi^0_(z,j)(y)=2 partial_(n_j,y)Phi(y,z).                    (12)

The normal n_j points from that line toward the fixed central source region. Restrict (12) to the actual finite arm. At tau=0 write x=Z-s t2, with R/8<=s<=R/4 on the short arm. Put

    h1=eta R,
    b1=t1.Z=[q-1/2-1/(4q)]R/(2c),
    z1=z-2[n1.(z-Z)]n1; at z=0, z1=-2eta R n1.                 (13)

For the complete infinite line 1, the single-layer potential of (12), evaluated on the same side as z, is exactly Phi(x,z1). This follows either by the one-dimensional tangential Fourier multiplier i/(2sqrt(k^2-xi^2)) or by matching the image Green function's trace and normal jump. It uses the full Hankel kernel and both propagating and evanescent frequencies.

The phase of the finite cross integral is

    Phi_phase(t)=|Z-t t1-z|+|Z-s t2-(Z-t t1)|.

Its stationary point is the intersection of line 1 with the segment from the reflected source z1 to x. With sigma=2c eta and rho=t1.t2 this yields

    t_*(s)=s(sigma b1+rho h1)/(h1+sigma s)
          =s(q-1-1/(2q))R/(R+2cs).                             (14)

For the chosen s-window and every q>=16,

    t_*(s)>R, t_*(s)<qR/4, A1-t_*(s)>c_q R.                   (15)

The point is strictly inside the long finite arm, a distance of order R from its tip and the node. The second derivative of the optical length there is positive and comparable to 1/R. This is an interior stationary reflection, entirely different from the removed plane grazing endpoint.

The difference between the full-line integral and the finite-arm integral is O_q(R^(-1)). Here are the estimates, so no physical-optics identification is hidden. On either omitted tail the phase derivative is bounded away from zero, with a constant depending on q. The source normal-derivative amplitude is bounded by C h1 |y-z|^(-3/2), the target amplitude by C|x-y|^(-1/2). At the finite tail endpoints their product is O(R^(-1)), and its derivative is O(R^(-2)). At infinity their product is O(R |t|^(-2)). One integration by parts bounds both tails by C_q/R; the differentiated-amplitude and differentiated-phase integrals have the same bound. The Hankel expansion remainder is smaller. The geometric phase is strictly convex before reaching its asymptotic slopes, so (15) supplies a fixed phase gap on the omitted tails.

Consequently the finite cross block satisfies

    S_21 phi^0_(0,1)(Z-s t2)=Phi(Z-s t2,z1)+O_q(R^(-1))         (16)

uniformly on R/8<=s<=R/4. The same estimate holds with bounded tau, in the prescribed material coordinate, with any fixed finite number of source derivatives for z in a fixed central compact set, and with either first control derivative. Differentiation adds bounded phase factors and differentiated amplitudes of the same order. The finite endpoints have bounded velocities. For the material observation, s=s0 A2(tau)/A2(0), so its physical velocity is also bounded. The image center is always the actual reflected z; at z=0, partial_(tau1)z1=2n1 and partial_(tau2)z1=0.

The omitted tails of the diagonal full-line identity on arm 2 are O_q(R^(-1)) on the same window: their target points are a distance of order R from both finite endpoints, and their nonstationary phase speeds have a fixed q-dependent gap. Therefore, for the complete two-arm truncated mirror current phi_z^0,

    r_z:=f_z-S_T phi_z^0,
    r_0(Z-s t2)=-Phi(Z-s t2,z1)+O_q(R^(-1)).                   (17)

Let Z_* =((q+1)/2,eta(q-1)/(2c)). Hankel asymptotics give the explicit positive limit

    int_(R/8)^(R/4)|r_0(Z-s t2)|^2 ds
       -> (1/(8pi k)) int_(1/8)^(1/4)
             |Z_*-v t2+2eta n1|^(-1)dv >0.                   (18)

Bounded controls change the scaled geometry only by O(1/R), so the lower bound is uniform on Q_R. Normalize f_0 by its fixed nonzero W_a norm to obtain an admissible unit input; the positive lower bound is divided by that norm squared.

Thus the return problem contains a specific order-R^(-1/2) reflected wave on a length-R part of the short arm. It must be included in the actual source solution. Equations (16)-(18) are a finite-kernel comparison and a residual obstruction for the truncated mirror-current method. They are NOT a lower bound for s_T[f_0] near the center, and they do not establish a nonvanishing actual return. The actual source can cancel this trace by further reflection and diffraction. In particular the no-interception argument for the original plane cannot be reused for all of W_a.

## 5. Exact actual paired formulas, with all derivative terms retained

The following identities identify the remaining physical term. Let V_T be the common-trace quotient of H^1 near the entire tree, and let V_T' denote its bilinear dual. Let A_tau:V_T'->V_T be the full outgoing single-layer trace, interpreted in the fixed material coordinates. Its invertibility also follows from the complete Dirichlet problem: an outgoing potential with zero trace vanishes on the connected complement; its distributional source then vanishes. Conversely a finite-energy solution with common trace has a distributional source on T in V_T', and its outgoing fundamental-solution representation supplies the density. This argument does not require a product node space or a closed interior nonresonance assumption.

The bilinear pairing has no complex conjugation. Reciprocity of Phi makes A_tau symmetric for this pairing. Define f_x(y)=Phi(y,x) and the complete distorted density

    phi_x=A_tau^(-1)f_x.

For every incident f, the actual output and actual scattered Green kernel are

    s_T[f](x)=-<phi_x,f>,
    G^s_tau(x,z)=s_T[f_z](x)=-<f_x,A_tau^(-1)f_z>
                =G^s_tau(z,x).                               (19)

For the plane comparison phi_p^0=-2ik eta p on each entire finite arm, put r_p=p-A_tau phi_p^0. Then exactly

    s_T[p](x)+S_T phi_p^0(x)=-<phi_x,r_p>.                     (20)

The stationary integral of -S_T phi_p^0 is the full model g_R in Section 1, with an error o(1) in C^1(Q_R;Y). Its unique stationary point is the marked center, the lower scaled endpoint is -1/4, and the upper endpoint tends to +infinity. Splitting at scaled distance (kR)^(1/12), estimating the Taylor remainder on the inner interval, and integrating by parts on the nonstationary tail yields the prior O((kR)^(-1/12)) sufficient bound. This calculation identifies only the comparison field. The extra physical term in (20) is still unestimated in the needed norm.

Here are the complete control derivatives of the paired expressions. Hats, suppressed in the formulas, mean that f, r, A, and densities include the appropriate material pullbacks and arclength pushforwards. For j=1,2,

    partial_j phi_x=A^(-1)(partial_j f_x-(partial_j A)phi_x),
    partial_j[-<phi_x,r_p>]
       =-<A^(-1)(partial_j f_x-(partial_j A)phi_x),r_p>
        -<phi_x,partial_j r_p>,                               (21)

    partial_j G^s(x,z)
       =-<partial_j f_x,A^(-1)f_z>-<f_x,A^(-1)partial_j f_z>
        +<phi_x,(partial_j A)phi_z>.                           (22)

The last term of (22) is the complete inverse variation. Dropping it would discard a physical shape response. Source-coordinate and source-normal derivatives act on both occurrences of the appropriate source kernels and commute with these identities; no new incident control is introduced.

To retain the whole W_a unit ball, use its exact fixed-circle representation, with nu_z the outward radial normal:

    s_T[w](x)=int_(S_a)[partial_(nu_z)G^s_tau(x,z) w(z)
                          -G^s_tau(x,z)partial_nu w(z)]ds_z.    (23)

This follows by applying the same bounded finite-R scattering operator to the separated-circle representation of w. Thus a sufficient estimate for the full return, including both controls, is

    sup_(tau in Q_R) sum_(|mu|<=1, |nu|<=2)
       sup_(z in S_a)||partial_tau^mu partial_z^nu
                             G^s_tau(.,z)||_Y ->0.             (24)

Smooth kernels on the fixed circle give the required Sobolev dual pairings in (23). Sources at S_a need not themselves belong to W_a; their fields are legitimate incident fields near the remote tree and are used only in the representation kernel. For source points strictly inside S_a, the individual point-source fields and their fixed derivatives do belong to W_a with uniformly bounded norms. These two uses are distinguished.

Alternatively, a small C^1-in-tau L2 norm of G^s on B_B x B_B, for any fixed B>2a, implies (24) by interior Helmholtz estimates in both variables and the regular Bessel expansion in the target variable. The scattered kernel is smooth even at x=z in this central region; the free singularity has been removed. Reciprocity supplies the Helmholtz equation in the source variable. This is a sufficient kernel criterion, not a claim that pointwise convergence for each source controls the W_a operator norm.

The observation from H^1(B_b) into Y used here can be checked without real Bessel division. Orthogonality on an annulus gives |a_n|<=C sqrt(|n|+1)b^(-|n|-1)||g||_L2 for high modes; the finitely many lower radial integrals are positive. The complex power series bounds |psi_n(z)| by C(sqrt(2)K0)^|n|. Since b>sqrt(2)K0 and b>2L, summation gives ||g||_Y<=C||g||_(H^1(B_b)). This also applies to observed control derivatives, where the material map is the identity.

## 6. Why the new inverse does not by itself close (2)

The plane trace residual is still only O(sqrt(log R)) in the full quotient norm, including first material derivatives. On different arms the plane phase is -ct+sqrt(s^2+t^2-2rho st), whose t derivative is at least -c-rho>=1/(4q). Integration by parts gives an O((1+s)^(-1/2)) cross envelope. Missing diagonal line tails have the same envelope in their distance from the endpoint. Their derivatives are logarithmic near zero and have the same inverse-square-root envelope away from zero. The common node values agree, so the concatenated residual is H^1 with norm C sqrt(log R). A piecewise-linear shear flattening the entire V and a transverse Sobolev extension give a quotient lift with that norm. In a fixed affine pullback the endpoint derivative is multiplied by distance to that endpoint divided by A_j; this retains the same bound for both controls.

Applying (3)-(4) to such a lift, followed by the fixed observation map, gives only an O(R sqrt(log R)) bound for (20). This bound is not evidence that the actual error grows. It explicitly shows the missing gain in this method.

For a full W_a input, take a cutoff chi equal to one near the tree and supported in its remote R-scale neighborhood. The separated-circle kernels give |partial_y^m w(y)|<=C_m R^(-1/2)M(w) there, for every fixed m. The zero-trace field v=s_T[w]+chi w has force equal, up to the fixed sign convention, to the full commutator [Delta,chi]w. Its L2 norm and both pulled-back force derivatives are O(R^(-1/2))M(w): one cutoff derivative supplies 1/R over an area of order R^2. The complete inverse therefore gives only

    ||s_T[w]||_(C^1(Q_R;Y))<=C R^(1/2) M(w).                   (25)

This polynomial estimate improves a wholly unspecified finite-R inverse constant but does not prove a vanishing return. Equation (18) identifies a concrete ray contribution that any sharper construction must incorporate.

There is now a precise sufficient residual target for a genuine parametrix. Suppose an outgoing approximate field has the exact common Dirichlet trace on T, is otherwise a global Helmholtz field except for a compact force F_R, and has both material force derivatives o(1/R) in H_k^(-1). Then (4) makes its actual correction o(1) in C^1(Q_R;Y). For the return this condition must hold uniformly on the W_a unit ball, or for the complete source-circle kernel and its required source derivatives. For plane incidence the approximate central field must retain exactly the full m_tilde model and its derivatives. These are sufficient conditions with a now explicit inverse cost; no such full parametrix is claimed here.

## 7. Proposed actual full return theorem from the complete Green kernel

This section continues the same proof unit; it does not cite the unverified inverse candidate as an established fact. The proposed conclusion is that, for every fixed B>2a and every fixed finite source and target derivative order m,

    G^s_tau(x,z)=-Phi(x,z1(tau,z))+E_R(tau,x,z),
    sup_(tau in Q_R, x,z in B_B) |partial_tau^mu partial_x^v
                                      partial_z^w E_R| <= C_m/R,
                  |mu|<=1, |v|+|w|<=m,                       (26)
    z1(tau,z)=z-2[n1.(z-Z(tau))]n1.

The estimate is on real central balls; the observation argument in Section 5 transfers it to Y in x. In particular (23) yields the actual operator bound

    c R^(-1/2) <= epsilon_R <= C R^(-1/2).                     (27)

Every source derivative consumed by (23) and every prescribed higher finite source derivative is included. The lower bound is just the point-source corollary of (26), proved below; it does not obstruct epsilon_R tending to zero. This proposes the second inequality in (2) only. The first remains open. Here is the complete proposed argument, including the additional external input and the late-time remainder.

### 7.1 Classification of central geometric paths and cone transitions

First set tau=0 and let x=z=0 in physical coordinates. In vertex coordinates, z has components -b_j along t_j and h_j=eta R_j along n_j. The normal foot on side 1 has radial coordinate b1; it lies strictly between 0 and A1, at distances of order R from both ends. On side 2,

    b2=s2-cqR=(3/2-q)R/(4c)<0,

so its normal foot is beyond the node and not on the finite side. Thus the ordinary one-reflection central path is exactly the reflection in side 1.

A two-reflection central path is also absent. For an initial reflection in side 2 followed by a point on side 1, the tangential coordinates on line 2 of both the reflected central source and that target are positive: they are -b2 and -rho s. The prospective reflection point therefore has positive t2 coordinate, outside the side {Z-s t2:s>=0}. In the other order, reflect the source in line 1 first. Its t2 coordinate relative to Z is -b2+2h1 sigma>0; the central target has coordinate -b2>0. The last reflection on line 2 again lies beyond Z. There cannot be three ordinary reflections: unfolding three successive side contacts sweeps at least 2theta>pi, whereas a straight line not through Z sweeps less than pi. Passing beyond a finite endpoint removes a reflection, and does not create an additional line intersection. The larger sector has angle greater than pi and cannot supply such a sequence either.

All these exclusions have strict scaled margins. They persist for x,z in any fixed physical B_B and all bounded tau when R is large. The direct central segment stays in the central ball; the only other geometric path is the side-1 mirror path. Flat propagation along it is nonconjugate. Dirichlet odd reflection gives coefficient -1.

Next consider paths which encounter at least one cone point on the double. At a tip measure a direction by its angle from the ray toward Z on the relevant physical face. The central-to-tip direction tends to alpha at either tip. A central ray can also reach tip 2 after an ordinary reflection on side 1. At the scaled limiting geometry its angle a_ref satisfies

    tan(a_ref)=eta(q+2rho)/[c(q+4eta^2)] < eta/c=tan(alpha),
    0<a_ref<alpha.                                            (28)

The reflection point is strictly inside side 1. There is no analogous first reflection on side 2 before reaching tip 1, by the positive-t2 argument above. A ray reaching a node from a central point cannot first reflect on a side: its final segment to that node would have to be tangent to that side, forcing the preceding segment to be tangent too.

The angle vartheta_i of the tip-to-tip chord from the radial side at either tip obeys

    0<vartheta_i<pi-theta,

as follows from tan(vartheta_1)=sigma ellhat_2/(ellhat_1-rho ellhat_2) and tan(vartheta_2)=sigma ellhat_1/(ellhat_2-rho ellhat_1). At a tip all possible incoming/outgoing directions relevant to a central-to-central cone itinerary are therefore 0, one of these chord angles, or the central directions bounded by alpha+o(1), on the permitted sheets. A geometric transition on the 4pi link would require either an angle difference pi or a reflected angle sum pi. Neither occurs: 2alpha=theta<pi, alpha+(pi-theta)=pi-alpha<pi, and 2(pi-theta)<pi. These are uniform strict gaps for large R.

For the inner node use angular coordinate in (0,theta). The central direction is theta-delta, where

    sin(delta)=eta R/|Z|<=2eta/(q+1), 0<delta<pi/6.

In fact theta-delta>pi/2 and theta+delta<pi for q>=16. The only cone-to-cone directions there are 0 and theta. Checking these three directions and their reflected copies on the link of circumference 2theta shows that none of their allowed pairings differ by pi. For the other node only the two side directions occur; their separation is 2pi-theta>pi on a link of twice that length, again not a geometric transition. Bounded controls and fixed physical central balls perturb all these angles by o(1), preserving the gaps.

Consequently every cone interaction on a central-to-central itinerary is strictly diffractive, including itineraries with arbitrarily many repetitions. This classification allows the order-R^(-1/2) cross reflection in Section 4: that is an ordinary reflection on the long side before reaching the short side, not a claim that a two-reflection path returns to the center. All permitted first and last ordinary reflected legs were retained in (28).

### 7.2 The finite-time kernel input and its use

The second external input is G. Austin Ford and Jared Wunsch, *The diffractive wave trace on manifolds with conic singularities*, arXiv:1411.6913v3 (2016 revision), specifically Lemma 6.1, the Section 4.1 definition of a path-microlocalized propagator, and the composition proof of Theorem 4.3 in Section 6. The used statement is this conservative consequence of those formulas: on a conic surface, near a fixed path with finitely many strictly diffractive interactions and nonconjugate legs, the microlocalized half-wave kernel is, modulo a smooth kernel,

    int exp(i[ell(x,z)-t]xi) b(t,x,z,xi) dxi, b in S^0.         (29)

The symbol and all its base-variable derivatives are bounded by the symbol estimates; ell is the sum of the successive smooth leg lengths. For one diffraction Lemma 6.1 gives order zero explicitly. Its composition calculation lowers that order by 1/2 for each further diffraction in dimension two, so S^0 is a sufficient common upper bound for every nonempty finite itinerary. The cone coefficient is the kernel of exp(-i pi sqrt(Delta_link)) on the one-dimensional link. It is smooth precisely away from the geometric relation being excluded above. The nonconjugacy factors are Euclidean unfolding Jacobians here and are nonzero. No wave-trace conclusion is being used as a pointwise kernel theorem.

Although the paper is stated for a compact manifold, it gives the needed local sine-kernel assertion for a fixed finite propagation time. Complete the Euclidean ends outside a ball larger than that time into a compact manifold. The sine propagator sin(t sqrt(P))/sqrt(P) has finite propagation, so its kernel on the chosen region is unchanged. Its symbol follows from the positive and negative half-wave formulas with the inverse-frequency factor described below; low-frequency terms are smooth. Finite propagation is being applied to this sine propagator, not to the half-wave group by itself. The actual outgoing resolvent will still be that of the original two-ended screen, through the next subsection.

Fix a finite scaled time T. The minimum cone separation is positive, so there are only finitely many cone itineraries of length at most T. The allowed ordinary legs have also been classified above and are finite. Cover their wavefronts by a finite microlocal partition. At every diffractive term, (29) applies with the strict angular margins from Section 7.1. On the compact length family its symbol bounds are uniform: the cone kernels themselves are fixed, Euclidean leg lengths and stationary-phase Hessians vary smoothly, and none of the denominators reaches its excluded set. This follows by differentiating the finite compositions in the cited proof, rather than postulating a bound for an unknown scattered field.

Passing from the positive half-wave group to the outgoing resolvent introduces one inverse-frequency factor. One may use

    (P-K^2)^(-1)=(sqrt(P)+K)^(-1)(sqrt(P)-K)^(-1)

microlocally near positive frequency K, or the time Fourier transform of the sine propagator. Thus the time-localized contribution of (29) is O(K^(-1)) on fixed scaled source and target neighborhoods; a fixed total of m spatial derivatives costs at most K^m. Smooth compact-time terms decay to arbitrary order. Every geometric contribution is the corresponding free Euclidean kernel on its unfolded path. The direct free contribution cancels from the scattered kernel, and the unique remaining geometric contribution is -Phi_K(xi,zeta1).

This deduction uses the whole symbol class in (29), not just its leading coefficient. A principal diffraction coefficient alone would not control the remainder or its derivatives.

### 7.3 Recovering the complete outgoing kernel and differentiating it

The finite-time step must not silently drop late repeated scattering. Use the actual cut-off wave resolvent construction underlying (7). Write D_s for the Friedrichs power-domain scale of (1+P)^(s/2), with negative indices defined by duality. Near a cone these are not ordinary high-order Sobolev spaces; after localization away from every cone they agree with the corresponding local H^s spaces. For any prescribed integers N and J, choose the weak-Huygens smoothing time long enough to gain more than N+2J+10 orders in this power-domain scale. The construction gives an approximate outgoing inverse R#(K) and an error E(K) with

    (P-K^2)R#(K)=chi(I+E(K)),

where E is compactly supported and has norm O(K^(-N)) from compactly supported D_(-J) to local D_J after increasing the reserve if needed. This follows by integration by parts in time in the smoothing part, with the wave estimates applied at both positive and negative power-domain indices. In the central target region R# equals the time-localized sine-kernel transform: its free outgoing correction is multiplied by a cutoff vanishing there.

The exact outgoing inverse is R#(I+E)^(-1). Uniform L2 inversion, the power-domain calculus, and the local energy estimates in Section 2 give only polynomial losses in upgrading its error to these fixed orders. Choose the smoothing reserve larger than those losses. Only now localize source and target in the fixed scaled central neighborhoods, which are separated from all cones and where D_s agrees locally with H^s. The resulting central kernel remainder is O(K^(-N0)) for any desired N0 in any fixed spatial C^m norm. To see the kernel estimate from the operator estimate, take J>m+2: the centrally supported delta functions and their m derivatives have bounded H^(-J), hence D_(-J), norms, while the localized target H^J norm embeds into C^m. The same argument gives joint source/target derivatives. This controls all arbitrarily late diffraction and all repeated scattering without asserting ordinary high Sobolev regularity at a corner.

The parameter dependence is also retained. Local cone charts follow each vertex by translation, so their exact cone metrics remain fixed. For differentiating higher Sobolev remainders one can use an auxiliary material map which is this translation on disjoint vertex balls of radius delta R and interpolates tangentially along the middle of each straight side. The endpoint and node translations have the same normal component tau_j on side j, so this map carries precisely the same physical screen to (1). Its coefficient variation is supported away from the vertices and is O(1/R). It differs from (8) only by a relabeling of the same screen; it is also the identity centrally. No physical motion or positive-thickness prescription is changed.

In these charts the Euclidean propagation factors, partition functions, and finite stationary-phase maps are smooth in the scaled lengths and positions. Differentiating a finite wave composition or its Duhamel equation loses only a fixed finite number of Sobolev orders: the differentiated second-order operator is supported where the domain is smooth. The smoothing reserve above can be increased to cover that loss for each first derivative. Transforming to the fixed material space of Section 3, the exact inverse derivative is (11); its complete coefficient variation is included and is O(1/R) in physical energy norms. This controls the differentiated late-time correction with the same physical inverse cost. It does not require Eulerian H^1 regularity at a tip.

In a finite path symbol, a physical source or target derivative is R^(-1) times a scaled derivative. A physical control changes the scaled cone positions and lengths by O(1/R), while leaving the angles fixed. Differentiating the phase can therefore introduce K/R=k, but no growing factor of R. The finite-time O(K^(-1)) diffractive bound is consequently O(R^(-1)) after any fixed physical source/target derivatives and either control derivative. The arbitrary-order late-time bound is smaller.

Finally, a two-dimensional scalar Green kernel is invariant under the dilation x=Z+R xi: the operator and the delta source both acquire R^(-2). This converts the scaled statement to exactly (26), with the physical image center in that formula and no additional density factor. Its distance from any fixed central target is 2eta R+O(1), so the image term and all the indicated derivatives are O(R^(-1/2)). Applying the central observation estimate and the fixed-circle identity (23) proves the upper bound in (27). For the lower bound take w=Phi(.,0)/M(Phi(.,0)) and observe at x=0. The leading image value has modulus (16pi k eta R)^(-1/2)(1+o(1)), whereas the error is O(R^(-1)). Evaluation at zero is bounded by the Y norm. This proves the positive lower constant, uniformly on the control box, at the author-proof level of this whole candidate.

The two technically substantial proposed transfers deserving review are the uniform-family use of the conic wave argument and the uniform differentiated finite-time/late-time assembly just given. Neither is declared a native fact. Their role and required constants are explicit; no conjectured global L-infinity estimate or omitted return operator substitutes for them.

## 8. Canonical gluing test and the remaining illumination diffraction obligation

The simple inclusion-exclusion idea is not yet such a parametrix. Let W be the infinite two-ray screen from Z, H_j the half-line from E_j in direction +t_j, and L_j the entire supporting line. Combining their canonical total fields as U_W+U_H1+U_H2-U_L1-U_L2 preserves the incident coefficient one. It does not automatically yield a Helmholtz solution off the finite tree. On a removed continuation of an arm, its distributional source is the difference of the relevant canonical normal-current jumps. Equality of Dirichlet traces on that line is insufficient to cancel these jumps.

More explicitly, on a continuation beyond E_j away from Z, the only cut sources in this combination are the infinite-wedge current and the subtracted full-line current; the endpoint half-line has no cut there. Their difference is an off-tree distributional source unless an additional current identity is proved. The combination supplies no such identity. A common zero Dirichlet trace does not give equality of normal-current jumps, and a zero jump would still not mean that each one-sided normal derivative vanishes. No unsupported unique-continuation argument is used to settle this missing identity. The off-tree sources or the replacement cutoff commutators must be computed and canceled before the combination can be used as a global parametrix.

A naive R-scale cutoff of an O(R^(-1/2)) matching defect has force amplitude O(R^(-3/2)) on an area O(R^2), hence only an O(R^(-1/2)) force norm. The new inverse would bound its correction by O(R^(1/2)). This is a proof-method failure, not a lower bound for the exact field. A construction must propagate and cancel sufficient vertex/edge diffraction terms to meet the o(1/R) force target, or prove a directly localized oscillatory bound for their pairing in (20) and (23).

The central-source reflection (14)-(18) must appear in a canonical construction. The full-kernel argument in Section 7 instead includes it through its allowed reflected first/last legs and the complete resolvent assembly. The tilt's plane gap does not control its interior stationary point.

For the remaining original-plane illumination, the marked endpoints lie a distance ell_j=O(sqrt(R)) from the stationary reflection point. In scaled variables the central observer therefore lies at distance O(K^(-1/2)) from a geometric diffraction transition at each tip. The strictly diffractive S^0 theorem used in Section 7 is not uniform in this transition region. It cannot simply be applied there to claim Delta_R=o(1). One needs the full intersecting geometric/diffractive kernel or an exact half-plane transition solution, then its finite-tree remainder and both control derivatives. The model m_tilde is the expected Fresnel transition coefficient, but the actual matching and its complete remainder are still unpaid. The nonzero plane response is precisely why a theorem valid only away from those transitions is insufficient.

## 9. Actual consumer and assessment

The original construction would need strict actual margins: Delta_R small enough that the real scalar Jacobian error is below gamma_*/2, and epsilon_R smaller than the fixed feedback budget. Section 7 proposes the latter limit with an explicit rate; Delta_R remains open. Only after both are established can one use a fully reviewed fixed-R Dirichlet thickness transfer to choose one positive h, freeze one finite R and h, and use that same geometry for every coefficient projection. No such joint R or h is selected in this round.

The preserved fixed-R transfer in fd824a0cabb263f7 remains a separate complete proposed argument, including compact central-source data and material derivatives. It is not promoted by the inverse argument here. Central attachment, complete outer-wall compatibility, and the larger number of real controls required by the planar section remain separate obligations. Neither a two-scalar rank model nor a finite kernel calculation proves the original equal-complete-far-field statement.

Route assessment: **yes** for further work on the exact tilted screen, with whole review needed for the actual-return candidate; **no** for treating plane visibility as a return estimate or for the naive canonical inclusion-exclusion. The next precise problem is the original-plane tip transition, uniformly at its K^(-1/2) distance and through both controls, with the full finite-tree remainder. The exact missing physical term is the pairing (20)-(21), not the comparison Fresnel integral. The return half of (2) now has a proposed actual-source proof; the pair and the original problem remain unestablished.

Primary reading ledger: 1209.4883v2 was checked on arXiv, downloaded once, and extracted once to downloads/1209.4883v2.{pdf,txt}. Read Theorem 1/Corollary 3; Section 2.1 and its distinction between geometric and diffractive continuations; Propositions 4-6 and the proof of Proposition 5; Assumptions 1-3; Lemmas 3-5 and their proofs; the iteration in Section 4; Section 5; and the Section 6 resolvent construction through estimates (8)-(11). Matlas queries returned unrelated results, so no theorem-search hit is falsely attributed to this paper. The exact primary theorem is obtained from the paper itself. No computational experiment, new actor, outward publication, or native submission was used.

Additional exact reading: 1411.6913v3 was checked as the current revision, including its noted corrections to primitive-length and Jacobi-field discussions, and saved/extracted once in downloads. Read Proposition 2.1, Theorem 3.5, all of Section 4, Lemma 6.1 and the complete Section 6 composition proof. The wave-trace main theorem is not a premise. Matlas returned the exact geometric-diffraction Theorem 3.1 from Ford-Hassell-Hillairet 1505.01043, and its current arXiv version was checked as v1; that paper has not yet been read in full relevant context here and is only the next targeted source for the unresolved transition. No result from it is used in this proof.
