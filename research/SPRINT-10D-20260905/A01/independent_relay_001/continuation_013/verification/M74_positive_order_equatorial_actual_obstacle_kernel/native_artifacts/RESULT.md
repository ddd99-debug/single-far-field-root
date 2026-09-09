# Scoped proof verification

Terminal verdict: PROVED
Native proof verdict: correct
Run: 20260909T072120Z_1d2715097039
RH_MODE: AUDIT_RH

The entire finite submitted statement and proof pass the mathematical audit: no critical errors and no gaps were found. This verdict concerns T1, T2, all three reusable facts, and the physical-total-field extension obstruction. It does not settle either explicitly unresolved conjecture.

## Theorem statements and hypotheses checked

For the original fixed k>0 and N=100, the displayed equatorial jet defines a nonzero complex-linear distribution of exact order 200, mass one and support exactly the equator. It is not a finite complex measure. Its real entire Helmholtz field has two complete analytic radial zero boundaries, each within 1/4 of j pi in dimensionless radius, enclosing nested bounded star-shaped domains with connected exteriors. The field is strictly negative throughout the entire intervening annulus.

For the actual physical sound-soft far-field operators of those particular two obstacles, extended to angular distributions by the smooth incident trace and outgoing exterior solution map, the difference kernel is exactly span_C{g_N}. Its intersection with finite complex measures is zero. Each coefficient-one plane wave distinguishes this particular pair.

At a one-dimensional complex Dirichlet eigenspace, a nonzero entire incident field with whole zero boundary has constant real phase and antipodally symmetric angular support. This excludes strict-hemisphere distributions and, using line invariance, closed-hemisphere finite measures under that simplicity hypothesis. At every fixed Dirichlet eigenspace, the compression of directional momentum is zero. The exact two-atom examples show that positive directional spectrum does not imply nonnegative restricted current on a general bounded region. The local zero-plane example meets the strict-hemisphere condition but provides no bounded whole zero boundary.

The coefficient-one physical-total-field entire-extension route is impossible by entire-outgoing uniqueness and the nonvanishing plane wave.

## Proof and dependency assessment

The field and gradient Cauchy estimates use the Hermitian Euclidean vector norm correctly. The fixed Taylor tail starts at degree 201, so its geometric sum is exactly 2^-200 before multiplication by M. Every collar derivative bound, endpoint sign, root uniqueness and gluing step was checked. The negativity argument covers each radial interval of the full annulus.

The order and non-measure test checks every normal derivative below 200 and the uniform smallness of all derivatives through order 199. It also localizes at every equatorial point.

The kernel proof uses the physical total field in the annulus, and uses the entire incident field only in the zero-restriction injection step. The quotient by the positive defining eigenfunction is smooth on both boundary components; the conjugated weighted-energy identity proves simplicity over C. The exact finite-measure kernel follows without a regularity upgrade or an L2-to-distribution theorem substitution.

Named standard inputs were checked with their precise scope. Sources and complete relevant proof reading are recorded in REFERENCE_CHECKS.md and regularity/. The 2009 source's Atkinson-Wilcox dependency is visible; the independently read 2003 Rellich proof supplies the required implication via spherical harmonics. Exterior solvability uses a combined layer and has no interior non-eigenvalue restriction. Smooth boundary regularity resolves the continuous-data regularity caveat in the exterior uniqueness discussion.

## First unproved or false line and scope

There is no first unproved or false line within the finite proof being accepted.

Exactly one first open arrow outside this scope is recorded:
strict-hemisphere angular support plus an entire wave vanishing on the complete boundary of a nonempty bounded smooth domain -> impossibility at arbitrary Dirichlet multiplicity.

No equatorial example is treated as a strict-hemisphere counterexample. No delta_d counterpair or original inverse-problem uniqueness result is claimed. The physical-total-field obstruction blocks the indicated extension route and does not close that open arrow.

## Evidence and reproduction

STATEMENT_CHECKS.md contains every sequential check; REFERENCE_CHECKS.md contains source scope and applications; KERNEL_CROSSCHECK.md and regularity/ contain supporting independent reconstructions. memory_snapshot/ preserves the actual native memory records. verification.json is the native final machine-readable result. STATE_DELTA.json records this scoped audit only and changes no canonical project state.

check_exact_bounds.py and exact_bounds.log reproduce all ten exact rational checks. They support the constants only; the PDE and kernel conclusions rest on the written analytic arguments. No numerical PDE certificate or formal Lean proof is claimed.

EXECUTION_RECORD.md gives commands, model-policy evidence and limitations. CHECKSUMS.sha256 covers frozen files as specified in MANIFEST_POLICY.md. The runtime-owned still-writing log.md is explicitly excluded.
