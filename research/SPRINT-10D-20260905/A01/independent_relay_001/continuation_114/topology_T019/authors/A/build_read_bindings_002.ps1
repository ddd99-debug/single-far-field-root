$ErrorActionPreference = 'Stop'
$readPathsA = @(
  'AGENTS.md',
  'data/c018_topology/T019.md',
  'data/c018_topology/T019/refs/USER_TASK.md',
  'BOUNDARY_C114.json',
  'INPUT_MANIFEST_C114.json',
  'results/c018_topology/T019/EXACT_PLANE_PENCIL.md',
  'results/c018_topology/T019/prompt_lineage/001_received_steering.txt',
  'results/c018_topology/T019/prompt_lineage/014_received_root_steering003.txt',
  'results/c018_topology/T019/lead/003_SOURCE_CYCLIC_TEST.md',
  'inputs/c114/C113/topology_T018/review_packet002/STATEMENT.md',
  'inputs/c114/C113/topology_T018/review_packet002/DEFINITIONS.md',
  'inputs/c114/C113/topology_T018/review_packet002/DEPENDENCIES.md',
  'inputs/c114/C113/topology_T018/review_packet002/PROOF.md',
  'inputs/c114/C113/topology_T018/review_packet002/dependencies/C095_central.tex',
  'inputs/c114/C113/topology_T018/review_packet002/dependencies/C095_infinite_inverse.tex',
  'inputs/c114/C113/topology_T018/review_packet002/dependencies/C095_analytic_foundations.tex',
  'inputs/c114/C113/topology_T018/review_packet002/dependencies/C105_PROOF.md',
  'inputs/c114/C113/topology_T018/review_packet002/dependencies/C111_STATEMENT.md',
  'inputs/c114/C113/topology_T018/review_packet002/dependencies/C111_PROOF.md',
  'inputs/c114/C113/topology_T018/review_packet002/dependencies/CENTER_FRAME_REPAIR_007.md',
  '.agents/skills/direct-proving/SKILL.md',
  '.agents/skills/construct-counterexamples/SKILL.md',
  '.agents/skills/search-math-results/SKILL.md',
  'results/c018_topology/T019/authors/B/DERIVATION.md',
  'results/c018_topology/T019/authors/B/PAIRED_OUTER_COLUMN_002.md',
  'results/c018_topology/T019/authors/B/UNELIMINATED_PRINCIPAL_003.md',
  'results/c018_topology/T019/authors/B/ACTUAL_HEAD_AND_HOSTILE_TESTS_004.md',
  'results/c018_topology/T019/authors/C/DERIVATION.md',
  'results/c018_topology/T019/authors/C/SOURCE_CYCLIC_FOLLOWTHROUGH_004.md'
)
$readManifestA = Get-Content -LiteralPath 'INPUT_MANIFEST_C114.json' -Raw | ConvertFrom-Json
$bindingEntriesA = foreach ($readPathA in $readPathsA) {
  $infoA = Get-Item -LiteralPath $readPathA
  $hashA = (Get-FileHash -LiteralPath $readPathA -Algorithm SHA256).Hash.ToLowerInvariant()
  $frozenA = $readManifestA.entries | Where-Object { $_.staged_path -eq $readPathA } | Select-Object -First 1
  [ordered]@{
    path=$readPathA
    scope_reference='READ_SCOPE.md; not a claim of full-file content read unless specified there'
    bytes=$infoA.Length
    last_write_time_utc=$infoA.LastWriteTimeUtc.ToString('o')
    sha256_at_binding=$hashA
    manifest_sha256=if($frozenA){$frozenA.sha256}else{$null}
    manifest_match=if($frozenA){$hashA -eq $frozenA.sha256}else{$null}
  }
}
$badEntriesA = @($bindingEntriesA | Where-Object { $null -ne $_.manifest_match -and -not $_.manifest_match })
if ($badEntriesA.Count -ne 0) { throw 'Source manifest hash mismatch; no binding file published.' }
$bindingOutputA = 'results/c018_topology/T019/authors/A/READ_BINDINGS_002.json'
if (Test-Path -LiteralPath $bindingOutputA) { throw 'Refusing to overwrite append-only output.' }
$bindingDocumentA = [ordered]@{
  schema='C114.author_A.read_bindings.v2'
  binding_utc=[DateTime]::UtcNow.ToString('o')
  supersedes='READ_BINDINGS.json is a preserved failed null artifact, not a valid binding'
  historical_read_time_hash_claim=$false
  note='Final source hashes do not certify mathematics or earlier changing-peer bytes.'
  entries=@($bindingEntriesA)
}
$bindingDocumentA | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $bindingOutputA -Encoding utf8
[ordered]@{
  bound_sources=$bindingEntriesA.Count
  manifest_compared=@($bindingEntriesA | Where-Object { $null -ne $_.manifest_match }).Count
  manifest_mismatches=$badEntriesA.Count
  output=$bindingOutputA
} | ConvertTo-Json
