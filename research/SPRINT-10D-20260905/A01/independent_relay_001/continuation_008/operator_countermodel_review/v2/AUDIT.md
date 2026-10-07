# Frozen independent hostile review: infinite negative-phase baseline

Freeze UTC: 2026-09-08T21:51:28.761314+00:00

Finding: **no material mathematical gap found in the complete revised abstract operator theorem and proof.** The exact final source bytes below were compared against the fully read original sources. The only changes are the two wording clarifications recorded in Section 3 and the updated statement filename. The complete independent derivation is in `INDEPENDENT_DERIVATION.md`; this entry point does not replace that derivation with a status label.

This is not a native verifier result, a physical realization, or a resolution of the original sound-soft obstacle uniqueness problem. The original Goal remains unresolved. No fresh verification was initiated by this reviewer.

## 1. Exact reviewed sources and independence

All source paths below are relative to `continuation_008/operator_countermodel/`; exact local copies are retained under this review's `initial_author_snapshots/` and `final_author_snapshots/` directories.

| Source | Bytes | SHA-256 |
| --- | ---: | --- |
| INFINITE_BASELINE_PROOF.md, initially fully read | 18615 | 680de0c543d31981073605ef94f7bec2a1eb01c295f2d07b541c047f7065b043 |
| INFINITE_BASELINE_STATEMENT.md, initially fully read | 2085 | fa34fd69ed4f0a09824b36b1b707c27df9059cf227cd6e5236eae49ecfe38bbb |
| INFINITE_BASELINE_PROOF_v2.md, final reviewed proof | 18635 | 48c34189ef523880d7634395844459d677e10206a80bbf00f49de84800e72bf5 |
| INFINITE_BASELINE_STATEMENT_v2.md, final reviewed statement | 2114 | 1fa7b0dd084e91017faac6b111c88b01decafd52c9cee9844945fd44f811859d |

The initial source files remain byte-identical to their snapshots. `AUTHOR_WORDING_DIFF.txt` contains the entire exact text diff, not a hand-selected subset. `INITIAL_READ_BINDINGS.json` and `FINAL_READ_BINDINGS.json` record capture/comparison times and absolute source paths.

The reviewer was not an author of this infinite-baseline proof. The reviewer did independently test the author's earlier outline, had audited the preceding finite-rank operator construction, and had contributed to earlier M33/actual-load research. Those contributions are disclosed rather than claiming history-blindness. None of the previous native PASS labels is a premise of this audit. The new author proof is self-contained at the mathematical level used here.

## 2. Complete coverage and carrying checks

| Author section | Full check and outcome |
| --- | --- |
| 1: harmonics and smoothing | Verified Gaussian domination of the complete complex-quadric kernel series, polynomial growth of all distribution coefficients, and the precise Sobolev truncation limit for positive quadratic forms. |
| 2: H and P | Checked the heat-kernel norm bound, the exact rational geometric sum 272/225, ||P−I||<1/5, the finite-rank distribution inverse, antiunitary commutation, axial invariance, and the different adjustments at the two poles. |
| 3: K_0 and B | Verified positivity, norm <.16, parity under J, axial-sector preservation, and the complete E' kernel through multiplication of point-supported distributions. No positive-order delta derivative survives the x and y equations. |
| 4: exponential | Checked full analytic-kernel convergence with bounded middle operators; the nonzero scalar factor ψ on the entire L² spectrum; its explicit extension to E'; and nonpositive imaginary quadratic forms on arbitrary distributions. |
| 5: normalization | Recomputed both optical identities and reciprocal kernel symmetry, including the anti-linearity sign in 1/i. Normality is established for each F_j, not assumed for their difference. |
| 6: all columns | Checked both singular-support and singular-coefficient steps for the unique matching pair, and the absolute-convergent, strictly positive harmonic form that excludes every zero individual column. |
| 7: negative phases | Verified that the noncommuting product is handled through its exact transformed eigenvector equation. The norm bound puts every principal eigenphase in (−.4,.4); a nonnegative phase gives a positive right imaginary form contradicting the nonpositive left form. This also excludes an L² identity eigenvector. |
| 8: joint rank | Checked the action of P on the full m=±1 sectors; the nonzero m=0 frequency derivative; injectivity of the two complex tangent directions via their delta-derivative singularities; passage through Hψ(B); and all fixed C^m Taylor lower bounds. |
| 9: difference | Verified the complete two-dimensional distribution kernel at k and zero kernel away from k. Its point masses exclude every nonzero L² vector. Reciprocity, rather than unsupported normality of the difference, proves dense range. |
| 10 and statement | Checked every one of the six conclusions for all positive real q, the fixed arbitrary k,d quantifiers, exact incidence columns, local-only frequency analyticity, and the explicit absence of obstacle/PDE realization. |

Three delicate issues warrant explicit emphasis:

1. The distribution extension is not an application of a spectral theorem on distributions. Functional calculus is used on L²; identity-plus-smoothing formulas then define an inverse on each negative Sobolev space. Quadratic forms pass through uniformly H^{−r}-bounded harmonic truncations.
2. “Strict negative phases” means the actual eigenphases, and strict negative real quadratic forms for every nonzero L² vector. No uniform negative lower bound is asserted: the spectrum accumulates at the identity. The author does not add phases of noncommuting factors.
3. The frequency and angular derivatives are independent after complexification. The frequency derivative is a nonzero axial m=0 function; the tangent derivative is an injective map into m=±1. The subsequent exact operators are injective, so no joint cancellation is possible. This is a property of the completed column difference, not just the auxiliary weighted kernel.

## 3. Wording revisions and preserved earlier attempts

The initial proof described the complex-frequency exceptional points k±i as “poles.” The formulas only establish holomorphy away from those points; exponentiating an operator-valued rational function need not preserve a pole singularity. Before any reviewer-initiated native request (there was none), the reviewer requested “possible complex singularities.” The author retained the initial proof and adopted this wording only in the new `_v2` file.

The initial statement item 5 used “its C^m norm” immediately after a derivative clause. The new statement explicitly names the norm of `f_2(·,e;q)−f_1(·,e;q)`. This removes a grammatical ambiguity and matches the already complete Taylor argument. The final proof also updates the statement filename. The complete diff confirms there are no other formula, hypothesis, estimate, or construction changes.

These are pre-submission wording clarifications, not a reported native mathematical rejection or a hidden repair to a failed phase argument. The frozen finite-rank v1 review was not edited. Its earlier three-weight joint-derivative cancellation remains preserved there as the reason that the root author subsequently adopted four weights. The new infinite-rank baseline retains those four weights and was independently checked on its own definitions.

## 4. Checks performed, tooling failure, and limits

This review consists of a complete mathematical read and independent full-series/operator derivation, exact byte snapshots, complete source diff, and final SHA checks. No numerical probe or angular truncation is needed to establish the conclusions. No native request, Git/GitHub operation, publication, package installation, account-credit operation, environment change, or recursive worker was performed.

The first read-only diff display command failed because the console used GBK and could not print U+00B2. The failure is preserved in `ENCODING_FAILURE_RECORD.md`. A single rerun explicitly set that Python process's stdout encoding to UTF-8 and completed the exact comparison successfully; it changed no persistent environment setting. This was a tooling display failure, not a mathematical or native-verifier result.

The normalization had already been checked against the cited primary Colton pages during the v1 audit. It is also derived directly here. This audit does not claim a fresh full-paper read, and the external comparison is not a black-box sufficiency theorem.

The verified scope remains abstract: analytic, reciprocal, unitary, infinite-rank operator families with strictly negative real quadratic forms, exactly one common nonzero full plane column, and a joint derivative of complex rank three. No local scatterer, admissible obstacle pair, exterior Helmholtz solution, full Dirichlet trace, global outgoing field, or physical resolvent has been produced. The original single-plane-wave obstacle uniqueness Goal is neither solved nor declared blocked by this audit.
