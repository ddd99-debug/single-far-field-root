$ErrorActionPreference = 'Stop'
$taskBRoot = (Get-Location).ProviderPath
$taskBOut = Join-Path $taskBRoot 'results/c018_topology/T020/authors/B'
$taskBSources = @(
 @('AGENTS.md','PARTIAL','Local command output partly truncated; full user-supplied contract governs. No historical verdict used.'),
 @('data/c018_topology/T020.md','FULL','Current problem and finite author boundary.'),
 @('data/c018_topology/T020/refs/USER_TASK.md','FULL','Entire current attachment.'),
 @('data/c018_topology/T020/refs/USER_AUTHORIZATION.md','FULL','Typed authorization.'),
 @('BOUNDARY_C115.json','FULL','Same T0 and deadlines; no control actions.'),
 @('INPUT_MANIFEST_C115.json','PARTIAL','Complete JSON parsed; relevant staged paths/hashes selected. Large text dumps truncated, not represented as full semantic read.'),
 @('results/c018_topology/T020/ACTUAL_RESIDUAL_AND_FRAME.md','FULL','Shared raw fixed-denominator object.'),
 @('.agents/skills/direct-proving/SKILL.md','FULL','Direct proof screening; current local append-only persistence supersedes denied MCP calls.'),
 @('.agents/skills/construct-counterexamples/SKILL.md','FULL','Actual secant implication test; no invented matrix counterexample.'),
 @('inputs/c115/C114/RESULT.md','FULL','Predecessor scope/navigation, not verdict-as-premise.'),
 @('inputs/c115/C114/RESUME.md','FULL','Predecessor scope/navigation.'),
 @('inputs/c115/C114/ROOT_TASK_TO_RESULT.md','FULL','Predecessor task scope.'),
 @('inputs/c115/C114/topology_T019/review_packet002/STATEMENT.md','FULL','Exact repaired hypotheses.'),
 @('inputs/c115/C114/topology_T019/review_packet002/PROOF.md','FULL','Complete coefficient/center/reduced-sign proof; proof(9) controls chart remainder.'),
 @('inputs/c115/C114/topology_T019/review_packet002/DEFINITIONS.md','FULL','Complete OLD F,T,K,section and finite G premises.'),
 @('inputs/c115/C114/topology_T019/review_packet002/DEPENDENCIES.md','FULL','Exact dependency boundary.'),
 @('inputs/c115/C114/topology_T019/REVIEW_COVERAGE.md','FULL','Exposure/navigation only; no acceptance premise.'),
 @('inputs/c115/C114/topology_T019/authors/C/SOURCE_CYCLIC_FOLLOWTHROUGH_004.md','FULL','Actual K0/Hessian route. C4.13 corrected by packet002(9), never silently accepted.'),
 @('inputs/c115/C114/topology_T019/authors/C/NONLINEAR_TUBE_AND_BUDGET_006.md','FULL','Current-geometry old-source response must remain.'),
 @('inputs/c115/C114/topology_T019/authors/C/CYCLIC_INPUT_COST_007.md','FULL','Whole actual old inverse and source return.'),
 @('inputs/c115/C114/topology_T019/authors/C/FAILED_PATHS.md','FULL','Old failures retained with accurate scope.'),
 @('inputs/c112/C111/topology_T016/packet001/STATEMENT.md','FULL','Actual graph/source definitions; section-generated correction limit.'),
 @('inputs/c112/C111/topology_T016/packet001/PROOF.md','FULL','Complete seed feedback, actual graph, physical field/source/center and derivative scopes.'),
 @('inputs/c112/C111/topology_T016/packet001/DEPENDENCIES.md','FULL','Exact carrying boundary.'),
 @('inputs/c112/C111/topology_T016/packet001/dependencies/C095_infinite_inverse.tex','FULL','Entire proof across initial read plus untruncated tail reread; all backward/forward tail, high inverse and controls.'),
 @('inputs/c112/C111/topology_T016/packet001/dependencies/C105_PROOF.md','PARTIAL','Exact lines1-128,417-668,750-897,985-1088 read; headings searched. Parts III.4-7, IV.2-3, V, VII used at these scopes. Embedded historical sources elsewhere unread.'),
 @('inputs/c112/C111/topology_T016/packet001/dependencies/C095_analytic_foundations.tex','PARTIAL','an:source and an:rotation statements/proofs, plus headings/targeted search. Other lemmas not fully re-audited.'),
 @('inputs/c111/C110/topology_T015/review_packet002/math/CENTER_FRAME_MATH_REPAIR_007.md','FULL','True centered/uncentered barycenter, fields, means and second-order reconstruction.'),
 @('inputs/c111/C110/topology_T015/review_packet002/ERRATA.md','FULL','Excluded old wrong centered functional.'),
 @('inputs/c114/C113/topology_T018/review_packet002/DEFINITIONS.md','FULL','Actual source, real projection, meridian/normal and all-mode conventions.'),
 @('inputs/c114/C113/topology_T018/review_packet002/PROOF.md','PARTIAL','Initial full request partly truncated; lines244-end subsequently read untruncated. Complete off-zero outer feedback and source/normalization part used; no blanket full-proof review claim.'),
 @('inputs/c115/C114/topology_T019/reviews/R1/FIRST_REPORT.md','PARTIAL','Section7 and transition to8 read; orientation/headings searched. Navigation only.'),
 @('inputs/c115/C114/topology_T019/reviews/R2/FIRST_REPORT.md','PARTIAL','Section8 complete; headings/navigation search. No verdict premise.'),
 @('inputs/c115/C114/topology_T019/reviews/R1/PACKET002_ADDENDUM.md','PARTIAL','Section7 explicit old-reduction subsection and section8 complete. Scope check only.'),
 @('inputs/c115/C114/topology_T019/reviews/R2/PACKET002_ADDENDUM.md','PARTIAL','Sections8-9 complete. Scope check only.'),
 @('results/c018_topology/T020/prompt_lineage/006_ROOT_STEERING001_RECEIVED.txt','FULL','Actual author steering, not review or accepted mathematics.'),
 @('results/c018_topology/T020/prompt_lineage/010_ROOT_STEERING002_RECEIVED.txt','FULL','Actual source-secant proposals independently checked, including C=0.'),
 @('results/c018_topology/T020/lead/001_FINITE_THREE_RESPONSE_RETURN.md','FULL','Equations checked against independent raw source formulas; no peer-verdict use.'),
 @('results/c018_topology/T020/lead/002_CURRENT_T_SCALED_GEOMETRY_TEST.md','FULL','Exact current-t factor and coordinate comparison checked at its lawful-domain scope.'),
 @('results/c018_topology/T020/authors/A/PHYSICAL_JETS_003.md','FULL','Current-source/physical derivative interface inspected; independently differentiated fixed-source forms.'),
 @('results/c018_topology/T020/authors/C/ACTUAL_SOURCE_COST_003.md','FULL','Physical source-cost interface inspected; not used as an inverse or residual bound.')
)
$taskBManifest = Get-Content -LiteralPath (Join-Path $taskBRoot 'INPUT_MANIFEST_C115.json') -Raw | ConvertFrom-Json
$taskBExpected = @{}
foreach ($taskBE in $taskBManifest.entries) { $taskBExpected[$taskBE.staged_path] = $taskBE.sha256 }
$taskBBindings = foreach ($taskBRow in $taskBSources) {
 $taskBPath = [IO.Path]::GetFullPath((Join-Path $taskBRoot $taskBRow[0]))
 if (-not $taskBPath.StartsWith($taskBRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace' }
 $taskBInfo = Get-Item -LiteralPath $taskBPath
 $taskBHash = (Get-FileHash -LiteralPath $taskBPath -Algorithm SHA256).Hash.ToLowerInvariant()
 $taskBExp = $taskBExpected[$taskBRow[0]]
 [ordered]@{path=$taskBRow[0];read_scope=$taskBRow[1];scope_detail=$taskBRow[2];bytes=$taskBInfo.Length;sha256=$taskBHash;last_write_utc=$taskBInfo.LastWriteTimeUtc.ToString('o');manifest_sha256=$taskBExp;manifest_matches=$(if ($taskBExp) {$taskBExp -eq $taskBHash} else {$null})}
}
$taskBResult = [ordered]@{captured_utc=[DateTime]::UtcNow.ToString('o');binding_scope='Current bytes at capture, not fabricated initial-read timestamps';workspace=$taskBRoot;entries=$taskBBindings;unread='All unlisted manuscript/corpus, other author files, old packet001 bytes and unstated dependencies remain UNREAD except filename/heading navigation explicitly disclosed.'}
$taskBResult | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $taskBOut 'SOURCE_BINDINGS.json') -Encoding utf8
$taskBMismatch = @($taskBBindings | Where-Object {$_.manifest_matches -eq $false})
[ordered]@{entries=$taskBBindings.Count;manifest_compared=@($taskBBindings | Where-Object {$null -ne $_.manifest_matches}).Count;mismatches=$taskBMismatch;result='SOURCE_BINDINGS.json written'} | ConvertTo-Json -Depth 6
if ($taskBMismatch.Count -gt 0) { exit 1 }
