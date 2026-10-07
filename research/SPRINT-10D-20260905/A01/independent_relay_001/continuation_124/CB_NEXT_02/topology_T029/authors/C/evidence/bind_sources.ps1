$ErrorActionPreference = 'Stop'
$cWorkspace = (Get-Location).Path
$cOut = Join-Path $cWorkspace 'results/c018_topology/T029/authors/C'
$cManifest = Get-Content -Raw 'data/c018_topology/T029.refs/DEPENDENCY_INPUTS.json' | ConvertFrom-Json
$cBindings = [System.Collections.Generic.List[object]]::new()
foreach ($cSource in $cManifest.sources) {
  $cItem = Get-Item -LiteralPath $cSource.native_reference
  $cHash = (Get-FileHash -LiteralPath $cSource.native_reference -Algorithm SHA256).Hash.ToLowerInvariant()
  $cBindings.Add([pscustomobject]@{
    path=$cSource.native_reference; read_level='FULL'; bytes=$cItem.Length; sha256=$cHash
    expected_bytes=$cSource.bytes; expected_sha256=$cSource.sha256
    matches=($cItem.Length -eq $cSource.bytes -and $cHash -eq $cSource.sha256)
  })
}
$cExtra = @(
 'data/c018_topology/T029.md',
 'data/c018_topology/T029.refs/TASK.md',
 'data/c018_topology/T029.refs/BOUNDARY.json',
 'data/c018_topology/T029.refs/MANIFEST.json',
 'data/c018_topology/T029.refs/DEPENDENCY_INPUTS.json',
 'results/c018_topology/T029/OBJECT_AND_SCOPE.md',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md',
 '.agents/skills/construct-counterexamples/SKILL.md',
 'results/c018_topology/T029/authors/A/001_SELECTED_OBJECT_AND_FIRST_CALCULATION.md',
 'results/c018_topology/T029/authors/A/002_READ_SCOPE_AND_EVENTS.md',
 'results/c018_topology/T029/authors/A/003_GEOMETRY_REJECTION_AND_PRIOR.md',
 'results/c018_topology/T029/authors/B/001_SHARED_OBJECT_REQUEST.md',
 'results/c018_topology/T029/authors/B/002_FULL_SHELL_PHASE_RELATION.md',
 'results/c018_topology/T029/lead/002_DEMODULATED_REAL_WALL_FULL_FLUX.md',
 'results/c018_topology/T029/lead/003_TORUS_WHOLE_THIN_SHELL_SCREEN.md',
 'results/c018_topology/T029/lead/004_NOTATION_AND_PRIOR_SCOPE_CLARIFICATION.md',
 'results/c018_topology/T026/lead/002_PHASE_LIFT_ATTACK.md',
 'results/c018_topology/T025/review_packet005/PROOF_C.md',
 'results/c018_topology/T025/review_packet005/DEPENDENCIES_C.md',
 'inputs/c107/corpus_text/6732cfb7aca00c08ed38d11fc765c205435104c2.txt',
 'inputs/c107/corpus_text/410a80c53423ad8ed4c5d318f5c8fcfefba83ac3.txt',
 'inputs/c099/continuation_065/phase059/SUBMITTED_STATEMENT.md',
 'inputs/c099/continuation_065/phase059/SUBMITTED_PROOF.md',
 'inputs/c099/continuation_065/LITERATURE_COMPARISON.md'
)
foreach ($cPath in $cExtra) {
  $cItem = Get-Item -LiteralPath $cPath
  $cBindings.Add([pscustomobject]@{
    path=$cPath; read_level='FULL'; bytes=$cItem.Length
    sha256=(Get-FileHash -LiteralPath $cPath -Algorithm SHA256).Hash.ToLowerInvariant()
    binding_scope='Post-read hash capture; no independent proof acceptance inferred'
  })
}
$cTaskManifest = Get-Content -Raw 'data/c018_topology/T029.refs/MANIFEST.json' | ConvertFrom-Json
$cTaskActual = $cBindings | Where-Object path -eq 'data/c018_topology/T029.refs/TASK.md'
$cAllMatch = (@($cBindings | Where-Object { $_.PSObject.Properties.Name -contains 'matches' -and -not $_.matches }).Count -eq 0)
$cTaskMatches = ($cTaskActual.bytes -eq $cTaskManifest.files[0].bytes -and $cTaskActual.sha256 -eq $cTaskManifest.files[0].sha256)
$cReport = [ordered]@{
  problem_id='c018_topology/T029'; role='AUTHOR_C'; recorded_at_utc=[DateTime]::UtcNow.ToString('o')
  all_eleven_mandatory_sources_match=$cAllMatch; task_manifest_matches=$cTaskMatches
  hash_capture_scope='Post-read integrity; historical verdicts are not premises'
  sources=$cBindings
  partial_or_index_only=@('inputs/c107/CLAIM_INDEX.jsonl targeted heading snippets','inputs/c107/BLOB_INDEX.jsonl targeted path snippets')
  not_read_or_imported=@('phase034 underlying source contents','Borges-Lai primary paper','M001 file itself; steering summary only','T025 B-family dependencies of PROOF_C')
}
$cBindingPath = Join-Path $cOut 'READ_BINDINGS.json'
if (Test-Path -LiteralPath $cBindingPath) { throw 'Refusing to overwrite earlier READ_BINDINGS.json' }
$cReport | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $cBindingPath -Encoding utf8
$cSummary = [ordered]@{mandatory_count=11; mandatory_matches=$cAllMatch; task_matches=$cTaskMatches; full_read_bindings=$cBindings.Count; output='results/c018_topology/T029/authors/C/READ_BINDINGS.json'}
$cSummary | ConvertTo-Json -Depth 4
if (-not ($cAllMatch -and $cTaskMatches)) { throw 'Input byte mismatch; inspect the persisted report.' }
