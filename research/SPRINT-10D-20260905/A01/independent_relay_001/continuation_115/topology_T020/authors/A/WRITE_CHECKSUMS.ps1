$ErrorActionPreference = 'Stop'
$ownRoot = [System.IO.Path]::GetFullPath($PSScriptRoot)
$expectedOwn = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation\results\c018_topology\T020\authors\A'
if ($ownRoot -ne $expectedOwn) { throw 'Unexpected checksum directory.' }
$outputPath = Join-Path $ownRoot 'CHECKSUMS.sha256'
if (Test-Path -LiteralPath $outputPath) { throw 'Append-only checksum output already exists.' }
$items = @(Get-ChildItem -LiteralPath $ownRoot -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name)
$lines = @($items | ForEach-Object { '{0}  {1}' -f (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant(), $_.Name })
$lines | Set-Content -LiteralPath $outputPath -Encoding utf8
$errorsFound = @()
foreach ($line in (Get-Content -LiteralPath $outputPath)) {
    $expectedHash = $line.Substring(0,64)
    $fileName = $line.Substring(66)
    $actualHash = (Get-FileHash -LiteralPath (Join-Path $ownRoot $fileName) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualHash -ne $expectedHash) { $errorsFound += $fileName }
}
[ordered]@{files_bound=$lines.Count; checksum_mismatches=$errorsFound.Count; checksum_file='CHECKSUMS.sha256'; verification='Recomputed every listed SHA256 after writing.'} | ConvertTo-Json
if ($errorsFound.Count -ne 0) { throw 'Owned checksum mismatch.' }
