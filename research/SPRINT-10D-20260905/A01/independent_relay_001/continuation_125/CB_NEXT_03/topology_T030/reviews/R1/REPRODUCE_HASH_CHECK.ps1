$ErrorActionPreference = 'Stop'
$generationRoot = 'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation'
$packetRoot = Join-Path $generationRoot 'results/c018_topology/T030/candidate002'
$manifestPath = Join-Path $packetRoot 'FROZEN_BINDING.json'
$manifest = Get-Content -LiteralPath $manifestPath -Raw | ConvertFrom-Json
$entries = foreach ($entry in $manifest.files) {
    $packetPath = [System.IO.Path]::GetFullPath((Join-Path $packetRoot $entry.path))
    $packetPrefix = [System.IO.Path]::GetFullPath($packetRoot).TrimEnd('\','/') + [System.IO.Path]::DirectorySeparatorChar
    if (-not $packetPath.StartsWith($packetPrefix, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw 'Manifest entry is outside the frozen packet.'
    }
    $actualHash = (Get-FileHash -LiteralPath $packetPath -Algorithm SHA256).Hash.ToLowerInvariant()
    $actualLength = (Get-Item -LiteralPath $packetPath).Length
    [ordered]@{
        path = $entry.path
        expected_sha256 = $entry.sha256
        actual_sha256 = $actualHash
        sha256_match = ($actualHash -eq $entry.sha256)
        expected_bytes = $entry.bytes
        actual_bytes = $actualLength
        byte_count_match = ($actualLength -eq $entry.bytes)
    }
}
[ordered]@{
    checked_utc = [DateTime]::UtcNow.ToString('o')
    packet = 'results/c018_topology/T030/candidate002'
    manifest_sha256 = (Get-FileHash -LiteralPath $manifestPath -Algorithm SHA256).Hash.ToLowerInvariant()
    entries = @($entries)
    scope = 'Exact bytes only. This command is not semantic reading or proof verification and performs no write.'
} | ConvertTo-Json -Depth 8
