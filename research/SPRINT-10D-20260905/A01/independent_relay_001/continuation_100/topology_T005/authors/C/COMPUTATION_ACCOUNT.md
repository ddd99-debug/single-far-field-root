# Actual computation and request account

No new floating scattering evaluation, MFS/collocation, optimization, parameter scan, large interval sweep, old A code, model test, nested role, verifier or Lean execution was performed. No install, configuration, service, account, database, Git/GitHub or Goal action was performed.

## Exact executed mathematical commands

1. `python 'results/c018_topology/T005/authors/C/exact_checks.py'`

   Actual exit code: 1. Exposed stdout/stderr: empty. See EXACT_CHECK_FAILURE_001.json. Cause UNKNOWN; this does not count as a successful check. The draft code remains and no environment repair was attempted.

2. `& 'results/c018_topology/T005/authors/C/exact_checks.ps1'`

   Actual exit code: 0. Full exposed output is saved without omission in EXACT_CHECK_OUTPUT_001.json. It checks the exact radial polynomial factorization, rational inequalities bounding the seed, transverse derivative values and a few exact odd-sum identities. The all-N identity is also proved by telescoping in the proof, not extrapolated from samples.

3. `& 'results/c018_topology/T005/authors/C/exact_control_moments.ps1'`

   Actual exit code: 0. Full exposed output is saved in EXACT_CONTROL_MOMENTS_OUTPUT_001.json. It uses integer polynomial integrals with exact common denominators to check the P0-P6 moment table. It does not realize an adjoint or evaluate a physical field.

The first native script uses only small integer polynomial arithmetic and rational comparisons. The second uses integer DivRem; no numerical quadrature or approximate arithmetic is used. Neither supplies analytic tails or nonlinear geometric bounds; those claims, where made, are proved explicitly in text.

Literal check-scope qualification: in the first script, the P3 derivative values and the 4/7 translation coefficient are printed annotations of the written derivation, not automated symbolic-differentiation assertions. The executed assertions check the radial polynomial factorization, rational bounds and the listed odd sums. The complete recurrence/Jacobian derivations are in the proof files.

## Reading, file and native memory operations

Read-only PowerShell operations were Get-Content -Raw (or contiguous Select-Object chunks for analytic_foundations.tex), rg --files within the authorized workspace, Get-ChildItem for requested file lengths, and final Get-FileHash/byte-length bindings. The complete read list and actual hashes are in READ_HASHES.json. No file outside the current workspace was inspected.

An rg manifest search returned exit code 1 with no matches. This was an empty search, not mathematical evidence. One initial large tool response was presentation-truncated; the affected manuscript content was subsequently reread in individual bounded chunks before use. physical_realization.tex scope and endpoint were checked from its initial portion and explicit later portion. No whole-manuscript acceptance is inferred from these reads.

Writes were apply_patch to new files in this author directory, native PowerShell output/hash files in the same directory, and append-only native memory_append/branch_update for c018_topology/T005. Existing task, manuscript, historical files and memory meta were not edited. memory_init was not called by this author.

Native memory_search for existing author C/seed obstruction records returned no hits. Native theorem searches were three completed generic queries: real-component independence/shell multiplicity; Herglotz approximation with growing density norm; regular complex nodal zeros and phase winding. All returned off-target results. Two completed web calls searched generic local-uniqueness and Herglotz terminology. No external theorem was used from an abstract and no full paper was downloaded. Lead's specific private formulas were never submitted to public retrieval.

All command/tool calls returned before author close. There is no owned running execution session, background process, child agent or pending reviewer/verifier request. Upstream service/model queues not exposed by these tools remain UNKNOWN, not claimed empty.
