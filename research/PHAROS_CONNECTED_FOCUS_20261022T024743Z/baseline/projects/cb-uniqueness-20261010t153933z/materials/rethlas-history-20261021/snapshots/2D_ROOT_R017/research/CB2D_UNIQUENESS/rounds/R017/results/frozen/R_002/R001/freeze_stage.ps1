$ErrorActionPreference = 'Stop'
$stageDir = Join-Path (Get-Location).Path 'results/cb2d/CB2D-R001-20261016/R001'
$required = @('RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','PERSONAL_DERIVATION.md','FIRST_REPORT.md','FIRST_REPORT_FREEZE.json','READ_LEDGER.json','INPUT_CHECK.json','SOURCE_LOG.md','EXECUTION_LOG.json','PROMPT_R001.txt','SELF_CHECK.md','exact_algebra_check.py')
foreach ($name in $required) {
    if (-not (Test-Path -LiteralPath (Join-Path $stageDir $name))) { throw "Missing required output: $name" }
}
$state = Get-Content -LiteralPath (Join-Path $stageDir 'STATE_DELTA.json') -Raw | ConvertFrom-Json
if ($state.verdict -ne 'CHECKPOINT') { throw 'Unexpected stage verdict' }
$first = Get-Content -LiteralPath (Join-Path $stageDir 'FIRST_REPORT_FREEZE.json') -Raw | ConvertFrom-Json
$firstHash = (Get-FileHash -LiteralPath (Join-Path $stageDir 'FIRST_REPORT.md') -Algorithm SHA256).Hash.ToLowerInvariant()
if ($firstHash -ne $first.first_report.sha256) { throw 'Frozen first report changed' }
$inputCheck = Get-Content -LiteralPath (Join-Path $stageDir 'INPUT_CHECK.json') -Raw | ConvertFrom-Json
if (-not $inputCheck.all_match) { throw 'Input hash mismatch recorded' }
$jsonParseCount = 0
Get-ChildItem -LiteralPath $stageDir -File -Filter '*.json' | ForEach-Object {
    $null = Get-Content -LiteralPath $_.FullName -Raw | ConvertFrom-Json
    $jsonParseCount++
}
if (Test-Path -LiteralPath (Join-Path $stageDir 'raw_algebra_check.json')) { throw 'Unexpected algebra output: reconcile failed-execution record before freezing' }
$frozenAt = [DateTime]::UtcNow.ToString('o')
$receipt = [ordered]@{
    frozen_at_utc = $frozenAt
    activation_id = 'CB2D-R017-20261021T073820Z-74452e8e'
    stage = 'R001'
    verdict = 'CHECKPOINT'
    stage_return_is_round_completion = $false
    first_report_hash_unchanged = $true
    first_report_sha256 = $firstHash
    current_author_feedback_received = $false
    current_author_drafts_read = $false
    input_checks_match = $inputCheck.checks.Count
    parsed_existing_json_files = $jsonParseCount
    new_math_checker_success = $false
    historical_EPERM_replay = 'MISSING_NOT_RETRIED'
    original_hard_end_utc = '2026-10-21T13:38:20Z'
    independent_review_claimed = $false
    round_shutdown_or_goal_action_claimed = $false
}
$receipt | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $stageDir 'STAGE_FREEZE.json') -Encoding utf8
$payload = @()
Get-ChildItem -LiteralPath $stageDir -File | Where-Object { $_.Name -notin @('MANIFEST.json','CHECKSUMS.sha256') } | Sort-Object Name | ForEach-Object {
    $payload += [ordered]@{path=$_.Name; bytes=$_.Length; sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
}
[ordered]@{
    activation_id = 'CB2D-R017-20261021T073820Z-74452e8e'
    stage = 'R001'
    frozen_at_utc = $frozenAt
    files = $payload
    manifest_excludes = @('MANIFEST.json','CHECKSUMS.sha256')
    checksum_file_includes_manifest = $true
    mathematical_acceptance_implied = $false
} | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $stageDir 'MANIFEST.json') -Encoding utf8
$checksumLines = @()
Get-ChildItem -LiteralPath $stageDir -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name | ForEach-Object {
    $checksumLines += ((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $_.Name)
}
$checksumLines | Set-Content -LiteralPath (Join-Path $stageDir 'CHECKSUMS.sha256') -Encoding ascii
$verified = 0
Get-Content -LiteralPath (Join-Path $stageDir 'CHECKSUMS.sha256') | ForEach-Object {
    $parts = $_ -split '  ',2
    if ($parts.Count -ne 2) { throw 'Malformed checksum entry' }
    $actual = (Get-FileHash -LiteralPath (Join-Path $stageDir $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $parts[0]) { throw "Checksum mismatch: $($parts[1])" }
    $verified++
}
[ordered]@{frozen_at_utc=$frozenAt; verdict='CHECKPOINT'; payload_files=$payload.Count; checksum_entries_verified=$verified; first_report_unchanged=$true; input_hashes_match=18; no_successful_math_checker_claim=$true} | ConvertTo-Json
