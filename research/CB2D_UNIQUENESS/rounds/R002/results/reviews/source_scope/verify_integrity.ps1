$ErrorActionPreference = 'Stop'
$laneRoot = $PSScriptRoot
$workspaceRoot = (Get-Location).Path
$prefix = $workspaceRoot.TrimEnd('\','/') + [IO.Path]::DirectorySeparatorChar
$manifest = Get-Content -LiteralPath (Join-Path $laneRoot 'FROZEN_MANIFEST.json') -Raw | ConvertFrom-Json
foreach ($entry in $manifest.files) {
    $target = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $entry.frozen))
    if (-not $target.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Input escapes workspace' }
    $actualHash = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualHash -ne $entry.sha256 -or (Get-Item -LiteralPath $target).Length -ne $entry.bytes) { throw "Frozen input mismatch: $target" }
}
$freeze = Get-Content -LiteralPath (Join-Path $laneRoot 'FIRST_REPORT_FREEZE.json') -Raw | ConvertFrom-Json
$report = Join-Path $laneRoot 'FIRST_REPORT.md'
if ((Get-FileHash -LiteralPath $report -Algorithm SHA256).Hash.ToLowerInvariant() -ne $freeze.sha256) { throw 'First report changed after freeze' }
foreach ($line in (Get-Content -LiteralPath (Join-Path $laneRoot 'CHECKSUMS.sha256'))) {
    if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Invalid checksum line' }
    $expected = $Matches[1]
    $relative = $Matches[2]
    $target = [IO.Path]::GetFullPath((Join-Path $laneRoot $relative))
    $lanePrefix = $laneRoot.TrimEnd('\','/') + [IO.Path]::DirectorySeparatorChar
    if (-not $target.StartsWith($lanePrefix, [StringComparison]::OrdinalIgnoreCase)) { throw 'Checksum target escapes lane' }
    if ((Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected) { throw "Checksum mismatch: $relative" }
}
[PSCustomObject]@{
    checked_utc = [DateTime]::UtcNow.ToString('o')
    frozen_sources_match = $true
    first_report_matches_freeze = $true
    lane_checksums_match = $true
    mathematical_computation = $false
    report_sha256 = $freeze.sha256
} | ConvertTo-Json -Compress

