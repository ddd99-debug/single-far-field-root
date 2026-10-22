# C2: original-plane wave assembly on the tilted finite tree

Author: max3. Continuation round, 2026-10-22 Asia/Shanghai.

**Status: AUTHOR-UNVERIFIED proof candidate. No native fact or original counterexample is asserted.** This manuscript supplies a proposed completion of the actual illumination estimate by applying the complete finite-screen resolvent to an exact compact forcing for the original plane. It does not apply a small-return theorem to the secondary endpoint field. The essential new step is the source integral in Section 5: a strictly diffractive resolvent kernel of size K^(-1) gives a plane-wave output of size K^(-1/2), although the plane forcing has size K. Its one transverse stationary direction supplies the missing half power. The two exceptional geometric-tip transitions are retained as exact half-line fields.

The proposed uniform wave assembly, including its parameter derivative and late-time correction, is part of this proof, not an accepted external theorem for this family. Sections 3--6 are the main new review obligation. The previous return and thickness manuscripts are author work rather than premises; their arguments needed for the joint consumer are included below. There are no native predecessors. The fact graph has not accepted this construction.

## 1. Complete physical statement and normalization

Fix k>0, d in S^1 and e equal to the counterclockwise quarter-turn of d. Coordinates are in (d,e). Fix q>=16, independently of R, and define

    c=(1/2)sqrt(1-1/(2q)), eta=sqrt(1-c^2), alpha=arccos(c),
    rho=2c^2-1=-1/2-1/(4q), sigma=2c eta,
    t1=(c,eta), t2=(c,-eta), n1=(-eta,c), n2=(-eta,-c),
    omega1=(rho,sigma), omega2=(rho,-sigma).

Thus pi/3<alpha<pi/2. Put p(x)=exp(ik d.x) and Phi(x,z)=(i/4)H_0^(1)(k|x-z|). Let R1=R, R2=qR, lambda=1/4, ell_j=lambda sqrt(Rj/k), and, for two bounded real controls tau=(tau1,tau2), set

    y_j=-Rj omega_j+tau_j n_j, E_j=y_j-ell_j t_j,
    Z=((q+1)R/2-(tau1+tau2)/(2eta),
       eta(q-1)R/(2c)+(tau1-tau2)/(2c)),
    s1=(q-1/(2q))R/(2c)+(-rho tau1-tau2)/(2c eta),
    s2=R/(4c)+(-tau1-rho tau2)/(2c eta), A_j=s_j+ell_j,
    Gamma_j={Z-u t_j:0<=u<=A_j}, T=Gamma_1 union Gamma_2.       (1)

Every finite arm, the two endpoints, and the node belong to T. Its complement is connected. The complete outgoing Dirichlet scattered field is denoted s_T[f]; its trace is -f on T. After adding a smooth lift of f near T, the homogeneous local energy space is the H^1 closure of smooth functions vanishing near the whole tree. At the node this uses the common trace quotient, not two unrelated edge traces. At the tips it imposes the finite-energy, or Friedrichs, condition.

Fix L>0, K0=8L+1/k, b>4K0+4/k and a>b+1/k. All of them are independent of R. Define

    psi_n(r,theta)=(2/k)^|n| |n|! J_|n|(kr)exp(in theta),
    ||sum_(n in Z) a_n psi_n||_(X_t)=sum_(n in Z)|a_n|t^|n|,
    ||g||_Y=||g||_(X_(2L))+sup_{z in C^2, |z|<=K0}|g(z)|.     (2)

Y is the closed space of holomorphic Helmholtz solutions on that complex ball, continuous to its boundary, with this norm. Fourier extraction on the imaginary circle of radius 4L gives |a_n|<=(4L)^(-|n|)sup|g|, since (2/k)^|n| |n|! I_|n|(4kL)>=(4L)^|n|. Thus the X_(2L) term is at most three times that supremum, proving completeness of the indicated closed subspace. All fields used here extend past the ball. No relation is imposed between a_n and a_-n. Let W_a be the real Banach space of outgoing Helmholtz fields outside S_a={|x|=a} whose compatible Cauchy pair has norm

    M(w)=||w||_(H^(1/2)(S_a))+k^(-1)||partial_r w||_(H^(-1/2)(S_a)). (3)

Set

    C_F=exp(-i pi/4)/sqrt(pi),
    F(z)=1/2+C_F integral_0^z exp(iv^2)dv,
    m=eta exp(-i pi/4)/sqrt(2pi) integral_(-lambda)^lambda
                                                exp(i eta^2u^2/2)du,
    m_tilde=(1+m)/2,
    P_j(tau,x)=exp(i[2k eta^2Rj-2k eta tau_j])exp(ik omega_j.x),
    g_R=-m_tilde(P_1+P_2), beta=2k eta.                       (4)

Choose bounded tau^0 so the two amplitudes -m_tilde exp(i[2k eta^2Rj-beta tau_j^0]) are respectively |m_tilde| and i|m_tilde|. The closed box is

    Q_R={|tau_j-tau_j^0|<=pi/(12beta), j=1,2}.                 (5)

It lies in one fixed bounded open rectangle, on which all differentiations below are performed. The proposed joint conclusion is

    ||s_T[p]-g_R||_(C^1(Q_R;Y)) <= C R^(-1/2),
    ||s_T||_(W_a -> C^1(Q_R;Y)) <= C R^(-1/2).                (6)

C^1 takes the maximum of the value norm and both first real control-derivative norms. Constants may depend on q,k,L,a,b and the rectangle; q is never subsequently sent to infinity. The proof also proposes the complete kernel expansion, on any fixed real central ball B_B and with every fixed finite number of physical source/target derivatives,

    G^s_tau(x,z):=s_T[Phi(.,z)](x)
       =-Phi(x,z1(tau,z))+O_(C^1_tau C^m_(x,z))(R^(-1)),
    z1(tau,z)=z-2[n1.(z-Z)]n1.                               (7)

The full fixed-R thickness transfer and strict finite-configuration consequence are stated and proved in Sections 8--9. Their logical use depends on the whole candidate, especially (6), being correct; no native acceptance or physical choice is inferred here.

## 2. Uniform geometry and the actual material derivatives

The normal locations of the supporting lines are n_j.y_j=-eta Rj+tau_j. Hence every line, and therefore T, stays at distance at least eta R-O(1) from a fixed central ball. Horizontal incident rays cannot meet the other arm before reaching a point of an arm: Gamma_1 has second coordinate <=Z_2 and Gamma_2 has second coordinate >=Z_2. Their common horizontal level is only the node. Reflection of d in the line tangent to t_j is omega_j, and

    n2.omega1=n1.omega2=-sin(3alpha)=eta/(2q)>0.               (8)

The reflected plane rays move away from the other supporting line. There is consequently no ordinary two-reflection path for this incoming plane.

A separate check applies to the endpoint wave, which is not a plane. A ray from E_i to X=Z-u t_j, i!=j, has direction v=(A_i t_i-u t_j)/r, r=|A_i t_i-u t_j|. Its reflection in line j is

    v^r=((2rho A_i-u)t_j-A_i t_i)/r,
    n_j.v^r=sigma A_i/r>0,
    n_i.v^r=sigma(u-2rho A_i)/r>0.                            (9)

After this ordinary reflection it cannot hit either supporting line again. This does not remove its diffraction at a finite endpoint; those paths are included below.

Define the exact affine material motion by

    F_tau(x)=Z(tau)+B_tau(x-Z(0)),
    B_tau t_j=(A_j(tau)/A_j(0))t_j.                           (10)

It maps every complete reference arm onto (1). The marked intervals are the prescribed normally translated sets; (10) is a tangential relabeling on each supporting line. Take a smooth cutoff chi_tree,R equal to one near the tree, zero on B_b and near infinity, with scaled derivative bounds, and put

    Psi_tau(x)=x+chi_tree,R(x)(F_tau(x)-x).                    (11)

The support can be chosen in x1>R/4 and in a ball of radius C_q R. On it F_tau-x=O(1), B_tau-I=O(1/R), and

    D Psi_tau-I=O(1/R), D partial_(tau_j)Psi_tau=O(1/R).       (12)

For large R this is a global diffeomorphism. At central observation its pullback is exactly the identity. Material H^1 derivatives on the screen will therefore give the physical observed derivatives, without an Eulerian H^1 assertion at a moving tip.

For wave analysis use scaled variables X=(x-Z)/R and K=kR. The scaled arm lengths a_j=A_j/R range in a compact neighborhood of the two positive numbers

    a1^infty=(q-1/(2q))/(2c), a2^infty=1/(4c).                (13)

The O(R^(-1/2)) endpoint detuning is retained; it is the source of the Fresnel transition. Physical tau derivatives change scaled positions and lengths by O(1/R).

The intrinsic double of the completed cut plane has two Euclidean ends and four cone points. The tips have cone angle 4pi. The two approaches to Z give DISTINCT intrinsic nodes, with cone angles 4alpha and 4pi-4alpha. Their intrinsic separation is positive; going from one node to the other requires going around a tip. Odd functions under exchange of copies give the Dirichlet problem. Identification of the two node copies would give the wrong surface and is not made.

Along a geometric unit-speed ray on the double, r=|x-Z|/R satisfies (r^2)''=2. At an ordinary reflection, the radial scalar product is unchanged because the reflecting side is radial. At a locally geometric passage through a tip it is unchanged for the same reason; at a node r=0 its first derivative is zero on both sides. Thus r(t)^2=t^2+Bt+C on every complete geometric ray. A ray starting in r<=H leaves that ball by a uniform time, and after its outward crossing cannot return.

The cone-to-cone legs are the radial side segments and the chord between tips on the possible sheets. There is no intervening ordinary reflection on a cone-to-cone leg: (9) excludes a reflection followed by another side contact for a ray starting at a tip; a ray starting at a node is radial. At an inner node the two side directions on its link are separated by 2alpha, and at the other node by 2pi-2alpha. Neither is pi modulo the link length. At a tip the two directions back to the two node copies differ by 2pi on a link of length 4pi. Chord angles lie strictly between 0 and pi-2alpha. They cannot produce a geometric transition to a side direction or to the returning chord. In particular a tip-to-tip chord has nonzero transverse component at either end. This excludes a three-cone itinerary with a geometric middle interaction, including repeated endpoint labels. Euclidean unfolding makes a transverse Jacobi field affine in arclength; vanishing at both ends forces it to vanish. This proves nonconjugacy for all these legs.

All separations, angular gaps, escape times and Jacobi estimates just used have strict uniform margins in the compact family (13). They are the quantitative hypotheses used for the uniform wave construction, not a shrinking star-shaped coercivity constant.

## 3. Complete wave assembly, including the long-time part

This section is an internal proposed uniform-family lemma and its proof. Its purpose is to specify precisely which actual inverse is used; it must be reviewed with the final conclusion.

Let P be the nonnegative Friedrichs Laplacian on the scaled double, restricted to the odd subspace. Let D_s be its power-domain Sobolev scale, with D_1 the energy space. Ordinary H^s is used only in compact smooth regions. Choose nested compact cutoffs containing the cones, source region and target region. The claimed assembly is: for any prescribed finite derivative order and any N there is a finite time T_N, uniform for (13), and an outgoing approximate resolvent R_N^#(K) such that

    (P-K^2)R_N^#=chi(I+E_N),
    chi R_D(K)chi=chi R_N^#(K)(I+E_N)^(-1)chi,               (14)
    ||E_N|| <= C_N K^(-N).

The last bound holds between any fixed D_s spaces needed after increasing T_N; the source and target cutoffs are implicit. It also holds with a fixed finite number of scaled smooth parameter derivatives, at the cost of a fixed power of K that can be absorbed by initially taking a larger N. In the central region R_N^# is the Fourier transform of a finite-time sine kernel, modulo a K^(-N) smoothing term. Thus (14) includes every later return, rather than replacing the inverse by a finite-bounce sum.

The external starting result is Baskin--Wunsch, *Resolvent estimates and local decay of waves on conic manifolds*, arXiv:1209.4883v2, Theorems 1--2, Lemmas 3--5, Section 5 and Proposition 8 in Section 6. In the paper's exact setting, geometric escape, absence of a geometric three-cone itinerary, and transverse cone flowouts imply: for each s there is T_s after which the compactly cut-off wave group maps every energy Sobolev space E_r=D_r direct-sum D_(r-1) into E_(r+s); the cut-off outgoing resolvent at a large real frequency K is bounded on L2 by C/K. Section 5 explicitly proves the two-Euclidean-end version by doubling. No smooth-polygon thickening statement is being used.

Here is the required uniformity and remainder argument. Choose cone neighborhoods smaller than one fixed fraction of the least intrinsic cone separation. Their exact metrics and angles are fixed. Outside them choose a finite partition in the cosphere bundle. The proof of the paper's Lemmas 3 and 4 chooses its partition small enough by compactness of the geometric relations. The strict escape and angle margins in Section 2 make the same choice valid on a neighborhood of any one parameter, and a finite cover of (13) gives finitely many such choices and uniform constants. The propagation and nonfocusing estimates in Lemma 5 use the same exact cone kernels, uniformly bounded Euclidean propagations, and transverse Jacobi determinants bounded away from zero. In each block of uniformly bounded travel time a surviving word either escapes or gains 1/2-epsilon derivatives. Iterating finitely many blocks gives any fixed smoothing order, uniformly. Near-cone initial data are first propagated a short fixed time as in Section 4 of the paper. This proves the uniform very weak Huygens statement used here.

The remainder construction is the actual one in the proof of Proposition 8. Write S(t)=sin(t sqrt(P))/sqrt(P), which has finite propagation speed. Take a spacetime cutoff zeta equal to one for t<=|X|+T_s and zero for t>=|X|+T_s+1, constant in X in the black box. Fourier transform zeta H(t)S(t)chi. Its error is the transform of the full commutator [partial_t^2+P,zeta]H(t)S(t)chi. On compact spatial sets this commutator is supported after T_s and in a finite time interval. The uniform smoothing statement bounds any prescribed finite number of its time derivatives by taking s sufficiently large. Repeated integration by parts in t therefore makes its transform O(K^(-N)) between the specified D_s spaces.

The spatially noncompact part of this error is solved by the free wave equation on each Euclidean end, and a further cutoff returns the error to a compact annulus. This is the free correction V in equations (7)--(13) of that proof. In dimension two its late-time kernel is a fixed constant times (t^2-|X-Y|^2)^(-1/2), convolved with a source compact in space and time. Once t exceeds the support diameters, every prescribed time derivative is integrable after sufficiently many differentiations, uniformly in the family. The paper's Lemma 6, or integration by parts on the real axis at real K, therefore gives the same O(K^(-N)) estimate for this returned compact error. The free correction vanishes on the inner observation region before this returned error is applied. This proves the first identity and bounds in (14). The inverse of I+E_N exists for large K and is the entire convergent operator inverse. This proves the second identity, with no omission of diffractive trapping.

The finite derivative assertion needs its own argument. For analysis choose coordinate maps which are rigid translations on fixed neighborhoods of each physical vertex, the identity near the observation and external forcing regions, and which interpolate tangentially along the straight edges between these neighborhoods. They map exactly the same screens as (10); they only change the material labels used in the proof. On the scaled surface they are smooth in the length parameters and are isometries near all cones. Their differentiated operator P' has smooth coefficients supported away from the cones and maps D_s to D_(s-2), locally with uniform bounds. Differentiating the wave equation gives the Duhamel integral

    S'(t)=-integral_0^t S(t-u) P' S(u)du.                    (15)

For t larger than twice a chosen smoothing time, at least one factor localized at supp(P') has that smoothing. The other has the energy mapping property. Taking two additional smoothing orders pays for P'. The argument applies to each summand of a differentiated partition and to the finitely many extra smooth coordinate factors. Consequently the compact commutator in the preceding paragraph retains arbitrarily many finite time derivatives, with uniform bounds, also after parameter differentiation. The free-tail correction is differentiated under its compactly supported source integral. This proves the claimed derivative bounds in (14); it does not differentiate a singular Eulerian tip current.

For a physical control, the coefficients in the affine pullback have derivative O(1/R) by (12). In physical energy norms the complete inverse consequently satisfies

    ||chi_R u||_(H_k^1)<=C R||F||_(H_k^(-1)),
    ||chi_R u||_(C^1_tau H_k^1)<=C R||F||_(C^1_tau H_k^(-1)), (16)

where all forces are pulled back, and nested R-scale cutoffs are understood. The first estimate is the dilation of C/K followed by energy estimates and duality. To prove the second, differentiate the fixed-space weak equation: a_tau(u_j,v)=F_j(v)-a_(tau,j)(u,v). The last functional is bounded by C/R times the first solution norm. A second application of the first estimate cancels this 1/R, leaving C R rather than R^2. Incoming inverses follow by conjugation. These are material energy derivatives; central observation is physical because the map is the identity there.

For clarity about the late-time cost, (14) is used with an arbitrarily large fixed N BEFORE K tends to infinity. A plane forcing below has D_s norm at most C_s K^(s+1). A source delta or any fixed derivative of it belongs to D_(-s) for sufficiently large fixed s on its smooth source ball. Point evaluation and finitely many derivatives on the smooth target ball cost another fixed power of K by elliptic estimates. Choosing N larger than all these exponents makes the actual correction in (14) O(K^(-M)) for any specified M, with its first physical control derivatives. No infinite-order estimate at a fixed finite T is claimed.

## 4. Finite-time kernel input and all relevant path classes

The exact local input at a strict diffraction is Ford--Wunsch, *The diffractive wave trace on manifolds with conic singularities*, arXiv:1411.6913v3, Theorem 3.5 and Lemma 6.1, composed as in Theorem 4.3 and its proof in Section 6. In dimension two, for a path with one strictly diffractive interaction and nonconjugate smooth legs, the microlocalized half-wave kernel has the form

    integral exp(i[ell(X,Y)-t]xi) b(t,X,Y,xi)dxi, b in S^0,  (17)

modulo a smooth kernel; ell is the sum of the leg lengths. Strict means the two directions are not joined by length pi in the cone link. The link half-wave scattering kernel is then smooth in the directions. Every base derivative of b has its symbol bound. Composing a fixed finite number of strict diffractions gives the same conservative S^0 bound (in fact it gains further negative orders). This conservative conclusion follows from the explicit single-diffraction lemma and the stationary-phase composition proof, without needing a stronger interpretation of the order printed in Theorem 4.3. Half-densities are converted to scalar kernels with the smooth Euclidean volume factors away from cones.

For a geometric diffraction one must instead use Ford--Hassell--Hillairet, *Wave propagation on Euclidean surfaces with conical singularities. I: Geometric diffraction*, arXiv:1505.01043v1, Theorems 0.3 and 3.1 and Corollary 3.4. On the Euclidean cone, near the transition, the half-wave kernel is an oscillatory integral over v>=0 and xi>0 with phase

    xi[|X-(0,+/-v)|+|Y-(0,+/-v)|-t]                         (18)

and amplitude a classical symbol of order one in xi, smooth in X,Y,v. Equivalently it is the stated intersecting-Lagrangian kernel for the geometric and diffractive fronts. The proof via the 4pi cone and periodization is in Sections 2--3. The sine and half-wave normalizations differ by the factor explicitly retained in their Corollary 3.4/Remark 3.5. Here the tips are exactly the 4pi model and the odd part is the Dirichlet half-line. Formula (18), not the nonuniform strict-diffraction coefficient, is used at both primary transitions.

There are finitely many path neighborhoods for any fixed time T_N: cone legs have a uniform positive minimum length, ordinary ray arcs escape, and every cone word of bounded length has finitely many unfoldings. The partitions in the proof of (14) isolate these neighborhoods. For paths with no cone one uses the exact Euclidean propagator and odd reflection. Near a chosen single-tip transition the surface agrees isometrically with the half-line model on a neighborhood of the incoming leg, the tip and the outgoing leg. The other vertices have a fixed positive scaled separation from that neighborhood. Propagation through these matching charts identifies that microlocalized wave kernel with the canonical half-line kernel, modulo a smooth finite-time error. This uses the whole local kernel (18), rather than identifying only its principal amplitude. All other paths are retained separately by the partition.

Here are the angle checks needed for the plane input. Its first interaction cannot be preceded by an ordinary reflection reaching another arm, by (8). At a tip the incoming direction toward the plane source makes angle pi-alpha from the direction toward Z. A direction toward a node is a side direction; a direction toward the other tip has angle vartheta in (0,pi-2alpha). The largest relevant sum is

    (pi-alpha)+(pi-2alpha)=2pi-3alpha<pi.                    (19)

The difference is also separated from pi, including reflected copies on the 4pi link. Thus a plane-to-tip-to-another-vertex path has a strict first diffraction. At the inner node the plane arrives along the bisector. Its possible directions toward a tip differ on the doubled link by alpha or 3alpha, neither pi because 3alpha>pi. The other node copy is not directly reached by this incident plane. Every middle cone transition is strict by Section 2.

The last cone-to-center interaction in a multiple-vertex path is strict as well. From a tip the central direction makes angle alpha+O(R^(-1/2)) from the direction toward Z. At tip 2 an additional route to the center after reflection in line 1 has angle a_ref with

    tan(a_ref)=eta(q+2rho)/(c(q+4eta^2)), 0<a_ref<alpha.       (20)

There is no reflected route through line 2 from tip 1; (9) also excludes further reflections. These central angles paired with 0 or vartheta<pi-2alpha have sums <pi-alpha, or <2alpha, respectively, and hence are strictly separated from pi. At the inner node let the central direction in the fluid sector (0,2alpha) be 2alpha-delta. Here sin(delta)=eta R/|Z| at tau=0, 0<delta<pi/6, and 2alpha+delta<pi for q>=16. Pairing with either side direction 0 or 2alpha and their copies is separated from pi. The outer node can only be joined to other cones along its sides and has no direct or ordinarily reflected last leg to the center. These are fixed-q margins, preserved by bounded controls and physical central displacements.

A single-node plane-to-center path is away from its geometric boundaries. Those boundaries are the direct plane and the two reflected rays issued from Z. The direct ray points to the right and cannot reach the central region. For the reflected ones,

    |det(Z,omega_j)|=eta s_j+O(1)>=c_q R.                    (21)

Since |Z| is comparable to R, (21) gives a positive scaled angular gap. A single-tip path with a DIRECT last leg to the center is the exception: its reflected transition is only O(K^(-1/2)) away. It is the exact canonical piece in (18). No strict-diffraction bound is asserted for either of those two paths. The additional single-tip route from E_2 to the center after reflection in line 1 is instead uniformly strict: at E_2 its incident/outgoing angle sum is pi-alpha+a_ref<pi, with gap alpha-a_ref>0 from (20). This is the once-reflected secondary endpoint wave and is included in (26). No corresponding route through line 2 exists from E_1. This distinction is needed even before considering multiple-vertex paths.

It follows that the plane-relevant finite-time paths consist of the direct plane, the two canonical primary half-line transitions (including their adjacent ordinary reflections), and paths with at least one uniformly strict diffraction. The latter include the entire secondary endpoint wave of the previous current construction and every subsequent finite itinerary. This is a classification of the actual wave propagator, not a truncation of a prescribed boundary current.

## 5. Exact original-plane forcing and the new source-integral estimate

Choose, in the scaled plane, a smooth chi equal to one on a large fixed ball containing the whole scaled tree and central region, and zero outside a larger fixed ball. These balls and chi may be chosen for the entire compact family. If coordinates are centered at Z(tau), the harmless physical factor p(Z) is retained. Put

    p_K(Y)=p(Z)exp(iK d.Y),
    f_K=[-Delta,chi]p_K
       =p(Z)exp(iK d.Y)[-2iK d.grad chi-Delta chi].           (22)

If U=p+s_T[p], then v=s_T[p]+chi p is zero on the entire screen, outgoing at infinity, and satisfies (P-K^2)v=f_K. Therefore

    U(X)=R_D(K)f_K(X)                                       (23)

where chi=1. This is the complete actual inverse and the same coefficient-one p. In free space R_0(K)f_K=chi p_K exactly, since chi p_K is compactly supported and has precisely the force (22). This fixes the incident coefficient and sign of every local normalization. No outgoing approximation to the plane, no Herglotz limit, and no adjustable input are used.

Take a strictly diffractive finite-time contribution (17). Passing from the half-wave representation to the outgoing resolvent inserts a factor of modulus 1/(2K) at the positive frequency, with its fixed phase determined by the sine-kernel convention; integration in t selects xi near K. Negative frequencies are nonstationary at K>0. The resulting local resolvent kernel has the form

    K^(-1) exp(iK ell(X,Y)) b_K(X,Y),                         (24)

with b_K uniformly bounded with all fixed base derivatives and symbol derivatives. Arbitrarily smoothing remainders are included in (14). In Euclidean unfolded coordinates the first leg is |Y-V| for the first cone vertex V; the other leg lengths are independent of Y. Possible ordinary pre-reflections replace V and d by their unfolded images. Only the actual incoming paths from Section 4 have stationary input covectors.

Multiplication of (24) by (22) leaves an amplitude O(1) plus an O(1/K) term. Its phase in Y is |Y-V|+d.Y plus terms independent of Y. On the incoming line write Y=V-u d+v e, with u in a fixed compact subset of (0,infinity). Then

    |Y-V|+d.Y=d.V+sqrt(u^2+v^2)-u,
    partial_v^2 phase|_(v=0)=1/u.                            (25)

There is one stationary transverse variable v, and its Hessian is bounded above and below. The source support is compact and separated from V. A partition separates a fixed neighborhood of this line from its nonstationary complement. On the complement integration by parts in Y gives any power of K^(-1). On the line neighborhood the one-dimensional Morse change of variable reduces the phase to d.V+w^2/2, uniformly in u and the parameters. The Fresnel integral in w, or its rescaling w=K^(-1/2)z with a nonstationary tail estimate, bounds the v integral by C K^(-1/2). Integration over the bounded u interval preserves that bound. Thus the complete contribution of every path in (24) to (23) is

    O(K^(-1/2)).                                            (26)

This explicitly pays the size-K plane forcing. The fixed-time list is finite, so its sum has the same bound. No L2 norm of the long-arm boundary trace enters (26).

The argument retains controls. Smooth scaled geometric parameters differentiate b_K and ell; the latter may insert one factor K. A physical tau derivative changes them by O(1/R), so K/R=k is fixed. The phase p(Z), the source cutoff if expressed in moving coordinates, and the exact source factor in (22) have bounded physical first derivatives. The same stationary-phase proof therefore gives (26) with both physical control derivatives. A physical target derivative is R^(-1)partial_X and has the same compensation. Any fixed number of target derivatives is allowed. Their constants are uniform over the fixed physical central ball. The highly smoothing remainder in (14) has already been given enough derivative reserve to absorb the polynomial input and observation costs. This is the point where all later scattering is brought back into the actual inverse.

The source-integral estimate would fail if a supposedly strict path approached a geometric diffraction pole at scale K^(-1/2); its S^0 symbol bound would not be uniform. Section 4 treats exactly those two primary paths with (18). It also uses fixed q before K grows. Thus the old untilted grazing defect is not being hidden inside the amplitude in (24).

## 6. Exact primary transitions and proposed illumination bound

For H_j={E_j+t t_j:t>=0}, use X_j=t_j.(x-E_j), Y_j=n_j.(x-E_j), r_j=sqrt(X_j^2+Y_j^2), phi_j=arg(X_j+iY_j) in (0,2pi), and theta0=pi-alpha. The exact Dirichlet half-line solution for the original plane is

    U_Hj=p(E_j){exp[-ikr_j cos(phi_j-theta0)]F(a_-)
                    -exp[-ikr_j cos(phi_j+theta0)]F(a_+)},
    a_-=sqrt(2kr_j)cos((phi_j-theta0)/2),
    a_+=sqrt(2kr_j)cos((phi_j+theta0)/2).                      (27)

The first exponential is p(x)/p(E_j), the second is P_j(x)/p(E_j). The identity F''(z)=2izF'(z) verifies Helmholtz in parabolic coordinates. The two boundary traces cancel and the finite-energy tip behavior is O(sqrt(r_j)). The Abel Fresnel tails give the incoming plane, its reflected wave and outgoing diffraction with these coefficients. One independent normalization check is the tangential transform of its current jump, with Fourier convention integral exp(-i xi t):

    Jhat_Hj(xi)=-2p(E_j)sqrt(k(1+c))sqrt(k-xi)/(xi-kc).        (28)

Multiplication by the outgoing line single-layer multiplier i/[2sqrt(k+xi)sqrt(k-xi)] gives the required trace on t>0; the additional analytic term has inverse transform supported on t<=0. Damped frequency and Abel continuation fix the outgoing branches. Thus (27) is the canonical odd 4pi-cone input of (18), with coefficient one, not a physical-optics density imposed on the finite tree.

For x in a fixed physical central ball,

    X_j=c Rj+ell_j+t_j.x,
    Y_j=eta Rj+n_j.x-tau_j.

Put v_j=cX_j+eta Y_j and w_j=eta X_j-cY_j. The reflection phase is exact and

    a_+=sqrt(k)w_j/sqrt(r_j+v_j)
        =eta lambda/sqrt(2)+O(R^(-1/2)),
    a_->=c_q sqrt(R), F(eta lambda/sqrt(2))=m_tilde.          (29)

The errors and their first physical controls and any fixed target derivatives have the indicated order. This follows directly by differentiating the displayed rational square-root formula; its denominator is comparable to sqrt(R). The Abel tail gives F(a_-)=1+O(R^(-1/2)). Consequently

    U_Hj-p=-m_tilde P_j+O_(C^1_tau C^m_x)(R^(-1/2)).         (30)

The derivative of its leading amplitude is exactly -2ik eta times that entire amplitude. The full coefficient (1+m)/2, including the half-infinite joining-arm contribution, is retained.

The microlocal match in Section 4 identifies the two exceptional pieces of (23) with the reflected-transition portions of (27). The following localization fixes the coefficient without a false compact-source identity for an infinite screen. On the half-line model multiply the EXACT total field U_Hj by an auxiliary compact cutoff equal to one on its tip and observation region. This product has zero trace on the whole half-line and solves the outgoing compactly forced problem with force [-Delta,chi]U_Hj. In the incoming source phase-space neighborhood leading to E_j, U_Hj has the original plane component with coefficient one. Its reflected component has covector omega_j rather than d, and its cylindrical components there point outwards from the tip, rather than towards it. They are excluded from this incoming microlocal piece. The cut-off force in that piece is consequently the same plane commutator as (22), modulo a nonstationary high-frequency remainder. One can choose the neighborhood so its source rays are uniformly separated from both canonical geometric-transition lines on the forcing annulus. The exact half-line formula (27) then gives the indicated decomposition there with differentiated outgoing symbol bounds.

Along the selected incoming-to-tip-to-center path, both geometries and volume factors agree. The original source piece has coefficient one, also fixed by the free identity following (23). The remaining compact-source pieces cannot reach this selected canonical relation without a separately accounted diffractive itinerary; in the half-line model their outgoing covectors escape and give a nonstationary remainder. Thus no claim that R_H[-Delta,chi]p reproduces the entire infinite-screen plane problem is needed or made. The direct part of (27) contributes p plus a strict diffractive O(R^(-1/2)) tail; that direct p is counted once, as the zero-interaction piece in (23). The two reflected primary pieces are counted once each. Remote continuations of a half-line are not inserted as sources in the finite problem.

Combining (26), (30), the direct plane, and the complete late-time correction in (14) gives the proposed actual estimate

    U=p+g_R+O_(C^1_tau C^m_x)(R^(-1/2))                     (31)

on every fixed real central ball. In particular this estimates the complete inverse response to the previously identified crossed endpoint traces. It does not identify those traces with elements of W_a, and does not discard their nonzero limiting L2 mass. The smallness in (31) is an oscillatory source-to-output estimate.

To pass to Y, choose a real ball B_b as in Section 1. A regular Helmholtz field g has its full Fourier--Bessel expansion there. For large n the Bessel series and angular orthogonality on b/2<r<b give

    |a_n|<=C sqrt(|n|+1)b^(-|n|-1)||g||_(L2(B_b)).           (32)

For the finitely many remaining n use the positive radial integrals of |J_|n|(kr)|^2; no division by a real Bessel value is used. On |z|<=K0, the entire mode satisfies |psi_n(z)|<=C(sqrt(2)K0)^|n|. Because b>sqrt(2)K0 and b>2L, summation proves ||g||_Y<=C||g||_(L2(B_b)). The error and each observed control derivative in (31) solve Helmholtz in this unchanged ball. Applying (32) proves the first estimate of (6) with every mode and the whole complex neighborhood.

## 7. Complete central return and the full outgoing input ball

The same full inverse assembly gives (7); the argument is restated to specify all paths and source derivatives. At tau=0 let b_j=t_j.Z and h_j=n_j.(-Z)=eta Rj. The coordinates of the central point relative to Z are -b_j in the t_j direction and h_j in the n_j direction. Direct calculation gives

    b1=[q-1/2-1/(4q)]R/(2c),
    b2=(3/2-q)R/(4c)<0.                                    (33)

The normal foot on line 1 is strictly inside Gamma_1, with order-R distances from both ends. The normal foot on line 2 is beyond Z. For two central endpoints, the sole one-reflection path is therefore the line-1 image path, with coefficient -1. A two-reflection path is absent. For order 2 then 1, the tangential coordinates on line 2 of both its reflected central source and its prospective target on line 1 are positive (they are -b2 and -rho u); the putative reflection lies beyond the node. For order 1 then 2, the line-2 tangential coordinate of the line-1 image source is -b2+2h1 sigma>0, and that of the central target is -b2>0, with the same consequence. Three ordinary reflections would require an unfolded straight line to sweep angle at least 4alpha>pi between its first and third side contacts, which a line avoiding Z cannot do. These conclusions persist with strict scaled margins for x,z in any fixed physical central ball and bounded tau.

For cone paths, a central ray reaches either tip directly at angle alpha+O(R^(-1/2)) from the direction toward Z. It can also reach tip 2 after reflection in line 1 at angle a_ref in (20); it cannot first reflect in line 2 and reach tip 1. There are no additional ordinary first/last legs by (9) and the preceding positive-tangential-coordinate test. At a tip all relevant directions are consequently 0, a chord angle in (0,pi-2alpha), or one of the central angles <=alpha+o(1), with the corresponding copies on the 4pi link. Their differences and reflected sums avoid pi: in particular 2alpha<pi and alpha+(pi-2alpha)<pi. At the inner node the central angle is 2alpha-delta. It satisfies 2alpha-delta>pi/2 and 2alpha+delta<pi for q>=16. Its pairing with itself or a side direction, on the link of length 4alpha, does not equal pi. At the other node only side directions occur. Middle interactions have already been checked in Section 2. Thus every cone interaction in a central-to-central path is uniformly strictly diffractive.

Apply (17) and the finite-time construction directly to the resolvent kernel, without a plane forcing. Each path with a cone contributes O(K^(-1)); every fixed physical x,z derivative inserts at most K/R=k, and each first physical control derivative has the same compensation. The finite number of finite-time paths has this bound. The actual remaining inverse correction in (14), applied to a delta source and its prescribed derivatives, is smaller by the derivative reserve explained in Section 3. This use is on smooth source and target balls; no unbounded point evaluation at a cone is involved.

The zero-interaction contribution is exactly Phi(x,z). It cancels in G^s even at x=z. The one reflected contribution is exactly -Phi(x,z1); it is the flat image solution on a path a positive scaled distance from both ends. The scalar two-dimensional Green kernel is invariant under dilation, because the operator and delta both acquire R^(-2). There is consequently no extra dimensional factor when returning from K=kR to k. This proves the proposed expansion (7). Its proof retains all finite and late interactions and is not inferred from the sole geometric path.

Because |x-z1|=2eta R+O(1) on fixed central sets, the leading term and its fixed source/target and first control derivatives are O(R^(-1/2)). In particular partial_(tau1)z1=2n1 and partial_(tau2)z1=0. The scattered kernel is a smooth Helmholtz field in each central variable; source derivatives are legitimate even at x=z because the free singularity has been subtracted. Equation (32) in the target variable transfers these real bounds to the full Y norm.

For arbitrary w in W_a the exact fixed-source-circle identities are

    w(y)=integral_(S_a)[partial_(nu_z)Phi(y,z)w(z)
                                  -Phi(y,z)partial_nu w(z)]ds_z,
    s_T[w](x)=integral_(S_a)[partial_(nu_z)G^s_tau(x,z)w(z)
                                  -G^s_tau(x,z)partial_nu w(z)]ds_z. (34)

Here nu_z is the outward radial normal. Smoothness of the separated kernels and uniqueness justify applying the actual finite-R scattering operator to the first integral. A fixed number of source-coordinate derivatives in (7), for example two, controls the Sobolev duality in the second integral. The first control derivatives have the same bounds. This proves the second estimate of (6) on the ENTIRE compatible Cauchy-data unit ball. Source-normal differentiation in (34) and any specified further finite source derivatives are included; these are kernel parameters and not additional physical incident controls.

Point sources on S_a are used only as smooth incident kernels near the remote tree. They need not themselves belong to W_a. Point sources in a compact subset of |z|<a do belong to W_a with uniformly bounded norms. For example w=Phi(.,0)/M(Phi(.,0)) is an admissible input; (7) at x=z=0 gives a positive lower bound c R^(-1/2) for the return norm as well. This sharp scale is compatible with its required decay, and is not an obstruction.

For each fixed R, the first identity in (34) maps the W_a unit ball compactly into C^m on every fixed remote forcing set, for every finite m. The kernels are separated from S_a; duality bounds all target derivatives by C_m M(w), and one extra derivative gives compactness in C^m. This fixed-R compactness is required in the thickness proof. It is not used to infer the large-R estimate from pointwise-in-w convergence.

## 8. Full adoption of the fixed-R positive-thickness transfer

Fix one finite sufficiently large R and one closed box Q in the bounded control rectangle. The aim of this section is the proposed transfer

    ||s_(C_(R,h,tau))[p]-s_(T_(R,tau))[p]||_(C^1(Q;Y)) ->0,
    ||s_(C_(R,h,tau))-s_(T_(R,tau))||_(W_a -> C^1(Q;Y)) ->0  (35)

as h decreases to zero. Constants may depend on this R. The following is the complete argument needed from the older thickness candidate, not a citation of its author status as a fact.

Write Z0=Z(0) and A_j^0=A_j(0). Define the reference entire real-analytic function and its domain by

    G_h(x)=(sqrt(pi)h)^(-1) sum_j integral_0^(A_j^0)
                                  exp(-|x-(Z0-u t_j)|^2/h^2)du,
    C_(R,h,0)={G_h>1/4}, C_(R,h,tau)=F_tau(C_(R,h,0)),       (36)

using exactly the affine F_tau from (10). The small width change under this map is part of the physical control. Recomputing a Gaussian after moving the arms would be a different prescribed thickening and is not used.

For small h, (36) is an analytic Jordan domain containing the whole tree and contained in a C_q h tube around it. To check the node and topology, translate Z0 to zero and scale by h. A summand on a radial ray ru has the form

    f_j(r)=pi^(-1/2) integral_0^(A_j^0/h) exp(-r^2-v^2+2r b_j v)dv,
    b_j=u.(-t_j).

For the probability density proportional to exp(-(v-rb_j)^2) on [0,A], let mu and Var be its mean and variance. Integration by parts gives 2Var=1-[(A-mu)varrho(A)+mu varrho(0)]<1. Therefore (log f_j)''=-2+4b_j^2 Var<0. Also f_j(0)=erf(A_j^0/h)/2>1/4. At any point where f_1+f_2=1/4, each f_j is below its value at zero; strict log concavity then gives f_j'<0. The sum tends to zero and every crossing is strictly decreasing, so there is exactly one crossing on each radial ray. The analytic implicit-function theorem makes that radial curve a complete analytic embedded Jordan boundary. Its radial interior is bounded and connected, and its complete exterior is connected. Affine transport preserves these properties.

The estimate f_j(x)<=sqrt(2)exp(-dist(x,Gamma_j)^2/(2h^2)) supplies the outer tube. On the entire segment its own summand is at least erf(A_j^0/h)/2; a gradient bound C/h supplies an inner tube of width c h, including both tips and the node. Thus T lies strictly inside C_h. All these statements hold uniformly for tau in Q at fixed R.

Let B=B_H be a real ball containing all material and the support of Psi_tau-id, with Psi_tau the identity near its boundary. In Hcal=H^1(B;C), put

    V_0=closure of smooth functions on closure(B) vanishing near T_(R,0),
    V_h={v in Hcal:v=0 almost everywhere on C_(R,h,0)}.       (37)

V_h consists of zero extensions of exterior zero-Dirichlet fields. Smooth-boundary approximation identifies it with the closure of smooth functions vanishing near the closed obstacle. Since T is strictly inside C_h, V_h is a subspace of V_0. Since C_h lies in a C_R h tube, each smooth function vanishing near T belongs to V_h for small h. These two facts prove Mosco convergence: weak limits remain in the closed V_0, and its dense smooth class supplies strong approximants. Nestedness in h is not assumed.

The exact outgoing circular DtN map is

    Lambda_H(exp(in theta))=lambda_n exp(in theta),
    lambda_n=k H_|n|^(1)'(kH)/H_|n|^(1)(kH),
    Im(lambda_n)=2/(pi H|H_|n|^(1)(kH)|^2)>0.                 (38)

The Wronskian excludes a zero denominator. At fixed kH and large |n|, lambda_n=-|n|/H+O((1+|n|)^(-1)), by the Bessel series. Hence Lambda_H-Lambda_0 is compact from H^(1/2) to H^(-1/2), where Lambda_0 has multiplier -|n|/H. The full finite low-frequency part is retained.

With J_tau=det D Psi_tau and G_tau=J_tau D Psi_tau^(-1)D Psi_tau^(-T), define

    a_tau(u,v)=integral_B [G_tau grad u.grad conjugate(v)
                            -k^2 J_tau u conjugate(v)]
                        -<Lambda_H gamma u,gamma v>.         (39)

It is continuous and a compact perturbation of the coercive form obtained by replacing the volume mass by +u conjugate(v) and Lambda_H by Lambda_0. The volume compactness is H^1 into L2; the boundary compactness follows from (38). Continuity, ellipticity and their first tau derivatives are uniform on Q and independent of h at this fixed R.

The restrictions of (39) to V_0 and V_h are injective. For a homogeneous solution the imaginary part and (38) force every outer trace Fourier coefficient to vanish. The outgoing exterior continuation is zero. The variational equation supplies its matching normal derivative. Undoing Psi_tau and using unique continuation makes the solution zero in the connected exterior of the tree or the Jordan domain. Its zero extension is then zero in Hcal. A compact perturbation of a coercive restriction is Fredholm of index zero, so these restrictions are invertible.

The relevant abstract result is Chandler-Wilde--Hewett--Moiola--Besson, *Boundary element methods for acoustic scattering by fractal screens*, arXiv:1909.05547v2, Lemma 2.5: for Mosco-converging closed Hilbert subspaces, a form equal to a coercive form plus a compact form, whose restriction to the limit is invertible, has uniformly invertible restrictions for sufficiently large indices; solutions for fixed norm-convergent loads converge strongly. Its definitions and proof are in Sections 2.1--2.3. Only this abstract result is used, not any flat-screen scattering theorem.

Its proof gives parameter uniformity here. If inverse bounds fail along h_m->0, tau_m in Q, take tau_m->tau_* and unit vectors u_m in V_(h_m) with residual tending to zero. Norm continuity replaces a_(tau_m) by a_(tau_*). A weak limit lies in V_0, and testing with strong Mosco approximants shows it is the zero solution. The compact part consequently tends to zero on (u_m,u_m), as does the whole form; coercivity gives a contradiction. Thus one K_R bounds the inverses for all small h and tau in Q. Weak convergence, a strong approximant in V_h, and this inverse bound prove strong solution convergence also when tau and the load vary in norm.

Take a smooth physical cutoff chi_f equal to one near every tree and thickening in the box and zero on B_b and near boundary B; its support avoids S_a and its interior. For any allowed incident f let l_f=chi_f f. In the exterior put v_h=s_(C_h)[f]+l_f, extend it by zero through the obstacle, and pull back by Psi_tau. The screen version is v_0. These solve precisely

    a_tau(v_h,z)=L_tau(f)(z), z in V_h,
    L_tau(f)(z)=-integral_B J_tau
                    [((Delta+k^2)l_f) composed with Psi_tau] conjugate(z). (40)

The forcing is a commutator supported away from the material because f solves Helmholtz there. Near B_b the lift and coordinate change vanish, so v_h is the actual scattered field. All caps, both faces, the junction, source variation and repeated scattering occur in this single inverse equation.

By the compact separated-source map in Section 7, L_tau and its two first derivatives have relatively compact collective images as tau ranges in Q and M(w)<=1. The plane loads form compact families as well. Strong variational convergence is uniform on these compact sets: a countersequence has a norm-convergent load subsequence to which the preceding convergence argument applies. This proves Hcal convergence in operator norm for W_a, not only for each individual incident field.

The spaces V_h are fixed in (40). Differentiating with respect to either physical control gives

    a_tau(partial_j v_h,z)=partial_j L_tau(f)(z)
                                      -(partial_j a_tau)(v_h,z). (41)

Uniform convergence of v_h makes the difference of the last loads tend to zero in Hcal^*. The limiting derivative loads form a compact family, since the limiting solution family is compact. The same inverse bound and compact-load convergence give operator-norm convergence of both material derivatives. On B_b these are the physical derivatives. Applying (32) proves (35) in Y and hence in every regular coefficient simultaneously. This does not assume an Eulerian H^1 derivative at moving tips.

One explicit modulus is available without an h power. Let K_j be the compact closure in Hcal of the limiting solution family for j=0 and of its two derivatives for j=1, and put d_j(h)=sup_(u in K_j) inf_(z in V_h)||u-z||_Hcal. Compactness and Mosco approximation give d_j(h)->0. If C_R bounds the form and C'_R its first derivatives, Galerkin orthogonality gives

    e_0(h)<=(1+K_R C_R)d_0(h),
    e_1(h)<=(1+K_R C_R)d_1(h)+K_R C'_R e_0(h).              (42)

The central observation constant in (32) converts these to (35). All constants and moduli may depend on the chosen finite R. For point-source families in a fixed compact subset of |z|<a and any fixed source-coordinate or source-normal derivatives, the same separated-kernel compactness applies, including mixed first-control/source derivatives. The kernels with source z on S_a are handled directly in (40) by separation from its support. Thus the same transfer preserves every source derivative consumed in (34).

## 9. Strict margins and the order of choosing one physical configuration

The integrand defining m has argument between -pi/4 and -pi/4+eta^2 lambda^2/2, so Re(m)>0 and |m_tilde|>1/2. On Q_R the two real columns of the Jacobian of (Re g_R(0),Im g_R(0)) have length beta|m_tilde| and angle within pi/6 of pi/2. Their Gram matrix therefore gives

    sigma_min(D_tau(Re g_R(0),Im g_R(0)))
                                  >=gamma_*:=beta/(2sqrt(2)). (43)

Let epsilon_*>0 be any prescribed return budget. If (6) holds, choose ONE finite R large enough that its illumination error is <gamma_*/(8sqrt(2)) and its return norm is <epsilon_*/4. Then choose ONE positive h so that both transfer errors in (35) are <min(gamma_*/(8sqrt(2)),epsilon_*/4). For C=C_(R,h,tau), uniformly on the same box,

    ||s_C[p]-g_R||_(C^1(Q_R;Y))<gamma_*/(4sqrt(2)),
    ||s_C||_(W_a -> C^1(Q_R;Y))<epsilon_*/2,
    sigma_min(D_tau(Re s_C[p](0),Im s_C[p](0)))>gamma_*/2.   (44)

Indeed the two-column real Jacobian error is at most sqrt(2) times the displayed C1 error. These are strict uniform margins on the complete positive-thickness Jordan obstacle. No h-versus-R rate is required. The geometry is fixed before ANY coefficient projection. Since every X_(2L) mode is retained,

    ||(I-P_N)g||_(X_L)<=2^(-N-1)||g||_(X_(2L))              (45)

uses that same R,h for all N. It cannot absorb a missing port source or change the physical geometry.

The selection in this section is the logical consequence claimed by the author candidate. A native fact has not established (6) or this selection. There is no instantiated certified R,h pair in this round.

Even acceptance of this first two-control unit would leave the original construction incomplete. The planar section requires many more real controls, and an arm attaching the remote material to a central obstacle crosses a retained full zero loop. The entire central attachment, turns, caps, back faces and complete outer-wall condition need their own actual-source argument. The original required condition is still zero trace of the actual coefficient-one-plane inner total field on an entire distinct connected smooth outer boundary. No equality of complete far fields follows from (44) alone. Half-wave nodal spacing is fixed, whereas the thin cap radius is O(h); it cannot be invoked as a small normal graph on those caps.

## 10. Exact comparison with the prior residual, stress tests and audit scope

The earlier exact node-plus-tip construction has a trace residual h+e_R, where h is the sum of the crossed canonical endpoint waves and e_R consists of explicit off-tree current-defect tails. On a length-R part of an arm, h has size R^(-1/2) and positive limiting squared L2 mass. Nothing here reverses that calculation. Its complete actual response is

    D_T[-h-e_R](x)=-<A_tau^(-1)f_x,h+e_R>,
    f_x(y)=Phi(y,x), A_tau=the entire outgoing single-layer trace operator. (46)

The pairing is bilinear. Its control derivative contains both the differentiated residual and A_tau^(-1)[partial_j f_x-(partial_j A_tau)A_tau^(-1)f_x]. The wave construction estimates the same full field through (23) and (14), and thus retains this inverse variation. The finite-time secondary contributions are small by (25)--(26); the last factor in (14) contains their remaining returns. No claim that h is globally small or belongs to W_a is made.

Two possible shortcuts were tested and rejected in this round. First, (9) does not justify deleting the secondary wave: it reaches a physical endpoint before any argument about later escaping reflected rays can remove its diffraction. Truncating a reflected source without its endpoint correction leaves a residual of size R^(-1/2) near that endpoint, and the O(R) energy inverse does not make it small. Second, a K^(-1) point-source resolvent bound cannot simply be multiplied by the size-K plane forcing to infer a vanishing output. The required transverse stationary integral (25) must be evaluated; without it the estimate is only O(1). These are proof-method failures, not counterexamples to the geometry or to (6).

The genuinely load-bearing new migration is the uniform construction (14) and the microlocal identification of exactly two primary half-line pieces, followed by the complete source integral. The exact external statements used concern fixed conic wave kernels and fixed conic scattering geometries. This manuscript supplies the family, source and derivative arguments; the papers do not state (6) for this finite joined tree. In particular a fixed-geometry resolvent theorem alone, or a symbol statement away from geometric diffraction, is not presented as a theorem proving this consumer.

An eventual full review should check the following together, since accepting a nearby statement is insufficient: the intrinsic four-cone double and its no-geometric-three-cone property; uniform parameter versions of the smoothing and free-tail construction in Section 3; the complete source-to-center path list and strict gaps in Section 4; the whole-kernel local identification through the two moving geometric transitions; both physical control derivatives and the point-source derivative reserve; and the compact-load derivative transfer to one positive h. The author currently proposes the argument as a complete proof candidate for the primitive, with these substantial review obligations explicitly exposed. It is not native verified and must not be used as a fact.

## 11. Reading and provenance

Read at the start of this round: current TASK, fixed PROBLEM, current expert_guidance/GUIDANCE, the full 359-line tilted-transfer candidate, the later complete exact-node manuscript, relevant complete parts of the return/tip continuations, the last report and own local memory, and indexed global-memory/fact searches. No native finite-tree joint estimate was found or used. The current guidance assigns the separate return review to sub6; no message or additional actor was created.

Primary material reread from the already saved exact papers, without a new download or repeated extraction: 1209.4883v2 Theorems 1--2, Section 5, Lemmas 3--5 and their proof/iteration, the complete Section 6 Fourier/free-tail construction through equations (7)--(13); 1411.6913v3 Proposition 2.1, Theorem 3.5, Sections 4.1--4.3, Lemma 6.1 and its complete composition proof; 1505.01043v1 Theorem 0.3, all of Section 3 including Proposition 3.3 and the factor-two correction, and the relevant geometric-diffraction phase construction. Current arXiv pages confirm these revisions. Matlas recovered the exact FHH Theorem 3.1 and Corollary 3.4. The BW/FW mechanism searches returned unrelated results; those hits are not source attributions. Their actual statements and proofs were read in the primary papers. The abstract Mosco source 1909.05547v2 is used only as explicitly stated in Section 8, with its argument supplied there.

History preserved: the positive C093--C095 design principle is one finite genuine same-plane configuration with strict margins before coefficient projection and feedback. Its three-dimensional source formulas are not premises. The successive author records fd824a0cabb263f7, 9ddecba92af29d56, 9f36d30ade0833c8 and f85a075d3aaa4831 identify the thickness, full-return, exact-tip and exact-node frontiers respectively. Their earlier nonvanishing raw-residual tests remain valid method diagnostics. This manuscript changes the output estimate mechanism, not the original problem or input.

No fact_submit, numerical/symbolic computation, additional actor, outward publication/message, or model/account/Goal change was used. The original equal-complete-far-field problem remains open.
