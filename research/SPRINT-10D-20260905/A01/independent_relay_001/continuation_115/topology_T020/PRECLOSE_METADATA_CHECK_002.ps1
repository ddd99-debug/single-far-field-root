$ErrorActionPreference='Stop'
$base=(Get-Location).Path
$stage=Join-Path $base 'results/c018_topology/T020'
$packet=Join-Path $stage 'review_packet001'
$check=Get-Content -LiteralPath (Join-Path $packet 'CHECKSUMS.sha256')
$bad=@()
foreach($line in $check){
 if(!$line.Trim()){continue}
 $parts=$line -split '  ',2
 $fp=Join-Path $packet $parts[1]
 $actual=(Get-FileHash -LiteralPath $fp -Algorithm SHA256).Hash.ToLower()
 if($actual -ne $parts[0]){$bad+=$parts[1]}
}
$paths=@(Get-ChildItem -LiteralPath $stage -File -Recurse | Where-Object {$_.Name -ne 'FILE_INVENTORY_PRECLOSE.json'} | Sort-Object FullName)
$rows=@($paths|ForEach-Object{[pscustomobject]@{path=$_.FullName.Substring($stage.Length+1).Replace([char]92,[char]47);bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower()}})
$o=[ordered]@{checked_utc=[DateTime]::UtcNow.ToString('o');scope='preclose metadata only; reviewers still pending';packet_entries=$check.Count;packet_mismatches=$bad;files=$rows;oversize=@($rows|Where-Object {$_.bytes -gt 1000000})}
$o|ConvertTo-Json -Depth 7|Set-Content -LiteralPath (Join-Path $stage 'FILE_INVENTORY_PRECLOSE.json') -Encoding UTF8
[pscustomobject]@{files=$rows.Count;packet_mismatches=$bad.Count;oversize=$o.oversize.Count}|ConvertTo-Json

