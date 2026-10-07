$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outRoot = [IO.Path]::GetFullPath((Join-Path $taskRoot 'results/c018_topology/T014/authors/H-full'))
if (-not $outRoot.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside workspace output' }
$files = @(Get-ChildItem -LiteralPath $outRoot -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name)
$lines = foreach ($f in $files) { (Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$f.Name }
$lines | Set-Content -Encoding utf8 -LiteralPath (Join-Path $outRoot 'CHECKSUMS.sha256')
$bad=0
foreach ($line in (Get-Content -LiteralPath (Join-Path $outRoot 'CHECKSUMS.sha256'))) {
 $parts=$line -split '  ',2
 $actual=(Get-FileHash -LiteralPath (Join-Path $outRoot $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
 if ($actual -ne $parts[0]) { $bad++ }
}
if ($bad -ne 0) { throw 'Output hash mismatch' }
[pscustomobject]@{role='H-full'; hashed_files=$files.Count; mismatches=$bad; checksum_file='CHECKSUMS.sha256'; status='all own output file hashes matched'} | ConvertTo-Json
