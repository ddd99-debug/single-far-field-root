param()
$ErrorActionPreference = 'Stop'
$q1Root = $PSScriptRoot
$bindingPath = Join-Path $q1Root 'READ_BINDING.json'
$binding = Get-Content -LiteralPath $bindingPath -Raw | ConvertFrom-Json
$taskWorkspacePath = [IO.Path]::GetFullPath($binding.workspace)
$workspacePrefix = $taskWorkspacePath.TrimEnd('\','/') + [IO.Path]::DirectorySeparatorChar
$byPath = @{}
foreach ($record in $binding.files) {
    $absolute = [IO.Path]::GetFullPath($record.absolute_path)
    if (-not $absolute.StartsWith($workspacePrefix, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Input outside declared workspace: $absolute"
    }
    $actual = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $record.sha256) { throw "Changed input: $absolute" }
    if ((Get-Item -LiteralPath $absolute).Length -ne $record.bytes) { throw "Changed byte count: $absolute" }
    $byPath[$absolute] = $actual
}
$packetRoot = Join-Path $taskWorkspacePath 'results/c018_topology/T033/review_candidate001'
$frozen = Get-Content -LiteralPath (Join-Path $packetRoot 'FROZEN_BINDING.json') -Raw | ConvertFrom-Json
$frozenCount = 0
foreach ($record in $frozen.files) {
    $absolute = [IO.Path]::GetFullPath($record.path)
    if (-not $byPath.ContainsKey($absolute)) { throw "Unexpected frozen-manifest path: $absolute" }
    if ($byPath[$absolute] -ne $record.sha256) { throw "Frozen hash mismatch: $absolute" }
    if ((Get-Item -LiteralPath $absolute).Length -ne $record.bytes) { throw "Frozen length mismatch: $absolute" }
    $frozenCount++
}
$packetChecksumCount = 0
foreach ($line in [IO.File]::ReadAllLines((Join-Path $packetRoot 'CHECKSUMS.sha256'))) {
    if ($line -notmatch '^([0-9a-fA-F]{64})\s+([^\\/]+)$') { throw 'Invalid packet checksum line' }
    $expected = $Matches[1].ToLowerInvariant()
    $absolute = [IO.Path]::GetFullPath((Join-Path $packetRoot $Matches[2]))
    if (-not $byPath.ContainsKey($absolute)) { throw "Unexpected packet-checksum path: $absolute" }
    if ($byPath[$absolute] -ne $expected) { throw "Packet checksum mismatch: $absolute" }
    $packetChecksumCount++
}
$allowedOutputs = @('INITIAL_REPORT.md','READ_BINDING.json','EXPOSURE.json','FINAL_STATUS.json','VERIFY_BINDINGS.ps1')
$outputCount = 0
foreach ($line in [IO.File]::ReadAllLines((Join-Path $q1Root 'CHECKSUMS.sha256'))) {
    if ($line -notmatch '^([0-9a-fA-F]{64})\s+([^\\/]+)$') { throw 'Invalid Q1 checksum line' }
    $expected = $Matches[1].ToLowerInvariant()
    $name = $Matches[2]
    if ($name -notin $allowedOutputs) { throw "Unexpected Q1 output name: $name" }
    $actual = (Get-FileHash -LiteralPath (Join-Path $q1Root $name) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $expected) { throw "Q1 output mismatch: $name" }
    $outputCount++
}
if ($binding.files.Count -ne 9 -or $frozenCount -ne 5 -or $packetChecksumCount -ne 6 -or $outputCount -ne 5) {
    throw 'Unexpected manifest entry count'
}
[pscustomobject]@{
    checked_utc = [DateTime]::UtcNow.ToString('o')
    input_files = $binding.files.Count
    frozen_entries = $frozenCount
    packet_checksum_entries = $packetChecksumCount
    q1_output_entries = $outputCount
    all_hashes_and_lengths_match = $true
    initial_report_sha256 = (Get-FileHash -LiteralPath (Join-Path $q1Root 'INITIAL_REPORT.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    mutations_performed = 0
} | ConvertTo-Json
