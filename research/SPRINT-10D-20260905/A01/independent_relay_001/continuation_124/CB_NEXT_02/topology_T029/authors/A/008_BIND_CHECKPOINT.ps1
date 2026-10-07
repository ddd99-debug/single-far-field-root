$ErrorActionPreference = 'Stop'
$workspacePath = (Get-Location).Path
$authorPath = Join-Path $workspacePath 'results/c018_topology/T029/authors/A'
$authorResolved = [System.IO.Path]::GetFullPath($authorPath)
if (-not $authorResolved.StartsWith($workspacePath + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Author output escaped workspace' }
$relativeReads = @(
  'data/c018_topology/T029.md',
  'data/c018_topology/T029.refs/TASK.md',
  'data/c018_topology/T029.refs/BOUNDARY.json',
  'data/c018_topology/T029.refs/MANIFEST.json',
  'data/c018_topology/T029.refs/DEPENDENCY_INPUTS.json',
  'results/c018_topology/T029/OBJECT_AND_SCOPE.md',
  '.agents/skills/obtain-immediate-conclusions/SKILL.md',
  '.agents/skills/construct-counterexamples/SKILL.md',
  'results/c018_topology/T029/lead/001_ACTUAL_NODAL_CELL_SCOPE_TEST.md',
  'results/c018_topology/T029/lead/002_DEMODULATED_REAL_WALL_FULL_FLUX.md',
  'results/c018_topology/T029/lead/003_TORUS_WHOLE_THIN_SHELL_SCREEN.md',
  'inputs/c108/C107/CORPUS_INDEX_USAGE.md',
  'inputs/c121/C120/RESULT.md',
  'inputs/c122/INCREMENT001/C107/ACTUAL_GEOMETRY_AND_SOURCE.md',
  'inputs/c122/INCREMENT001/C107/FULL_RESPONSE_AND_REACHABILITY.md',
  'results/c018_topology/T029/authors/B/002_FULL_SHELL_PHASE_RELATION.md',
  'results/c018_topology/T029/authors/B/006_ORIGINAL_P_NONLOCAL_PHASE_OPERATOR.md',
  'results/c018_topology/T029/authors/C/003_ACTUAL_TORUS_REFLECTION_AND_CRITICAL_WALL.md',
  'results/c018_topology/T029/authors/C/004_TORUS_PERIOD_TEST_WITH_ALL_ZEROS_RETAINED.md',
  'results/c018_topology/T029/authors/C/005_PRIOR_AND_FULL_DOMAIN_BOUNDARY.md'
)
$dependencies = Get-Content -Raw -LiteralPath (Join-Path $workspacePath 'data/c018_topology/T029.refs/DEPENDENCY_INPUTS.json') | ConvertFrom-Json
$records = @()
foreach ($relativePath in $relativeReads) {
  $filePath = Join-Path $workspacePath $relativePath
  $item = Get-Item -LiteralPath $filePath
  $records += [ordered]@{path=$relativePath;read_scope='FULL';bytes=$item.Length;sha256_at_checkpoint=(Get-FileHash -LiteralPath $filePath -Algorithm SHA256).Hash.ToLower()}
}
$mandatoryMatches = 0
foreach ($source in $dependencies.sources) {
  $filePath = Join-Path $workspacePath $source.native_reference
  $item = Get-Item -LiteralPath $filePath
  $actualHash = (Get-FileHash -LiteralPath $filePath -Algorithm SHA256).Hash.ToLower()
  $match = ($actualHash -eq $source.sha256) -and ($item.Length -eq $source.bytes)
  if ($match) { $mandatoryMatches++ }
  $records += [ordered]@{path=$source.native_reference;read_scope='FULL';bytes=$item.Length;sha256_at_checkpoint=$actualHash;expected_sha256=$source.sha256;manifest_match=$match}
}
if ($mandatoryMatches -ne 11) { throw 'Mandatory source manifest mismatch' }
$records += [ordered]@{path='inputs/c107/CLAIM_INDEX.jsonl';read_scope='PARTIAL_INDEX_ONLY';detail='12 matched heading/path records, output partly truncated; underlying proofs not read'}
$records += [ordered]@{path='inputs/c107/corpus_text/*';read_scope='FILE_NAMES_ONLY';detail='accidental overbroad name inventory, truncated; no body reads or hash-only proof claim'}
$records += [ordered]@{path='inputs/c099/continuation_065/phase059/SUBMITTED_STATEMENT.md';read_scope='M_REPORTED_NOT_READ_BY_A';detail='not a carrying premise'}
$records += [ordered]@{path='inputs/c099/continuation_065/phase059/SUBMITTED_PROOF.md';read_scope='M_REPORTED_NOT_READ_BY_A';detail='not a carrying premise'}
$records += [ordered]@{path='inputs/c099/continuation_065/LITERATURE_COMPARISON.md';read_scope='M_REPORTED_NOT_READ_BY_A';detail='not a carrying premise'}
$records += [ordered]@{path='https://arxiv.org/pdf/2005.01541';read_scope='PARTIAL';detail='primary PDF lines0-750 including entire Theorem3.1 and proof plus setup; raw PDF download failed; actual web text captures saved locally'}
$binding = [ordered]@{time_utc=[DateTime]::UtcNow.ToString('o');hash_time_semantics='checkpoint-time hashes; dynamic colleague files are not claimed immutable across their earlier read';mandatory_aliases=11;mandatory_matches=$mandatoryMatches;records=$records}
$binding | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $authorPath 'READ_BINDINGS.json') -Encoding utf8
$receipt = [ordered]@{status='CHECKPOINT_BINDINGS_WRITTEN';time_utc=[DateTime]::UtcNow.ToString('o');mandatory_aliases=11;mandatory_hash_and_byte_matches=$mandatoryMatches;full_local_files=$relativeReads.Count+11;mathematical_computations=0;pending_requests=0}
$receipt | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $authorPath 'BIND_ACTUAL_RETURN.json') -Encoding utf8
$files = Get-ChildItem -LiteralPath $authorPath -Recurse -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object FullName
$hashLines = foreach ($file in $files) {
  $relative = $file.FullName.Substring($authorResolved.Length + 1).Replace('\','/')
  '{0}  {1}' -f (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLower(), $relative
}
$hashLines | Set-Content -LiteralPath (Join-Path $authorPath 'CHECKSUMS.sha256') -Encoding utf8
$receipt | ConvertTo-Json -Depth 5
