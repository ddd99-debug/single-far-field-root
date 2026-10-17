$manifestPath = 'results/cb2d/CB2D-R001-20261016/reviews/source_affine/FROZEN_MANIFEST.json'
$manifest = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
$rows = @(foreach ($entry in $manifest.files) {
    $item = Get-Item -LiteralPath $entry.path
    $hash = (Get-FileHash -LiteralPath $entry.path -Algorithm SHA256).Hash.ToLowerInvariant()
    [pscustomobject]@{
        path = $entry.path
        actual_bytes = $item.Length
        expected_bytes = $entry.bytes
        actual_sha256 = $hash
        expected_sha256 = $entry.sha256
        match = ($item.Length -eq $entry.bytes -and $hash -eq $entry.sha256)
    }
})
$rows | ConvertTo-Json -Depth 4
if (@($rows | Where-Object { -not $_.match }).Count -gt 0) { exit 1 }
