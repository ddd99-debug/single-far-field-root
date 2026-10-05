$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$taskOutput = Join-Path $taskWorkspace 'results/c018_topology/T021/authors/A'
function Normalize-Relative([string]$value) { return (($value -replace '[\\/]+','/').TrimStart('/')) }
$taskSources = @(
  'data/c018_topology/T021/refs/USER_TASK.md',
  'data/c018_topology/T021/refs/USER_AUTHORIZATION.md',
  'BOUNDARY_C116.json',
  'results/c018_topology/T021/INPUT_BOUNDARY.json',
  'results/c018_topology/T021/ACTUAL_AUGMENTED_SEED_FAMILY.md',
  '.agents/skills/obtain-immediate-conclusions/SKILL.md',
  '.agents/skills/construct-counterexamples/SKILL.md',
  'inputs/c116/C115/topology_T020/review_packet002/DEFINITIONS.md',
  'inputs/c116/C115/topology_T020/review_packet002/DEPENDENCIES.md',
  'inputs/c116/C115/topology_T020/review_packet002/originals/C111_PROOF.md',
  'inputs/c116/C115/topology_T020/review_packet002/originals/C111_STATEMENT.md',
  'inputs/c116/C115/topology_T020/review_packet002/originals/C105_PROOF.md',
  'inputs/c116/C115/topology_T020/review_packet002/originals/C105_STATEMENT.md',
  'inputs/c108/C095/manuscript/appendices/infinite_inverse.tex',
  'inputs/c108/C095/manuscript/sections/central.tex',
  'inputs/c108/C095/manuscript/appendices/analytic_foundations.tex',
  'inputs/c108/C095/manuscript/sections/physical_realization.tex',
  'inputs/c108/priors/C100/p002_PROOF.md',
  'inputs/c108/priors/C100/p005_STATEMENT.md',
  'inputs/c108/priors/C101/p002_PROOF.md',
  'inputs/c108/priors/C101/p005_STATEMENT.md',
  'inputs/c116/SUPPLEMENTAL_PRIORS/C100/GLOBAL_RETURN_OR_OBSTRUCTION.md',
  'inputs/c116/SUPPLEMENTAL_PRIORS/C100/CENTERED_RANGE_ADDENDUM01.md',
  'inputs/c116/SUPPLEMENTAL_PRIORS/C100/A_GLOBAL_RETURN_OR_OBSTRUCTION.md',
  'inputs/c116/SUPPLEMENTAL_PRIORS/C101/INCIDENT_CONTROL_ENDPOINT.md',
  'inputs/c116/SUPPLEMENTAL_PRIORS/C101/REAL_CONTROLS_AND_DEPARTURE.md',
  'results/c018_topology/T021/lead/001_SOURCE_ALGEBRA_AND_ENDPOINT_TEST.md',
  'results/c018_topology/T021/lead/002_EXACT_OLD_DOMAIN_DAMPED_FAMILY.md',
  'INPUT_MANIFEST_C116.json',
  'SUPPLEMENTAL_INPUT_MANIFEST_C116_001.json'
)
$taskExpected = @{}
$taskManifest = Get-Content -Raw -LiteralPath (Join-Path $taskWorkspace 'INPUT_MANIFEST_C116.json') | ConvertFrom-Json
foreach ($entry in $taskManifest.entries) {
  if ($entry.staged_path -and $entry.sha256) {
    $taskExpected[(Normalize-Relative $entry.staged_path)] = [string]$entry.sha256
  }
}
$taskSupplement = Get-Content -Raw -LiteralPath (Join-Path $taskWorkspace 'SUPPLEMENTAL_INPUT_MANIFEST_C116_001.json') | ConvertFrom-Json
foreach ($entry in $taskSupplement.entries) {
  $taskExpected[(Normalize-Relative $entry.native_alias)] = [string]$entry.sha256
}
$taskObserved = [DateTimeOffset]::UtcNow.ToString('o')
$taskRecords = foreach ($relative in $taskSources) {
  $absolute = [IO.Path]::GetFullPath((Join-Path $taskWorkspace $relative))
  if (-not $absolute.StartsWith($taskWorkspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Source escaped workspace' }
  $item = Get-Item -LiteralPath $absolute
  $hash = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
  $key = Normalize-Relative $relative
  $expected = $taskExpected[$key]
  $match = if ($expected) { if ($hash -eq $expected.ToLowerInvariant()) { 'MATCH' } else { 'MISMATCH' } } else { 'NOT_LISTED_IN_INPUT_MANIFESTS' }
  [ordered]@{path=$key; bytes=$item.Length; sha256=$hash; manifest_sha256=$expected; binding=$match; hash_observed_utc=$taskObserved; read_scope='See READ_SCOPE.md; whole-file hashing does not imply whole-proof reading'}
}
$taskResult = [ordered]@{
  schema='c116-author-A-source-hashes-v1'; observed_utc=$taskObserved
  scope='Closeout observations of actual local source bytes; initial-read hashes were not captured. Immutable staged originals are checked against the supplied input manifests.'
  mathematical_verification=$false; records=@($taskRecords)
}
$taskEvidencePath = Join-Path $taskOutput 'SOURCE_HASHES.json'
if (Test-Path -LiteralPath $taskEvidencePath) { throw 'Refusing to overwrite existing source evidence' }
$taskResult | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $taskEvidencePath -Encoding utf8
$taskMismatches = @($taskRecords | Where-Object { $_.binding -eq 'MISMATCH' })
[ordered]@{observed_utc=$taskObserved; source_files=$taskRecords.Count; manifest_matches=@($taskRecords | Where-Object {$_.binding -eq 'MATCH'}).Count; mismatches=$taskMismatches.Count; source_evidence_path=$taskEvidencePath; mathematical_computation='NONE'} | ConvertTo-Json
if ($taskMismatches.Count -gt 0) { throw 'Source hash mismatch; inspect SOURCE_HASHES.json' }
