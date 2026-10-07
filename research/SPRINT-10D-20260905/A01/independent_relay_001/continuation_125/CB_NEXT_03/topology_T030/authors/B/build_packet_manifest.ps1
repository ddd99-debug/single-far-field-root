$ErrorActionPreference = 'Stop'
$packetRoot = [System.IO.Path]::GetFullPath((Split-Path -Parent $PSCommandPath))
$expectedRoot = [System.IO.Path]::GetFullPath((Join-Path (Get-Location).ProviderPath 'results/c018_topology/T030/authors/B'))
if ($packetRoot -ne $expectedRoot) { throw 'Manifest script must run from the authorized generation workspace.' }
$manifestPath = Join-Path $packetRoot 'CHECKSUMS.sha256'
$receiptPath = Join-Path $packetRoot 'MANIFEST_BUILD_RECORD.json'
if ((Test-Path -LiteralPath $manifestPath) -or (Test-Path -LiteralPath $receiptPath)) {
    throw 'Append-only packet: manifest or build receipt already exists; no overwrite performed.'
}
$utf8 = [System.Text.UTF8Encoding]::new($false)
$initialFiles = @(Get-ChildItem -LiteralPath $packetRoot -Recurse -File)
$receipt = [pscustomobject]@{
    started_at_utc=[DateTime]::UtcNow.ToString('o')
    role='AUTHOR B'
    scope='Assigned author directory only; manifest excludes itself'
    planned_bound_files=$initialFiles.Count+1
    verification='Builder performs exact SHA256 readback after manifest creation; see actual tool return'
    mathematical_acceptance=$false
}
[System.IO.File]::WriteAllText($receiptPath, ($receipt | ConvertTo-Json -Depth 4) + "`n", $utf8)
$files = @(Get-ChildItem -LiteralPath $packetRoot -Recurse -File | Where-Object FullName -ne $manifestPath | Sort-Object FullName)
$lines = foreach ($f in $files) {
    $relative = [System.IO.Path]::GetRelativePath($packetRoot,$f.FullName).Replace('\','/')
    $digest = (Get-FileHash -Algorithm SHA256 -LiteralPath $f.FullName).Hash.ToLowerInvariant()
    "$digest  $relative"
}
[System.IO.File]::WriteAllText($manifestPath, ($lines -join "`n") + "`n", $utf8)
$mismatches = @()
foreach ($line in (Get-Content -LiteralPath $manifestPath)) {
    if ($line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed checksum entry.' }
    $expectedHash = $Matches[1]
    $relative = $Matches[2]
    $target = Join-Path $packetRoot $relative
    $actualHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $target).Hash.ToLowerInvariant()
    if ($actualHash -ne $expectedHash) { $mismatches += $relative }
}
[pscustomobject]@{
    finished_at_utc=[DateTime]::UtcNow.ToString('o')
    bound_files=$files.Count
    mismatches=$mismatches
    hash_readback_passed=($mismatches.Count -eq 0)
    mathematical_verifier='NOT_SUBMITTED'
    owned_pending_work=0
    self_closed=$false
} | ConvertTo-Json -Depth 4
if ($mismatches.Count -gt 0) { exit 1 }
