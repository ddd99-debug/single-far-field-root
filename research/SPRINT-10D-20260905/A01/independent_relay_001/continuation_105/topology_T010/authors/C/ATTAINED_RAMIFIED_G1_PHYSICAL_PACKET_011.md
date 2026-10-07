# AUTHOR C: actual ramified G1 branch, source/control bridge and finite physical step

AUTHOR_RESEARCH candidate, 2026-10-03. This additive packet uses the analytic-section derivation reconstructed in C010, rather than leaving C007's analytic premise assumed. The finite-dimensional arc is independently reconstructed below from the primary theorem and the actual old zero points. Initial conditional reports remain immutable. The result is a G1 author proof candidate inside OLD SECTION, subject to the lead's independent review and exact-object verification. It is not G2 or an original CB/SC result.

## 1. Exact inputs and the newly supplied analytic premise

Normalize k=1 and p(x)=exp(ix3). Use the exact C095 a,b,Qbar, v=1/10, u in [.08,.09], chi in S1, and its entire regular source q0(lambda), actual regular controls Q1,Q2 and complete outgoing solver. The incident of the selected section is

    I=(1-t)q0(lambda)+t p+sum_j c_sec,j Q_j(lambda).

The coefficients c_sec are UNSCALED, with no extra (1-t) multiplier. The SAME old construction returns both complete walls and the actual outgoing w such that U=I+w vanishes on both. All old infinite inverse, certificate and corrected physical foundation hypotheses remain; no old verdict is a premise for the new regularity conclusion.

C010 reconstructs A003's direct uniform complex perturbation estimate for the full normalized augmented operator, same-Q outgoing/incoming complexification, paired bilinear flux and common-domain induction. It proves real analyticity of this section into a fixed positive-width geometry space and fixed smaller actual physical recovery spaces. In particular

    c_sec(0,lambda)=0, Geometry(0,lambda)=Geometry_seed,
    d(t,lambda)=int_0^1 partial_t c_sec(rt,lambda)dr

is analytic, equals c_sec/t for t!=0, and has the exact seed value C_seed(u)(cos chi,sin chi)^T. This is the actual normalized selected map, not C104's response core.

The old complete section's degree argument gives an exact zero of c_sec for every sufficiently small positive t, and its UNIFORM expansion is c_sec=t C_seed e+O(t^2). The endpoint seed matrices are invertible by the unchanged old complete certificate. These are existence/expansion premises, not a simple-root certificate.

## 2. Primary finite-dimensional theorem and actual arc

The only external theorem used here is Bierstone--Milman, *Semianalytic and subanalytic sets*, Publications Mathematiques de l'IHES 67 (1988), 5--42, DOI 10.1007/BF02699126; paper_id=PMIHES_1988__67__5_0; theorem_id=Theorem 0.2; arXiv id=not applicable. Primary source: https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf. Its staged full PDF/text remain LOCAL_ONLY.

Complete applicable statement, in paraphrase: if X is a subanalytic subset of a real analytic manifold M of pure finite dimension n, then for every compact K in M there are finitely many real analytic maps phi_i:R^n->M and compact L_i in R^n such that the union of phi_i(L_i) contains a neighborhood of K and each phi_i^-1(X) is a union of coordinate quadrants. A quadrant specifies each coordinate as zero, strictly positive or strictly negative (Definition 5.4). Semianalytic means locally a finite Boolean combination of analytic equalities and strict inequalities (Definition 2.1). Subanalytic means locally a projection of a relatively compact semianalytic set in a finite-dimensional product manifold (Definition 3.1).

C read these definitions, the full Theorem 0.2 proof on printed pp.32--33 and its immediate Lemma 5.3, Theorem 5.1, Corollary 4.9, complement/distance and proper-image context in the supplied primary text. The theorem statement was also read in the staged page image. Its proof makes distance functions to closed subanalytic pieces analytic by proper uniformization, then makes their product normal crossing; local coordinate charts give quadrant preimages and compact lifts. The following explicit compact-lift argument is the finite-dimensional application. No theorem on an infinite-dimensional wall space is invoked.

Choose t_n down to zero and actual zero points lambda_n. Compactness of [.08,.09] x S1 gives a subsequence lambda_n->lambda*. Dividing the uniform control expansion by t_n gives C_seed(u*)e(chi*)=0. The endpoint invertibility excludes u*=.08,.09. Thus lambda* has an interior real coordinate chart, including a real lift of chi. On a small open three-dimensional parameter neighborhood M of theta*=(0,lambda*), the EXACT set

    Z={theta in M: d1(theta)=d2(theta)=0, t(theta)>0}

is semianalytic, hence subanalytic after restriction to relatively compact coordinate neighborhoods. Apply Theorem 0.2 with K={theta*}. The actual accumulating sequence has lifts y_n in the finitely many compact L_i. Pass to one i, then y_n->y0, then one of the finitely many quadrants Q containing all y_n. Thus y0 lies in closure Q and phi_i(y0)=theta*. Choose one y1 in Q and set

    theta(s)=phi_i(y0+s(y1-y0)).

For every sufficiently small s>0 each constrained coordinate has its required sign or zero, so theta(s) lies in Z. The arc is real analytic at s=0. Its t component is positive for s>0, so it is not identically zero; its convergent series has

    t(s)=kappa s^m+O(s^(m+1)), kappa>0, integer m>=1.

Shrink s_* so t_s>0 on (0,s_*], the arc lies in the section's analytic neighborhood, and

    (kappa/2)s^m<=t(s)<=(3kappa/2)s^m,
    (m kappa/2)s^(m-1)<=t_s<=(3m kappa/2)s^(m-1),
    |lambda_s|<=L.                                                   (P1)

The inverse s(t) parametrizes ALL t in (0,T], T=t(s_*). Both unscaled controls are exactly zero there. No multiplicity-one or rank-two root assertion was used. The real parameter rates satisfy

    t/t_s<=3s/m, |lambda_t|<=2L s^(1-m)/(m kappa),
    int_(t0)^(t1)|lambda_t|dt<=L(s1-s0).                              (P2)

The potentially unbounded t-rates are legal real rates, not extra complex controls.

## 3. Physical recovery, true center and bounded geometry rate

Choose fixed smaller spatial widths below the retained analytic annulus/inner width, and fixed pulled-back exterior spaces. Let G contain Phi,Q, the two uncentered and centered radial wall functions, and the true uncentered inner barycenter z. Use a fixed strong product norm; its radial components dominate C3 and sup norms, with chart constants absorbed once. Radial reparametrization is analytic in these fixed smaller spaces because the seed radial/angular Jacobians are nonzero. The true barycenter is

    z=[(1/4)int_S2 mu (R_A^unc)^4 dOmega]
           /[(1/3)int_S2 (R_A^unc)^3 dOmega].

Its volume denominator stays positive. Its material derivative is

    z_t=Vol(A)^-1 int_boundaryA (x3-z) h_A dS,

with actual area and material-outward normal velocity. Center BOTH bodies by -z e3. The analytic seed geometry is independent of lambda; analytic division by t in the fixed Banach space gives

    G(t,lambda)=G_seed+t W_G(t,lambda).

Let B0, Bt and B_lambda be suprema of ||W_G||, ||partial_t W_G|| and ||D_lambda W_G|| on one smaller compact parameter box containing the arc. These are finite ACTUAL constants supplied by the analytic section, not free velocity hypotheses. Then

    G_t=W_G+t partial_t W_G+t D_lambda W_G lambda_s/t_s,
    ||G_t||<=B0+t Bt+(3/m)B_lambda L(2t/kappa)^(1/m)=:V(t).              (P3)

Thus G is C1 in t through zero, with derivative W_G(0,lambda*), even when lambda_t is unbounded. Its cumulative upper bound is

    I(t0,t1)=B0(t1-t0)+(Bt/2)(t1^2-t0^2)
       +[3 B_lambda L/(m+1)](2/kappa)^(1/m)
                         [t1^(1+1/m)-t0^(1+1/m)].                   (P4)

One fixed positive physical width eta is retained throughout. Its local loss rate is W_width=0. This is a restriction within the old construction's already retained width, not a recovered or enlarged region. Actual normal speeds follow by dotting the derivatives of the actual wall embeddings with their actual normals; their fixed norm bounds follow from (P3). The conformal inner embedding derivative includes Phi'(Q exp(+-i theta))Q_t exp(+-i theta).

## 4. Exact source/control bridge after centering

Synchronize the spatial translation and phase:

    q_z(lambda;x)=exp(-iz)q0(lambda;x+z e3),
    Q_j,z(lambda;x)=exp(-iz)Q_j(lambda;x+z e3),
    w^c(x)=exp(-iz)w^unc(x+z e3).

This leaves p=exp(ix3) unchanged. D=partial3-i, so partial_z q_z=Dq_z with a PLUS sign. The regular/source expansion center is -z e3. On the actual zero arc the centered incident is I=(1-t)q_z+t p and its exact derivative is

    f_true=I_t=p-q_z+(1-t)[q_z,u u_t+i q_z chi_t+z_t Dq_z].            (P5)

For the current centered walls define E=Tr_B P_A, Mf=f_B-E f_A, and

    L(h_A,h_B)=-E(a h_A)+b h_B,
    a=partial_nuA U, b=partial_nuB U.

Both normals are material-outward. Set tau_i=e3.nu_i. Differentiating D U, or the synchronized translation, gives the exact whole-function identity

    L(tau_A,tau_B)=M D I=(1-t)M Dq_z.                                (P6)

The plane is killed by D. If h denotes the uncentered normal rate transported to current centered coordinates, and X=h-z_t tau the centered rate, then Lh+Mf0=0 with

    f0=p-q_z+(1-t)(q_z,u u_t+i q_z chi_t)

is exactly equivalent to LX+Mf_true=0. Hence the lead's positive sign and source-centering formula are correct; the source-center derivative occurs ONCE. The actual outgoing Eulerian derivative on the fluid is P_A[-f_true|A-a X_A]. It is defined by differentiating the pulled-back forward inverse and then the Eulerian field; no nonzero-parameter solution is evaluated inside its moving solid to justify this formula.

Let C_S(f) be the actual two-row compatibility response after the FULL high solve in C001/C006 and K_Q=[C_S(Q_1,z),C_S(Q_2,z)] at a centered state. The shifted sources in this formula are essential. At the seed K_Q=-I; the complete perturbation keeps it invertible in a fixed smaller neighborhood. C_S is real-linear, not complex-linear, and is not c_sec. Differentiating the actual augmented section at c_sec=0 gives

    C_S(f0)+K_Q D c_sec[(1,u_t,chi_t)]=0,
    t K_Q Dd[(1,u_t,chi_t)]=-C_S(f0)=0.                              (P7)

The last zero is the derivative of the extracted ACTUAL zero arc. It asserts no free choice of u_t,chi_t and no invertible finite-parameter root Jacobian. All terms c_sec,j DQ_j vanish only because c_sec is identically zero along this arc. Off the arc, both control derivatives and all source-center terms in C001 remain required.

For the actual transported profiles, the weighted constant is

    C0=-sum_j omega_j Cj,
    omega_j=int_B b_R Pj,S dS/int_B b_R dS.

The identity follows from the complete shell Green relation, retaining the inner normal source; actual real normal displacements contribute no imaginary normal-flux defect. Since both Cj are zero, the constant is zero. Actual areas, full high/low rows and both walls are retained. This does not divide by a possibly zero individual complex normal.

## 5. Source and full-field rate budgets, and an interior generating sphere

On the fixed entire-input compact, q_z, q_z,u, i q_z and Dq_z are uniformly bounded. Equations (P2)-(P5) give

    int_(t0)^(t1)||I_t||_input dt
       <=C[(t1-t0)+L(s1-s0)+I(t0,t1)].                              (P8)

The actual outgoing field has analytic recovery in fixed pulled-back truncated-exterior norms and full enclosing-sphere Cauchy/far-field norms. Write w(t,lambda)=w0(lambda)+t W_w(t,lambda). The seed w0 depends on lambda, so its derivative contributes D_lambda w0 lambda_t. That term is generally unbounded at zero but has dt integral at most C L(s1-s0). The remaining terms have the form of (P3). Thus the COMPLETE field and its complete radiation data have finite variation. A bound on geometry rates is not a bound on source or field rates at zero.

The old actual-source continuation lemma supplies the full coefficient estimate

    |c_l|<=C M(l+1)^4 R_conv^l/(2l+1)!!,
    R_conv=A exp(-eta_source)<a,

after fixing source width and A>a close enough, then shrinking the actual small radial neighborhood. The entire affine source is uniformly bounded on the required larger source compact. Choose ONCE R_gen with

    R_conv<R_gen<inf_(arc,omega) R_A^unc(omega).

The complete outgoing series, including all derivatives on |x|=R_gen, converges there. Its actual Dirichlet trace on that sphere generates the same whole exterior field; all real positive H_l(R_gen) are nonzero. The closed generating ball lies strictly inside A. No data at the open convergence threshold are used. After centering, translate its center to -z e3, preserving the clearance. This is the proved actual-source representation, not an evaluation of an opponent's physical solution in its solid.

## 6. Nonzero centered motion without C104

Write the centered radial wall pair as rho^c=t V^c(s), the true center as z=t Z(s), with both coefficient functions analytic in s. The exact seed identity M0q0(lambda)=0 holds for EVERY lambda. The actual forward Taylor estimate on a fixed C3 geometry neighborhood and compact source cylinder is

    M_rho q_z(lambda)=L_lambda rho+z M0Dq0(lambda)+R,
    ||R||_L2<=C(||rho||_C3^2+|z| ||rho||_C3+z^2),
    M_rho p=M0p+O(||rho||_C3).

C009 gives the full domain derivation: a cutoff deformation of the actual inner-fluid exterior, identity near the outer collar and enclosing sphere, with the full spherical outgoing DtN, the pulled Jacobians and resolvent Taylor estimate; outer evaluation occurs in a collar uniformly separated from the inner material. The one-sided inner trace supplies the shape derivative. This is uniform in lambda and never differentiates a selected root.

Divide the exact whole zero equation M_rho[(1-t)q_z+t p]=0 by t. The seed cancellation is exact at lambda(s), so the limit is

    L_lambda* V^c(0)+Z(0)M0Dq0(lambda*)+M0p=0.                       (P9)

The centered source term has the plus sign checked in (P6). Dq0 has degrees at most four, by the exact regular-wave derivative recurrence. But

    (M0p)_7=15 i^8 phi7(b)/H7(a) !=0.

The real Wronskian gives H7(a)!=0. If phi7(b)=0, its radial equation integrated against phi7 would imply

    0=int_a^b [r^2(phi7')^2+(56-r^2)phi7^2]dr>0,

because phi7'(a)=-a^-2 and b^2<49<56. The latter bound also follows directly from the seed formula: pi<22/7 and pi^2<10 give T=(-15+sqrt(160pi^2-375))/4<5, hence b=pi+sqrt(pi^2+T)<22/7+27/7=7. This uses no scan or numerical residual.

Thus V^c(0)!=0. Since t/t_s=O(s) and V_s^c is bounded,

    rho_t^c=V^c(s)+(t/t_s)V_s^c(s)->v0:=V^c(0).

For the fixed real L2-pair functional ell(h)=<h,v0>/||v0||, reduce s_* once so ell(rho_t^c)>=||v0||/2 throughout (0,T]. It follows for EVERY 0<=t0<t1<=T that

    ell(rho^c(t1)-rho^c(t0))>=(t1-t0)||v0||/2>0.                    (P10)

This gives temporal differentness of the centered pair from the full equation. It is separate from A(t)!=B(t), which follows from the nesting gap. No C104 estimate or acceptance is a carrying dependency.

## 7. Fixed normalized operator budget: precise reading of lead003

Do not infer control of an analytic weighted inverse from only a C3 wall displacement. Instead choose a FIXED sigmahat>0 with

    sigmahat+sup_theta log(1/|Q(theta)|)<H_retained

with strict slack on a small compact parameter box containing the arc. Use the actual Q-dependent normalizer (C010 equation C6), but put its domain and identified range on the same fixed A_sigmahat^p x C^2. Choose a fixed output normal width above all sigmahat+log(1/|Q|) and below H_retained. The actual analytic section composed with the complete normalized operator, normals, weighted constant and true K_Q maps is holomorphic on a neighborhood of this box, into fixed spaces. Consequently its finite-parameter derivative has a finite supremum C_op there.

For two arc points this gives, componentwise in the appropriate fixed norms,

    ||O(theta(s1))-O(theta(s0))||
       <=C_op[(t1-t0)+L(s1-s0)].                                  (P11)

The line segment estimate is made in a smaller convex parameter box where the composite is defined. No moving-width norm is differentiated. The lead's bound with the additional nonnegative I(t0,t1) therefore follows. This direct composite-parameter proof also avoids requiring the small physical radial width by itself to control an arbitrary normalized operator. Alternatively one may include the necessary strong analytic geometry norm in G before applying (P3).

At the seed/full local neighborhood the complete inverse Neumann margin, b_R nonzero multiplier margin, weighted denominator and K_Q inversion margin are positive. Their bounds persist at an actual positive state and have the continuity budget (P11), without a root-Jacobian claim.

## 8. An explicitly specified actual positive state and nonlinear step

After the shrinkings above, set s0=s_*/4, t0=t(s0)>0, and S0 equal to the actual entire section state at theta(s0). This is an attained state specified by its existence domain, not guessed coordinates. Let r0>0 be its minimum uncentered inner radius, src0 its generating-ball clearance, g0 its Euclidean nesting gap, j0 its remaining geometry/chart margin, beta0 its minimum normalized operator/projection margin, and mu0 its parameter-box margin. All are positive by the proved section neighborhood.

On [s0,s_*/2] set M_t=sup t_s, Vbar=sup max(1,V(t)), and

    Dg=1+Vbar M_t, Do=1+C_op(M_t+L), Dp=1+M_t+L.

These are finite constants of the actual branch. Define

    delta_s=min{s_*/8, r0/(4Dg), src0/(4Dg), g0/(8Dg),
                         j0/(4Dg), beta0/(4Do), mu0/(4Dp)},
    s1=s0+delta_s, t1=t(s1).

Then delta_s>0, s1<s_*/2 and t1>t0. The endpoint S1 is the actual section evaluated at s1. Equations (P3)-(P4) and (P11) give the finite displacement and all parameter/operator margins. In particular

    gap(t1)>=g0-2 I(t0,t1)>=3g0/4,
    clearance(t1)>=src0-I(t0,t1)>=3src0/4.

Radius, chart and operator margins retain at least a positive fixed fraction, and eta remains fixed. The same inequalities apply throughout the intervening arc. The t endpoint is not constructed by integrating an unsolved linear shape equation. All exact zeros are provided by the selected analytic section and actual arc; (P7) checks their derivative interface.

For topology, a positive small smooth radial graph is carried from its reference ball by a radial cutoff map that is the identity near the origin and adds the boundary radial displacement in an annular collar. Its radial derivative remains positive by the established small C1 norm, and its angular map is the identity. It is a diffeomorphism of the ball and extends to an ambient diffeomorphism. Thus each material is a genuine ball-like smooth domain with connected boundary and simply connected interior. Radial escape gives its COMPLETE exterior connected. Positive Euclidean separation prevents contact or crossing of the two nested bodies. Their common translation does not change any distances or topology.

The interior generating ball remains inside A, so no source is exposed. The outgoing field of A restricts to the complete exterior of B and vanishes with the same incidence on B; exterior uniqueness gives exactly the same scattered field and full complex far field for these two different AUXILIARY-incidence obstacles. Formula (P10) also makes S1's centered pair different from S0's. A positive remaining chart/parameter/operator margin and s1<s_*/2 provide an explicit local next-step reserve. This reserve remains inside OLD SECTION.

## 9. Restoring units, scope and first unproved arrow

For fixed original k>0 and d in S2 choose Oe3=d and set x=O y/k. Materials, source centers, radii, gaps and physical displacement bounds are scaled by 1/k. The incident plane becomes exp(ik d.x) with affine coefficient t; the auxiliary regular source coefficient remains 1-t. Outgoing fields transform by composition, and their three-dimensional far-field amplitudes by the common factor 1/k and rotation. Full equality at a fixed arc state is preserved. The original coefficient-one plane problem is obtained only at t=1 with the auxiliary source removed; nothing here reaches that endpoint.

At author-proof scope, C010 plus the actual arc above supply the premises formerly left conditional, and (P3)-(P11) give the requested actual G1 rates, all-tail response, positive-width finite nonlinear step, interior sources, topology and temporal differentness. Mathematical proof content, independent acceptance and stage promotion remain separate. G1 is a candidate for the lead's complete review packet, NO_NEW_TERMINAL_BRIDGE. The simple-root question is bypassed, not proved. No G2 follows from selecting a positive state or shrinking this neighborhood.

Exactly one first unproved mathematical arrow beyond this candidate: establish a protected state region and zero-control continuation BEYOND the old SECTION neighborhood with complete operator/source/geometric bounds there. No such estimate is proved by this role. Original CB/SC remain UNRESOLVED.

Reproduction: read the hash-bound original complete equations, C010's uniform analytic reconstruction, the identified primary theorem and its proof, then the exact arc/division/translation/Taylor/integration arguments above. No floating scattering, scans, certificate replay, executable mathematical computation, test, reviewer/service request or lifecycle operation was used. The lead003 check requires only the explicit source convention Q_j,z and fixed-normalized-space interpretation in sections 4 and 7 above.
