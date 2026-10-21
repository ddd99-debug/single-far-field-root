$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outputDir = [System.IO.Path]::GetFullPath((Join-Path $taskRoot 'results/cb2d/CB2D-R001-20261016/P001'))
if (-not $outputDir.StartsWith($taskRoot + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Output directory outside workspace' }
$freezeTime = [DateTime]::UtcNow
$stageDue = [DateTime]::Parse('2026-10-21T09:00:00Z').ToUniversalTime()
$statePath = Join-Path $outputDir 'STATE_DELTA.json'
$state = Get-Content -Raw -LiteralPath $statePath | ConvertFrom-Json
$state | Add-Member -NotePropertyName freeze_utc -NotePropertyValue $freezeTime.ToString('o') -Force
$state | Add-Member -NotePropertyName returned_before_stage_deadline -NotePropertyValue ($freezeTime -lt $stageDue) -Force
$state | ConvertTo-Json -Depth 15 | Set-Content -LiteralPath $statePath -Encoding utf8
$payload = @(Get-ChildItem -LiteralPath $outputDir -Recurse -File | Where-Object { $_.Name -notin @('MANIFEST.json','CHECKSUMS.sha256') } | Sort-Object FullName)
$entries = foreach ($item in $payload) {
    if (-not $item.FullName.StartsWith($outputDir + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Payload escaped output directory' }
    [ordered]@{
        path = [System.IO.Path]::GetRelativePath($outputDir, $item.FullName).Replace('\','/')
        bytes = $item.Length
        sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $item.FullName).Hash.ToLowerInvariant()
    }
}
$manifest = [ordered]@{
    activation_id = 'CB2D-R017-20261021T073820Z-74452e8e'
    stage = 'P001'
    RH_MODE = 'RETHLAS_ONLY'
    verdict = 'CHECKPOINT'
    freeze_utc = $freezeTime.ToString('o')
    stage_due_utc = '2026-10-21T09:00:00Z'
    returned_before_stage_deadline = ($freezeTime -lt $stageDue)
    hard_end_utc = '2026-10-21T13:38:20Z'
    author_only = $true
    first_draft_before_current_round_exchange = $true
    mathematical_proof_verification = 'NOT_PERFORMED; no complete original blueprint'
    manifest_exclusions = @('MANIFEST.json','CHECKSUMS.sha256')
    checksum_exclusions = @('CHECKSUMS.sha256')
    files = @($entries)
}
$manifestPath = Join-Path $outputDir 'MANIFEST.json'
$manifest | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $manifestPath -Encoding utf8
$checksumFiles = @(Get-ChildItem -LiteralPath $outputDir -Recurse -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object FullName)
$lines = foreach ($item in $checksumFiles) {
    $relative = [System.IO.Path]::GetRelativePath($outputDir, $item.FullName).Replace('\','/')
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $item.FullName).Hash.ToLowerInvariant()
    "$hash  $relative"
}
$checksumPath = Join-Path $outputDir 'CHECKSUMS.sha256'
$lines | Set-Content -LiteralPath $checksumPath -Encoding utf8
$readback = Get-Content -Raw -LiteralPath $manifestPath | ConvertFrom-Json
foreach ($entry in $readback.files) {
    $path = Join-Path $outputDir $entry.path
    if ((Get-Item -LiteralPath $path).Length -ne $entry.bytes) { throw "Size mismatch: $($entry.path)" }
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.ToLowerInvariant() -ne $entry.sha256) { throw "Hash mismatch: $($entry.path)" }
}
foreach ($line in (Get-Content -LiteralPath $checksumPath)) {
    $parts = $line -split '  ', 2
    $actual = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $outputDir $parts[1])).Hash.ToLowerInvariant()
    if ($actual -ne $parts[0]) { throw "Checksum mismatch: $($parts[1])" }
}
[ordered]@{
    operation = 'Local stage freeze and byte readback only'
    freeze_utc = $freezeTime.ToString('o')
    before_0900_utc = ($freezeTime -lt $stageDue)
    payload_files = $entries.Count
    checksum_entries = $lines.Count
    manifest_readback = 'ALL_MATCH'
    checksum_readback = 'ALL_MATCH'
    manifest_sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $manifestPath).Hash.ToLowerInvariant()
    derivation_sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $outputDir 'PERSONAL_DERIVATION.md')).Hash.ToLowerInvariant()
    mathematical_acceptance = 'NONE; AUTHOR_RESEARCH'
} | ConvertTo-Json
