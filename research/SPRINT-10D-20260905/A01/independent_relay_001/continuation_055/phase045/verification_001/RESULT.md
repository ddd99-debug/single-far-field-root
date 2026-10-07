# Independent verification result

Terminal verdict: **PROVED**

Run: `20260918T002304Z_a5b57fced903`  
Native JSON verdict: `correct`  
RH_MODE: `AUDIT_RH`  
Model policy: `gpt-6-astra / ultra` for root and both mathematical reviewers.

## Theorem and hypotheses

The target is exactly the supplied scoped statement **Critical zero-wall analyticity and its two-wall contact boundary**, parts (A)–(C), preserved in `prompt.md`. It is not the original uniqueness alternative.

(A) requires an embedded smooth hypersurface and a nonzero real-analytic germ vanishing on it. (B) retains the original-admissible smooth sound-soft physical obstacles and connected exteriors used in the supplied Appendix F, fixed positive frequency, identical coefficient-one incident plane, equal complete far fields, and the specified full-neighborhood/exposure condition. (C) is an existential local construction for every positive frequency, with no global scattering realization required.

## Dependencies and proof evidence

Sections 2–4 reconstruct the analytic-root theorem using a contour polynomial, meromorphic square-free reduction, finite monodromy, removability, smooth Taylor coefficients, Baire category and Chebyshev coefficient estimates. Equality with the original smooth function is established on whole radial segments, not inferred from its jet alone.

Sections 5–6 use interior analyticity, nontriviality of the physical total field, equality on the unbounded common exterior, and the actual full neighborhood in the other exterior. Strict nesting is correctly handled by connectedness of the outer exterior.

Sections 7–10 provide exact full functions and domains. The sector decay, flat nodal graphs, nonanalyticity sequences, actual exterior-domain containment, Helmholtz cancellation, independent real/imaginary parts, complete boundary jets, failure of analytic extension and signed normal distributions all pass. No numerical approximation supports the verdict.

Appendix F is checked directly as supplied, including the outgoing Hankel coefficients, uniform high-mode estimates, DtN compact perturbation, positive imaginary-part identity, fixed-boundary regularity, outgoing behavior and Rellich implication.

Detailed deductions are in `REPORT_DETAILS.md`, the two `reviews/` notes, and `audit_memory/`. The latter retains native theorem-search responses. These independent reconstructions support the audit; reviewer agreement alone is not mathematical evidence.

## Reference check

The required theorem-search-first process was followed, with primary-text web fallback for nonmatches. The classical attribution matches [Malgrange, Chapter VI Proposition 3.11 and Example 3.11.2](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf), PDF pages 106–107, original marginal pages 96–97 and footer pages 100–101. The contextual results match [Lebl, Section 2](https://arxiv.org/pdf/0710.3801), PDF pages 4–6. Copies and extracts are retained in `literature/`.

The reference range informally called “Lemmas 2.4–2.6” includes the item formally titled Theorem 2.5 (Puiseux). The locator is unambiguous and this editorial label changes no mathematical statement or dependency.

## Scope limitations and first open arrow

No critical error or proof gap was found. **First unproved or false line within the scoped proof: none.**

The local example is not a bounded original obstacle pair and supplies no original far-field equality. Global uniqueness, original physical realization and formalization are not covered. Assertions about the author's prior reading or exact copying from an earlier phase are not verified provenance and are not used as premises.

Exactly one first open arrow is recorded outside the completed scope: **use the complete same-plane outgoing two-wall scattering problem to exclude or realize the remaining contact/whole-wall configuration**. The original separated nested alternative also remains unresolved.

## Reproducibility

Read `prompt.md` sequentially together with `REPORT_DETAILS.md`. Recompute the rotated sector endpoints and exponential bounds; differentiate the flat quotient; apply the smooth and analytic implicit function theorems at the specified points; check the omitted-angle inequalities; and apply Green's identity with the solid-outward normal. For Appendix F, reindex the radial series and verify the displayed logarithmic derivative and Wronskian factor.

Primary-text extraction used the existing `pdftotext` on Malgrange pages 106–107 and Lebl pages 4–6. Representative pages were rendered with the existing `pdftoppm` and visually inspected. No runtime, package, environment, branch, canonical control state or Goal status was changed.

`CHECKSUMS.sha256` covers the stable files in this run directory, including the input prompt, final JSON, reference files, review notes and memory snapshots. It excludes itself and the runtime-managed live `log.md`; an immutable snapshot of that log is retained under `audit_memory/`. The manifest is relative to this run directory.

## Completion

All proof items and external references were checked, all findings persisted, and the strict JSON result was validated and written through the native output tool. Acceptance is for the scoped theorem only.
