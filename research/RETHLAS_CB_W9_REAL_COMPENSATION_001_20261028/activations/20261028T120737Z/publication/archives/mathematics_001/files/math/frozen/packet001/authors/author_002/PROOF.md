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
