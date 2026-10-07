$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outRoot = Join-Path $taskRoot 'results/c018_topology/T009/authors/B/monopole_006'
$parentRoot = Join-Path $taskRoot 'results/c018_topology/T009/authors/B'
if (-not [StringComparer]::OrdinalIgnoreCase.Equals($PSScriptRoot,$outRoot)) { throw 'Run from the authorized generation workspace.' }
$utcReadback = [DateTime]::UtcNow.ToString('o')
$priorChecks = @()
foreach ($baseRoot in @($parentRoot,$outRoot)) {
    $checkPath = Join-Path $baseRoot 'CHECKSUMS.sha256'
    $lines = @(Get-Content -LiteralPath $checkPath)
    foreach ($line in $lines) {
        $pair = $line -split '  ',2
        if ($pair.Count -ne 2) { throw 'Malformed preserved checksum record.' }
        $actual = (Get-FileHash -LiteralPath (Join-Path $baseRoot $pair[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($actual -ne $pair[0]) { throw ('Preserved artifact changed: '+$pair[1]) }
    }
    $priorChecks += [ordered]@{base=$baseRoot;entries=$lines.Count;mismatches=0;checksum_sha256=(Get-FileHash -LiteralPath $checkPath -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$sources = @(
    @('inputs/c104/C095_v003/manuscript/appendices/analytic_foundations.tex','complete radial-asymptotics statement and proof reread'),
    @('inputs/c104/continuation_102/topology_T007/authors/B/SOURCE_LAMBDA_CLOSURE_TEST.md','full reread')
)
$sourceLines = foreach ($spec in $sources) {
    $sourcePath=Join-Path $taskRoot $spec[0]
    [ordered]@{path=$spec[0];read_status=$spec[1];sha256=(Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $sourcePath).Length;readback_utc=$utcReadback} | ConvertTo-Json -Compress
}
$sourceLines | Set-Content -LiteralPath (Join-Path $outRoot 'READ_LOG_GENERAL_RATES_004.jsonl') -Encoding utf8
$nativeStart=[DateTimeOffset]::Parse('2026-10-03T11:59:24Z')
$rawOwned=@()
$owned=@()
foreach ($file in (Get-ChildItem -LiteralPath (Join-Path $taskRoot 'memory/c018_topology/T009') -Filter '*.jsonl' -File | Sort-Object Name)) {
    foreach ($line in (Get-Content -LiteralPath $file.FullName)) {
        if (-not $line) { continue }
        $entry=$line | ConvertFrom-Json
        if (-not (($entry.record.role -eq 'C104_AUTHOR_B') -or ($entry.record.state.role -eq 'C104_AUTHOR_B') -or ($entry.record.branch_id -eq 'C104_AUTHOR_B_actual_radiation'))) { continue }
        if ($line -notmatch '"timestamp_utc"\s*:\s*"([^"]+)"') { throw 'Missing native timestamp.' }
        if ([DateTimeOffset]::Parse($Matches[1]) -ge $nativeStart) { $rawOwned+=$line; $owned+=$entry }
    }
}
$rawOwned | Set-Content -LiteralPath (Join-Path $outRoot 'NATIVE_MEMORY_GENERAL_RATES_004.jsonl') -Encoding utf8
$branchCount=@($owned | Where-Object channel -eq 'branch_states').Count
$channelCounts=[ordered]@{}
foreach ($group in ($owned | Group-Object channel | Sort-Object Name)) { $channelCounts[$group.Name]=$group.Count }
Get-Content -Raw -LiteralPath (Join-Path $outRoot 'GENERAL_RATES_STATE_004.json') | ConvertFrom-Json | Out-Null
$integrity=[ordered]@{
    readback_utc=$utcReadback
    prior_checksum_sets=$priorChecks
    source_rereads=2
    new_current_author_file_exposures=0
    current_lead_message_exposure='general-rate request, pointwise fallback, explicit reconstruction/adoption of this derivation'
    native_records=$owned.Count
    native_records_by_channel=$channelCounts
    memory_append=($owned.Count-$branchCount)
    branch_update=$branchCount
    public_queries=0
    mathematical_executions=0
    model_requests=0
    reviewer_requests=0
    service_requests=0
    new_contexts=0
    descendants=0
    pending_owned_requests=0
    new_command_errors=0
    terminal_verdict='CHECKPOINT'
    verification='NOT_SUBMITTED'
    final_index='GENERAL_RATES_HANDOFF_004.md'
    derivation_sha256=(Get-FileHash -LiteralPath (Join-Path $outRoot 'GENERAL_LEGAL_RATES_004.md') -Algorithm SHA256).Hash.ToLowerInvariant()
}
$integrity | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $outRoot 'INTEGRITY_GENERAL_RATES_004.json') -Encoding utf8
$preservedEntryCount=0
foreach ($priorRecord in $priorChecks) { $preservedEntryCount += [int]$priorRecord['entries'] }
$summary=[ordered]@{preserved_checksum_sets=2;preserved_entries=$preservedEntryCount;mismatches=0;memory_append=$integrity.memory_append;branch_update=$branchCount;pending_owned_requests=0;mathematical_executions=0;derivation_sha256=$integrity.derivation_sha256}
$summaryText=$summary | ConvertTo-Json
$summaryText | Set-Content -LiteralPath (Join-Path $outRoot 'FINALIZE_GENERAL_RATES_004.stdout.txt') -Encoding utf8
$newFiles=@('GENERAL_LEGAL_RATES_004.md','FIXED_STATE_FALLBACK_005.md','GENERAL_RATES_HANDOFF_004.md','GENERAL_RATES_STATE_004.json','GENERAL_RATES_ACCOUNT_004.md','FINALIZE_GENERAL_RATES_004.ps1','READ_LOG_GENERAL_RATES_004.jsonl','NATIVE_MEMORY_GENERAL_RATES_004.jsonl','INTEGRITY_GENERAL_RATES_004.json','FINALIZE_GENERAL_RATES_004.stdout.txt','FINALIZE_GENERAL_RATES_004.run001.ps1','FINALIZE_GENERAL_RATES_004.run001.stdout.txt','OPERATIONAL_CORRECTION_004.md','CHECKSUMS.sha256')
$hashLines=foreach ($name in ($newFiles | Sort-Object)) { '{0}  {1}' -f (Get-FileHash -LiteralPath (Join-Path $outRoot $name) -Algorithm SHA256).Hash.ToLowerInvariant(),$name }
$hashLines | Set-Content -LiteralPath (Join-Path $outRoot 'CHECKSUMS_GENERAL_RATES_004.sha256') -Encoding utf8
$summaryText
