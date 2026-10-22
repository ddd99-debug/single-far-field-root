# Independent statement-first reconstruction — frozen before N08 proof exposure

Reviewer: native Pharos helper sub52, replacing naturally completed N08 seat.
Status: speculative reconstruction/advice, ZERO submissions and children.
This is not blind discovery: TASK_N_VORTEX_CHECK_01.md and N08 STATEMENT.md disclose the target claims. No N08 PROOF/RESULT/SOURCE_COMPARISON/FAILED_TESTS/SOURCE_READINGS, MAIN22–25, other review, worker report, or GM was read before this freeze.

## Actual exposure and accepted entrance

Read the bounded task, N08 STATEMENT.md in full, root PROBLEM.md, root OPERATOR.md (including historical steering), current MAIN_INSTRUCTIONS, formal TASK/MATH_TARGETS. Current-directory PROBLEM/OPERATOR were absent, so read the authorized parent-project originals. Historical clocks are not governing. Governing reserve 2026-10-14T17:54:19.309805Z, absolute stop 17:54:49.309805Z, desired natural return 15:10Z, subscription 5% reserve. Latest observed native guard snapshot at 14:15:48.251891Z reports 19% weekly remaining; no account/backend/model/Goal changes made.

One native fact_get(ddd197d425ff2446, with_proof=true) failed with isError and “Error executing tool fact_get”. Used the explicitly allowed fallback control/MAIN_NATIVE_GET_DDD197.json plus MAIN_FACT_BINDING_DDD197.json and SECTION_CORRECTION, actual graph/source hashes. Graph SHA256 71c8c791bdd9b2b7d459baabcd727f855efa895a03c671b76ac473d73cf04b82; accepted N06 source proof b5e265df27a398ac1e20c3337942f17e1980cd5261c2da6bb502ee97e7d8d4d0 and statement 6173f6040c8099af200e16035e0ffbd2994383ba81fe07f0561a0fdef38fb382 matched. Binding report was exposed as part of this accepted input, not used as a substitute for my proof reading.

Read ddd197 entire carrying statement, N06 proof §§0–4, 6–7, 11. Read a47c entire statement and carrying proof §0.3–0.4, §1, §4, §§9.1–9.3. Read ccec carrying statement through assertion 4 entrance, proof §§0.1–0.2, 0.5 and beginning §1; latter establishes actual own-fluid normal/Green/exterior/FF4 conventions. An earlier oversized combined retrieval was globally truncated; portions not actually visible are NOT counted as read. Exact inherited source texts remain to be audited later.

## A: reconstruction from the statement and original source

At a rank-two arc, U(X(s,y))=D(s)y+O(|y|²). Since U vanishes identically along the arc, tangential derivatives at y=0 vanish. With r=|y| and v=y/r, rho=r|Dv|+O(r²), J_normal=det(D) times the 90-degree rotation of y plus O(r²), and a=det(G)/(r|Dv|³)+O(1). The actual phase is a smooth circle diffeomorphism of alpha, within O(r) in smooth norms of alpha -> arg(Dv). Its absolute Jacobian is |det D|/|Dv|² at r=0, including det D<0.

Bounded phi alone gives finite-Lp continuity under smooth near-identity changes of circle variable; compact parameter dependence of D should give uniformity in s by approximation with smooth circle functions. It gives no pointwise O(1) source remainder. For the first moment one instead changes to the EXACT phase before comparing smooth coefficients. The g(gamma(s)) term vanishes by parity, and

    integral F_s(alpha)v(alpha)dalpha = -|det D|D^{-1} integral phi(theta)u(theta)dtheta.

Smooth coefficient errors after this change are O(r) even for merely bounded phi. Since Delta_y[(c·y)log r]=2c·v/r, L v_a=-f_a fixes c=|det D|D^{-1}b_phi/(2pi), with the positive sign displayed in the statement. The coefficient is one global first circle moment, not a chosen local source.

A route to the full 3D proof is to isolate the Newtonian near-tube kernel, straighten the tube, integrate the frozen longitudinal kernel, and identify the logarithmic first angular mode. Curvature, moving D, smooth g, Helmholtz correction and the ORIGINAL outgoing wall correction must have bounded-gradient remainders. A crude |f|<=C/r estimate gives logarithmic gradient growth but does not identify the coefficient. In particular differentiating a proved O(r) value remainder is not legitimate.

A route to v_C smoothness is to use exact target-field transverse coordinates U=r u(theta), fixing theta in the integration variable so no derivative hits phi. Differentiating target and source longitudinal coordinates together should preserve an integrable inverse-distance majorant: derivatives of their difference vanish at the diagonal. Every cutoff derivative and Jacobian must be included. This special potential trace does not define a curve trace for arbitrary H1 functions.

UNPROVED HERE BEFORE AUTHOR PROOF: the full uniform differentiated kernel estimates paying A3/A4, all orders of moving-chart differentiation, and separated correction bounds. If A4 holds, D invertible makes c=0 iff b_phi=0; bounded gradient across the arc and W1,infinity then follow (the curve has zero volume), with no C1 claim at the curve. Smooth E additions do not change c.

## B: phase measures and original q/r

Use div J=0 and J=rho² grad theta. A cutoff at rho=0 in div(H(theta)J) should make the error vanish since |J|<=C rho and the shell boundary has U=0; more precisely the cutoff error is supported in shrinking small-rho sets with bounded gradient-energy majorants. Then integral mu H'=0, so vartheta_*(mu dx)=kappa dtheta. Positivity of kappa follows from nonconstant actual phase (also immediately on the assumed rank-two arc). Coarea on regular phase charts gives lambda, m_g, n_g with weights rho|grad theta| and rho²|grad theta|, summed over all components. Critical phase points have zero a and mu weight. Since mu<=||rho||infinity a, lambda>=kappa/||rho||infinity.

The crucial covariance first moments are not automatic from conditional expectation alone. They follow from U and conjugate(U) belonging to the ENTIRE E:

    integral a psi_a U = integral a psi_a conjugate(U) = 0,
    hence integral mu psi_a exp(±i theta)=0.

Combine with the uniform mu phase measure to obtain B2. The full Gram matrix from ddd197 fixes every e_a coefficient. Fubini with the bounded volume load mu u_l and original identities S_+r=p and S_-q=p-U gives BOTH equalities B3, with bilinear layer pairings. Their difference is U=S_+r-S_-q, so they provide no extra independent restriction on b_phi. No nodal/wall measures are silently identified with mu.

## C: complete local regulator minimization

For a fixed field w=v_a+z, write w=w_C(s)+O(r log r). Leading mu/rho² is det(G)/(r²|Dv|⁴). Thus its radial integral is log(1/epsilon) times

    integral_0^{2pi} det(G)/|Dv|⁴ dalpha = pi tr(G)/sqrt(det(G)).

The epsilon²|grad rho|²/(rho²+epsilon²)² term has bounded radial integral in a codimension-two tube; the k² term is also bounded. The errors from rho=r|Dv|+O(r²), tube volume and w-w_C should be integrable uniformly. The exact local energy-minus-potential identity must retain

    integral chi(|grad w|²-k²|w|²) + integral |w|² grad chi·grad(log rho_epsilon).

The last term is not zero in general. Its control uses grad chi tangential near the core and the smooth tube metric, plus radial cutoff separation.

Split full E into K_C and any finite-dimensional complement. Visible energy block should be log(1/epsilon)M+O(1), M>0; mixed block O(1); invisible block tends to A_K(z,z)=integral chi rho²|grad(z/rho)|². If this form vanishes, z=C rho on an active open punctured patch. Since Lz=0 while Lrho=a>0 near a regular rank-two zero, C=0; continuation gives z=0. Positive-epsilon strictness similarly uses Lrho_epsilon>0. Thus the invisible block is positive, not discarded. Bounded invisible linear terms and mixed terms then give bounded minimizers by Schur complement, including empty blocks. The visible distance coefficient remains d_C².

After curve cancellation, A3 and the INDEPENDENT A4 yield |w|<=Cr(1+|log r|), |grad w|<=C(1+|log r|), rho~r, |grad rho|<=C. Hence rho²|grad(w/rho)|²<=C(1+|log r|²), whose tube integral is O(delta²(1+|log delta|²)). Nonzero c is compatible with finite local quotient energy. The reverse requires a nonzero continuous curve value to cause the logarithmic divergence on an active interval. Bounded local coefficients do not improve ddd197's global epsilon^-1/2 bound.

UNPROVED HERE: all matrix remainder bounds with the actual cutoff, and exact necessity for finite unregularized energy. These must be checked against the full proof.

## D: averaged source consumer and full radiation return

Near the arc, a dx is comparable to dr ds dtheta. The line-averaged inverse-distance kernel has longitudinal L1 norm O(1+|log r|). Young's inequality gives an L2_s bound for k_h, followed by integral_0^R(1+|log r|)²dr<infinity. Away from the support arc, the Green kernel is bounded and a is integrable. This suggests a bounded map L2(nu_C)->H_a. By contrast a point-pole square times a behaves, after longitudinal integration, like dr/r and diverges at a rank-two point. A point pole cannot be projected in H_a.

If this mapping and Fubini hold, (v_C,h)=F_a(k_h)=(p,Q_a k_h)_a. Since Q_a k_h is orthogonal to E and U is in E, inserting p=S_-q+U and p=S_+r gives both source formulas. For a*zeta, the accepted weighted H1 inequality gives a literal compact H^-1 source; its potential and wall pairings must be justified by this full functional, not by evaluating an arbitrary H1 function on C. The special v_C smoothness and smooth E traces make h_* smooth. Cauchy–Schwarz gives d_C²<=C delta_a² but never strict positivity.

For smooth h, the two line responses need regularization in the source variable before the weak Green identity. Their line singularities are logarithmic and fail H1 across C, although they are H_a. With LZ_h=-h nu_C, the sphere identity is

    integral_S (v_a partial_n conjugate Z_h - conjugate Z_h partial_n v_a)
       = F_a(Z_h)-B_a(h).

FF4 therefore gives -2ik/(16pi²) integral A_a conjugate A_h, which matches D3. Source-return signs follow by zero inner extension: L(tilde Z_h)=-h nu_C+q_h delta_Gamma-, hence A_h(d)=integral_C h conjugate p - <q_h,p>. Analogously the accepted original return is delta_a²-A_a(d). All other spectral modes, complete E term, both wall returns and the exact near/far source split must remain in the full consumer.

UNPROVED HERE: rigorous convergence of regularized line/source pairings, complete spectral reconstruction at its legitimate H1 level, and all wall-potential interchanges. Do not trace an H1 eigenseries on C termwise.

## Scope and prior assessment

The statement is conditional on an actual rank-two interior arc. It forces neither arc existence nor b_phi or d_C to vanish/be nonzero. It supplies no outer nonradiation or opposite inner return. The canonical strict gap alone supplies neither. The first unpaid physical implication is a new actual-source estimate determining (p,Q_a k_h*)_a or the unchanged response's outer trace; even outer nonradiation would leave the opposite-inner-return problem. No N/X/CB/SC exclusion follows. Algebraic normal-equation examples are only logical tests.

This reconstruction locates coherent mechanisms but intentionally leaves the substantive analytic estimates unpaid until the author proof is examined. No verdict of completeness or native correctness is issued here.
