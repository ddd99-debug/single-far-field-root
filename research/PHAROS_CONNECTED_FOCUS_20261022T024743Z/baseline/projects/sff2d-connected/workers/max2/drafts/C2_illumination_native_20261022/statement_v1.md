Fix k>0 and d in S^1 before any geometry is chosen, and let e be the counterclockwise quarter-turn of d. Coordinates in R^2 are in the orthonormal frame (d,e). Fix q>=16, L>0, K_0=8L+1/k, b>4K_0+4/k, and a>b+1/k. Define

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
