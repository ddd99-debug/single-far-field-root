# Independent verification of C015 auxiliary T1--T4

Terminal verdict: **PROVED**

Native JSON verdict: `correct`.

Run: `20260909T154950Z_0073f3f5079c`.
RH_MODE: `AUDIT_RH`.
Allowed history: the submitted complete statement, proof, SOURCES and RESUME; the verifier contract and skills; independently checked mathematical foundations. No predecessor mathematical history was inspected.

## Theorem statement and hypotheses

The verified target is exactly the submitted four auxiliary assertions: the entire three-dimensional ball family with its exact boundary defect (T1), the variational Dirichlet resolvent estimates (T2), the strong first-order frequency obstruction and separate variable-trace compatibility identity (T3), and the Banach-valued single-parameter-zero countertest (T4).

All complex pairings are linear in the first argument and every frequency square is algebraic. T1--T2 use k0>0, R=pi/k0, a ball in R^3 and every real epsilon>0. T3 first assumes a nonzero weak eigenfunction in H_0^1 on a nonempty bounded open set, a strong H^1 right derivative in H_0^1, and a nonzero complex first-order speed c. Its boundary formula separately assumes a smooth boundary and u in H^2, while allowing the varying field and its derivative in H^1. T4 concerns C(S^2;C) only.

## Dependencies and proof audit

The 23 ordered statement-check records in `audit/statement_checks.jsonl` contain the small-step reconstruction in the order of the supplied proof. The four reference-check records are in `audit/reference_checks.jsonl`.

- T1: the entire scalar series and polynomial composition remain valid at z=0, x=0 and complex points with sum x_j^2=0. The coefficient identity is Delta(s^m)=2m(2m+1)s^(m-1), specifically in dimension three. Smooth cutoffs prove H_0^1 membership from the closure definition. Exact radial integration, trace multiplication and Green's identity give all stated constants. In particular Im(J_epsilon)/epsilon tends to -4*pi*R/k0, while the fields converge to the nonzero eigenfunction in every stated C^m norm and in H^1.
- T2: domain density, symmetry, positivity and the conjugate-linear Riesz functional are valid. Surjectivity of A+I implies selfadjointness through the adjoint kernel identity. The nonreal estimate makes the range closed; the adjoint estimate makes it dense, hence onto. The exact T1 eigenvector supplies the lower bound. Both norm bounds hold for every epsilon>0 and give the limit by squeezing.
- T3: the strong one-sided difference quotient gives a(h,psi)-k0^2(h,psi)=2*k0*c*(u,psi). When h is in H_0^1, conjugating the original equation tested with h contradicts nonzero 2*k0*c*||u||^2. No rough-boundary trace is used. When h is merely in H^1, the separate H^2/smooth-boundary Green identity instead gives the stated positive boundary pairing, with c rather than its conjugate. The real ball path gives 4*pi*R/k0 on both sides and the imaginary path multiplies both by i.
- T4: the exact difference quotient proves entire Banach-valued dependence; the norm is exactly |z-k0|. Constant observation functions are real analytic. No physical realization follows or is asserted.

The foundational dependencies are power-series calculus, Hilbert completeness and Riesz representation, elementary adjoint identities, smooth-domain trace/density/Green facts, and continuity of bounded linear maps. There is no cited external-paper theorem used in the proof, so the conditional arXiv-first reference-matching procedure has no triggering statement. The standard trace and H^2/H^1 Green facts were additionally checked against Theorem 2.1.11 and Lemma 2.1.13, printed page 40, in the author-hosted [Topics in Spectral Geometry](https://michaellevitin.net/Book/TSG230529.pdf). This was retrieved as a primary-source search excerpt; the full PDF open exceeded the tool's size limit. The stronger H^{1/2} normal-trace conclusion is independently obtained here from smooth normal coefficients and traces of the first derivatives of u.

Two bounded independent subaudits were explicitly requested with `gpt-6-astra` and `ultra`, covering T2 and T3. Their findings agree with the parent reconstruction and identify no error or gap. Their agreement is supplementary review evidence, not a replacement for the displayed proof. Effective backend identity was not independently attested.

## Scope limitations

This is a mathematical proof audit of the supplied auxiliary statement. It establishes no physical incident/scattered decomposition, radiation condition, obstacle counterpair, extra frequency measurement, or original-problem uniqueness/nonuniqueness conclusion. No journal theorem or Labreuche theorem was imported or adjudicated. No Lean build, numerical certificate or floating-point check was used.

SOURCES and RESUME were read for scope consistency. Their predecessor hashes, historical execution identifiers and assertions of prior PDF possession were not independently recertified. The [publisher record](https://www.aimsciences.org/article/doi/10.3934/ipi.2026004) corroborates the supplied limited journal metadata, without becoming a proof dependency. The versioned arXiv abstract retrieval returned a cache miss. Neither retrieval limitations nor unrecertified nondependent historical claims are mathematical counterexamples or proof gaps.

## First unproved or false line

None in the submitted T1--T4 proof. No first open arrow remains within this verification task. The original physical inverse-obstacle problem lies outside the target and is not adjudicated.

## Reproducibility and completion

Read the submitted statement and proof in order, then compare every deduction with `audit/statement_checks.jsonl` and every dependency with `audit/reference_checks.jsonl`. The normalized run metadata records the mathematical target and allowed visibility; it is not represented as a byte-identical archive of the author's frozen packet. `audit/submitted_prompt.md` preserves a byte copy of this run's runtime-provided `prompt.md`; this is an input snapshot, not a claim about the author's predecessor package. Recompute the radial identities and the weak-equation differentiation symbolically as written; no numerical executable is needed. `audit/` contains snapshots of the actual verifier memory records, including report and event logs. The output was validated through `validate_verification_output` and written through `write_verification_output`.

All new artifacts are inside this isolated verification workspace. No control state, Git branch, predecessor source, other workspace, runtime, package, publication, device-B state, or Goal status was modified. `STATE_DELTA.json` describes this run only and is not a canonical claim promotion. `CHECKSUMS.sha256` binds an explicit list of verifier-owned result artifacts and audit snapshots; it intentionally excludes itself and the runtime-owned live `log.md`. The first checksum attempt accidentally included that locked live log and is preserved as `audit/CHECKSUMS.attempt1.REJECTED.txt`; it is not a valid integrity manifest. The corrected manifest is regenerated with terminating error handling and checked against every listed file.
