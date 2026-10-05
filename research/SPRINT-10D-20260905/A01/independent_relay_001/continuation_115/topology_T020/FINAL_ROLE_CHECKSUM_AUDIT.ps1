$ErrorActionPreference='Stop'
$stage=Join-Path (Get-Location).Path 'results/c018_topology/T020'
$manifests=@('authors/A/CHECKSUMS.sha256','authors/B/CHECKSUMS.sha256','authors/C/CHECKSUMS.sha256','reviews/R1/CHECKSUMS.sha256','reviews/R1/CHECKSUMS_PACKET002.sha256','reviews/R2/CHECKSUMS.sha256','reviews/R2/CHECKSUMS_PACKET002.sha256')
$rows=@(foreach($rel in $manifests){
 $manifest=Join-Path $stage $rel
 $folder=Split-Path -Parent $manifest
 foreach($line in @(Get-Content -LiteralPath $manifest)){
  if(!$line.Trim()){continue}
  $parts=$line -split '\s+',2
  $part=$parts[1].TrimStart('*')
  $file=Join-Path $folder $part
  $actual=if(Test-Path -LiteralPath $file){(Get-FileHash -LiteralPath $file -Algorithm SHA256).Hash.ToLower()}else{'MISSING'}
  [pscustomobject]@{manifest=$rel;path=$part;expected=$parts[0].ToLower();actual=$actual;match=($actual -eq $parts[0].ToLower())}
 }
})
$audit=[ordered]@{checked_utc=[DateTime]::UtcNow.ToString('o');scope='Current author manifests, frozen first-review manifests and separately frozen revision manifests; historical initial snapshots are not treated as current';manifest_count=$manifests.Count;entries=$rows.Count;mismatches=@($rows|Where-Object {!$_.match});checks=$rows}
$dest=Join-Path $stage 'ROLE_CHECKSUM_AUDIT_FINAL.json'
if(Test-Path -LiteralPath $dest){throw 'Preserve existing audit; do not overwrite.'}
$audit|ConvertTo-Json -Depth 7|Set-Content -LiteralPath $dest -Encoding UTF8
[pscustomobject]@{manifests=$manifests.Count;entries=$rows.Count;mismatches=$audit.mismatches}|ConvertTo-Json -Depth 5
if($audit.mismatches.Count){exit 2}
