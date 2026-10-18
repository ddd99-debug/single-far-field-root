$ErrorActionPreference = 'Stop'
& (Join-Path $PSScriptRoot 'maintain_read_ledger_002.ps1')
$files = @(
    'A002_FULL_SOURCE_REFERENCE_TRANSPORT.md',
    'RESULT_002.md',
    'STATE_DELTA_002.json',
    'DEPENDENCY_GRAPH_002.mmd',
    'READ_LEDGER_002.json',
    'HASH_QA_002.json',
    'maintain_read_ledger_002.ps1',
    'finalize_artifacts_002.ps1'
)
$rows = foreach ($name in $files) {
    $target = Join-Path $PSScriptRoot $name
    $hash = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
    "$hash  $name"
}
$rows | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'CHECKSUMS_002.sha256') -Encoding ascii
Get-Content -LiteralPath (Join-Path $PSScriptRoot 'CHECKSUMS_002.sha256')
