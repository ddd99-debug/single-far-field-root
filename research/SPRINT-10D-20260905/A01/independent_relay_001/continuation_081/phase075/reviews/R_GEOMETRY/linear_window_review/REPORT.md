# C081 dependent review: geometric window and fixed linear prediction

RH_MODE=RETHLAS_ONLY. Explicit mathematical role gpt-6-astra/ultra; effective backend UNVERIFIED. This is an independent nonauthor review within the author-side workflow, not verifier-service acceptance. Prior review packets remain unchanged.

Terminal verdict: CHECKPOINT. Original target: UNRESOLVED.

## Finding

No critical mathematical error or missing carrying implication was found in the complete new C2 linear-window proof. The exact certificate and pointwise nesting prove that **every actual b-path pair for 0<=t<=3/10 is excluded as a same-data endpoint**. The source-bound actual first-order data independently imply that **the fixed affine prediction Delta0+t Ab has greater norm than Delta0 for every t>=3/10**. Thus a strictly contracting first-order step in this fixed direction cannot leave the screened initial interval.

These are different statements about the actual geometry and the fixed linear prediction. They do **not** exclude an actual nonlinear contraction or exact zero for t>3/10, do not control the nonlinear remainder uniformly, and do not constrain another direction or a later relinearization.

The lead's additional requested corollary is valid: a hypothetical exact nonlinear zero on this same legal path would require a nonlinear remainder of norm **greater than the starting norm, hence greater than 14.95/k**. The stored remainder below 4.25/k holds only at t=1 and supplies no uniform-path contradiction. This is recorded as a direct author-reviewed corollary outside req1, with no service acceptance asserted.

## Frozen statements, arithmetic and proof dependencies

The complete reviewed C2 proof is tasks/C2/focus_departure/linear_window/PROOF.md, SHA256

    670c0f83d6bacdec8b25d9ebd66a207032665aeb5ea002f14159649c72a0a67e.

It was read in full after it appeared. The producer, width kernel, all root brackets, author Fraction replay and exact LINEAR_INPUT_DEPENDENCY were read and frozen. Initial inputs are bound by INPUT_BINDING.json; the completed proof/replay are bound separately by FINAL_PROOF_BINDING.json, preserving the actual read order. Copies are under inputs/.

The physical first-order dependency is the exact A1/focus_departure/ACTUAL_REPAIR_BOUNDS.json, SHA256

    2df8e21c773fbfefd56fa22f10d663cf36b942a670ccde57ba99c902587e5bdf.

I read R_ANALYSIS's actual linear-prediction arithmetic, its independent propagation source, and the relevant complete A1 physical proof and assemble_repair_bounds.py. I then independently recomputed the necessary physical-error propagation from the exact stored current-wall, derivative-wall and all-angle norm certificates using Fraction arithmetic. The review does not use a prior favorable verdict as a mathematical premise. It also does not claim a new full replay of all physical wall cells or a fresh PDE solve: those previously audited full-wall/all-angle certificates and their analytic error transfer are explicit dependencies.

The b vector, beta3 geometry and t=3/10 geometry were compared exactly against the response source's current_beta_strings and eta_rational. The b here is precisely b+0=7/10, b+1=2/5, b-8=-8/5, all other coefficients zero, at the same beta3 base. No sphere, beta2 derivative, rounded direction or sampled field was substituted.

## One exact width certificate

The producer has a single assigned t=3/10 and no parameter search. At this parameter the increments from beta3 are exactly 21/100 and 3/25 on plus coefficients 0 and 1, and -12/25 on minus coefficient 8. The complete segment stays in the prior coefficient box, so its previously reviewed origin-radial geometry and 220-per-wall cosine Lipschitz bound apply.

The reviewer-written check_window.py imports no author interval arithmetic. It uses Fraction intervals and independent 140-bit rational square-root enclosures to check all **8,004** saved endpoint signs. It also checks strict bracket ordering and that grid indices are exactly 0,...,2000 once each. The same unique-root geometry is used as in the prior reviewed packet; no sampled or monotonicity assumption about the level-set function away from the root is introduced.

From the maximum upper plus bracket minus lower minus bracket, and the unsampled allowance 440/2000, the replay obtains exactly

    L_+(3/10) <= 4638564679723/1717986918400 < 3 < pi.

Its positive-axis gap is 62/25. The reported grid maximizer is not promoted to a true maximizer over all directions. The certificate is for the whole positive directed width, not the reverse width and not a finite angular truncation.

## Why the entire initial interval is screened

Every Bernstein basis function is nonnegative. Therefore the two own-center radial velocities have the pointwise signs

    b_+(mu)=(7/10)B0(mu)+(2/5)B1(mu) >= 0,
    b_-(mu)=-(8/5)B8(mu) <= 0.

The centers stay fixed. For s<=t, all radial segments making up D_+(s) remain in D_+(t), and all radial segments of D_-(t) remain in D_-(s). These are actual inclusions of complete solids. Since all these bodies are also origin-radial, their intersections with a fixed origin ray are intervals beginning at zero. Consequently rho_+(s)<=rho_+(t) and rho_-(s)>=rho_-(t) on every origin direction. The directed difference, its positive part and its supremum are therefore nondecreasing.

This proves L_+(t)<=L_+(3/10)<pi throughout 0<=t<=3/10. The positive defect is nonempty throughout because its north-axis gap is 2+(8/5)t>=2. Equivalently the open positive defect domains are nested increasingly. The direction of both inclusions in the author proof is correct; subtracting the shrinking minus solid enlarges the positive defect.

The complete previously reviewed radial Poincare/actual-field result is applicable without a new seam assumption. It gives lambda1>=pi^2/B_*^2>1 for the entire H01 space on each positive-defect component. Equality of actual full far fields would identify the two total fields on their connected common exterior and place the nonzero actual minus field in that zero eigenspace. The prior zero-extension and distance-cutoff argument handles crossing seams. Thus exact same-data equality is impossible in this initial interval. This is compatible with nonzero actual residuals decreasing there.

## Actual first-order bound and exact quadratic consequence

The relevant A1 physical proof uses the derivative's complete own-wall datum -b partial_r U at beta3. It controls the difference between that actual derivative and its outgoing trial by the full current-wall residual, including the error in the base physical field. In the notation of that proof, the error estimates are

    E0 = 512 sum_s [(40/29) b1_s + 8 b_s],
    EA = 8192 sum_s [bW_s + H_s ((45/29)b1_s + 7b_s)],
    pairing error <= E0 ||W_trial|| + (||Delta_trial||+E0) EA.

The reviewer recomputed these upper errors with exact Fraction arithmetic from the frozen certificate numerators. The stored actual derivative and J' intervals contain the independently propagated intervals. In particular their exact integer lower endpoints imply

    ||Ab|| > 207/25,
    J'(0) > -19.

Neither comparison uses the displayed floating-point values. The normalizations and b coefficients agree with the geometry certificate.

For the actual derivative at the fixed base, the Hilbert-space identity is

    ||Delta0+t Ab||^2-||Delta0||^2
       = t J'(0)+t^2 ||Ab||^2
       > t[-19+(207/25)^2 t],  t>0.

At t=3/10 the bracket is exactly 9797/6250>0 and its slope is positive. Hence the affine vector has greater squared norm, and therefore greater norm, for every t>=3/10. Algebraically this statement holds for all such t; its interpretation along the geometrically certified b segment is restricted to 0<=t<=1. At t=0 the affine prediction equals the base and is not strictly contracting.

It follows that any strict first-order contraction along this positive b ray must have 0<t<3/10, where the actual endpoint is already excluded by the geometric screen. In particular no fixed-base first-order-contracting parameter both exits the screened interval and contracts. This does not compare the nonlinear actual Delta_b(t) with its affine prediction for t>3/10.

## Direct author-reviewed corollary outside req1

Define the full nonlinear remainder on the legal b path by

    R(t)=Delta_b(t)-Delta0-t Ab.

Suppose an actual exact zero occurs at t* in [0,1]. The geometric screen implies t*>3/10. At that parameter,

    R(t*)=-(Delta0+t* Ab).

The strict affine-vector bound just established therefore gives

    ||R(t*)|| > ||Delta0|| > 14.95/k.

The final inequality was checked using the stored exact integer lower bound for the actual current norm. The physical factor 1/k follows from the original rotation/scaling and leaves the dimensionless threshold t=3/10 unchanged.

The exact stored upper bound for ||R(1)|| is less than 4.25/k, also checked rationally. This is **only an endpoint value**. It is not an upper bound for sup_t ||R(t)|| and does not exclude a larger interior remainder or an interior zero. Nothing here supplies a uniform quadratic remainder bound. This conditional remainder requirement is a direct author-reviewed consequence outside req1; it is not a fresh service verdict or a terminal solution.

## Reproducibility, coverage and first open arrow

The installed interpreter alone was used. The new sources and real outputs stay entirely in this review directory:

* check_window.py: complete independent root-sign replay plus exact geometry/source binding and independent physical-error propagation. Final exit 0; 8,004 signs passed; about 14.19 seconds. Output EXACT_CHECKS.json and raw EXACT_CHECKS.log.
* corollary_check.py: exact current-norm and endpoint-remainder thresholds and the bounded conditional corollary. Exit 0. Output COROLLARY_CHECK.json and raw matching log.

The first check_window execution completed the root-sign loop but stopped when a stored numerator string was passed to Fraction with an integer denominator. Its source and actual traceback are preserved as failed_string_numerator.py and FAILED_STRING_NUMERATOR.log. The repair explicitly parses integer numerators and reruns the whole check successfully. No failed output was promoted and no bound was adjusted.

The author replay was inspected and its result bound; the new reviewer root replay was written and executed separately. The base physical wall/norm certificates are carried inputs, not newly recomputed full PDE certificates. The exact source binding and error-propagation check explain their use. No verifier call, nested agent, new research route, external search, installation, service change, Git or Goal action occurred. No author file or earlier review file was changed.

The first open arrow in this fixed-ray analysis is a rigorous nonlinear remainder control for t>3/10 strong enough to decide actual contraction or exclude the required >14.95/k remainder at a zero. Such a bound is not supplied. The original unrestricted inverse-obstacle alternative remains unresolved even if this particular ray were later excluded.
