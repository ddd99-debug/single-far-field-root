# W9 packet001 — PROOF

Both exact author texts follow. No mathematical edits were made during assembly. AUTHOR_RESEARCH labels identify provenance and cannot anticipate a later review. PRE_REVIEW_ERRATUM_001 documents the draft (1.4) error already corrected in the final text. Each part uses its own explicitly defined notation; no unproved bound in one part is supplied by a name reused in the other.


# author_001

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


# author_002

# W9 supporting derivations — AUTHOR_RESEARCH

RH_MODE=RETHLAS_ONLY. All claims below are author-side calculations within the inherited source interfaces, pending the root's one nonauthor review. They do not prove the complete W9 target. No external theorem search or proof service was called. The exact source ranges and inherited statuses are in DEPENDENCIES.md and SOURCE_READ_LEDGER.json.

## P1. Fixed space, moments, and their physical transport

Write T_*=T_u1 and Omega_*=B_(45/k) minus the complete material E_*. Let V be H^1(Omega_*) with zero trace on every material wall. The reference moments before T_* are ell_j(v)=int_K0 phi_j v, with the three real L2-normalized first-radial l=1 cavity modes from BE009. All other cavity modes remain in the complement. In the E_* reference set

    e_j=phi_j composed T_*^-1,
    sigma_j=(phi_j/det DT_*) composed T_*^-1,
    m_j(v)=int sigma_j v,   N=intersection ker m_j.

Change of variables proves m_i(e_j)=delta_ij. In particular sigma_j is a density, not the right inverse e_j. Both are supported on the transported cavity mode support; the zero extension of e_j belongs to V. Under any allowed Psi=Xi_lambda T_u T_*^-1, the physical objects are

    e_j^phys=e_j composed Psi^-1,
    sigma_j^phys=(sigma_j/det DPsi) composed Psi^-1.

Thus int sigma_j^phys v^phys=m_j(v^phys composed Psi), and the pullback moments and right inverse stay fixed. The physical first derivatives are -V_geom.grad e_j and -div(V_geom sigma_j). These hold distributionally as well, so no unmentioned boundary-density convention is needed. For the pure collar the mode support is fixed; for root motion it is not. Using unchanged physical sigma during root motion would change Z.

For J=DPsi, j=det J and C=j J^-1 J^-T, use the COMPLEX BILINEAR symmetric form

    B_Psi(v,z)=int_Omega* [C grad v.grad z-k^2 j v z]
                    - <Lambda45 Tr v,Tr z>,
    L_p(z)=<partial_r p-Lambda45 p,Tr z>.

Lambda45 has every spherical multiplier k(h_l^(1))'(45)/h_l^(1)(45), l>=0. The maps are identity near that sphere, so L_p is fixed. No conjugate is implicit in B. A Hilbert energy calculation instead inserts a conjugated test and takes Re or Im explicitly. The positive Laplace-DtN energy, compact mass/outgoing correction, radiation uniqueness and connected-fluid continuation give the full inverse at every legal real geometry. They do not prove the moment-complement inverse.

The required complement inverse at this entrance comes separately from BE009 section 4: at h=0 the cavity operator restricted away from its entire three-dimensional kernel and the complete exterior-of-C operator are invertible; weak convergence of zero-extended complement fields, followed by testing with their conjugates and the coercive Laplace energy, rules out unit approximate null vectors. Form-norm perturbation extends that inverse to the stated small complex u ball. AFFC section 6 makes this argument uniform on the already chosen beta/A boxes. No far-field-only inverse replaces it. Transport by T_* is an isomorphism and supplies the physical H1 conversion factors.

Let T_N be this restricted inverse (functionals on V are restricted to N). Define w_j in e_j+N by B(w_j,N)=0, and v_bg in N by B(v_bg,z)=L_p(z) for z in N. Set Z_ij=B(w_i,w_j). The fixed right inverse proves the direct decomposition V=span{w_j} direct-sum N. It follows, by testing this decomposition, that

    B(w_j,z)=sum_i Z_ij m_i(z),
    b_j=L_p(w_j),    U_*=w alpha+v_bg,    Z alpha=b.

Physical integration against compact tests gives the exact sources

    -(Delta+k^2) w_j^phys=sum_i Z_ij sigma_i^phys,
    -(Delta+k^2) v_bg^phys=-sum_i b_i sigma_i^phys.

Their cancellation in U_* is exact. This proves why full U_* is homogeneous and individual lifts on the root support are not. The outgoing plane Wronskian on sphere45 gives b_j=4pi F_h,j(-d), using ordinary far fields. It uses the original plane p, not a selectable load. Imaginary energy with the conjugated lift combination gives

    (Z-Z*)/(2i)=-k F_h*F_h.

Since Z^T=Z, its Hermitian imaginary part is its entrywise imaginary part; hence G_h=F_h*F_h is real symmetric and Z=Re Z-ik G_h. This checks both the sign and the absence of a 16pi^2 factor when ordinary far fields are used. If FF4 columns were used, G_h would instead contain their Gram divided by 16pi^2.

## P2. Exact real direction and entrance cost

At Psi=Id the first coefficient variation for a real ambient vector V_geom is

    j'_V=div V_geom,
    C'_V=(div V_geom)I-DV_geom-DV_geom^T,
    B'_V(v,z)=int [C'_V grad v.grad z-k^2 (div V_geom)vz].

The moment derivatives in these coordinates are zero. Differentiating B(w_j,N)=0 proves w'_j=-T_N B'_V w_j; consequently Z'_ij=B'_V(w_i,w_j). Define M and g exactly as in the statement. These are six REAL equations for six REAL variables; no complex controls are introduced.

The limiting real Jacobian in the original Frobenius basis is

    L_alpha,beta=-R^3 q0^2 int_S2 chi_cav
            (Y_cav^T T_alpha Y_cav)(Y_cav^T T_beta Y_cav),
    R=z1/k, pi<z1<3pi/2, q0=N_phi k j1'(z1)<0.

It is negative definite: a quadratic form zero on the open positive-cutoff patch vanishes identically, and evaluation on coordinate axes and pairwise sums determines its six coefficients. BE009 (4.2)-(4.5) bounds lift replacement and second derivatives; AFFC (6.2)-(6.3), (8.4)-(8.5) include the actual root and uniform derivative inverse, J_L=2||L^-1||, in the original selection requirements. This uses the original selected h, not a further decrease. Hence M is invertible at beta(1),u1 with ||M^-1||<=J_L in the inherited range. More exactly one can use J_*=||M^-1||. The unique prescribed direction is xi=-M^-1 g. Direct multiplication gives Re Z'_[W+X]=0, X=sum xi_alpha X_alpha. No unused direction remains.

Here are all constants in the inexpensive-control bound. Let Q_* be a bound for physical H1 composition by T_*^-1, and C_lift the original uniform constant in ||w_j^ref-phi_j||_H1<=C_lift(h^(3/2)+|u1|). Define

    c_W=||C'_W||_Linf,op + k^2||div W||_Linf,
    E_W^2=sum_j ||w_j||_(H1(Omega* intersect supp W))^2,
    Ebar_W^2=3 Q_*^2 C_lift^2(h^(3/2)+C_A h^3)^2,
    xibar=J_* c_W Ebar_W^2.

The transported supported modes vanish on supp W. Indeed ||DT_u-I||<1/2 and T_u(x0)=x0 put their support inside radius (3/2)R<9pi/(4k) about x0. The torus collar support has distance at least 8/k-3delta/2>29/(4k) from x0. The strict gap is positive. This does not assert disjointness of the entire radial cutoff from W. Cauchy-Schwarz for each matrix entry and then the Frobenius norm gives

    ||g||_F<=c_W E_W^2<=c_W Ebar_W^2,
    |xi|<=xibar.

The O(h^3) conclusion has exactly the named constants above. It is a control bound, not a response budget. If X_alpha=H_alpha composed T_*^-1, then

    H_alpha(x0+r omega)=R chi_rad(r) chi_cav(omega)
                           (Y_cav^T T_alpha Y_cav) omega,
    P_m=(sum_alpha ||H_alpha composed T_*^-1||_Cm^2)^(1/2),
    ||X||_Cm<=P_m |xi|<=P_m xibar.

These norms use the ACTUAL cutoffs. To recover scale explicitly, put z=k(x-x0) and Hhat_alpha(z)=k H_alpha(x0+z/k). Then D_x^r H_alpha=k^(r-1)D_z^r Hhat_alpha, with chi_rad(|z|/k), not a newly rescaled cutoff. Chain-rule factors of T_*^-1 are included in P_m. No k or cutoff derivatives are set to one.

## P3. Complete loaded response and source-correlated attack

Set t=h^3 exp(-mu_ch/h), fixed along this task; H=w/t, P=Obs(H), F=F_h/t (ordinary far-field columns), G=F*F, K=(Z/t^2)^-1, b_hat=b/t=4pi F(-d), gamma=t alpha. Then

    U_*=H gamma+v_bg,   K^-1=Re Z/t^2-ikG,   K^-1 gamma=b_hat.

There is no extra t multiplying H gamma. Let Bobs=Obs(v_bg-U_C), an outgoing difference; U_C is the fixed original housing background. The observation map O on V takes its sphere45 trace to the complete outgoing annular/FF4 observation. Derivatives of U and v_bg are outgoing, so O applies to them. It need not identify an arbitrary total incident field with an outgoing extension.

For the fixed prescribed total direction V_geom=W+X, put D=B'_[V_geom]. Differentiation yields

    dot H=-T_N D H,        dot v_bg=-T_N D v_bg,
    dot Z_ij=D(w_i,w_j),   dot b_i=-D(w_i,v_bg),
    dot F=ordinary_far_field(dot H),
    dot b_hat=4pi dot F(-d),
    dot G=dot F* F+F* dot F,
    dot gamma=K(dot b_hat+ik dot G gamma).

For example dot b_i=L_p(dot w_i)=B(v_bg,dot w_i)=-D(w_i,v_bg); this verifies its sign independently. The last equation uses only entrance Re dot Z=0. The exact response is

    D_comp=-V0-dot Bobs-dot P gamma-P K[4pi dot F(-d)+ik dot G gamma]
          =O B_*^-1 D U_*-V0.                                      (P3.1)

The outer derivative is -V0, because the total-field shape derivative has Dirichlet value -q f. Every field here solves the full own-fluid problem. No low mode, evanescent tail or background is dropped.

Here is a genuinely source-correlated reduction. Write J_infty:Y->L2(S2) for extraction of ordinary far field (FF4 divided by 4pi), so ||J_infty||<=1/(4pi). Define

    R_Y=I+ik P K F* J_infty.

Regrouping (P3.1), without estimating the source terms independently, gives

    D_comp=-V0-dot Bobs-R_Y(dot P gamma)
                 -P K[4pi dot F(-d)+ik dot F* F gamma].              (P3.2)

For the ACTUAL columns, Q=F K F* satisfies

    K-K*=2ik K* G K,
    Q-Q*=2ik Q*Q,
    (I+ik Q)*(I+ik Q)=I-k^2 Q*Q <= I.                               (P3.3)

These follow by subtracting inverses of A-ikG and A+ikG, A=Re Z/t^2, and multiplying out. Thus the first response term in (P3.2) is contractive in ordinary-far-field L2 after applying J_infty. The contraction uses the linked load and radiation sign on this geometry; it is not an arbitrary resonant matrix example. It neither bounds the remaining bracket nor makes R_Y contractive in the required Y norm. Annular radial weights and angular derivatives in Y are not the L2 radiation pairing. No passage from that contraction to Y is made.

The same cancellation can be checked with the COMPLETE inverse. For any bounded complex-linear zeta on Y let z satisfy B(z,v)=zeta(Ov) for every v in V. Put p_zeta,i=zeta(P_i), and z_N=T_N(zeta O). Bilinear symmetry gives

    z=z_N+H K p_zeta,
    zeta(O B^-1 D U_*)=D(v_bg+H gamma,z_N+H K p_zeta).

The lift/lift term equals gamma^T(dot Z/t^2)K p_zeta=-ik gamma^T dot G K p_zeta. This is a transpose pairing, not gamma* dot G. The complement and both mixed terms remain. This establishes the full-inverse origin of (P3.2), rather than assuming a three-dimensional approximation.

## P4. Concrete bound obtained from this attack

All constants in this paragraph refer to the frozen instance. Let tau=||T_N||, C_O=||O||_(H1->Y), H1c=||H||_(C3->H1), B1c=||v_bg||_H1, and kappa=2/(k g_K). The original Gram reserve gives ||K||<=kappa. Retained physical transfer gives C_P=H_K+e_H^+(h)>=||P||, C_gamma=C_c+e_c(h)>=|gamma| and C_F=C_P/(4pi)>=||F||_(C3->L2). One may retain the sharper actual q=||F gamma||_L2; q<=C_F C_gamma. All three gamma components remain.

Let r_u=c_u h^2 be the original complex-u ball radius used by BE009 (6.4),(7.4), and d_u=r_u-|u1|. The old use of the half-ball Cauchy estimate at |u1|<=C_A h^3 is the retained radius requirement, d_u>=r_u/2; no new h is chosen here. Alternatively the same bounds below use the exact positive d_u without that simplification. Let C_Pan bound ||P(u)||_(C3->Y) on this ball. It is sqrt(3) times the full receiver trace-L1 bound divided by t times the fixed physical kernel bound K0^+, with all norm conversions. This is a bound on actual analytic coefficient solutions, not complex obstacles.

For completeness the background bound also extends to this coefficient ball: the residual of the fixed zero-extended U_C is the same aperture functional, independent of root controls; the complex-u complementary inverse bounds its H1 correction by C h^(3/2). The unchanged outer-aperture L4 trace and area O(h^2) give trace-L1<=C h^3; the complete housing Poisson kernel gives ||Bobs(u)||_Y<=C_Ban h^3. This reproduces the proof, rather than differentiating a real C0 assertion. Cauchy along a complex unit direction then gives

    ||D_u P[xi]||_Y<=C_Pan |xi|/d_u,
    ||D_u Bobs[xi]||_Y<=C_Ban h^3 |xi|/d_u.

Only these root derivatives are covered. Direct collar variation is estimated instead from the full complementary equations:

    L_P=C_O tau c_W H1c+C_Pan |xi|/d_u >= ||dot P||,
    L_B=C_O tau c_W B1c+C_Ban h^3 |xi|/d_u >= ||dot Bobs||.

One completely specified original-source bound for H1c is

    H1c <= sqrt(3) Q_*[||phi_1||_H1+C_lift(h^(3/2)+C_A h^3)]/t,

and B1c<=Q_*[||U_C||_H1+C_bg h^(3/2)]. The equal mode H1 norms follow from rotational symmetry. Keeping the actual operator norm H1c can only improve this bound. Let C_ev be the norm of point evaluation on the original spherical H2 norm (the supremum is finite by the same kernel/trace setting); it is not evaluation on L2. From (P3.2) follows the concrete upper price

    A_corr=||V0||_Y+L_B
         +(1+k C_P kappa C_F/(4pi)) L_P C_gamma
         +C_P kappa L_P [C_ev+k q/(4pi)].                           (P4.1)

Indeed dot F=J_infty dot P, point evaluation is applied through H2, and the bracket retains q=||F gamma|| rather than replacing it initially by independent load data. Formula (P4.1) is finite and complete, but unpaid. The direct collar part can contain 1/t; positivity/smallness of the desired correlated difference is not obtained by this majorant. The exact original source selector controls e_H,Delta_b,Delta_G,e_c,E_plus on a fixed housing and the original source parameter box. It contains no new predicate asserting a A_corr/S<1/48. The outer rule fixes a=(I,V0)_R/(4v0^2), before h. Neither a nor h may now be shrunk to repair this.

## P5. Different attack: full physical shape derivative and adjoint

For zero-wall smooth fields v,w put S_v=-(Delta+k^2)v. The divergence of

    V_geom(grad v.grad w-k^2 vw)
       -(V_geom.grad v)grad w-(V_geom.grad w)grad v

equals the strain integrand plus (V_geom.grad v)S_w+(V_geom.grad w)S_v. The fluid outward normal on material is -nu, whereas nu is the material-to-fluid normal. Its boundary flux is +(V_geom.nu)q_v q_w. Thus

    B'_V(v,w)=int_all_walls (V_geom.nu)q_v q_w
                -int [(V_geom.grad v)S_w+(V_geom.grad w)S_v].        (P5.1)

V_geom vanishes near the artificial sphere, so there is no missing outer boundary term. Approximation gives the same identity in the weak setting. Inserting the exact lift sources from P1 exhibits the nonzero root-support body/moment terms. They cannot be dropped as in a homogeneous pure-collar calculation. The transported density formula of P1 gives the equivalent differentiated-source equation, including Z' sigma and -Z div(V_geom sigma).

For the full U_* and the full transpose adjoint z of P3, both interior sources vanish. Consequently the independent physical calculation is

    zeta(D_comp)=int_all_walls (V_geom.nu)q_U q_z-zeta(V0).          (P5.2)

If zeta(y)=<y_test,y>_Y, conjugation is already in the first Hilbert slot of this definition; (P5.2) is still a bilinear wall product. For real energy one takes Re of the whole right side. This avoids W8's missing-Re error.

Define E_U^2=int_all_walls |V_geom.nu||q_U|^2 and
E_ad^2=sup_(||zeta||<=1) int_all_walls |V_geom.nu||q_z|^2.
Cauchy-Schwarz now gives the full-source bound

    A_wall=||V0||_Y+E_U E_ad >= ||D_comp||_Y.                       (P5.3)

This is an actual physical adjoint estimate, not a separately chosen resonant load. It includes cavity, channel, lip, housing and every hidden wall. Smooth local zero-Dirichlet estimates on a finite wall atlas give ||q_v||_L2<=C_q||v||_H1 for these homogeneous fields; C_q includes all physical chart widths, curvatures and k. With c_v=||V_geom||_C0 and a full inverse bound kappa_0, the fully forward upper price is

    A_adj=||V0||_Y+c_v C_q^2 kappa_0^2 ||L_p|| C_O.                 (P5.4)

Here ||U||<=kappa_0||L_p|| and ||z||<=kappa_0 C_O. Such a C_q is finite from the actual finite atlas and nested local estimates; no uniform-in-h value is asserted. It is a named unpaid physical price. This attack does not bound the SIGNED correlation in (P5.2) by S/(48a); the selector has no corresponding trace-adjoint inequality. This is missing evidence, not proof that the path fails.

A bound requiring no wall regularity constant is

    c_V=||C'_(W+X)||_inf+k^2||div(W+X)||_inf,
    A_raw=||V0||_Y+C_O kappa_0^2 c_V||L_p||.                       (P5.5)

At entrance kappa_0 may be taken as the physical conversion of AFFC (8.6), Q_*^2 C_design[1+2/(k g_K t^2)]. The reported actual sufficient A1 is min(A_corr,A_adj,A_raw). The minimum is of three upper bounds, not a claim that its normalized value is small. No scattering numerics or optimization was performed.

## P6. Exact second response on the affine control path

Because T_u is affine in u, Y_lambda=Id+lambda X EXACTLY. Its Eulerian velocity is v_Y(lambda)=X composed (Id+lambda X)^-1, and

    v_total(lambda)=W+(Xi_lambda)_*v_Y(lambda).

It is not the constant vector field W+X. At zero put A=D(W+X) and B2=D(DW W+2 DW X). The second material acceleration of Psi is DW W+2 DW X. There is no DX X term in that material acceleration, because the root path is affine. The Eulerian acceleration at zero is DW X-DX W-DX X. These formulas retain off-zero transport and do not assume support commutation.

From J'=A,J''=B2 at zero, direct differentiation gives

    j'=tr A,
    j''=(tr A)^2-tr(A^2)+tr B2,
    C'=tr A I-A-A^T,
    C''=j'' I-2 tr A(A+A^T)+2A^2+2(A^T)^2+2AA^T-B2-B2^T.

Define B_lambda'' using these coefficients (and their actual along-path versions). Twice differentiating B_lambda U_lambda=L_p gives

    U''=2 B^-1 B' B^-1 B' U-B^-1 B'' U,
    (F^c)''=-dot V_lambda
          -2 O B^-1 B' B^-1 B' U+O B^-1 B'' U.                   (P6.1)

All moving loads in the Schur description are included by this full equation. No complement inverse along the entire interval is needed. Where that inverse does exist, a separate consistency check gives

    Z''_ij=B''(w_i,w_j)-2 B'(w_i,T_N B'w_j).

Its real part is generally present. Entrance Re Z'=0 gives no constant Re Z along the finite affine path. The range, K2 and integrated geometry costs are specified in RANGE_AND_BUDGET.md. They remain unpaid for the consumer. This completes the finite author calculation, not the target proof.
