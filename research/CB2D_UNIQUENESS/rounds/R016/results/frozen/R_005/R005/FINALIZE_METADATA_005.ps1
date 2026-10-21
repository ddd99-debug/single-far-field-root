$ErrorActionPreference = 'Stop'
# Metadata preservation only. This does not retry the blocked numerical replay.
$root = (Get-Location).Path
$expectedRoot = 'G:\CB2D-R001-20261016\research\CB2D_UNIQUENESS\rounds\R016\native\R'
if ($root -ne $expectedRoot) { throw 'Unexpected cwd' }
$out = Join-Path $root 'results/cb2d/CB2D-R001-20261016/R005'
$src = Join-Path $root 'input/inbox/R_FIFTH_INPUT/C_003'
function HashOf([string]$p) { (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant() }
function NewJson([string]$name, $data) {
  $target = Join-Path $out $name
  $json = ($data | ConvertTo-Json -Depth 60) + "`n"
  $stream = [System.IO.File]::Open($target, [System.IO.FileMode]::CreateNew, [System.IO.FileAccess]::Write)
  try {
    $bytes = [System.Text.UTF8Encoding]::new($false).GetBytes($json)
    $stream.Write($bytes, 0, $bytes.Length)
  } finally { $stream.Dispose() }
}
$manifest = Get-Content -LiteralPath (Join-Path $src 'FROZEN_MANIFEST.json') -Raw | ConvertFrom-Json
$fullBodies = @(
  'PERSONAL_CONSTRUCTION_003.md','ARITHMETIC_DERIVATION_003.md',
  'RESULT_003.md','FAILURES_AND_SCOPE_003.md','CANDIDATE_CARD_003.md',
  'source_certificate_attempt_003.js','dd_source_003.js','exact_constants_003.js',
  'finite_enclosures_003.js','analytic_budget_003.js','round_majorants_003.js',
  'full_round_budget_003.js','arithmetic_range_audit_003.js','arithmetic_angle_audit_003.js',
  'final_enclosure_003.js','exact_constants_initial_failed_003.js',
  'arithmetic_angle_audit_initial_failed_003.js'
)
$primaryRecords = @('SCWGS11_web_proof_returns_003.json','SCWGS11_web_proof_continued_003.json','SCWGS11_web_limits_003.json','SCWGS11_web_final_recheck_003.json')
$bodyLogs = @('source_residual_full_raw_003.log','exact_constants_raw_003.log','arithmetic_angle_audit_final_raw_003.log')
$entries = foreach ($e in $manifest.files) {
  $p = [System.IO.Path]::GetFullPath((Join-Path $src $e.path))
  if (-not $p.StartsWith($src + [System.IO.Path]::DirectorySeparatorChar)) { throw 'Input path escape' }
  $present = Test-Path -LiteralPath $p -PathType Leaf
  $actual = if ($present) { HashOf $p } else { $null }
  $bytes = if ($present) { (Get-Item -LiteralPath $p).Length } else { $null }
  $scope = 'HASH_ONLY_OR_INHERITED_SCOPE; no new full body read claimed'
  if ($fullBodies -contains $e.path) { $scope = 'COMPLETE_NEW_BODY_READ_AND_RECONSTRUCTED; no successful fresh numerical replay' }
  elseif ($primaryRecords -contains $e.path) { $scope = 'CARRYING_PRIMARY_PASSAGES_READ; operator, hypotheses, smooth proof and limits; no full-paper claim' }
  elseif ($bodyLogs -contains $e.path) { $scope = 'RAW_BODY_READ; AUTHOR execution, not reviewer execution' }
  elseif ($e.path -eq 'arithmetic_angle_audit_raw_003.log') { $scope = 'EMPTY_FAILED_LOG_CONFIRMED_PRESENT; not success' }
  elseif ($e.path -match '_output_003\.json$') { $scope = 'CARRYING_BOUNDS_AND_STATUS_INSPECTED; no claim every long table entry was manually read; no fresh rebuild' }
  elseif ($e.path -eq 'source_seed_N256_T7_003.json') { $scope = 'EXACT_DYADIC_OBJECT_SCHEMA_AND_CODE_INTERPRETATION; full bytes copied and hashed; no seed rerun' }
  elseif ($e.path -eq 'source_residual_N1280_T24_003.json') { $scope = 'FULL_BYTES_HASHED; structure traced through checker; no fresh complete array or equality comparison' }
  $ok = $present -and ($actual -eq $e.sha256) -and ($bytes -eq $e.bytes)
  [ordered]@{ path=$e.path; expected_sha256=$e.sha256; actual_sha256=$actual; expected_bytes=$e.bytes; actual_bytes=$bytes; present=$present; matches=$ok; read_scope=$scope }
}
if (@($entries | Where-Object { -not $_.matches }).Count) { throw 'Input mismatch' }
$additionalPaths = @(
  'data/cb2d/CB2D-R001-20261016.md','input/USER_REQUEST.md','input/PROJECT_BINDING.json','input/RUN_CLOCK.json',
  'input/inbox/R_FIFTH_INPUT/COORDINATOR_SOURCE_FLOOR_012.md',
  'input/inbox/R_FIFTH_INPUT/coordinator_source_floor_012.py',
  'input/inbox/R_FIFTH_INPUT/COORDINATOR_SOURCE_FLOOR_012.json'
)
$additional = foreach ($p in $additionalPaths) {
  [ordered]@{ path=$p; sha256=(HashOf (Join-Path $root $p)); bytes=(Get-Item -LiteralPath (Join-Path $root $p)).Length; read_scope='COMPLETE_BODY_READ; scalar mathematics reconstructed without Python execution where applicable' }
}
NewJson 'SOURCE_INVENTORY_005.json' ([ordered]@{
  at_utc=(Get-Date -AsUTC -Format o); manifest_sha256=(HashOf (Join-Path $src 'FROZEN_MANIFEST.json'));
  entries=$entries; additional_sources=$additional; all_131_present_matching=($entries.Count -eq 131);
  hash_check_is_not_body_read=$true; primary_full_text_republished=$false
})
$before = Get-Content -LiteralPath (Join-Path $out 'PRIOR_STAGE_PRESERVATION_005.json') -Raw | ConvertFrom-Json
$old = foreach ($group in $before.preservation) {
  $mfHash = HashOf (Join-Path $root $group.manifest)
  $rows = foreach ($row in $group.rows) {
    $actual = HashOf (Join-Path $root $row.path)
    [ordered]@{ path=$row.path; expected=$row.expected; actual=$actual; matches=($actual -eq $row.expected) }
  }
  [ordered]@{ manifest=$group.manifest; manifest_unchanged=($mfHash -eq $group.manifest_sha256); rows=$rows; all_match=(@($rows | Where-Object {-not $_.matches}).Count -eq 0) }
}
if (@($old | Where-Object {(-not $_.manifest_unchanged) -or (-not $_.all_match)}).Count) { throw 'Old stage changed' }
$freeze = Get-Content -LiteralPath (Join-Path $out 'FIRST_REPORT_FREEZE_005.json') -Raw | ConvertFrom-Json
$firstHash = HashOf (Join-Path $out 'FIRST_REPORT_005.md')
if ($firstHash -ne $freeze.sha256) { throw 'First report changed' }
$copied = Get-Content -LiteralPath (Join-Path $out 'REPLAY_INPUTS_AND_EXPECTED_005.json') -Raw | ConvertFrom-Json
$copyChecks = foreach ($e in $copied.copied) {
  $h = HashOf (Join-Path (Join-Path $out 'replay') $e.path)
  [ordered]@{ path=$e.path; expected=$e.sha256; actual=$h; matches=($h -eq $e.sha256) }
}
if (@($copyChecks | Where-Object {-not $_.matches}).Count) { throw 'Replay input changed' }
$replayOutputs = @(Get-ChildItem -LiteralPath (Join-Path $out 'replay') -File | Where-Object { $_.Name -match '_output_003\.json$|^source_residual_' })
if ($replayOutputs.Count) { throw 'Unexpected generated replay result' }
$result = [ordered]@{
  at_utc=(Get-Date -AsUTC -Format o); verdict='CHECKPOINT';
  old_stages=$old; old_manifest_entries=(@($old | ForEach-Object {$_.rows}).Count);
  first_report_sha256=$firstHash; first_report_unchanged=$true;
  replay_input_checks=$copyChecks; copied_inputs_unchanged=$true;
  input_entries=$entries.Count; all_input_entries_match=$true;
  raw_003_log_count=(@($entries | Where-Object {$_.path -like '*_003.log'}).Count);
  source_event_fresh_execution_completed=$false; full_array_comparison_available=$false;
  actual_failure='spawn EPERM before child evaluator started; outer exit 1';
  failure_return_sha256=(HashOf (Join-Path $out 'RESIDUAL_LAUNCH_FAILURE_005.json'));
  empty_replay_log_bytes=(Get-Item -LiteralPath (Join-Path $out 'source_certificate_attempt_003_N1280_T24_REPLAY.log')).Length;
  report_sha256=(HashOf (Join-Path $out 'TARGETED_REVIEW_005.md'));
  manifest_excludes_itself=$true; stage_complete_not_round_closed=$true;
  no_numerical_retry_in_this_metadata_script=$true
}
NewJson 'DELIVERY_CHECK_005.json' $result
$manifestPath = Join-Path $out 'CHECKSUMS.sha256'
if (Test-Path -LiteralPath $manifestPath) { throw 'Output manifest exists; will not overwrite' }
$lines = @(Get-ChildItem -LiteralPath $out -File -Recurse | Sort-Object FullName | ForEach-Object {
  $relative = [System.IO.Path]::GetRelativePath($out, $_.FullName).Replace('\','/')
  (HashOf $_.FullName) + '  ' + $relative
})
[System.IO.File]::WriteAllText($manifestPath, (($lines -join "`n") + "`n"), [System.Text.UTF8Encoding]::new($false))
[ordered]@{input_entries=$entries.Count; all_input_match=$true; old_entries=$result.old_manifest_entries; old_unchanged=$true; first_unchanged=$true; replay_completed=$false; manifest_entries=$lines.Count; report_sha256=$result.report_sha256} | ConvertTo-Json
