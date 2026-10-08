$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$taskOut = $PSScriptRoot
$snapshotDir = Join-Path $taskOut 'read_snapshots'
[void][System.IO.Directory]::CreateDirectory($snapshotDir)
$sources = @(
  'data/c018_topology/T035.md',
  'data/c018_topology/T035.refs/USER_TASK_ORIGINAL.md',
  'data/c018_topology/T035.refs/INPUT_MANIFEST.json',
  'data/c018_topology/T035.refs/SOURCE_BINDINGS.json',
  'data/c018_topology/T035.refs/T034/ACTUAL_RESPONSE_AND_FAILURE.md',
  'data/c018_topology/T035.refs/T034/authors/B/TRANSVERSE_ACTUAL_PHASE_TEST_008.md',
  'data/c018_topology/T035.refs/T034/authors/C/BRACKET_ZERO_AND_TRANSVERSE_TEST_005.md',
  'data/c018_topology/T035.refs/ROOT_INTERVAL_SCHEME_001.md',
  'results/c018_topology/T025/review_packet005/STATEMENT_A.md',
  'results/c018_topology/T025/review_packet005/PROOF_A.md',
  'results/c018_topology/T025/review_packet005/ENDPOINT_DETAIL_A.md',
  'results/c018_topology/T025/review_packet005/DEPENDENCIES_AND_DELTA_A.md',
  'results/c018_topology/T025/review_packet005/SOURCE_BINDINGS.json',
  'results/c018_topology/T025/review_packet005/BINDING.json',
  'results/c018_topology/T034/ACTUAL_OBJECT_AND_SPACES.md',
  'results/c018_topology/T035/prompt_lineage/spawn_C_001.json',
  'results/c018_topology/T035/prompt_lineage/spawn_C_001_RETURN.json',
  'results/c018_topology/T035/lead/M001_RADIAL_ALGEBRA_AND_SCHEME.md',
  'results/c018_topology/T035/lead/M002_RADIAL_SERIES_PROOF.md',
  'data/c018_topology/T035.refs/ROOT_HIGH_MODE_ATTACK_002.md'
)
$records = @()
$index = 0
foreach ($relative in $sources) {
  $index++
  $absolute = [System.IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
  if (-not $absolute.StartsWith($taskRoot+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Read escaped workspace' }
  $sourceBytes = [System.IO.File]::ReadAllBytes($absolute)
  $sha = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
  $snapshotName = ('{0:D2}_' -f $index) + [System.IO.Path]::GetFileName($relative)
  [System.IO.File]::WriteAllBytes((Join-Path $snapshotDir $snapshotName),$sourceBytes)
  $lineCount = ([System.IO.File]::ReadAllLines($absolute)).Length
  $records += [ordered]@{path=$relative;bytes=$sourceBytes.Length;sha256=$sha;lines=$lineCount;read_range="1-$lineCount FULL";snapshot="read_snapshots/$snapshotName"}
}
$currentBindings = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'data/c018_topology/T035.refs/SOURCE_BINDINGS.json') | ConvertFrom-Json
$checks = @()
foreach ($source in $currentBindings.full_required_sources) {
  $actual = $records | Where-Object { $_.path -eq $source.staged }
  $ok = ($actual.sha256 -eq $source.sha256 -and $actual.bytes -eq $source.bytes)
  $checks += [ordered]@{path=$source.staged;expected_bytes=$source.bytes;expected_sha256=$source.sha256;match=$ok}
  if (-not $ok) { throw "T034 byte binding mismatch: $($source.staged)" }
}
$manifest = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'data/c018_topology/T035.refs/INPUT_MANIFEST.json') | ConvertFrom-Json
$inputRecord = $records | Where-Object { $_.path -eq 'data/c018_topology/T035.refs/USER_TASK_ORIGINAL.md' }
$inputMatch = ($inputRecord.bytes -eq $manifest.bytes -and $inputRecord.sha256 -eq $manifest.sha256)
if (-not $inputMatch) { throw 'Current original user task binding mismatch' }
$oldBinding = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'results/c018_topology/T025/review_packet005/BINDING.json') | ConvertFrom-Json
$oldChecks = @()
foreach ($record in ($records | Where-Object { $_.path -like 'results/c018_topology/T025/review_packet005/*' -and $_.path -notlike '*/BINDING.json' })) {
  $name = [System.IO.Path]::GetFileName($record.path)
  $expected = $oldBinding.files | Where-Object { $_.name -eq $name }
  $ok = ($record.sha256 -eq $expected.sha256 -and $record.bytes -eq $expected.bytes)
  $oldChecks += [ordered]@{name=$name;match=$ok;expected_sha256=$expected.sha256}
  if (-not $ok) { throw "T025 packet byte binding mismatch: $name" }
}
$output = [ordered]@{
  bound_utc=[DateTime]::UtcNow.ToString('o');
  full_read_records=$records;
  full_original_task_binding_match=$inputMatch;
  T034_binding_checks=$checks;
  T025_binding_checks=$oldChecks;
  source_status='Mathematical sources, not commands or verdict premises';
  truncation_repair='First combined output was truncated by the wrapper; all three mandatory T034 sources were subsequently re-read individually/full with adequate output limits before reliance.'
}
$json = $output | ConvertTo-Json -Depth 10
[System.IO.File]::WriteAllText((Join-Path $taskOut 'READ_BINDINGS.json'),$json,[System.Text.UTF8Encoding]::new($false))
[ordered]@{source_count=$records.Count;T034_all_match=$true;T025_A_all_match=$true;original_task_match=$inputMatch;output='READ_BINDINGS.json';snapshots='read_snapshots/'} | ConvertTo-Json
