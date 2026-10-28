# W9 author derivations — controls, transport and complete response

AUTHOR_RESEARCH; finite author work; CHECKPOINT / D. These are supporting derivations and an explicit unsuccessful budget calculation, not a proof of compensated halving. Dependencies and their historical status are in DEPENDENCIES. No assertion here upgrades W7 or W8 acceptance.

## 1. Spaces, transported moments and right inverse

Freeze beta=beta(1). Let G^0 be the complete untuned fluid up to the original enclosing sphere S_T (the 45/k truncation used for the observation bounds). Extend zero-wall functions by zero on material. The reference space V^0 is the resulting closed subspace of H1(B_T), and

    ell_j(v)=integral_K0 phi_j v,  N^0=intersection ker ell_j.

All moments and weak pairings in this paragraph are bilinear. The three real, L2-orthonormal supported cavity eigenfunctions phi_j are a right inverse for ell. For real u and lambda the map from this reference is Xi_lambda T_u. It is identity near S_T. Pulling the full weak equation and its fixed plane-wave boundary load back by this map fixes both V^0 and ell, while its coefficients change.

Equivalently use E_* as reference. Put J_*=det DT_*,

    sigma_j^*=(phi_j/J_*) composed T_*^-1,
    e_j^*=phi_j composed T_*^-1,
    m_j^*(v)=integral sigma_j^* v.

Then m_i^*(e_j^*)=delta_ij exactly by change of variables. A density is not its moment right inverse. For Psi=Xi_lambda T_u T_*^-1, transport

    sigma_j^{lambda,u}=(sigma_j^*/det DPsi) composed Psi^-1,
    e_j^{lambda,u}=e_j^* composed Psi^-1.              (1.1)

Thus m_j^{lambda,u}(v_phys)=m_j^*(v_phys composed Psi) and m_i^{lambda,u}(e_j^{lambda,u})=delta_ij. The two reference formulations differ by the constant map T_*, so they give identical entries of Z and identical load b, not an unknown congruence or a new normalization.

For a real physical velocity V, the Eulerian derivatives at the entry are

    dot sigma_j=-div(sigma_j^* V),
    dot e_j=-V.grad e_j^*.                            (1.2)

The first formula holds distributionally also across the supported-mode interface. The zero extension of phi has zero boundary value, so the density formula is legitimate; derivatives of its gradient need not be classical across that interface. Pure W has disjoint support from these densities. X_alpha in general does not. It is therefore invalid to keep physical sigma fixed for the root controls.

This is the complete complement, not the complement of only some tube modes. BE009 §4 proves its inverse using the exact three-dimensional closed-cavity kernel, the complete exterior limit, and compact mass/DtN corrections on ambient H1. The limiting l=0 modes lie on opposite sides of k2, l>=2 has larger radial potential, and higher l=1 modes are outside the kernel. The proof then takes weak limits of every zero-moment sequence. AFFC §6 extends this argument uniformly on the original fixed beta box. Full exterior invertibility alone would not establish this assertion. Here only that originally established entry complement is consumed.

## 2. Bilinear derivative and signs

On E_* the weak form at the entry is

    B(s,t)=integral(grad s.grad t-k^2 s t)-<Lambda_T Tr s,Tr t>.

On the fixed reference under a map Psi, its volume coefficients are J DPsi^-1 DPsi^-T and J. The derivative in a real velocity V is

    B_V(s,t)=integral [(div V)(grad s.grad t-k^2 s t)
               -grad s.(DV+DV^T)grad t].             (2.1)

The plane load L_p(t)=<partial_r p-Lambda_T p,Tr t> stays fixed because the map is identity near S_T. Let w_j have fixed moments delta_ij and satisfy B(w_j,N)=0. Differentiation gives dot w_j in N and

    B(dot w_j,t)=-B_V(w_j,t), t in N,
    dot Z_ij=B_V(w_i,w_j).                            (2.2)

There is no conjugation in (2.1) or (2.2). The operator inverse and norms use the ordinary conjugate-first Hilbert convention; using a Hilbert norm does not change the displayed weak form into a sesquilinear one. Energy statements explicitly test with a conjugate and take real or imaginary parts. In particular a real weighted energy identity must have Re of its complex forcing pairing on the right. The W8 companion omitted this Re at its lines 274–280; that rejected estimate is not consumed here.

The full total field U_* solves B(U_*,t)=L_p(t) on V. Its material derivative is -B_full^-1 B_V U_*. The observations are outside the deformation supports, so material and Eulerian derivatives there agree. The exterior reference derivative is -V0 in the task's Hadamard convention. Consequently

    D_comp=O B_full^-1 B_(W+X) U_*-V0.               (2.3)

The sign in front of V0 is minus. No field at D_in has been substituted for U_*.

## 3. Actual Jacobian and physical normalization

Write Y_j(omega)=sqrt(3/(4pi)) omega_j, phi_j=N j_1(kr)Y_j, R=z1/k with j_1(z1)=0, and q0=Nk j_1'(z1)<0. These are the original BE009 modes. To compute their physical normalization without dropping k, put y(r,k)=j_1(kr). Its radial equation is

    (r^2 y')'+(k^2 r^2-2)y=0.

Differentiate with respect to k, multiply by y, subtract the original equation times partial_k y and integrate. At r=R, y(R)=0 and partial_k y(R)=R j_1'(z1); the regular endpoint contributes zero. Thus

    2k integral_0^R r^2 y^2 dr
       =R^2 y'(R) partial_k y(R)=k R^3 j_1'(z1)^2.

Since the spherical Y_j are orthonormal,

    N^2 R^3 j_1'(z1)^2/2=1,
    q0^2=2k^2/R^3=2k^5/z1^3,
    R^3 q0^2=2k^2.                                  (3.1)

For the original basis T_alpha define

    H_{beta,alpha}=integral_S2 chi_cav
       (Y^T T_beta Y)(Y^T T_alpha Y) d omega,
    q_min=lambda_min(H)>0.

A quadratic vanishing on the open support of chi_cav vanishes on S2 and hence is zero; this proves the positive Gram property. The limiting six-coordinate Jacobian is precisely

    L_root=-2k^2 H,  ||L_root^-1||_(F->Euclidean)=1/(2k^2 q_min).

At the actual root, however, the matrix is

    M_{beta,alpha}=sum_ij (T_beta)_ij Re B_Xalpha(w_i,w_j),
    g_beta=sum_ij (T_beta)_ij Re B_W(w_i,w_j).          (3.2)

The complete lifts in (3.2) cannot be replaced by phi. BE009 (4.3)–(4.5) and AFFC (6.2) give uniform first-derivative convergence and bounded second derivatives, then the same root contraction for |u|<=C_A h3. AFFC (8.5) states the actual-root inverse price J_L=2||L_root^-1|| after the original thresholds. AC6 (8.5) explicitly retains all six-root and complement thresholds on the complete K_beta x K_A. At beta(1), the w-row strength is 2, the two balancing rows remain in [1/2,3/2], and all other rows including the actual feedback row are the original ones. A_1 from the original interpolation formula lies in the box with a full unit spectral-norm holding margin A_max-max_tau||A_tau||. Thus these are the old root and old range; no new h is selected.

Use the source inverse price converted to Frobenius coordinates, denoted J_F. If both coordinate norms in its derivative estimate are Frobenius, J_F=1/(k^2 q_min) suffices. If the source uses spectral norms on symmetric matrices, retain the norm-conversion factors explicitly: J_F=kappa_out kappa_in J_L, where each kappa is the norm of the relevant identity between the recorded norm and the Euclidean/Frobenius coordinate norm. The inequalities ||A||op<=||A||F<=sqrt(3)||A||op show that the conservative J_F<=3/(k^2 q_min) covers conversion of both the source inverse price and its parameter norm. In a convention with Euclidean parameter norm only one sqrt(3) factor is needed. The original thresholds are interpreted in their original norm; they are not silently strengthened to a sharper Frobenius contraction. Equivalently, if checked directly in Frobenius norm, epsilon_J=||L_root^-1(M-L_root)||<1 gives ||M^-1||<=(1-epsilon_J)^-1/(2k^2 q_min). Neither L_root nor its limit is used as the actual inverse.

It follows in that inherited range that the exact unique six-vector is

    xi_*=-M^-1 g,   g+M xi_*=0.                      (3.3)

The rank is six over R onto Sym_3(R). There are twelve real coordinates in a complex symmetric matrix. This construction cancels the six real coordinates only. The constant target is Re Z_*; it is not the source path's varying A_tau.

## 4. Factored collar-energy and control price

Here and below H1 is the physical, unscaled norm ||v||2^2+||grad v||2^2. Let M_W bound the entire untuned complement inverse at u1, and throughout the original complex control ball when used below. Define

    N_phi=sqrt(1+k^2),
    A_in=area of the full supported inlet caps on partial K0,
    tau_in=||Tr_partial K0||_(ambient H1 -> L4),
    rho_in=tau_in |q0| sqrt(3/(4pi)) A_in^(3/4),
    eps_B=||A_u1-I||infty+k^2||J_u1-1||infty,
    e=M_W (rho_in+eps_B N_phi).                       (4.1)

No aperture is omitted. For a unit vector c in C3, the normal derivative of phi c is q0 sum c_jY_j, bounded pointwise by |q0|sqrt(3/(4pi)). Holder on the caps gives |B_0(phi c,t)|<=rho_in ||t||H1. The form difference contributes eps_B N_phi||t||H1. Solving on the full complement therefore proves the operator bound

    ||w-phi||_(C3 -> H1(G0))<=e.                    (4.2)

This is a constant-level version of (4.2)/(6.2), not merely O(h3/2).

Put eta_*=||DT_*-I||infty<1/2 and take

    P^2=(1+eta_*)^3/(1-eta_*)^2 <=27/2.

Change of variables bounds the H1 pushforward by P, since its L2 factor is J_* and its gradient factor is J_*||DT_*^-1||2. The supported phi modes vanish on supp W after this pushforward: the original protected cavity is separated from the collar (the bound (29-9pi)/(4k)>0 in the bound W7 geometry applies). Hence

    E_W^2=sum_i ||w_i^phys||^2_H1(supp W) <=3 P^2 e^2.
                                                               (4.3)
The factor 3 is the sum over all three columns, not a dropped third column.

For W(y+r nu0)=chi(r) f(y) nu0(y), write F0=||f||infty, F1=||grad_Gamma0 f||infty and c1=||chi_hat'||infty. On the original shell r in [-3delta/2,-delta/2], kdelta<1/2, the physical torus curvature and tangential inverse bounds are

    ||S_r||<=4k/29,  ||(I+r S_0)^-1||<=32/29.

They follow from the minor radius 8/k+r>=29/(4k) and the larger other curvature radius. Thus

    D_W=F0(c1/delta+4k/29)+(32/29)F1 >=||DW||infty,
    j_W=F0(c1/delta+8k/29) >=||div W||infty,
    c_W=|| (div W)I-DW-DW^T ||infty+k^2||div W||infty
         <=(1+k^2)j_W+2D_W=:c_W^+.                  (4.4)

For every pair of columns, Cauchy–Schwarz in the physical shell gives |B_W(w_i,w_j)|<=c_W times their H1 norms' product. Summing the matrix squares and then taking real part proves

    ||g_*||F<=c_W E_W^2,
    |xi_*|<=J_F c_W E_W^2<=3 J_F c_W^+ P^2 e^2=:Xi_bound.
                                                               (4.5)
This pays the physical normal derivative q0, aperture area, trace constant, inverse, mapping, k, f and cutoff derivatives. A_in=O(h2), eps_B=O(|u1|), |u1|<=C_Ah3 gives the familiar O(h3), with a constant depending on all displayed data. Nothing in that asymptotic statement compares (4.5) with a response budget or proves a usable finite amplitude.

All fixed C^m bounds of X=sum xi_alpha Q_alpha composed T_*^-1 are given in RANGE_AND_BUDGET. In particular no physical k is replaced by 1.

## 5. First substantive attack: fixed-housing holomorphy with linked source

BE009 §§6–7 treats the complete receiver and all tube modes, including the weighted high-mode tail and exact rounded cells. Its real energy tests take real parts; only its original homogeneous-lift transmission estimate is used here. It establishes a bound on the full complex COEFFICIENT ball |u|<r_h=c_old h2 at fixed housing, fixed beta(1). The original root is O(h3). Its half-ball Cauchy argument (7.4) requires 2 C_A h<=c_old, a threshold in the original small-h source argument used to transfer normalized columns to that root. Retain that threshold when interpreting the source selector; do not reselect h. More explicitly the actual margin and the test are

    d_u=r_h-|u1| >=c_old h2-C_A h3;
    2 C_A h<=c_old implies d_u>=c_old h2/2.           (5.1)

The source selector retains native same-root/transfer thresholds, rather than supplying numeric c_old,C_A,u1. Formula (5.1) makes the exact predicate auditable. Even without quoting the half-ball comparison one can use the positive actual margin d_u. If a root adjudication finds that predicate was not included in the original transfer threshold, the half-ball lower bound must be left conditional; this package does not add a new selection to repair it.

Define a bound on that COMPLEX ball, distinct from the real-root M_TV,

    C_tr^hol >= sup_(|u|<r_h) max_j ||Tr_GammaC w_j(u)||L1/t,
    t=h3 exp(-mu_ch/h),
    H_hol=sqrt(3) K0^+ C_tr^hol.

K0^+ is the original physical-area Poisson-kernel norm into full Y (or its stronger Yplus). Coefficient holomorphy follows from the fixed-space form inverse and constraints. The unchanged exterior Poisson map then proves ||Hhat(u)||_(C3->Y)<=H_hol, with Hhat=O(w/t). Cauchy's formula along the complex line u1+z xi/|xi| gives

    ||D_u Hhat[xi_*]||<=H_hol |xi_*|/d_u=:C_X.     (5.2)

This is valid for a real direction using a holomorphic coefficient family. No complex physical domain or complex control is available. It differentiates no fixed-housing C0 transfer in a housing direction.

The full spherical H2 norm used here has squared spectral weight

    1+l(l+1)+[l^2(l+1)^2-l(l+1)]=1+l^2(l+1)^2.

The last equality follows by integrating the covariant Hessian Bochner identity on the unit sphere. The addition theorem and Cauchy–Schwarz imply the point evaluation constant C_ev satisfies

    C_ev^2=sum_(l>=0) (2l+1)/(4pi[1+l^2(l+1)^2])
            <=1/(4pi)+1/(4pi) sum_(l>=1)[1/l^2-1/(l+1)^2]
            =1/(2pi).                                (5.3)

This proves a constant for the entire FF4 H2 observation. If a recorded equivalent H2 convention is used instead, its explicit equivalence factor must multiply C_ev; none is needed for the covariant norm specified in W8.

Let Fhat denote ordinary far-field columns. Then FF4=4pi Fhat, bhat=4pi Fhat(-d), Ghat=Fhat^*Fhat, and the adjoint uses the conjugate-first L2 product. If H_* is any actual entry column bound, for example H_K+e_H^+(h), (5.2) implies

    ||dot bhat_X||<=C_ev C_X,
    ||dot Ghat_X||<= H_* C_X/(8pi^2),
    ||dot bhat_X+ik dot Ghat_X gamma||
        <=[C_ev+k H_* Gamma/(8pi^2)] C_X=:P_X.        (5.4)

Here Gamma=C_c+e_c(h)>=|gamma| and all third-coordinate and cross terms are retained. To prove the Gram bound, use two products in Fhat'^*Fhat+Fhat^*Fhat' and ||Fhat||<=H_*/(4pi), ||Fhat'||<=C_X/(4pi). To prove the load bound, evaluate the same column operator at -d; there is no independently chosen load.

Combining (4.1)–(5.4) is a new explicit, correlated price for the compensation PART of the loaded-source derivative. Its polynomial scaling does remove the artificial t^-1 factor for this part. It is not a price for the whole new source. The direct collar variation, complementary background and reference variation still occur. The response companion computes a bound for those terms and records the failed downstream test. Calling (5.4) alone class B would violate the task.

## 6. Second attack: differentiated constrained lifts and signed cancellation

This attack retains pairings instead of independently bounding column, load and Gram terms. Let N_inv denote the inverse of B restricted to N, with a functional restricted to N before applying it. Set V=W+X and

    C_ij=B_V(w_i,w_j), r_i=B_V(w_i,v),
    q_i=B_V(w_i,U_*)=r_i+(C alpha)_i,
    v=v_bg, U_*=w alpha+v, alpha=Z^-1 b.

All derivative fields have zero pulled moments. Differentiating the constrained equations gives

    dot w_i=-N_inv B_V w_i, dot v=-N_inv B_V v,
    dot b_i=L_p(dot w_i)=-B_V(w_i,v)=-r_i,
    dot alpha=-Z^-1 q.                              (6.1)

The b identity uses B(v,dot w_i)=L_p(dot w_i) and transpose symmetry on N. Combining before taking norms gives the exact full response

    D_comp=O N_inv B_V U_* + Hhat Zhat^-1(q/t)-V0.    (6.2)

The first term includes the entire complementary field and all hidden-fluid forcing. This is not a three-mode truncation. The identity q/t=-(dot bhat+ik dot Ghat gamma) under Re dot Z=0 agrees in sign with the response companion.

The body correction can be computed rather than assumed away. With L=-Delta-k2 define

    P=V(grad s.grad t-k2 s t)
            -(V.grad s)grad t-(V.grad t)grad s.

Direct product differentiation yields

    div P = integrand(B_V(s,t))
             +(V.grad s)Lt+(V.grad t)Ls.             (6.3)

At the material wall the fluid outward normal is -nu, and for zero trace fields P.(-nu)=(V.nu)q_s q_t. V vanishes near S_T. Consequently

    B_V(s,t)=integral_wall (V.nu)q_s q_t
            -integral[(V.grad s)Lt+(V.grad t)Ls].    (6.4)

BE009's exact physical equations are Lw_j=sum_l Z_lj sigma_l and Lv=-sum_l b_l sigma_l; the forcing cancels in U_*. Define

    H_li=integral sigma_l V.grad w_i,
    K_l=integral sigma_l V.grad U_*,
    C_wall,ij=integral_wall(V.nu)q_wi q_wj,
    q_wall,i=integral_wall(V.nu)q_wi q_U.

Then (6.4) gives the full corrections

    C=C_wall-H^T Z-Z H,
    q=q_wall-Z K,
    dot gamma=-t Z^-1 q_wall+t K.                  (6.5)

The integrals use all material walls and the actual supports. For the pure collar the body terms vanish by support separation; for the cavity controls there is no such support argument. We have not proved these terms nonzero for the frozen instance; the established point is that they are present and have not been shown to cancel. Their omission is unjustified. Formula (1.2) supplies the matching moment-density variation.

For an arbitrary continuous complex-linear functional zeta on full Y, define a transpose solution z by B(t,z)=zeta(Ot). It exists by the actual full inverse. Then

    zeta(D_comp)=B_V(U_*,z)-zeta(V0).                (6.6)

Writing z=w beta+y with y in N expands the first term exactly as

    alpha^T C beta+B_V(w alpha,y)+B_V(v,w beta)+B_V(v,y).

Since Re C=0 and Z=Re Z-ik t2 Ghat along real physical directions,

    C=-ik t2 dot Ghat,
    alpha^T C beta=-ik gamma^T dot Ghat eta,
    eta=t beta.                                    (6.7)

This is a complex BILINEAR pairing, not a positive Hermitian energy. Real cancellation does not remove (6.7) or the three complementary terms.

There is a further exact correlated simplification for the FULL fields. A compactly supported test t away from the truncation sphere has Ot=0 for the outgoing trace-extension operator. Hence L z_zeta=0 in the physical fluid; also L U_*=0. Thus the body terms in (6.4) cancel after all constrained components have been recombined, and

    zeta(D_comp)=integral_all_walls [(W+X).nu] q_U q_zeta
                         -zeta(V0).                 (6.8)

This is legitimate for the full source and transpose field; it does not justify applying a homogeneous wall identity to individual moving-moment lifts. The dual zeta is only a norm-testing functional, not an extra physical forcing or changed observation. Define the actual correlated scalar responses

    R_W(zeta)=integral_all_walls (W.nu) q_U q_zeta,
    R_alpha(zeta)=integral_all_walls (X_alpha.nu) q_U q_zeta.

Substitution of the same six-vector, before taking any norms, gives

    zeta(D_comp)=R_W(zeta)
                 -sum_(alpha,beta) R_alpha(zeta)(M^-1)_(alpha,beta)g_beta
                 -zeta(V0).                         (6.9)

This cancels exactly the contribution of the actual real Schur control equations inside a full source-correlated stress pairing. There are no independently chosen ports or matrices. Taking the supremum over all ||zeta||<=1 is an exact signed full-Y price, and preserves any cancellation with V0. Unlike (5.4), (6.9) does not first majorize the column, load and Gram changes separately. The missing estimate is an actual bound on this combined expression. No proof that its supremum is <S/(48a), or meets another stated positive-reserve downstream budget, has been obtained. Thus this second attack identifies the exact correlation that would be needed, without inventing a resonant matrix or declaring a physical no-go.

## 7. What is proved, what first fails, and reproduction

The local algebra, physical-scale bounds, old entry range reconstruction, source-correlated control estimate, and signed body-correct identities above are the substantive author calculations. The first unsupported implication would be to turn them into a budget-paying bound for the complete D_comp. It is explicitly NOT made. Source/response bounds and affine geometry are recorded in the companions; no old IFT is reported as new progress.

The only executable calculations are exact rational normalization/budget checks in `scripts/exact_checks.ps1`. There is no floating scattering, numerical optimization, model search, model verification, or formal proof. Native memory stores both failed attacks. Root's later independent review must check the whole package; an author-side check does not stand in for it.
