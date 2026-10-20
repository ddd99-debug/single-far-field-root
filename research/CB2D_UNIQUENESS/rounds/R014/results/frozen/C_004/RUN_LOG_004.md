# R014 C004 — actual execution and failure record

Stage start from the clock tool: **2026-10-20T17:04:55Z**.
Original hard end remains **2026-10-20T21:03:52Z**.
No time window, Goal, or whole-round state was created.
The task is the same actual \(2/6\) operator throughout.
Proof checkpoint clock: **2026-10-20T17:32:22Z**.
The requested estimate was obtained without using the whole suggested
work period; no additional trial was introduced to fill time.

1. Read coordinator010/012 and their supplied certificate/source scope.
   A guessed `SYMBOL_CERTIFICATE_DEPENDENCIES.md` path did not exist;
   no dependency was inferred from that failed read.
2. Created a finite Laurent reciprocal trial with degree 160. Binary64
   FFT is discovery only. Exact rational coefficient strings were saved
   in `parametrix_discovery_004.json`. The 99130.413 coarse estimate is
   a noncarrying heuristic; its \(8/n\) insertion was not proved.
3. Created the 004 floating operator module with maximum order 800,
   and a 004 interval-only core, leaving the 003 sources untouched.
   Importing the core does not run a 003 main program.
4. Ran `node results/R014_C/finite_block_004.cjs`.
   Actual exit code 0; raw return `finite_block_run_004.log`.
   One fixed block: low rows 400; trial columns 0--480;
   output rows 0--580; checked cross-columns through 680.
   Discovery values: rationalized matrix Frobenius norm about
   1.301453446; whole finite product defect about 0.001343867904.
   The cross-column defect was included and was not zero.
5. Ran `node results/R014_C/range_certificate_004.cjs`.
   Actual exit code 0; initial full return retained in
   `range_certificate_run_004.log`.
6. Added explicit exact predicates for the ratio regular-error bound,
   positive real transfer, the recurrence difference numerator, the
   full weighted source norms, and the sharper 1.86 conclusion.
   Ran the same exact certificate again after these substantive
   predicate additions. Actual exit code 0; final full return:
   `range_certificate_final_run_004.log`.
   All 20 exact predicates passed. No floating contour or library
   Hankel evaluation carries a bound in this run.
7. Replaced the heuristic coarse discussion by an explicit rigorous
   failed comparison as well: the exact rational sufficient upper
   estimate is
   \[
      15833(4174/1000)(24/63)=1586086608/63000>25175.
   \]
   It is stored in `coarse_comparison_004.json`. The original heuristic
   is retained separately; neither is a lower bound on the operator error.
8. Reread the carrying C003 proof and certificate source, including
   the actual rational dual vector. The 003 executable was not rerun
   against its frozen outputs. Structured inspection confirmed the
   recorded pairing, adjoint/RHS/vector bounds and passed predicates.
9. Ran `node results/R014_C/artifact_audit_004.cjs`.
   Actual exit code 0. Every listed 001/002/003 file matched:
   5, 5, and 21 artifacts respectively. Exact source bindings and
   old/new predicate records were saved in `preservation_receipt_004.json`.
   This audit checks bytes/provenance, not independent proof acceptance.

The final new bound is
\(\|S\|<1.343039\), \(\|S\mathcal L-I\|<0.277878\), and
\(\sigma/(1-\eta)<1.859850\).
Combining it with the exact C003 actual-source estimate excludes
the full real linear equation and gives the stated phase-norm
range gap. No nonlinear iteration was performed.

An analytic consequence recorded after the run is the exact cokernel
vector \(v=w-G^*\mathcal L^*w\), where
\(G=(S\mathcal L)^{-1}S\). The proved Neumann ratio and C003 weighted
tail bound give both its infinite correction and a finite evaluation
procedure. Its pairing is below \(-24.5\), yielding the stronger
range-distance lower bound \(39200/1693>23.15\).
This uses the same passed constants; no further floating fit was made.

All new retained artifacts are 004 files in `results/R014_C/`.
No directory outside this cwd was read. No nested model, Git, Goal,
service/configuration change, memory/search retry, shared-store edit,
package installation, or alternate physical input was used.
The earlier Python/runtime failure was not retried.
No whole-problem verifier or Lean call was made.

Reproduction of this stage's carrying check requires only the 004
exact input JSONs, interval module, and certificate script:

```text
node results/R014_C/range_certificate_004.cjs
```

Byte/provenance finalization uses:

```text
node results/R014_C/artifact_audit_004.cjs --finalize
```

The latter creates the complete 004 checksum manifest, excluding the
manifest itself, and immediately verifies it. Auditors should use a
separate authorized copy to preserve all frozen author outputs.
