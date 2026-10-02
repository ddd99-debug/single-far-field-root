# Read-only verification of this author's frozen bytes; no mathematical verdict.
$ErrorActionPreference = 'Stop'
$packetRoot = $PSScriptRoot
$checksumPath = Join-Path $packetRoot 'CHECKSUMS.sha256'
$checked = 0
foreach ($line in Get-Content -LiteralPath $checksumPath) {
    if ([string]::IsNullOrWhiteSpace($line)) { continue }
    $parts = $line -split '  ', 2
    if ($parts.Count -ne 2) { throw "Malformed checksum line" }
    $relative = $parts[1]
    $full = [IO.Path]::GetFullPath((Join-Path $packetRoot $relative))
    if (-not $full.StartsWith($packetRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Path leaves the author packet: $relative"
    }
    $actual = (Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actual -ne $parts[0]) { throw "Hash mismatch: $relative" }
    $checked++
}
[pscustomobject]@{files_checked=$checked;sha256_all_match=$true;mathematical_verification=$false} | ConvertTo-Json
