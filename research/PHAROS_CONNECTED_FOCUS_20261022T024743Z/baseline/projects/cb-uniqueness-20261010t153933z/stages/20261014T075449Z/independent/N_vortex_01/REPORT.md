# Fresh whole-object N08 check

Reviewer: native Pharos helper sub52, replacing the naturally completed N08 author seat. Stage: 20261014T075449Z. This report is advice, not a fact, submission, or native verifier acceptance.

## Verdict

**NO SUBSTANTIVE GAP FOUND AT THE STATED CONDITIONAL SCOPE.** I checked the entire current N08 statement and proof, including A–D, the source and energy constructions, both original wall returns, the full signed spectral reconstruction, the scope paragraph, and the author's failed-inference tests. The conclusion remains conditional on an actual rank-two interior zero arc. It proves neither an exclusion nor the existence of such an arc.

The statement-first reconstruction was frozen at **2026-10-14T14:20:10.791901250Z**, before author proof/results/comparison/reading notes, earlier independent source-audit advice, or MAIN22–25 originals. Its SHA256 is **f5348a1d2798abe2f68ea1113e37bced983eb702e9be7993d5f923b49b0698a1**. The reconstruction explicitly left the differentiated kernel estimates, moving-chart trace proof, energy matrix bounds and line regularization unpaid. The subsequent proof supplies these obligations; their details are checked below.

The mathematical object checked is bound to:

- STATEMENT.md: 8c73499407809b1537e10f3dbde4f92131833ab339a16847164d624ab50a60d6.
- PROOF.md: bdc1586c710311dec0a3ef06ee5fe8f525398b15fe6c1efe07dca050281ab9d1.

All ten entries in the author's SHA256SUMS.txt matched. The statement and proof were read in full, not inferred from RESULT. Reading boundaries and all source limitations are recorded separately in READING_EXPOSURE_LEDGER.md and SOURCE_AUDIT.md.

## Accepted entrance and domains

The three accepted inputs are ddd197d425ff2446, a47c11bc04d476f2 and ccec61f8b1a236b2. My one native getter failed; I used the task-authorized archived native records and checked their graph/source bindings. I do not claim a successful native retrieval by this helper.

The input use is exact: fixed k>0, fixed direction d, unit incident plane p, actual strictly nested smooth obstacles, complete connected own exteriors, material-to-fluid normals, and L=Delta+k² with L Phi=-delta. The original inner field U is smooth on the closed shell and zero on both walls. The full complex Dirichlet eigenspace E is retained at every occurrence. The source is the canonical a psi_a, and v_a is its unique original outgoing zero-inner-wall response. Adding an E vector is a shell variational operation, not a change of that outgoing response.

The source-defined all-H1 functional is essential. Generic H^-1(Omega) data would not determine a whole-wall conormal. Conversely the textbook weak-normal formula with an L2 Laplacian cannot simply be applied to this rough source. The accepted all-H1 construction and the H1 trace/lift give the specific normal. The new proof respects this distinction.

## A: bounded phase, actual asymptotics and special trace

**Exact phase and orientation (proof §§2–3).** The local inverse of (s,y) -> (s,Re U,Im U) gives Xi(s,z) with U(Xi)=z. At a frozen arc point, using z=D(s0)y produces a chart Psi(u)=u+O(|u|²) after an orthonormal ambient change, with volume Jacobian 1+O(|u|). The literal source times this Jacobian is

    F_s0(arg y)/|y| + E(u),     |E(u)| <= C |u|/|y|.

No derivative or modulus of continuity of phi_a is used in this representation. In the original normal chart, the actual phase circle map converges smoothly to arg(Dv), with inverse angular Jacobians uniformly bounded. Approximation of bounded phi_a by smooth functions in every finite Lp proves the stated uniform finite-Lp convergence. It does not prove uniform or pointwise source convergence; neither is claimed.

For the first moment, changing variables by the actual phase map moves all derivatives onto smooth geometric weights. Its limiting change of variables uses

    |d alpha| = |Dv|²/|det D| d theta.

It is valid for either sign of det D. The constant g_C contribution cancels by parity, and the resulting moment is

    M(s) = integral F_s(alpha)v(alpha)d alpha
         = -|det D(s)| D(s)^(-1) b_phi.

The weak moment error is O(R), even though the source has no asserted pointwise O(1) remainder.

**Three-dimensional value estimate.** The proof handles the full Newton kernel, not only a transverse two-dimensional model. A tube of radius b has source mass O(b²); its near-target contribution to the potential increment is O(b). On the far region, chart/kernel errors, the source error above, and the quadratic error in the target point each have an integrable majorant giving O(b). In spherical variables relative to the frozen tangent, the longitudinal angular moment vanishes and the normal angular integration contributes the factor 2. The remaining radial integral gives M/(2pi) log(1/b). Thus its sign is

    v_a(X(s,y))-v_C(s) = (c(s) dot y) log|y| + O(|y|),
    c(s)=|det D(s)|D(s)^(-1)b_phi/(2pi).

The Helmholtz-minus-Newton kernel and the actual outgoing boundary correction are smooth enough on this separated tube. Curvature and longitudinal dependence occur in the estimated errors. This pays the actual A3 coefficient rather than merely a formal transverse Poisson equation.

**Independent gradient estimate.** Proof §3 differentiates the kernel directly. Around the displaced target, a ball of radius comparable to b stays off the curve, where the source is O(1/b); integrating the gradient kernel gives O(1). The remainder of the near region uses its O(b²) mass and the b^-2 bound. Far-region geometric and source errors again give O(1); the model target-shift error is bounded by b times an integral of R^-2. The same first angular moment therefore yields

    grad v_a(X(s,y)) = N(s)c(s) log|y| + O(1).

This is not obtained by differentiating the O(|y|) value remainder. Bounded measurable source on each separated compact set and the locally integrable gradient kernel give C1 off the curve. Since D is invertible, bounded gradient across the arc is equivalent to b_phi=0; existing H1 regularity then gives local W1,infinity. No continuity of the gradient on the curve is inferred. Smooth fixed E additions, and families bounded in finite-dimensional E, preserve the coefficient.

**Smoothness of v_C (proof §4).** The singular part is written in moving exact-phase coordinates Xi(s+t,z). The phase argument z/|z| stays fixed when s is differentiated. All s derivatives of gamma(s)-Xi(s+t,z) vanish to first order at (t,z)=0. Each differentiated kernel is bounded by C_j/(t²+|z|²)^(1/2); differentiated source/Jacobian factors are bounded by C_j/|z|. Their product is locally integrable in (t,z) in dimension three. Cutoff derivatives are included; the complementary integrals stay separated from the moving target. The original correction is homogeneous and smooth on this fluid tube. Dominated differentiation at every finite order proves the special trace smoothness. No trace of arbitrary H1 data on a curve is used.

## B: both phase measures and full original data

**Phase measure (proof §§1,5).** Testing div J=0 with a small-rho cutoff times a periodic phase test has an error dominated by |grad U|² on shrinking sets 0<rho<2epsilon. Its integral tends to zero. It follows that the phase pushforward of mu dx is kappa dtheta. The actual regular arc ensures kappa>0.

Here mu=rho a is the bounded volume function, not the amplitude distribution's positive-part measure. Since rho>0 a dx-almost everywhere and mu<=||rho||infinity a, the a phase measure is absolutely continuous and its density has the asserted positive lower bound. Smooth submersion coordinates and an exhaustive partition of regular phase charts give lambda, m_g and n_g on every fiber component. Critical phase points have a=mu=0. No exceptional fiber is removed while keeping its weight.

**Covariance and E coefficients.** Conditional expectation is with respect to a dx, whereas current conservation concerns mu dx. The conversion is supplied by both U and conjugate U in the entire E: the normal equations make both first circle moments of the covariance vanish. This gives B2. The full coefficient vector C^(-1) beta is used with a real eigenbasis spanning E over C; positive definiteness is inherited from the accepted canonical minimization. No resonance coefficient is set to zero.

**Both layers.** In B3 the load mu u_l is bounded and integrable. Absolute kernel integrability justifies Fubini against both original walls. The identities p=S_+r throughout D_+ and p=S_-q+U on G_- give both displayed bilinear comparisons with the stated material normals. Their difference is precisely U=S_+r-S_-q in the shell. It is a checked identity, not an independent sign or vanishing restriction. The inherited amplitude/nodal/wall distribution is retained at its original scope and is not replaced by mu.

## C: complete local energy and all minimizing modes

**Coefficient and cutoff (proof §6).** In normal polar variables, rho²=R²(v^T Gv)+O(R³), mu=det G/(v^T Gv)+O(R), and the volume element is (1+O(R))R dR d alpha ds. The only logarithmic coefficient in the potential form is

    det G integral_0^(2pi) (v^T Gv)^(-2) d alpha
       = pi tr G/sqrt(det G) = gamma_C.

The epsilon²-gradient term has uniformly bounded transverse integral. The k² term, geometric/denominator errors and errors from w-w_C=O(R log R) are also uniformly integrable. Thus the full potential form, not just one selected term, has the displayed logarithmic coefficient.

The exact energy-minus-potential identity retains

    integral chi(|grad w|²-k²|w|²)
      + integral |w|² grad chi dot grad(log rho_epsilon).

The radial transition is separated from the curve. Near the curve, the longitudinal cutoff derivative is controlled because grad s dot grad rho=O(R). This makes the second term uniformly bounded; it is not declared zero.

**Invisible block and uniqueness (proof §7).** Write E=H plus K_C, with H any complement of the kernel of the actual curve restriction. On H the logarithmic Gram matrix is positive. Mixed entries are O(1); the K_C block converges to the stated quotient-energy form. If this latter form vanishes, z/rho is constant on an active connected punctured sub-tube. There Lz=0 and Lrho=a>0, forcing that constant to vanish; continuation inside the connected shell gives z=0. The same argument at positive epsilon uses Lrho_epsilon=rho_epsilon V_epsilon>0. Thus every positive-epsilon quadratic form is strictly positive on E and has a unique minimizer.

The full matrix has blocks

    [ log(1/epsilon) G_H + O(1), O(1);
      O(1), B_epsilon -> B_0 > 0 ],

with a visible linear term of logarithmic size and bounded invisible linear term. Its Schur complement controls all coefficients, including the invisible coefficients. Empty H or K_C blocks cause no omission. This proves bounded LOCAL minimizers and the minimum log(1/epsilon)d_C²+O(1). It supplies no bound for the global minimizers in ddd197.

**Finite energy equivalence.** If d_C=0, finite-dimensional closedness gives one fixed E adjustment cancelling the curve value on the active set. The independent value and gradient bounds then give an integrand bounded by C(1+|log R|²), hence the shrinking-tube estimate C delta²(1+|log delta|²). A nonzero c is compatible with this estimate. Conversely a nonzero continuous curve value on an active interval makes w grad log rho non-L2 with logarithmic radial divergence; subtracting the existing L2 gradient cannot repair it. This proves the stated iff, without assuming differentiability of a value-error term.

The whole-shell nonnegative energy dominates this local minimum for every epsilon-dependent E adjustment. A logarithmic lower bound is compatible with a 1/epsilon global law and is not a contradiction.

## D: actual curve functional, both returns and all spectral terms

**Exact near/far split (proof §8).** Both pieces are responses under the same complete original outgoing operator. A radius-delta near piece has source mass O(delta), curve value O(delta(1+|log delta|)), and a separated smooth correction O(delta). It retains the local c coefficient; the far piece is smooth for fixed delta. This does not make the two pieces freely selectable or physically independent.

**Averaging before projection.** At a regular zero, squaring a point Green pole and multiplying by a~1/R gives a logarithmically divergent local integral. It cannot be inserted into Q_a. In contrast the averaged kernel has the two estimates with w_0=1+|log R|:

    integral_C |G_-(gamma(s),y)| dnu_C(s) <= C w_0(y),
    sup_s integral_Omega a(y)|G_-(gamma(s),y)|w_0(y)dy < infinity.

Near the arc the latter reduces to an integrable radial logarithm squared; away from it separation and a in L1 apply. Weighted Cauchy–Schwarz proves the L2(nu_C)-to-H_a bound and the absolute double-integral bound. Hence Fubini yields B_a(h)=F_a(k_h)=(p,Q_a k_h)_a.

**Literal rough source and whole walls.** The accepted H1-to-H_a estimate makes a conjugate(zeta_h) a specified compact H^-1 source. The free potential uses the local H^-1-to-H1 construction, not a forbidden real-frequency Fourier inverse. Whole-wall absolute kernel integrability gives the literal layer integrals. Bounded approximations in H_a converge as H^-1 functionals, and their potentials and traces converge, identifying those integrals with the weak traces. Orthogonality to U in E removes exactly its shell pairing in the q formula; the r formula follows independently from its full original layer identity.

The actual h_*=v_C-Pi_H_C v_C is smooth, including the zero case. Consequently D2 is the actual obstruction d_C². Cauchy–Schwarz and the averaged-kernel bound give only 0<=d_C²<=C delta_a². A nonzero projected representer does not imply nonzero correlation with the unchanged p.

**Line regularization and FF4 (proof §9).** The normal bump source uses the true volume Jacobian. Its outgoing and incoming complete responses converge smoothly off C and in H_a. The normal logarithmic convolution is bounded by C(1+|log R|), square-integrable against a dx. The boundary corrections and both wall values/conormals converge by separation and the full exterior solution map. Far fields converge through a separated sphere. This justifies the Green identities before taking the line limit; no non-H1 logarithmic line field is tested in an H1-only identity.

With the manuscript's inner product convention, the outward sphere term is +2ik/(16pi²) when the integrand is partial_R(v_a) conjugate Z-v_a partial_R(conjugate Z). Rearrangement gives

    F_a(Z_h^out)-B_a(h)
        = -2ik/(16pi²) integral A_a conjugate(A_h).

Both q/r versions retain exactly this correlation. Inner zero extension yields L Z_h^0=-h nu_C+q_h delta_Gamma-, so the plane return is integral_C h conjugate p-A_h(d). The original response return remains delta_a²-A_a(d), with all outer E compatibility equations and r_va=Lambda_out t_a. Neither zero inner value nor h_* orthogonality sets the inner conormal or far field to zero.

**Full signed spectrum.** The H^-1 dual energy bound and complete Dirichlet basis give convergence of w_D in H_0^1 with every denominator lambda_n-k² off E. Lower negative denominators remain. The lift construction h_t is E-orthogonal and independent of the lift; all resonance modes are kept separately as e_v. Both wall conormal decompositions and the full e_v curve-work term are retained. The curve value of w_D is defined through v_a-h_t-e_v, not by restricting its H1 eigenseries term by term. For h_* only, the E curve-work term vanishes by its defined orthogonality.

## Failed inferences, coverage and progress

I checked the finite-dimensional logical tests in FAILED_TESTS.md in their stated algebraic role: bounded phase need not have pointwise composition control; canonical normal equations alone allow either zero or nonzero first circle moment; an r log r term can have finite local quotient energy after value cancellation; and a nonzero test vector need not correlate with the fixed p. These are not constructed matching obstacle pairs. No numerical computation or physical example was used.

All N08 proof §§1–10 and statement assertions A–D are accounted for above. SOURCE_COMPARISON, SOURCE_READINGS, RESULT, FIRST_FORMULA, ROUND_REPORT, OUTPUT_INDEX and SHA256SUMS.txt were read as their stated author/advice/provenance roles. The GM receipt was hash-checked, not opened, and its GM record was not retrieved. The entire ancestor fact cone, unrelated source-paper sections, MAIN22–25 originals and N07 original object were not independently audited. Those omissions are not hidden behind a whole-object claim.

**Genuine-progress grade: modest but real progress on the N route, as an advice assessment of this bounded N08 increment.** The rough bounded-phase source now has an actual three-dimensional coefficient and independently controlled gradient; its special curve trace and complete local minimization are paid at the claimed regularity. This is more than introducing notation or restating a projection. It resolves the technical obligations identified in the frozen reconstruction. The full source consumer also identifies why several tempting local contradictions fail.

It does not establish that the remaining physical implication is easier. The main difficulty still requires a new consequence of the same actual q/r pair controlling (p,Q_a k_h*)_a or the full original outer response. Even outer nonradiation would leave the separate opposite-inner-return requirement. No new verifier-accepted N08 fact has been produced; the 41 accepted facts reported by the assignment are not augmented by this review. This grade is not a fresh two-hour global portfolio audit, a novelty certification, or an allocation decision.

**N, X, CB and SC remain OPEN.** The bounded review stops here, with zero submissions, children, workers, account/model/Goal changes or automatic follow-on.
