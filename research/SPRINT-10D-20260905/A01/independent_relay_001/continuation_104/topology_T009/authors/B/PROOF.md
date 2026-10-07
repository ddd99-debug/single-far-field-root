# C104 AUTHOR B — actual source correction and its researched boundary

Terminal verdict: CHECKPOINT.
Contribution class: NO_NEW_TERMINAL_BRIDGE. AUTHOR_RESEARCH only.
RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra/ultra; backend UNKNOWN.

Later bounded additions: ACTUAL_FINITE_TARGET_GAP_004.md gives the all-real-center local changed-geometry test. OPTIMIZED_LEGAL_SOURCE_TEST_005.md is the final requested main test with legal source optimization, the actual whole-wall combination norm and the same unresolved joint arrow. Neither addition inherits review or verification.

## 1. Statement, hypotheses and actual state origin

The proposed construction seeks different strictly nested smooth ball-like materials A compactly contained in B, normalized equation (Delta+1)U=0, with both whole zero Dirichlet walls, source g=(1-t)q_z+t p, p=exp(i y3), real u,v,chi,z, and c1=c2=0. The principal target is t=1; the fixed intermediate target is t=1/2. This lane constructs neither target and proves no class-wide impossibility. All fluid and source variables are retained.

The exact auxiliary seed is a=-pi+sqrt(pi^2+T), b=a+2pi, T=(-15+sqrt(160pi^2-375))/4. Put H_l=j_l+i y_l, phi_l(r)=j_l(r)y_l(a)-y_l(r)j_l(a), zeta=u+i v and

    q0=e^(i chi)[-i H0(a)j0(r)-i zeta H3(a)j3(r)P3(mu)],
    q_z(y)=e^(-iz)q0(y+z e3),  p(y)=e^(i y3).

Here H_l denotes the radial Hankel function, and Hmat below denotes the shell spectral matrix. They are different objects. The seed has whole double zero U0=e^(i chi)(phi0+zeta phi3 P3). Its complete axial eigenspace has real dimension two; the full spatial seed eigenspace has dimension eight. Only the axial class is used, but none of its angular degrees is discarded.

The old positive states used below are obtained as follows, and nowhere else. Fix ALL the C095 local-section hypotheses: the same X_L input ball, modulus interval I, strict initial and terminal analytic widths, corrected twelve-derivative meridian neighborhood, full normalized infinite matrix inverse, real projection with its complex-domain reciprocal, actual outgoing map, and directed finite certificate plus analytic tail. Fix v=1/10, lambda=(u,chi) in [2/25,9/100] x S1. The continuous selected map solves both entire walls with two real added Q controls. For g_t=(1-t)q0+t p its coefficients obey

    c_sec(t,u,chi)=t Cseed(u)(cos chi,sin chi)^T+O(t^2).

The complete interval certificate gives opposite nonzero determinant signs at the two u-boundaries. Thus for EVERY sufficiently small fixed positive t the two boundary loops have distinct winding. If no interior zero existed, normalizing the continuous coefficient map would homotope those loops, contradiction. Choose ANY zero; no simple root, differentiable selection or parameter-C2 of SECTION is asserted. At that zero both real controls vanish. The actual whole outgoing solution and both walls are supplied by the convergent old iteration.

Translate by minus the actual inner barycenter z e3 and multiply the field by e^(-iz). The source becomes exactly (1-t)q_z+t p and the complete walls remain zero. This defines the attained SET Z_t^sel. Its geometry and all fixed smaller analytic norms differ by O(t) from a corresponding seed, by the actual sum of the old increments. Its real geometry remains embedded, strictly separated and ball-like. These are OLD_LOCAL states. No positive-v interval beyond v=1/10 is required or claimed in this lane.

On a sufficiently small old neighborhood the entire axial shell cluster has rank two, by the isolated seed spectrum and the fixed-domain real energy/mass form. At a positive zero Re U and Im U are independent: otherwise U has constant phase on the shell, hence throughout the connected exterior by unique continuation, contrary to U=t exp(i y3)+O(1/r) on transverse paths with different fixed y3. Therefore the whole axial cluster is at eigenvalue one: Hmat=I2. No individual simple eigenvalue branch is used.

## 2. The actual complete first equation

Let P_A and P_B denote the respective physical outgoing exterior Dirichlet solvers, E=Tr_B P_A, and

    M f=Tr_B f-E Tr_A f,
    U_A[g]=g+P_A[-Tr_A g],
    U_B[g]=g+P_B[-Tr_B g],
    q_B[g]=partial_nuB U_B[g].

Every B evaluation of U_A is in A's true fluid. U_B is never evaluated in B's solid. The source is entire; only P_A or P_B's output is outgoing. At a full zero let a=partial_nuA U, b=partial_nuB U, with BOTH normals material-outward. For real normal speeds h=(hA,hB) and a true entire source variation f, the full Eulerian field is

    W=f+P_A[-Tr_A f-a hA],
    V=Tr_B W+b hB = Lh+Mf,
    Lh=-E(a hA)+b hB.                              (2.1)

The actual inner zero trace differentiates to W|A=-a hA. Neither a source on the inner wall nor a moving normal term is deleted. Tangential pullback of the value trace vanishes at a full zero; at a nonzero trial it must be retained in the nonlinear error. The complete source derivative is

    f=(p-q_z) t_dot+(1-t)(q_u u_dot+q_v v_dot+i q_z chi_dot+q_z,z z_dot).

The q_v term is algebraically valid at c=0, but using a v-variable inverse still needs its own domain proof. We keep v_dot=0 for the carrying old-local correction.

## 3. Bounded transmission check — no new inverse advantage asserted

Let phi_j be an actual real L2(Omega)-orthonormal basis of the ENTIRE axial eigenspace, beta_j=partial_nuB phi_j, T c=sum beta_j c_j, Gamma=T*T in actual surface measure, and Pi=T Gamma^-1 T*. Boundary Cauchy uniqueness makes Gamma positive definite. It is not a uniform quantitative lower bound over unprotected geometries.

For F=M g, Green's identity gives T*F=0. Let w_F be the shell Helmholtz solution with traces (0,F), orthogonal in the actual volume measure to the full eigenspace. Fredholm compatibility is exactly T*F=0; inversion is only on its complement. Write Nred F=partial_nuB w_F. Then

    R(g)=(I-Pi)q_B[g]=(I-Pi)(Nred-Lambda_out)F=:S F.  (3.1)

Proof: U_A|Omega=w_F+sum c_j phi_j, while U_B=U_A-P_B[F] in B's exterior. Subtract their actual normal derivatives, using the SAME normal nuB. This also checks the sign against MATH004_MASTER equation (3.2).

There is a concrete inverse on the compatible boundary spaces. For density r on B take the outgoing single layer V_B r with G(x,y)=exp(i|x-y|)/(4pi|x-y|), and set

    w_r=V_B r-P_A[Tr_A V_B r],   K r=Tr_B w_r.       (3.2)

It vanishes on A and has derivative jump q_ext-q_int=-r at B. Shell Green gives T*K r=0. Thus S K r=(I-Pi)r. Conversely the difference between any reduced shell lift and the outgoing exterior lift has the jump in (3.1); adding the appropriate shell eigenfunction makes the full jump equal S F. Outgoing uniqueness in A's exterior gives K S F=F. The kernel of K is exactly ran T: if its trace is zero, its exterior is zero, and the interior is a full shell eigenfunction with normal r. Therefore S is a bijection ker T* in H^(1/2) to the projected H^(-1/2) space. The boundary layer and fixed outgoing variational estimates give boundedness of K, and reduced shell estimates give boundedness of S on a fixed protected shell. This statement claims no uniform analytic-width inverse beyond old hypotheses.

On a differentiable curve of TRUE Hmat=I shells, at F=0,

    DR=S DF.                                      (3.3)

All pulled surface/Gram/frame changes are inside S_s. Their derivative multiplying F_s vanishes only at the exact zero; it is not omitted off that set. At second order R''=S F''+2 S' F' at the base zero, so the extra term disappears only for a complete tangent F'=0. Thus the admissible real geometric/source corrections are the SAME for the two residual formulations. A change of residual norms is not a new attainable physical correction.

## 4. Complete high solution and its true low/constant remainder

Phase-normalize a,b and M f by e^(-i chi). Set c0=v alpha/gamma, where alpha=-(ab)^(-1), gamma=-a^(-2) are the fixed seed constants. Use the genuine reflection operations

    R0 F=(zeta F#-conjugate(zeta) F)/(zeta-conjugate(zeta)),
    S0 F=(F-F#)/(zeta-conjugate(zeta)),
    b_R=R0 b, b_S=S0 b,
    J_b F=S0 F-(b_S/b_R)R0 F.

The full complex reciprocal of b_R is justified only in the old chart; no division by individual normal zeros is made. Let A_s h=c0 J_b E(a h), e_s(f)=c0 J_b M(e^(-i chi)f). Solve all physical rows n+3 with normalization

    D_n(Q)=(Q/Qbar)^(n+1)D_n(u),
    h_s(f)=B_s^-1 (e_s(f)_(n+3)/D_n(Q)),
    C_s(f)=(A_s h_s(f)-e_s(f))_(1,2).               (4.1)

B_s and every source vector are infinite. Source tails, backward tail coupling and tail-to-core feedback remain. C_s is real-linear; C_s(i f) is not i C_s(f). Recover the real outer speed from the actual R0 row. With true surface density J_B, put

    omega_j=(integral_B b_R P_j)/(integral_B b_R),
    d=-(1/c0) sum_(j=1,2) C_s(f)_j(P_j-omega_j P0).

The COMPLETE phase-normalized first residual is V=zeta d. This includes its generally nonzero constant component. The identities integral_B b_R e_s(f)=0 and integral_B b_R A_s h=0 follow by polarized real shell Green identities, since f is a genuine Helmholtz source. They force the displayed constant, and do not force C_s(f)=0.

For any complete full-zero tangent with U=sum c phi, shell Green with both wall normals gives

    T*V=-D(h)c,
    D_ij(h)=integral_A hA alpha_i alpha_j
             -integral_B hB beta_i beta_j.         (4.2)

Hence the old full augmented correction Lh+M(f+sum d_j Q_j)=0 ALREADY satisfies D(h)=0 at a positive zero. The Q_j here are diagnostic old augmented controls, not permitted additions to the desired final source. Their coefficients must independently vanish.

Independently reconstructing lead's refined feedback: use real shell basis V_R,V_S with e^(-i chi)U=V_R+zeta V_S. It is not presumed orthonormal; the actual mass gives the congruence to an orthonormal frame. Green and integral b_R d=0 give

    D(h)(1,zeta)^T=(0,-zeta integral_B b_S d)^T.

Real symmetry and Im zeta>0 imply D_RR=D_RS=0 and

    D_SS=(1/c0) sum_j W_j C_s(f)_j,
    W_j=integral_B b_S P_j-omega_j integral_B b_S.  (4.3)

Thus full post-high spectral feedback is one determined real scalar, not three unused geometric controls. W_j=0 at the seed and W_j=O(t) on Z_t^sel by the full old normal/area estimates. No lower bound for W, or rank of its pairing with actual source columns, follows.

There is also an exact alternating-correction test. With f fixed, all high equations uniquely fix hA, and the eliminated real outer equation uniquely fixes hB. Add any proposed real spectral speed k and restore those same whole high and real equations with the same inverse: the required correction is exactly -k. The loop returns to h_s(f). Reweighting or shifting the finite spectral parameters does not alter this elementary consequence of the FULL inverse. This does not exclude changing source parameters or solving a genuinely nonlinear joint system.

## 5. Source-specific old-local tail bound retained in the joint test

Choose fixed sigma,eta>0 with sigma+eta+max_I log(1/Q)<H_inf. The corrected C095 estimates and O(t) actual selected-state displacement give B_s-B_lambda=O(t) at both widths, with corresponding bounds for the true source and low rows. Let N be sufficiently late for the seed tail inverse, not an angular cutoff. In normalized coordinates the actual tail block T_s satisfies ||I-T_s||<3/4 after the old neighborhood is sufficiently small, so ||T_s^-1||<=4. Write h=(h_H,h_T). The exact block equation is

    h_T=T_s^-1(e_T-A_TH h_H),
    C_s still includes A_HT T_s^-1 e_T and A_HT T_s^-1 A_TH.

For f=p-q_z, the old radial bounds G_n=20000*70^n/(2n-1)!! and rho_n=16*7^(2n+1)/[(2n+1)!!(2n-1)!!] give

    ||h_T||_sigma <=4 {2 W_N(sigma)+C t exp(-eta N)
       +[20 sqrt(3) exp(3sigma) rho_N+C t]||h_H||_sigma},
    W_N(sigma)^2=sum_(n>=N) exp(2sigma n)(n+1)^(-1/2)G_n^2.   (5.1)

The stronger-width O(t) source perturbation yields the second term. The full seed backward coefficient bound and row/column Schur estimate yield the third. The deformed source tail is not asserted to remain factorial. This is precisely the old-local bound independently used in C102; it is not a new state region. It applies unchanged after identifying a joint full solution, since (4.2) then supplies spectral tangency. It cannot be copied to an unprotected geometry.

On Z_t^sel the exact old section coefficient expansion at its actual zero and the full resolvent perturbation give

    r=C_s(p-q_z)=O(t), r_i=C_s(i(p-q_z))=O(1),
    C_s((1-t)q_u)=O(t), C_s((1-t)i q_z)=O(t).       (5.2)

The O(t) upper bounds give no invertibility or source-relative lower bound for the two surviving equations. Equation (4.3) makes spectral drift for f=p-q_z at most O(t^2), while it still leaves the complete vector r. Small drift therefore supplies no missing radiation estimate. This conclusion does not assert a nonzero r at any unidentified selected zero.

## 6. Original p first, then the fixed half mixture

Fix one ACTUAL S in Z_(t0)^sel, 0<t0<1/2; abbreviate H=q_z, epsilon0=1-t0. On these actual walls M_S g0=0 and R_S g0=0. Exact complex linearity in the source gives

    M_S H=-(t0/epsilon0)M_S p,
    R_S H=-(t0/epsilon0)R_S p,
    M_S[(1-tau)H+tau p]=((tau-t0)/epsilon0)M_S p,   (6.1)

and the SAME identity for R_S using q_B of the OUTER material. For tau=1 the complete source change is epsilon0(p-H); for tau=1/2 it is (1/2-t0)(p-H).

Neither forcing becomes small by choosing t0 smaller. The full seed M0p has nonzero degree-one coefficient 3i[j1(b)-E1j1(a)], because phi1(b)=(b-a)/(a^2 b^2) and j1(b)-E1j1(a)=i phi1(b)/H1(a). Actual forward continuity on Z_t^sel preserves a strict nonzero test of M_S p. By the bounded local transmission map, the same nonvanishing holds for R_S p; a fixed-state injectivity alone would not have supplied a uniform bound without the protected-neighborhood estimates.

The old high solver does produce COMPLETE linear shape trials for these exact source changes:

    h_p=epsilon0 h_s(p-H),
    h_half=(1/2-t0) h_s(p-H).                      (6.2)

Their low compatibility vectors are epsilon0 r and (1/2-t0)r, so O(t0). Their weighted constant rows and spectral scalar are given by (4.3), not discarded. The shape norm is generally O(1), not O(t0). A nonzero lower bound in a fixed smaller norm follows from the complete seed source-specific tail (C102 A): centered h_seed has coefficients of type (b^2/a)^n/(2n-1)!! along at least one nonzero residue class, so is not zero. Compactness over the seed cylinder and the actual inverse/centering perturbation give a positive old-local lower bound. This only concerns the high trial at fixed source parameters; no lower bound is inferred for all possible source-parameter corrections.

The proposed bounded two-row rational LOAD certificate in COST_TEST_PLAN_003 was NOT RUN. Its extra numeric constant would only sharpen this same OLD_LOCAL fact, so it was abandoned after the lead's explicit direction to avoid extending preparation. There is no unreported numerical result.

Crucial nonlinear failure: the old analytic update requires e<=c delta^16 and gives geometry cost <=C delta^-15 e, remainder <=C delta^-40 e^2, with cumulative width loss 8 delta at a step. Smallness of the two core rows in (6.2) does not make the full source increment or geometry trial small. For an O(1) finite source jump the mixed source/geometry and quadratic shape terms are not O(t0^2), and no old estimate permits applying that update. Many tiny formal steps would instead require actually attaining each intermediate zero-control state with surviving margins. Those states and bounds have not been proved. This is the first failed use of the old bound, not a proof that the target states do not exist.

## 7. Secondary fixed-geometry source rigidity

This section is a concrete source-only countertest and is NOT promoted to the stage's main result. On ANY given smooth axial pair with complete axial E1 dimension two, suppose two task sources g_j=(1-t_j)q_(z_j,u_j,v_j,chi_j)+t_j p with 0<t_j<=1 produce whole double zeros. Their actual fields have the form U2=A U1+B conjugate(U1) in the shell, since U1 and its conjugate are independent. Unique continuation extends the relation in A's exterior. On rays (R,0,s), then R tending to infinity,

    t2 e^(is)=A t1 e^(is)+B t1 e^(-is)  for every real s.

Thus B=0 and A=t2/t1>0. The entire source g2-A g1 equals the outgoing field A s1-s2 on the exterior, hence is an entire outgoing Helmholtz field and is zero by the full spherical outgoing flux/regularity argument. If one t_j=1 and the other is not, this would annihilate its nonzero auxiliary monopole, impossible.

For both t_j<1, equality of sources gives equality of their smooth Herglotz densities

    (1-t2)e^(i(chi2-z2))e^(i z2 mu) P_(zeta2)(mu)
      = A(1-t1)e^(i(chi1-z1))e^(i z1 mu) P_(zeta1)(mu),
    P_zeta=-i H0(a)+zeta H3(a)P3(mu).

Injectivity here follows by all spherical moments of the entire field and polynomial density, with no finite-mode approximation. If z2-z1 is nonzero, applying (d/dmu+i(z2-z1))^4 to a nonzero degree<=3 polynomial is impossible: its matrix has nonzero constant diagonal on that polynomial space. Hence z2=z1. Compare the nonzero constant component and then P3: zeta2=zeta1 and (1-t2)=A(1-t1). Together with t2=A t1 this gives A=1, t2=t1 and chi2=chi1 modulo 2pi. Thus the same old positive pair cannot be retuned, even using u,v,chi,z, to p or to a different fixed t. This does not exclude a changing geometry path.

## 8. Scope, dependencies and first unproved joint arrow

All acquired corrections and estimates remain OLD_LOCAL. The full radiation transformation changes neither exact zero sets nor real tangent solvability; post-high spectral locking determines one scalar of the two true core coordinates. No actual new zero-control state, original-plane pair, half-mixture pair, singular crossing or protected state region has been obtained. No verifier or nonauthor review was requested by this author.

Exactly one first open arrow: obtain a complete source-specific zero-control correction on an actually attained state set beyond C095 SECTION, solving the residual after the full spectral/high feedback with both real core rows, true weighted constant row and positive cumulative nonlinear analytic/geometry margins.

Dependencies: the complete C095 central, infinite_inverse, corrected analytic_foundations, erratum and actual certificate source/payload for old existence and inverse only; C103 complete proof for the exact full axial seed and forward continuity only, without its mirror restriction being transferred; C102 B source-tail/core derivations and A full normal/source/center derivations in their stated OLD_LOCAL scope; MATH004 for correct provenance, independently checked by (3.1); C069 complete local physical/outgoing foundation. Current lead drafts were exposed and critically reconstructed in sections 4 and 6; they are author material, not independent evidence. No external paper result is imported.

Reproduction: read the hash-bound source entries in READ_LOG.jsonl, reconstruct the complete high inverse and actual old zero SET as in section 1, then verify (2.1), (3.1)-(3.3), (4.2)-(4.3) by shell Green and outgoing uniqueness; retain the source rows and full infinite estimates in (5.1). Equations (6.1)-(6.2) are exact source linearity followed by the actual full inverse. No executable mathematical calculation, float scattering, optimization, scan or old-certificate replay was performed.
