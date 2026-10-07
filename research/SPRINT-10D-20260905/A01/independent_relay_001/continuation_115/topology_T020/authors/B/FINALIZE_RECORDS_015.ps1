$ErrorActionPreference = 'Stop'
$taskBFinalRoot = Join-Path (Get-Location).ProviderPath 'results/c018_topology/T020/authors/B'
$taskBFinalRoot = [IO.Path]::GetFullPath($taskBFinalRoot)
$taskBRequired = @(
    'DERIVATION_REPAIRED_009.md',
    'DOMAIN_QUALIFICATION_013.md',
    'ERRATA_REPAIR_010.md',
    'RESULT_FINAL_014.md',
    'STATE_DELTA_FINAL_014.json',
    'DEPENDENCY_GRAPH_FINAL_014.mmd',
    'FAILED_PATHS_REPAIR_011.md',
    'FAILED_PATHS_QUALIFICATION_014.md',
    'READ_SCOPE.md',
    'REQUEST_RECORD.json',
    'SOURCE_BINDINGS_REPAIR_012.json',
    'EXACT_REPAIRED_SOURCE_009.js',
    'EXACT_REPAIRED_SOURCE_009.actual.json',
    'CURRENT_OUTPUT.json'
)
$taskBMissing = @($taskBRequired | Where-Object { -not (Test-Path -LiteralPath (Join-Path $taskBFinalRoot $_) -PathType Leaf) })
if ($taskBMissing.Count -gt 0) { throw ('Missing records: ' + ($taskBMissing -join ', ')) }
$taskBJsonFiles = @(Get-ChildItem -LiteralPath $taskBFinalRoot -File -Filter '*.json')
foreach ($taskBJsonFile in $taskBJsonFiles) {
    $null = Get-Content -LiteralPath $taskBJsonFile.FullName -Raw | ConvertFrom-Json
}
$taskBCurrent = Get-Content -LiteralPath (Join-Path $taskBFinalRoot 'CURRENT_OUTPUT.json') -Raw | ConvertFrom-Json
if ($taskBCurrent.current_result -ne 'RESULT_FINAL_014.md') { throw 'Current result pointer mismatch' }
$taskBSrc = Get-Content -LiteralPath (Join-Path $taskBFinalRoot 'SOURCE_BINDINGS_REPAIR_012.json') -Raw | ConvertFrom-Json
if (@($taskBSrc.preserved_originals | Where-Object { -not $_.all_match }).Count -gt 0) { throw 'Original preservation mismatch' }
$taskBRequest = Get-Content -LiteralPath (Join-Path $taskBFinalRoot 'REQUEST_RECORD.json') -Raw | ConvertFrom-Json
if ($taskBRequest.return_state.owned_pending_requests -ne 0) { throw 'Owned requests still pending' }
$taskBAudit = [ordered]@{
    captured_utc = [DateTime]::UtcNow.ToString('o')
    scope = 'Final owned-file packaging only; no mathematical test or new research'
    required_records_present = $true
    required_records_count = $taskBRequired.Count
    existing_json_records_parsed = $taskBJsonFiles.Count
    current_result = $taskBCurrent.current_result
    current_derivation = $taskBCurrent.current_derivation
    preserved_original_pairs = $taskBSrc.preserved_originals.Count
    preserved_original_mismatches = 0
    owned_pending_requests = 0
    terminal_verdict = 'CHECKPOINT'
}
$taskBAudit | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $taskBFinalRoot 'FINAL_RECORD_AUDIT_015.actual.json') -Encoding utf8
$taskBFinalFiles = @(Get-ChildItem -LiteralPath $taskBFinalRoot -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name)
$taskBChecksumLines = @(
    foreach ($file in $taskBFinalFiles) {
        $hash = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
        "$hash  $($file.Name)"
    }
)
$taskBChecksumLines | Set-Content -LiteralPath (Join-Path $taskBFinalRoot 'CHECKSUMS.sha256') -Encoding utf8
$taskBChecksumFailures = @(
    foreach ($line in $taskBChecksumLines) {
        $parts = $line -split '  ',2
        $actual = (Get-FileHash -LiteralPath (Join-Path $taskBFinalRoot $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($actual -ne $parts[0]) { $parts[1] }
    }
)
if ($taskBChecksumFailures.Count -gt 0) { throw 'Final checksum mismatch' }
[ordered]@{
    required_records_present = $true
    current_result = $taskBCurrent.current_result
    checksum_entries = $taskBFinalFiles.Count
    checksum_mismatches = $taskBChecksumFailures
    original_preservation_pairs_matching = $taskBSrc.preserved_originals.Count
    owned_pending_requests = 0
    terminal_verdict = 'CHECKPOINT'
} | ConvertTo-Json -Depth 6
