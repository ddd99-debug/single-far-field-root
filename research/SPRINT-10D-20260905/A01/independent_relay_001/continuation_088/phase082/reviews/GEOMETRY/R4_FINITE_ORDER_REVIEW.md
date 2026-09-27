# Independent geometry review: all finite orders of physical plane activation

CHECKPOINT

RH_MODE=RETHLAS_ONLY. NONAUTHOR review of R4's new proof. Read the complete object `phase_082/tasks/R4/FINITE_ORDER_RETURN_PROOF.md`, SHA256 `40b13928ab86d1c0a78825f9b52a91a671d3530872d2729b616c3e1e611bd0be`. This is independent proof review, not a native verifier call or a terminal original result.

## Exact quantifiers and relation to the C1 review

The theorem fixes the explicit high-multiplicity radial seed, original k,d, and a finite N. Both whole walls are real radial graphs forming right-C^N curves in C∞(S²). Incidence is alpha(t)I0+epsilon(t)p_d, with alpha(0)=1 and the first nonzero derivative of epsilon at exactly order N. Both complex scalar coefficient functions are allowed. The alleged family has equal complete actual far fields at every small nonnegative t. The conclusion is nonexistence of this precisely specified family.

The independent C1 calibration and exact h3/radii check are recorded in `R4_C1_REVIEW.md`. The present review rechecked the full high-E seed in the all-N file and does not infer the all-N theorem from the C1 verdict. In particular the seed has at least eight full shell modes and a nonzero common outgoing field; the old simple-E argument is not the carrying step.

## Parameter-dependent physical fields

The selected C^N-in-C∞ topology supplies uniformly, on a small parameter interval, every spatial seminorm needed for each finite differentiation. A thin radial cutoff realizes each graph as a C^N family of smooth exterior diffeomorphisms, equal to identity at a fixed far sphere. Strict positivity of the radial Jacobian and reference wall separation persist for sufficiently small t. Thus the actual domains remain smooth, strictly nested and connected-exterior; the construction does not use a deformed shell as a surrogate physical exterior.

On the fixed truncated true exterior, the total field has zero inner trace. The exact outer condition is (partial_r-Lambda_R)U=(partial_r-Lambda_R)I_t. Pullback changes only the real volume metric and mass coefficients; it does not truncate outgoing propagation. Their C^N dependence yields a C^N operator H¹_0(inner wall) to its dual. Exterior uniqueness plus the coercive/compact decomposition makes the base operator invertible. The inverse differentiation identity then supplies the full C^N family in H¹. This genuinely improves on citing only Kirsch's first derivative.

At each derivative order the differentiated elliptic equation has right-hand sides built from smooth coefficients and lower-order field derivatives. Starting with ordinary smooth-boundary regularity, induction gives arbitrary finite spatial Sobolev order near the inner reference wall and on fixed compact fluid subsets. Equivalently one applies the fixed-collar estimate also to difference quotients to obtain continuity in those norms. The argument needs no assertion that a global zero extension is H^m across a material wall.

Eulerian derivatives are obtained from the smooth pulled-back functions and the inverse diffeomorphism on genuine fluid compacts, and then by their one-sided smooth traces. At Sigma_R, the geometry is fixed and the differentiated scattered trace obeys the unchanged exact outgoing DtN condition. Its compact-surface representation gives a genuine outgoing derivative and smooth far field. Therefore equation (3.1), including the radial alpha jets and the first plane jet at order N, is valid.

## Both-wall boundary recursion and absence of a solid continuation

Actual equality is first differentiated on a fixed sufficiently far open set, which is fluid for both obstacles for all small t. Helmholtz continuation gives equality of the two reference derivatives on r>b. The inner obstacle derivative is also defined through r=b, so its exterior radial jets agree there with the outer obstacle's one-sided fluid jets.

The chain rule for the physical boundary traces gives V_n+q_j h_(j,n)+R_(j,n)=0. The highest graph derivative is isolated with the original constant nonzero q_j. All terms in R use strictly lower parameter orders, arbitrary radial derivatives and products. There is no angular differentiation because omega is held fixed in the radial graph parametrization. This boundary identity comes from the pulled-back physical trace; it does not evaluate U_1(t) in D_2(t) material. The explicit second-order formula is correct, and the same finite Faà di Bruno pattern holds for arbitrary finite n.

## Independent reconstruction of the induction

Assume lower jets have finite angular support. Products of their harmonic polynomial restrictions and radial derivatives remain finite. Taking Im(e^(iA) times the boundary identity) removes the unknown real highest wall velocity because e^(iA)q_j is real. Thus this imaginary field has finite angular forcing on both spheres.

For degrees above both forcing supports and the fixed l>=7 cutoff, the complete shell energy identity forces the coefficient to vanish. Radial ODE uniqueness continues this vanishing throughout r>a. At n<N, only the radial regular incidence alpha^(n)I0 is present, so each high-degree coefficient of the full V_n is outgoing. Writing it as c h_l^(1), the vanished imaginary combination is Im(e^(iA)c)j_l+Re(e^(iA)c)y_l. Their nonzero Wronskian forces c=0. Hence the entire V_n, not only its imaginary part, has finite angular support. Division of the boundary equation by constant q_j then forces the two real wall jets finite. This closes the induction, including arbitrarily degenerate low shell modes.

At n=N the same boundary argument makes W_N=Im(e^(iA)V_N) finite angular, without asserting that V_N is purely outgoing. Its finitely many real radial Helmholtz coefficients are all O(1/r). But its actual decomposition contains the nonzero oscillation Im(e^(iA)epsilon^(N)(0)p_d), with only O(1/r) radial and outgoing remainder. A sequence along d gives the contradiction. The optional outgoing-coefficient check has the correct factor (2l+1), parity lower bound and amplitude normalization.

No unsupported carrying geometry, physical-jet, source or induction implication was found in the bound all-N proof.

## Scope and limitations

The assertion excludes nonflat finite-order activation and, under the stated shape regularity, nontrivial real-analytic activation. It does not exclude a C∞ activation flat at the initial point, arbitrary Hölder or nonsmooth motion, or a path from another seed. Unrestricted lower-order nonradial Herglotz changes would also require a different induction; the selected alpha(t)I0+epsilon(t)p_d correctly avoids that unsupported extension.

The title's broad phrase “no smooth activation” should be read with its explicit “all finite orders” qualifier; “no finite-order activation” would make the limitation clearer. This is an editorial scope suggestion, not a carrying proof gap.

No finite-dimensional analytic curve-selection argument is included in the bound object, and this report does not accept such a later corollary in advance. If introduced, it must explicitly fix a finite-dimensional real-analytic shape family, establish analytic dependence of the complete far field, and apply the exact finite-dimensional curve theorem. It cannot be applied silently to arbitrary C∞ obstacles.

First original open arrow: a static incidence-specific exclusion or an exact physical pair for arbitrary unchanged admissible geometries under the coefficient-one original plane. The reviewed finite-order obstruction does not close it.

## Reproducibility and evidence grade

Read sections3–6 in order with the actual seed and the full spherical energy identity; check the material-to-Eulerian conversion in a fixed reference collar, not in a moving solid. The independent polynomial/rational script and log check the high-E calibration only. Native search and the primary Kirsch proof were read for the first-order comparison; no external theorem is used to bypass the all-N derivation. No verifier, new model or formalization was launched by this reviewer. Evidence grade: complete independent nonauthor informal audit of the exact bound scoped theorem.
