started_at_utc: 2026-10-22T00:37:14.475345+00:00
command: /home/ddd/src/Pharos/runtime/venv/bin/codex exec --model gpt-6-astra --config 'model_reasoning_effort="max"' -C /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier --skip-git-repo-check -c 'mcp_servers.pharos={command="python3",args=["-m","pharos.gateway"],env={PHAROS_ROLE="verifier"}}' --dangerously-bypass-approvals-and-sandbox -

OpenAI Codex v0.153.4
--------
workdir: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
model: gpt-6-astra
provider: openai
approval: never
sandbox: danger-full-access
reasoning effort: max
reasoning summaries: none
session id: 01a1610a-6ecd-7b03-985e-3489bfe10ed0
--------
user
Run_id: 20261022T003714Z_0049b62290ee. Statement: Fix k>0 and d in S^1 before any geometry is chosen, and let e be the counterclockwise quarter-turn of d. Coordinates in R^2 are in the orthonormal frame (d,e). Fix q>=16, L>0, K_0=8L+1/k, b>4K_0+4/k, and a>b+1/k. Define

 c=(1/2)sqrt(1-1/(2q)), eta=sqrt(1-c^2), alpha=arccos(c),
 rho=2c^2-1, sigma=2c eta, beta=2k eta,
 t_1=(c,eta), t_2=(c,-eta), n_1=(-eta,c), n_2=(-eta,-c),
 omega_1=(rho,sigma), omega_2=(rho,-sigma), lambda=1/4,
 p(x)=exp(ik d.x), Phi_k(x,z)=(i/4)H_0^(1)(k|x-z|).

For R>0 put R_1=R, R_2=qR, ell_j=lambda sqrt(R_j/k). For real tau=(tau_1,tau_2), set

 y_j=-R_j omega_j+tau_j n_j, E_j=y_j-ell_j t_j,
 Z(tau)=((q+1)R/2-(tau_1+tau_2)/(2eta),
          eta(q-1)R/(2c)+(tau_1-tau_2)/(2c)),
 s_1=(q-1/(2q))R/(2c)+(-rho tau_1-tau_2)/(2c eta),
 s_2=R/(4c)+(-tau_1-rho tau_2)/(2c eta), A_j(tau)=s_j+ell_j,
 Gamma_j(tau)=Z(tau)-[0,A_j(tau)]t_j,
 T_{R,tau}=Gamma_1(tau) union Gamma_2(tau).

Fix T_*>2pi/beta+1 and U=(-T_*,T_*)^2. All R below are sufficiently large that A_j(tau)>0 on U and the screens are disjoint from the closed central disk of radius a. Both faces, both endpoints E_j=Z-A_jt_j and the node Z are included in the screen. Its complete complement is connected. On that complement use the nonnegative Dirichlet Friedrichs Laplacian: after compact localization, homogeneous fields belong to the H^1 closure of smooth functions vanishing near the whole tree. Inhomogeneous traces are imposed by a local H^1 lift, with the common node trace quotient and finite-energy tip condition.

If f solves (Delta+k^2)f=0 near the entire screen, let s_{T_{R,tau}}[f] be the unique locally finite-energy solution of Helmholtz in its complement with trace -f on the entire screen and the two-dimensional outgoing Sommerfeld condition. For a smooth bounded obstacle C the notation s_C[f] has the same meaning in R^2 minus closure(C), with trace -f on its complete boundary.

For n in Z, h_n=|n| and polar coordinates (r,v), set
 psi_n(r,v)=(2/k)^{h_n}h_n! J_{h_n}(kr)exp(in v),
using its entire power-series continuation to C^2. For t>0 let X_t be the real Banach space of coefficient series g=sum_{n in Z}c_n psi_n with independent complex coefficients and norm sum |c_n|t^{|n|}. Let Y be the completion of regular Helmholtz solutions holomorphic on a neighborhood of the closed complex Euclidean ball {|z|<=K_0} under

 ||g||_Y=sum_{n in Z}|c_n|(2L)^{|n|}
                 +sup_{z in C^2, |z|<=K_0}|g(z)|.

All scattered outputs appearing in this statement extend holomorphically past that ball. Put S_a={x:|x|=a}. Let W_a be the real Banach space of outgoing Helmholtz fields outside the closed disk of radius a having compatible Cauchy traces on S_a, with norm

 M(w)=||w|_{S_a}||_{H^{1/2}(S_a)}
                +k^{-1}||partial_r w|_{S_a}||_{H^{-1/2}(S_a)}.

Compatible means both traces are those of the same outgoing field. For a Banach space E and a closed rectangle Q contained in U, define
 ||v||_{C^1(Q;E)}=sup_{tau in Q}(||v(tau)||_E
                  +||partial_{tau_1}v(tau)||_E
                  +||partial_{tau_2}v(tau)||_E).
The derivatives are restrictions of derivatives on U and are physical control derivatives at fixed central target and source points. Operator norms below use sup over M(w)<=1.

Define

 m=eta exp(-i pi/4)/sqrt(2pi) integral_{-lambda}^{lambda}
                                      exp(i eta^2u^2/2)du,
 m_tilde=(1+m)/2,
 P_j(tau,x)=exp(i[2k eta^2R_j-beta tau_j])exp(ik omega_j.x),
 g_R(tau,x)=-m_tilde(P_1(tau,x)+P_2(tau,x)).

The real part of m is positive. For each R choose the unique tau_j^0 in [-pi/beta,pi/beta) for which -m_tilde exp(i[2k eta^2 R_j-beta tau_j^0]) equals |m_tilde| for j=1 and i|m_tilde| for j=2. Put
 Q_R={tau: |tau_j-tau_j^0|<=pi/(12beta), j=1,2}.
These boxes lie in one fixed closed subrectangle of U.

Specify the positive-thickness family exactly as follows. Put Z_0=Z(0), A_j^0=A_j(0). Let B_tau be the unique linear map satisfying B_tau t_j=(A_j(tau)/A_j^0)t_j, and let F_tau(x)=Z(tau)+B_tau(x-Z_0). For h>0 define the real-analytic function and open sets

 G_{R,h}(x)=(sqrt(pi)h)^{-1} sum_{j=1}^2 integral_0^{A_j^0}
                          exp(-|x-(Z_0-u t_j)|^2/h^2)du,
 C_{R,h,0}={x:G_{R,h}(x)>1/4},
 C_{R,h,tau}=F_tau(C_{R,h,0}).

The Gaussian is formed only at the reference tree and the entire domain is then affinely transported. To interpret material derivatives one may use
 Psi_tau(x)=x+chi_{tree,R}(x)(F_tau(x)-x),
where chi_{tree,R}=1 on a neighborhood of the reference tree, equals zero on the chosen fixed central observation/source ball and near infinity, and has spatial derivatives of order j bounded by C_j R^{-j}. For sufficiently large R this is a diffeomorphism; for sufficiently small h it agrees with F_tau on the whole reference thick obstacle. The choice of this auxiliary cutoff does not change physical fields or observed derivatives.

The following whole illumination and positive-thickness theorem holds.

(i) There are C,R_0>0, depending on the fixed data but not on R or tau, such that for R>=R_0,

 ||s_{T_R}[p]-g_R||_{C^1(Q_R;Y)}<=C R^{-1/2},
 ||s_{T_R}||_{W_a -> C^1(Q_R;Y)}<=C R^{-1/2}.

Here s_{T_R} sends w to the map tau -> s_{T_{R,tau}}[w] restricted centrally. The second estimate is the return conclusion of predecessor fact_id 7408e92180c4a7e1; the first is the actual scattering of the prescribed coefficient-one p. For each fixed B>2a and integer m_0>=0 there are constants C_{B,m_0},R_{B,m_0} such that

 sup_{tau in Q_R, x in closed B_B}
 |partial_tau^mu partial_x^nu(s_{T_{R,tau}}[p](x)-g_R(tau,x))|
       <= C_{B,m_0} R^{-1/2}
       for |mu|<=1 and |nu|<=m_0, R>=R_{B,m_0},

where B_B={x:|x|<B}. The same estimates, with rectangle-dependent constants, hold on each fixed closed rectangle Q contained in U.

(ii) Fix one finite sufficiently large R and a closed rectangle Q contained in U. For all sufficiently small h>0 the sets C_{R,h,tau}, tau in Q, are nonempty bounded connected open sets with complete one-sided embedded analytic Jordan boundaries and connected complete exteriors. They contain T_{R,tau} and are contained in a C_{R,Q}h neighborhood of it. They are disjoint from the closed central disk of radius a. At this fixed R,

 ||s_{C_{R,h}}[p]-s_{T_R}[p]||_{C^1(Q;Y)} -> 0,
 ||s_{C_{R,h}}-s_{T_R}||_{W_a -> C^1(Q;Y)} -> 0
                                                        as h decreases to zero.

All preselected finite central and source derivatives are preserved as follows. Fix B>2a before choosing R large enough that the closed B_B lies in the unchanged central region. Define
 G^s_{h,tau}(x,z)=s_{C_{R,h,tau}}[Phi_k(.,z)](x),
 G^s_{0,tau}(x,z)=s_{T_{R,tau}}[Phi_k(.,z)](x).
These are scattered kernels with the free diagonal singularity removed. For every preselected integer m_0>=0,

 max_{|mu|<=1, |nu|+|omega|<=m_0}
 sup_{tau in Q, x,z in closed B_B}
 |partial_tau^mu partial_x^nu partial_z^omega
                   (G^s_{h,tau}-G^s_{0,tau})(x,z)| ->0.

Also, for every |omega|<=m_0,
 sup_{z in closed B_B} ||partial_z^omega
       (G^s_{h,.}(.,z)-G^s_{0,.}(.,z))||_{C^1(Q;Y)} ->0.
On S_a the same conclusions hold with any preselected finite composition of source-coordinate, source-tangential and source-normal derivatives; the source normal is nu_z=z/a and derivatives are taken using a fixed smooth extension of that vector field near S_a. This includes their mixed derivatives with one physical control derivative. In the first two limits of (ii), Y may additionally be replaced by C^{m_0}(closed B_B), with the full W_a operator norm still used. Constants and convergence moduli may depend on the chosen finite R, Q, B and derivative collection.

(iii) Put gamma_*=beta/(2sqrt(2)). For every epsilon_*>0 there exist ONE finite R and subsequently ONE h>0 such that, on Q_R and for the single transported physical family C_tau=C_{R,h,tau},

 ||s_{C_.}[p]-g_R||_{C^1(Q_R;Y)}<gamma_*/(4sqrt(2)),
 ||s_{C_.}||_{W_a -> C^1(Q_R;Y)}<epsilon_*/2,
 inf_{tau in Q_R} sigma_min
       (D_tau(Re s_{C_tau}[p](0),Im s_{C_tau}[p](0)))>gamma_*/2.

The last expression is the smaller singular value of a real 2 by 2 matrix. The model matrix D_tau(Re g_R(tau,0),Im g_R(tau,0)) has smaller singular value at least gamma_* throughout Q_R.

The order of choice is: fix k,d,q,L,a,b,T_* and all desired finite derivative collections; choose a single finite R to pay illumination and full-return margins; then choose a single positive h to pay both transfer errors and any preselected finite derivative tolerances. These same R,h are fixed before every Fourier cutoff N. For N>=0 define the finite-rank map Pi_N(sum c_n psi_n)=sum_{|n|<=N}c_n psi_n; its coefficient consumer is (c_{-N},...,c_N) in C^{2N+1}, regarded as a real vector. For every g in X_{2L},

 ||(I-Pi_N)g||_{X_L}<=2^{-N-1}||g||_{X_{2L}}.

It therefore applies to these same fields and their first control derivatives for every N without changing the physical configuration.

Only one control differentiation is asserted, so no mixed second-control estimate is part of the theorem. There is no uniformity as q tends to infinity, no joint h/R rate, and no explicit numerically certified finite R,h pair. This theorem supplies two physical real controls with full outgoing return and actual original-plane illumination; it does not assert an M-control construction, a central attachment or closed zero outer wall, or a pair of different smooth obstacles with equal complete far fields. Plane waves and regular entire incoming controls are not elements of W_a merely by solving Helmholtz near the remote material.
. Proof:
The sole fact-graph predecessor is fact_id 7408e92180c4a7e1, used for its exact zero-thickness outgoing return and supported-force inverse, including its allowed first material derivatives. Neither p nor a regular entire incoming control is put in W_a.

External inputs and definitions are fixed here. A Euclidean cone C_l has metric dr^2+r^2 dtheta^2 with theta modulo l; the operator at its tip is the nonnegative Friedrichs Laplacian. A cone interaction is geometric if its two directions are joined by length pi on the link, and strictly diffractive otherwise. The power domain D_s is Dom((1+P)^(s/2)) for s>=0, with dual definition for negative s. For a symbol b in S^m, every prescribed compact-base derivative and frequency derivative obeys |partial_base^v partial_xi^j b|<=C_{v,j}(1+|xi|)^{m-j}. These are local full-symbol estimates, not wave-trace estimates.

BW12: Dean Baskin and Jared Wunsch, Resolvent estimates and local decay of waves on conic manifolds, arXiv:1209.4883v2 (2012), Theorem 2, Propositions 4--6, Lemmas 3--6, Section 5 and Section 6. On a Friedrichs conic manifold Euclidean outside a compact set, assume uniform escape of every locally geometric ray, absence of a three-cone itinerary geometric at its middle cone, and transversality of cone flowouts along connecting legs. With E_r=D_r direct-sum D_{r-1}, for each fixed real s and compact cutoff chi there is T_s such that chi U(t)chi maps E_r continuously to E_{r+s} for every r and t>T_s. Proposition 4 gives propagation of Sobolev regularity at diffractive rays, and converts nonfocusing into coisotropic regularity and Sobolev improvement away from geometric continuations. Proposition 5 says that coisotropic regularity relative to H^r along a codimension n-1 conic coisotropic whose isotropic foliation is transverse to a cone flowout implies nonfocusing there relative to H^{r+(n-1)/2-epsilon}, for every epsilon>0. Proposition 6 identifies this transversality with absence of a nonzero normal Jacobi field with metric length vanishing at both cone endpoints. Section 5 permits two Euclidean ends and odd doubling. Section 6 constructs the complete free-tail correction from the finite-gain wave smoothing. The compact-family, source-annulus and first-parameter extensions needed here are established in Section 3 below; the cited theorem by itself is not an illumination statement.

FW16: G. Austin Ford and Jared Wunsch, The diffractive wave trace on manifolds with conic singularities, arXiv:1411.6913v3 (2016 revision), Theorem 3.5, Section 4, Lemma 6.1 and Section 6. In dimension two, at strictly diffractively related points in a conic collar the half-wave point kernel has phase (r+r'-t)xi and full amplitude in S^0, modulo a smooth kernel. Its leading half-density coefficient is (rr')^{-1/2}(2pi i)^{-1}rho_+(xi)D_link(theta,theta')Theta_out^{-1/2}Theta_in^{-1/2} times the two volume half-densities, modulo S^{-1/2+epsilon}. Here D_link is the kernel of exp(-i pi sqrt(Delta_link)), rho_+ cuts off to positive high frequency, and Theta are the nonzero cone Jacobi determinants. Lemma 6.1 propagates this formula along nonconjugate smooth incoming/outgoing legs. The finite-composition proof in Section 6 supplies the conservative S^0 bound used below. The source is compact-conic; finite propagation of the full sine/Cauchy evolution permits closing our ends outside its causal range. No compact-manifold wave trace is substituted for a point kernel.

FHH15: G. Austin Ford, Andrew Hassell and Luc Hillairet, Wave propagation on Euclidean surfaces with conical singularities. I: Geometric diffraction, arXiv:1505.01043v1 (2015), Proposition 2.8, Theorems 0.3 and 3.1, Proposition 3.3 and Corollary 3.4/Remark 3.5. Near a geometric diffraction, the half-wave kernel on a Euclidean cone is an oscillatory integral over s>=0 and xi>0 with phase xi(|X-(0,+/-s)|+|Y-(0,+/-s)|-t) and a full classical amplitude smooth in the base and s and of order one in xi. This includes the whole intersection of the geometric and diffractive fronts. The sine kernel has one lower order. The forward half-wave is microlocally twice the cosine kernel; the factor two is retained. For two different cone angles Proposition 3.3 gives a purely diffractive difference, not a smooth difference. Below the compared tip operators and their 4pi cone angles are identical, and the full local Cauchy problems are matched.

CHMB21: Simon N. Chandler-Wilde, David P. Hewett, Andrea Moiola and Jeanne Besson, Boundary element methods for acoustic scattering by fractal screens, arXiv:1909.05547v2 (2021), Definition 2.2, Lemma 2.5 and Remark 2.6. Let V_h and V_0 be closed subspaces of one Hilbert space H. Mosco convergence means strong approximability of each element of V_0 by elements of V_h and membership in V_0 of every weak subsequential limit from V_h. If a continuous sesquilinear form is the sum of a coercive form and a compact form and its restriction to V_0 is invertible, then its restrictions to a Mosco-convergent sequence V_h are uniformly invertible for sufficiently small h, and solutions for a fixed continuous antilinear load converge strongly. When V_h is a subspace of V_0, uniform quasi-optimal approximation also holds. We prove the parameter and compact-load extensions below; no flat-screen scattering theorem is imported.

## 1. Complete physical statement and normalization

Fix k>0, d in S^1 and e equal to the counterclockwise quarter-turn of d. Coordinates are in (d,e). Fix q>=16, independently of R, and define

    c=(1/2)sqrt(1-1/(2q)), eta=sqrt(1-c^2), alpha=arccos(c),
    rho=2c^2-1=-1/2-1/(4q), sigma=2c eta,
    t1=(c,eta), t2=(c,-eta), n1=(-eta,c), n2=(-eta,-c),
    omega1=(rho,sigma), omega2=(rho,-sigma).

Thus pi/3<alpha<pi/2. Put p(x)=exp(ik d.x) and Phi(x,z)=(i/4)H_0^(1)(k|x-z|). Let R1=R, R2=qR, lambda=1/4, ell_j=lambda sqrt(Rj/k), and, for two bounded real controls tau=(tau1,tau2), set

    y_j=-Rj omega_j+tau_j n_j, E_j=y_j-ell_j t_j,
    I_j={y_j+u t_j: -ell_j<=u<=ell_j},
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

Y has exactly the completion definition in the statement and in predecessor fact_id 7408e92180c4a7e1. Its elements are identified with their holomorphic limits on the ball. Fourier extraction on the imaginary circle of radius 4L gives |a_n|<=(4L)^(-|n|)sup|g|, since (2/k)^|n| |n|! I_|n|(4kL)>=(4L)^|n|. Thus the X_(2L) term is at most three times that supremum, proving completeness of the indicated closed subspace. All fields used here extend past the ball. No relation is imposed between a_n and a_-n. Let W_a be the real Banach space of outgoing Helmholtz fields outside S_a={|x|=a} whose compatible Cauchy pair has norm

    M(w)=||w||_(H^(1/2)(S_a))+k^(-1)||partial_r w||_(H^(-1/2)(S_a)). (3)

Set

    C_F=exp(-i pi/4)/sqrt(pi),
    F(z)=1/2+C_F integral_0^z exp(iv^2)dv,
    m=eta exp(-i pi/4)/sqrt(2pi) integral_(-lambda)^lambda
                                                exp(i eta^2u^2/2)du,
    m_tilde=(1+m)/2,
    P_j(tau,x)=exp(i[2k eta^2Rj-2k eta tau_j])exp(ik omega_j.x),
    g_R=-m_tilde(P_1+P_2), beta=2k eta.                       (4)

Choose tau_j^0 in [-pi/beta,pi/beta) as in the statement so the two amplitudes -m_tilde exp(i[2k eta^2Rj-beta tau_j^0]) are respectively |m_tilde| and i|m_tilde|. The closed box is

    Q_R={|tau_j-tau_j^0|<=pi/(12beta), j=1,2}.                 (5)

It lies in one fixed bounded open rectangle, on which all differentiations below are performed. The joint conclusion to be proved is

    ||s_T[p]-g_R||_(C^1(Q_R;Y)) <= C R^(-1/2),
    ||s_T||_(W_a -> C^1(Q_R;Y)) <= C R^(-1/2).                (6)

C^1 here takes the supremum of the SUM of the value norm and both first real control-derivative norms, agreeing with the predecessor; replacing it by the earlier maximum changes constants only. Constants may depend on q,k,L,a,b and the rectangle; q is never subsequently sent to infinity. The second estimate in (6) is already fact_id 7408e92180c4a7e1(ii). That fact also establishes the complete kernel expansion, on any fixed real central ball B_B and for every fixed nonnegative integer derivative order m_0,

    G^s_tau(x,z):=s_T[Phi(.,z)](x)
       =-Phi(x,z1(tau,z))+O_(C^1_tau C^(m_0)_(x,z))(R^(-1)),
    z1(tau,z)=z-2[n1.(z-Z)]n1.                               (7)

The full fixed-R thickness transfer and strict finite-configuration consequence are proved in Sections 8--9. Return and the full inverse are used only through fact_id 7408e92180c4a7e1; all new illumination and thickness conclusions are proved in this unit.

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

For wave analysis use the FIXED scaled variables X=(x-Z0)/R, Z0=Z(0), and K=kR. Z0 depends on R but not on tau. The central target is near X0=-Z0/R, a fixed point. The scaled arm lengths a_j=A_j/R range in a compact neighborhood of the two positive numbers

    a1^infty=(q-1/(2q))/(2c), a2^infty=1/(4c).                (13)

The O(R^(-1/2)) endpoint detuning is retained; it is the source of the Fresnel transition. Physical tau derivatives change scaled positions and lengths by O(1/R).

The intrinsic double of the completed cut plane has two Euclidean ends and four cone points. The tips have cone angle 4pi. The two approaches to Z give DISTINCT intrinsic nodes, with cone angles 4alpha and 4pi-4alpha. Their intrinsic separation is positive; going from one node to the other requires going around a tip. Odd functions under exchange of copies give the Dirichlet problem. Identification of the two node copies would give the wrong surface and is not made.

Along a geometric unit-speed ray on the double, r=|x-Z|/R satisfies (r^2)''=2. At an ordinary reflection, the radial scalar product is unchanged because the reflecting side is radial. At a locally geometric passage through a tip it is unchanged for the same reason; at a node r=0 its first derivative is zero on both sides. Thus r(t)^2=t^2+Bt+C on every complete geometric ray. A ray starting in r<=H leaves that ball by a uniform time, and after its outward crossing cannot return.

The cone-to-cone legs are the radial side segments and the chord between tips on the possible sheets. There is no intervening ordinary reflection on a cone-to-cone leg: (9) excludes a reflection followed by another side contact for a ray starting at a tip; a ray starting at a node is radial. At an inner node the two side directions on its link are separated by 2alpha, and at the other node by 2pi-2alpha. Neither is pi modulo the link length. At a tip the two directions back to the two node copies differ by 2pi on a link of length 4pi. Chord angles lie strictly between 0 and pi-2alpha. They cannot produce a geometric transition to a side direction or to the returning chord. In particular a tip-to-tip chord has nonzero transverse component at either end. This excludes a three-cone itinerary with a geometric middle interaction, including repeated endpoint labels. Euclidean unfolding makes a transverse Jacobi field affine in arclength; vanishing at both ends forces it to vanish. This proves nonconjugacy for all these legs.

All separations, angular gaps, escape times and Jacobi estimates just used have strict uniform margins in the compact family (13). They are the quantitative hypotheses used for the uniform wave construction, not a shrinking star-shaped coercivity constant.

## 3. Fixed-source wave assembly and the admissible exact remainder

The inverse part is now a native premise. By fact_id 7408e92180c4a7e1(iii), the physical full outgoing/incoming inverse is O(R) from supported H_k^(-1) forces to local H_k^1 fields, with both prescribed affine material derivatives. Its scaled L2 norm is O(K^(-1)). The force support may be any fixed R-scale compact set, so the larger annular source support below is included. The theorem does not itself assert an incident-plane estimate. We prove the required finite-time source decomposition and its remainder here.

Let P_tau be the scaled nonnegative Friedrichs Dirichlet Laplacian, realized on the odd part of the double. Define D_s=Dom((1+P_tau)^(s/2)) for s>=0 and use duality for negative s. Ordinary H^s is used only on smooth charts separated from cones. The source annulus and a fixed scaled neighborhood of X0 are disjoint from every screen in the compact family.

Use an auxiliary identification of the same screens, solely to compare these domains. It is a rigid translation on disjoint fixed scaled cone neighborhoods and the identity on both the source annulus and a fixed scaled central neighborhood. Along an edge, interpolate the tangential endpoint displacements smoothly, retaining its constant normal displacement. In edge coordinates it is (s,n)->(s+f_tau(s),n+tau_j/R); take the interpolation independent of n near the seam and the exterior cutoffs even in n. It therefore extends smoothly to the double. The vertex charts overlap these edge charts only where both are the same translation. The maps carry exactly the tree (1), not a different thickening or different physical motion.

After the unitary density pullback, P_tau acts on one fixed L2 space. It equals a fixed exact cone operator near each vertex, and its derivative P'_j is a differential operator of order at most two with smooth compact support away from all cones. Every fixed coefficient seminorm is O(1/R). Local elliptic regularity away from the cones, a partition constant near them, and induction in even powers show that the D_s have common underlying sets and uniformly equivalent norms for each needed index. They also give

    P'_j:D_s -> D_(s-2), norm <=C_s/R.                       (14a)

The physical affine labeling in (10) and these auxiliary maps differ only by a relabeling of the same screen. Both are the identity at observation. Thus their observed control derivatives agree. No Eulerian H1 derivative at a moving tip is claimed.

Here is the wave input, with its source and parameter scope specified. Baskin--Wunsch, arXiv:1209.4883v2, Theorem 2, states that for a Friedrichs conic Laplacian satisfying geometric escape, no three-cone geometric chain, and transversality of cone flowouts, every compactly cut-off wave group eventually maps D_r direct-sum D_(r-1) to D_(r+s) direct-sum D_(r+s-1), for each preselected gain s and each r. The smoothing time can depend on s. Their Section 5 permits the two Euclidean ends and odd double used here. Theorem 1 and Proposition 8 recover an O(1/K) cut-off resolvent from this property. We use the finite-gain smoothing construction, not an assertion of infinite smoothing at one time.

The strict margins in Section 2 make that construction uniform for our compact scaled length family, including the annular source. Choose common exact cone balls smaller than a fixed fraction of the intrinsic cone separation. Outside them choose a finite cosphere partition and a bounded time subdivision. BW Lemmas 3--4 exclude a long geometric word and a three-cone word geometric at the middle cone. A sequence of parameters for which no common partition size worked would have a convergent subsequence and a limiting forbidden geometric word, contradicting Section 2. BW Lemma 5 then gains 1/2-epsilon derivatives in dimension two on a surviving pair of strict diffractions: the first supplies coisotropic regularity, transverse propagation supplies nonfocusing, and the next diffraction turns this into Sobolev gain. Their Proposition 5 uses precisely the nonzero transverse Jacobi determinants, uniform here. The remaining geometric words escape. Initially near-cone data are propagated for a common short time into the partition. Iterating finitely many blocks gives any prescribed finite gain. Each iteration uses only finitely many fixed cone kernels, smooth Euclidean propagators, cutoffs, and energy bounds. All their seminorms are uniformly bounded. Enlarging the source cutoff changes the common escape time but none of these arguments.

Uniformity alone does not give differentiated smoothing. On the fixed energy spaces the exact first-order wave group satisfies

    partial_j U_tau(t)=integral_0^t
             U_tau(t-u) B_j U_tau(u)du,                    (14b)

where B_j is the generator variation, supported away from cones, with a loss of at most two domain orders and norm O(1/R). For smooth data in a common high domain, the identity follows by subtracting the two wave equations, dividing by the parameter increment and using finite-time energy estimates; density extends it with the displayed finite loss. Insert a compact cutoff around supp B_j on both sides. If t exceeds twice a chosen smoothing time, either u or t-u exceeds that time. The corresponding localized wave factor supplies any reserved smoothing, while the other factor obeys the finite-time energy estimate. Reserve two orders for B_j and additional orders for every time derivative. This proves arbitrarily preselected finite smoothing for (14b), retaining its O(1/R) factor. This is an actual derivative equation.

Use the real convention S_tau(t)=sin(t sqrt(P_tau))/sqrt(P_tau). It has finite propagation and initial data S_tau(0)=0, partial_t S_tau(0)=I. For Im K>0 its transform integral_0^infinity exp(iKt)S_tau(t)dt is the outgoing resolvent. Choose nested spatial cutoffs chi_1,chi_2,chi_3, all one near the cones, source annulus, target neighborhood and supp P'_j, with chi_1=1 on supp chi_2 and chi_2=1 on supp chi_3. Their transitions lie in the Euclidean ends. Choose a spacetime cutoff zeta, constant in space on the compact core, one for t<=r+T_0 and zero for t>=r+T_1 on the ends. T_0 is chosen after the finite smoothing reserve, and T_1>T_0 is fixed.

Write A(t)=zeta S_tau(t)chi_1 and F(t)=[partial_t^2+P_tau,zeta]S_tau(t)chi_1. On each Euclidean end solve, with zero initial data,

    (partial_t^2+P_0)V=(1-chi_2)F.

A hat denotes the transform integral exp(iKt)(.)dt. Define

    R_N^sharp=A_hat-(1-chi_3)V_hat,
    E_N=[chi_2 F+[P_0,chi_3]V]_hat.
    (P_tau-K^2)R_N^sharp=chi_1+E_N,
    R_N^sharp=R_D chi_1+R_D E_N.                            (14c)

These are exact identities, obtained by the commutator and zero initial conditions. E_N is supported where chi_1=1. On the target neighborhood the V correction vanishes, so R_N^sharp is the finite-time sine transform there. The two free ends are treated separately and added before odd projection. All signs in (14c) follow from (partial_t^2+P)H(t)A=delta(t)chi_1+H(t)F.

The returned free tail must be kept in dimension two. The exact decomposition is

    V=(1-chi_2)A-S_0(t)(1-chi_2)chi_1+q(t),
    (partial_t^2+P_0)q=[P_0,chi_2]A,

with zero initial data for q. Its source is compact in time and space. On compact output sets and after the maximal source time plus all relevant distances, the free kernel is (2pi)^(-1)(t^2-|X-Y|^2)^(-1/2). Its j-th time derivative is O(t^(-1-j)), and the same holds with every prescribed finite source/target derivative and distributional input order. At [P_0,chi_3], the term (1-chi_2)A is identically zero. The combined V is smooth to the reserved finite order on bounded time intervals because F is a late smoothed source. Repeated integration by parts in t therefore has no boundary term at zero, and after enough differentiations an integrable tail at infinity. This is the real-axis form of BW Lemma 6 and Section 6, equations (7)--(13). Differentiating its compact source integral and using (14b) proves the same assertion for both controls.

Consequently, for every fixed nonnegative even J and every chosen N, with a sufficiently large finite smoothing time,

    E_N:D_0,c -> D_(J+2),c,       ||E_N||<=C_N K^(-N),
    E'_(N,j):D_0,c -> D_(J+2),c, ||E'_(N,j)||<=C_N R^(-1)K^(-N).
                                                               (14d)

The support subscripts refer to fixed scaled compact sets. Only nonnegative input order is needed for the incident plane. Negative-order versions used for point-source return are already in the native predecessor and are not required for this new source estimate.

We now specify every full-resolvent mapping in the remainder. For each fixed nonnegative even s there is a finite M_s and a constant C_s such that

    ||chi_o R_D(K)g||_(D_s)
              <=C_s (1+K)^(M_s)||g||_(D_s),                (14e)

for supported g, where chi_o is a fixed local cutoff constant near the cones. To prove it, start from the native scaled L2 bound at s=0. On smooth annuli nested interior elliptic estimates bound any fixed H^s norm by a polynomial in K times the local L2 norm and the corresponding force norms. For s=2p use the graph identity

    (1+P_tau)(chi_o u)=chi_o g+(1+K^2)chi_o u+[P_tau,chi_o]u.

At p=1, the Friedrichs energy condition and the L2 right-hand side place chi_o u in D_2. Induct on p with larger cutoffs for the previous step. The commutator is on a smooth annulus, where the interior estimates give D_(2p-2). The other two terms have that order by the input assumption and induction. The graph norm supplies D_(2p), with some polynomial exponent. Thus (14e) preserves the chosen nonnegative order; it is not arbitrary smoothing by R_D.

Section 5 constructs f_K in D_0,c, independent of tau, with ||f_K||_2<=C K. The complete error, with every late return still present, is

    W_N=R_D f_K-R_N^sharp f_K=-R_D E_N f_K,
    partial_j W_N=R_D P'_j R_D E_N f_K-R_D E'_(N,j)f_K.     (14f)

There is no omitted source derivative, because f'_K=0 exactly in these charts. The mapping chains are

    D_0,c --E_N--> D_J,c --R_D--> D_J,loc,

    D_0,c --E_N--> D_(J+2),c --R_D--> D_(J+2),loc
              --P'_j--> D_J,c --R_D--> D_J,loc,

    D_0,c --E'_(N,j)--> D_J,c --R_D--> D_J,loc.              (14g)

Compact cutoffs are inserted before P'_j, which has compact support. Each R_D arrow is precisely (14e). The norms on f_K are at most

    C K^(1+M_J-N),
    C R^(-1)K^(1+M_(J+2)+M_J-N),
    C R^(-1)K^(1+M_J-N),                                  (14h)

respectively. Fix any desired nonnegative integer target derivative order m_0. Choose an even J>m_0+2 and N larger than these exponents plus any desired decay order, BEFORE choosing T_0. On a fixed smooth scaled neighborhood of X0, D_J controls ordinary H^J and hence C^(m_0). Each physical target derivative is R^(-1)partial_X. Thus W_N and both physical control derivatives are O(R^(-A)) in C_x^(m_0) on every fixed physical central ball, for any preselected A. This pays the entire complete inverse correction. No claim that R_D delta has arbitrary regularity is made; the logarithmic diagonal singularity of that full resolvent remains.

The exact inverse identity in (14f), rather than a finite-bounce approximation or a norm bound on a boundary current, is the connection from the finite-time propagation to the actual field. The remaining task is to evaluate that finite-time field on the original plane source.

## 4. Finite-time kernel input and all relevant path classes

The exact local input at a strict diffraction is Ford--Wunsch, *The diffractive wave trace on manifolds with conic singularities*, arXiv:1411.6913v3, Theorem 3.5 and Lemma 6.1, composed as in Theorem 4.3 and its proof in Section 6. In dimension two, for a path with one strictly diffractive interaction and nonconjugate smooth legs, the microlocalized half-wave kernel has the form

    integral exp(i[ell(X,Y)-t]xi) b(t,X,Y,xi)dxi, b in S^0,  (17)

modulo a smooth kernel; ell is the sum of the leg lengths. Strict means the two directions are not joined by length pi in the cone link. The link half-wave scattering kernel is then smooth in the directions. Every base derivative of b has its symbol bound. Composing a fixed finite number of strict diffractions gives the same conservative S^0 bound (in fact it gains further negative orders). This conservative conclusion follows from the explicit single-diffraction lemma and the stationary-phase composition proof, without needing a stronger interpretation of the order printed in Theorem 4.3. Half-densities are converted to scalar kernels with the smooth Euclidean volume factors away from cones.

For the order count, when composing two conormal pieces set one intermediate frequency equal to xi times a new variable. Its Jacobian supplies xi. Stationary phase in that variable and the two intermediate spatial variables supplies xi^(-3/2), so each further strict diffraction gains xi^(-1/2). A smooth geometric leg has symbol order 1/2 and hence changes no net order. The transverse Hessian is the sum of two positive reciprocal leg lengths, while the longitudinal/frequency block has nonzero determinant. The lengths and Jacobi determinants are bounded on the fixed compact path neighborhoods. This proves the conservative S^0 estimate, with full symbol remainders and finite parameter derivatives, by exactly the composition in FW Section 6. The printed class exponent preceding FW (4.9) is not used in place of this order calculation or their explicit Lemma 6.1.

FW states its construction on compact conic manifolds. For any one finite T_N, close the two ends outside the whole causal range of the chosen source and target cutoffs. Finite propagation makes the sine kernels identical on that range. The positive/negative half-wave formulas are used only to express this sine kernel, with their inverse-frequency factors. Finite propagation is not attributed to the half-wave group. Source and target supports are separated, so the sine source-to-target kernel vanishes for a positive initial time. A smooth finite-time residual therefore has no t=0 boundary contribution when its Fourier transform is integrated by parts. Its derivatives are controlled by the finite domain reserves of Section 3.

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

It follows that the plane-relevant finite-time paths consist of the direct plane, the two canonical primary half-line transitions (including their adjacent ordinary reflections), and nonprimary cone paths whose interactions are uniformly strict. The latter include the entire secondary endpoint wave and every subsequent finite itinerary. In particular no uncontrolled geometric transition is left inside a supposed S^0 amplitude. This is a classification of the actual wave propagator, not a truncation of a prescribed boundary current.

## 5. Exact original-plane forcing and the new source-integral estimate

Work in the fixed scaled coordinates X=(x-Z0)/R of Section 2. Choose a smooth chi equal to one on a large fixed ball containing the whole scaled tree family, the support of the material maps, and the central neighborhood, and zero outside a larger fixed ball. Choose the material maps to be the identity on the annulus where grad chi is supported. This is possible because the tree family is compactly inside the inner ball. The cutoff chi is distinct from the nested wave cutoffs chi_1,chi_2,chi_3 in Section 3; the latter all equal one on this source annulus. Put

    p_K(Y)=p(Z0)exp(iK d.Y),
    f_K=[-Delta,chi]p_K
       =p(Z0)exp(iK d.Y)[-2iK d.grad chi-Delta chi].          (22)

The exact identities partial_(tau_1)f_K=partial_(tau_2)f_K=0 hold after either material pullback, because both maps and their density Jacobians are the identity on the entire source support. In particular ||f_K||_L2<=CK. The scalar p(Z0) has modulus one and is independent of tau. Physical incident data have not been differentiated with respect to the angle or the frequency.

If U=p+s_T[p], then v=s_T[p]+chi p is zero on the entire screen, outgoing at infinity, and satisfies (P-K^2)v=f_K. Therefore

    U(X)=R_D(K)f_K(X)                                       (23)

where chi=1. Here the inverse is represented in the auxiliary fixed space and equals the physical field on the observation region. This is the complete actual inverse and the same coefficient-one p. In free space R_0(K)f_K=chi p_K exactly, since chi p_K is compactly supported and has precisely the force (22). This fixes the incident coefficient and sign. The source (22) is a proof representation of the prescribed plane, not an added physical incident control.

The odd-double normalization is explicit. The isometry from the physical Dirichlet energy space to the odd double sends u to (u,-u)/sqrt(2). Conjugating the double's propagator back to the physical sheet gives K_D(X,Y)=K_double(X,Y)-K_double(X,sigma Y), where sigma exchanges sheets. There is no extra factor of two or one half. The source (22) is inserted on the physical sheet with exactly this difference kernel. The same convention is used for the canonical 4pi tip cone.

To isolate the incoming covectors, use a semiclassical pseudodifferential cutoff, with parameter 1/K, equal to one on a neighborhood of {(Y,d):Y in supp f_K} in each source chart. Its complement applied to f_K is O(K^(-A)) in every preselected ordinary Sobolev norm for every A: in its oscillatory integral, the Y derivative of the phase is separated from zero and repeated integration by parts proves this statement. Symbols may be chosen constant on a slightly larger neighborhood, so the same conclusion holds after either physical control derivative. This permits discarding only paths whose INPUT canonical relation misses the original plane covector. Near an intersecting geometric/diffractive relation, the same test is made on the full joint phase (18) before any stationary variable is eliminated. A singular strict-diffraction coefficient is never multiplied by a vanishing source symbol to justify a bound.

Take a strictly diffractive finite-time contribution (17). Passing from the half-wave representation to the outgoing resolvent inserts a factor of modulus 1/(2K) at the positive frequency, with its fixed phase determined by the sine-kernel convention; integration in t selects xi near K. Negative frequencies are nonstationary at K>0. The resulting local resolvent kernel has the form

    K^(-1) exp(iK ell(X,Y)) b_K(X,Y),                         (24)

with b_K uniformly bounded with all fixed base derivatives and symbol derivatives. Arbitrarily smoothing remainders are included in (14). In Euclidean unfolded coordinates the first leg is |Y-V| for the first cone vertex V; the other leg lengths are independent of Y. Possible ordinary pre-reflections replace V and d by their unfolded images. Only the actual incoming paths from Section 4 have stationary input covectors.

Multiplication of (24) by (22) leaves an amplitude O(1) plus an O(1/K) term. Its phase in Y is |Y-V|+d.Y plus terms independent of Y. On the incoming line write Y=V-u d+v e, with u in a fixed compact subset of (0,infinity). Then

    |Y-V|+d.Y=d.V+sqrt(u^2+v^2)-u,
    partial_v^2 phase|_(v=0)=1/u.                            (25)

There is one stationary transverse variable v, and its Hessian is bounded above and below. The source support is compact and separated from V. A partition separates a fixed neighborhood of this line from its nonstationary complement. On the complement integration by parts in Y gives any power of K^(-1). On the line neighborhood the one-dimensional Morse change of variable reduces the phase to d.V+w^2/2, uniformly in u and the parameters. The Fresnel integral in w, or its rescaling w=K^(-1/2)z with a nonstationary tail estimate, bounds the v integral by C K^(-1/2). Integration over the bounded u interval preserves that bound. Thus the complete contribution of every path in (24) to (23) is

    O(K^(-1/2)).                                            (26)

This explicitly pays the size-K plane forcing. The fixed-time list is finite, so its sum has the same bound. No L2 norm of the long-arm boundary trace enters (26).

The argument retains controls. Smooth scaled geometric parameters differentiate b_K and ell; the latter may insert one factor K. A physical tau derivative changes them by O(1/R), so K/R=k is fixed. The source factor, source phase and cutoff in (22) have ZERO physical control derivative. The source Morse coordinate change depends smoothly on the vertex position; its derivatives are bounded on the compact source support. Differentiating under the full source integral before making that change gives an amplitude with the same O(1) bounds. The same stationary-phase proof gives (26) with both physical control derivatives. A physical target derivative is R^(-1)partial_X and has the same compensation. Any fixed number of target derivatives is allowed. Their constants are uniform over the fixed physical central ball. The exact late terms have already been bounded with the explicit domain chains (14g)--(14h).

The source-integral estimate would fail if a supposedly strict path approached a geometric diffraction pole at scale K^(-1/2); its S^0 symbol bound would not be uniform. Section 4 treats exactly those two primary paths with (18). It also uses fixed q before K grows. Thus the old untilted grazing defect is not being hidden inside the amplitude in (24).

## 6. Exact primary transitions and illumination bound

For H_j={E_j+t t_j:t>=0}, use X_j=t_j.(x-E_j), Y_j=n_j.(x-E_j), r_j=sqrt(X_j^2+Y_j^2), phi_j=arg(X_j+iY_j) in (0,2pi), and theta0=pi-alpha. The exact Dirichlet half-line solution for the original plane is

    U_Hj=p(E_j){exp[-ikr_j cos(phi_j-theta0)]F(a_-)
                    -exp[-ikr_j cos(phi_j+theta0)]F(a_+)},
    a_-=sqrt(2kr_j)cos((phi_j-theta0)/2),
    a_+=sqrt(2kr_j)cos((phi_j+theta0)/2).                      (27)

The first exponential is p(x)/p(E_j), the second is P_j(x)/p(E_j). The following calculation verifies the full canonical solution without prescribing a physical-optics current. For one rotated angular variable psi, use signed parabolic coordinates

    xi=sqrt(2r)cos(psi/2), zeta=sqrt(2r)sin(psi/2),
    X=(xi^2-zeta^2)/2, Y=xi zeta,
    Delta=(xi^2+zeta^2)^(-1)(partial_xi^2+partial_zeta^2).

The function exp(-ikX)F(sqrt(k)xi) satisfies Helmholtz because its equation, after multiplication by xi^2+zeta^2, reduces exactly to

    k[F''(a)-2ia F'(a)]=0, a=sqrt(k)xi.                    (28)

Indeed F'(a)=C_F exp(ia^2), so the bracket vanishes. Apply this once with psi=phi_j-theta0 and once with psi=phi_j+theta0. The resulting two Helmholtz solutions give (27). At phi_j=0 their phases and Fresnel arguments coincide. At phi_j=2pi they again coincide, with both arguments negated. Thus both boundary faces have zero trace. At r=0 the two constant terms 1/2 cancel and the field is O(sqrt(r)); its gradient is O(r^(-1/2)), which has finite local squared integral. This is the Friedrichs tip condition.

Abel evaluation of the Fresnel integral gives F(+infinity)=1 and F(-infinity)=0. Repeated integration by parts gives complete tail expansions away from a=0. Every tail has outgoing radial phase, since

    exp(-ikr cos psi)exp(i a^2)=exp(ikr).

Thus the geometrical incident plane has coefficient one, its Dirichlet reflected wave has coefficient -1, and the remaining cylindrical terms are outgoing. This also specifies the canonical choice uniquely: on the cut plane the homogeneous difference has zero trace on phi=0,2pi, finite tip energy, and only outgoing radial waves. Expanding it in sin(n phi/2), n>=1, each radial mode is an outgoing Hankel function H_(n/2)^(1)(kr); its singular r^(-n/2) behavior is incompatible with tip energy unless its coefficient is zero. This rules out an additional homogeneous outgoing tip contribution. The same conclusion follows by the flux identity with the finite-energy tip excised. Consequently (27) has exactly the incoming normalization of the odd 4pi-cone wave kernel used in (18).

For x in a fixed physical central ball,

    X_j=c Rj+ell_j+t_j.x,
    Y_j=eta Rj+n_j.x-tau_j.

Put v_j=cX_j+eta Y_j and w_j=eta X_j-cY_j. The reflection phase is exact and

    a_+=sqrt(k)w_j/sqrt(r_j+v_j)
        =eta lambda/sqrt(2)+O(R^(-1/2)),
    a_->=c_q sqrt(R), F(eta lambda/sqrt(2))=m_tilde.          (29)

The errors and their first physical controls and any fixed target derivatives have the indicated order. This follows directly by differentiating the displayed rational square-root formula; its denominator is comparable to sqrt(R). The Abel tail gives F(a_-)=1+O(R^(-1/2)). Consequently

    U_Hj-p=-m_tilde P_j+O_(C^1_tau C^(m_0)_x)(R^(-1/2)).     (30)

The derivative of its leading amplitude is exactly -2ik eta times that entire amplitude. The full coefficient (1+m)/2, including the half-infinite joining-arm contribution, is retained.

Here is a more precise normalization and locality argument for the two primary pieces. Put V_j=(E_j-Z0)/R. The incoming source port for tip j is a narrow phase-space neighborhood of

    Y=V_j-u d,  u>0, Y in supp grad chi,  input covector d.   (30a)

The source annulus is outside a ball containing all tips, so u ranges in a fixed compact positive interval. Choose the ports with a small width independent of K, and symbols equal to one on a larger neighborhood of the displayed incoming set. They can be disjoint because the two tips have distinct limiting horizontal incoming lines. Let B_j be an output microlocalizer near the reflected covector omega_j and the central target. The two omega_j and d are distinct, so these output neighborhoods can also be separated. A path localization between source and target selects the single encounter with E_j and its adjacent ordinary-reflection family. This last localization, rather than B_j alone, separates other diffractive itineraries with possibly overlapping output covectors.

The selected source-to-tip and tip-to-target tubes miss the other vertices and the other arm with positive scaled clearance. The incoming line has a horizontal level separated from the opposite arm's range. On the outgoing reflected ray the opposite normal coordinate is already positive at E_j and increases because n_i.omega_j=eta/(2q)>0. Along the finite target segment this gives a common margin. Ordinary reflection points adjacent to the transition remain in the same small tip neighborhood. Thus the physical cut plane and the canonical half-line have isometric neighborhoods of the entire selected propagation. Their doubles have the identical 4pi tip cone, with the same odd reflection and Euclidean densities.

Finite propagation is used for the sine wave, not for the half-wave. Subdivide the selected path into smooth tubes and a cone neighborhood. On each smooth tube the two sine initial-value problems agree until exiting the common chart. At the tip they use the same Friedrichs cone problem. At each subdivision use the complete Cauchy evolution, whose entries are S, partial_t S and their generator derivatives; one is not asserting a semigroup law for the sine operator alone. Composing these equal local Cauchy evolutions with the path microlocalizers identifies the full primary geometric/diffractive kernel, modulo a smooth kernel on compact time intervals. The local uniqueness argument is at the level of the full kernel, not its principal symbol. The Fourier transform of a compact-time smooth remainder has every prescribed inverse power of K; its control derivative has the same property by (14b) and the common rigid tip charts. The full intersecting phase (18) is retained across the transition, so the estimate is uniform at the moving O(K^(-1/2)) detuning.

To fix the incoming coefficient, consider the exact canonical U_Hj of (27), multiplied by a compact auxiliary cutoff chi_H equal to chi on the source port and equal to one on the selected tip/target tubes. The field chi_H U_Hj has zero trace on the ENTIRE half-line, including its remote part, because U_Hj itself has zero trace. Its exact force is [-Delta,chi_H]U_Hj. On the port (30a), the incoming observation angle is near theta0, the first Fresnel argument is positive of size sqrt(K), and the reflected argument is negative of size sqrt(K). At the center of the port, they are sqrt(2Ku) and -c sqrt(2Ku), respectively. Fixed small port width preserves these signs and bounds. Integrating the Fresnel tails by parts to any preselected order gives there

    U_Hj(Y)=p_K(Y)+exp(iK|Y-V_j|) b_j(Y,K),                 (30b)

where b_j is a full symbol of order -1/2 after the constant phase p(E_j) is retained. It has uniform finite base derivatives and physical control derivatives in the indicated oscillatory class. There is no reflected plane term on this incoming port.

The second term's covector is (Y-V_j)/|Y-V_j|, near -d, whereas the incoming plane covector is d. Applying the source port microlocalizer to [-Delta,chi_H]U_Hj therefore gives exactly the same incoming component as its application to f_K, modulo O(K^(-A)) for each prescribed A and all required derivatives. The commutator raises the cylindrical amplitude by at most one power of K, which repeated nonstationary integration absorbs. Since the cutoff symbol equals one in a neighborhood of the incoming set, its complete symbol acts as the identity there; no lower-order adjustment of the incident amplitude is hidden. In particular the incoming coefficient is exactly one.

For completeness, other pieces of this compact canonical forcing do not change the selected primary component. An outward cylindrical covector on the outer annulus continues away from the tip, so its forward path cannot reach that tip or the inner target. A reflected covector aimed at the selected target determines its supporting-line reflection point uniquely; near this transition that point is near E_j and its preceding incoming line lies in (30a). Reflected rays already on the outer annulus after that reflection point point outwards. The original plane contributes directly at covector d, which is separated from B_j. A plane-to-tip diffractive path must enter through (30a). These exhaust the one-tip half-line paths. Thus the selected primary part of the canonical field is the same as the selected propagator acting on this incoming source, to all orders needed here. This can equivalently be read directly from the exact cone kernel (18) with the source covector cutoff; the only stationary incoming component is (30b)'s plane.

This compact-source argument does not claim R_H[-Delta,chi]p=s_H+chi p for an infinite screen. That identity is false, since its proposed right side has trace -p on the far part of H. The valid compact field here is chi_H U_Hj, and every source component is accounted for by its incoming or outgoing covector. The Friedrichs condition at the identical tip is retained throughout. Odd-double restriction has the same difference-of-kernels normalization in both problems, as calculated after (23).

At the target, the selected canonical primary part equals -P_j F(a_+) up to O(K^(-1/2)). The direct p is excluded by B_j. The remaining term p(F(a_-)-1) is a strict cylindrical tail and has the stated size, including the consumed derivatives. A symbol equal to one on the full nearby reflected/diffracted output relation retains -P_j F(a_+) uniformly across the transition. Equation (29) then gives exactly -m_tilde P_j+O(R^(-1/2)). This matching is performed once for each tip. The direct plane is counted once by the zero-interaction part of (23); neither canonical direct plane is added again. All other finite paths are those estimated in (26), and every later return is the exact remainder (14f).

Combining (26), (30), the direct plane, and the complete late-time correction in (14) gives the actual estimate

    U=p+g_R+O_(C^1_tau C^(m_0)_x)(R^(-1/2))                 (31)

on every fixed real central ball. In particular this estimates the complete inverse response to the previously identified crossed endpoint traces. It does not identify those traces with elements of W_a, and does not discard their nonzero limiting L2 mass. The smallness in (31) is an oscillatory source-to-output estimate.

To pass to Y, choose a real ball B_b as in Section 1. A regular Helmholtz field g has its full Fourier--Bessel expansion there. For large n the Bessel series and angular orthogonality on b/2<r<b give

    |a_n|<=C sqrt(|n|+1)b^(-|n|-1)||g||_(L2(B_b)).           (32)

For the finitely many remaining n use the positive radial integrals of |J_|n|(kr)|^2; no division by a real Bessel value is used. On |z|<=K0, the entire mode satisfies |psi_n(z)|<=C(sqrt(2)K0)^|n|. Because b>sqrt(2)K0 and b>2L, summation proves ||g||_Y<=C||g||_(L2(B_b)). The error and each observed control derivative in (31) solve Helmholtz in this unchanged ball. Applying (32) proves the first estimate of (6) with every mode and the whole complex neighborhood.

## 7. Native full return and the compact outgoing-data family

The geometry, physical k,q, control rectangle, Friedrichs domain, source circle, independent complex modes and physical derivative conventions in Section 1 agree with fact_id 7408e92180c4a7e1. Its conclusion (i) gives the ACTUAL kernel (7), uniformly on each fixed central real ball, including the diagonal after subtraction of the free singularity, every prescribed finite source/target derivative collection, and both first physical controls. Its conclusion (ii) gives

    c_0 R^(-1/2) <= ||s_T||_(W_a -> C^1(Q_R;Y))
                                      <= C_0 R^(-1/2).      (33)

This fact is the sole predecessor. It is not re-proved or strengthened here. It pays the full small return, not the illumination bound (31). In particular the plane and regular entire inputs with incoming parts have not been placed in W_a. The finite derivative orders consumed by the following source-circle and thickness arguments are all covered by the fact's quantifiers.

We retain the fixed-source-circle mechanism needed for thickness. With nu_z pointing radially out of S_a, the exact exterior identity is

    w(y)=integral_(S_a)[partial_(nu_z)Phi(y,z)w(z)
                                  -Phi(y,z)partial_nu w(z)]ds_z. (34)

It follows from Green's identity and outgoing cancellation at infinity; rough compatible traces are obtained by continuity in H^(1/2) times H^(-1/2). For y on any fixed compact remote forcing set, the kernels and all their finite target derivatives are separated from S_a. Duality bounds the W_a unit ball in C^(r+1) of that set. Compact embedding then makes its image relatively compact in C^r, for each fixed r. The assertion is at one fixed finite R and needs no R-uniform modulus.

Applying the actual scattering solution operator to (34) gives the same formula with Phi replaced by G^s_tau on the output side. Fact 7408e92180c4a7e1 already controls that formula and its source-normal and first-control derivatives in the whole Y norm. Source points on S_a serve only as separated representation kernels near the remote tree; they are not individually asserted to be elements of W_a. Point sources with source in a fixed compact subset of |z|<a, and any preselected source-coordinate derivatives, do form bounded families in W_a. These distinctions will be maintained in the transfer.

## 8. Full adoption of the fixed-R positive-thickness transfer

Fix one finite sufficiently large R and one closed box Q in the bounded control rectangle. The transfer to be proved in this section is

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

Let epsilon_*>0 be any prescribed return budget. By (6), choose ONE finite R large enough that its illumination error is <gamma_*/(8sqrt(2)) and its return norm is <epsilon_*/4. Then choose ONE positive h so that both transfer errors in (35) are <min(gamma_*/(8sqrt(2)),epsilon_*/4). For C=C_(R,h,tau), uniformly on the same box,

    ||s_C[p]-g_R||_(C^1(Q_R;Y))<gamma_*/(4sqrt(2)),
    ||s_C||_(W_a -> C^1(Q_R;Y))<epsilon_*/2,
    sigma_min(D_tau(Re s_C[p](0),Im s_C[p](0)))>gamma_*/2.   (44)

Indeed the two-column real Jacobian error is at most sqrt(2) times the displayed C1 error. These are strict uniform margins on the complete positive-thickness Jordan obstacle. No h-versus-R rate is required. The geometry is fixed before ANY coefficient projection. Here P_N denotes exactly the finite-rank map Pi_N defined in the statement. Since every X_(2L) mode is retained,

    ||(I-P_N)g||_(X_L)<=2^(-N-1)||g||_(X_(2L))              (45)

uses that same R,h for all N. It cannot absorb a missing port source or change the physical geometry.

The selection in this section follows from the proved illumination and thickness arguments together with return fact_id 7408e92180c4a7e1. It is an existential choice of finite R and positive h, with no numerical certificate asserted.

Even acceptance of this first two-control unit would leave the original construction incomplete. The planar section requires many more real controls, and an arm attaching the remote material to a central obstacle crosses a retained full zero loop. The entire central attachment, turns, caps, back faces and complete outer-wall condition need their own actual-source argument. The original required condition is still zero trace of the actual coefficient-one-plane inner total field on an entire distinct connected smooth outer boundary. No equality of complete far fields follows from (44) alone. Half-wave nodal spacing is fixed, whereas the thin cap radius is O(h); it cannot be invoked as a small normal graph on those caps.


## 10. Explicit finite central/source derivatives and standalone quantifiers

The norms and geometry in the standalone statement use the exact completion Y and compatible W_a of predecessor fact_id 7408e92180c4a7e1. The real control centers are chosen in [-pi/beta,pi/beta), so all Q_R lie in the fixed compact rectangle [-13pi/(12beta),13pi/(12beta)]^2 contained in U. No derivative of the selected center tau^0(R) is taken.

For the additional real target/source ball B_B in the statement, first fix B>2a, then enlarge the unchanged central region slightly beyond its closure before choosing R large. The tree is still at distance eta R-O(1), so both material identifications, all lifts and the source cutoff can be the identity or zero, as appropriate, throughout this enlarged ball. This changes no physical screen or obstacle. It only changes fixed cutoff radii and thresholds. The target derivatives in (31) already allow this enlargement.

For fixed R and any preselected source multi-index omega, the map
 z -> partial_z^omega Phi_k(y,z)
is smooth jointly in y,z on the compact support of the remote forcing and a neighborhood of closed B_B. The two sets are separated by a positive distance. All derivatives of this function needed in the force of (40), and their first parameter derivatives after pullback, depend continuously on (tau,z) in compact sets. Their collective images are therefore compact in the force dual Hcal^*. This applies even when z is not inside S_a: these kernels are being inserted directly as separated loads, not called W_a elements. The compact-load convergence proof of (40)--(41) applies to each such derivative. Differentiation in z commutes with the variational inverse because its domain and coefficients are independent of z and the load is differentiable in dual norm. After one control derivative, the full right-hand side is still partial_j L-a'_j v, with both terms retained.

Consequently each source derivative of the scattered-kernel difference and its one-control derivatives converges in the central H^1 norm uniformly in tau and z. It solves the homogeneous constant-coefficient Helmholtz equation in the enlarged target ball, including when x=z, because this is the scattered field and the source singularity is absent. Repeated interior elliptic estimates on nested balls followed by Sobolev embedding give convergence of any prescribed finite target derivatives on closed B_B. Applying (32) on the unchanged real B_b gives the corresponding Y convergence. Finite source-normal or tangential differential operators on S_a are finite sums of coordinate derivatives with smooth coefficients fixed independently of tau,h; the claimed mixed derivatives thus follow from the same uniform convergence.

For p and the W_a unit ball, the identical local elliptic estimate upgrades the Hcal convergence of (40)--(41) to C^{m_0}(closed B_B) uniformly over the corresponding compact load families. This proves all of part (ii), for every preselected finite derivative collection; it asserts no uniform estimate over all orders at once.

For the finite-rank consumer write Pi_N g=sum_{|n|<=N}c_n psi_n. In the complementary sum |n|>=N+1, so
 sum_{|n|>N}|c_n|L^{|n|}
 <=2^{-N-1} sum_{|n|>N}|c_n|(2L)^{|n|}.
This proves (45) for all N with the already chosen physical R,h. At fixed finite R, each of the finitely many derivative transfer tolerances tends to zero with h, so h can be decreased once to meet them together with the two strict margins. No second physical configuration is introduced. This completes the entire theorem.


Use AGENTS.md to verify the above proof for the statement. Write the verification JSON to this exact path: /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json.
codex
I’ll use the three required verification skills in order, check the proof and its cited sources, then write the verdict JSON to the specified path.

exec
/bin/bash -lc pwd in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/verify-sequential-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'rg --files -g AGENTS.md -g SKILL.md -g GUIDANCE.md -g 7408e92180c4a7e1.md -g glossary.json .agents ../expert_guidance ../fact_graph /home/ddd/src/Pharos/.agents 2>/dev/null' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
/home/ddd/src/Pharos/.agents/skills/initialize/SKILL.md
/home/ddd/src/Pharos/.agents/skills/operate/SKILL.md
../expert_guidance/GUIDANCE.md
../fact_graph/facts/7408e92180c4a7e1.md

exec
/bin/bash -lc 'cat AGENTS.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc 'cat ../fact_graph/facts/7408e92180c4a7e1.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc 'cat ../expert_guidance/GUIDANCE.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 7408e92180c4a7e1
problem_id: sff2d-connected
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "BW13", "authors": ["Dean Baskin", "Jared Wunsch"], "title": "Resolvent estimates and local decay of waves on conic manifolds", "arxiv": "1209.4883v2", "year": 2013, "cited_for": "Theorems 1–2; Propositions 4–6; Lemmas 3–6; Sections 3–6 and Appendix A. Uniform compact-family adaptation, higher-domain free-tail correction and first-parameter Duhamel extension are proved in the submitted proof. Exact current v2 primary text read; Matlas searches returned unrelated hits."}, {"key": "FW16", "authors": ["G. Austin Ford", "Jared Wunsch"], "title": "The diffractive wave trace on manifolds with conic singularities", "arxiv": "1411.6913v3", "year": 2016, "cited_for": "Proposition 2.1, Corollary 2.3, Theorem 3.5, Section 4, Lemma 6.1 and Sections 5–6. Full strictly diffractive point-kernel S^0 symbols and their finite composition; no wave-trace order used. Exact v3 read; the point-symbol order is checked from Lemma 6.1 and Section 6 rather than the inconsistent printed class exponent before (4.9)."}]
---

## statement
Fix k>0 and q>=16. Fix an oriented orthonormal coordinate system in R^2; all coordinates below are in this system. Define

 c=(1/2)sqrt(1-1/(2q)), eta=sqrt(1-c^2), alpha=arccos(c),
 theta=2alpha, rho=2c^2-1, sigma=2c eta,
 t_1=(c,eta), t_2=(c,-eta), n_1=(-eta,c), n_2=(-eta,-c),
 omega_1=(rho,sigma), omega_2=(rho,-sigma), beta=2k eta.

The following choices specify the control boxes, but the kernel conclusion below is uniform on every fixed bounded control rectangle. Set

 m=eta exp(-i*pi/4)/sqrt(2pi) integral_{-1/4}^{1/4} exp(i eta^2 u^2/2) du,
 m_tilde=(1+m)/2, R_1=R, R_2=qR,
 a_j(tau_j)=-m_tilde exp(i[2k eta^2 R_j-beta tau_j]).

Here R>0 is the scale parameter. The real part of m is positive, so m_tilde is nonzero. Choose the unique tau_1^0,tau_2^0 in [-pi/beta,pi/beta) such that a_1(tau_1^0)=|m_tilde| and a_2(tau_2^0)=i|m_tilde|. Define

 Q_R={tau in R^2: |tau_j-tau_j^0|<=pi/(12beta), j=1,2}.

Fix any T_*>2pi/beta+1, and put U=(-T_*,T_*)^2. For tau=(tau_1,tau_2) in U define

 ell_j=(1/4)sqrt(R_j/k),
 y_j=-R_j omega_j+tau_j n_j, E_j=y_j-ell_j t_j,
 Z=((q+1)R/2-(tau_1+tau_2)/(2eta),
       eta(q-1)R/(2c)+(tau_1-tau_2)/(2c)),
 s_1=(q-1/(2q))R/(2c)+(-rho tau_1-tau_2)/(2c eta),
 s_2=R/(4c)+(-tau_1-rho tau_2)/(2c eta), A_j=s_j+ell_j,
 T_{R,tau}=(Z-[0,A_1]t_1) union (Z-[0,A_2]t_2),
 Omega_{R,tau}=R^2\T_{R,tau}.

For sufficiently large R, both A_j are positive and E_j=Z-A_jt_j. T_{R,tau} is the entire finite bent screen, with both faces, both tips and the node. Let P_{R,tau} be the nonnegative Dirichlet Friedrichs Laplacian on Omega_{R,tau}: its form domain is the closure of C_c^infinity(Omega_{R,tau}) in H^1, and its quadratic form is integral |grad v|^2. A zero-trace locally finite-energy Dirichlet solution belongs to this form domain after compact localization. An inhomogeneous trace is interpreted by subtracting a local H^1 lift of that trace before imposing the same condition. In particular the two faces are not assigned independent unconstrained node traces.

Let Phi_k(x,z)=(i/4)H_0^(1)(k|x-z|). If f solves (Delta+k^2)f=0 near the screen, let s_{R,tau}[f] be the locally finite-energy outgoing solution in Omega_{R,tau} with complete trace -f on the screen. Outgoing means the two-dimensional Sommerfeld condition at infinity. For central source points z define

 G^s_{R,tau}(x,z)=s_{R,tau}[Phi_k(.,z)](x),
 z_1(tau,z)=z-2[n_1.(z-Z)]n_1.

Here G^s is the scattered kernel, with the free diagonal singularity already subtracted.

Fix L>0, K_0=8L+1/k, b>4K_0+4/k, and a>b+1/k. Write S_a={x:|x|=a} and B_B={x:|x|<B}. For n in Z, with h=|n|, let

 psi_n(r,v)=(2/k)^h h! J_h(kr) exp(i n v).

Its holomorphic extension to C^2 is understood by its power series. For t>0 let X_t be the real Banach space of series g=sum_{n in Z} c_n psi_n with independent complex coefficients c_n and norm sum |c_n|t^{|n|}. Let Y be the completion of the regular Helmholtz solutions holomorphic on a neighborhood of {|z|<=K_0} in C^2 under the finite norm

 ||g||_Y=sum_{n in Z}|c_n|(2L)^{|n|}+sup_{z in C^2, |z|<=K_0}|g(z)|

The actual outputs asserted below belong to the uncompleted space as well. W_a is the space of outgoing Helmholtz solutions outside the closed disk of radius a having compatible Cauchy traces in H^{1/2}(S_a) times H^{-1/2}(S_a), with norm

 M(w)=||w|_{S_a}||_{H^{1/2}}+k^{-1}||partial_r w|_{S_a}||_{H^{-1/2}}.

Compatibility means both entries are the traces of the same outgoing solution; arbitrary independent boundary pairs are not allowed. For a Y-valued map h on Q_R set

 ||h||_{C^1(Q_R;Y)}=sup_{tau in Q_R}(||h(tau)||_Y+||partial_{tau_1}h(tau)||_Y+||partial_{tau_2}h(tau)||_Y).

All derivatives in tau below are physical control derivatives at fixed central x,z; only one control differentiation is asserted.

The complete finite-screen return theorem is as follows.

(i) For every fixed B>2a and integer m_0>=0 there are C_{B,m_0},R_{B,m_0}>0, depending only on k,q,T_*,B,m_0, such that, for R>=R_{B,m_0}, tau in Q_R and x,z in B_B,

 G^s_{R,tau}(x,z)=-Phi_k(x,z_1(tau,z))+E_R(tau,x,z),
 |partial_tau^mu partial_x^v partial_z^w E_R(tau,x,z)|<=C_{B,m_0}/R
       whenever |mu|<=1 and |v|+|w|<=m_0.

The statement includes the diagonal x=z. The same assertion holds uniformly for tau in any fixed closed subrectangle of U, with constants also allowed to depend on that rectangle. Each prescribed finite derivative collection has its own constants and threshold.

(ii) The actual scattering map w -> (tau -> s_{R,tau}[w]) satisfies, for all sufficiently large R,

 c_0 R^{-1/2} <= ||s_R||_{W_a -> C^1(Q_R;Y)} <= C_0 R^{-1/2},

where c_0,C_0>0 depend only on the preceding fixed data. All positive and negative Fourier modes and the complete compatible outgoing circle data are included.

(iii) The full inverse used in (i) has the following energy bound. For any sufficiently large fixed H, take smooth nested R-scale cutoffs containing the screen and all material changes, with j-th derivatives bounded by C_j R^{-j}. If a force is supported in {|x|<=HR}, and chi_R is such a cutoff equal to one on that ball, the outgoing and incoming inverses of P_{R,tau}-k^2 satisfy

 ||chi_R u||_{L^2} <= C(R/k)||f||_{L^2},
 ||chi_R u||_{H_k^1} <= CR||f||_{H_k^{-1}},

uniformly on closed bounded control rectangles. Here ||v||_{H_k^1}^2=||grad v||_2^2+k^2||v||_2^2 on the Dirichlet energy space, and H_k^{-1} is its dual; an equivalent norm for compact weak forces f=f_0+div F is the infimum of ||f_0||_2/k+||F||_2. The cutoffs may be enlarged by any fixed factor, changing C.

To specify material derivatives in this assertion, let Z_0=Z(0), let B_tau t_j=(A_j(tau)/A_j(0))t_j, and let

 F_tau(x)=Z(tau)+B_tau(x-Z_0),
 Psi_tau(x)=x+chi_{tree,R}(x)(F_tau(x)-x),

where chi_{tree,R}=1 near the whole reference tree, vanishes on a fixed central observation ball and outside an R-scale neighborhood, and has derivatives O(R^{-j}). For large R this is a diffeomorphism carrying the reference screen to T_{R,tau}. Pull solutions and complete weak forces back by Psi_tau to the reference Dirichlet energy space, and denote them by v_tau and mathcal F_tau. For every C^1 family of such supported forces,

 ||chi_R v||_{C^1(Q_R;H_k^1)} <= CR||mathcal F||_{C^1(Q_R;H_k^{-1})}.

The physical k is fixed throughout, the scaled frequency is K=kR, and q is fixed before R tends to infinity. No uniformity as q grows, as k tends to zero, or over all derivative orders at once is asserted. This is a theorem about zero-thickness screens. It asserts no original-plane illumination estimate, positive-thickness transfer, finite regular-control feedback estimate, or pair of smooth physical obstacles with equal far field. Regular entire Helmholtz controls and the plane wave have incoming parts and are not included in W_a merely because they solve Helmholtz near the screen.

## proof
There are no fact-graph predecessors in this proof. The two external sources used are specified here with their exact versions; the family and parameter extensions needed below are proved within this proof.

BW: Dean Baskin and Jared Wunsch, Resolvent estimates and local decay of waves on conic manifolds, arXiv:1209.4883v2 (2012; J. Differential Geometry 95 (2013), 183–214), Theorems 1–2, Propositions 4–6, Lemmas 3–6 and Sections 3–6. Theorem 1 says that for a nonnegative Friedrichs conic Laplacian, Euclidean outside a compact set, satisfying Assumptions 1–3, every compactly cut off resolvent continues from Im lambda>0 to Im lambda> -delta log Re lambda, Re lambda>delta^{-1}, and is bounded L^2 to L^2 by C|lambda|^{-1} exp(T|Im lambda|). Assumption 1 is uniform escape of every locally geometric geodesic, including geometric continuations through cones; Assumption 2 excludes three-cone geometric chains; Assumption 3 is transversality of cone flowouts along cone-to-cone geodesics up to the escape time. A continuation is geometric precisely when its two link directions are connected by a link geodesic of length pi. Proposition 6 identifies the transversality condition with absence of a nonzero normal Jacobi field whose metric length vanishes at both cone endpoints. Theorem 2 says that for each smoothing gain s, a sufficiently large time T_s has chi U(t) chi: E_r -> E_{r+s} for all r and t>T_s; E_r=D_r direct-sum D_{r-1}, where D_r is the Friedrichs power scale. Section 5 proves that the wave argument holds with two Euclidean ends, and that the odd subspace of a double gives the Dirichlet problem. Section 6 proves the resolvent assertion from that smoothing property using the free wave correction on each end. Only the real positive-frequency bound is needed here.

FW: G. Austin Ford and Jared Wunsch, The diffractive wave trace on manifolds with conic singularities, arXiv:1411.6913v3 (2016 revision; first posted 2014), Proposition 2.1, Corollary 2.3, Theorem 3.5, Section 4, Lemma 6.1 and the complete composition argument of Section 6. The point-kernel result used is the following specialization to dimension two. On an exact product cone with link Y, away from link geodesics of length pi, the single-diffraction half-wave kernel has the representation integral exp(i[r+r'-t]lambda)d(t,r,y,r',y',lambda) d lambda, with full symbol d in S^0. Its principal coefficient is (rr')^{-1/2}(2pi i)^{-1} chi_+(lambda) K[exp(-i pi sqrt(Delta_Y))](y,y'), when written on scalar kernels with their metric densities understood; the remainder is of strictly negative symbol order. For a conic metric the formula has the nonzero Jacobi determinant factors Theta^{-1/2} on its legs; Theorem 3.5 still gives the full S^0 class, with remainder S^{-1/2+epsilon} for every epsilon>0. Lemma 6.1 transports this result along a single diffractive path with nonconjugate initial and final legs: the phase is their total length minus t, the amplitude is S^0, and the principal coefficient has the same link kernel, the inverse square roots of the two leg lengths, the two Theta factors, the Morse factors, and the composed order-zero microlocalizer symbols. Section 6 composes finitely many such factors by nondegenerate stationary phase under nonconjugacy of consecutive cones. Starting from Lemma 6.1, each further diffraction in dimension two decreases the point-kernel symbol order by 1/2. Thus an itinerary with h>=1 diffractions has order -(h-1)/2 and, in particular, order at most zero. We use this conservative S^0 consequence with its full symbol estimates. We do not use the trace theorem or its extra stationary phase factor. In particular the single-diffraction order is taken from Theorem 3.5/Lemma 6.1 and the order calculation in Section 6, not from the inconsistent printed class exponent preceding (4.9), nor from the trace order. The needed order calculation is also spelled out in paragraph 7 below.

The source versions were checked against their current arXiv pages. Theorem search was attempted and returned unrelated hits; none of those hits is cited as either paper's theorem. The paper identifiers in this proof are their actual arXiv identifiers and in-paper labels.

1. The actual domain and its double.

The formulas for Z and s_j follow by solving y_1+s_1t_1=y_2+s_2t_2. Consequently the two arms have the asserted endpoints. Their angle is theta=2alpha in (2pi/3,pi), and their lengths are positive for all sufficiently large R uniformly for bounded tau. The broken arc is simple. Its complement is connected: the two sectors at the node can be joined by passing around either finite tip. All coordinates on the screen have first coordinate at least R/3 for large R, since its endpoints have first coordinates -rho R_j-c ell_j-eta tau_j and its node has first coordinate (q+1)R/2+O(1).

Take the intrinsic metric completion of the cut plane. There are two distinct boundary copies of Z, one for the sector of angle theta and one for the sector of angle 2pi-theta. Their intrinsic distance is positive: any joining path must pass around one of the finite tips. Their equality as physical coordinate pairs does not identify them in this completion. Doubling along both faces gives a boundaryless conic surface with two Euclidean ends and four cone points: the two tips have angle 4pi, and the node copies have angles 2theta and 4pi-2theta. The involution interchanges the two copies of the slit completion. Its odd subspace, under the isometry u -> (u,-u)/sqrt(2), has exactly the screen's Dirichlet Friedrichs form. This follows first for smooth functions vanishing near the boundary by reflection and the equality of form integrals, and then by closure in H^1. It includes the Friedrichs finite-energy condition at every tip and both node sectors. Thus the Dirichlet kernel is the difference of the double's kernels from the same and the opposite source copies; there is no extra factor of two.

Scale by R about Z_0=R Z_*, where Z_*=((q+1)/2,eta(q-1)/(2c)). The scaled tip distances A_j/R tend to

 lambda_1=(q-1/(2q))/(2c), lambda_2=1/(4c).

Choose once a sufficiently small closed rectangle of positive lengths around this pair, and a small closed neighborhood of the scaled vertex positions. The family arising for bounded tau and large R is contained there. The cone angles are fixed. The central physical balls shrink to the interior point -Z_*, which is separated from every cone and seam. We choose fixed scaled open source and target neighborhoods about that point, with closures separated from the screen. The neighborhoods and the length rectangle are decreased below whenever needed. This makes each strict inequality below uniform, without claiming it for every possible pair of positive arm lengths.

2. Geometric escape and the cone hypotheses.

Use the radial function r=|x-Z| in scaled coordinates. On a straight unit-speed leg, (r^2)''=2. At an ordinary seam crossing, its physical projection is a specular reflection in a radial side. The change of velocity is normal to that side, so (x-Z).dot x is unchanged. At a tip, the link has circumference 4pi. A link continuation by length pi projects either to straight continuation or to the limiting reflection in that supporting line. The same radial scalar product is preserved in both cases. A ray tangent to a side is covered by these equalities. At a node r=0, the one-sided derivatives of r^2 both vanish, regardless of which allowed geometric continuation is chosen. Hence along every geometric geodesic, including those only locally approximable at successive cones,

 r(t)^2=t^2+b_0t+c_0.

If r(0)<=H_0, unit speed gives |(r^2)'(0)|<=2H_0, and consequently r(t)>=t-H_0 for t>=H_0. Once outside a sufficiently large radial ball and pointing outwards the geodesic never returns. This is uniform geometric escape; it makes no assertion of escape for arbitrary diffractive paths.

We enumerate the cone-to-cone legs without an intervening cone. A leg from a node is radial, so it reaches a tip along a seam or escapes; it cannot meet a second radial side transversely. The other possible legs are the tip-to-tip chord on its permitted lifts. To justify completeness, unfold ordinary reflections in radial sides. Three side contacts require angular sweep at least 2theta>pi in the smaller sector, whereas a straight line missing the origin has angular sweep less than pi. In the larger sector the two sides are already separated by more than pi. A tip-to-opposite-side-to-the-same-tip leg would require the perpendicular foot on that other side; its radial coordinate is rho times a positive length and is negative since rho<0, so that foot is outside the side. A path starting or ending at a tip is counted with that side contact in the unfolding test. Passing beyond a finite tip removes a potential side contact and introduces no additional intersection with a supporting line. These observations leave precisely the radial legs and the chord.

There is no geometrically continued three-cone chain. At a node, the two seam directions differ by theta, or by 2pi-theta at the other node; neither is pi modulo the corresponding link circumference. At a tip, the two radial directions toward the two node copies differ by 2pi on the 4pi link. They are not a geometric pair. Let vartheta_i be the chord angle from the ray toward the node at tip i. The nondegenerate triangle has

 0<vartheta_i<pi-theta,
 tan vartheta_1=sigma lambda_2/(lambda_1-rho lambda_2),
 tan vartheta_2=sigma lambda_1/(lambda_2-rho lambda_1).

Thus neither radial/chord pair nor a repeated chord gives a link difference pi. This also treats repeated cone labels. Along each leg unfolding makes a normal Jacobi field an affine scalar function of arclength. Its metric length vanishes at both endpoints only if that affine function is zero. This verifies BW Proposition 6 and FW's leg nonconjugacy, including the source-to-cone and cone-to-target legs when they are used below. Cone separations, leg lengths between different cones and the finitely many angular gaps have positive lower bounds on the chosen compact family. All three BW hypotheses hold with uniform margins.

3. Uniform weak smoothing and full energy inverse.

Here is why applying BW to this family supplies common constants. Choose cone balls of a radius less than 1/200 of the minimum cone separation. Their product cone metrics are identical throughout the family. Away from these balls choose a finite atlas, finite time subdivisions and a microlocal partition of sufficiently small diameter. BW's Lemmas 3 and 4 exclude, respectively, a long geometrically realizable word and a three-cone word geometric at its middle interaction. If there were no uniform partition diameter, compactness of the family and closedness of the geometric relation, exactly as in their proofs, would give a limiting forbidden geometric trajectory for a member of the compact family. The escape estimate and angular gaps in paragraph 2 rule this out. The transverse Jacobi constants in their Proposition 5 are uniform, since the relevant affine legs have lengths in compact positive intervals.

For completeness the smoothing mechanism is the following. BW Lemma 5 decomposes a wave over three successive cone interactions. A pair of successive strict diffractions acquires 1/2-epsilon regularity in dimension two: the first provides coisotropic regularity, transverse propagation to the next cone provides nonfocusing relative to that higher regularity by Proposition 5, and Proposition 4 at the second cone gives the gain. A geometric middle interaction between three cones is excluded. The remaining word with only a middle strict diffraction escapes during the next uniformly bounded interval. A source initially near a cone is propagated for a small common time to the interior microlocal partition before this decomposition. Escaped terms lie in the outgoing region and do not return. Iterating the decomposition gives any prescribed finite gain in D_r direct-sum D_{r-1}. Only finitely many cone model, interior propagation, energy and cutoff seminorms occur for each prescribed gain and each fixed finite time interval. They are bounded uniformly on this compact family. Thus BW Theorem 2 holds here uniformly for every preselected finite collection of domain orders. Its smoothing time is chosen after those orders; there is no assertion of infinite smoothing at one fixed time.

BW Section 6, applied on both ends, now gives ||chi(P-K^2-i0)^{-1}chi||_{2->2}<=C/K for K large, uniformly in the scaled family. The spatial cutoffs can all be chosen constant near each cone, so they preserve every power domain needed. An explicit version of its free-tail correction, also needed for point kernels, is given in paragraph 8. The error there is eventually smaller than 1/2 on L^2, so inversion is the full convergent operator inverse. This step includes arbitrary later propagation. The uniqueness of the outgoing solution follows from the flux identity, Rellich's argument on the Euclidean ends and unique continuation; there is no independent bounded interior component. Incoming estimates follow by complex conjugation.

Unitary L^2 dilation supplies the factor R^2 for the resolvent operator. Therefore, with K=kR, the physical cutoff norm is <=CR/k. Local Caccioppoli on nested cutoffs gives L^2 force to H_k^1 solution with the same O(R) bound for fixed k. In detail, testing with chi^2 conjugate(u) bounds ||chi grad u||^2 by C(k^2||chi_1u||^2+||f|| ||chi_1u||+R^{-2}||chi_1u||^2); using the L^2 estimate gives the assertion. Taking the adjoint of this estimate for the incoming inverse gives H_k^{-1} force to local L^2 with O(R) norm. For f=f_0+div F, the same weak test yields a gradient bound by C(k||chi_1u||+||f_0||/k+||F||); the F term is absorbed by Cauchy–Schwarz. Taking the infimum over decompositions proves the H_k^{-1} to H_k^1 bound. Every cutoff commutator is supported in a smooth annulus with derivative O(R^{-1}). No H^2 regularity at a tip is used. These estimates hold for arbitrarily enlarged fixed cutoff radii, as required for the nested estimates.

4. Exact first physical material derivatives.

The map Psi_tau in the statement satisfies, on its support,

 F_tau-x=O(1), D Psi_tau-I=O(R^{-1}),
 D partial_j Psi_tau=O(R^{-1}), j=1,2.

The estimates hold with the corresponding R-scale bounds for higher spatial derivatives. They follow from A_j comparable to R and their bounded control velocities, and from the cutoff bounds. Psi_tau is a global diffeomorphism for sufficiently large R, equal to the identity centrally and near infinity. Write J_tau=det D Psi_tau and G_tau=J_tau D Psi_tau^{-1}D Psi_tau^{-T}. On the fixed reference Dirichlet form space the pulled-back equation is

 a_tau(v,h)=mathcal F_tau(h),
 a_tau(v,h)=integral [G_tau grad v.grad conjugate(h)-k^2 J_tau v conjugate(h)].

Both partial_jG_tau and partial_jJ_tau have size O(R^{-1}), with compact support in the allowed R-scale region. Difference quotients and the uniform inverse bound first prove differentiability and then give the exact equation

 a_tau(v_j,h)=mathcal F_j(h)-a'_j(v,h),
 ||a'_j(v,.)||_{H_k^{-1}}<=C R^{-1}||chi_R v||_{H_k^1}.

Indeed, subtract the two equations, apply the inverse to the difference, and use convergence of the coefficient difference quotients in their multiplier norms. The term multiplying the difference of solutions tends to zero for fixed R, proving the derivative equation rather than assuming it. Applying the energy inverse to this equation and to the original one gives

 ||chi_R v_j||_{H_k^1}<=CR||mathcal F_j||_{H_k^{-1}}+C||chi_1 v||_{H_k^1}
 <=CR(||mathcal F_j||_{H_k^{-1}}+||mathcal F||_{H_k^{-1}}).

Thus the inverse variation contains both inverse factors: R times R^{-1} times R is R. All source, endpoint, Jacobian and coordinate derivatives belong to mathcal F_j or a'_j. This proves (iii), with no frozen endpoint density and no assertion of an Eulerian H^1 derivative at a moving tip. Since the maps are the identity centrally, observed material derivatives are physical derivatives.

5. Every central geometric path and every strict diffraction margin.

First take tau=0 and x=z=0, and measure tangential coordinates from Z. Put h_j=eta R_j and b_j=t_j.Z. The central point has components -b_j t_j+h_j n_j. Direct computation gives

 b_1=[q-1/2-1/(4q)]R/(2c),
 b_2=(3/2-q)R/(4c)<0.

The normal foot on side 1 is b_1, strictly between 0 and A_1, with both endpoint distances bounded below by positive multiples of R. The side-2 foot is outside the finite side. Thus there is exactly one ordinary single-reflection return, on the long side. Its reflection point remains a uniformly positive scaled distance from the node and tip for all the fixed central neighborhoods and nearby scaled family members.

There is no two-reflection central path. For an initial side-2 reflection followed by a point Z-st_1 on side 1, the tangential coordinates relative to line 2 of the reflected central source and that target are -b_2>0 and -rho s>0. Their joining segment cannot intersect line 2 in its allowed negative tangential half-line. For the other order, the source reflected in side 1 has line-2 tangential coordinate -b_2+2h_1 sigma>0, as does the central target. The same test excludes the final reflection. Three ordinary reflections are excluded by the unfolding sweep 2theta>pi. A reflection twice consecutively on the same line is impossible for a straight intervening leg. Passing around a finite endpoint creates no bend. These tests include every sheet of the double via physical projection. The direct central segment misses the screen. The only non-direct geometric path is therefore the one long-side reflection, with Dirichlet coefficient -1.

It remains to classify cone legs from or to a central point. Direct central-to-tip directions have limiting angle alpha from the ray pointing toward Z. A central ray can also first reflect on the long side and then reach the short tip. The reflection point lies in the long side, and its terminal angle a_ref satisfies

 tan a_ref=eta(q+2rho)/[c(q+4eta^2)], 0<a_ref<alpha.

This follows by reflecting the central source in side 1 and resolving the vector from tip 2 to that image in the (t_2,n_2) basis. Positivity of q+2rho and q+4eta^2 proves the first inequality, and q+2rho<q+4eta^2 proves the second. There is no corresponding reflection on the short side before reaching tip 1 by the positive tangential-coordinate test just used. A last leg to a node must be radial, so an earlier ordinary reflection would have to be tangent to the side; it creates no additional leg. The source lies in the inner sector. There is no cone-free central leg to the other node copy. The list is unchanged under reversing paths. It includes the long-side-reflected leg ending at the short tip.

Here is a check on the full cone links, rather than on a single planar drawing. At the long tip, the directions in the relevant lifts form a subset of

 {0,2pi,alpha,4pi-alpha,vartheta_1,4pi-vartheta_1}

on the circle of length 4pi. At the short tip they form a subset of

 {0,2pi,2pi+alpha,2pi-alpha,2pi+vartheta_2,2pi-vartheta_2,
                 2pi+a_ref,2pi-a_ref}.

The directions 0 and 2pi lead to the different node copies. Since

 2alpha=theta<pi,
 alpha+(pi-theta)=pi-alpha<pi,
 2(pi-theta)<pi,

no difference in either set is pi modulo 4pi. Taking subsets of these sets covers all permitted incoming and outgoing pairings, including the reflected first and last legs and arbitrary repeated cone visits.

At the inner node use link length 2theta. The allowed directions are 0,theta,theta-delta,theta+delta, where delta is the angle between the central ray and the appropriate side. At the limit

 sin delta=eta/|Z_*|<=2eta/(q+1).

For q>=16, alpha<3pi/8 and delta<pi/12, whereas alpha>pi/3. In particular theta+delta<pi, theta-delta>pi/2 and 2delta<pi/3<2theta-pi. Link geodesics of length pi can give differences pi or 2theta-pi. The possible nonzero smaller differences in this set are delta,2delta,theta-delta,theta,theta+delta. The first two are below 2theta-pi, the others exceed it, and all are below pi; hence none is geometric. At the other node only its two side directions occur. They differ by 2pi-theta, strictly greater than pi and strictly less than 2(2pi-theta)-pi. These are not a geometric pair either.

The inequalities are strict for the fixed q and fixed limiting length pair. Shrinking the compact family and fixed scaled central neighborhoods preserves a positive lower bound on all these finite angle gaps, leg lengths and reflection-point margins. The actual ell_j/R perturbations are O(R^{-1/2}), and the physical x,z,tau perturbations give O(R^{-1}) changes. Thus, for R large, every cone interaction of every central-to-central itinerary is strictly diffractive with a common positive angular margin. Arbitrarily many repeated visits do not create new direction types, because the list of cone-to-cone legs is already complete.

6. The cross-arm wave is retained.

The preceding classification does not assert that the raw source cross trace is small. One can check the relevant geometric contribution directly. On line 1 use the full-line current 2 partial_{n_1}Phi_k(.,0), restricted to its finite arm. For a point Z-st_2 with R/8<=s<=R/4 on the short arm, stationary reflection in line 1 occurs at radial coordinate

 t_*(s)=s(q-1-1/(2q))R/(R+2cs).

For q>=16 this point lies strictly within the long arm, with distances of order R from both endpoints. The full-line single-layer field on the source side equals Phi_k(Z-st_2,z_1(tau,0)). At tau=0 the two omitted tails have no stationary point. Their phase derivatives are bounded away from zero, their endpoint amplitude is O(R^{-1}), their amplitude derivative is O(R^{-2}), and their far-tail amplitude is O(R|t|^{-2}). Integration by parts bounds their sum by O(R^{-1}). Consequently the restricted current produces the image wave plus O(R^{-1}) on this short-side window. The image wave is O(R^{-1/2}) on a window of length proportional to R and is not a small L^2 trace. Bounded physical controls and fixed source derivatives preserve these estimates, since the phase derivatives acquire only bounded physical factors and the endpoint velocities are bounded.

This check is included to identify a contribution that cannot be discarded. It is not used as a lower bound for the actual central return and no small norm for this raw cross trace is assumed. Its ordinary reflected leg, its later cone interactions, and all their repetitions remain in the following full wave construction.

7. Finite-time full point kernels.

Fix a finite scaled propagation time T. The minimum cone separation and the finite list of cone-free legs imply that only finitely many cone itineraries have length at most T. Their numbers may depend on T. Source/target neighborhoods are away from all cones. Cover the finitely many relevant wavefronts by the path microlocalizations of FW Section 4.1, with ordinary propagations on unfolded Euclidean charts and exact cone propagations in the fixed cone neighborhoods. Every cone factor is uniformly away from its length-pi link relation by paragraph 5. The link kernel of exp(-i pi sqrt(Delta_Y)) and all its needed derivatives are therefore bounded. All ordinary legs and their subdivisions are nonconjugate.

The full S^0 estimate, not just a principal coefficient, is preserved in this construction. For the order count, set the intermediate frequency to lambda v when composing two positive-frequency conormal kernels. The frequency Jacobian supplies lambda; stationary phase in v and the two intermediate spatial variables supplies lambda^{-3/2}. Joining another diffraction therefore supplies lambda^{-1/2}; joining a geometric leg with symbol order 1/2 supplies net order zero. The transverse Hessian of the sum of Euclidean leg lengths is nonzero: in a normal coordinate at an interior subdivision it is the sum of the reciprocals of the two positive leg lengths, and the longitudinal/frequency block has nonzero determinant. This is the flat case of FW Section 5's Jacobi determinant calculation. Thus its inverse and every required derivative are uniformly bounded on the chosen compact sets. Stationary phase with remainder gives symbol seminorm estimates of every fixed finite order. Iterating finitely many times gives, for a path gamma with h>=1 diffractions,

 integral exp(i[ell_gamma(xi,zeta)-t]lambda)
       b_gamma(t,xi,zeta,lambda) d lambda,
 b_gamma in S^{-(h-1)/2},

modulo a smooth kernel, uniformly in the family. Here xi,zeta are scaled source/target coordinates and ell_gamma is the sum of the appropriate smooth leg lengths. In particular b_gamma is in S^0. The negative-frequency branch has the corresponding conjugate phase and the same order. Finite sums of these expressions and smooth residuals cover the complete finite-time central kernel. The full remainder in each cone model is lower order and remains in the stated symbol class; no leading-symbol replacement of the actual propagator is made.

FW formulates its result on a compact manifold. To use it here, close both Euclidean ends outside a ball beyond the causal range for time T. The sine propagator S(t)=sin(t sqrt(P))/sqrt(P) on the region in question is unchanged by finite propagation. This comparison is made for the sine wave equation; the half-wave operator itself is not claimed to have finite propagation. The positive and negative half-wave formulas give the sine kernel by the microlocal inverse-frequency factor, plus smooth low-frequency terms. Thus the diffractive sine symbols have order at most -1.

With a smooth compact time cutoff the Fourier transform at K>0 of such a term is exp(iK ell_gamma)c_gamma(K), with c_gamma in S^{-1}. One way to see the bound with derivatives is to rescale lambda=Kv and apply stationary phase in (t,v) near t=ell_gamma,v=1. The Jacobian K cancels the two-variable stationary-phase factor K^{-1}; the S^{-1} amplitude remains O(K^{-1}). Away from this critical point integration by parts gives arbitrary powers. A finite number m of scaled spatial derivatives costs at most K^m. Uniform base-variable symbol estimates provide all mixed source/target derivatives in this assertion.

All non-diffractive propagations are flat. Their complete local wave kernels agree with the unfolded Euclidean kernel modulo a smooth kernel, by the wave equation and local uniqueness on their propagation neighborhoods. This identifies the direct and the one long-side reflected contribution to all symbol orders, rather than only to principal order. Odd projection gives the reflected sign -1. The direct term is removed before taking any point-kernel norm, including on the diagonal. More explicitly, on central neighborhoods the screen and free sine kernels agree for small positive times before a signal can reach the screen and return. Their difference vanishes on that whole interval. Hence subtracting the complete free kernel introduces no t=0 boundary term. The reflected kernel is also zero before its positive travel time. Smooth compact-time residuals after these cancellations have Fourier transforms decreasing faster than every preselected power of K. We have therefore identified the finite-time scattered contribution as the negative mirror Green contribution, plus diffractive terms of order K^{-1}, plus an arbitrarily decreasing smooth remainder, subject to the exact late-time assembly next.

8. The outgoing correction and arbitrary late returns.

We give the construction with real wave equation convention (partial_t^2+P)S=0, S(0)=0, partial_tS(0)=I, so that for Im K>0 the outgoing inverse is integral_0^infinity exp(iKt)S(t)dt. This fixes all signs without depending on Fourier normalizations in BW. Let chi_1,chi_2,chi_3 be nested smooth spatial cutoffs, with chi_1=1 on supp chi_2 and chi_2=1 on supp chi_3. The smallest equals one near all cones, the central source/target neighborhoods and the supports of all coefficient variations. All are constant on cone neighborhoods. Their transition regions are in Euclidean ends. Let chi=chi_1. Choose a smooth spacetime cutoff zeta equal to one for t<=r+T_0 and zero for t>=r+T_1 on the ends, independent of space on the compact interior. Here T_1>T_0 is fixed after choosing the required smoothing gain, and r is a smooth end radial coordinate.

For t>=0 put A(t)=zeta(t)S(t)chi and

 F(t)=[partial_t^2+P,zeta]S(t)chi.

Extending A by zero to negative t gives (partial_t^2+P)(H(t)A(t))=delta(t)chi+H(t)F(t). Thus its time transform R_tilde satisfies (P-K^2)R_tilde=chi+F_hat. On each free end solve

 (partial_t^2+P_0)V=(1-chi_2)F, V(0)=partial_tV(0)=0,

where P_0 is the Euclidean positive Laplacian and the source is extended by zero. Define

 R_sharp=R_tilde-(1-chi_3)V_hat,
 E=the time transform of [chi_2 F+[P_0,chi_3]V].

The relations chi_3(1-chi_2)=0 and P=P_0 on the transition regions give the exact identity

 (P-K^2)R_sharp=chi+E=chi(I+E).

The last equality holds since E is supported where chi=1. The construction is applied separately on the two ends and then summed. Its correction factor 1-chi_3 vanishes on the central target neighborhood, where R_sharp is exactly the finite-time sine transform.

Here are the estimates needed on E, including negative input orders. Use D_s=Dom((1+P)^{s/2}) for s>=0, its dual for s<0, and the energy pairs E_s=D_s direct-sum D_{s-1}. Given finite integers N,J and a finite number of time derivatives, choose the gain in paragraph 3 larger than 2J+N plus the orders of all the commutators and time derivatives that will be used. On any compact spatial region the support of derivatives of zeta is a fixed finite late-time interval. Thus F and its required time derivatives map D_{-J,c} to D_{J,c} uniformly, and have as many continuous time derivatives as chosen. Spatial cutoff multiplication preserves these domains: it is constant near the cones, while its commutator with P is supported in the smooth region. Induction in integer powers, local elliptic estimates there, duality and interpolation justify the same assertion for the finite domain indices being used. This avoids any false use of ordinary H^s regularity at a cone.

The exterior correction has a nonzero free tail in dimension two. To bound it, compute the real-convention counterpart of BW (12)–(13):

 V=(1-chi_2)A-S_0(t)(1-chi_2)chi+q(t),
 (partial_t^2+P_0)q=[P_0,chi_2]A,
 q(0)=partial_tq(0)=0.

The source of q is compact in space and time, since [P_0,chi_2] has compact support and zeta eventually vanishes there. For large t and x in a fixed compact set its convolution is evaluated strictly inside the smooth part of the two-dimensional free sine kernel

 S_0(t,x,y)=(2pi)^{-1}(t^2-|x-y|^2)^{-1/2}, t>|x-y|.

For t beyond the maximum source time plus all relevant distances, this kernel is analytic in t and its j-th time derivative is O(t^{-1-j}); fixed spatial derivatives and pairings against compact D_{-J} distributions give analogous polynomial bounds. The same holds for S_0(t)(1-chi_2)chi. At [P_0,chi_3], the first term (1-chi_2)A vanishes. On bounded time intervals the smoothness of V follows directly from its smooth late forcing F and finite-time wave energy estimates; the separate expressions in the displayed decomposition need not each be smoothing at early times. Therefore the combined function [P_0,chi_3]V has the prescribed finite time regularity, vanishes near t=0, and has the controlled analytic free tail. Time integration by parts is now legitimate, with no boundary contribution at zero or infinity; after sufficiently many differentiations the tail is integrable. This is precisely the mechanism of BW Lemma 6, and it applies between the specified positive and negative power-domain spaces. It gives

 ||E(K)||_{D_{-J,c}->D_{J,c}}<=C_{N,J}K^{-N}.

Uniformity holds because source supports, maximal times, free-end coordinates and the finite domain estimates all have already been chosen uniformly. Increasing a desired finite N or J increases T_0; it does not require controlling an uncut infinite wave integral.

For N>=1 and K large, ||E||_{L^2->L^2}<1/2. The exact outgoing identity is

 R(K)chi=R_sharp(K)(I+E(K))^{-1}.

It follows first for Im K>0 from the equation and outgoing uniqueness and then on the real axis by the preceding estimates. Since E maps into the region where chi=1, one also has the particularly useful exact remainder identity

 R(K)chi-R_sharp(K)=-R(K)E(K).

Every later return is included in R on the right; no finite itinerary sum is substituted for that inverse.

Only the following same-order resolvent estimates are needed. For each fixed nonnegative even integer s, fixed compact input support and fixed local output cutoff chi_o constant near the cones, there are finite M_s>=0 and C_s such that

 ||chi_o R(K)g||_{D_s}<=C_s(1+K)^{M_s}||g||_{D_s},
             g in D_s with that compact support.                 (R_s)

The constants may depend on the selected supports and s; use the maximum for the finite list of supports below. To prove (R_s), start at s=0 with the cutoff L^2 bound. On any compact annulus away from the cones, nested interior elliptic estimates for (P-K^2)u=g bound each prescribed finite ordinary Sobolev norm of u by a polynomial in 1+K times the local L^2 norm of u plus the corresponding finite Sobolev norms of g. The coefficients and cutoff derivatives in these estimates are uniform. For s=2p, use nested cutoffs constant near the cones and induct on p in the graph-domain identity

 (1+P)(chi_o u)=chi_o g+(1+K^2)chi_o u+[P,chi_o]u.

At p=1, local energy regularity and the L^2 right-hand side place chi_o u in the Friedrichs operator domain D_2. For the induction step, the first two terms belong to D_{2p-2} by the input assumption g in D_{2p} and the preceding step on larger cutoffs. The commutator is supported away from cones, where the just established ordinary interior estimates control it in H^{2p-2}, and therefore in D_{2p-2}, by a polynomial times ||g||_{D_{2p}}. The graph norm now gives chi_o u in D_{2p} with the same type of bound. This proves (R_s) for the nonnegative even orders actually used. It does not assert arbitrary regularity gain by R. In particular, R delta_z retains its logarithmic diagonal singularity and is not locally H^1; no estimate from D_{-2,c} to D_{1,loc} is asserted or used.

Choose an even J>m_0+2. Apply the already proved error estimate with domain parameter J+2. Since D_{-J} embeds continuously in D_{-(J+2)}, this gives

 E:D_{-J,c}->D_{J+2,c}, with norm <=C_N K^{-N}

for any selected finite N after increasing the smoothing time. In the undifferentiated remainder the exact sequence of spaces is

 D_{-J,c} --E--> D_{J,c} --R--> D_{J,loc}.

Here the first arrow may discard two of E's available positive orders, and the second is precisely (R_J). Hence the cutoff remainder -R E has norm at most C K^{M_J-N} from D_{-J,c} to D_{J,loc}. The regularity gain belongs to E, not to the full resolvent.

Take N>N_0+M_J and only then localize both variables to the central neighborhoods. D_J there has the usual local H^J estimates in Euclidean charts. Centrally supported delta functions and all their derivatives of order at most m_0 have uniformly bounded D_{-J} norm, by dual local H^J embedding on a chart separated from cones. The localized target H^J norm embeds into C^{m_0}. Apply the smoothing composition -R E, rather than R alone, to those delta derivatives. This proves that its central kernel is O(K^{-N_0}) in every prescribed joint source/target C^{m_0} norm. The free and mirror kernels have the same rapidly decreasing late-time error by their explicit free sine kernels and the same integration-by-parts argument. This justifies the exact Green, rather than merely time-truncated, mirror term in paragraph 7.

9. Differentiated finite-time and late-time constructions.

Uniform bounds alone do not imply parameter differentiability. We supply both the coordinate construction and the variation argument. For the high-domain argument replace the affine material labeling by an auxiliary map of the very same physical screen. On disjoint physical vertex balls of radius delta_0 R use translation by that vertex's displacement. At a node both boundary copies receive the same physical translation. Along the middle of side j the endpoint displacement and node displacement have the same normal component tau_j n_j. Interpolate only their tangential displacement using a smooth function of arclength/R. In a normal neighborhood of that side make this tangential interpolation independent of the normal coordinate and keep the normal displacement constant. The map in these coordinates is (s,n)->(s+f(s),n+tau_j). It extends smoothly across the doubled seam. Make the gluing cutoffs constant near the seam and even in its normal coordinate; join to the vertex translations and to the identity away from the tree. The vertex balls and side strips have disjoint overlaps except in the prescribed translation zones. A partition with these properties exists by first choosing smaller vertex balls and then strips of width less than their separation. All spatial derivatives of the displacement satisfy the corresponding R-scale bounds, so the resulting map is a diffeomorphism for large R. It carries exactly the same entire screen, is the identity centrally and near infinity, and uses no off-screen physical control.

After scaling about Z_0 and unitary density pullback, the resulting nonnegative operator P_tau acts on a fixed L^2 space. It equals a fixed exact cone operator on fixed cone balls. Its variation P'_j is a differential operator of order at most two, with smooth compactly supported coefficients outside those balls, and every fixed coefficient seminorm is O(R^{-1}). The power-domain spaces for each fixed order have common underlying sets and uniformly equivalent norms: near cones the operators are identical; away from cones this follows by ordinary elliptic regularity and a partition constant near cones. Induction in even integer powers, followed by duality and interpolation, proves the assertion. It also gives P'_j:D_s->D_{s-2} with norm O(R^{-1}) for every fixed index needed.

On the fixed wave energy spaces let mathcal U_tau(t) be the full first-order wave group. Its generator variation mathcal B_j is compactly supported away from cones and loses at most two orders in this scale, with norm O(R^{-1}). Difference quotients in the energy equation and Duhamel's formula give

 partial_j mathcal U_tau(t)=integral_0^t mathcal U_tau(t-s) mathcal B_j mathcal U_tau(s) ds.

For a direct justification, initially use compact smooth data in a high common domain. The difference quotient solves the inhomogeneous first-order equation with the coefficient difference quotient as source. Finite-time energy estimates and convergence of those coefficients give convergence to the displayed integral in a lower domain. Density then extends this identity to any of the finite domain mappings used below with its specified loss. Thus it is a derivative identity, not an inference from family boundedness.

Insert a compact cutoff equal to one on supp mathcal B_j on each side of that operator, and use larger compact source/target cutoffs. If t exceeds twice the smoothing time for a chosen gain, then either s or t-s exceeds that smoothing time. In the first case apply uniform BW smoothing to the right localized factor and propagate the smoothed data through the insertion and the left finite-time group. In the second case apply it to the left localized factor, with the right group and insertion bounded in the lower energy order. Reserve two extra orders for the insertion and as many more as the prescribed time derivatives require. This proves arbitrary preselected smoothing for the first parameter variation on the finite late-time intervals used by zeta. Endpoint terms when differentiating in t are finite compositions with the generator and consume only the reserved orders. All constants are uniform, and the variation retains its O(R^{-1}) coefficient factor.

Use this differentiated smoothing when forming partial_j F and partial_j V in paragraph 8. The exterior Euclidean operators and cutoffs can be fixed in the auxiliary charts, since the physical map is the identity there. The same finite-time estimates and the same analytic free-tail formula then give, for any prescribed N,J,

 ||partial_j E(K)||_{D_{-J,c}->D_{J,c}}<=C_{N,J}R^{-1}K^{-N}, j=1,2,

after choosing a sufficiently large smoothing time. Weakening the displayed bound by dropping R^{-1} would also suffice. Exact inverse variation in these charts is partial_j R=-R P'_j R, interpreted with nested compact cutoffs on supp P'_j. Both inverse factors are retained. We now specify all indices for differentiating the exact remainder -R E. Use the same even J>m_0+2 as in paragraph 8 and choose the smoothing reserve for both E and E'_j with domain parameter J+2. Their restrictions map D_{-J,c} to D_{J+2,c}, with norms respectively C_N K^{-N} and C_N R^{-1}K^{-N}. The two derivative terms have the following mappings:

 D_{-J,c} --E--> D_{J+2,c} --R--> D_{J+2,loc}
       --P'_j--> D_{J,c} --R--> D_{J,loc},
 D_{-J,c} --E'_j--> D_{J,c} --R--> D_{J,loc}.

The first line is R P'_j R E. Before P'_j insert a compact cutoff equal to one on its support; multiplying by that cutoff is bounded on D_{J+2}. P'_j has the proved two-order loss and O(R^{-1}) coefficient norm, and its output is compactly supported. Thus both uses of R are exactly the admissible same-order bounds (R_{J+2}) and (R_J). The second line is R E'_j and uses (R_J). Their norms are bounded by

 C R^{-1}K^{M_{J+2}+M_J-N} and C R^{-1}K^{M_J-N}, respectively.

Together with the undifferentiated norm C K^{M_J-N}, these prove arbitrary prescribed remainder decay by taking N>N_0+M_{J+2}+M_J+1 before choosing the smoothing time. Only these smoothing compositions are applied to central delta derivatives. The local Sobolev argument of paragraph 8 then gives every required mixed source/target derivative of the remainder and its first control derivative. No full resolvent is applied as an arbitrary-order smoothing operator. Returning to the affine labeling of paragraph 4 only relabels the physical screen; both maps are the identity centrally, so the computed observed derivative is identical. The physical energy cost remains the O(R) estimate already proved there.

For the finite-time part, every constituent cone model is fixed in these charts. The unfolded leg maps, cutoffs, phases and the nondegenerate stationary-phase operations are smooth in the scaled vertex and length parameters. Differentiating their finite composition gives the first parameter derivative with all symbol seminorms controlled. The smooth residuals have the same property by the Duhamel identity, with an arbitrary finite regularity reserve. A physical control moves a scaled vertex and a scaled length by O(R^{-1}); hence partial_j ell_gamma=O(R^{-1}) and partial_j b_gamma=O(R^{-1}) in each fixed symbol seminorm. A physical source or target derivative is R^{-1} times a scaled coordinate derivative. Consequently differentiating exp(iK ell_gamma) in any one physical variable produces a factor at most C K/R=Ck. For any fixed finite source/target orders and at most one physical control derivative, the finite diffractive contribution is still O(K^{-1})=O(R^{-1}). The arbitrary-order late remainder is smaller after its orders have been selected. No two-control mixed derivative has been used.

10. Physical kernel, complete analytic norms and full outgoing input.

Under x=Z_0+R xi and z=Z_0+R zeta, a two-dimensional scalar Green kernel has dilation factor one: the operator and its delta source both acquire R^{-2}. This differs from the R^2 factor for the unitarily scaled L^2 resolvent operator. The scalar density normalization of the FW formulas converts trivially on the central Euclidean charts; the auxiliary map and its density Jacobian are the identity there. Paragraphs 5–9 therefore give exactly

 G^s_{R,tau}(x,z)=-Phi_k(x,z_1(tau,z))+E_R(tau,x,z),

with the derivative bounds in (i). The reflected source formula is the actual reflection in the moving line 1. In particular its physical control velocity is partial_{tau_1} z_1=2n_1 and partial_{tau_2}z_1=0. The formula holds on the diagonal because the free singularity was canceled at the wave-kernel level before estimating it. Enlarging the fixed physical ball before choosing R covers every B and every finite derivative order in the statement.

The scattered kernel satisfies Helmholtz in both central variables. In the first variable this is its defining equation after removal of the source. Reciprocity in the second variable follows either by the symmetric Friedrichs resolvent and continuation from Im K>0, or by the bilinear Green identity with both outgoing fields. The bilinear identity has no complex conjugation. It yields G^s(x,z)=G^s(z,x). Reflection is a rigid Euclidean map in z, so the image term also satisfies Helmholtz in both variables. The error and all the indicated control derivatives consequently satisfy Helmholtz centrally. This is the structure used for the following analytic-norm estimate.

For any regular Helmholtz solution g on a real disk larger than B_b, Fourier orthogonality gives its complete regular expansion g=sum_{n in Z}c_n psi_n. No singular Bessel solution is permitted at the origin. Write h=|n|. Uniformly on 0<=r<=b, the normalized Bessel series has

 (2/k)^h h! J_h(kr)=r^h(1+O((h+1)^{-1})).

This follows directly from its power series: the sum of the absolute values of the nonconstant normalized terms is at most exp(k^2 b^2/[4(h+1)])-1. Hence for all sufficiently large h its magnitude is at least r^h/2. Integrating its squared modulus in r dr and using angular orthogonality gives

 |c_n|<=C sqrt(h+1)b^{-h-1}||g||_{L^2(B_b)}.

For the finitely many remaining h, the corresponding radial integrals are positive since J_h is not identically zero. Their constants can be absorbed into C. No division by a possibly zero J_h(kb) is made.

For complex z=(z_x,z_y), the holomorphic formula is

 psi_n(z)=(z_x+epsilon_n i z_y)^h
  sum_{l>=0} [(-k^2(z_x^2+z_y^2)/4)^l h!/(l!(h+l)!)],

where epsilon_n=1 for n>=0 and -1 for n<0. Thus on |z|<=K_0,

 |psi_n(z)|<=C_k,K_0 (sqrt(2)K_0)^h.

Both sums of |c_n|(2L)^h and of |c_n|sup|psi_n| converge and are bounded by C||g||_{L^2(B_b)}, because b exceeds 2L and sqrt(2)K_0. Uniform convergence on a slightly larger complex ball also gives the required holomorphic extension. The two coefficients for n and -n remain independent. Applying this estimate to the kernel, its finitely many source derivatives and each first control derivative gives the required Y bounds. The image distance from fixed central source/target points is 2eta R+O(1), so Hankel asymptotics and their fixed finite derivatives give O(R^{-1/2}) bounds on the real balls. The image therefore has Y norm O(R^{-1/2}), while the error has Y norm O(R^{-1}).

For w in W_a the exact exterior circle representation, with nu_z pointing radially out of the disk, is

 w(y)=integral_{S_a}[partial_{nu_z}Phi_k(y,z) w(z)
                       -Phi_k(y,z)partial_nu w(z)] ds_z,

for |y|>a. It follows by Green's identity in an annulus and the outgoing cancellation at infinity, first for smooth outgoing traces and then by trace-space continuity. All y near the screen lie outside this circle. Apply the bounded finite-R screen scattering operator to this representation, or equivalently solve the represented Dirichlet trace using uniqueness. This gives

 s_{R,tau}[w](x)=integral_{S_a}[partial_{nu_z}G^s_{R,tau}(x,z) w(z)
                         -G^s_{R,tau}(x,z)partial_nu w(z)] ds_z.

The integrals are the H^{-1/2},H^{1/2} dual pairings on the fixed circle. The source-circle kernels and their first control derivatives have uniformly bounded C^2 dependence on the circle parameter with values in Y, of size CR^{-1/2}, by (i) and the analytic lift. This controls both pairings in Y. For an explicit vector-valued justification, their Fourier coefficients in the circle parameter have Y norm bounded by C R^{-1/2}(1+|n|)^{-2}. Cauchy–Schwarz against the H^{1/2} or H^{-1/2} trace weights gives an absolutely convergent Y-valued series bounded by C R^{-1/2}M(w). The same argument applies to both physical first derivatives, uniformly on Q_R. This proves the upper bound in (ii) for the whole W_a unit ball, not merely pointwise convergence for fixed sources. The source kernels with z on S_a are representation kernels and are not asserted individually to be elements of W_a.

For the lower bound use w_0(y)=Phi_k(y,0)/M(Phi_k(.,0)). Its source is strictly inside the circle, so it belongs to W_a and has norm one. At x=z=0 the reflected distance is 2|eta R-tau_1|=2eta R+O(1), uniformly in the bounded box. The outgoing Hankel expansion gives

 |Phi_k(0,z_1(tau,0))|=(16pi k eta R)^{-1/2}(1+O(R^{-1})).

By (i) the actual scattered value differs from its negative by O(R^{-1}). For R large its modulus is at least a fixed positive multiple of R^{-1/2}, uniformly in tau. Evaluation at the origin is bounded by the Y norm, and the fixed denominator M(Phi_k(.,0)) is finite and nonzero. This proves the positive lower bound in (ii).

Finally, Re m>0 because the phase of exp(-i*pi/4+i eta^2 u^2/2) lies strictly between -pi/2 and pi/2 on [-1/4,1/4]. The choices of tau_j^0 and Q_R in the statement are therefore well defined and stay in a fixed closed subrectangle of U. All constants and derivative choices were made before R tends to infinity, so they apply to these possibly R-dependent boxes without differentiating their centers. The proof controls the complete actual outgoing return and its full inverse; it does not apply this return bound to a plane wave or a regular entire control field with an incoming part. The distinct illumination and physical connected-obstacle obligations in the statement are not used as hypotheses or conclusions. This completes the whole screen theorem.

## intuition
The intrinsic four-cone double has uniform geometric escape. Central paths have exactly one non-diffractive return, a long-side reflection, and every cone interaction on a central return is strictly diffractive. Uniform weak smoothing, the exact free-tail correction and complete inverse control all late paths; physical first derivatives cost K/R=k. The complete outgoing circle representation and regular Bessel expansion transfer the kernel estimate to the full analytic return norm.

 succeeded in 0ms:
# CURRENT — 2026-10-21 已授权的2维连续攻坚

main执行补记2026-10-22 00:34UTC（非新增人类原话）：完整564行C3和1149行U1返回已读，自然结束后C3交max单个assign/cmp/start短边过渡证明，U1交sub1整体独立审读。当前C=max4/max2/max；U=sub1/max3/sub7，4工人＋2助手，唯一gate仍C2max2。max不再按旧U1归属计数；具体08:34回执。新接口仍AUTHOR/ADVICE，历史/28事实/固定目标/各半/总6不变。

main执行补记2026-10-22 00:28UTC（非新增人类原话）：完整924行max2报告、native483bc1 statement/proof/verdict/release和实际payload已读/核对，旧U3自然结束；完整148行C2独立审读/自然结束后接续。当前C=max4/max2/sub6，U=max/max3/sub7，4工人＋2助手。max2现在是C2整体plane/thickness唯一gate，不沿用旧U3侧别；sub7于08:25:07接续U3精确glancing源接口。全部28事实刷新；历史高可信基线、原题、各半/总6/单gate不变。完整任务、实际进程和研究边界见HALF08:28/ROUTES顶部。

## 当前最高优先策略覆盖：原题反例C／唯一性U各半（2026-10-22香港时间）

main执行补记00:17UTC（非新增人类原话）：完整新126/236/348/508行返回已读，当前C=max4/sub5/sub6；U=max/max3/max2，4工人＋2助手。max和max3现在分别是U1/U2，不沿用旧C侧home标签；实际native启动、round/PID和自然交接见HALF08:17。max2唯一gate实际在途，其余无提交权。C2的新501行整体稿以已接受7408为唯一前驱，交独立完整审读；新U1线性解析邻域与U2实际源零度均是各自原唯一性路线的较小探针，不算原题C。各半/总6/历史复用/固定目标不变。

main执行补记2026-10-22 00:03UTC（非新增人类原话）：当前实际C=max4/max3/sub6，U=sub2/sub7/max2，3工人＋3原生助手，旧自然结束名单不沿用。C3完整返回已接受7408e92180c4a7e1，完整报告/payload/verdict核对后max释放gate并停止；max2最新755行报告及362行独立审读完整读取，08:01:26香港时间单个assign/cmp/start整体一阶变分障碍nativegate。其余任务为C1短面板实际照射、C2倾斜树整体照射、C3多面板全返回、U1固定扰动完整匹配、U2真实法向源绕数。每项历史已付/新缺口/兄弟边界写在TASK，具体进程见HALF回执。当前原题、3C3U、总6研究、单gate不变；出射W_a不可冒充plane/regular incoming，局部U障碍不算原题C。

main执行补记23:31UTC（不是新的人类原话）：当前实际C=sub5/max3/max，U=sub2/sub7/max2，3工人＋3原生助手。自然结束的200/391/331/308行助手报告已完整读取；max2最新830行报告门禁后07:26:47香港时间单个assign/cmp/start。所有新任务含历史已付／新缺口／兄弟边界。C1真实M控制几何、C2实际原plane交叉波、C3完整返回gate，与U1角点坐标、U2精确单原子全源、U3完整一阶匹配分工见HALF回执和ROUTES顶部；旧home侧别和旧在途名单不沿用。唯一gate是C3/max，native64已接受不重证。原题与各半策略不变，未经gate的建议不升级事实。

用户明确原话：“三维和二维都分配一半力量开始找原题反例。”完整本轮命令已逐字追加INSTRUCTIONS.md。已读 materials/half-original-counterexamples-20261022/USER_REQUEST.txt、POLICY.json、HANDOFF.txt，及ops新增PROBLEM/OPERATOR顶部覆盖。

- 现有6研究份额按 **3原题反例构造C＋3唯一性U** 实际安排；每侧工人/原生助手组合由main决定，C侧至少一名实际承担构造证明的工人。main1和至多1在途verifier另计，总模型上限8，不扩容。
- 本条明确取代下文及旧TASK/历史中的 **UNIQUENESS_ONLY、只证明、禁止原题物理反例构造的human-closed**，不再请求开启许可。其他无关限制保留。旧禁令仅作历史，不再控制新的构造任务。
- 原题全部数学条件不变：二维、预先固定k/d、同一系数严格为1的平面波；两个不同非空有界连通障碍，各有完整一侧嵌入C∞连通边界与连通完整外域，所有观测方向的完整复远场严格相等。此类完整反例也是原命题的解决出口。不得把有限模态、数值近根、辅助压力/引理反例或分离材料版本当作完成。
- 立即滚动调整，保护有价值在途完整工作至自然边界，逐个native assign/回读TASK/start；助手只用pharos sub，不整批恢复。HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md持续记录每席实际侧别、任务、进程/round、待交接交付物和实际3C+3U达成时间。
- 20:37/20:43UTC后续核对：首个真实空闲份额即先启动C证明工人，不等三个助手/任务一齐完成；以本地原生状态及完整返回为准。实际max C1于20:39:05、sub2 C2于20:40:02、sub4 C3于20:42:51启动；sub5已结束不算在途U，20:47:08实际3C+3U已落实，max3旧W完整接受后自然结束，不以W替代原题C；详见根HALF回执。
- 完整且有原审查的Rethlas成果仍为高可信基线，尤其C093—C095一般局部解析输入逆、同一原平面有限真实远材料照射、联合反馈/度数闭合；二维需重建公式/辐射/拓扑，真正新缺口是原题连通条件与完整实际闭合。原二维R001–R017特殊类排除保留为构造范围检查，不能因此预判一般目标必真。
- main执行补记22:24UTC（非新增人类原话）：当前C=max/max3两证明工人与sub6原生助手，U=sub2/sub5两原生助手与max2证明工人。max4完整SECTION已接受1a8e9272aeee0a0b、报告/release读后自然结束；其释放C3份额交sub6研究新共同零切口/完整连通端口机制。sub5自然结束计数审读后转入新接受SECTION的完整曲面反检验，仍属U而非原题C。单gate已交回main，不增加第7研究角色。首次3C+3U时间不变；当前任务、round/进程和完整报告门禁见HALF回执顶部，旧在途名单仅作历史，不跨自然结束沿用。
- 继续同一持续Goal、既有模型和桌面账号、单在途验证；无外部发布/消息、接管其他项目/Rethlas/C158或新项目/automation授权。此项目main只执行本二维项目，另一项目由其原生main执行。
- main执行补记22:49UTC（非新增人类原话）：实际C=max/max3/sub6，U=max4/sub2/max2。sub6完整切口报告后转入新的C2实际返回整体审读；sub5完整改动输入曲面报告后自然结束，其U2席位由max4于22:48:21接续完整命题证明及唯一nativegate。max4当前是U2，不再按旧C3归属计数。改动输入例绝不算原题C；25项接受事实/历史正面机制保留。自然结束和新启动以HALF回执顶部为准。
- main执行补记23:03UTC（非新增人类原话）：max26/max2_25已自然结束，完整290/830行报告读后，23:02:10释放份额分别交C1sub5全局原出射场基点架构与U3sub1精确Moutard匹配接口。当前C=sub5/max3/sub6，U=sub2/max4/sub1，共6研究，max3为实际C证明工人；组合2工人＋4助手，未增加预算。U1于22:57:08转审新实际Hessian；max4独占单gate。任务始终按问题侧别计数，不沿用home旧标签。

用户本次已明确要求配置并启动；原话逐字登记在INSTRUCTIONS.md及materials/launch-20261021/USER_AUTHORIZATION.md。本项目的数学目标为固定PROBLEM.md。

2026-10-21 main-session 明确指令已登记：读取 AGENTS.md 并开始执行；当前持续研究授权生效。

## 当前并行预算：用户明确扩容（2026-10-21 12:02UTC）

用户原话与完整执行指令已追加INSTRUCTIONS.md；本项目入口materials/parallel-expansion-20261021/USER_REQUEST.md、POLICY.json、START_HERE.md已读。此条**显式取代**此前先两名研究角色、最多四个模型角色以及历史补充中的不扩并行限制。

- 本项目目标且最多同时6名研究角色，证明工人和原生pharos sub助手合计；参考3工人＋3助手，main按独立问题调整。加main1名、在途verifier至多1名，总模型角色上限8。数字为运维实施预算，不冒充用户逐字指定。
- 在当前自然控制点立即实际启动多条非重复任务，不等下一心跳；保留有价值在途工作。工人逐个完整TASK后assign/start，助手只用原生pharos sub，不能批量恢复旧任务。已在途角色计入6名。
- 每个新增任务标出具体历史来源、已付结论、正面机制、已失败路径、新缺口和兄弟任务边界；历史完整原审查仍为高可信基线，无默认整库重证。只对实际新证明依赖作必要gate。
- 同一Goal/PROBLEM/模型/账号、单在途验证与共享计算限额不变；原human-closed物理构造限制现已由顶部3C+3U明确命令取代。main实际安排并写PARALLEL_EXPANSION_ACK_20261021.md。只有真实限流/资源/后端故障才据证据调整，不能沿用旧上限永久退回2名。

## 最新补充：高可信历史基线与正面机制复用（2026-10-21 11:18UTC）

用户强调Rethlas历史成果的投入、重要性和可信度，并指出有限分离障碍反例正是受历史成果启发的突破。原话及本次完整指令已逐字追加INSTRUCTIONS.md。入口：materials/history-preservation-20261021/README.zh-CN.md与USER_CONTEXT.md。

- 对完整且有原审查的旧成果，以原陈述和已知勘误作为**高可信研究基线**。未在本项目登记不等于数学不成立；不默认整库重证。新承重前提按实际调用做必要的本项目gate，仅有具体疑点才定向复查，并说明疑点及影响范围。
- 49项输入的固定提交/Git blob/SHA256核对与18个缺失建议路径修复，以及12份C093/C095原始证明/审查/绑定/修订材料，都是保全来源；不伪称本次重证，也不因此忽略原审查的价值。
- 优先提炼C093—C095的一般局部解析输入双壁逆、同一原单位平面波下有限共同远环面实现局部照射、联合自洽/度数闭合等正面机制。记录当前二维M/W/P及完整比较域路线如何使用、受其启发，或暂不能使用的具体原因与再访条件。不可只写“不直接证明连通边界版本”。
- 既有三维有限分离反例是新普适断言的反检验基准：必须指出连通性/完整边界在哪一步使用，保留共同远材料的完整源。二维只迁移方法并逐项检查维数，不能导入三维反例作为二维事实；二维R001—R017的已完成成果继续保留。
- 写HISTORY_REUSE_ACK_20261021.md，列已读入口、正面机制、纳入记录和还需定向读的原件。此项已完成完整原件阅读与机制接续。不打断在途验证、不新建Goal仍有效；原不增加角色限制已由12:02UTC新指令取代，原不重开物理反例构造已由顶部3C+3U明确命令取代。

## 当前入口与连续性

1. 先读materials/launch-20261021/START_HERE.md及materials/rethlas-history-20261021/START_HERE.md。恢复承重数学而非旧排队/时钟。这是独立二维项目，原生事实图在本次启动时为空、现已产生事实，当前状态以fact graph与ROUTES为准；Rethlas二维R001—R017数学历史始终保留。先从R017精确断点接续，不把三维名称当二维分类。核对Jordan拓扑、全比较域隐藏流体和远场常数。legacy-3d-facts-source仅是可审的三维来源，不是二维接受。
2. 本次是本项目的连续研究授权，没有新设固定研究截止时刻或固定修复次数。旧GUIDANCE已完整保存在HISTORY_BEFORE_20261021.md；旧LIVE_STAGE/stages/OPERATOR中的阶段期限、actor数、旧Goal操作、上传/watchdog指令及旧“停止/只准备”均只是历史，不支配当前启动。
3. 按原生main合同维护本会话的持续Goal、即时恢复控制、30分钟控制与4小时策略审计；不把审计间隔当停止门槛。真实额度/后端故障须保存断点并如实报告，不切换账户、付费API或重置旧记录。

## 历史使用与适用范围

4. 材料是来源，不是原生接受。逐项记录精确陈述、维数、几何/数据/频率、前件、原证明和真实审查范围、证据等级、第一未证箭头。已固定174个分支；默认main不是全部历史。
5. 新的可用前提须走合法本项目fact_submit。三维原项目未变的既有事实按其准确范围复用，无须形式性重复送审；二维不得继承三维fact_id。ops未手改任何事实图或全局/工人私有记忆。
6. R017仅有限子类排除与限定重建，不是完整N2[2]/N2/X2/原题。新增作者附录不继承原检查者自己的PASS；浮点下降不是近根认证。C157仅指定盒的条件数值证书；C158仍在别处运行，不能当完成或重复派同一A158工作。
7. 二维新旧远场归一化有固定非零因子，所有范数/能量/Green常数先核对；三维保留FF4。泛型、小尺寸、局部、特殊对称/位似族、有限频带/模态均按实际范围报告，不升级为一般唯一性。

## 研究方向（采用用户已批准方案的运维摘要，非伪造用户原话）

8. 当前以原题反例构造C和唯一性证明U各半持续研究，原UNIQUENESS_ONLY及禁止原题物理构造的human-closed由20:30本轮明确指令取代。旧二维TERMINAL_DUAL_TRACK或C001历史不能自动充当本次原题完成；固定数学类别和完整数据仍须逐项满足。允许反检验候选引理并保留错误/开放桥梁，不能预判主命题必真或必假。
9. main持续做全局数学综合。每条路线有原物理入口、完整承重命题、历史失败机制和通向最终结论的出口；主代理决定具体数学分工。新颖性看是否消去实际缺口，不看文件/事实数量。
10. 当前并行采用上述12:02扩容：目标/上限6研究角色、总模型上限8、每项目最多1在途验证。原2研究/4模型配置已被明确取代。工人与原生pharos sub的组合由main依据承重问题决定；逐个更新任务后启动，禁止整批恢复旧任务、过期deadline或旧roundcap。未用容量须写具体原因，不能因为旧限制而空置。
11. 保持现有gpt-6-astra与桌面当前账户，main为原生ultra，工人按其原角色，验证器沿用现有配置。所有数学计算走pharos compute及共享资源上限。除Pharos原生持续Goal与服务维护外，不创建外部automation/定时任务。
12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。

## Papers the expert named

未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。

## Do not cite / superseded

- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
- 旧human-closed中禁止原题物理反例构造的部分已由本轮3C+3U命令取代；与此无关的限制保留。原历史证据、失败及旧命令原话不删除。
- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。

### 文献版本审计补记（main检索记录，非新增用户原话）

- 13:22UTC历史覆盖补记（main接续记录，非新增指令）：literature/notes/planar_positive_history_coverage.md以固定平面树a3331d9111f12cbdccee1ec8171929016b26866d逐项绑定R001–R017原成果/审查。除原L1–L12，还须保留R008有限基底规范对数界、R010五阶角点条件、R011完整计数/严格谱界、R012成功的单色全核点极及R014实际重放的固定线性余核证书等正面内容；失败的最终路线不抹去其中成功机制。来源覆盖报告是索引和范围接续，不是新native事实或全库重审。

- Alessandrini–Rondi math/0307004v2 的原 Proposition3.2 排序证明不完整；使用该命题及下游时须配读 math/0601406v1 勘误。原多面体定理不升级为光滑结论。原文及勘误保存在literature/papers/，范围见literature/notes/math-0601406.md。
- Honda–Nakamura–Sini2008预印本只作背景，精确假设和定理号用2013正式版本，尤其“处处非解析”。两版本都保留。
- Griesmaier–Harrach1802.06264采用v2及所附勘误；旧Thm5.3的局域化调用不可使用，详见literature/notes/operator_methods_single_column.md。此文为穿透介质方法类比，不是声软单列定理。

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/check-referenced-statements/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
/bin/bash -lc "sed -n '1,165p' ../fact_graph/facts/7408e92180c4a7e1.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
---
fact_id: 7408e92180c4a7e1
problem_id: sff2d-connected
author: max
predecessors: []
glossary_introduces: {}
external_refs: [{"key": "BW13", "authors": ["Dean Baskin", "Jared Wunsch"], "title": "Resolvent estimates and local decay of waves on conic manifolds", "arxiv": "1209.4883v2", "year": 2013, "cited_for": "Theorems 1–2; Propositions 4–6; Lemmas 3–6; Sections 3–6 and Appendix A. Uniform compact-family adaptation, higher-domain free-tail correction and first-parameter Duhamel extension are proved in the submitted proof. Exact current v2 primary text read; Matlas searches returned unrelated hits."}, {"key": "FW16", "authors": ["G. Austin Ford", "Jared Wunsch"], "title": "The diffractive wave trace on manifolds with conic singularities", "arxiv": "1411.6913v3", "year": 2016, "cited_for": "Proposition 2.1, Corollary 2.3, Theorem 3.5, Section 4, Lemma 6.1 and Sections 5–6. Full strictly diffractive point-kernel S^0 symbols and their finite composition; no wave-trace order used. Exact v3 read; the point-symbol order is checked from Lemma 6.1 and Section 6 rather than the inconsistent printed class exponent before (4.9)."}]
---

## statement
Fix k>0 and q>=16. Fix an oriented orthonormal coordinate system in R^2; all coordinates below are in this system. Define

 c=(1/2)sqrt(1-1/(2q)), eta=sqrt(1-c^2), alpha=arccos(c),
 theta=2alpha, rho=2c^2-1, sigma=2c eta,
 t_1=(c,eta), t_2=(c,-eta), n_1=(-eta,c), n_2=(-eta,-c),
 omega_1=(rho,sigma), omega_2=(rho,-sigma), beta=2k eta.

The following choices specify the control boxes, but the kernel conclusion below is uniform on every fixed bounded control rectangle. Set

 m=eta exp(-i*pi/4)/sqrt(2pi) integral_{-1/4}^{1/4} exp(i eta^2 u^2/2) du,
 m_tilde=(1+m)/2, R_1=R, R_2=qR,
 a_j(tau_j)=-m_tilde exp(i[2k eta^2 R_j-beta tau_j]).

Here R>0 is the scale parameter. The real part of m is positive, so m_tilde is nonzero. Choose the unique tau_1^0,tau_2^0 in [-pi/beta,pi/beta) such that a_1(tau_1^0)=|m_tilde| and a_2(tau_2^0)=i|m_tilde|. Define

 Q_R={tau in R^2: |tau_j-tau_j^0|<=pi/(12beta), j=1,2}.

Fix any T_*>2pi/beta+1, and put U=(-T_*,T_*)^2. For tau=(tau_1,tau_2) in U define

 ell_j=(1/4)sqrt(R_j/k),
 y_j=-R_j omega_j+tau_j n_j, E_j=y_j-ell_j t_j,
 Z=((q+1)R/2-(tau_1+tau_2)/(2eta),
       eta(q-1)R/(2c)+(tau_1-tau_2)/(2c)),
 s_1=(q-1/(2q))R/(2c)+(-rho tau_1-tau_2)/(2c eta),
 s_2=R/(4c)+(-tau_1-rho tau_2)/(2c eta), A_j=s_j+ell_j,
 T_{R,tau}=(Z-[0,A_1]t_1) union (Z-[0,A_2]t_2),
 Omega_{R,tau}=R^2\T_{R,tau}.

For sufficiently large R, both A_j are positive and E_j=Z-A_jt_j. T_{R,tau} is the entire finite bent screen, with both faces, both tips and the node. Let P_{R,tau} be the nonnegative Dirichlet Friedrichs Laplacian on Omega_{R,tau}: its form domain is the closure of C_c^infinity(Omega_{R,tau}) in H^1, and its quadratic form is integral |grad v|^2. A zero-trace locally finite-energy Dirichlet solution belongs to this form domain after compact localization. An inhomogeneous trace is interpreted by subtracting a local H^1 lift of that trace before imposing the same condition. In particular the two faces are not assigned independent unconstrained node traces.

Let Phi_k(x,z)=(i/4)H_0^(1)(k|x-z|). If f solves (Delta+k^2)f=0 near the screen, let s_{R,tau}[f] be the locally finite-energy outgoing solution in Omega_{R,tau} with complete trace -f on the screen. Outgoing means the two-dimensional Sommerfeld condition at infinity. For central source points z define

 G^s_{R,tau}(x,z)=s_{R,tau}[Phi_k(.,z)](x),
 z_1(tau,z)=z-2[n_1.(z-Z)]n_1.

Here G^s is the scattered kernel, with the free diagonal singularity already subtracted.

Fix L>0, K_0=8L+1/k, b>4K_0+4/k, and a>b+1/k. Write S_a={x:|x|=a} and B_B={x:|x|<B}. For n in Z, with h=|n|, let

 psi_n(r,v)=(2/k)^h h! J_h(kr) exp(i n v).

Its holomorphic extension to C^2 is understood by its power series. For t>0 let X_t be the real Banach space of series g=sum_{n in Z} c_n psi_n with independent complex coefficients c_n and norm sum |c_n|t^{|n|}. Let Y be the completion of the regular Helmholtz solutions holomorphic on a neighborhood of {|z|<=K_0} in C^2 under the finite norm

 ||g||_Y=sum_{n in Z}|c_n|(2L)^{|n|}+sup_{z in C^2, |z|<=K_0}|g(z)|

The actual outputs asserted below belong to the uncompleted space as well. W_a is the space of outgoing Helmholtz solutions outside the closed disk of radius a having compatible Cauchy traces in H^{1/2}(S_a) times H^{-1/2}(S_a), with norm

 M(w)=||w|_{S_a}||_{H^{1/2}}+k^{-1}||partial_r w|_{S_a}||_{H^{-1/2}}.

Compatibility means both entries are the traces of the same outgoing solution; arbitrary independent boundary pairs are not allowed. For a Y-valued map h on Q_R set

 ||h||_{C^1(Q_R;Y)}=sup_{tau in Q_R}(||h(tau)||_Y+||partial_{tau_1}h(tau)||_Y+||partial_{tau_2}h(tau)||_Y).

All derivatives in tau below are physical control derivatives at fixed central x,z; only one control differentiation is asserted.

The complete finite-screen return theorem is as follows.

(i) For every fixed B>2a and integer m_0>=0 there are C_{B,m_0},R_{B,m_0}>0, depending only on k,q,T_*,B,m_0, such that, for R>=R_{B,m_0}, tau in Q_R and x,z in B_B,

 G^s_{R,tau}(x,z)=-Phi_k(x,z_1(tau,z))+E_R(tau,x,z),
 |partial_tau^mu partial_x^v partial_z^w E_R(tau,x,z)|<=C_{B,m_0}/R
       whenever |mu|<=1 and |v|+|w|<=m_0.

The statement includes the diagonal x=z. The same assertion holds uniformly for tau in any fixed closed subrectangle of U, with constants also allowed to depend on that rectangle. Each prescribed finite derivative collection has its own constants and threshold.

(ii) The actual scattering map w -> (tau -> s_{R,tau}[w]) satisfies, for all sufficiently large R,

 c_0 R^{-1/2} <= ||s_R||_{W_a -> C^1(Q_R;Y)} <= C_0 R^{-1/2},

where c_0,C_0>0 depend only on the preceding fixed data. All positive and negative Fourier modes and the complete compatible outgoing circle data are included.

(iii) The full inverse used in (i) has the following energy bound. For any sufficiently large fixed H, take smooth nested R-scale cutoffs containing the screen and all material changes, with j-th derivatives bounded by C_j R^{-j}. If a force is supported in {|x|<=HR}, and chi_R is such a cutoff equal to one on that ball, the outgoing and incoming inverses of P_{R,tau}-k^2 satisfy

 ||chi_R u||_{L^2} <= C(R/k)||f||_{L^2},
 ||chi_R u||_{H_k^1} <= CR||f||_{H_k^{-1}},

uniformly on closed bounded control rectangles. Here ||v||_{H_k^1}^2=||grad v||_2^2+k^2||v||_2^2 on the Dirichlet energy space, and H_k^{-1} is its dual; an equivalent norm for compact weak forces f=f_0+div F is the infimum of ||f_0||_2/k+||F||_2. The cutoffs may be enlarged by any fixed factor, changing C.

To specify material derivatives in this assertion, let Z_0=Z(0), let B_tau t_j=(A_j(tau)/A_j(0))t_j, and let

 F_tau(x)=Z(tau)+B_tau(x-Z_0),
 Psi_tau(x)=x+chi_{tree,R}(x)(F_tau(x)-x),

where chi_{tree,R}=1 near the whole reference tree, vanishes on a fixed central observation ball and outside an R-scale neighborhood, and has derivatives O(R^{-j}). For large R this is a diffeomorphism carrying the reference screen to T_{R,tau}. Pull solutions and complete weak forces back by Psi_tau to the reference Dirichlet energy space, and denote them by v_tau and mathcal F_tau. For every C^1 family of such supported forces,

 ||chi_R v||_{C^1(Q_R;H_k^1)} <= CR||mathcal F||_{C^1(Q_R;H_k^{-1})}.

The physical k is fixed throughout, the scaled frequency is K=kR, and q is fixed before R tends to infinity. No uniformity as q grows, as k tends to zero, or over all derivative orders at once is asserted. This is a theorem about zero-thickness screens. It asserts no original-plane illumination estimate, positive-thickness transfer, finite regular-control feedback estimate, or pair of smooth physical obstacles with equal far field. Regular entire Helmholtz controls and the plane wave have incoming parts and are not included in W_a merely because they solve Helmholtz near the screen.

## proof
There are no fact-graph predecessors in this proof. The two external sources used are specified here with their exact versions; the family and parameter extensions needed below are proved within this proof.

BW: Dean Baskin and Jared Wunsch, Resolvent estimates and local decay of waves on conic manifolds, arXiv:1209.4883v2 (2012; J. Differential Geometry 95 (2013), 183–214), Theorems 1–2, Propositions 4–6, Lemmas 3–6 and Sections 3–6. Theorem 1 says that for a nonnegative Friedrichs conic Laplacian, Euclidean outside a compact set, satisfying Assumptions 1–3, every compactly cut off resolvent continues from Im lambda>0 to Im lambda> -delta log Re lambda, Re lambda>delta^{-1}, and is bounded L^2 to L^2 by C|lambda|^{-1} exp(T|Im lambda|). Assumption 1 is uniform escape of every locally geometric geodesic, including geometric continuations through cones; Assumption 2 excludes three-cone geometric chains; Assumption 3 is transversality of cone flowouts along cone-to-cone geodesics up to the escape time. A continuation is geometric precisely when its two link directions are connected by a link geodesic of length pi. Proposition 6 identifies the transversality condition with absence of a nonzero normal Jacobi field whose metric length vanishes at both cone endpoints. Theorem 2 says that for each smoothing gain s, a sufficiently large time T_s has chi U(t) chi: E_r -> E_{r+s} for all r and t>T_s; E_r=D_r direct-sum D_{r-1}, where D_r is the Friedrichs power scale. Section 5 proves that the wave argument holds with two Euclidean ends, and that the odd subspace of a double gives the Dirichlet problem. Section 6 proves the resolvent assertion from that smoothing property using the free wave correction on each end. Only the real positive-frequency bound is needed here.

FW: G. Austin Ford and Jared Wunsch, The diffractive wave trace on manifolds with conic singularities, arXiv:1411.6913v3 (2016 revision; first posted 2014), Proposition 2.1, Corollary 2.3, Theorem 3.5, Section 4, Lemma 6.1 and the complete composition argument of Section 6. The point-kernel result used is the following specialization to dimension two. On an exact product cone with link Y, away from link geodesics of length pi, the single-diffraction half-wave kernel has the representation integral exp(i[r+r'-t]lambda)d(t,r,y,r',y',lambda) d lambda, with full symbol d in S^0. Its principal coefficient is (rr')^{-1/2}(2pi i)^{-1} chi_+(lambda) K[exp(-i pi sqrt(Delta_Y))](y,y'), when written on scalar kernels with their metric densities understood; the remainder is of strictly negative symbol order. For a conic metric the formula has the nonzero Jacobi determinant factors Theta^{-1/2} on its legs; Theorem 3.5 still gives the full S^0 class, with remainder S^{-1/2+epsilon} for every epsilon>0. Lemma 6.1 transports this result along a single diffractive path with nonconjugate initial and final legs: the phase is their total length minus t, the amplitude is S^0, and the principal coefficient has the same link kernel, the inverse square roots of the two leg lengths, the two Theta factors, the Morse factors, and the composed order-zero microlocalizer symbols. Section 6 composes finitely many such factors by nondegenerate stationary phase under nonconjugacy of consecutive cones. Starting from Lemma 6.1, each further diffraction in dimension two decreases the point-kernel symbol order by 1/2. Thus an itinerary with h>=1 diffractions has order -(h-1)/2 and, in particular, order at most zero. We use this conservative S^0 consequence with its full symbol estimates. We do not use the trace theorem or its extra stationary phase factor. In particular the single-diffraction order is taken from Theorem 3.5/Lemma 6.1 and the order calculation in Section 6, not from the inconsistent printed class exponent preceding (4.9), nor from the trace order. The needed order calculation is also spelled out in paragraph 7 below.

The source versions were checked against their current arXiv pages. Theorem search was attempted and returned unrelated hits; none of those hits is cited as either paper's theorem. The paper identifiers in this proof are their actual arXiv identifiers and in-paper labels.

1. The actual domain and its double.

The formulas for Z and s_j follow by solving y_1+s_1t_1=y_2+s_2t_2. Consequently the two arms have the asserted endpoints. Their angle is theta=2alpha in (2pi/3,pi), and their lengths are positive for all sufficiently large R uniformly for bounded tau. The broken arc is simple. Its complement is connected: the two sectors at the node can be joined by passing around either finite tip. All coordinates on the screen have first coordinate at least R/3 for large R, since its endpoints have first coordinates -rho R_j-c ell_j-eta tau_j and its node has first coordinate (q+1)R/2+O(1).

Take the intrinsic metric completion of the cut plane. There are two distinct boundary copies of Z, one for the sector of angle theta and one for the sector of angle 2pi-theta. Their intrinsic distance is positive: any joining path must pass around one of the finite tips. Their equality as physical coordinate pairs does not identify them in this completion. Doubling along both faces gives a boundaryless conic surface with two Euclidean ends and four cone points: the two tips have angle 4pi, and the node copies have angles 2theta and 4pi-2theta. The involution interchanges the two copies of the slit completion. Its odd subspace, under the isometry u -> (u,-u)/sqrt(2), has exactly the screen's Dirichlet Friedrichs form. This follows first for smooth functions vanishing near the boundary by reflection and the equality of form integrals, and then by closure in H^1. It includes the Friedrichs finite-energy condition at every tip and both node sectors. Thus the Dirichlet kernel is the difference of the double's kernels from the same and the opposite source copies; there is no extra factor of two.

Scale by R about Z_0=R Z_*, where Z_*=((q+1)/2,eta(q-1)/(2c)). The scaled tip distances A_j/R tend to

 lambda_1=(q-1/(2q))/(2c), lambda_2=1/(4c).

Choose once a sufficiently small closed rectangle of positive lengths around this pair, and a small closed neighborhood of the scaled vertex positions. The family arising for bounded tau and large R is contained there. The cone angles are fixed. The central physical balls shrink to the interior point -Z_*, which is separated from every cone and seam. We choose fixed scaled open source and target neighborhoods about that point, with closures separated from the screen. The neighborhoods and the length rectangle are decreased below whenever needed. This makes each strict inequality below uniform, without claiming it for every possible pair of positive arm lengths.

2. Geometric escape and the cone hypotheses.

Use the radial function r=|x-Z| in scaled coordinates. On a straight unit-speed leg, (r^2)''=2. At an ordinary seam crossing, its physical projection is a specular reflection in a radial side. The change of velocity is normal to that side, so (x-Z).dot x is unchanged. At a tip, the link has circumference 4pi. A link continuation by length pi projects either to straight continuation or to the limiting reflection in that supporting line. The same radial scalar product is preserved in both cases. A ray tangent to a side is covered by these equalities. At a node r=0, the one-sided derivatives of r^2 both vanish, regardless of which allowed geometric continuation is chosen. Hence along every geometric geodesic, including those only locally approximable at successive cones,

 r(t)^2=t^2+b_0t+c_0.

If r(0)<=H_0, unit speed gives |(r^2)'(0)|<=2H_0, and consequently r(t)>=t-H_0 for t>=H_0. Once outside a sufficiently large radial ball and pointing outwards the geodesic never returns. This is uniform geometric escape; it makes no assertion of escape for arbitrary diffractive paths.

We enumerate the cone-to-cone legs without an intervening cone. A leg from a node is radial, so it reaches a tip along a seam or escapes; it cannot meet a second radial side transversely. The other possible legs are the tip-to-tip chord on its permitted lifts. To justify completeness, unfold ordinary reflections in radial sides. Three side contacts require angular sweep at least 2theta>pi in the smaller sector, whereas a straight line missing the origin has angular sweep less than pi. In the larger sector the two sides are already separated by more than pi. A tip-to-opposite-side-to-the-same-tip leg would require the perpendicular foot on that other side; its radial coordinate is rho times a positive length and is negative since rho<0, so that foot is outside the side. A path starting or ending at a tip is counted with that side contact in the unfolding test. Passing beyond a finite tip removes a potential side contact and introduces no additional intersection with a supporting line. These observations leave precisely the radial legs and the chord.

There is no geometrically continued three-cone chain. At a node, the two seam directions differ by theta, or by 2pi-theta at the other node; neither is pi modulo the corresponding link circumference. At a tip, the two radial directions toward the two node copies differ by 2pi on the 4pi link. They are not a geometric pair. Let vartheta_i be the chord angle from the ray toward the node at tip i. The nondegenerate triangle has

 0<vartheta_i<pi-theta,
 tan vartheta_1=sigma lambda_2/(lambda_1-rho lambda_2),
 tan vartheta_2=sigma lambda_1/(lambda_2-rho lambda_1).

Thus neither radial/chord pair nor a repeated chord gives a link difference pi. This also treats repeated cone labels. Along each leg unfolding makes a normal Jacobi field an affine scalar function of arclength. Its metric length vanishes at both endpoints only if that affine function is zero. This verifies BW Proposition 6 and FW's leg nonconjugacy, including the source-to-cone and cone-to-target legs when they are used below. Cone separations, leg lengths between different cones and the finitely many angular gaps have positive lower bounds on the chosen compact family. All three BW hypotheses hold with uniform margins.

3. Uniform weak smoothing and full energy inverse.

Here is why applying BW to this family supplies common constants. Choose cone balls of a radius less than 1/200 of the minimum cone separation. Their product cone metrics are identical throughout the family. Away from these balls choose a finite atlas, finite time subdivisions and a microlocal partition of sufficiently small diameter. BW's Lemmas 3 and 4 exclude, respectively, a long geometrically realizable word and a three-cone word geometric at its middle interaction. If there were no uniform partition diameter, compactness of the family and closedness of the geometric relation, exactly as in their proofs, would give a limiting forbidden geometric trajectory for a member of the compact family. The escape estimate and angular gaps in paragraph 2 rule this out. The transverse Jacobi constants in their Proposition 5 are uniform, since the relevant affine legs have lengths in compact positive intervals.

For completeness the smoothing mechanism is the following. BW Lemma 5 decomposes a wave over three successive cone interactions. A pair of successive strict diffractions acquires 1/2-epsilon regularity in dimension two: the first provides coisotropic regularity, transverse propagation to the next cone provides nonfocusing relative to that higher regularity by Proposition 5, and Proposition 4 at the second cone gives the gain. A geometric middle interaction between three cones is excluded. The remaining word with only a middle strict diffraction escapes during the next uniformly bounded interval. A source initially near a cone is propagated for a small common time to the interior microlocal partition before this decomposition. Escaped terms lie in the outgoing region and do not return. Iterating the decomposition gives any prescribed finite gain in D_r direct-sum D_{r-1}. Only finitely many cone model, interior propagation, energy and cutoff seminorms occur for each prescribed gain and each fixed finite time interval. They are bounded uniformly on this compact family. Thus BW Theorem 2 holds here uniformly for every preselected finite collection of domain orders. Its smoothing time is chosen after those orders; there is no assertion of infinite smoothing at one fixed time.

BW Section 6, applied on both ends, now gives ||chi(P-K^2-i0)^{-1}chi||_{2->2}<=C/K for K large, uniformly in the scaled family. The spatial cutoffs can all be chosen constant near each cone, so they preserve every power domain needed. An explicit version of its free-tail correction, also needed for point kernels, is given in paragraph 8. The error there is eventually smaller than 1/2 on L^2, so inversion is the full convergent operator inverse. This step includes arbitrary later propagation. The uniqueness of the outgoing solution follows from the flux identity, Rellich's argument on the Euclidean ends and unique continuation; there is no independent bounded interior component. Incoming estimates follow by complex conjugation.

Unitary L^2 dilation supplies the factor R^2 for the resolvent operator. Therefore, with K=kR, the physical cutoff norm is <=CR/k. Local Caccioppoli on nested cutoffs gives L^2 force to H_k^1 solution with the same O(R) bound for fixed k. In detail, testing with chi^2 conjugate(u) bounds ||chi grad u||^2 by C(k^2||chi_1u||^2+||f|| ||chi_1u||+R^{-2}||chi_1u||^2); using the L^2 estimate gives the assertion. Taking the adjoint of this estimate for the incoming inverse gives H_k^{-1} force to local L^2 with O(R) norm. For f=f_0+div F, the same weak test yields a gradient bound by C(k||chi_1u||+||f_0||/k+||F||); the F term is absorbed by Cauchy–Schwarz. Taking the infimum over decompositions proves the H_k^{-1} to H_k^1 bound. Every cutoff commutator is supported in a smooth annulus with derivative O(R^{-1}). No H^2 regularity at a tip is used. These estimates hold for arbitrarily enlarged fixed cutoff radii, as required for the nested estimates.

4. Exact first physical material derivatives.

The map Psi_tau in the statement satisfies, on its support,

 F_tau-x=O(1), D Psi_tau-I=O(R^{-1}),
 D partial_j Psi_tau=O(R^{-1}), j=1,2.

The estimates hold with the corresponding R-scale bounds for higher spatial derivatives. They follow from A_j comparable to R and their bounded control velocities, and from the cutoff bounds. Psi_tau is a global diffeomorphism for sufficiently large R, equal to the identity centrally and near infinity. Write J_tau=det D Psi_tau and G_tau=J_tau D Psi_tau^{-1}D Psi_tau^{-T}. On the fixed reference Dirichlet form space the pulled-back equation is

 a_tau(v,h)=mathcal F_tau(h),
 a_tau(v,h)=integral [G_tau grad v.grad conjugate(h)-k^2 J_tau v conjugate(h)].

Both partial_jG_tau and partial_jJ_tau have size O(R^{-1}), with compact support in the allowed R-scale region. Difference quotients and the uniform inverse bound first prove differentiability and then give the exact equation

 a_tau(v_j,h)=mathcal F_j(h)-a'_j(v,h),
 ||a'_j(v,.)||_{H_k^{-1}}<=C R^{-1}||chi_R v||_{H_k^1}.


exec
/bin/bash -lc "rg -n -i -C 6 'do not cite|不可引用|不得引用|禁止引用|禁引' ../expert_guidance/GUIDANCE.md" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
70-12. 启动回执LAUNCH_ACK_20261021.md保留为历史；当前扩容另写PARALLEL_EXPANSION_ACK_20261021.md，列实际角色/问题、历史入口与未用容量的具体原因。回执不是数学结果；随后持续研究，不因完成回执结束。每次实质报告列出新增精确数学、证据、首未证箭头和下游作用。
71-
72-## Papers the expert named
73-
74-未指定新公开论文；指定历史仓库与本项目已固定材料。新增重点来源：C093—C095原证明与原审查，materials/history-preservation-20261021/by-id/R014.md、R016.md—R020.md及COUNTEREXAMPLE_EVIDENCE_MANIFEST.json所列原件。用户要求提取正面机制并据原范围复用，不默认重证。原论文/定理按原生prior-work读取和引用。
75-
76:## Do not cite / superseded
77-
78-- 不将旧默认main的早期INITIALIZING当作后续历史总状态。
79-- 不以相邻命题PASS、作者状态或目标JSON当完成证明；不把旧时间/额度/上传规则作为本次指令。
80-- 旧human-closed中禁止原题物理反例构造的部分已由本轮3C+3U命令取代；与此无关的限制保留。原历史证据、失败及旧命令原话不删除。
81-- 不push、发布、评论、联系其他任务/专家、修改旧Rethlas Goal/控制器或接管当前C158。外部检索只使用公共数学查询，不上传私有稿件。
82-

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
codex
The predecessor’s statement covers the claimed return and inverse bounds, with no unproven conditional narrowing. I’m now checking the new illumination argument and the exact versions of the four external papers.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: Baskin Wunsch 1209.4883 Theorem 2 chi U(t) smoothing ...
web search: 
web search: "Wave propagation on Euclidean surfaces with conical singularities" "geometric" "3.1" ...
web search: 
web search: 'Proposition 2.8.'
exec
/bin/bash -lc "curl -fsSL https://arxiv.org/pdf/1209.4883v2 | pdftotext -layout - - | rg -n -A 26 -B 4 'Proposition 4\\.|Proposition 5\\.|Proposition 6\\.|Lemma 6\\.|χ2 F|chi'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "curl -fsSL https://arxiv.org/pdf/1411.6913v3 | pdftotext -layout - - | rg -n -A 65 -B 4 'Theorem 3\\.5\\.|Lemma 6\\.1\\.|Theorem 4\\.3\\.'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "curl -fsSL https://arxiv.org/pdf/1505.01043v1 | pdftotext -layout - - | rg -n -A 65 -B 4 'Theorem 0\\.3\\.|Theorem 3\\.1\\.|Corollary 3\\.4\\.|Remark 3\\.5\\.'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "curl -fsSL https://arxiv.org/pdf/1909.05547v2 | pdftotext -layout - - | rg -n -A 55 -B 5 'Definition 2\\.2|Lemma 2\\.5\\.|Remark 2\\.6\\.'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 290ms:
228-x, y on a collar neighborhood of BX, we may reduce g to the normal form
229-(1)                        g “ dx2 ` x2 hpx, y, dyq,
230-where h is now a family (in x) of metrics on Y. Then the curves y “ const. are
231-geodesics, with x the length parameter. Indeed, the curves of this form are
232:the only geodesics reaching BX and they foliate a neighborhood of BX. We
233-let XFαs denote the collection of the continuations of forward and backward
234-bicharacteristics in T ˚ X ˝ which reach the boundary component Yα in time
235-|t| ď s (with F denoting “flowout” of the cone point Yα ). Thus for small s,
236-in canonical coordinates ξ, η dual to x, y,
237-                 X
238-                  Fαs “ U X tx P p0, sq, y P Yα , ξ P R, η “ 0u
239-where U is a neighborhood of the single boundary component Yα containing
240-a component of x ă s. We further refer to points in XFαs as incoming or
241-outgoing with respect to the cone point according to whether they reach
242-the boundary at positive or negative time respectively under the flow (this
243-separates the manifold into components). We will also be concerned with the
244-corresponding flowout sets in space-time. Letting Σ denote the characteristic
245-set of l “ Dt2 ´ ∆ on T ˚ M ˝ we define
246-               Fαs “ tpt, τ, z, ζq P Σ : pz, ζq P XFαs u Ă T ˚ M ˝ .
247-As discussed in [22] (where the notation F was first used) the manifolds
248-XF s , F s are coisotropic conic submanifolds of T ˚ X ˝ , resp. T ˚ M ˝ .
249-    α   α
250-   We let Ds denote the domain of the s{2 power of the Friedrichs extension
251-of the Laplacian on Cc8 pX ˝ q. Note that this agrees with the ordinary Sobolev
252-space H s away from the cone points (and was characterized in [23, Section
253-3] in terms of the scale of weighted b-Sobolev spaces). Let
254-                                Es “ Ds ‘ Ds´1
255-denote the corresponding space of Cauchy data for the wave equation, and
256-let                                      ˆ     ˙
257-                                           0 I
258-                          U ptq “ exp it
--
486-however sticks more closely to that of [22], which treats the more general
487-case of edge manifolds.)
488-   Note that here and henceforth we employ the notation s ´ 0 to mean s ´ 
489-for every  ą 0.
490:Proposition 4. Let u P CpR; Dr q be a solution to the wave equation on M.
491-Fix a point ρ P Fα outgoing with respect to the cone point Yα .
492-   (1) If u is microlocally in H s on all incoming bicharacteristics in Fα
493-       that are diffractively related to ρ then u P H s microlocally at ρ.
494-   (2) Assume that u is nonfocusing with respect to H s on Fα and has no
495-       wavefront set along incoming bicharacteristics in Fα that are geo-
496-       metrically related to ρ. Then u P H s´0 microlocally at ρ, and enjoys
497-       coisotropic regularity relative to H s´0 in a neighborhood of ρ.
498-Remark 2.
499-    ‚ The coisotropic regularity part of this result is left slightly implicit
500-      in the results of [23] but follows easily by interpolating part (iii) of
501-      Theorem 8.1 of that paper, which gives coisotropic regularity relative
502-12                     DEAN BASKIN AND JARED WUNSCH
503-
504-         to some Sobolev space, with the overall regularity of the solution
505-         microlocally near ρ.
506-       ‚ The following consequence is more germane to what follows (and
507-         perhaps easier to digest): Fix s, k with r ă k ă s. Say our solution
508-         is nonfocusing with respect to H s . If a singularity in WFk (the set
509-         where u R H k microlocally) arrives at Yα along just one ray in Fα ,
510-         with u microlocally smooth along all other arriving rays, then it
511-         may produce milder singularities, at worst in H s´0 and coisotropic
512-         relative to this space, along rays diffractively related to the incoming
513-         singularity, but has strong singularities in WFk along (at least some
514-         of) those geometrically related to it.
515-
516-     The crucial example is of course the fundamental solution
--
536-we will need a result in order to verify the nonfocusing hypotheses. This
537-result is discussed in the next section.
538-
539-2.3. Intersecting coisotropics. In this section we prove the following re-
540:sult allowing us to verify the nonfocusing hypotheses of Proposition 4.
541-
542:Proposition 5. Let I denote a conic coisotropic manifold of codimension
543-n ´ 1 intersecting Fα in such a way that the isotropic foliations of the two
544-coisotropic manifolds are transverse. Let u enjoy coisotropic regularity with
545-respect to I, relative to H s . Then u is nonfocusing with respect to Fα relative
546-to H s`pn´1q{2´0 .
547-
548- The proof of the proposition relies on two lemmas. We first show it in a
549-model setting:
550-                  RESOLVENT ESTIMATES ON CONIC MANIFOLDS                             13
551-
552-
553-Lemma 1. In Rn1 `n2 with coordinates z P Rn1 , z 1 P Rn2 , let I, Ir denote
554-the two model coisotropic manifolds
555-                        I “ tζ “ 0u, Ir “ tz “ 0u.
556-If a compactly supported distribution enjoys coisotropic regularity with re-
557-spect to Ir relative to H s then it is nonfocusing with respect to I relative to
558-H s`n1 {2´0 . That is to say, there exists N " 0 such that
559-                                            s`n {2´0
560-                          x∆z y´N u P Hloc 1           pRn1 `n2 q.
561-  Note that n1 is the dimension of the leaves of the isotropic foliation.
562-Proof. By applying powers of ∆ we may reduce to the case s “ 0. Coisotropic
563-regularity with respect to Ir relative to L2 means that
564-                        z α Dzβ1 Dzγ u P L2 , if |α| “ |β| ` |γ|,
565-as the vector fields zi Dzj and zi Dzk1 have symbols cutting out I.
566-                                                                 r
567-   In particular, the iterated regularity under zi Dzk means that we have
568-                    z α Dzγ1 u P L2 pRnz 2 ; I p0q pRn1 ; 0qq, |α| “ |γ|,
--
623-
624-                               pzk , ζk q ” pg, f q
625-
626-to a full system of homogeneous symplectic coordinates. Thus, we have
627:locally achieved
628-                         I Ă tζk “ 0u, Ir Ă tzk “ 0u.
629-
630-Since Hζk , Hzk are respectively tangent to I, I,
631-                                               r these manifolds are locally
632-products of the form
633-
634-               I 1 ˆ tpzk P R, ζk “ 0qu, Ir1 ˆ tpzk “ 0, ζk P Rqu
635-
636-with I 1 , Ir1 coisotropic submanifolds of T ˚ Rn´1 satisfying the hypotheses of
637-the lemma with n replaced by n ´ 1 and k replaced by k ´ 1.
638-  The result then follows by induction.                                       
639-
640:Proof of Proposition 5. Proposition 5 now follows from the two lemmas above:
641-we can bring the two coisotropic manifolds Fα and I into the normal form
642-given by Lemma 2. Lemma 1 then shows that nonfocusing holds, with
643-n1 “ n ´ 1, the dimension of the isotropic foliation (which in the case of Fα
644-has leaves obtained by varying y P Yα ).                                    
645-                RESOLVENT ESTIMATES ON CONIC MANIFOLDS                      15
646-
647-2.4. Geometric Assumptions. We are now able to state our geometric
648-assumptions:
649-Assumption 1. Let Ω Ą K be an open set with XzΩ „ Rn zB n p0, R1 q
650-for some R1 " 0. We assume that there exists a time T0 ą 0 such that any
651-                                ˚ X ˝ leaves Ω in time less than T (and does
652-geometric geodesic starting in SK                                 0
653-not come back, by convexity of the ball).
654-Assumption 2. No geometric geodesic passes through three cone points.
655-Assumption 3. No two cone points Yα , Yβ are conjugate to one another
656-along geodesics in S ˚ X ˝ of lengths less than T0 in the sense that whenever
657-s ` t ď T0 , Fαs and Fβt intersect transversely for each α, β.
658-Remark 3. Assumption 1 is a quantitative statement of non-trapping of
659-geodesics that do not hit the cone points.
660-   Assumption 2 is generic at the formal level of dimension counting, as a
661-geodesic arriving at Yγ from Yα can be geometrically continued from a family
662-of points in Yγ of dimension n ´ 2 (those points at distance π in Yγ from
663-the arrival point); on the other hand there is a (generically) discrete set of
664-departure points in Yγ for geodesics of bounded length leading to Yβ . So we
665-have an intersection of set of codimension-one and a set of dimension zero
666-dictating the existence of a geometric geodesic through these three points.
667-  The following result (whose proof is contained in Appendix A) justifies
668-our use of the term “conjugate” above. We let Vb pXq denote the space of
669-“b-vector fields,” meaning those tangent to BX.
670:Proposition 6. The coisotropic manifolds Fαs and Fβt intersect non-transversely
671-if and only if there exist cone points Yα , Yβ , a geodesic γptq with γp0q P Yα ,
672-γpt1 q P Yβ (with t1 ă s ` t) and a normal Jacobi field W along γ with
673-W P Vb pXq.
674-Remark 4.
675-    ‚ This result is equivalent to the same statement for the manifolds
676-      XF s , XF t , as the incoming and outgoing components of F s are each
677-          α    α                                                    α
678-      naturally identified with Rt ˆ Fαs .
679-    ‚ The transverse intersection stated here is equivalent to the trans-
680-      verse intersection of the isotropic fibers of the coisotropic manifolds,
681-      as will be seen in the proof below. In particular, a point of intersec-
682-      tion automatically entails that the tangent spaces of both manifolds
683-      contain the tangent to a geodesic and the radial vector field; in both
684-      manifolds, the space spanned by these two directions is the base of
685-      the coisotropic foliation.
686-    ‚ The usual description of conjugate points involves the vanishing of
687-      the Jacobi field at the endpoints of the geodesic; here, by contrast,
688-      since W P Vb pXq, we find that the metric length of W vanishes at
689-      the endpoints, hence the variation along W should be regarded as
690-16                       DEAN BASKIN AND JARED WUNSCH
691-
692-           an admissible one for a one-parameter family of geodesics: varying
693-           the endpoint in Yα should be regarded as varying the direction of
694-           departure from the cone point, with the location of the end fixed at
695-           the “point” Yα .
696-   Finally, we note that it always suffices to prove the results of this paper
--
850-when the singularities arrive at the next cone point (say, Yβ ) for the sec-
851-ond diffraction, by Assumption 3 (i.e., nonconjugacy) we may apply Propo-
852-sition 5 to conclude that the solution is nonfocusing with respect to Fβ
853-relative to H s`pn´1q{2´0 . Then the second diffractive interaction puts it in
854:H s`pn´1q{2´0 , by a second application of Proposition 4.
855-    By contrast a word containing G in the middle, i.e., DGD, GGD, DGG,
856-or GGG cannot be realizable by Lemma 4.
857-    This leaves words of the form GDG as the only remaining summands to
858-treat. A geometric geodesic passing starting in WF1 Aj , traveling for time
859:t2 , reaching WF1 Ai , and then traveling for time 5T0 ´ t0 ´ t1 ´ t2 must reach
860-O since the only other option is for it to reach another cone point, which
861-again would contradict Lemma 4. Thus U p5T0 ´t0 ´t1 ´t2 qAj U pt2 qAk must
862-map singularities to O.
863-    Thus, we have established that every term in the sum representing U p5T0 qAm
864-either maps singularities to O or smooths them by pn ´ 1q{2 ´ 0 deriva-
865-tives.                                                                          
866-
867-               4. Weak non-trapping of singularities
868-   In this section we prove Theorem 2, which tells us that weak non-trapping
869-of singularities holds.
870-   The proof consists of two steps. To start, we will prove the theorem when
871-s “ pn ´ 1q{2 ´ 0. To accomplish this, we apply Lemma 5 as follows. We
872-decompose
873-                              ÿ               ÿ
874-(4)                 χU ptqχ “   χU ptqχAj ` χU ptqχψα .
875-                              j               α
876-20                        DEAN BASKIN AND JARED WUNSCH
877-
878-Then for t ą 5T0 the first sum has the desired mapping property by Lemma 5
879-since WF1 χAj Ă WF1 Aj . We deal with the second as follows: pick τ ą 2δψ ,
880-and smaller than L{50 (recall that L is the minimum distance between cone
881-points). By propagation of singularities, if WF v Ă WF1 ψα then
882-
883-                                ψβ U pτ qv P E8 for all β,
884-
885-hence
--
1071-                                    HÑH
1072-in this region.
1073-24                     DEAN BASKIN AND JARED WUNSCH
1074-
1075:Lemma 6. Suppose that H1 and H2 are Hilbert spaces, and that N ptq :
1076-H1 Ñ H2 is a family of bounded operators that have k continuous derivatives
1077-in t when t P R, depend analytically on t when Re t ą T ą 0, and are equal
1078-to zero when t ă 0. Suppose that there are constants j0 , k ě j0 ` 2, and Cj
1079-so that for all 0 ď j ď k,
1080-                     Bj
1081-                         N ptq ď Cj |t|j0 ´j ,    for Re t ą T.
1082-                     Btj
1083-Then the operator
1084-                         ´1
1085-               Ň pλq “ FtÑλ N ptq : H1 Ñ H2 ,         for Im λ ą 0
1086-
1087-can be continued analytically to the domain ´ 3π           π
1088-                                               2 ă arg λ ă 2 and when
1089-|λ| ě 1, it satisfies the estimate
1090-
1091-                    Ň ď Cj |λ|´j eT | Im λ| ,   for j “ 0, . . . , k.
1092:Proof of Lemma 6. This is a straightforward adaptation of the proof due
1093-to Vainberg [29, Lemma 4 on page 346] (see also Lemma 3.1 of [28]). We
1094-include it here for completeness.
1095-   The operator Ň is defined and depends analytically on λ when Im λ ě 0
1096-and, for 0 ď j ď k,
1097-                                          Bj
1098-                                   ż8
1099-                      Ň “ p´iλq´j    eiλt j N ptq dt.
1100-                                    0     Bt
1101-Let Γ˘ denote the contours in the complex t-plane formed by the interval
1102-r0, T s and the rays rT, T ˘ i8q. When j ě j0 ` 2, we have
1103-                                     Bj
1104-                            ż
1105-                                                            π
1106-              Ň “ p´iλq´j       eiλt j N ptq dt 0 ă arg λ ă ,
1107-                              Γ`     Bt                     2
1108-                                     Bj
1109-                            ż
1110-                                                 π
1111-              Ň “ p´iλq´j       eiλt j N ptq dt   ă arg λ ă π.
1112-                              Γ´     Bt          2
1113-
1114-The first formula allows us to continue Ň analytically to the half-plane
1115-Re λ ě 0 and the second formula to the half-plane Re λ ă 0. This also
1116-yields the estimates for j ě j0 ` 2 and therefore for all 0 ď j ď k.   
1117-
1118-Proof of Theorem 1. We start by fixing χ P Cc8 pXq and s large (s ě 1´n
--
1168-                             “ iF ´1 pF ptqgq pλq ` χg,
1169-
1170-where the last equality holds because the support of F ptq is contained in
1171-t ě 0.
1172:   We now write F ptqg “ χ2 F ptqg ` p1 ´ χ2 qF ptqg and solve an inhomoge-
1173-neous wave equation on a flat background. In particular, if ∆0 denotes the
1174-(flat) Laplacian on Rn , we find V ptqg so that it solves
1175-                     ` 2        ˘
1176-                       Dt ´ ∆0 V ptqg “ p1 ´ χ2 qF ptqg
1177-                     V p0qg “ Dt V p0qg “ 0.
1178-26                       DEAN BASKIN AND JARED WUNSCH
1179-
1180-Using the cutoff function χ3 (and the fact that χ3 p1 ´ χ2 q “ 0), we observe
1181-that
1182-    p1 ´ χ2 q F ptqg “ Dt2 ´ ∆0 pχ3 V ptqgq ` Dt2 ´ ∆0 pp1 ´ χ3 qV ptqgq
1183-                       `           ˘             `        ˘
1184-
1185-                     “ ´ r∆0 , χ3 s V ptqg ` Dt2 ´ ∆0 pp1 ´ χ3 qV ptqgq .
1186-                                            `        ˘
1187-
1188-     We now define R# pλq as follows:
1189-                       R# pλq “ R̃pλq ` iFtÑλ
1190-                                          ´1
1191-                                              pp1 ´ χ3 qV ptqq
1192-Since P “ ∆0 on the support of 1 ´ χ3 , we observe that
1193- P ´ λ2 R# pλqg “ χg ` iF ´1 F ptqg ´ pDt2 ´ P qp1 ´ χ3 qV ptqg
1194-`       ˘                    `                                  ˘
1195-
1196-                    “ χg ` iF ´1 pF ptqg ´ p1 ´ χ3 qp1 ´ χ2 qF ptqg ´ r∆0 , χ3 s V ptqgq
1197:                    “ χg ` iF ´1 pχ2 F ptqg ´ r∆0 , χ3 s V ptqgq
1198-                       ˆ                                       ˙
1199:                    “ χ I `iF ´1 pχ2 F ptq ´ r∆0 , χ3 s V ptqq g.
1200-
1201-     In other words,
1202-                          ˆ                                   ˙
1203-               #                ´1
1204:(7)          R pλq “ Rpλqχ I `iF pχ2 F ptq ´ r∆0 , χ3 s V ptqq .
1205-
1206:We claim that the term I `iF ´1 pχ2 F ptq ´ r∆0 , χ3 s V ptqq is invertible in a
1207-logarithmic region, and so the estimates for χRpλqχ will follow from those
1208-of χR# pλqχ in the same region.
1209-   The following four estimates, proved below, will justify the above claim:
1210-(8)                 χR̃pλq              ď Cj |λ|j´1 eT | Im λ| ,    j “ 0, 1
1211-                               L2 ÑDj
1212-
1213-(9)                 χF
1214-                    ­  p‚q              ď Cj |λ|´j eT | Im λ| ,    j “ 0, 1, . . . , ts ´ 2u
1215-                               L2 ÑL2
1216-
1217-(10)       χp1 ´­
1218-                χ3 qV p‚q               ď Cj |λ|j´1 eT | Im λ| ,    j “ 0, 1
1219-                               L2 ÑDj
1220-
1221-(11)         r∆0 ,­
1222-                  χ3 s V p‚q            ď Cj |λ|´j eT | Im λ| ,    j “ 0, 1, . . . , ts ´ 2u
1223-                               L2 ÑL2
1224-
1225-   Given these estimates, the theorem holds with Rpλq replaced by R# pλq
1226-by (8), (10). One may now take δ ă T ´1 , and then there is some constant C
1227-so that for Re λ ą C and Im λ ą ´δ log Re λ, one has C|λ|´1 eT | Im λ| ă 1{4,
1228-showing the invertibility of the claimed term in equation (7). Shrinking δ
1229-then finishes the proof. We must thus only prove the four estimates.
1230-   The first two estimates follow from writing out the Fourier transform and
1231-noting that for z in the support of χ, there is some T so that ζpt, zq ” 0 for
1232-t ą T . Estimate (8) for j “ 1 follows directly from the energy estimate, while
--
1274-                    U0 ptqp1 ´ χ2 qχg “ E` ptq ‹ p1 ´ χ2 qχg.
1275-   Now to see the estimate (10), first observe that the first term in equa-
1276-tion (12) does not occur because r∆0 , χ3 s p1 ´ χ2 q “ 0. Combining the
1277-estimates on χq and U0 ptq for large t with the known C s´1 bounds on V ptq
1278:we apply Lemma 6.
1279-   The final estimate (11) follows in the same manner, but uses the esti-
1280-mate (8) to bound the first term from equation (12).                     
1281-
1282-                 Appendix A. Proof of Proposition 6
1283:   In this section we prove Proposition 6. By Remark 4 it suffices to prove
1284-it for XFα and XFβ rather than Fα and Fβ .
1285-   In what follows, φt : T X Ñ T X denotes geodesic flow for time t and γpp,vq
1286-denotes the geodesic in X such that γp0q “ p and γ 1 p0q “ v. We denote by
1287-π the projection T X Ñ X.
1288-28                    DEAN BASKIN AND JARED WUNSCH
1289-
1290-   The kernel of the pushforward π˚ consists of those vectors in Tpp,vq pT Xq
1291-tangent to the fibers of T X and is referred to as the vertical subspace of
1292-Tpp,vq pT Xq. The Levi-Civita connection on X defines the connection map
1293-K : Tpp,vq pT Xq Ñ Tp X, whose kernel defines a horizontal subspace of
1294-Tpp,vq pT Xq. The connection map K thus provides an identification of the
1295-vertical subspace of Tpp,vq pT Xq with Tp X. Similarly, the pushforward π˚
1296-provides an identification of the horizontal subspace with Tp X.
1297-   We now recall the following characterization of Jacobi fields on a Rie-
1298-mannian manifold X from Proposition 1.7 of Eberlein [17].
1299-Lemma 7. If γpp,vq is a geodesic in X then there is a one-to-one correspon-
1300-dence between Jacobi fields along γ and vectors in Tpp,vq pT Xq. In partic-
1301-ular, for ζ P Tpp,vq pT Xq, let Yζ ptq be the unique Jacobi field along γ with
1302-Yζ p0q “ π˚ ζ (the horizontal part of ζ) and Yζ1 p0q “ Kζ (the vertical part of
1303-ζ). Then Yζ ptq is given by the following:
1304-                    Yζ ptq “ π˚ pφt q˚ ζ,      Yζ1 ptq “ Kpφt q˚ ζ.
1305-   In other words, the Jacobi field and its derivative are, taken together,
1306-invariant under the geodesic flow.
1307-   Note further that because the metric is flow-invariant, if π˚ ζ and Kζ
1308-are both orthogonal to v P Tp X, then the Jacobi field Yζ ptq is everywhere
1309-orthogonal to γ 1 ptq.
--
1327-                      Kpφt q˚ ζ “ 0,        π˚ pφt q˚ ζ “ ζ̃ 1 ¨ By .
1328-   The proof of Lemma 8 is a simple calculation and omitted here for brevity.
1329-   We also remark that because XFαs is given as a flow-out, if ζ is tangent to
1330-this flow-out then so is pφt q˚ ζ.
1331:   We now turn our attention to the proof of Proposition 6.
1332-                  RESOLVENT ESTIMATES ON CONIC MANIFOLDS                                 29
1333-
1334:Proof of Proposition 6. Observe that if XFαs and XFβt intersect then a seg-
1335-ment of a geodesic connecting Yα and Yβ lies in their intersection, i.e.,
1336-XF s X XF t contains a segment of a geodesic γ with γp0q P Y and γpt1 q P Y
1337-    α      β                                                   α               β
1338-with t1 ă s ` t.
1339-   We start by assuming that XFαs and XFβt intersect non-transversely at
1340-the point pp, vq P T X. We let γ be the geodesic through pp, vq and observe
1341-that γ connects Yα and Yβ . Both flow-outs have dimension n ` 1 and the
1342-tangent space to their intersection contains both the direction of the flow
1343-and the radial vector field. Because the intersection is non-transverse, it also
1344-contains a vector ζ linearly independent of the previous two. We may thus
1345-assume that both π˚ ζ and Kζ are orthogonal to v. By pushing ζ forward
1346-by the flow and applying Lemma 7, we obtain a family of vectors tangent to
1347-both flow-outs that corresponds to a normal Jacobi field along γ. Lemma 8
1348-then implies that this family has a limit at the cone points that projects to
1349-a b-vector field, since the coefficient of Bx vanishes at the boundary. This
1350-completes one direction of the proof.
1351-   Conversely, suppose that W is a Jacobi field along γ so that W p0q and
1352-W pt1 q are both b-vector fields. By standard arguments we may assume that
1353-W is normal to the flow. By using Lemma 7, we may associate to W a vector
1354-field ζ along γ in T pT Xq. Because it is a b-vector field at the endpoints,
1355-Lemma 8 implies that it is initially tangent to both flow-outs and so stays
1356-tangent under the pushforward. Because π˚ ζ and Kζ are both orthogonal
1357-to the flow, the tangent space of the intersection along this geodesic must
1358-have dimension at least 3. Each flow-out has dimension n`1 and therefore a
1359-transverse intersection must have dimension 2, implying that the intersection
1360-is non-transverse.                                                            

 succeeded in 516ms:
1393-(3.5)
1394-We employ the comparison of product and non-product metrics in (1.11) to express
1395-the principal amplitude of U given in (2.6) in terms of the ambient (nonproduct)
1396-metric half-density ωg .
1397:Theorem 3.5. Let p = (x, y) and p0 = (x0 , y 0 ) be strictly diffractively related points
1398-in Cα◦ . Then near (t, p, p0 ) ∈ R × Cα◦ × Cα◦ , the Schwartz kernel U of the half-wave
1399-propagator U(t) has an oscillatory integral representation
1400-                                        Z
1401-                                                0
1402-(3.6)          U (t, x, y; x0 , y 0 ) =   ei(x+x −t)·ξ d(t, x, y; x0 , y 0 ; ξ) dξ
1403-                                               Rξ
1404-                             0
1405-whose amplitude d ∈ S is
1406-                     n−1
1407-       (xx0 )− 2                          1             1
1408-(3.7)            ρ(ξ) · Dα (y, y 0 ) · Θ− 2 (Yα → y) Θ− 2 (y 0 → Yα ) ωg (x, y) ωg (x0 , y 0 )
1409-          2πi
1410-                       1
1411-modulo elements of S − 2 +0 . Here, ρ ∈ C ∞ (Rξ ) is a smooth function satisfying ρ ≡ 1
1412-for ξ > 2 and ρ ≡ 0 for ξ < 1.
1413-24                             G.A. FORD AND J. WUNSCH
1414-
1415-
1416-              4. The amplitude of a multiply-diffracted wave
1417-   We now return to the setting of a general conic manifold (X, g). Before calcu-
1418-lating the trace, we calculate the amplitude of U(t) microlocally along a geodesic γ
1419-undergoing multiple (strictly) diffractive interactions with the cone points of X. Of
1420-central importance is a calculation of the amplitude along geodesics in the interior
1421-of X with a particularly convenient choice of phase function, which we may treat as
1422-a calculation in the smooth manifold setting. To our knowledge, no version of this
1423-calculation currently exists in the literature, although many similar analyses of the
1424-propagator have been made close to the diagonal (within the injectivity radius).
1425-
1426-4.1. The γ-microlocalization of the half-wave group. To define what we mean
1427-by the amplitude of U(t) microlocally along a geodesic, let us fix a (broken) geodesic
1428-segment γ : [0, T ] −→ b S ∗ X whose endpoints γ(0) and γ(T ) lie over the interior
1429-X ◦ and which undergoes k strictly diffractive interactions with the cone points
1430-of X. Thus, γ is a piecewise smooth curve in the b-cosphere bundle with jump
1431-discontinuities at each of the boundary components Yα1 , . . . , Yαk through which it
1432-passes (note boundary components may repeat in this sequence). Writing
1433-                                 def
1434-                              γ [ = pr ◦ γ : [0, T ] −→ X
1435-for the projection of this geodesic to the base manifold, we label the endpoints as
1436-    def               def
1437-p[0 = γ [ (0) and p[1 = γ [ (T ). By shortening the geodesic slightly, we may arrange
1438-that
1439-(4.1)     p[0 is not conjugate to Yα1 and p[1 is not conjugate to Yαk along γ [ ,
1440-the analogue of the nonconjugacy assumption (0) at this stage. We label the seg-
1441-ments and endpoints of γ [ as follows:
1442-   (i) γ0[ is the segment connecting p[0 to q10 ∈ Yα1 ;
1443-  (ii) γj[ is the segment connecting qj ∈ Yαj to qj0 ∈ Yαj+1 for j = 1, . . . , k − 1; and
1444- (iii) γk[ is the segment connecting qk ∈ Yαk to p[1 .
1445-    We partition the domain of γ as
1446-                         0 = T0 < T1 < · · · < T2k < T2k+1 = T
1447-so that for m = 1, . . . , k the projections of γ(T2m−1 ) and γ(T2m ) to the base each
1448-lie in the collar neighborhoods Cα◦ m of the boundary component Yαm and so that
1449-the m-th diffraction of γ occurs between t = T2m−1 and t = T2m . By perturbing
1450-such a partition slightly, we may also arrange that none of the points γ [ (Tm ) in X ◦
1451-are conjugate to one another or to the cone points along γ, refining the assumption
1452-(4.1). See Figure 4.1 for an illustration of such a partition.
1453-                   def
1454-   We define tm = Tm − Tm−1 to be the interim time between the designated
1455-points along γ, and we choose microlocalizers Am ∈ Ψ0c (X ◦ ) whose microsupports
1456-are contained in sufficiently small neighborhoods of the points γ(tm ) ∈ S ∗ X ◦ , e.g.,
1457-within ε-balls with respect to the metric g restricted to the unit sphere bundle for
1458-an ε > 0 as small as we need.
1459-Definition 4.1. Let γ : [0, T ] −→ b S ∗ X be a broken geodesic segment partitioned
1460-as above. We define the γ-microlocalization of the half-wave propagator to be
1461-                   def
1462-(4.2)       U γ (t) = A2k+1 U(t − T2k ) A2k U(t2k ) A2k−1 · · · A1 U(t1 ) A0 .
--
1581-                                                                                  2k ,T ]
1582-    THE DIFFRACTIVE WAVE TRACE ON MANIFOLDS WITH CONIC SINGULARITIES                                                          27
1583-
1584-
1585:Theorem 4.3. Let U γ (t) = A2k+1 U(t − T2k ) A2k U(t2k ) A2k−1 · · · A1 U(t1 ) A0 be
1586-a γ-microlocalization of the half-wave propagator undergoing k diffractions through
1587-the cone points Yα1 , . . . , Yαk , no pair of which are conjugate. Then the Schwartz
1588-kernel of U γ (t) has an oscillatory integral representation
1589-
1590-                                                 Z
1591-(4.7)                                Uγ ≡            eiφ b(t, z, z 0 , ξ) dξ (mod C ∞ )
1592-
1593-
1594-with phase function
1595-
1596-                                                                                                                        
1597-                                                       k−1
1598-              def
1599-                                                       X
1600-(4.8)      φ = distγgk (z, Yαk−1 ) +                         distγgj−1 (Yαj , Yαj−1 ) + distγg0 (Yα1 , z 0 ) − t ξ
1601-                                                       j=2
1602-
1603-
1604-
1605-                                    k(n−1)                                                         
1606-                                −                                                    1
1607-and amplitude b ∈ Sc                   2
1608-                                                 Rt × U1[ × U0[ × Rξ ; |Ω| 2 U1[ × U0[                   given by
1609-
1610-
1611-                                                                                                              
1612-                                iπ(n−1)(k−1)                (n+1)(k−1)                                 k
1613-                            e        4         (2π)             2                      (k−1)(n−1)
1614-                                                                                                         i−mγj 
1615-                                                                                                       Y
1616-(4.9)     a(z, z 0 , ξ) ·                                                · χ(ξ) ξ    −     2        ·
1617-                                             (2πi)k                                                      j=0
1618-                                                                                
1619-                                                            k−1
1620-                                                            Y
1621-                     × Dαk (Πγαkk (z), qk0 ) ·                   Dαj (qj , qj0 ) · Dα1 (q1 , Πγα11 (z 0 ))
1622-                                                            j=2
1623-                                                                                          
1624-                                                 k−1
1625-                                 − n−1                                             − n−1                            n−1
1626-                                                 Y
1627-        × distγgk (z, Yαk )         2     ·           distγgj (Yαj+1 , Yαj )         2     · distγg0 (Yα1 , z 0 )− 2
1628-                                                 j=1
1629-                                                                              
1630-                                         k−1
1631-             − 12                                    − 21                                  1
1632-                                         Y
1633-        ×Θ          (z 0 → Yα1 ) ·              Θ          (Yαj → Yαj+1 ) · Θ− 2 (Yαk → z) · ωg (z) ωg (z 0 )
1634-                                          j=1
1635-
1636-
1637-
1638-                                     (k−1)(n−1)         1
1639-modulo elements of S −    2    − 2 +0
1640-                                      . In the above,
1641-                                         1
1642-                                                        
1643-• the symbol a ∈ Sc0 U1[ × U0[ × Rξ ; |Ω| 2 (U1[ × U0[ ) is the combined amplitude of
1644-   the microlocalizers Aj ∈ Ψ0c (X ◦ ),
1645-
1646-                                                        
1647-                     def
1648-(4.10) a(z, z 0 , ξ) = a2k+1 z, ∂z distγ̃gk (z, wk ) · ξ
1649-                                                                                         
1650-        k
--
2244-
2245-   We start with the case of a single diffraction, k = 1. Recall that the interim
2246-             def
2247-times are tm = Tm − Tm−1 .
2248:Lemma 6.1. Let U γ (t) = A3 U(t−T2 ) A2 U(t2 ) A1 U(t1 ) A0 be a γ-microlocalization
2249-of the half-wave group undergoing a single diffraction through the cone point Yα .
2250-Then U γ has a representation
2251-                           Z
2252-                                                          0
2253-                             ei[distg (z,Yα )+distg (Yα ,z )−t]ξ b(t, z, z 0 , ξ) dξ (mod C ∞ )
2254-                                    γ1            γ0
2255-(6.1)   U γ (t, z, z 0 ) ≡
2256-                                    Rξ
2257-                                                1
2258-                                                               
2259-with amplitude b ∈ Sc0 Rt × U1[ × U0[ × Rξ ; |Ω| 2 (U1[ × U0[ ) given by
2260-
2261-                          i−mγ0 i−mγ1         χ(ξ) · Dα (Πα (z), Πα (z 0 ))
2262-(6.2)   a(z, z 0 , ξ) ·               ·                 n−1                   n−1
2263-                              2πi       distγg1 (z, Yα ) 2 distγg0 (Yα , z 0 ) 2
2264-                                                         1                1
2265-                                        × Θ− 2 (z 0 → Yα ) Θ− 2 (Yα → z) · ωg (z) ωg (z 0 )
2266-                           1
2267-                                                                      1
2268-                                                                                  
2269-modulo elements of S − 2 +0 , where a ∈ Sc0 U1[ × U0[ × Rξ ; |Ω| 2 (U1[ × U0[ ) is the
2270-combined amplitude of the microlocalizers:
2271-                  
2272-              def
2273-  a(z, z , ξ) = a3 z, ∂z distcg2 (z, w) · ξ a2 (w, −∂w distg (w, Yα ) · ξ)
2274-        0
2275-                                            
2276-
2277-                                                                                
2278-                     0                  0           0          c0  0 0
2279-                                                                              
2280-              × a1 (w , ∂w distg (Yα , w ) · ξ) a0 z , −∂z distg (w , z ) · ξ
2281-                          0                               0
2282-                                                                                   [
2283-                                                                                          .
2284-                                                                                                     w=c1 (t2 )
2285-                                                                                                     w0 =c[0 (t1 )
2286-    THE DIFFRACTIVE WAVE TRACE ON MANIFOLDS WITH CONIC SINGULARITIES                                37
2287-
2288-
2289-Proof. We shall apply the method of stationary phase to the oscillatory integral
2290-             Z
2291-       U ≡ eiψ b1 (z, w, θ) d(t2 , w, w0 , ξ) b0 (w0 , z 0 , θ0 ) dθdξdθ0 (mod C ∞ )
2292-         γ
2293-
2294-
2295-in the (θ, w; θ0 , w0 )-variables, where ψ is the phase function
2296-
2297-   ψ = distcg2 (z, w) − (t − T2 ) θ + [distg (w, Yα ) + distg (Yα , w0 ) − t2 ] ξ
2298-                                  
2299-
2300-                                                               + distcg0 (w0 , z 0 ) − t1 θ0 ,
2301-                                                                                        
2302-
2303-b1 is the amplitude of A3 U(t − T2 ) A2 , d is the amplitude of the diffracting prop-
2304-agator U(t2 ), and b0 is the amplitude of A1 U(t1 ) A0 . Here, we identify x(z) =
2305-distg (z, Yα ) for z ∈ Cα◦ , and we use the standardized oscillatory integral and am-
2306-plitude formulations in Theorem 3.5 and Theorem 4.2.
2307-   The stationary phase calculations proceed, mutatis mutandis, as those of the
2308-interior
2309-n         case in Section o  5. As before, the critical set in the (θ0 , w0 )-variables is
2310-     def
2311-  w∗0 = c[0 (t1 ) and θ0 = ξ . The signature and determinant of the Hessian of ψ in
2312-these variables are calculated following Lemmas 5.3 and 5.4 with the only change
2313-being notational—the smooth Jacobi fields become cone Jacobi fields. (Note in
--
2344-coming from the (θ0 , w0 )-variables are different only in that the critical set forces the
2345-path taken from Yαk−1 to Yαk to be the geodesic segment γk−1 (which is the unique
2346-geodesic connecting the cone points) and the introduction of an overall factor of
2347-  iπ(n−1)       n+1
2348:e 4       · (2π) 2 . This ends the proof of Theorem 4.3.
2349-38                                   G.A. FORD AND J. WUNSCH
2350-
2351-
2352-                          7. A microlocal partition of unity
2353-   In this section, we develop a microlocal partition of unity on our conic manifold
2354-X which is adapted to the diffractive part of the geodesic flow; such methods have
2355-been previously used by Hillairet [Hil05] and by the second author [Wun02]. This
2356-is a preparatory step in the analysis of the wave trace at the length of strictly
2357-diffractive closed geodesic γ, ultimately allowing us to microlocalize U(t) in such
2358:a way that we may apply the calculation of Theorem 4.3. In particular, we will
2359-be able to microlocalize U(t) to the extent where we need only consider a single
2360-diffraction through one of the cone points Yα at a time.
2361-   First, fix ` to be the minimal distance between the cone points of X:
2362-                           def
2363-                         ` = min {distg (Yα , Yβ ) : α, β = 1, . . . , N } .
2364-Let δcone > 0 be a positive constant satisfying δcone < min x9∗ , 10  1
2365-                                                                        ` .14 For each
2366-                                                                         
2367-
2368-α = 1, . . . , N , we choose ψα ∈ Cc∞ (X) to be a nonnegative bump function such that
2369-ψα ≡ 1 near the cone point Yα and whose support is contained in the neighborhood
2370-{xα < δcone } of Yα . Multiplying by ψα then localizes within this neighborhood of
2371-                                                    N
2372-Yα . We call these multiplication operators {ψα }α=1 the cone localizers.
2373-                     J        0   ◦
2374-    Next, let {Aj }j=1 ⊆ Ψ (X ) be a finite collection of pseudodifferential operators
2375-on the interior of X possessing the following four properties:
2376-   (i) Each Aj has compactly supported Schwartz kernel, i.e., Aj ∈ Ψ0c (X ◦ );
2377-  (ii) For a fixed constant δint > 0, the microsupport WF0 (Aj ) ⊆ S ∗ X ◦ of each Aj
2378-       is contained in a ball of radius δint with respect to an overall fixed Finsler
2379-       metric on the interior cosphere bundle; and
2380- (iii) The Aj ’s complete the cone localizers to a microlocal partition of unity in the
2381-       sense15 that                             
2382-                                  XN      X J
2383-                           Id −     ψα +     Aj  ∈ Ψ−∞
2384-                                                      c   (X ◦ ).
2385-                                     α=1          j=1
2386-
2387-(iv) The Aj have square rootspmodulo smoothing errors: p   there exists pseudodiffer-
2388-     ential operators, denoted Aj ∈ Ψ0c (X ◦ ), such that ( Aj )2 −Aj ∈ Ψ−∞ c (X ◦ ).
2389-     The cutoffs ψα also have smooth square roots.
2390-                                     J
2391-We call these operators {Aj }j=1 the interior localizers. Note that we may microlo-
2392-calize in the interior more finely by adjusting the parameter δint or by choosing a
2393-finite number of the interior localizers as desired (while, of course, keeping in mind
2394-that they must form a microlocal partition of unity). In what follows, we shall
2395-write B• for an operator which is either a cone localizer or an interior localizer.
2396-   Now, let us fix a strictly diffractive closed geodesic γ of period T ; thus, γ is a
2397-piecewise smooth curve on X having jumps within some boundary component Yα
2398-at each time of discontinuity. We subdivide its principal domain [0, T ] as
2399-                                   def                          def
2400-                                 0 = T0 < T1 < · · · < TM = T,
2401-requiring the lengths of these subintervals be sufficiently short:
2402-                          def                      `
2403-                    tm = Tm − Tm−1 <                 for each m = 0, . . . , M .
2404-                                                  10
2405-14Thus the set {x < δ
2406-                        cone } is well-defined.
2407-15In particular, this error here is smoothing and compactly supported in the interior.
2408-     THE DIFFRACTIVE WAVE TRACE ON MANIFOLDS WITH CONIC SINGULARITIES                         39
2409-
2410-     Pm
2411-As      k=0 tk = Tm , for all times t ∈ R we have
2412-                    U(t) = U(t − TM −1 ) U(tM −1 ) U(tM −2 ) · · · U(t1 ).
2413-   To interweave our operators B• and the above subdivision of the geodesic γ, let
2414-w = (w0 , . . . , wM −1 ) be a word in the indices α and j for the cone and interior
2415-localizers respectively, i.e., either wm = α ∈ {1, . . . , N } or wm = j ∈ {1, . . . , J} for
2416-each m = 0, . . . , M − 1. We write W for the collection of all such words. For each
2417-time t ∈ R, the operator
2418-                  X
2419-        U(t) −        U(t − TM −1 ) BwM −1 U(tM −1 ) BwM −2 · · · Bw1 U(t1 ) Bw0
2420-                 w∈W
2421-then maps D−∞ to D∞ since the operators B• make up the microlocal partition of
2422-unity above. Hence, taking the trace of this operator yields a smooth function on
2423-R, implying that the singularities of Tr U(t) are the same as the sum over w ∈ W
--
2493-modulo a smooth error. As discussed in the previous section, the terms in the
2494-sum which are microlocally nontrivial are those for which there is a partition of
2495-the domain of γ such that γ(Tm ) ∈ WF0 (Bwm ) for all m = 0, . . . , M . If each of
2496-the microlocalizers Bwm is an interior localizer, then we may compute the trace of
2497:the resulting term using the information from Theorem 4.3. Therefore, we need
2498-to massage the remaining terms in (8.1) into such a form, eliminating the cone
2499-localizers ψα from the expression. (Such a technique was previously employed in
2500-[Wun02] and in [Hil05].)
2501-   To start, we use cyclicity of the trace to ensure that Bw0 is not a cone localizer.
2502-                 1                     1
2503-Since δcone < 10   ` and each tm < 10    `, any summand in (8.1) has at least two
2504-interior localizers appearing between any pair of cone p   localizers. Thus, a√cyclic
2505-shift always suffices to ensure the outermost terms are Aj ’s rather than ψα ’s,
2506-and by reparametrizing γ we may assume the propagators are evaluated as in (8.1).
2507-   We now deal with the internal copies of the cone localizers ψα , which appear as
2508-factors
2509-                              Aj2 U(tm+1 ) ψα U(tm ) Aj1
2510-corresponding to anp internal diffraction. (There are also terms where one of the
2511-Aj is replaced by Aj and they are treated in exactly the same way.) To simplify
2512-                      t
2513-18In particular, if p ∼ q, then either p or q may be a point of the boundary.
2514-    THE DIFFRACTIVE WAVE TRACE ON MANIFOLDS WITH CONIC SINGULARITIES                  41
2515-
2516-
2517-these terms and eliminate the cone localizers ψα , we appeal to the properties built
2518-into our microlocal partition of unity. If Partition Property 1(i) holds for (q, t) ∈
2519-WF0 (Aj2 ) × {tm+1 } or (q, t) ∈ WF0 (Aj1 ) × {tm }, then we may replace ψα by the
2520-identity operator in the factor:
2521-        Aj2 U(tm+1 ) ψα U(tm ) Aj1 ≡ Aj2 U(tm+1 ) Id U(tm ) Aj1 (mod C ∞ ) .
2522-On the other hand, if both of these compositions fall under Partition Property 1(ii),
2523-then the points in the support of ψα which are diffractively related to the projections
2524-of WF0 (Aj1 ) and WF0 (Aj2 ) to the base are at distance greater than 100 1
2525-                                                                             δcone from
2526-the boundary. Then by Partition Property 2, at most one of these compositions
2527-can involve a diffractive interaction with the boundary. Suppose the U(tm ) factor
2528-only propagates within the interior. Then there exists Q ∈ Ψ0c (X ◦ ) where Q is
2529-microlocally the identity on the time-tm geodesic flowout of WF0 Aj1 . Thus
2530-       Aj2 U(tm+1 ) ψα U(tm ) Aj1 ≡ Aj2 U(tm+1 ) ψα Q U(tm ) Aj1 (mod C ∞ ) .
2531-We write
2532-    Aj2 U(tm+1 ) ψα Q U(tm ) Aj1 = Aj2 U(tm+1 + tm ) [U(−tm ) ψα Q U(tm )] Aj1
2533-and by applying the Egorov Theorem over X ◦ , we conclude [U(−tm ) ψα Q U(tm )] Aj1
2534-                                 ej in Ψ0c (X ◦ ). Moreover, its principal symbol is
2535-is a pseudodifferential operator A 1
2536-   ej = σ(Aj ) · (Gtm )∗ [σ(ψα )]. Hence, the microlocalized propagator collapses
2537-       
2538-σ A  1          1
2539-into an expression of the same form:
2540-              Aj2 U(tm+1 ) ψα U(tm ) Aj1 = Aj2 U(tm+1 ) Id U(tm ) A
2541-                                                                  ej .
2542-                                                                    2
2543-
2544-
2545-In particular, the product of the principal symbols of these expressions remains
2546-unchanged. An analogous argument holds if U(tm+1 ) is the factor propagating
2547-within the interior.
2548-   Proceeding in this fashion, we may replace (8.1) with an analogous sum
2549-       X       q                                                           q    
2550-(8.2)       Tr    Bw0 U(t − TM −1 ) BwM −1 U(tM −1 ) BwM −2 · · · Bw1 U(t1 ) Bw0
2551-                   e                e                e            e           e
2552-       w∈W
2553-
2554-in which no cone localizers appear. Thus, each of the pseudodifferential operators
2555-Bew ’s are either interior localizers Aj , modified interior localizers A
2556-   m
2557-                                                                        ej ’s having es-
2558-sentially the same properties, or copies of the identity operator Id. In particular,
2559-the principal symbols of the pseudodifferential operators in each term still sum to
2560-1 when evaluated along the geodesic, i.e.,
2561-                              −1 
2562-                           X MY        

 succeeded in 652ms:
256-Since the cone is flat, γ can be extended to a local isometry I that is defined on
257-R2 \ {(0, y), y > 0,  = ±1 }. Using I we can thus parametrize a neighbourhood
258-of (q1∗ , q2∗ ) in Cα◦ × Cα◦ by the product of two Euclidean balls in R2 the first one
259-centered at (r1∗ , 0) and the second one at (−r2∗ , 0) (in Euclidean coordinates).
260:Theorem 0.3. Let q1∗ and q2∗ be the extremities of a geometrically diffractive ge-
261-odesic of length t∗ and diffraction angle π ( = ±1). Locally near (t∗ , q1∗ , q2∗ ) in
262-(0, ∞) × Cα◦ × Cα◦ the kernel Uα can be written as the following oscillatory integral:
263-                                   Z Z
264-(0.6)    Uα (t, q1 , q2 ) = (2π)−2        eiφ (t,q1 ,q2 ,s,ω) aα, (t, q1 , q2 , s, ω) dωds
265-                                    s≥0   ω>0
266-
267-where (using I for parametrization—i.e., g (x1 , y1 ) = q1 , g (x2 , y2 ) = q2 )
268-   (1) the phase φ is defined by
269-                                   q                                           
270-                                                       p
271-        φ (t, q1 , q2 , s, ω) = ω   x21 + (y1 + s)2 + x2 2 + (y2 + s)2 − t ,
272-
273-    (2) the amplitude aα, is a classical symbol that is smooth in (t, q1 , q2 , s) and
274-        of order 1 in ω so that we have
275-                               X
276-                        aα, ∼    aα,,1−k (t, q1 , q2 , s) ω 1−k .
277-                                 k≥0
278-
279-    (3) In polar coordinates, we have at leading order
280-                                               Sα (θ1 − θ2 ) h               i
281-         aα, (q1 , q2 , s = 0, ω) = −2πi ·              1 · sin θ1 + sin θ2 · ω.
282-                                                 (r1 r2 ) 2
283-        where Sα is the (absolute) scattering matrix for the cone Cα . An explicit
284-        expression for Sα is given by (B.11).
285-   From this expression we deduce the following corollary.
286-Theorem 0.4. The half-wave propagator Uα (t) on the Euclidean cone Cα is in
287-the Melrose-Uhlmann class I m (ΛD        G
288-                                    + , Λ+ ) of singular Fourier Integral operators. The
289-order m is equal to 0 if t is regarded as a parameter, or −1/4 if t is regarded as a
290-‘spatial’ variable. Similarly, the sine propagator W(t) on the Euclidean cone Cα is
291-in the Melrose-Uhlmann class I m−1 (ΛD , ΛG ) of singular Fourier Integral operators.
292-6                    G.A. FORD, A. HASSELL, AND L. HILLAIRET
293-
294-
295-   It can be noted that elements of this class are standard FIOs away from the
296-intersection Σ so that this theorem doesn’t say anything new away from Σ. On
297-the other hand, although the explicit expression of the propagator was already
298-known near Σ, the fact that it belonged to the Melrose-Uhlmann class was not. It
299-is also worth remarking that it may be possible to obtain the latter theorem by
300-some brute computations starting from the explicit expression of the propagator.
301-We propose a different method, the ‘moving conical point’ method, that exploits
302-geometric features of wave propagation on cones. It has the advantage that the
303-parameter s in (0.6) then has geometric significance: it is the distance by which
304-the conical point is shifted.
305-Remark 0.5. It is actually convenient to use the Riemannian metric to identify
306-functions and half-densities. This amounts to multiply the oscillatory integral rep-
307-                                          1                1
308-resentation by the half-density |dq 0 dq| 2 or |dtdq 0 dq| 2 .
309-Remark 0.6. Recall (or see Section 1) that in the Melrose-Uhlmann calculus, the
310-order of the distribution on the first Lagrangian ΛD is 21 -order less than on the
311-second, ΛG . This allows to recover the fact that the diffracted wave is 12 -order
312-smoother (in a Sobolev sense) than the direct wave (in two dimensions).
313-   The oscillatory integral representation of the preceding theorem has several in-
314-teresting applications mainly because it allows one to compute simply the wave
315-propagator on an ESCS when microlocalized near a geodesic with several geometric
316-diffractions. We will illustrate this by obtaining, for a geodesic with two geometric
317-diffractions in a row an oscillatory integral representation that fits into the class
318-of singular FIO that is constructed in [MU79, Sections 7–10] and associated with
319-a system of four intersecting Lagrangians. More precisely, consider a geodesic of
320-length t between q and q 0 with two geometric diffractions at p1 and p2 . There are
321-four types of nearby geodesics:
322-     (1) non-diffractive geodesics;
323-     (2) geodesics that are diffractive at p1 but not at p2 ;
324-     (3) non-diffractive geodesics at p1 that diffract at p2 ; and
325-     (4) geodesics that diffracts at p1 and p2 .
--
1454-sine wave kernel on the cone of angle ∞. Because of this, the wave kernels on two
1455-different cones Cα1 and Cα2 are closely related. We use this fact, together with our
1456-complete understanding of the case α = 4π from Section 2, to prove the following
1457-theorem for any cone.
1458:Theorem 3.1. The Schwartz kernel E of the sine propagator W(t) on the Eu-
1459-clidean cone Cα is an intersecting Lagrangian distribution of class
1460-                              1       5    1
1461-                    (r1 r2 )− 2 · I − 4 ,− 2 R × Cα◦ × Cα◦ ; ΛD , ΛG .
1462-                                                                    
1463-
1464-3.1. Friedlander’s construction of the wave propagator. To start our study
1465-of the sine propagator near the singular set Σ, we recall Friedlander’s construction
1466-of the Schwartz kernel of W(t) from [Fri81].
1467-   Let G(y, z) be the L1loc -function on R2(y,z) given by
1468-                    
1469-                    
1470-                     H(y + cos(z)) H(π − |z|),                               y<1
1471-                    
1472-                def
1473-(3.2) G(y, z) =
1474-                                       π−z
1475-                                                                     
1476-                        1                                       π+z
1477-                      −      arctan                + arctan                 , y > 1.
1478-                    
1479-                    
1480-                        π            arccosh(y)               arccosh(y)
1481-                    
1482-
1483-Form its periodization with respect to the map
1484-                          R2 3 (y, z) 7−→ (y, z + α) ∈ R2 ,
1485-and denote the resulting function by Gα (y, z); concretely,
1486-                                      X
1487-                          Gα (y, z) =    G(y, z + α · k).
1488-                                       k∈Z
1489-                                                           
1490-We may thus view
1491-                Gα (y, z) ◦as a function      on R × R αZ . Now, define the operator
1492-A : R × R αZ −→ R × Cα × Cα◦ as the composite A = A3 A2 A1 , where
1493-               1
1494-     • A1 = ∂y 2 is half-derivation in the y-variable, that is, the composition of
1495-       differentiation in y with the fractional integral operator with kernel given
1496-                      1
1497-       by |y − y 0 |− 2 ;
1498-     • A2 = F ∗ is pullback by the map
1499-                                               t2 − r12 − r22
1500-                                                                          
1501-               F (t, r1 , θ1 ; r2 , θ2 ) = y =                , z = θ1 − θ2 ;
1502-                                                  2r1 r2
1503-     • and A3 is multiplication by the factor 2π√12r r .
1504-                                                      1 2
1505-
1506-Proposition 3.2 ([Fri81, Hil05]). The operator A is a Fourier integral operator
1507-associated to the Lagrangian relation
1508-                                  t2 − r12 − r22
1509-                                                               
1510-                      def
1511-(3.3)             ΛF = N ∗ y =                   and z = θ1 − θ2 ,
1512-                                      2r1 r2
1513-and the Friedlander distribution AGα on Rt × Cα◦ × Cα◦ is well-defined and equal to
1514-the Schwartz kernel of the sine propagator, E.
1515-                            WAVE PROPAGATION ON AN ESCS. I                               27
1516-
1517-
1518-   The important feature of Friedlander’s construction for us is the ease with which
1519-it decomposes E into pieces which are either associated to the geometric wave, the
1520-diffracted wave, or their intersection Σ. We use this to show the structure of E
1521-near Σ is the same (up to a purely diffractive term) for all cone angles α.
1522-Proposition 3.3. Let Cα1 and Cα2 be two Euclidean cones. There are isometric
1523-neighborhoods V1± ⊆ Rt × Cα◦ 1 × Cα◦ 1 and V2± ⊆ Rt × Cα◦ 2 × Cα◦ 2 of the set
--
1583-
1584-
1585-by the above, and we may recover the result for Eα by restricting to a single period
1586-of length α in the angular variables.                                              
1587:Proof of Theorem 3.1. Theorem 3.1 follows immediately from Proposition 2.8 and
1588-Proposition 3.3.                                                             
1589-                                                                      h   √ i
1590-                                                                  def
1591-   We conclude the microlocal structure of the half-wave kernel U = K e−it ∆
1592-as a corollary of this result.
1593-                                                                                  √
1594-                                                                           def
1595:Corollary 3.4. The Schwartz kernel U of the half-wave group U(t) = e−it ∆ on
1596-R × Cα◦ × Cα◦ is an intersecting Lagrangian distribution in the class
1597-                         −1 −1       1
1598-                       r1 2 r2 2 I − 4 R × Cα◦ × Cα◦ ; ΛD    G
1599-                                                               
1600-                                                        + , Λ+ ,
1601-
1602-where (ΛD     G                                                           D   G
1603-         ± , Λ± ) is the forward/backward part of the intersecting pair (Λ , Λ ), i.e.,
1604-                                  D   G                  ∗ ◦      ∗ ◦
1605-the pair given by intersecting (Λ , Λ ) with {(t, τ ) × T Cα × T Cα : ∓τ > 0}.
1606-                                                                               −5/4
1607-Proof. We know from Theorem 3.1 that W, the sine kernel, is in the   √ class I      (R×
1608-  ◦      ◦  D   G
1609-Cα × Cα ; Λ , Λ ). By taking a derivative in t, we find that cos t ∆ is in the class
1610-I −1/4 (R × Cα × Cα ; ΛD , ΛG ). We can write
1611-                                 √      1  −it√∆       √ 
1612-                            cos t ∆ =      e       + eit ∆ .
1613-                                        2
1614-           √
1615-        ∓it ∆
1616-                                                      √
1617-Since e       is annihilated by the operator (Dt ± ∆), which has symbol τ √± |ξ|,
1618-we see that its wavefront set √   is contained in {∓τ > 0}. Therefore, e∓it ∆ is
1619-microlocally identical to 2 cos t ∆ on ΛD                                   D
1620-                                           ± , and microlocally trivial on Λ∓ .       
1621:Remark 3.5. In [Hil05], a similar argument is used to pass from the sine kernel
1622-to the half-wave kernel but the factor of 2 has been incorrectly omitted.
1623-Example 3.6. Starting from expression (2.26), this procedure yields the following
1624-expression. On the cone of angle 4π, for θ1 close to π and θ2 close to 0 we have:
1625-                          Z ∞Z ∞                         θ1 (s)+θ2 (s) 
1626-                      −i           iφ(t,q1 ,q2 ,s,ω) sin
1627-                                                                                        1
1628-                                                               2
1629- U4π (t, q1 , q2 )m ∼            e                                  21 · ω dsdω dq1 dq2 ,
1630-                                                                                        2
1631-
1632-                      4π 2 0  0                        r (s)r (s)
1633-                                                      1    2
1634-                                   ∞
1635-(where ∼ means equal modulo C ) in which φ, rj (s), θj (s) are defined as in (2.26).
1636-Remark 3.7. We emphasize that the novelty in Theorem 3.1 is the precise determi-
1637-nation of the structure of the wave kernel near the singular set Σ, the intersection
1638-between ΛG and ΛD . Indeed, the Lagrangian structure of the wave kernel near
1639-ΛG \ ΛD (where the cone point plays no role, due to finite speed of propagation)
1640-follows from classical work of Hörmander [Hör68] (also together with Duistermaat
1641-[DH72]). On the other hand, on metric cones (of any dimension), Cheeger and
1642-Taylor showed that the wavefront set of the wave kernel is contained in ΛG ∪ ΛD
1643-and showed the Lagrangian structure of the wave kernel near ΛD \ ΛG [CT82a, Sec-
1644-tion 2], [CT82b, Section 5]. More generally, on spaces with cone-like singularities,
1645-Melrose and Wunsch [MW04] proved that the wavefront set of the wave kernel is
1646-contained in ΛG ∪ ΛD ; morover, they also showed that the diffractive singularity
1647-is (n − 1)/2-order more regular than the geometric singularity. Notice that this
1648-difference in order agrees with our results, since for an intersecting Lagrangian dis-
1649-tribution, the order on Λ0 (here, the diffractive Lagrangian) is always smaller than
1650-the order on Λ1 (here, the geometric Lagrangian) by 21 . This also shows that our
1651-                              WAVE PROPAGATION ON AN ESCS. I                                        29
1652-
1653-
1654-result is restricted to dimension 2: in higher dimensions, it cannot be true that
1655-the wave kernel on a cone is in the Melrose-Uhlmann calculus. In the latter case it
1656-would be interesting to know whether the kernel lies in the class of distributions that
1657-are constructed in [GU81] and that generalize the Melrose-Uhlmann construction.
1658:3.2. Proof of Theorem 0.3. Let us first consider the case of a diffractive geodesic
1659-of length t∗ joining q2∗ to q1∗ with a diffraction angle of π.
1660-Remark 3.8. It may seem peculiar to use q2 as the starting point and q1 as the
1661-final point of the geodesic, but this is coherent with searching for an expression for
1662-U (t, q1 , q2 ).
1663-   We can use a Euclidean system of coordinates such that
1664-       • q2∗ corresponds to (−r2∗ , 0),
1665-       • the geodesic corresponds to the horizontal line starting from (−r2∗ , 0).
1666-This Euclidean coordinate system can be uniquely extended to a local isometry4
1667-from R2 \ {(0, y), y > 0} into Cα . We will freely use this local isometry to identify
1668-points (q1 , q2 ) in a neighbourhood of (q1∗ , q2∗ ) with their preimages in R2 .
1669-   The point q1∗ corresponds to (r1∗ , 0) in this system of Euclidean coordinates. The
1670-geodesic between q2 and q1 is horizontal and it can be seen that it is geometrically
1671-diffractive with angle +π since it is the limit of horizontal geodesics approaching
1672-from below. For s ≥ 0, we denote by p+ (s) the point with coordinates (0, −s) in
1673-this Euclidean system and we set
1674-                                         h                              i
1675-                                     def
1676-              φ+ (t, q1 , q2 , s, ω) = q2 − p+ (s) + q1 − p+ (s) − t · ω,
1677-
1678-where q − q 0 denotes the Euclidean distance in R2 .
1679-   When the angle of diffraction is −π we can proceed similarly. The diffractive
1680-geodesic is now the limit of horizontal geodesics from above and the cut is now
1681-                                        def
1682-{(0, y), y < 0}. We then define p− (s) = (0, s) and
1683-                                     h                          i
1684-                                 def
1685-                φ− (t, q1 , q2 ) = q2 − p− (s) + q1 − p− (s) − t · ω
1686-
1687-Lemma 3.9. In either situation, locally near (t∗ , q1∗ , q2∗ ) ∈ R × Cα◦ × Cα◦ , φ± is a
1688-phase function for the intersecting pair (ΛG    D
1689-                                           + , Λ+ ).
1690-
1691-   According to corollary 3.4 and to section 1 there exists a symbol aα such that,
1692-locally near (t∗ , q1∗ , q2∗ ), we have the expression
1693-                              Z    Z                                                                1
1694-                          −2
1695- Uα (t, q1 , q2 ) = (2π)                 eiφ± (t,q1 ,q2 ,s,ω) aα,± (t, q1 , q2 , s, ω) dsdω dq1 dq2 2 .
1696-                              s≥0   ω>0
1697-
1698-Moreover, aα,± has an asymptotic expansion of the form
1699-                            X
1700-(3.5)                  aα ∼     aα,±,1−k (q1 , q2 , s) ω 1−k .
1701-                                     k≥0
1702-
1703-   The only thing left to prove is the relation with the geometric theory of diffrac-
1704-tion. This is done by computing the leading amplitude of Uα near the diffracted
1705-front and away from Σ, and comparing it with Proposition B.1 in the Appendix.
1706-
1707-4If α > 2π this isometry is actually one-to-one onto its range.
1708-30                        G.A. FORD, A. HASSELL, AND L. HILLAIRET
1709-
1710-
1711-   Starting from the preceding expression and using the methods and results of
1712-section 1, the leading term on the diffracted front is given by
1713-                                                          aα,±,1 (q1 , q2 , 0)ω
1714-                             Z                                                                1
1715-  Uα (t, q1 , q2 ) ∼ −(2π)−2       eiφ± (t,q1 ,q2 ,0,ω)                            dω dq1 dq2 2 .
1716-                              ω>0                       i∂s φ± (t, q1 , q2 , 0, ω)
1717-                                                                         
1718-   We compute ∂s φ± (t, q1 , q2 , s = 0, ω) = ± sin θ1 + sin θ2 ω, and compare with
1719-equation B.13. We obtain
1720-
1721-                        aα,±,1 (q1 , q2 , s = 0)              1
1722-                    −                          = 2π(r1 r2 )− 2 Sα (θ1 − θ2 )
1723-                        ±i sin θ1 + sin θ2
1724-so that finally
1725-                                                     Sα (θ1 − θ2 )                
1726-(3.6)      aα,±,1 (t, q1 , q2 , s = 0, ω) ∼ ∓2πi ·              1 · sin θ1 + sin θ2 · ω.
1727-                                                        r1 r2 ) 2
1728:This is the last statement in Theorem 0.3.
1729-Remark 3.10. This formula actually gives a way of computing Sα if we know the
1730-symbol in the Melrose-Uhlmann representation. For instance, starting from the
1731-formula in example 3.6 for the propagator near a diffractive geodesic with an angle
1732-−π on a cone of angle 4π we derive
1733-                                                                              
1734-                                                      −1        θ1 (s) + θ2 (s)
1735-             a4π,−,1 (q1 , q2 , s) = −i (r1 (s)r2 (s)) 2 sin
1736-                                                                       2
1737-The preceding formula thus yields
1738-
1739-                                      −2π             −i
1740-                                                                                  
1741-                                                                   θ1 (0) + θ2 (0)
1742-           S4π (θ1 − θ2 ) =                         ·     · sin
1743-                              −i (sin θ1 + sin θ2 ) 4π 2                  2
1744-                                       1
1745-                                                   
1746-                              −1 sin 2 (θ1 + θ2 )
1747-                          =
1748-                              2π (sin θ1 + sin θ2 )
1749-                              −1        θ1 − θ2 −1
1750-                          =         cos                .
1751-                              4π             2
1752-This agrees with the formula (B.12) in Appendix B.
1753-Remark 3.11. It is interesting to note that aα,±,1 (q1 , q2 , s = 0, ω) is actually a
1754-regularization of the symbol on the diffracted front. The latter blows up when
1755-approaching the intersection and this formula gives an effective way of regularizing
1756-the contribution of a diffractive geodesic when the diffraction angle approaches ±π
1757-(compare with the approach of [BPS00]).
1758-
1759-          4. The wave kernel after two geometric diffractions
1760-   Theorem 0.3 can be used to understand the half-wave propagator on a ESCS
1761-after microlocalization along a particular diffractive geodesic. We will now present
1762-two applications of this method. A systematic study leading to a better knowledge
1763-of wave-invariants of a ESCS will be done elsewhere.
1764-   Now that we have the basic structure of the half-wave kernel on the cone Cα ,
1765-we next determine the structure of the kernel after two diffractions on a Euclidean
1766-surface with conic singularities (ESCS). While one could continue to calculate the
1767-structure for an arbitrary number of diffractions and any kind of diffraction, we
1768-will focus on two geometric diffractions since this is the first case for which our
1769-approach yields a significant improvment on the existing literature.
1770-                             WAVE PROPAGATION ON AN ESCS. I                             31
1771-
1772-
1773-   Let X be an ESCS as described in the Section 0, and let q1∗ and q2∗ be two points
1774-in X with a geodesic γ of length t∗ > 0 between them. Denote also by ξi∗ the
1775-covector in Tq∗i∗ X of the bicharacteristics that projects onto γ.
1776-   Our aim is to find an oscillatory integral representation of the Schwartz kernel
1777-of the operator
1778-
1779-                                          A1 U(t) A2 ,
1780-
1781-                                                                                 √
1782-                                                                         def
1783-where Ai ∈ Ψ0 (Σ◦ ) is microlocalizing near (qi∗ , ξi∗ ) and U(t) = e−it ∆ is the half-
1784-wave kernel at time t with t close to t∗ .
1785-    In order to fix notations we assume the following. The geodesic starts at q2∗ then
1786-hits a cone point p2 then a cone point p1 and finally ends at q1∗ . We denote by a
1787-the distance (along this geodesic) from q2∗ to p∗2 , by b the distance between p2 and
1788-p1 and by c = t∗ − (a + b) the distance from p1 to q1∗ . Moreover, we suppose that
1789-this geodesic passes geometrically through both two cone points p2 and p1 ; i.e., γ
1790-is locally a limit of non-diffractive geodesics.
1791-    Every geodesic with only one diffraction, which is geometric, is a limit of non-
1792-diffractive geodesics. For a general diffractive geodesic with several geometric
1793-diffractions, it may happen that, locally, the geodesic is a limit of non-diffractive

 succeeded in 765ms:
139-the limiting fractal Γ . Our Lemma 2.5, which applies in such cases (and is proved
140-in slightly more generality than we need for the results in §5, anticipating wider
141-application) can be seen as a replacement in this circumstance for the standard Céa
142-lemma and its generalisation to compact perturbations (see, e.g. [73, Thms. 8.10,
143-8.11]).
144:  2 Mosco convergence (Definition 2.2 below) is a standard notion in the study of variational
145-
146-inequalities, closely related to Gamma convergence. Introduced by U. Mosco in [58] (almost
147-exactly 50 years ago), it has been applied by a number of authors to the study of PDEs on
148-sequences of domains, see e.g. [5, 15, 34, 57] and the references therein. It has been mainly
149-used (e.g. the references just cited) in relation to convergence at a continuous rather than a
150-discrete level (i.e. in the context of mathematical analysis rather than numerical analysis).
151-But it is also relevant to proving convergence of numerical methods, as was illustrated already
152-in [59, Chapt. 3] in the context of numerical methods for variational inequalities.
153-4                                                         Simon N. Chandler-Wilde et al.
154-
155-
156-    While our main results, Theorems 5.2 and 5.3, are quite general in terms of
157-geometry of the screen Γ and its approximating prefractal sequence, we pay partic-
158-ular attention in our theory, examples, and numerical simulations to cases where Γ
159-(or the boundary of Γ ) is the fixed point of an iterated function system (IFS) (e.g.
160-Corollaries 4.6 and 5.8). In particular our examples in §6 and §7 include the cases
161-where Γ is (when n = 2) a Cantor set and (when n = 3) a Cantor dust, the Sier-
162-pinski triangle, or the interior of a Koch snowflake. These are cases where the BIEs
163-we wish to solve are posed either on fractal sets or on rough domains with fractal
164-boundaries. Unsurprisingly, subtle and interesting properties of fractional Sobolev
165-spaces and integral operators on rough sets, explored recently in [17, 25, 28, 29, 45],
166-are crucial to our arguments throughout.
167-    A novel feature of our BEM and its analysis is that convergence can be achieved
168-in regimes where each boundary element contains many disjoint components of a
169-prefractal (e.g. Corollary 5.8(ii) and Figure 1). To justify this we need an extension,
170-that applies in such cases, of standard piecewise constant approximation theory
171-in scales of Sobolev spaces with explicit constants. We supply this in Lemma A.1.
172-
173-Applications and motivations. Wave scattering by fractal structures is relevant for
174-numerous applications, since fractals provide a natural mathematical framework
175-for modelling the multiscale roughness of many natural and man-made scatter-
176-ers. We highlight in particular the propagation of acoustic and electromagnetic
177-waves in dendritic structures like the human lung in medical science [1, 51], and
178-the scattering of electromagnetic waves by snowflakes, ice crystals and other at-
179-mospheric particles in climate science [9, 22, 72, 78]. But particularly close to the
180-fractal screen scattering problems that we focus on in this paper are configura-
181-tions arising in the design of fractal antennas for electromagnetic wave transmis-
182-sion/reception (see e.g. [39,65,81]) and fractal piezoelectric ultrasound transducers
183-(see e.g. [2, 3, 38, 61]) (fractal structures being attractive in these contexts because
184-of the possibility of wideband performance), and configurations that arise in the
185-study of fractal aperture problems in laser physics [30, 47, 50, 79]. The current
186-study into acoustic scattering by fractal screens represents a first step towards
187-the rigorous numerical analysis of integral equation methods for the study of such
188-challenging problems involving fractal scatterers.
189-
190-Related literature. One of the first studies of wave scattering by fractals appears to
191-be M. Berry’s 1979 paper [12] on scattering by “random phase screens”, in which
192-Berry coins the term “diffractal” to describe waves that have undergone inter-
193-actions with fractal structures. The difficult problem of studying high frequency
194-asymptotics for fractal scattering problems was investigated by Sleeman and Hua
195-in [48, 70]. Concerning the study of PDE problems on fractal domains more gen-
196-erally, U. Mosco notes in [60] that “. . . introducing fractal constructions into the
197-classic theory of PDEs opens a vast new field of study, both theoretically and nu-
198-merically”, but also that “this new field has been only scratched”. In addition to
199-papers cited above, research that has started to explore this field of study includes
--
333-definition of Mosco convergence is precisely the notion of set convergence for con-
334-vex sets introduced in [58, Definition 1.1], except that we specialise here from the
335-general Banach space setting to the Hilbert space case, and our convex sets are
336-specifically closed linear subspaces (as, for example, in [57]).
337-
338:Definition 2.2 (Mosco convergence). Let W and Wj , for j ∈ N, be closed sub-
339-spaces of a Hilbert space H. We say that Wj converges in the Mosco sense, or
340-                                         M
341-Mosco-converges, to W (written Wj −→ W ) if the following conditions hold:
342-
343- (i) For every w ∈ W and j ∈ N there exists wj ∈ Wj such that kwj − wkH → 0.
344-(ii) If (Wjm ) is a subsequence of (Wj ), wm ∈ Wjm , for m ∈ N, and wm * w as
345-     m → ∞, then w ∈ W .
346-
347-    Two simple cases in which Mosco convergence holds [58, Lems. 1.2 and 1.3] are
348-
349-                                                       ∞
350-                                                       [
351-                    W1 ⊂ W2 ⊂ · · · ,    with    W =         Wj ,   and         (4)
352-                                                       j=1
353-                                                       ∞
354-                                                       \
355-                     W1 ⊃ W2 ⊃ · · ·     with    W =         Wj .               (5)
356-                                                       j=1
357-
358-
359:The following “sandwich lemma” is a trivial consequence of Definition 2.2.
360-
361-Lemma 2.3. If Wj+ , Wj− and Wj are closed subspaces of H satisfying Wj− ⊂
362-Wj ⊂ Wj+ for each j ∈ N, and both Wj+ and Wj− Mosco-converge to some closed
363-subspace W of H, then Wj also Mosco-converges to W .
364-
365-    The following lemma will also be useful. Again the proof is straightforward.
366-8                                                           Simon N. Chandler-Wilde et al.
367-
368-                                                                                 M
369-Lemma 2.4. Let Wj and W be closed subspaces of H. To prove that Wj −→ W it
370-                                                        f ⊂ W such that for every
371-suffices to show that (i) there exists a dense subspace W
372-w ∈ W and j ∈ N there exists wj ∈ Wj such that kwj − wkH → 0, and (ii) there
373-      f
374-exists a sequence of closed subspaces Wj+ of H such that Wj ⊂ Wj+ for all j ∈ N
375-          M
376-and Wj+ −→ W .
377-    Mosco convergence was introduced to study convergence of approximate solu-
378-tions to variational inequalities. The following lemma, which applies to variational
379-equalities, appears to be new, but its proof, if specialised to the coercive case, has
380-something of the flavour of the original arguments of Mosco [58, Thm. A and its
381-Corollary]. Indeed, in the case that H is a real Hilbert space and a is coercive, this
382-lemma is a corollary of the results in [58], since variational inequalities on linear
383-subspaces of real Hilbert spaces are in fact equalities.
384:Lemma 2.5. Let W ⊂ H and Wj ⊂ H, for j ∈ N, be closed subspaces such
385-that Wj Mosco-converges to W as j → ∞. Let a be compactly perturbed coercive
386-and invertible on W . Then there exists J ∈ N such that a is uniformly invertible
387-on Wj for j ≥ J. Further, if, for some f ∈ H, uW denotes the solution to (2)
388-and, for j ≥ J, uWj denotes the solution to (2) with W replaced by Wj , then
389-kuWj − uW kH → 0 as j → ∞.
390-
391-Proof. We show first that, for some J ∈ N, a is uniformly invertible on Wj for
392-j ≥ J. Suppose first that a is not invertible on Wj for all sufficiently large j, in
393-which case neither is it injective on Wj . Then there exists a subsequence of (Wj ),
394-which we will denote again by (Wj ), and vj ∈ Wj with kvj kH = 1, such that
395-
396-                               a(vj , v) = 0,    v ∈ Wj .                             (6)
397-
398-If on the other hand a is invertible on Wj for all sufficiently large j but is not
399-uniformly invertible then there exists a subsequence of (Wj ), which we will denote
400-again by (Wj ), and vj ∈ Wj with kvj kH = 1 such that
401-
402-                            sup         |a(vj , v)| → 0 as j → ∞.                     (7)
403-                       v∈Wj , kvkH =1
404-
405-
406-In both of these cases as kvj kH = 1 is bounded we can extract a subsequence that
407-is weakly convergent to some v ∈ H. Denoting the subsequence again by (vj ), we
408:have that vj ∈ Wj and v ∈ W by (ii) in Definition 2.2. Further, by (i) in Definition
409-2.2, for all w ∈ W , there exists a sequence (wj ) ⊂ H with wj ∈ Wj such that
410-kwj − wkH → 0. Thus, and by (6) or (7),
411-
412-               a(vj , w) = a(vj , wj ) + a(vj , w − wj ) → 0 as j → ∞.
413-
414-But also a(vj , w) → a(v, w). Thus a(v, w) = 0 for all w ∈ W , so that v = 0 as a is
415-invertible on W . So vj * v = 0 and, by (6) or (7), a(vj , vj ) → 0. Further, recalling
416-that a = a0 + a1 with a0 coercive and a1 compact, we have also a1 (vj , vj ) → 0 as
417-a1 is compact. But this implies that a0 (vj , vj ) → 0, which contradicts that a0 is
418-coercive. Thus, for some J ∈ N, a is invertible on Wj for j ≥ J and is uniformly
419-bounded.
420-    Thus, for j ≥ J, uWj is well-defined and (uWj )∞  j=J is bounded and so has a
421-weakly convergent subsequence, converging to a limit u∗ , and u∗ ∈ W by (ii) in
422-Boundary element methods for acoustic scattering by fractal screens                  9
423-
424-
425:Definition 2.2. Further, by (i) in Definition 2.2, for all w ∈ W there exists wj ∈ Wj
426-such that kwj − wkH → 0, and (2) gives
427-
428-a(uW , w) = hf, wi = hf, w − wj i + hf, wj i = hf, w − wj i + a(uWj , wj ) → a(u∗ , w),
429-
430-as j → ∞ through that subsequence. Thus a(uW , w) = a(u∗ , w), for all w ∈ W ,
431-so that u∗ = uW by the invertibility of a on W . By the same argument every
432-subsequence of (uWj )∞
433-                     j=J has a subsequence converging weakly to uW , so that
434-(uWj )∞
435-      j=J converges weakly to uW . Finally, we see that
436-
437-   a(uWj − uW , uWj − uW ) = hf, uWj i − a(uWj , uW ) − a(uW , uWj − uW ) → 0
438-
439-as j → ∞, by the weak convergence of (uWj )∞   j=J and (2). Since a1 is compact,
440-a1 (uWj − uW , uWj − uW ) → 0, so that also a0 (uWj − uW , uWj − uW ) → 0. Since
441-a0 is coercive it follows that uWj → uW .
442-
443:Remark 2.6. The statement of Lemma 2.5 can be strengthened if additional as-
444-sumptions are made on a, (Wj )∞
445-                              j=1 and W .
446-
447-  (i) If a is coercive then one can take J = 1 (since a coercive sesquilinear form
448-      is automatically invertible on every subspace). In the special case when (5)
449-      holds, this was noted already in [29, Lem. 2.4].
450: (ii) If Wj ⊂ W for each j ∈ N then (ii) in Definition 2.2 holds automatically and
451-      quasi-optimality holds asymptotically [73, Thms. 8.10-11], meaning that, for
452-      some M > 0 and J ∈ N, a is invertible on Wj for j ≥ J, and
453-
454-                    kuWj − uW kH ≤ M       inf    kuW − wj kH ,       for j ≥ J.   (8)
455-                                         wj ∈Wj
456-
457-      Furthermore, if a is coercive then, by Céa’s lemma, (8) holds with J = 1 and
458-      M = C/α, where C and α are the continuity and coercivity constants for a.
459-   The following lemma [24, Theorem 2] (and see [34, Proposition 9.4]) makes
460-                M
461-clear that Wj −→ W is necessary for the convergence in Lemma 2.5 to hold.
462-Lemma 2.7. Suppose that W ⊂ H and Wj ⊂ H, for j ∈ N, are closed subspaces,
463-and that a is invertible on W and, for some J ∈ N, on Wj for j ≥ J. Suppose also
464-that kuWj − uW kH → 0 as j → ∞, for every f ∈ H, where uW and uWj are as
465-                                     M
466:defined in Lemma 2.5. Then Wj −→ W as j → ∞.
467-
468-
469-2.4 Sobolev spaces and trace operators
470-
471-Our notation follows that of [56] and [29]. Let m ∈ N. For a subset E ⊂ Rm we
472-denote its complement E c := Rm \ E, its closure E and its interior E ◦ . We denote
473-the Hausdorff (fractal) dimension of E by dimH E (see, e.g., [76, §I.2]). We say that
474-a non-empty closed set F ⊂ Rm is a d-set for some 0 ≤ d ≤ m, if it is “uniformly
475-d-dimensional”, more precisely if there exist c1 , c2 > 0 such that
476-
477-               c1 rd ≤ Hd Br (x) ∩ F ≤ c2 rd , x ∈ F, 0 < r ≤ 1,
478-                                      
479-
480-
481-where Br (x) is the closed ball of radius r with centre at x and Hd denotes the
482-d-dimensional Hausdorff measure on Rm [76, §I.3]. We say that a non-empty open
483-10                                                                 Simon N. Chandler-Wilde et al.
484-
485-
486-set Ω ⊂ Rm is C 0 (respectively Lipschitz) if its boundary ∂Ω can at each point be
487-locally represented as the graph (suitably rotated) of a C 0 (respectively Lipschitz)
488-function from Rm−1 to R, with Ω lying only on one side of ∂Ω. For a more detailed
489-definition see, e.g., [41, Defn 1.2.1.1]. For m = 1 these definitions coincide: we
490-interpret them both to mean that Ω is a countable union of open intervals whose
491-closures are disjoint and whose endpoints have no limit points.
492-    For s ∈ R, let H s (Rm ) denote the Hilbert space of tempered       distributions
493-whose Fourier transforms (defined for ξ ∈ Rm as û(ξ) := (2π)1m/2 Rm e−iξ·x u(x) dx
494-                                                                     R
495-
496-in the case that u ∈ C0∞ (Rm )) are locally integrable with
497-                                     Z
498-                    kuk2H s (Rm ) :=   (1 + |ξ|2 )s |û(ξ)|2 dξ < ∞.
499-                                      Rm
500-
501-In particular, H 0 (Rm ) = L2 (Rm ) with equal norms. For the dual space of H s (Rm )
502-we have the unitary realisation (H s (Rm ))∗ ∼    = H −s (Rm ), with duality pairing
503-                                                   Z
504-                     hu, viH −s (Rm )×H s (Rm ) :=     û(ξ)v̂(ξ) dξ,                (9)
505-                                                         Rm
506-
507-which coincides with the L2 (Rm ) inner product when both u and v are in L2 (Rm ).
508-   Given a closed set F ⊂ Rm , we define
509-
510-                        HFs := {u ∈ H s (Rm ) : supp u ⊂ F },
511-
512-and given a non-empty open set Ω ⊂ Rm , we define
513-                                                           s   m
514-                              e s (Ω) := C ∞ (Ω)H (R ) ,
515-                              H           0
516-
517-the closure of C0∞ (Ω) in H s (Rm ). Clearly H
518-                                             e s (Ω) ⊂ H s , and when Ω is sufficiently
519-                                                        Ω
520-                         s          s
521-regular it holds that H (Ω) = HΩ (see Proposition 3.4 for results relevant to the

exec
/bin/bash -lc "curl -fsSL https://arxiv.org/pdf/1411.6913v3 | pdftotext -layout - - | rg -n -A 46 -B 2 '"'^Theorem 3'"\\.5\\.|"'^Lemma 6'"\\.1\\.|"'^Theorem 4'"\\.3\\.'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
exec
/bin/bash -lc "curl -fsSL https://arxiv.org/pdf/1505.01043v1 | pdftotext -layout - - | rg -n -A 36 -B 2 '"'^Theorem 0'"\\.3\\.|"'^Theorem 3'"\\.1\\.|"'^Corollary 3'"\\.4\\.|"'^Remark 3'"\\.5\\.'" in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 483ms:
258-of (q1∗ , q2∗ ) in Cα◦ × Cα◦ by the product of two Euclidean balls in R2 the first one
259-centered at (r1∗ , 0) and the second one at (−r2∗ , 0) (in Euclidean coordinates).
260:Theorem 0.3. Let q1∗ and q2∗ be the extremities of a geometrically diffractive ge-
261-odesic of length t∗ and diffraction angle π ( = ±1). Locally near (t∗ , q1∗ , q2∗ ) in
262-(0, ∞) × Cα◦ × Cα◦ the kernel Uα can be written as the following oscillatory integral:
263-                                   Z Z
264-(0.6)    Uα (t, q1 , q2 ) = (2π)−2        eiφ (t,q1 ,q2 ,s,ω) aα, (t, q1 , q2 , s, ω) dωds
265-                                    s≥0   ω>0
266-
267-where (using I for parametrization—i.e., g (x1 , y1 ) = q1 , g (x2 , y2 ) = q2 )
268-   (1) the phase φ is defined by
269-                                   q                                           
270-                                                       p
271-        φ (t, q1 , q2 , s, ω) = ω   x21 + (y1 + s)2 + x2 2 + (y2 + s)2 − t ,
272-
273-    (2) the amplitude aα, is a classical symbol that is smooth in (t, q1 , q2 , s) and
274-        of order 1 in ω so that we have
275-                               X
276-                        aα, ∼    aα,,1−k (t, q1 , q2 , s) ω 1−k .
277-                                 k≥0
278-
279-    (3) In polar coordinates, we have at leading order
280-                                               Sα (θ1 − θ2 ) h               i
281-         aα, (q1 , q2 , s = 0, ω) = −2πi ·              1 · sin θ1 + sin θ2 · ω.
282-                                                 (r1 r2 ) 2
283-        where Sα is the (absolute) scattering matrix for the cone Cα . An explicit
284-        expression for Sα is given by (B.11).
285-   From this expression we deduce the following corollary.
286-Theorem 0.4. The half-wave propagator Uα (t) on the Euclidean cone Cα is in
287-the Melrose-Uhlmann class I m (ΛD        G
288-                                    + , Λ+ ) of singular Fourier Integral operators. The
289-order m is equal to 0 if t is regarded as a parameter, or −1/4 if t is regarded as a
290-‘spatial’ variable. Similarly, the sine propagator W(t) on the Euclidean cone Cα is
291-in the Melrose-Uhlmann class I m−1 (ΛD , ΛG ) of singular Fourier Integral operators.
292-6                    G.A. FORD, A. HASSELL, AND L. HILLAIRET
293-
294-
295-   It can be noted that elements of this class are standard FIOs away from the
296-intersection Σ so that this theorem doesn’t say anything new away from Σ. On
--
1456-complete understanding of the case α = 4π from Section 2, to prove the following
1457-theorem for any cone.
1458:Theorem 3.1. The Schwartz kernel E of the sine propagator W(t) on the Eu-
1459-clidean cone Cα is an intersecting Lagrangian distribution of class
1460-                              1       5    1
1461-                    (r1 r2 )− 2 · I − 4 ,− 2 R × Cα◦ × Cα◦ ; ΛD , ΛG .
1462-                                                                    
1463-
1464-3.1. Friedlander’s construction of the wave propagator. To start our study
1465-of the sine propagator near the singular set Σ, we recall Friedlander’s construction
1466-of the Schwartz kernel of W(t) from [Fri81].
1467-   Let G(y, z) be the L1loc -function on R2(y,z) given by
1468-                    
1469-                    
1470-                     H(y + cos(z)) H(π − |z|),                               y<1
1471-                    
1472-                def
1473-(3.2) G(y, z) =
1474-                                       π−z
1475-                                                                     
1476-                        1                                       π+z
1477-                      −      arctan                + arctan                 , y > 1.
1478-                    
1479-                    
1480-                        π            arccosh(y)               arccosh(y)
1481-                    
1482-
1483-Form its periodization with respect to the map
1484-                          R2 3 (y, z) 7−→ (y, z + α) ∈ R2 ,
1485-and denote the resulting function by Gα (y, z); concretely,
1486-                                      X
1487-                          Gα (y, z) =    G(y, z + α · k).
1488-                                       k∈Z
1489-                                                           
1490-We may thus view
1491-                Gα (y, z) ◦as a function      on R × R αZ . Now, define the operator
1492-A : R × R αZ −→ R × Cα × Cα◦ as the composite A = A3 A2 A1 , where
1493-               1
1494-     • A1 = ∂y 2 is half-derivation in the y-variable, that is, the composition of
--
1593-                                                                                  √
1594-                                                                           def
1595:Corollary 3.4. The Schwartz kernel U of the half-wave group U(t) = e−it ∆ on
1596-R × Cα◦ × Cα◦ is an intersecting Lagrangian distribution in the class
1597-                         −1 −1       1
1598-                       r1 2 r2 2 I − 4 R × Cα◦ × Cα◦ ; ΛD    G
1599-                                                               
1600-                                                        + , Λ+ ,
1601-
1602-where (ΛD     G                                                           D   G
1603-         ± , Λ± ) is the forward/backward part of the intersecting pair (Λ , Λ ), i.e.,
1604-                                  D   G                  ∗ ◦      ∗ ◦
1605-the pair given by intersecting (Λ , Λ ) with {(t, τ ) × T Cα × T Cα : ∓τ > 0}.
1606-                                                                               −5/4
1607-Proof. We know from Theorem 3.1 that W, the sine kernel, is in the   √ class I      (R×
1608-  ◦      ◦  D   G
1609-Cα × Cα ; Λ , Λ ). By taking a derivative in t, we find that cos t ∆ is in the class
1610-I −1/4 (R × Cα × Cα ; ΛD , ΛG ). We can write
1611-                                 √      1  −it√∆       √ 
1612-                            cos t ∆ =      e       + eit ∆ .
1613-                                        2
1614-           √
1615-        ∓it ∆
1616-                                                      √
1617-Since e       is annihilated by the operator (Dt ± ∆), which has symbol τ √± |ξ|,
1618-we see that its wavefront set √   is contained in {∓τ > 0}. Therefore, e∓it ∆ is
1619-microlocally identical to 2 cos t ∆ on ΛD                                   D
1620-                                           ± , and microlocally trivial on Λ∓ .       
1621:Remark 3.5. In [Hil05], a similar argument is used to pass from the sine kernel
1622-to the half-wave kernel but the factor of 2 has been incorrectly omitted.
1623-Example 3.6. Starting from expression (2.26), this procedure yields the following
1624-expression. On the cone of angle 4π, for θ1 close to π and θ2 close to 0 we have:
1625-                          Z ∞Z ∞                         θ1 (s)+θ2 (s) 
1626-                      −i           iφ(t,q1 ,q2 ,s,ω) sin
1627-                                                                                        1
1628-                                                               2
1629- U4π (t, q1 , q2 )m ∼            e                                  21 · ω dsdω dq1 dq2 ,
1630-                                                                                        2
1631-
1632-                      4π 2 0  0                        r (s)r (s)
1633-                                                      1    2
1634-                                   ∞
1635-(where ∼ means equal modulo C ) in which φ, rj (s), θj (s) are defined as in (2.26).
1636-Remark 3.7. We emphasize that the novelty in Theorem 3.1 is the precise determi-
1637-nation of the structure of the wave kernel near the singular set Σ, the intersection
1638-between ΛG and ΛD . Indeed, the Lagrangian structure of the wave kernel near
1639-ΛG \ ΛD (where the cone point plays no role, due to finite speed of propagation)
1640-follows from classical work of Hörmander [Hör68] (also together with Duistermaat
1641-[DH72]). On the other hand, on metric cones (of any dimension), Cheeger and
1642-Taylor showed that the wavefront set of the wave kernel is contained in ΛG ∪ ΛD
1643-and showed the Lagrangian structure of the wave kernel near ΛD \ ΛG [CT82a, Sec-
1644-tion 2], [CT82b, Section 5]. More generally, on spaces with cone-like singularities,
1645-Melrose and Wunsch [MW04] proved that the wavefront set of the wave kernel is
1646-contained in ΛG ∪ ΛD ; morover, they also showed that the diffractive singularity
1647-is (n − 1)/2-order more regular than the geometric singularity. Notice that this
1648-difference in order agrees with our results, since for an intersecting Lagrangian dis-
1649-tribution, the order on Λ0 (here, the diffractive Lagrangian) is always smaller than
1650-the order on Λ1 (here, the geometric Lagrangian) by 21 . This also shows that our
1651-                              WAVE PROPAGATION ON AN ESCS. I                                        29
1652-
1653-
1654-result is restricted to dimension 2: in higher dimensions, it cannot be true that
1655-the wave kernel on a cone is in the Melrose-Uhlmann calculus. In the latter case it
1656-would be interesting to know whether the kernel lies in the class of distributions that
1657-are constructed in [GU81] and that generalize the Melrose-Uhlmann construction.

 succeeded in 546ms:
1395-the principal amplitude of U given in (2.6) in terms of the ambient (nonproduct)
1396-metric half-density ωg .
1397:Theorem 3.5. Let p = (x, y) and p0 = (x0 , y 0 ) be strictly diffractively related points
1398-in Cα◦ . Then near (t, p, p0 ) ∈ R × Cα◦ × Cα◦ , the Schwartz kernel U of the half-wave
1399-propagator U(t) has an oscillatory integral representation
1400-                                        Z
1401-                                                0
1402-(3.6)          U (t, x, y; x0 , y 0 ) =   ei(x+x −t)·ξ d(t, x, y; x0 , y 0 ; ξ) dξ
1403-                                               Rξ
1404-                             0
1405-whose amplitude d ∈ S is
1406-                     n−1
1407-       (xx0 )− 2                          1             1
1408-(3.7)            ρ(ξ) · Dα (y, y 0 ) · Θ− 2 (Yα → y) Θ− 2 (y 0 → Yα ) ωg (x, y) ωg (x0 , y 0 )
1409-          2πi
1410-                       1
1411-modulo elements of S − 2 +0 . Here, ρ ∈ C ∞ (Rξ ) is a smooth function satisfying ρ ≡ 1
1412-for ξ > 2 and ρ ≡ 0 for ξ < 1.
1413-24                             G.A. FORD AND J. WUNSCH
1414-
1415-
1416-              4. The amplitude of a multiply-diffracted wave
1417-   We now return to the setting of a general conic manifold (X, g). Before calcu-
1418-lating the trace, we calculate the amplitude of U(t) microlocally along a geodesic γ
1419-undergoing multiple (strictly) diffractive interactions with the cone points of X. Of
1420-central importance is a calculation of the amplitude along geodesics in the interior
1421-of X with a particularly convenient choice of phase function, which we may treat as
1422-a calculation in the smooth manifold setting. To our knowledge, no version of this
1423-calculation currently exists in the literature, although many similar analyses of the
1424-propagator have been made close to the diagonal (within the injectivity radius).
1425-
1426-4.1. The γ-microlocalization of the half-wave group. To define what we mean
1427-by the amplitude of U(t) microlocally along a geodesic, let us fix a (broken) geodesic
1428-segment γ : [0, T ] −→ b S ∗ X whose endpoints γ(0) and γ(T ) lie over the interior
1429-X ◦ and which undergoes k strictly diffractive interactions with the cone points
1430-of X. Thus, γ is a piecewise smooth curve in the b-cosphere bundle with jump
1431-discontinuities at each of the boundary components Yα1 , . . . , Yαk through which it
1432-passes (note boundary components may repeat in this sequence). Writing
1433-                                 def
1434-                              γ [ = pr ◦ γ : [0, T ] −→ X
1435-for the projection of this geodesic to the base manifold, we label the endpoints as
1436-    def               def
1437-p[0 = γ [ (0) and p[1 = γ [ (T ). By shortening the geodesic slightly, we may arrange
1438-that
1439-(4.1)     p[0 is not conjugate to Yα1 and p[1 is not conjugate to Yαk along γ [ ,
1440-the analogue of the nonconjugacy assumption (0) at this stage. We label the seg-
1441-ments and endpoints of γ [ as follows:
1442-   (i) γ0[ is the segment connecting p[0 to q10 ∈ Yα1 ;
1443-  (ii) γj[ is the segment connecting qj ∈ Yαj to qj0 ∈ Yαj+1 for j = 1, . . . , k − 1; and
--
1583-
1584-
1585:Theorem 4.3. Let U γ (t) = A2k+1 U(t − T2k ) A2k U(t2k ) A2k−1 · · · A1 U(t1 ) A0 be
1586-a γ-microlocalization of the half-wave propagator undergoing k diffractions through
1587-the cone points Yα1 , . . . , Yαk , no pair of which are conjugate. Then the Schwartz
1588-kernel of U γ (t) has an oscillatory integral representation
1589-
1590-                                                 Z
1591-(4.7)                                Uγ ≡            eiφ b(t, z, z 0 , ξ) dξ (mod C ∞ )
1592-
1593-
1594-with phase function
1595-
1596-                                                                                                                        
1597-                                                       k−1
1598-              def
1599-                                                       X
1600-(4.8)      φ = distγgk (z, Yαk−1 ) +                         distγgj−1 (Yαj , Yαj−1 ) + distγg0 (Yα1 , z 0 ) − t ξ
1601-                                                       j=2
1602-
1603-
1604-
1605-                                    k(n−1)                                                         
1606-                                −                                                    1
1607-and amplitude b ∈ Sc                   2
1608-                                                 Rt × U1[ × U0[ × Rξ ; |Ω| 2 U1[ × U0[                   given by
1609-
1610-
1611-                                                                                                              
1612-                                iπ(n−1)(k−1)                (n+1)(k−1)                                 k
1613-                            e        4         (2π)             2                      (k−1)(n−1)
1614-                                                                                                         i−mγj 
1615-                                                                                                       Y
1616-(4.9)     a(z, z 0 , ξ) ·                                                · χ(ξ) ξ    −     2        ·
1617-                                             (2πi)k                                                      j=0
1618-                                                                                
1619-                                                            k−1
1620-                                                            Y
1621-                     × Dαk (Πγαkk (z), qk0 ) ·                   Dαj (qj , qj0 ) · Dα1 (q1 , Πγα11 (z 0 ))
1622-                                                            j=2
1623-                                                                                          
1624-                                                 k−1
1625-                                 − n−1                                             − n−1                            n−1
1626-                                                 Y
1627-        × distγgk (z, Yαk )         2     ·           distγgj (Yαj+1 , Yαj )         2     · distγg0 (Yα1 , z 0 )− 2
1628-                                                 j=1
1629-                                                                              
1630-                                         k−1
1631-             − 12                                    − 21                                  1
--
2246-             def
2247-times are tm = Tm − Tm−1 .
2248:Lemma 6.1. Let U γ (t) = A3 U(t−T2 ) A2 U(t2 ) A1 U(t1 ) A0 be a γ-microlocalization
2249-of the half-wave group undergoing a single diffraction through the cone point Yα .
2250-Then U γ has a representation
2251-                           Z
2252-                                                          0
2253-                             ei[distg (z,Yα )+distg (Yα ,z )−t]ξ b(t, z, z 0 , ξ) dξ (mod C ∞ )
2254-                                    γ1            γ0
2255-(6.1)   U γ (t, z, z 0 ) ≡
2256-                                    Rξ
2257-                                                1
2258-                                                               
2259-with amplitude b ∈ Sc0 Rt × U1[ × U0[ × Rξ ; |Ω| 2 (U1[ × U0[ ) given by
2260-
2261-                          i−mγ0 i−mγ1         χ(ξ) · Dα (Πα (z), Πα (z 0 ))
2262-(6.2)   a(z, z 0 , ξ) ·               ·                 n−1                   n−1
2263-                              2πi       distγg1 (z, Yα ) 2 distγg0 (Yα , z 0 ) 2
2264-                                                         1                1
2265-                                        × Θ− 2 (z 0 → Yα ) Θ− 2 (Yα → z) · ωg (z) ωg (z 0 )
2266-                           1
2267-                                                                      1
2268-                                                                                  
2269-modulo elements of S − 2 +0 , where a ∈ Sc0 U1[ × U0[ × Rξ ; |Ω| 2 (U1[ × U0[ ) is the
2270-combined amplitude of the microlocalizers:
2271-                  
2272-              def
2273-  a(z, z , ξ) = a3 z, ∂z distcg2 (z, w) · ξ a2 (w, −∂w distg (w, Yα ) · ξ)
2274-        0
2275-                                            
2276-
2277-                                                                                
2278-                     0                  0           0          c0  0 0
2279-                                                                              
2280-              × a1 (w , ∂w distg (Yα , w ) · ξ) a0 z , −∂z distg (w , z ) · ξ
2281-                          0                               0
2282-                                                                                   [
2283-                                                                                          .
2284-                                                                                                     w=c1 (t2 )
2285-                                                                                                     w0 =c[0 (t1 )
2286-    THE DIFFRACTIVE WAVE TRACE ON MANIFOLDS WITH CONIC SINGULARITIES                                37
2287-
2288-
2289-Proof. We shall apply the method of stationary phase to the oscillatory integral
2290-             Z
2291-       U ≡ eiψ b1 (z, w, θ) d(t2 , w, w0 , ξ) b0 (w0 , z 0 , θ0 ) dθdξdθ0 (mod C ∞ )
2292-         γ
2293-
2294-

codex
The cited diffraction formulas and Mosco convergence lemma match the versions used in the proof. The fixed-\(R\) thickness argument also covers the full \(W_a\) operator norm and first control derivatives. I’m finishing the checks of path completeness and the plane-wave normalization.

mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
mcp: pharos/search_arxiv_theorems started
mcp: pharos/search_arxiv_theorems (completed)
web search: 
web search: https://arxiv.org/pdf/1209.4883v2
exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/agents/skills/verify/synthesize-verification-report/SKILL.md' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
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
The final checks found no errors or gaps. The proof accounts for the secondary endpoint reflection, preserves the coefficient-one incident plane in the half-line comparison, and uses the same finite \(R,h\) for every Fourier cutoff. I’m writing the acceptance report now.

apply patch
patch: completed
/home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..efa5a4c2009bf1479422bbf8da721ae2e899a807
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all ten proof sections sequentially. The hypotheses and notation are self-contained. Predecessor 7408e92180c4a7e1 supplies the stated complete outgoing return and supported-force inverse bounds for exactly this geometry and control convention; its statement contains no unproven conditional premise. No hard-prohibition violation was found.\n\nThe geometric escape, cone separation, nonconjugacy and angular checks support the propagation arguments. The path classification includes the secondary endpoint reflection and separates the two primary geometric diffraction transitions from uniformly strict diffractions. The fixed-source representation preserves the coefficient-one incident plane. The differentiated wave construction retains the full inverse correction with admissible domain mappings, and transverse source stationary phase pays the size of the plane forcing. The canonical half-line calculation and matching give the asserted Fresnel coefficient and first-control estimates; the Fourier–Bessel bounds transfer them to Y.\n\nThe external inputs were verified in the specified primary texts after arXiv theorem-search fallback: [Baskin–Wunsch](https://arxiv.org/pdf/1209.4883v2), [Ford–Wunsch](https://arxiv.org/pdf/1411.6913v3), [Ford–Hassell–Hillairet](https://arxiv.org/pdf/1505.01043v1), and [Chandler-Wilde–Hewett–Moiola–Besson](https://arxiv.org/pdf/1909.05547v2). Their hypotheses, kernel normalizations and relevant conclusions fit the uses made here.\n\nThe Gaussian level-set argument establishes the required analytic Jordan obstacles and tube containment. Mosco convergence, the outgoing DtN formulation, uniform inverse bounds and compact load families establish the fixed-R transfer in the full W_a operator norm, including first physical controls and the stated finite source and target derivatives. The singular-value margins and Fourier tail estimate then follow with one finite R and one positive h chosen before every cutoff N. No critical errors or unresolved gaps remain.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..efa5a4c2009bf1479422bbf8da721ae2e899a807
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all ten proof sections sequentially. The hypotheses and notation are self-contained. Predecessor 7408e92180c4a7e1 supplies the stated complete outgoing return and supported-force inverse bounds for exactly this geometry and control convention; its statement contains no unproven conditional premise. No hard-prohibition violation was found.\n\nThe geometric escape, cone separation, nonconjugacy and angular checks support the propagation arguments. The path classification includes the secondary endpoint reflection and separates the two primary geometric diffraction transitions from uniformly strict diffractions. The fixed-source representation preserves the coefficient-one incident plane. The differentiated wave construction retains the full inverse correction with admissible domain mappings, and transverse source stationary phase pays the size of the plane forcing. The canonical half-line calculation and matching give the asserted Fresnel coefficient and first-control estimates; the Fourier–Bessel bounds transfer them to Y.\n\nThe external inputs were verified in the specified primary texts after arXiv theorem-search fallback: [Baskin–Wunsch](https://arxiv.org/pdf/1209.4883v2), [Ford–Wunsch](https://arxiv.org/pdf/1411.6913v3), [Ford–Hassell–Hillairet](https://arxiv.org/pdf/1505.01043v1), and [Chandler-Wilde–Hewett–Moiola–Besson](https://arxiv.org/pdf/1909.05547v2). Their hypotheses, kernel normalizations and relevant conclusions fit the uses made here.\n\nThe Gaussian level-set argument establishes the required analytic Jordan obstacles and tube containment. Mosco convergence, the outgoing DtN formulation, uniform inverse bounds and compact load families establish the fixed-R transfer in the full W_a operator norm, including first physical controls and the stated finite source and target derivatives. The singular-value margins and Fourier tail estimate then follow with one finite R and one positive h chosen before every cutoff N. No critical errors or unresolved gaps remain.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

exec
/bin/bash -lc 'cat /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json' in /home/ddd/src/Pharos/runtime/projects/sff2d-connected/verifier
 succeeded in 0ms:
{
  "verification_report": {
    "summary": "Verified the statement and all ten proof sections sequentially. The hypotheses and notation are self-contained. Predecessor 7408e92180c4a7e1 supplies the stated complete outgoing return and supported-force inverse bounds for exactly this geometry and control convention; its statement contains no unproven conditional premise. No hard-prohibition violation was found.\n\nThe geometric escape, cone separation, nonconjugacy and angular checks support the propagation arguments. The path classification includes the secondary endpoint reflection and separates the two primary geometric diffraction transitions from uniformly strict diffractions. The fixed-source representation preserves the coefficient-one incident plane. The differentiated wave construction retains the full inverse correction with admissible domain mappings, and transverse source stationary phase pays the size of the plane forcing. The canonical half-line calculation and matching give the asserted Fresnel coefficient and first-control estimates; the Fourier–Bessel bounds transfer them to Y.\n\nThe external inputs were verified in the specified primary texts after arXiv theorem-search fallback: [Baskin–Wunsch](https://arxiv.org/pdf/1209.4883v2), [Ford–Wunsch](https://arxiv.org/pdf/1411.6913v3), [Ford–Hassell–Hillairet](https://arxiv.org/pdf/1505.01043v1), and [Chandler-Wilde–Hewett–Moiola–Besson](https://arxiv.org/pdf/1909.05547v2). Their hypotheses, kernel normalizations and relevant conclusions fit the uses made here.\n\nThe Gaussian level-set argument establishes the required analytic Jordan obstacles and tube containment. Mosco convergence, the outgoing DtN formulation, uniform inverse bounds and compact load families establish the fixed-R transfer in the full W_a operator norm, including first physical controls and the stated finite source and target derivatives. The singular-value margins and Fourier tail estimate then follow with one finite R and one positive h chosen before every cutoff N. No critical errors or unresolved gaps remain.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}

diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..efa5a4c2009bf1479422bbf8da721ae2e899a807
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all ten proof sections sequentially. The hypotheses and notation are self-contained. Predecessor 7408e92180c4a7e1 supplies the stated complete outgoing return and supported-force inverse bounds for exactly this geometry and control convention; its statement contains no unproven conditional premise. No hard-prohibition violation was found.\n\nThe geometric escape, cone separation, nonconjugacy and angular checks support the propagation arguments. The path classification includes the secondary endpoint reflection and separates the two primary geometric diffraction transitions from uniformly strict diffractions. The fixed-source representation preserves the coefficient-one incident plane. The differentiated wave construction retains the full inverse correction with admissible domain mappings, and transverse source stationary phase pays the size of the plane forcing. The canonical half-line calculation and matching give the asserted Fresnel coefficient and first-control estimates; the Fourier–Bessel bounds transfer them to Y.\n\nThe external inputs were verified in the specified primary texts after arXiv theorem-search fallback: [Baskin–Wunsch](https://arxiv.org/pdf/1209.4883v2), [Ford–Wunsch](https://arxiv.org/pdf/1411.6913v3), [Ford–Hassell–Hillairet](https://arxiv.org/pdf/1505.01043v1), and [Chandler-Wilde–Hewett–Moiola–Besson](https://arxiv.org/pdf/1909.05547v2). Their hypotheses, kernel normalizations and relevant conclusions fit the uses made here.\n\nThe Gaussian level-set argument establishes the required analytic Jordan obstacles and tube containment. Mosco convergence, the outgoing DtN formulation, uniform inverse bounds and compact load families establish the fixed-R transfer in the full W_a operator norm, including first physical controls and the stated finite source and target derivatives. The singular-value margins and Fourier tail estimate then follow with one finite R and one positive h chosen before every cutoff N. No critical errors or unresolved gaps remain.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

codex
{
  "verification_report": {
    "summary": "Verified the statement and all ten proof sections sequentially. The hypotheses and notation are self-contained. Predecessor 7408e92180c4a7e1 supplies the stated complete outgoing return and supported-force inverse bounds for exactly this geometry and control convention; its statement contains no unproven conditional premise. No hard-prohibition violation was found.\n\nThe geometric escape, cone separation, nonconjugacy and angular checks support the propagation arguments. The path classification includes the secondary endpoint reflection and separates the two primary geometric diffraction transitions from uniformly strict diffractions. The fixed-source representation preserves the coefficient-one incident plane. The differentiated wave construction retains the full inverse correction with admissible domain mappings, and transverse source stationary phase pays the size of the plane forcing. The canonical half-line calculation and matching give the asserted Fresnel coefficient and first-control estimates; the Fourier–Bessel bounds transfer them to Y.\n\nThe external inputs were verified in the specified primary texts after arXiv theorem-search fallback: [Baskin–Wunsch](https://arxiv.org/pdf/1209.4883v2), [Ford–Wunsch](https://arxiv.org/pdf/1411.6913v3), [Ford–Hassell–Hillairet](https://arxiv.org/pdf/1505.01043v1), and [Chandler-Wilde–Hewett–Moiola–Besson](https://arxiv.org/pdf/1909.05547v2). Their hypotheses, kernel normalizations and relevant conclusions fit the uses made here.\n\nThe Gaussian level-set argument establishes the required analytic Jordan obstacles and tube containment. Mosco convergence, the outgoing DtN formulation, uniform inverse bounds and compact load families establish the fixed-R transfer in the full W_a operator norm, including first physical controls and the stated finite source and target derivatives. The singular-value margins and Fourier tail estimate then follow with one finite R and one positive h chosen before every cutoff N. No critical errors or unresolved gaps remain.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
diff --git a/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json b/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json
new file mode 100644
index 0000000000000000000000000000000000000000..efa5a4c2009bf1479422bbf8da721ae2e899a807
--- /dev/null
+++ b/runtime/projects/sff2d-connected/verifier/runs/20261022T003714Z_0049b62290ee/verification.json
@@ -0,0 +1,9 @@
+{
+  "verification_report": {
+    "summary": "Verified the statement and all ten proof sections sequentially. The hypotheses and notation are self-contained. Predecessor 7408e92180c4a7e1 supplies the stated complete outgoing return and supported-force inverse bounds for exactly this geometry and control convention; its statement contains no unproven conditional premise. No hard-prohibition violation was found.\n\nThe geometric escape, cone separation, nonconjugacy and angular checks support the propagation arguments. The path classification includes the secondary endpoint reflection and separates the two primary geometric diffraction transitions from uniformly strict diffractions. The fixed-source representation preserves the coefficient-one incident plane. The differentiated wave construction retains the full inverse correction with admissible domain mappings, and transverse source stationary phase pays the size of the plane forcing. The canonical half-line calculation and matching give the asserted Fresnel coefficient and first-control estimates; the Fourier–Bessel bounds transfer them to Y.\n\nThe external inputs were verified in the specified primary texts after arXiv theorem-search fallback: [Baskin–Wunsch](https://arxiv.org/pdf/1209.4883v2), [Ford–Wunsch](https://arxiv.org/pdf/1411.6913v3), [Ford–Hassell–Hillairet](https://arxiv.org/pdf/1505.01043v1), and [Chandler-Wilde–Hewett–Moiola–Besson](https://arxiv.org/pdf/1909.05547v2). Their hypotheses, kernel normalizations and relevant conclusions fit the uses made here.\n\nThe Gaussian level-set argument establishes the required analytic Jordan obstacles and tube containment. Mosco convergence, the outgoing DtN formulation, uniform inverse bounds and compact load families establish the fixed-R transfer in the full W_a operator norm, including first physical controls and the stated finite source and target derivatives. The singular-value margins and Fourier tail estimate then follow with one finite R and one positive h chosen before every cutoff N. No critical errors or unresolved gaps remain.",
+    "critical_errors": [],
+    "gaps": []
+  },
+  "verdict": "correct",
+  "repair_hints": ""
+}

tokens used
147,999
{
  "verification_report": {
    "summary": "Verified the statement and all ten proof sections sequentially. The hypotheses and notation are self-contained. Predecessor 7408e92180c4a7e1 supplies the stated complete outgoing return and supported-force inverse bounds for exactly this geometry and control convention; its statement contains no unproven conditional premise. No hard-prohibition violation was found.\n\nThe geometric escape, cone separation, nonconjugacy and angular checks support the propagation arguments. The path classification includes the secondary endpoint reflection and separates the two primary geometric diffraction transitions from uniformly strict diffractions. The fixed-source representation preserves the coefficient-one incident plane. The differentiated wave construction retains the full inverse correction with admissible domain mappings, and transverse source stationary phase pays the size of the plane forcing. The canonical half-line calculation and matching give the asserted Fresnel coefficient and first-control estimates; the Fourier–Bessel bounds transfer them to Y.\n\nThe external inputs were verified in the specified primary texts after arXiv theorem-search fallback: [Baskin–Wunsch](https://arxiv.org/pdf/1209.4883v2), [Ford–Wunsch](https://arxiv.org/pdf/1411.6913v3), [Ford–Hassell–Hillairet](https://arxiv.org/pdf/1505.01043v1), and [Chandler-Wilde–Hewett–Moiola–Besson](https://arxiv.org/pdf/1909.05547v2). Their hypotheses, kernel normalizations and relevant conclusions fit the uses made here.\n\nThe Gaussian level-set argument establishes the required analytic Jordan obstacles and tube containment. Mosco convergence, the outgoing DtN formulation, uniform inverse bounds and compact load families establish the fixed-R transfer in the full W_a operator norm, including first physical controls and the stated finite source and target derivatives. The singular-value margins and Fourier tail estimate then follow with one finite R and one positive h chosen before every cutoff N. No critical errors or unresolved gaps remain.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}
