# Developed global-extension failures

Terminal verdict: CHECKPOINT

This records actual mathematical attempts after the source reveal. The original A/B target remains unchanged. Each failure below is an identified failed implication, not a declaration that the research problem is impossible.

## Finite outgoing expansions and the infinite physical field

The full M1 candidate excludes a two-dimensional zero patch for every finite multipole sum at a real center. The attempted extension was to approximate the physical scattered field by such sums and transfer exclusion through convergence.

The first false line is: absence of a two-dimensional zero patch is preserved by compact C-infinity convergence of exact same-incidence outgoing Helmholtz fields.

For every a>0, the explicit U_L in M1 has no such patch, yet converges compactly smoothly on punctured space to the exact sound-soft sphere field. The outgoing tail has a proved summable majorant; this is not a numerical sequence. The sphere is fixed throughout, so assuming a compact smooth geometric class or a bounded sphere curvature does not repair the inference. The small-radius derivative estimate in sphere_test/EXACT_SERIES_AND_LIMIT.md further shows that even a limit with nonzero normal derivative on its sphere is compatible with this failure. A quantitative repair must retain an additional infinite-tail compatibility property; no such property has been derived.

## Connected common exteriors and hidden interfaces

The full M2 candidate obtains q=0 on a joint real energy space. Its key trace hypothesis follows from equality on the entire pairwise common exterior. Without its connectivity assumption, equality is known initially only on the unbounded component.

The exact unrestricted calculation is in geometric_route/GLOBAL_EXTENSION_ATTEMPT.md. With W_i the zero extension of U_i, v_i=W_i-W_0 and

    B_ij = integral_{boundary(D_i)} (partial_nu_i U_i) conjugate(W_j),

it proves

    B_ii=0,  B_ij=conjugate(B_ji),
    q(v_i,v_j)=-B_ij+B_i0+B_0j.

The first missing sufficient step in this extension is that the physical hypotheses force the compressed matrix to be nonpositive. Hermitian symmetry and the visible-boundary cancellations do not imply it. An exact algebraic example permits arbitrary positive rank; exact local Helmholtz fields with complementary zero faces give either sign. Those tests do not realize physical equal-data obstacles and are not counterexamples to the target.

Even a successful sign estimate would only supply a dimension bound. Pointwise binary coding also fails to follow in hidden components. That is a later obstruction; it must not be concealed by promoting a conditional dimension statement to a global count.

## Finite ambiguity and global injectivity

The M2 theorem's bound can exceed one. The attempted logical shortcut from a finite fiber or local/path rigidity to uniqueness is false without a further physical input.

For the explicitly changed, auxiliary standing-spherical incidence, concentric sound-soft balls have far field A(a)=i(1-exp(-2ika))/(2k). Its derivative is never zero, but A(a+pi/k)=A(a). This does not refute plane-wave uniqueness. It exactly tests the finite-fiber-to-uniqueness inference and shows why a proof still must exclude isolated alternatives.

## Sphere critical-circle computation

The plane-wave sphere boundary normal derivative has a convergent exact series and explicit derivative tails. A small-radius all-angle lower bound holds for ka<=3/5. At larger radius the float search found severe deep-shadow cancellation.

The concrete failed line is that a Newton residual of approximately 1.16257e-12 certifies a zero. At precisely the same binary coordinates, the installed Arb implementation with 10,176-bit arithmetic, degree 2480 and the analytic tail gives

    |g| = [1.35158665804143058518842114125e-9 +/- 2.11e-39].

The point is not a zero. Neither this enclosure nor the grid search excludes nearby or unsampled roots. Exact inputs, the printed-decimal comparison, source and raw logs are retained in sphere_test/false_root_enclosure.json, certify_false_root.py and false_root_raw.log. The scans are diagnostic, not rectangular exclusion certificates.

## Finite span, source equations and counting

The full follow-up is geometric_route/FINITE_SPAN_COUNT_ATTEMPT.md. Finite-dimensional span of genuine physical zero extensions forces every candidate boundary into the union of the basis boundaries. If that union has M complementary cells, there are at most 2^{M-1} candidate obstacles; if a subfamily has no shared open boundary patches, its extensions are linearly independent. These conditional statements are derived with all their hypotheses explicit and were not separately submitted to the native verifier.

The first attempted shortcut assumed a finite union of compact smooth surfaces has only finitely many cells. Exact flat bumps between two smooth spheres give infinitely many lens cells. This is a geometry-only test, not equal-data physical obstacles.

The next attempted shortcut treated W(Delta+k^2)W=0 and exterior normalization as a physical algebraic parameter space. The two nodal balls for standing j0 incidence give an affine line of coefficients satisfying both equations. Its intermediate members have an interior derivative jump, so they fail the exterior Helmholtz equation. An algebraic coefficient path is not a physical shape path.

Finally, an explicit infinite family of smooth fields in a fixed two-dimensional span preserves the same plane wave outside a ball, smooth disjoint-ball obstacle geometries, zero boundary values, connected exteriors and local phase independence. Direct differentiation gives p(H''+2ikH') nonzero at a specified exterior point. It isolates the indispensability of the full PDE; it is not an original-target counterexample. The unrestricted implication from finite physical span to finite cardinality remains open.

## New-generation screening

Three repairs were screened against the retained evidence: strengthen truncation by smooth compactness/nonzero normal derivative; strengthen finite ambiguity by local or path rigidity; replace exact hidden-interface cancellation by a one-sided energy estimate. The first two remain invalid for the explicit reasons above. The third is a concrete unproved physical implication, with local hypotheses insufficient by the box test. Its downstream finite-span/counting repair was also attempted and tested as described above. None changes the target or is presented as a theorem hypothesis that solves it.

## One first open arrow in the selected unrestricted extension

For an arbitrary finite family of original physical equal-data obstacles, without pairwise common-exterior connectivity, the hidden-interface compression M_ij=-B_ij+B_i0+B_0j is negative semidefinite.

This is a proposed sufficient first step of the energy extension, not an added hypothesis that settles the original theorem. It remains unproved and unrefuted for physical obstacles. Counting and exclusion of isolated alternatives would remain downstream work even if this step were repaired. The original full A/B goal is unchanged. The handoff is based on these developed proofs and failed extensions, not on historical opinions, a source-search miss, or an imposed duration.
