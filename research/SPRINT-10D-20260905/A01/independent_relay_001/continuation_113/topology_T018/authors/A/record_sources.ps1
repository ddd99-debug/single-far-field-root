$ErrorActionPreference = 'Stop'
$workspaceRoot = (Resolve-Path -LiteralPath '.').Path
$authorRoot = [IO.Path]::GetFullPath((Join-Path $workspaceRoot 'results/c018_topology/T018/authors/A'))
if (-not $authorRoot.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Author directory outside workspace' }
$utf8 = [Text.UTF8Encoding]::new($false)
function SourcePath([string]$relative) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $relative))
    if (-not $resolved.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw "Source outside workspace: $relative" }
    return $resolved
}
function SaveAuthor([string]$name, [string]$content) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $authorRoot $name))
    if (-not $resolved.StartsWith($authorRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Write outside assigned author directory' }
    [IO.File]::WriteAllText($resolved, $content, $utf8)
}
$manifestBytes = [IO.File]::ReadAllBytes((SourcePath 'INPUT_MANIFEST_C113.json'))
$manifest = $utf8.GetString($manifestBytes) | ConvertFrom-Json
$expected = @{}
foreach ($entry in $manifest.entries) { $expected[$entry.staged_path.Replace('\','/')] = $entry.sha256 }
$sources = [Collections.Generic.List[object]]::new()
function AddSource([string]$path,[string]$scope,[string]$use,[object[]]$ranges=@()) {
    $sources.Add([pscustomobject]@{path=$path; semantic_read_scope=$scope; use=$use; ranges=$ranges})
}
AddSource 'AGENTS.md' 'FULL' 'Contract; current C113 user restrictions supersede old C097 routing'
AddSource '.agents/skills/direct-proving/SKILL.md' 'FULL' 'Direct proof screening; service persistence superseded by explicit no-service authorization'
AddSource '.agents/skills/construct-counterexamples/SKILL.md' 'FULL' 'Countertest method; no descendants/services'
AddSource 'data/c018_topology/T018.md' 'FULL' 'Current mathematical task'
AddSource 'data/c018_topology/T018/refs/USER_TASK.md' 'FULL' 'Current user task'
AddSource 'BOUNDARY_C113.json' 'FULL' 'Current finite authorization and times'
AddSource 'INPUT_MANIFEST_C113.json' 'FULL_STRUCTURAL_PARSE; displayed body was truncated; relevant entries inspected' 'Exact staged-source alias and hash inventory; not mathematical proof'
AddSource 'results/c018_topology/T018/ACTUAL_TUBE_AND_SOURCE.md' 'FULL including appended definition002' 'Only shared U002; prior closed-Hinf wording superseded'
AddSource 'inputs/c113/C112/RESULT.md' 'FULL' 'Prior scope only; no verdict as premise'
AddSource 'inputs/c113/C112/REVIEW_COVERAGE.md' 'FULL' 'Prior coverage only; no verdict as premise'
AddSource 'inputs/c113/C112/topology_T017/audit001/packet001/STATEMENT.md' 'FULL' 'Exact prior statement scope'
AddSource 'inputs/c113/C112/topology_T017/audit001/packet001/SOURCE_BINDINGS.json' 'FULL' 'Prior byte/dependency scope; no acceptance inherited'
foreach ($name in @('ACTUAL_LINEARIZATION_001','REAL_TAIL_ESTIMATE_002','CHECKS_AND_LIMITS_003','FOLLOW_THROUGH_004')) {
    AddSource "inputs/c113/C112/topology_T017/authors/A/$name.md" 'FULL; initially truncated portions were reread in bounded chunks' 'Ordered real product, output tail, single-center correction, source/collar qualification'
}
foreach ($name in @('ACTUAL_CORE_AND_SOURCE_CANCELLATION_001','OVERLAP_AND_FULL_CORE_JETS_002','PREDICTOR_CLOSURE_COUNTERTEST_003','MONOPOLE_RANGE_FINAL_TEST_004')) {
    AddSource "inputs/c113/C112/topology_T017/authors/B/$name.md" 'FULL' 'Complete actual source/core jets and limits; not an off-zero inherited inverse'
}
foreach ($name in @('NONLINEAR_CLOSURE_TEST_001','OFF_ZERO_FULL_PDE_DERIVATION_002','PHYSICAL_COUNTERTEST_AND_WIDTH_003','ACTUAL_CLOSURE_BUDGET_004','FINAL_BETA_PROTECTION_CHECK_005')) {
    AddSource "inputs/c113/C112/topology_T017/authors/C/$name.md" 'FULL' 'Full physical off-zero derivative, width, flux and closure limitations'
}
foreach ($name in @('STATEMENT','PROOF','COLLAR_LEMMA','DEPENDENCIES')) {
    AddSource "inputs/c112/C111/topology_T016/packet001/$name.md" 'FULL' 'Actual positive anchor, old graph and paid collar; no new values invented'
}
AddSource 'inputs/c112/C111/topology_T016/packet001/dependencies/CENTER_FRAME_MATH_REPAIR_007.md' 'FULL' 'Single true source-center recovery'
AddSource 'inputs/c109/C108/topology_T013/authors/H/H_OPERATOR_DERIVATION.md' 'FULL; tail reread after initial output truncation' 'Ordered high operator; obsolete center row excluded in favor repair007'
AddSource 'inputs/c111/C110/topology_T015/review_packet002/dependencies/C108_H003.md' 'FULL' 'Corrected prior complete high product scope'
AddSource 'inputs/c108/C095/manuscript/appendices/analytic_foundations.tex' 'SCOPED lines66-168 and726-1112; complete used CFIE, normal/real/projected/conformal/complex-Q proof sections, not whole manuscript' 'Actual forward and complete correction definitions' @(@(66,168),@(726,1112))
AddSource 'inputs/c108/C105/PROOF.md' 'SCOPED lines229-555; PartIII sections1-5, not whole omnibus' 'Actual forward/normal/projection/inverse/holomorphy scope' @(@(229,555))
AddSource 'inputs/c108/C107/CORPUS_INDEX_USAGE.md' 'FULL' 'Directed provenance comparison only; no corpus/world firstness'
foreach ($name in @('LEAD_SOURCE_AND_PROJECTION_TEST_001','LEAD_JOINT_FROZEN_ROW_TEST_002','LEAD_SOURCE_RELATIVE_FOLLOWTHROUGH_003','LEAD_ROTATED_CONORMAL_DIFFERENCE_004')) {
    AddSource "results/c018_topology/T018/$name.md" 'FULL' 'Current same-U author derivations; not independently accepted'
}
AddSource 'results/c018_topology/T018/authors/B/PHYSICAL_COEFFICIENT_BOUNDS_001.md' 'FULL' 'Actual coefficient and complex kernel test; colleague bytes not changed'
AddSource 'results/c018_topology/T018/authors/C/FIXED_PROJECTION_EQUIVALENCE_002.md' 'FULL' 'Physical row/projection equivalence scope; colleague bytes not changed'
AddSource 'inputs/c108/priors/C104/p005_STATEMENT.md' 'FULL' 'Nearest directed lower-cost theorem scope ONLY; not premise'
AddSource 'inputs/c108/priors/C104/p001_DEPENDENCY_SCOPE.md' 'FULL' 'Nearest directed dependency scope ONLY; not premise'
AddSource 'inputs/c108/priors/C104/p002_PROOF.md' 'PARTIAL_DISPLAY; combined tool output truncated the middle; not claimed fully read' 'Comparison context only, NO mathematical conclusion here depends on this proof'
$bindings = [Collections.Generic.List[object]]::new()
$capture = [Text.StringBuilder]::new()
[void]$capture.AppendLine('AUTHOR A SOURCE CAPTURE. Reproducible file reads and hashes; not mathematical verification.')
[void]$capture.AppendLine('Semantic read scope and raw capture scope are separate; capturing bytes does not claim model reading.')
$mismatches = [Collections.Generic.List[string]]::new()
foreach ($source in $sources) {
    $bytes = [IO.File]::ReadAllBytes((SourcePath $source.path))
    $hash = [Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($bytes)).ToLowerInvariant()
    $body = $utf8.GetString($bytes)
    $lines = $body -split '\r?\n'
    $expectedHash = $expected[$source.path.Replace('\','/')]
    $matches = if ($null -eq $expectedHash) { $null } else { $hash -eq $expectedHash }
    if ($matches -eq $false) { $mismatches.Add($source.path) }
    $bindings.Add([pscustomobject]@{path=$source.path; sha256=$hash; bytes=$bytes.Length; semantic_read_scope=$source.semantic_read_scope; use=$source.use; captured_line_ranges=$source.ranges; manifest_sha256=$expectedHash; matches_manifest=$matches})
    [void]$capture.AppendLine("`nSOURCE $($source.path)`nSHA256 $hash`nSEMANTIC_SCOPE $($source.semantic_read_scope)`nUSE $($source.use)")
    if ($source.path -eq 'INPUT_MANIFEST_C113.json') {
        [void]$capture.AppendLine("STRUCTURAL_PARSE_ONLY: schema=$($manifest.schema); entries=$($manifest.entries.Count)")
    } elseif ($source.ranges.Count -gt 0) {
        foreach ($range in $source.ranges) {
            [void]$capture.AppendLine("CAPTURE lines $($range[0])-$($range[1])")
            for ($lineNumber=[int]$range[0]; $lineNumber -le [int]$range[1] -and $lineNumber -le $lines.Length; $lineNumber++) {
                [void]$capture.AppendLine("${lineNumber}: $($lines[$lineNumber-1])")
            }
        }
    } else {
        [void]$capture.AppendLine('RAW_CAPTURE entire source; semantic scope remains exactly the label above.')
        [void]$capture.AppendLine($body)
    }
}
$record = [ordered]@{schema='c113-author-A-source-snapshot-v1'; captured_utc=[DateTime]::UtcNow.ToString('o'); manifest_entries=$manifest.entries.Count; sources=$bindings; manifest_mismatches=$mismatches; mathematical_verification=$false; numerical_claims=$false}
SaveAuthor 'SOURCE_READ_BINDINGS.json' ($record | ConvertTo-Json -Depth 10)
SaveAuthor 'RAW_SOURCE_READ_LOG.txt' $capture.ToString()
$report = "Captured $($bindings.Count) source bindings. Manifest entries: $($manifest.entries.Count). Hash mismatches: $($mismatches.Count).`nOutput scope: assigned authors/A only. No numerical mathematics, external service or source mutation.`n"
SaveAuthor 'PROVENANCE_RUN_OUTPUT.txt' $report
Write-Output $report
if ($mismatches.Count -gt 0) { throw ('Manifest hash mismatch: '+($mismatches -join ', ')) }
