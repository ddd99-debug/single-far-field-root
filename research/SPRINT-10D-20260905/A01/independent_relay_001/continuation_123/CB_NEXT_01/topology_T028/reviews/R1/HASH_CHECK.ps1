$ErrorActionPreference = 'Stop'
$packetDir = Join-Path (Get-Location) 'results/c018_topology/T028/review_packet001'
$reviewDir = Join-Path (Get-Location) 'results/c018_topology/T028/reviews/R1'
$expected = [ordered]@{
    'STATEMENT.md' = '981174b2160e57c9a80926f1a756e671e1069792a7a09a47cb967f4a17da1749'
    'PROOF.md' = '71308fc90c6253aad65e2ec5389ddbb604f11d8a2d8eaa4b2e2a849857039592'
    'DEPENDENCIES.md' = '32f93a9a1e377537f8674881e8c46707bfe9bb7e8889c411f04fca4ab4736e4a'
    'FROZEN_BINDING.json' = '50b14d84cd58cdd75322074105de150454f0d673d23c7c0d89a4304fd481dea4'
    'CHECKSUMS.sha256' = 'f8e4a2d2dab7d66a5ad9823e49510e903c14b8ff81f232c1105c1cd173714954'
}
$manifest = Get-Content -LiteralPath (Join-Path $packetDir 'FROZEN_BINDING.json') -Raw | ConvertFrom-Json
$checksumEntries = @{}
foreach ($line in Get-Content -LiteralPath (Join-Path $packetDir 'CHECKSUMS.sha256')) {
    if ($line -match '^([0-9a-f]{64})\s+(.+?)\s*$') {
        $checksumEntries[$Matches[2]] = $Matches[1]
    }
}
$rows = foreach ($name in $expected.Keys) {
    $item = Get-Item -LiteralPath (Join-Path $packetDir $name)
    $actual = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $entry = @($manifest.files | Where-Object { $_.name -eq $name })
    $manifestMatch = $null
    if ($entry.Count -eq 1) {
        $manifestMatch = ($actual -eq $entry[0].sha256 -and $item.Length -eq $entry[0].bytes)
    }
    $checksumMatch = $null
    if ($checksumEntries.ContainsKey($name)) {
        $checksumMatch = ($actual -eq $checksumEntries[$name])
    }
    [ordered]@{
        name = $name
        bytes = $item.Length
        sha256 = $actual
        matches_initial_raw_hash = ($actual -eq $expected[$name])
        matches_frozen_entry = $manifestMatch
        matches_checksum_entry = $checksumMatch
    }
}
$bad = @($rows | Where-Object {
    -not $_.matches_initial_raw_hash -or
    ($null -ne $_.matches_frozen_entry -and -not $_.matches_frozen_entry) -or
    ($null -ne $_.matches_checksum_entry -and -not $_.matches_checksum_entry)
})
$countsMatch = (@($manifest.files).Count -eq 3 -and $checksumEntries.Count -eq 3)
$record = [ordered]@{
    object = 'T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001'
    checked_utc = [DateTime]::UtcNow.ToString('o')
    scope = 'Read-only raw-byte binding and manifest consistency; no mathematical numerical computation'
    input_files = $rows
    content_manifest_counts_match = $countsMatch
    all_checks_pass = ($bad.Count -eq 0 -and $countsMatch)
}
$record | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $reviewDir 'HASH_CHECK_OUTPUT.json') -Encoding utf8
$record | ConvertTo-Json -Depth 8
if (-not $record.all_checks_pass) { throw 'Frozen packet binding mismatch' }
