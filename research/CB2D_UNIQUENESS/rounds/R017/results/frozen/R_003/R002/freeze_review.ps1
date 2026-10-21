$ErrorActionPreference = 'Stop'
$workspaceRoot = (Get-Location).Path
$stageDir = Join-Path $workspaceRoot 'results/cb2d/CB2D-R001-20261016/R002'
$oldDir = Join-Path $workspaceRoot 'results/cb2d/CB2D-R001-20261016/R001'
$workspacePrefix = [IO.Path]::GetFullPath($workspaceRoot).TrimEnd([char[]]'\/') + [IO.Path]::DirectorySeparatorChar

function Get-Record([string]$RelativePath) {
    $resolved = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $RelativePath))
    if (-not $resolved.StartsWith($workspacePrefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside-workspace path rejected' }
    $item = Get-Item -LiteralPath $resolved
    [ordered]@{path=$RelativePath; bytes=$item.Length; sha256=(Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant(); lines=@(Get-Content -LiteralPath $resolved).Count}
}

function Save-ReviewRecord([string]$Name, $Value) {
    $destination = [IO.Path]::GetFullPath((Join-Path $stageDir $Name))
    $stagePrefix = [IO.Path]::GetFullPath($stageDir).TrimEnd([char[]]'\/') + [IO.Path]::DirectorySeparatorChar
    if (-not $destination.StartsWith($stagePrefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Outside-R002 write rejected' }
    $Value | ConvertTo-Json -Depth 20 | Set-Content -LiteralPath $destination -Encoding utf8
}

$expectedTargets = [ordered]@{
    'input/inbox/SCREEN_001/COORDINATOR_ANTIPODAL_SCREEN_001.md'='e2154d805f8a88eee7b431729291177a4fc08f65afc1c9c35e1fb706c7fd4754'
    'input/inbox/SCREEN_001/R016_SYMMETRY_RANK.md'='89b06448e0931f407b7fdfdf39dcb256f94e39b4d710bd379508ada6ad9bec81'
}
$targets = @()
$reads = @()
foreach ($item in $expectedTargets.GetEnumerator()) {
    $record = Get-Record $item.Key
    $record['sha256_at_initial_full_read'] = $item.Value
    $record['unchanged_since_initial_read'] = ($record.sha256 -eq $item.Value)
    if (-not $record.unchanged_since_initial_read) { throw 'Target changed after initial full read' }
    $targets += $record
    $reads += [ordered]@{path=$record.path; sha256=$record.sha256; bytes=$record.bytes; lines=$record.lines; read_scope='FULL_TEXT_NEWLY_READ_IN_R002'; tool_chunk_id='119672'; truncation=$false; carrying_use='Exact scoped proposal or duplicate-scope proof; no numerical replay'}
}
Save-ReviewRecord 'TARGET_HASHES.json' ([ordered]@{
    recorded_at_utc=[DateTime]::UtcNow.ToString('o')
    targets=$targets
    provenance='Observed exact local bytes at full read; no remote hash or live Git verification claimed'
    target_bytes_modified=$false
})

$priorRead = Get-Content -LiteralPath (Join-Path $oldDir 'READ_LEDGER.json') -Raw | ConvertFrom-Json
foreach ($path in @('AGENTS.md','data/cb2d/CB2D-R001-20261016.md','data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md')) {
    $record = Get-Record $path
    $prior = @($priorRead.entries | Where-Object { $_.path -eq $path })
    if ($prior.Count -ne 1 -or $prior[0].sha256 -ne $record.sha256) { throw 'Prior-context carrying source changed or unbound' }
    $reads += [ordered]@{path=$record.path; sha256=$record.sha256; bytes=$record.bytes; lines=$record.lines; read_scope='FULL_TEXT_READ_IN_PRIOR_R001_CONTEXT_HASH_UNCHANGED_IN_R002'; current_body_reread=$false; carrying_use='Original contract, exact physical statement, or radiation normalization; current steps rebuilt analytically'}
}
$reads += [ordered]@{path='results/cb2d/CB2D-R001-20261016/R001/MANIFEST.json'; read_scope='FULL_METADATA_TEXT_INSPECTED_IN_R002'; tool_chunk_id='3f65e2'; carrying_mathematical_use=$false}
$reads += [ordered]@{path='results/cb2d/CB2D-R001-20261016/R001/FIRST_REPORT.md'; read_scope='CURRENT_HASH_CHECK_ONLY_PRIOR_STAGE_CONTEXT'; carrying_mathematical_use=$false}
$reads += [ordered]@{path='results/cb2d/CB2D-R001-20261016/R001/PERSONAL_DERIVATION.md'; read_scope='CURRENT_HASH_CHECK_ONLY_PRIOR_AUTHOR_CONTEXT'; carrying_mathematical_use=$false; status='AUTHOR_GRADE_UNCHANGED_NO_SELF_ACCEPTANCE'}
Save-ReviewRecord 'READ_LEDGER.json' ([ordered]@{
    recorded_at_utc=[DateTime]::UtcNow.ToString('o')
    role='Nonauthor targeted reviewer of coordinator screen'
    entries=$reads
    first_full_target_read_clock_utc='2026-10-21 08:12:26 UTC'
    no_P_C_drafts_read=$true
    no_post_dispatch_author_feedback=$true
    no_external_paper_import=$true
    no_outside_workspace_read=$true
})

$oldVerified = 0
Get-Content -LiteralPath (Join-Path $oldDir 'CHECKSUMS.sha256') | ForEach-Object {
    $parts = $_ -split '  ',2
    if ($parts.Count -ne 2) { throw 'Malformed old checksum entry' }
    $candidate = [IO.Path]::GetFullPath((Join-Path $oldDir $parts[1]))
    $oldPrefix = [IO.Path]::GetFullPath($oldDir).TrimEnd([char[]]'\/') + [IO.Path]::DirectorySeparatorChar
    if (-not $candidate.StartsWith($oldPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Old checksum path escaped R001' }
    $actual = (Get-FileHash -LiteralPath $candidate -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $parts[0]) { throw "Old frozen file changed: $($parts[1])" }
    $oldVerified++
}
Save-ReviewRecord 'PRESERVATION_CHECK.json' ([ordered]@{
    checked_at_utc=[DateTime]::UtcNow.ToString('o')
    R001_checksum_entries_verified=$oldVerified
    R001_first_report_unchanged=$true
    R001_full_derivation_unchanged=$true
    root_target_hashes_unchanged=$true
    old_or_root_bytes_written=$false
    scope='Byte preservation, not mathematical acceptance'
})

$firstFreeze = Get-Content -LiteralPath (Join-Path $stageDir 'FIRST_REPORT_FREEZE.json') -Raw | ConvertFrom-Json
$firstHash = (Get-FileHash -LiteralPath (Join-Path $stageDir 'FIRST_REPORT.md') -Algorithm SHA256).Hash.ToLowerInvariant()
if ($firstHash -ne $firstFreeze.first_report_sha256) { throw 'R002 first report changed after its initial freeze' }
$required = @('FIRST_REPORT.md','FIRST_REPORT_FREEZE.json','TARGETED_REVIEW.md','TARGET_HASHES.json','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','READ_LEDGER.json','FAILURE_RECORD.json','PRESERVATION_CHECK.json','PROMPT_R002.txt')
foreach ($name in $required) { if (-not (Test-Path -LiteralPath (Join-Path $stageDir $name))) { throw "Missing required output: $name" } }
Get-ChildItem -LiteralPath $stageDir -File -Filter '*.json' | ForEach-Object { $null = Get-Content -LiteralPath $_.FullName -Raw | ConvertFrom-Json }
$frozenAt = [DateTime]::UtcNow.ToString('o')
Save-ReviewRecord 'STAGE_FREEZE.json' ([ordered]@{
    frozen_at_utc=$frozenAt
    activation_id='CB2D-R017-20261021T073820Z-74452e8e'
    stage='R002'
    terminal_verdict='CHECKPOINT'
    targeted_disposition='SCOPED_PASS_NO_MATHEMATICAL_REPAIR'
    no_full_N2_or_original_problem_acceptance=$true
    first_report_hash_unchanged=$true
    first_report_sha256=$firstHash
    current_author_feedback_received=$false
    P_C_drafts_read=$false
    protected_R001_entries_verified=$oldVerified
    root_targets_verified=2
    mathematical_checker_executed=$false
    historical_EPERM_replayed=$false
    original_hard_end_utc='2026-10-21T13:38:20Z'
    stage_due_utc='2026-10-21T08:35:00Z'
    stage_return_is_round_completion=$false
})
$payload = @()
Get-ChildItem -LiteralPath $stageDir -File | Where-Object { $_.Name -notin @('MANIFEST.json','CHECKSUMS.sha256') } | Sort-Object Name | ForEach-Object {
    $payload += [ordered]@{path=$_.Name; bytes=$_.Length; sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
}
Save-ReviewRecord 'MANIFEST.json' ([ordered]@{
    activation_id='CB2D-R017-20261021T073820Z-74452e8e'
    stage='R002'
    frozen_at_utc=$frozenAt
    files=$payload
    manifest_excludes=@('MANIFEST.json','CHECKSUMS.sha256')
    checksum_file_includes_manifest=$true
    checksum_success_is_not_mathematical_acceptance=$true
})
$lines = @()
Get-ChildItem -LiteralPath $stageDir -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name | ForEach-Object {
    $lines += ((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $_.Name)
}
$lines | Set-Content -LiteralPath (Join-Path $stageDir 'CHECKSUMS.sha256') -Encoding ascii
$verified = 0
Get-Content -LiteralPath (Join-Path $stageDir 'CHECKSUMS.sha256') | ForEach-Object {
    $parts = $_ -split '  ',2
    $actual = (Get-FileHash -LiteralPath (Join-Path $stageDir $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $parts[0]) { throw 'New-stage checksum mismatch' }
    $verified++
}
[ordered]@{frozen_at_utc=$frozenAt; terminal_verdict='CHECKPOINT'; targeted_disposition='SCOPED_PASS_NO_MATHEMATICAL_REPAIR'; targets_unchanged=2; R001_entries_unchanged=$oldVerified; R002_checksums_verified=$verified; first_report_unchanged=$true; full_N2_or_original_acceptance=$false} | ConvertTo-Json
