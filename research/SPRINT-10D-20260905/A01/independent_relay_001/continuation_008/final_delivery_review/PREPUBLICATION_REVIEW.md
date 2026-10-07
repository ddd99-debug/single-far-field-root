# Report-generator draft review: pending final delivery

Reviewer: final_scope_audit, GPT-6 Astra/ultra, A-only continuation 008.
Status: PREPUBLICATION PENDING. This is not a final report-byte binding,
publication check, native-verdict check, or original-Goal completion
review. The report generator was read completely and was not executed.
The root may still revise it. DRAFT_OBSERVATION.json records the actual
later static source observation, not an invented snapshot of the first
read. No generated RESULT, PR, Issue, or RESUME bytes are bound yet.

The findings below preserve the first full-read observations. Several
were repaired concurrently before this note was completed. Read
REPAIR_READBACK.md for the independently observed repair status;
the earlier quoted sentences are not assertions that all remain in
the latest generator.

## 1. Mathematical scope already stated correctly

The RESULT template clearly says the original full fixed-plane Goal
remains unresolved. Its M46 section identifies k=1, the first two j1
zeros, U0=j1(r)Psi, p=e^(iz), and the fixed linear path
(1-epsilon)U0+epsilon p. It states the actual N-not-E2 conclusion and
the o(epsilon^2) obstruction for C2-in-each-Cm real graph paths with
arbitrary first velocities. It does not apply that obstruction to
arbitrary curved incident paths or to the original fixed-plane class.

The fixed finite-N sections retain the low-order seed, permit constants,
the small-parameter interval and azimuthal band to depend on N, and
explicitly withhold convergence and endpoint admissibility. The M48
countertests are described as failures of specified function-space
formulations, not exclusion of exact correlated solution manifolds.
The separate linear diagnostic correctly distinguishes sufficient A1
estimates from the weaker sufficient normalized supergeometric condition.

These checks use the complete proofs already independently reviewed,
not their native verdicts. No mathematical claim in the completed
finite-order or entire-space packets needs to be broadened for this
report. M49's mathematics is under the separately assigned complete
review; this subtask has not accepted or rejected that new proof.

## 2. Concrete text changes required before final delivery

1. RESULT currently says: "不同 N 的端点多项式并非同一解析入射路径。"
   The proved claim is that no common convergent analytic path has been
   established. A categorical nonexistence statement is stronger and
   is not supplied by the coefficient construction. Replace it by:
   "尚未证明不同 N 的端点多项式来自同一条收敛的解析入射路径。"
   The function-space countertests likewise do not prove divergence of
   the actual constructed coefficient sequence.

2. PR currently says: "发布经过实际Git index/提交树和两级校验清单、未改动仓库规则检查。"
   The same generator identifies its output as precommit and not yet
   published. Until those real checks finish, use:
   "发布仍须通过实际 Git index/提交树、两级校验清单和未改动仓库规则检查；以随后保存的实际记录为准。"
   A completed-tense replacement is appropriate only after observing the
   corresponding committed-tree and repository-rule results. RESULT's
   existing "发布必须经过" and RUN_MANIFEST's pending gate are consistent.

3. PR and Issue refer to a "指定线性入射路径" without defining it in
   those self-contained deliverables. Add the actual scope once to each:
   "这里固定 k=1、a<b 为 j1 的前两个正零点，U0=j1(r)(theta_x+i theta_y)，
   p=e^(iz)，入射路径为 (1-epsilon)U0+epsilon p。"
   Specify the excluded remainder as o(epsilon^2), as the complete
   physical corollary does. This prevents a standalone Issue comment
   from being read as an obstruction for every incident path.

4. The bare file reference "continuation008/VERIFICATION_INDEX.md" in
   PR does not name the actual directory. Use
   "continuation_008/VERIFICATION_INDEX.md" or the full repository path.
   Descriptive titles using "continuation008" need not be renamed.

5. Issue says: "此前集中报告原样保留于下方。" The inspected generator does
   not append those reports. Retain this sentence only if the actual
   publisher supplies them below. If the new text is a separate comment,
   replace it with "此前集中报告保留在 Issue 的原有记录中。" If the issue
   body is edited instead, verify preservation in the actual final body.

## 3. Small terminology refinements

Use "实际规范一阶径向速度" in place of "实际规范半径切向".
The complex latitude parameter and the perturbation parameter should be
distinguished: for each sufficiently small nonzero real epsilon, the
additive radius has a zero at a complex latitude parameter z in C*.
The proof does not require taking epsilon to be nonreal. A direct
replacement is:
"对任意充分小的非零实 epsilon，加法半径在纬线的复参数 z∈C* 处出现零点。"

For exact quantifiers, the main finite-order statement may say N>=3,
with N=2 supplied separately by the quadratic seed. The shorter phrase
"每个固定有限 N" does not cause an original-goal overclaim, but the
explicit lower index aligns immediately with the frozen statement.

## 4. Actual terminal and publication gates still to be observed

The first read only required that M48 appear. Before the later static
observation the root had already added the M49 existence assertion and
its exact scope entry. That specific missing-entry concern is resolved
in the later draft; no claim is made that M49 has actually completed.

For final generation, check the complete intended candidate set, reject
duplicates, and require the actual terminal bindings for each. Merely
checking that M48 and M49 are present and all included rows say correct
does not exclude a missing earlier request. The candidate-to-scope loop
prevents unknown entries but does not prove completeness. The request
count is dynamic via len(runs); there is no stale hard-coded count of
completed requests in the inspected templates. Dynamic counting still
requires a complete and deduplicated source list.

The exact statements about native replay rows, preserved raw HTTP/MCP
records, runtime exits, commits, health revisions and baseline count are
operational claims to bind from their actual records. They were not
reobserved in this bounded text-only review, and are not certified here.
The health/environment and mathematical-review results already present
in the task should not be silently treated as proof of final publication.

Before external delivery, replace every CURRENT_COMMIT_SHA placeholder
using the actually published commit and resolve the CI sentence against
the actual observed state. Bind the final generated files only after
all accepted scope/status changes are applied. Do not infer that a
native result, a generated local file, or this preliminary review is
an actual Git/index/commit/publication pass.

## 5. Stopping boundary

No report was generated or published. No author proof, root generator,
Git state, B task, Goal, or environment was changed. This preliminary
review remains open for the final generated-byte check requested by the
root. It is deliberately not frozen as final delivery evidence.
