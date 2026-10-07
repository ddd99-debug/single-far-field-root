# Verification result: M9_countable_fiber_v1

Terminal verdict: AUDIT_FAILED

Native verification verdict: wrong

Run: 20260908T141649Z_c1cd830e0993
RH_MODE: AUDIT_RH
Allowed history: the user-supplied statement, proof and verifier contract; local verifier skills and primary references. Earlier relay proofs and author reports were not used as evidence.
Mathematical helper configuration: gpt-6-astra, ultra (explicitly requested for both independent helpers).

## Scope and target

The target is exactly the three-part statement in STATEMENT.md: countability of original fixed-data obstacle fibers, pairwise uniqueness for all sufficiently height-small smooth normal graphs, and finiteness on compact subsets of the specified C^1 defining-function space. The submitted proof is preserved in INPUT_PROOF.md. No author candidate has been edited.

The audit rejects the full submitted text because its Section 7 contains one false ancillary assertion under the usual discrete-subspace definition. The arguments in Sections 1-6 support the three stated conclusions. This distinction is essential: the diagnostic error does not refute M9 or expose a missing scattering argument.

## Hypotheses checked

The audit retained the fixed real k>0, fixed real unit direction d, exactly the coefficient-one plane wave, full complex far field in one normalization, bounded open smooth one-sided obstacles and connected original exteriors. Disconnected obstacles and boundaries were allowed throughout. No common-exterior connectivity for arbitrary pairs, uniform derivative bounds, fixed topology, finite-dimensional span or geometric compactness was added.

## Dependencies and sequential checks

1. Compact smooth tubular geometry and the interval Dirichlet Poincare inequality give the exact factor 16 rho^2/pi^2, with the stated Jacobian ratio. Zero extension works for arbitrary open subsets by the definition of H^1_0.
2. The fiberwise ambient homeomorphism proves graph admissibility without derivative bounds. Applying it to the continuous maximum of two heights proves connectivity of the entire common exterior.
3. Equal full complex far fields give equality outside a containing ball by Rellich and throughout that common exterior by unique continuation. Every boundary point of a discrepancy component lies on an original boundary, where the field vanishes either directly or through equality from the common exterior.
4. Smooth original-boundary regularity gives the bounded gradient used in the amplitude cutoff. Compact support follows from continuity and zero values on the whole discrepancy boundary. The analytic zero-set argument and dominated convergence give H^1_0 without a rough-boundary trace theorem. The energy identity contradicts the collar estimate.
5. Smooth defining functions exist by saturating the signed normal coordinate. C^1 closeness preserves signs and transverse zero crossings, giving smooth normal graphs and an open neighborhood inside A_m.
6. The derivative-tuple embedding makes X_m and its subspaces second countable. Equal-obstacle classes are relatively open in a fixed-data fiber, so a countable base indexes them. The integer-ball union covers every admissible obstacle.
7. A finite subcover proves compact-family finiteness. If the statement permits initial f_j outside A_m, Section 4 already puts every sufficiently late f_j inside the limit's neighborhood V_f contained in A_m; the compact-tail argument or local uniqueness yields the same conclusion. No extra hypothesis is needed.

Detailed ordered records and the hypothesis-use audit are in raw_logs/statement_checks.jsonl.

## External source validation

The cited [Stefanov-Uhlmann author manuscript](https://www.math.purdue.edu/~stefanov/publications/obst.pdf) was found after the required arXiv theorem searches produced no match. Its Theorem 1 concerns C^2 compact obstacles with connected complements and a nested containment pair satisfying a volume bound. Proposition 1 instead bounds both filled differences. Its proof on manuscript page 3 uses Rellich and a discrepancy component, and explicitly addresses the rough-boundary H^1_0 step. The source agrees with the submitted contextual citation.

The printed definition is Omega_int = R^n minus closure(Omega_ext); the bar was visually checked because text extraction omitted it. The present proof does not import either uniqueness statement as a black box. Full comparisons, assumptions, search queries and retrieval results are recorded in raw_logs/reference_checks.jsonl and raw_logs/events.jsonl. The downloaded primary PDF and rendered pages 2-3 are retained under references/.

## First false line and exact correction

The first false assertion is in Section 7:

> For instance {1/n:n>=1} is an infinite discrete subset of (0,1], and loses discreteness at the excluded accumulation point 0 in the ambient compact interval.

Let S={1/n:n>=1}. Each 1/n has an interval meeting S in that point alone, both in (0,1] and in [0,1]. Hence S remains a discrete subspace. Enlarging the ambient interval does not change its subspace topology. The closure S union {0} is not discrete, because 0 is not isolated. The alternative meaning of no ambient accumulation points is a different property and was not defined in the submission.

Replace that sentence by:

> The set S={1/n:n>=1} is infinite and discrete but not compact; its closure in [0,1] is compact but not discrete, because 0 is non-isolated.

Deleting the unused sentence also removes this issue. No original theorem hypothesis or argument in Sections 1-6 needs to change for this correction. The required strict rule rejects a full text containing even this ancillary false assertion. There are no additional critical errors or gaps.

## Scope limitations and first open arrow

This is a mathematical text audit, not a Lean formalization, numerical certificate or global uniqueness proof. No computation is offered as mathematical evidence. Independent helper agreement was used only as a cross-check; the root verifier reconstructed the deductions and checked the primary source.

Exactly one first open arrow for the original full uniqueness route remains: exclusion of two distinct original admissible obstacles with the same fixed full complex far field. This audit does not resolve that arrow or produce a physical nonunique pair. No canonical claim or workflow state was modified.

## Reproduction

Read STATEMENT.md and INPUT_PROOF.md in order, then compare the ordered checks in raw_logs/statement_checks.jsonl. Recheck the interval constant, the max-height homeomorphism, every discrepancy boundary case, the cutoff convergence and the countable-base partition. Verify the external formulas on pages 2-3 of references/Stefanov_Uhlmann_2004_obst.pdf. Finally check the isolated-point assertion above directly.

The existing Poppler commands used for the reference were pdftotext -layout and pdftoppm -f 2 -l 3 -scale-to 1600 -png. No runtime or package was installed or upgraded. CHECKSUMS.sha256 covers the archived run files except itself and the live native harness log.md, which another process holds open and continues writing. See CHECKSUM_SCOPE.md; the first invalid manifest is preserved as an explicitly invalid raw log. The native validate_verification_output and write_verification_output tools were used for verification.json.
