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
