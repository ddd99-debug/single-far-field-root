param([string]$Source,[int]$Start=1,[int]$End=1,[switch]$Backfill)
$outDir=$PSScriptRoot
$rootDir=(Get-Location).Path
$frozenDir=Join-Path $rootDir 'results/c018_topology/T027/frozen_user_stop001'
$authDir=Join-Path $rootDir 'data/c018_topology/T027/refs/resume_bridge001'
function Record-Read([string]$relPath,[object[]]$ranges,[string]$mode){
  $p=[System.IO.Path]::GetFullPath((Join-Path $rootDir $relPath))
  if(-not ($p.StartsWith($frozenDir+[System.IO.Path]::DirectorySeparatorChar) -or $p.StartsWith($authDir+[System.IO.Path]::DirectorySeparatorChar))){throw 'Read outside approved source roots'}
  $lines=[System.IO.File]::ReadAllLines($p)
  $rec=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');path=$relPath.Replace('\','/');bytes=(Get-Item -LiteralPath $p).Length;sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower();line_count=$lines.Count;semantic_ranges=$ranges;action=$mode}
  $json=$rec|ConvertTo-Json -Depth 8 -Compress
  Add-Content -LiteralPath (Join-Path $outDir 'READ_EVENTS.jsonl') -Value $json -Encoding utf8
  Write-Output $json
}
if($Backfill){
  $specs=[ordered]@{'STATEMENT.md'=52;'DEPENDENCIES.md'=24;'FROZEN_BINDING.json'=120;'SOURCE_BINDING.json'=174;'FORWARD_SETUP.md'=20;'PRIOR_SCOPE.md'=32;'PROOF.md'=92;'C033_COMPLETE.md'=150;'GEOMETRY.md'=86}
  foreach($key in $specs.Keys){Record-Read ('results/c018_topology/T027/frozen_user_stop001/'+$key) @(@(1,$specs[$key])) 'BACKFILLED_ACTUAL_PRECEDING_FULL_CHUNK_READ'}
  foreach($name in @('USER_AUTHORIZATION.md','C122_BRIDGE_RESUME_AND_REVIEW_TASK.md','BOUNDARY.json')){
    $rel='data/c018_topology/T027/refs/resume_bridge001/'+$name
    $n=[System.IO.File]::ReadAllLines((Join-Path $rootDir $rel)).Count
    Record-Read $rel @(@(1,$n)) 'BACKFILLED_ACTUAL_PRECEDING_FULL_CHUNK_READ'
  }
}else{
  $a=[System.IO.File]::ReadAllLines((Join-Path $rootDir $Source))
  if($Start -lt 1 -or $End -gt $a.Count -or $End -lt $Start){throw 'Invalid requested range'}
  Record-Read $Source @(@($Start,$End)) 'SEMANTIC_CHUNK_DISPLAY'
  for($i=$Start-1;$i -lt $End;$i++){'{0}:{1}' -f ($i+1),$a[$i]}
}
