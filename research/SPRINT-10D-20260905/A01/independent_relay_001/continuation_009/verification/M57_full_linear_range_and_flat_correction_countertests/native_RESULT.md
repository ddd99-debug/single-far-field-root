# Verification result

Run: 20260909T013709Z_d8872ccb9a18

Terminal verdict: PROVED

This terminal verdict is scoped to the submitted four-part statement. The native verification verdict is `correct`. No canonical claim or original fixed-plane problem is promoted.

RH_MODE = AUDIT_RH. Allowed history consists of the current statement, proof and applicable verification instructions. Both independent helpers used gpt-6-astra with ultra reasoning. No prior verdict, old canonical seed, numerical cutoff or consensus was a premise.

## Statement and hypotheses

The audited theorem is the current task statement: the three coefficient criteria; exact range equivalences for real rapid imaginary m=1 loads under arbitrary real shapes; the smooth-flat bump family with pointwise finite-Herglotz preimages but no jointly bounded field preimages; and the exact nonlinear graph correction for the stated auxiliary finite-Herglotz illumination. The full mathematical statement is recorded in [STATEMENT.md](STATEMENT.md).

The audit preserves frequency one, the first two positive j_1 roots, globally smooth entire incident fields, outgoing fields smooth at the inner sphere, distribution-Herglotz densities, real smooth shapes and real q coefficients. Parameter hypotheses are eta in (0,1), the specified real bump with rho(0)=1, and real sufficiently small e.

## Proof and dependencies

[AUDIT_TRACE.md](AUDIT_TRACE.md) contains 24 sequential checked items and the deductions supporting each one. [DEPENDENCY_GRAPH.mmd](DEPENDENCY_GRAPH.mmd) records their logical dependencies. Every critical-error and gap list is empty. The standard analytic implicit-function and unique-continuation results were checked arXiv-first, followed by contextual web fallback; unsuitable search hits were not used as premises.

The radial phase argument covers every degree: Delta_0<0, Delta_1=0 and Delta_l>0 for every l>=2. The outgoing converse proves boundary smoothness and uniform Sommerfeld radiation. The shape invariant can also be seen directly from the real integral of |Psi|^2 f_R P_l'. The exact graph coefficients and flux uniqueness calculation were independently reconstructed.

## Scope and first unsupported implication

No unproved or false line was found within the submitted scope. This is a mathematical proof audit, without a claimed numerical or proof-assistant certificate. No computation, installed package or formalization is needed for the carrying arguments.

Items 1–3 concern only the fixed base linearization and chosen loads. They do not identify a canonical/Borel residual or classify a nonlinear moving-boundary range. Item 4 uses variable auxiliary illumination, nonzero with degree-one coefficient fixed at one; it vanishes on the real z-axis and cannot be a coefficient-one plane wave. After the flat substitution its first epsilon derivative is zero, not the prescribed tangent. The original fixed-plane uniqueness/exact-pair alternative and prescribed-plane continuation remain outside this audit.

## Reproducibility

1. Read the supplied proof in its original order and compare each numbered formula against the corresponding item in AUDIT_TRACE.md.
2. Inspect `../../memory/20260909T013709Z_d8872ccb9a18/statement_checks.jsonl` and `reference_checks.jsonl` for the persisted checks. The other required memory channels contain retrieval responses, helper audit metadata, the failed-check inventory and the final report.
3. Reproduce the radial identities algebraically from the displayed ODE, recurrence and finite sums; no finite numerical cutoff is involved. Reproduce the graph coefficient by substituting g=3et+c e^2 into the scalar equation.
4. The source links in AUDIT_TRACE.md include the exact standard-theorem specializations. The final schema was accepted by validate_verification_output and written with write_verification_output.
5. CHECKSUMS.sha256 identifies the generated report files and frozen run-memory snapshot. Paths in that manifest are relative to this directory. Hashes may be recomputed with PowerShell Get-FileHash -Algorithm SHA256.

All outputs are confined to the isolated verification workspace. No branch, control state, Goal status, other device or frozen source was changed.

The runtime-owned live `log.md` remains open and is excluded from the immutable checksum inventory. `CHECKSUMS.initial-unvalidated.sha256` preserves the failed first packaging attempt; only `CHECKSUMS.sha256` is the validated manifest. This packaging issue does not affect the proof audit or verification JSON.
