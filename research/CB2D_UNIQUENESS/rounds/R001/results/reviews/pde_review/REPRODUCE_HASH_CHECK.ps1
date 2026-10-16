$ErrorActionPreference = 'Stop'
$packetRoot = Join-Path $PSScriptRoot 'packet'
$manifestPath = Join-Path $packetRoot 'FROZEN_MANIFEST.json'
$entries = Get-Content -Raw -LiteralPath $manifestPath | ConvertFrom-Json
$rows = @(foreach ($entry in $entries) {
    $target = Join-Path $packetRoot $entry.path
    $item = Get-Item -LiteralPath $target
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $target).Hash.ToLowerInvariant()
    [pscustomobject]@{
        path = $entry.path
        expected_sha256 = $entry.sha256
        actual_sha256 = $hash
        expected_bytes = $entry.bytes
        actual_bytes = $item.Length
        matches = ($hash -eq $entry.sha256 -and $item.Length -eq $entry.bytes)
    }
})
[pscustomobject]@{
    utc = (Get-Date).ToUniversalTime().ToString('o')
    manifest_sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $manifestPath).Hash.ToLowerInvariant()
    all_match = (@($rows | Where-Object { -not $_.matches }).Count -eq 0)
    files = $rows
} | ConvertTo-Json -Depth 6
if (@($rows | Where-Object { -not $_.matches }).Count -gt 0) { exit 1 }
