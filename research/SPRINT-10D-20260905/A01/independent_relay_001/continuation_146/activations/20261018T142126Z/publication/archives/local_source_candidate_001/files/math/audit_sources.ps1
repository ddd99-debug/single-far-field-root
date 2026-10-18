$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$refRoot = [IO.Path]::GetFullPath((Join-Path $taskRoot 'data/c146.refs'))
$bindings = Get-Content -LiteralPath (Join-Path $refRoot 'SOURCE_BINDINGS.json') -Raw | ConvertFrom-Json
$rows = foreach ($entry in $bindings.sources) {
    $candidate = [IO.Path]::GetFullPath((Join-Path $refRoot $entry.local_name))
    if (-not $candidate.StartsWith($refRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Source path leaves reference directory.' }
    $present = Test-Path -LiteralPath $candidate -PathType Leaf
    $actualHash = $null
    $actualBytes = $null
    if ($present) {
        $actualHash = (Get-FileHash -LiteralPath $candidate -Algorithm SHA256).Hash.ToLowerInvariant()
        $actualBytes = (Get-Item -LiteralPath $candidate).Length
    }
    [ordered]@{
        local_name = $entry.local_name
        ref = $entry.ref
        path = $entry.path
        present = $present
        expected_bytes = $entry.bytes
        actual_bytes = $actualBytes
        expected_sha256 = $entry.sha256
        actual_sha256 = $actualHash
        matched = ($present -and $actualBytes -eq $entry.bytes -and $actualHash -eq $entry.sha256)
        semantic_reading_claim = $false
    }
}
$report = [ordered]@{
    at_utc = [DateTime]::UtcNow.ToString('o')
    kind = 'LOCAL_BYTE_BINDING_CHECK_ONLY'
    checked = @($rows).Count
    all_matched = (@($rows | Where-Object { -not $_.matched }).Count -eq 0)
    records = @($rows)
}
$dest = Join-Path $taskRoot 'results/c146/SOURCE_BYTE_AUDIT.json'
$report | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $dest -Encoding UTF8
[pscustomobject]@{ checked = $report.checked; all_matched = $report.all_matched; report = 'results/c146/SOURCE_BYTE_AUDIT.json' } | ConvertTo-Json
