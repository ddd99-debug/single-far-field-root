# B006: actual normalized monopole, complete reconstruction and centered-wall cost

AUTHOR_RESEARCH / NOT_SUBMITTED. Same bounded B context. This supplements, and does not edit or supersede the bytes of, the earlier finalized B package. No new state, continuation, reviewer, service or executable mathematical check is asserted.

## 1. Exact scope, attained states and fixed old norms

Work only on the actual centered selected zero SET Z_t^sel from the complete C095 section and its zero-control winding argument, for sufficiently small t>0. Fix v=1/10, u in [2/25,9/100], chi modulo 2pi, and epsilon=1-t. Both entire zero walls and both real controls c1=c2=0 hold. No differentiable selected branch is assumed. The complete axial shell eigenspace has real rank two; the full three-dimensional seed eigenspace has rank eight. No nonaxial claim is made.

Use the seed radii a,b and radial functions from C095/C103, with

    h0=-i H_0(a) j_0(r),
    h3=-i H_3(a) j_3(r) P3(mu),
    h_l,z(x)=e^(-iz) h_l(x+z e3),
    zeta=u+i v, H=e^(i chi)(h0,z+zeta h3,z),
    g=epsilon H+t p, p=e^(i x3), D=partial_3-i.

The physical load left by A004 is

    f=H0/zeta=e^(i chi)h0,z/zeta.                  (1.1)

Root's unphased trace load has exactly the same trace norm. For the REAL high solver, however, removing the phase means rephasing both the base normals and f. We never use complex linearity of the real wall response. Division by t is real and therefore commutes with this solver.

Fix the old positive analytic widths with spare margin, choosing sigma,eta>0 so that sigma+eta+max_I log(1/Q)<H_infinity. The input norm is

    ||y||_sigma^2 ~ sum_(n>=0) exp(2 sigma n)(n+1)^(-1/2)|y_n|^2.

The outer norm has width T=sigma+log(1/Q), and polynomial index p_*=1/4 in the orthonormal spherical basis. Use the corrected twelve-derivative common-meridian neighborhood, the old full normalized inverse, its complex reciprocal/normal bounds, and the entire old certificate-plus-tail hypotheses. Constants below depend on these fixed old budgets. They are neither new numerical constants nor bounds outside the old neighborhood.

The old iteration has e0<=Ct and sums sum delta_n^(-15)e_n<=Ct and sum e_n<=Ct. Thus the actual common-meridian displacement and modulus change are O(t) on the retained positive-width domain. Small C1 closeness to the concentric spheres gives actual real radial graph coordinates: the angular projection of each meridian is a diffeomorphism, and solving that coordinate change has uniformly bounded derivatives in a fixed smaller neighborhood. Cauchy bounds on a smaller retained annulus consequently give

    ||rho_A||_C^m+||rho_B||_C^m+|z| <= C_m t       (1.2)

for every fixed needed m. Centering subtracts the true inner barycenter; its size is O(t) by the volume formula and the uniform positive volume. This does not differentiate the selected map in t or lambda. In particular every sequence t_n->0 has, after a subsequence,

    rho_A,n/t_n -> h_A, rho_B,n/t_n -> h_B in C2,
    z_n/t_n -> Z, (u_n,chi_n)->(u_*,chi_*).         (1.3)

Indeed the quotients have bounded C3 norm by (1.2); compactness follows by equicontinuity of derivatives up to order two. The actual barycenter constraint gives the degree-one coefficient (h_A)_1=0. Only these LIMIT velocities may later be shown to have finite support; actual walls retain all modes.

The actual forward map M_S f=Tr_B(f+P_A[-Tr_A f]) has a uniform first shape/source expansion in these real graph coordinates. One way to see the needed remainder is to use the old holomorphic physical outgoing inverse with a fixed spare geometry/source margin. Its Cauchy estimates bound first and second derivatives; the smooth radial-coordinate conversion preserves the bounds. Equivalently pull the full exterior problem to a fixed domain and differentiate its bounded inverse; separated observation on B is smooth. The interior of B is never used to evaluate U_B. The resulting remainder is O(t^2) in whole-wall L2 for the O(t) perturbations in (1.2). This is a local physical forward assertion, not inversion of a resonant shell Dirichlet problem. All actual surface Jacobians and observation evaluation terms are included.

## 2. Exact high, core, constant and center reconstruction

Put a_S=e^(-i chi)partial_nuA U, b_S=e^(-i chi)partial_nuB U, both normals material-outward. Write E_S=Tr_B P_A. To avoid confusion, b_R and b_I below are the real phase components of b_S, not new boundary data. Define

    R_zeta F=(zeta F#-bar(zeta) F)/(zeta-bar(zeta)),
    S_zeta F=(F-F#)/(zeta-bar(zeta)),
    b_R=R_zeta b_S, b_I=S_zeta b_S,
    J_b F=S_zeta F-(b_I/b_R)R_zeta F,
    gamma=-a^(-2), alpha=-(ab)^(-1), c0=v alpha/gamma=v a/b>0.

Here F# is genuine coefficient reflection, preserving reality and, in the axial class, the full m=0 sequence. The complete seed cluster is used throughout. No individual zero of a_S or b_S is divided out. The full complex b_R reciprocal is available precisely in the old proved neighborhood.

For an entire incident variation f let

    A_S y=c0 J_b E_S(a_S y),
    e_S(f)=c0 J_b M_S(e^(-i chi)f),
    D_n(Q)=(Q/Qbar)^(n+1)D_n(u).

The COMPLETE high solution y and the real outer recovery k are

    y=B_S^(-1) ( e_S(f)_(n+3)/D_n(Q) )_(n>=0),
    C_j(f)=(A_S y-e_S(f))_j, j=1,2,
    k=-R_zeta[M_S(e^(-i chi)f)-E_S(a_S y)]/b_R.    (2.1)

No high row is removed. A head/tail split is only notation: y_T=T_S^(-1)(e_T-A_TH y_H), and the two core rows contain both source-tail and tail-to-head terms. The actual variable-Q normalization is essential. For a true source at an attained zero, shell Green gives both weighted identities integral b_R e_S(f)dS_B=0 and integral b_R A_S y dS_B=0. With

    omega_j= integral_B b_R Pj dS_B / integral_B b_R dS_B,
    J_S C= -e^(i chi)zeta/c0 sum_(j=1,2) C_j(Pj-omega_j P0),

the EXACT full physical equation is

    L_S(y,k)+M_S f=J_S C,
    L_S(y,k)=-E_S(e^(i chi)a_S y)+e^(i chi)b_S k. (2.2)

This includes the weighted constant row. The denominator integral b_R dS_B is nonzero by the old flux bound. At the seed b_R=alpha, dS_B=b^2 dOmega, omega_j=0; on the actual old set omega_j=O(t). The functions Pj refer to the actual transported angular coordinates; their pullbacks converge to the spherical ones. Their complete deformed profiles, surface Jacobians and phase are kept before taking a limit.

Let tau_A=e3.nu_A, tau_B=e3.nu_B and define the TRUE centered-volume functional

    ell_S(y)=|A|^(-1) integral_(boundary A) x3 y dS_A.

Since the current barycenter is zero, this is its derivative. The divergence theorem gives ell_S(tau_A)=1. Set

    s=ell_S(y), X_A=y-s tau_A, X_B=k-s tau_B.       (2.3)

The positive sign of the recovered source-center speed s is fixed as follows. DU has incident epsilon H_z because Dp=0. Its inner value is partial_nuA U tau_A, and its outer value is partial_nuB U tau_B. Exterior uniqueness and the B trace give

    L_S(tau_A,tau_B)=+epsilon M_S H_z.             (2.4)

A positive material translation has source-center derivative -1, confirming the same sign. Thus the unique full high/real response to epsilon H_z is (-tau_A,-tau_B), with C(epsilon H_z)=0. Combining (2.2)-(2.4) gives

    L_S X+M_S(f+epsilon s H_z)=J_S C,
    M_S f=J_S C-L_S X-epsilon s M_S H_z.           (2.5)

This is the requested reconstruction for f/t as well, after dividing every term by t. The center rate is s/t; it is not an additional physical core control. In particular ell_S(X_A)=0 does NOT recover s from X_A.

In fixed whole-wall L2 pullbacks the exact forward bound is

    ||M_S f||_L2 <= K (||X_A||_L2+||X_B||_L2+|C|+|s|). (2.6)

Multiplication by the actual normals, separated propagation E_S, J_S and epsilon M_S H_z are uniformly bounded there. Analytic old norms dominate these L2 norms. Therefore a trace lower bound directly lower-bounds this AUGMENTED vector, including s. It does not by itself lower-bound the core, or the centered pair, or imply s/t->0.

## 3. A genuine countertest to the automatic center inference

At each actual state take the legal source-center variation f_tr=t epsilon H_z. Real linearity and (2.4) give exactly

    y=-t tau_A, k=-t tau_B, s=-t, X_A=X_B=0, C=0.  (3.1)

Nevertheless M_S f_tr/t=epsilon M_S H_z has a nonzero limit. To verify this without guessing a column, put Delta_l=j_l(b)-E_l j_l(a)=i phi_l(b)/H_l(a). The exact recurrence yields

    partial_3(j_l P_l)=l/(2l+1) j_(l-1)P_(l-1)
                         -(l+1)/(2l+1)j_(l+1)P_(l+1).

Since M0 h0=M0 h3=0, the -i source term is retained but annihilated at this seed only. Consequently

    M0 D(h0+zeta h3)
       =i H_0(a)Delta_1 P1
           -i zeta H_3(a)[(3/7)Delta_2 P2-(4/7)Delta_4 P4]. (3.2)

The degree-one coefficient is -H_0(a)phi_1(b)/H_1(a), nonzero; the degree-four coefficient is -(4/7)zeta H_3(a)phi_4(b)/H_4(a), also nonzero. All Hankel denominators are nonzero on positive real radii by the Wronskian. The complete C103 seed proof supplies phi_1(b),phi_4(b)!=0. This also gives a uniform positive lower bound for ||epsilon M_S H_z|| on sufficiently small actual old states, independently of chi. There is no new numerical check.

Thus 'X/t,C/t small implies s/t small by center recovery' is false as a general inference. This example does NOT refute the specific monopole assertion. Its centered total source variation f_tr+epsilon s H_z is zero, so its physical meaning is exactly the removed translation/source gauge.

## 4. Uniform old bounds for the particular monopole response

For the specific f in (1.1), the round response vanishes at every parameter in the compact old cylinder. The actual O(t) geometry, synchronized center shift and bounded physical-forward derivatives imply

    ||M_S f||_(T,p_*) <= K t,
    ||y||_(sigma,p_*)+||k||_(T,p_*)+|C|+|s| <= K t. (4.1)

For the first estimate use a fixed spare output margin before identifying the actual T=sigma+log(1/Q); the translated entire source is uniformly controlled on the old larger compact. The second follows from the FULL high inverse at these widths, finite low evaluation, the actual real outer recovery and the bounded true barycenter functional. This is a source-specific cancellation of the trace; applying a generic bound to the unbounded source f/t itself would lose it. Fixed higher real norms follow by shrinking the positive analytic width once, with fixed constants.

Hence C/t and s/t have convergent subsequences. This does not say they tend to zero. The normalized tangent load f/t is not a new finite source inside the old local input ball, and (4.1) supplies no nonlinear step for that load.

## 5. Root's trace contradiction, reconstructed with signs and constants

Suppose an actual old sequence had ||M_S f||_L2/t->0. Take (1.3) and let tau0=(P1,P1), k_geom=(h_A,h_B)+Z tau0. The physical first derivative of the monopole trace is

    L0(k_A,k_B)=-gamma E0 k_A+alpha k_B,
    E0 P_l=E_l P_l,
    M_S f/t -> e^(i chi_*)/zeta_* L0 k_geom.       (5.1)

The PLUS sign in k_geom follows from M0(partial_z h0,z|0)=M0 D h0=L0 tau0. This identity is for the separately matched monopole, and includes the synchronized -i h0 term. The latter has zero seed trace. Uniform Taylor expansion in Section 1 justifies (5.1) without any derivative of u_n or chi_n.

For real k_A,k_B, L0 k_geom=0 forces for every l outside {0,3} that k_A,l=k_B,l=0: Im E_l=-phi_l(b)/|H_l(a)|^2 is nonzero. (This minus sign follows directly from H_l(b)/H_l(a).) The C103 all-degree proof establishes this for ALL l, with the high degrees excluded by the radial energy identity, not by a cutoff. At the two resonant degrees E0=a/b and E3 are real, so

    k_A=x0+x3 P3,
    k_B=x0+(b E3/a)x3 P3.                          (5.2)

Centering gives h_A,1=0 and therefore Z=0. If the root's additional spectral check is retained, the complete Hadamard form in the unnormalized basis (phi0,phi3P3) has

    D_33=(4pi/7)x0[1/a^2-1/(b^2 E3^2)].           (5.3)

The x3 terms integrate P3^3 and vanish; D_00=0 and D_03=0 for (5.2). The full H=I2 constraint implies D=0 by the actual mass/energy pullback; the bracket in (5.3) is nonzero, so x0=0. This checks the root's constants and congruence-invariant zero condition; these numbers are not claimed to be an orthonormal eigenvalue derivative. The final contradiction below already works with (5.2), so it does not require this extra spectral elimination.

Define L3(k_A,k_B)=-gamma E0(P3 k_A)+beta P3 k_B, beta=-1/(b^2 E3). Dividing the ACTUAL zero equation M_S[epsilon H+t p]=0 by t, retaining its source-center and both wall variations, gives

    L0 k_geom+zeta_* L3 k_geom+e^(-i chi_*)M0 p=0. (5.4)

For (5.2) the first two terms have angular degree at most6. The plane has degree-seven coefficient

    (M0 p)_7=15 i^8 phi_7(b)/H_7(a) !=0.          (5.5)

Indeed if phi_7 vanished at b, its nonzero radial Dirichlet function would have positive energy integral integral_a^b [r^2|phi_7'|^2+(56-r^2)|phi_7|^2]dr, contradicting its ODE, since b<7. This is one exact functional of the complete equation. It proves the root's existential trace lower bound on the actual fixed-budget old set. No core-only conclusion follows.

## 6. Center-aware repair: even the centered physical wall pair cannot be o(t)

The following strengthens only the response conclusion, not the attained-state scope. There exist c_X>0 and t0>0, dependent on the same OLD budgets, such that for every actual selected zero with 0<t<t0,

    (||X_A(f)||_L2+||X_B(f)||_L2)/t >= c_X.        (6.1)

Here X is the high-solved centered pair for the determined monopole (1.1), not an arbitrary new source choice. The core is NOT required to vanish. In particular the full centered pair-plus-core vector also has a lower bound, without adding a center coordinate to its norm. Equation (6.1) needs the extra argument below; it is not a consequence of (2.6) alone.

Proof by contradiction. Suppose X_A/t,X_B/t tend to zero in their L2 pullbacks along actual states t->0. Take the geometric/source subsequence (1.3), and from (4.1) take

    s/t -> A in R, C/t -> c in R^2.

The operator L_S is uniformly bounded from the two L2 wall spaces to outer L2, so L_S X/t->0. Also omega_j->0, the actual angular coordinates and surface factors converge, and (3.2) gives the limiting source-center trace. Dividing the exact (2.5) by t and using (5.1) yields, WITH ALL PHASE AND ZETA FACTORS,

    L0 k_geom + A zeta_* M0 D(h0+zeta_* h3)
         = -zeta_*^2/c0 sum_(j=1,2) c_j Pj.       (6.2)

No assertion A=0 or c=0 was made. The weighted constant row has been kept before the limit; its contribution here is zero because omega_j=O(t) and C/t is bounded. Even a remaining constant would have degree zero and would not change the next argument.

By (3.2), every term on the right of L0 k_geom in (6.2) has degree at most4. For EACH l>=5, therefore,

    -gamma E_l k_A,l+alpha k_B,l=0.

Both geometric coefficients are real. Since Im E_l!=0 for all l>=5, k_A,l=k_B,l=0 for ALL these l. Thus the LIMITING actual-state velocities k_geom have degree at most4. This is not a finite-mode ansatz for the actual wall or inverse. It uses the full source equation and all nonresonant high modes.

Return to (5.4), which comes from the separately known full affine base state, not from the monopole trial. Multiplication by P3 sends polynomials of degree<=4 to degree<=7, and E0 preserves each angular degree. Hence L0 k_geom+zeta_* L3 k_geom has degree<=7. But

    (M0 p)_8=17 i^9 phi_8(b)/H_8(a) !=0,          (6.3)

because the same radial energy identity has 72-r^2>0 on [a,b]. Equation (5.4) is impossible in degree8. This proves (6.1) by the sequential criterion for a uniform positive liminf. Actual L2 norms with their true Jacobians are uniformly equivalent to the pullback norms; the conclusion transfers to the old analytic pair norm through its fixed L2 embedding.

For just the pair-plus-core claim proposed by the lead, one could instead assume C/t->0. Then (2.5), ||Mf||=O(t), and the nonzero uniform norm of epsilon M H_z imply s=O(t) directly. Its subsequential limit is still an arbitrary A, not zero. The same degree4/degree8 argument follows with c=0. Section 4 explains why, with the existing complete high inverse, the stronger pair-only statement is available: C/t need only stay bounded.

## 7. Which response is controlled, and the remaining gap

The root trace argument controls ||M_S f||/t. The exact reconstruction alone converts this into a lower bound for (X_A,X_B,C,s)/t. It DOES NOT justify deleting s. The actual source-center counterexample (3.1) pinpoints that failed inference.

The extra monopole-specific contradiction in Section 6 controls the physical centered pair X(f)/t itself. Therefore, for A004's determined real-rate trial, its centered pair

    X_total=-(u^2+v^2)/(t u) X(f)

is bounded above by the old estimate and bounded away from zero in the same physical pair norm. The multiplier (u^2+v^2)/u is positive and bounded above/below on the fixed cylinder. This supplies non-negligible physical cost for THAT trial. It neither solves C(f)=0 nor bounds |C(f)|/t below. The core may be smaller while geometry carries the mismatch; no core-only inequality has been derived. Other legal-rate combinations have not been excluded.

The positive constants are existential old-local constants. No numeric value, new protected t interval beyond SECTION, uniform larger-geometry inverse, signed fold, cumulative path cost, nonlinear step, t=1/2 state, t=1 state or class-wide uniqueness follows. The bounds hold at actual attained states before the estimate. No trial source f/t is promoted to an allowed finite source or a solved nonlinear perturbation.

First open joint arrow: obtain a complete legal-source zero-control correction on an attained region beyond C095 SECTION, canceling BOTH actual core rows with the complete high/constant/spectral feedback and a positive cumulative nonlinear analytic/geometry budget. The present local lower bound does not close it.

## 8. Dependencies, exposure and reproduction

Root ROOT_MONOPOLE_TEST_002 was read in full. Exact carrying local inputs are C095 central.tex (local section and winding), infinite_inverse.tex (full high inverse and Hilbert completion), analytic_foundations.tex (corrected normal bounds, deformed real inverse, propagation, iteration), with the previously read ERRATUM_1364 and certificate/tail payload. No certificate was rerun. C102 B SOURCE_SPECIFIC_LOCAL_ESTIMATE supplies the explicit actual-state two-width perturbation bookkeeping reconstructed here. C103 PROOF Lemma1 supplies the exact all-degree radial enumeration; its mirror-wall conclusion is not used. C103 B PHASE_CONSTANT_ROW_ADDENDUM and staged C103_CENTER_SIGN_CHECK supply the constants/sign conventions rederived in Sections 2-3. The complete C069 forward foundation was already read in the prior lane; the present physical Taylor argument is also supplied by the same local analytic inverse.

B's SHARED_RECONSTRUCTION_001 was saved before the lead's subsequent center-aware degree4/degree8 repair was received. That lead message was then read and its phases checked; this final synthesis is author work, not nonauthor review. No new A or C resumed result was read for this proof.

Reproduce by differentiating the true two-wall values, using the weighted flux and (2.4), then the exact derivative recurrence (3.2). Use the full real sequence equation to obtain the finite support of LIMIT velocities only, and test (5.4) with P7 or P8 as indicated. All algebra is written out by hand; no numerical, symbolic-executable, optimization, search, reviewer or verifier call is needed or made in this resumed lane.
