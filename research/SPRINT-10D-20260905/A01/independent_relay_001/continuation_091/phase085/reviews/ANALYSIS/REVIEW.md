# C091 frozen V1 independent ANALYSIS review

Terminal verdict: CHECKPOINT.

Review assessment: no critical error or mathematical gap identified in the exact selected near-diagonal efficiency proposition. This is a nonauthor analytical review, not a native verifier response, formal proof, global uniqueness result, or exact counterpair.

RH_MODE=RETHLAS_ONLY. Exposure=HISTORY_AWARE_WITH_SCOPED_DEPENDENCIES. Requested model/effort=gpt-6-astra/ultra; effective backend identity=UNKNOWN. Reviewer owns only reviews/ANALYSIS and lawful same-problem memory. No author files were changed, no child/model session or verifier was launched, and no new numerical scattering, floating computation, installation, Git or Goal action occurred.

## Frozen inputs and actual read scope

The inspected statement SHA256 is e15187c7d768a8c981a093c83d2307dac65edd76caf0595094f92a7bb9a7e9f3. The inspected complete proof SHA256 is 0348a41c6baf7f492c320a46c686a81b6e3fa1741a3b78b4a81a3e0ca8f0baa1. INPUT_BINDINGS.json records byte bindings and the full embedded C090 dependency check.

Read before mathematical review: COMMON_INPUT, full USER_ATTACHMENT and BOUNDARY, the original data problem and supplied original copy. Native memory was initialized before reasoning. Then read the complete frozen selected statement/proof, including the entire embedded C090 statement/proof, C090 RESULT, actual resp1, TERMINAL_RETURN_TEST and ERRATA. Also read LEAD_ATTACK, LEAD_EFFICIENCY_CALCULATION, OLD_RESULT_DEDUP, full C067/C068 RESULTS, their designated selected statements and relevant errata/rotation correction, plus C089 full statement (in particular C-D). The C067/C068 proof bodies are not bearing dependencies for the selected result and no independent revalidation of all their results is claimed.

The author exact-arithmetic source and log were read. Re-executing that unchanged source with the authorized installed interpreter produced AUTHOR_SYMBOLIC_RERUN.log and exit zero. Those 860 finite coefficient comparisons are diagnostics; the all-order argument was independently checked analytically below. The review did not treat an author summary or previous service verdict as a premise.

## Statement, hypotheses and terminal scope

For each original fixed k>0, d and each fixed tau>0, the statement constructs actual analytic graphs about the radius a=1/k sphere, with coefficient-one plane incidence unchanged. Each pair consists of the moved sphere graph and the fixed sphere. The graphs converge to zero in every fixed finite C^m norm, remain in a common C^{6,1/2} safe chart and have nonzero actual full far-field residuals. Both actual pulled real gradients are included. Their residual-normalized unsmoothed norm is at most C/((2n-1)!!); their squared heat-smoothed norm is at most C exp(-tau n(n+1)/a^2)/((2n-1)!!)^2. Every constructed gradient is nonzero.

These quantifiers allow the sequence of graph amplitudes to depend on tau and on the exact small linear-response norm. The displayed upper-bound constant can be chosen independently of n and tau. The conclusion refutes a uniform positive efficiency bound over a whole punctured neighborhood of the diagonal. It does not address a region protected away from the diagonal or away from zero residual, does not refute qualitative P, and does not yield an equal-data pair or a terminal correction scheme.

## Independent reconstruction of the carrying forward chain

The embedded C090 proof supplies the following actual dependencies, not inverse assumptions:

1. Its compactly supported tubular ambient maps are diffeomorphisms for a uniform small graph norm. The derivative-small global lower Lipschitz bound, local chart control and separation of distant chart pieces preserve topology, connected exteriors, support and reach. For this sphere the same chart contains a fixed interior ball.
2. The exact enclosing-sphere outgoing map uses all spherical Hankel modes. Its nonzero denominators and positive imaginary part follow from the real Bessel Wronskian. Its order-one negative real asymptotic gives a compact perturbation of the coercive reference form. The actual plane-wave forcing on the outer sphere remains nonzero and fixed. The uniqueness/inverse argument is for the outgoing forward problem and requires no interior nonresonance condition.
3. Pullback coefficient changes small in C^1 give a uniformly bounded forward inverse. Homogeneous total-field inner traces allow local finite H^4 collar estimates. The difference source div((A_g-A_f) grad U_f)+k^2(J_g-J_f)U_f is controlled in H^2 by C^4 graph differences and the uniform H^4 norm. Thus pulled normal traces q and reciprocal kernels K are Lipschitz in C^1 under C^4 graph changes. The kernel-product estimate yields the required L^2-real-operator bound ||A_g-A_0|| <= L||g||C^4, with all Jacobians and normal projections included.
4. With material-outward normal, the bilinear reciprocal formula is F_g b(theta)=integral b K_g(theta,x) dS. The affine fixed-reference second trace retains tangential transport even though its material acceleration is zero. Its closed-surface integration by parts retains the area density inside the pulled divergence. H^{1/2}-multiplier/DtN duality supplies the uniform critical Hessian bound. Integrating it yields both lines of selected equation (6), including the derivative remainder along the same h_n.

The signs in the wall Hessian identities, the distributional density convention and the H^4 derivative count are consistent. None of these facts supplies a control inverse, a signed objective Hessian, or admissible rough H^{1/2} graph geometry.

## All-mode sphere and adjoint check

Uniqueness under rotations about d makes q_0 axisymmetric. The complete sphere Dirichlet-to-far-field map commutes with those rotations. On the real boundary Hilbert space and complex output viewed as real, this preserves the paired azimuthal orders +n and -n under A_0 and its real adjoint. It does not assert that the nonlinear moved response has that support.

The stated h_n is a real harmonic homogeneous-polynomial restriction. Its normalization includes the physical a^2 surface measure, and direct beta-integral evaluation gives unit L^2 norm and B_n=(1+n(n+1)/a^2)^{1/2}. If A_0 h_n vanished, the outgoing derivative would vanish by its zero far field, forcing h_n q_0=0 on the entire sphere. An open nonzero patch of h_n would give zero Cauchy data for the actual total field. Zero extension and constant-coefficient unique continuation contradict the original plane incidence. Hence alpha_n>0 without division by q_0 or a quantitative lower bound on alpha_n.

For every spherical degree l, the outgoing radial quotient gives c_l=(4pi/k)(-i)^{l+1}/h_l(1) in the normalized far field. Reversing the finite Hankel polynomial coefficients gives exactly the stated B_l. For j<=l the product deficit is bounded by j(j-1)/(2l); for j>l that expression bounds the omitted coefficient one. Therefore the complete infinite comparison with exp(-i) has error at most e/(2l). For l>=3 this is below 1/2, giving |h_l(1)| >= ((2l-1)!!)/2 simultaneously for all l. No fixed-l asymptotic has been illicitly made uniform and no finite output truncation is used.

Because the domain norm is a^2 sum |b_lm|^2, F_0 dagger has coefficients a^-2 conjugate(c_l)y_lm and norm at most a^-1 sup|c_l| on the |m|=n sector. The real adjoint is -Re(conjugate(q_0)F_0 dagger y), equivalently -Re(q_0 integral K_0 conjugate(y)). This verifies both the conjugations and the cancellation a^-1/k=1 when a=1/k. The complete adjoint bound has C_0=8pi||q_0||infinity. Axisymmetry keeps its degrees at least n, so the heat square-root contributes precisely exp(-tau n(n+1)/(2a^2)). The unsmoothed factorial bound is established before any heat factor.

As a context-only check, the standard finite Hankel coefficient convention agrees with [NIST DLMF 10.49.1 and 10.49.6](https://dlmf.nist.gov/10.49). The bearing lower bound and multiplier estimate were checked from the supplied proof, not imported from the web. Native theorem search returned unrelated results; none is a premise. Raw outputs are retained in RETRIEVAL_RAW.json.

## Nonlinear amplitudes, nonstationarity and both gradients

Every entry of the minimum defining t_n is finite and strictly positive. The factor involving C^{n+7} guarantees convergence in every fixed C^m norm; the separate C^{6,1/2} bound keeps the entire segment safe. Analyticity is a property of the spherical graph itself and is compatible with a merely smooth compactly supported ambient extension. Nonzero h_n and t_n make the two solids distinct.

The factor involving epsilon_n alpha_n/B_n is crucial: it makes the full nonlinear remainder small relative to the actual, possibly factorially tiny first response. It is legitimate to define t_n using alpha_n; no executable finite arithmetic value or uniform lower bound for it is claimed. Equations (17)-(18) follow, give r_n>0 and r_n->0, and control all nonlinear output modes. The separate C^4 factor controls the entire moved operator, including its adjoint. The extra factor 1/2 in the minimum leaves slack in both displayed bounds.

The same critical Hessian bound controls A_gn h_n-A_0 h_n. Expanding the real pairing gives the bracket 1-chi-chi(1+chi)/2; it exceeds 1/2 when chi<=1/64. Thus the actual derivative along (h_n,0) is strictly positive. This proves nonstationarity in the whole smooth shape class, not merely absence of a stationary point in a selected finite family. Negating that finite direction gives a sufficiently small actual descent direction. Heat injectivity gives strict positivity of the heat numerator without asserting a bounded inverse.

For the complete residual objective, the gradient is exactly (A_gn^* R_n,-A_0^* R_n). Splitting the normalized residual into y_n plus its controlled error, and then adding the moved-operator difference, bounds both members. The fixed member has bound (C_0+1/32)epsilon_n; the moved member has bound (C_0+1/16)epsilon_n. The two-component norm proves the selected heat estimate. Replacing epsilon_n by its upper bound 1/((2n-1)!!) proves the unsmoothed estimate. One constant can cover both.

The L^2 control-cost conclusion is Cauchy-Schwarz for this complete paired gradient. For arbitrary L^2 controls, DE means the bounded linear extension explicitly established in proof section 1; an arbitrary L^2 graph is not asserted admissible. Smooth directions are genuine derivatives. This is a useful editorial clarification, not a missing proof step. The conclusion has no finite-step lower-bound meaning.

## Actual testing fields and reciprocal self-consistency

For each full nonlinear R_n, superposition of the own-obstacle reciprocal total fields defines the actual Z_j,n for I_n. Its trace is zero on every own wall and Z_j,n-I_n is outgoing. Normal differentiation gives the same zeta used in the gradient. No freely adjustable adjoint field is inserted.

The two outgoing-scattered-field bilinear Green identities and the interior plane-wave Green identity give f_D(alpha;beta)=f_D(-beta;-alpha) under the declared 1/(4pi r) normalization. Substituting the exact Herglotz density conjugate(R_n), then subtracting the two own responses, gives A_1,n(-d)-A_2,n(-d)=||R_n||^2. This does not estimate a point evaluation by an L^2 norm and has no hidden 4pi or conjugation change. Shared and crossing wall points cause no issue because neither field is continued through the opposite material.

## Author exploration and deduplication audit

LEAD_ATTACK correctly separates the residual's amplitude pairing with p from its real shape pairing with hq. The displayed wall identity does not contradict stationarity. The constant phase-ratio test uses zero Cauchy data and the plane/Herglotz asymptotic distinction; it does not settle variable phase ratio. The real bilinear stress has no asserted positivity, and its boundary traction condition is not promoted to field uniqueness. These are author investigations, not extensions of the selected proposition.

LEAD_EFFICIENCY_CALCULATION is an earlier heat-only version of the same physical near-diagonal realization. A provisional review concern about its normalized-residual constant was rejected: writing x=tL y+e with ||y||=1 directly gives ||x/||x||-y||<=2||e||/(tL), so the stated <=s follows from ||e||<=tLs/2. The provisional record and correction are preserved in append-only memory; no author repair was needed. Its line 9 small-container-uniqueness remark has neither an exact imported theorem statement nor a proof in that exploration file. It is not certified by this review and is not used anywhere in the frozen selected proof.

OLD_RESULT_DEDUP correctly distinguishes the old projected B-normal objective and its outgoing nonzero-B-trace adjoint from the current complete far-field residual and two own zero-wall total testing fields with Herglotz incidence. The old rotation matching limitation and finite-rank I-Q correction are retained. C068's shrinking-component test has a collapsing physical scale/reach, whereas the current sphere graphs have uniformly safe geometry but approach each other. This distinction does not establish a priority claim; spherical far-field smoothing and nonlinear Taylor realization have standard methodological ancestry. The concrete accepted scope here is the quantitative actual two-gradient family, not generic compactness renamed as a theorem.

## First unsupported implication, limitations and reproduction

No unsupported line was found in the selected frozen statement-to-proof chain. The unproved contextual small-container remark above is outside that chain. No selected-proof amendment is required by this analysis review.

Exactly one first original open arrow is retained: produce or exclude a quantitative correction for the actual full residual on a region preserving positive geometric distinctness, with summable high-regularity safety cost. This near-diagonal family supplies neither such a correction nor its impossibility.

Reproduce the review bindings with the authorized installed Python interpreter and BIND_REVIEW.py from this directory. Reproduce the diagnostic with the same interpreter on tasks/A2/SYMBOLIC_CHECK.py; it uses integers and Fraction pairs only. Inspect equations (8)-(23) and the complete embedded C090 dependency for the mathematical all-order and actual nonlinear claims. CHECKSUMS.sha256 covers the review artifacts. No verification service was invoked by this reviewer, no formalization was attempted, and the original full problem remains UNRESOLVED.
