# Independent scoped verification

Run_id: 20260913T041244Z_850cc326d81b

RH_MODE = AUDIT_RH

Terminal verdict: PROVED

This verdict applies only to the exact scoped theorem in prompt.md. The required verifier JSON verdict is "correct", with zero critical errors and zero gaps. The original full-class uniqueness goal remains UNRESOLVED.

Theorem statement and hypotheses: the exact user-supplied statement and complete proof are preserved in prompt.md. The verification retains fixed k>0, actual entire-plus-outgoing U, both whole Dirichlet walls, connected exteriors, strict nesting, real H^(1/2) wall velocities, complex L2 Herglotz densities, and the complete shell eigenspace.

Evidence: ordered_audit.md and the statement_checks.jsonl/reference_checks.jsonl snapshots give the independent deductions. The proof establishes the exact annihilator, both real-wall constraints without division at zeros, injectivity, finite real codimension of the closure, finite-harmonic density, physical flux, the conditional multiplicity-two reduction and plane phase fact, the full dimension-eight auxiliary base with only flux, and actual operator nonclosedness/non-Fredholmness in the stated norms. The empty-domain exception is retained.

Dependencies: actual exterior uniqueness and solvability; compact separated-wall and Herglotz traces; shell boundary continuation; bilinear source reciprocity; real Hilbert duality; interval spectral comparison; harmonic-polynomial factorization; the closed-range estimate. These dependencies are reconstructed in the supplied proof and checked in order. The Salo-Shahgholian proposition is checked methodological grounding, not an imported shell theorem. See DEPENDENCY_GRAPH.mmd.

Scope limitations: no physical endpoint sequence, global geometry estimates, original-plane counterexample, residual-specific non-solvability, invalidation of a different analytic source-space inverse, original-goal uniqueness proof, numerical certificate, formal proof, or final nonauthor original-goal audit is supplied.

First unsupported scoped implication: none.

First open original-goal arrow: actual continuation to a coefficient-free plane endpoint with admissible whole walls.

Reproduction: read prompt.md in order; compare each deduction with ordered_audit.md and the statement_checks.jsonl snapshot. Recheck Proposition 3.4 and its preceding definition at https://link.springer.com/article/10.1007/s40687-021-00294-z; reference_checks.jsonl records the distinction between the paper's domain and the actual shell. theorem_search_raw.json preserves the first retrieval response. At general k the normalized auxiliary radii are a/k and b/k. All spectral and algebraic checks are exact reasoning, with no numerical spectral cutoff. Hashes in CHECKSUMS.sha256 cover the input and fixed audit files; the runtime-owned live log.md is intentionally excluded.

Completion: the sequential checks, external-reference fallback, strict synthesis, schema validation and successful write of verification.json are complete. No branches, frozen sources, canonical control files, other workspaces, packages, runtimes or Goal status were changed.

