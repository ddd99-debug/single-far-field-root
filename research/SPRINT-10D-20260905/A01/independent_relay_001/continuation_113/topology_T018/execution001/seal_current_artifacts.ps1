$ErrorActionPreference='Stop'
$stage=(Resolve-Path -LiteralPath 'results/c018_topology/T018').Path
$workspace=(Get-Location).Path
if(-not $stage.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Stage outside workspace'}
$roles=@('A','B','C')
foreach($r in $roles){
 $x=Get-Content -LiteralPath (Join-Path $stage "execution001/AUTHOR_${r}_CLOSE_ACTUAL.json") -Raw | ConvertFrom-Json
 if($null -eq $x.actual_return.previous_status.completed){throw "Author $r not actually completed/closed"}
}
foreach($r in @('R1','R2')){
 $x=Get-Content -LiteralPath (Join-Path $stage "execution001/REVIEW_${r}_CLOSE_ACTUAL.json") -Raw | ConvertFrom-Json
 if($null -eq $x.actual_return.previous_status.completed){throw "Reviewer $r not actually completed/closed"}
 if(-not(Test-Path -LiteralPath (Join-Path $stage "reviews/$r/FIRST_REPORT.md"))){throw "Missing first report $r"}
}
$packetChecks=[System.Collections.Generic.List[object]]::new()
foreach($packet in (Get-ChildItem -LiteralPath $stage -Directory | Where-Object Name -Match '^review_packet\d{3}$')){
 $bindingPath=Join-Path $packet.FullName 'BINDING.json'
 $binding=Get-Content -LiteralPath $bindingPath -Raw | ConvertFrom-Json
 foreach($item in $binding.files){
  $path=Join-Path $packet.FullName $item.path
  $file=Get-Item -LiteralPath $path
  $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
  if($hash -ne $item.sha256 -or $file.Length -ne $item.bytes){throw "Frozen packet mismatch $($packet.Name)/$($item.path)"}
 }
 $packetChecks.Add([pscustomobject]@{packet=$packet.Name;files_checked=$binding.files.Count;binding_sha256=(Get-FileHash -LiteralPath $bindingPath -Algorithm SHA256).Hash.ToLowerInvariant();mismatches=0})
}
$localOnly=@('authors/A/RAW_SOURCE_READ_LOG.txt','authors/B/READ_OUTPUTS.txt','authors/C/RAW_READ_OUTPUT.txt')
$localRows=@($localOnly|ForEach-Object{$f=Get-Item -LiteralPath (Join-Path $stage $_); [pscustomobject]@{path=$_;bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant();scope='LOCAL_ONLY raw source-read corpus; not mathematical certificate'}})
$inventoryPath=Join-Path $stage 'LOCAL_ONLY_INVENTORY.json'
if(Test-Path -LiteralPath $inventoryPath){throw 'Refuse to overwrite prior seal inventory'}
[IO.File]::WriteAllText($inventoryPath,($localRows|ConvertTo-Json -Depth 6),[Text.UTF8Encoding]::new($false))
$excluded=@('CHECKSUMS.sha256','FINAL_READY.json','INTEGRITY_REPORT.json','execution001/FINAL_SEAL_ACTUAL_OUTPUT.txt')
$rows=@(Get-ChildItem -LiteralPath $stage -File -Recurse | Sort-Object FullName | ForEach-Object{
 $rel=$_.FullName.Substring($stage.Length+1).Replace('\','/')
 if($excluded -notcontains $rel){[pscustomobject]@{path=$rel;bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}}
})
$checksumPath=Join-Path $stage 'CHECKSUMS.sha256'
if(Test-Path -LiteralPath $checksumPath){throw 'Refuse to overwrite prior stage checksums'}
[IO.File]::WriteAllText($checksumPath,(($rows|ForEach-Object{$_.sha256+'  '+$_.path})-join "`n")+"`n",[Text.UTF8Encoding]::new($false))
foreach($row in $rows){if((Get-FileHash -LiteralPath (Join-Path $stage $row.path) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $row.sha256){throw "Post-seal mismatch $($row.path)"}}
$large=@($rows|Where-Object{$_.bytes -gt 1000000 -and $localOnly -notcontains $_.path})
$report=[pscustomobject]@{utc=[DateTime]::UtcNow.ToString('o');scope='file/process integrity, not mathematical certification';owned_authors_returned_closed=3;owned_reviewers_returned_closed=2;owned_pending=0;service_calls=0;hidden_global_queue='UNKNOWN';packet_checks=$packetChecks;checksummed_files=$rows.Count;post_seal_mismatches=0;checksum_sha256=(Get-FileHash -LiteralPath $checksumPath -Algorithm SHA256).Hash.ToLowerInvariant();noncircular_exclusions=$excluded;local_only_corpora=$localRows;over_1000000_non_local_only=$large}
$reportPath=Join-Path $stage 'INTEGRITY_REPORT.json'
if(Test-Path -LiteralPath $reportPath){throw 'Refuse to overwrite prior integrity report'}
[IO.File]::WriteAllText($reportPath,($report|ConvertTo-Json -Depth 10),[Text.UTF8Encoding]::new($false))
$report|ConvertTo-Json -Depth 10
