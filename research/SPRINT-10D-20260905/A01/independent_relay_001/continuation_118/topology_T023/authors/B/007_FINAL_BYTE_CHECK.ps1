$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$authorOutput = [IO.Path]::GetFullPath((Join-Path $taskWorkspace 'results/c018_topology/T023/authors/B'))
$expectedPrefix = $taskWorkspace.TrimEnd('\') + '\results\c018_topology\T023\authors\B'
if (-not $authorOutput.Equals($expectedPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Unexpected author output directory' }
$checksumPath = Join-Path $authorOutput 'CHECKSUMS.sha256'
$checkLogPath = Join-Path $authorOutput 'FINAL_LOCAL_CHECK_001.json'
if ((Test-Path -LiteralPath $checksumPath) -or (Test-Path -LiteralPath $checkLogPath)) { throw 'Append-only closeout already exists' }
$sourceBinding = Get-Content -LiteralPath (Join-Path $authorOutput 'SOURCE_BINDING_001.json') -Raw | ConvertFrom-Json
$stateDelta = Get-Content -LiteralPath (Join-Path $authorOutput 'STATE_DELTA.json') -Raw | ConvertFrom-Json
if ($sourceBinding.mismatches -ne 0 -or $stateDelta.verdict -ne 'CHECKPOINT') { throw 'Unexpected local report metadata' }
$auditRecord = [ordered]@{
    observed_utc=[DateTime]::UtcNow.ToString('o')
    check='JSON parsing, source-binding status and output byte hashes only; no mathematical verification'
    source_records=$sourceBinding.records_count
    manifest_exact=@($sourceBinding.records | Where-Object { $_.binding_status -eq 'MANIFEST_EXACT' }).Count
    current_hash_only=@($sourceBinding.records | Where-Object { $_.binding_status -eq 'CURRENT_LOCAL_HASH_ONLY' }).Count
    mismatches=$sourceBinding.mismatches
    verdict=$stateDelta.verdict
    pending_owned_requests=0
    self_close_or_goal_pause_performed=$false
}
[IO.File]::WriteAllText($checkLogPath, (($auditRecord | ConvertTo-Json -Depth 4) + [Environment]::NewLine), [Text.UTF8Encoding]::new($false))
$checksumLines = @(Get-ChildItem -LiteralPath $authorOutput -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name | ForEach-Object {
    $digest=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    "$digest  $($_.Name)"
})
[IO.File]::WriteAllText($checksumPath, (($checksumLines -join "`n") + "`n"), [Text.UTF8Encoding]::new($false))
foreach ($line in $checksumLines) {
    $expectedDigest=$line.Substring(0,64)
    $relativeName=$line.Substring(66)
    $actualDigest=(Get-FileHash -LiteralPath (Join-Path $authorOutput $relativeName) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualDigest -ne $expectedDigest) { throw "Final byte change: $relativeName" }
}
Write-Output ($auditRecord | ConvertTo-Json -Compress)
Write-Output "Output file digests verified: $($checksumLines.Count); CHECKSUMS.sha256 excludes itself."
