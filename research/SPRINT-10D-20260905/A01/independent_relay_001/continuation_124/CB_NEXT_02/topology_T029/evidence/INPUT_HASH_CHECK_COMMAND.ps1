$ErrorActionPreference='Stop'
$stage=Join-Path (Get-Location).Path 'results/c018_topology/T029'
$dep=Get-Content -LiteralPath 'data/c018_topology/T029.refs/DEPENDENCY_INPUTS.json' -Raw|ConvertFrom-Json
$rows=@()
foreach($r in $dep.sources){
 $p=Join-Path (Get-Location).Path $r.native_reference
 $hash=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()
 if($hash -ne $r.sha256 -or (Get-Item -LiteralPath $p).Length -ne $r.bytes){throw ('Frozen source mismatch '+$r.native_reference)}
 $rows += [ordered]@{path=$r.native_reference;bytes=$r.bytes;expected=$r.sha256;actual=$hash;equal=$true;semantic_read='FULL in current lead, as untruncated two-call mandatory read; truth not inferred'}
}
$task=Get-Content -LiteralPath 'data/c018_topology/T029.refs/MANIFEST.json' -Raw|ConvertFrom-Json
$th=(Get-FileHash -LiteralPath 'data/c018_topology/T029.refs/TASK.md' -Algorithm SHA256).Hash.ToLowerInvariant()
if($th -ne $task.files[0].sha256){throw 'Task hash mismatch'}
$record=[ordered]@{at_utc=[DateTime]::UtcNow.ToString('o');task_sha256=$th;task_match=$true;sources=$rows;no_git_or_goal_action=$true}
$record|ConvertTo-Json -Depth 8|Set-Content -LiteralPath (Join-Path $stage 'INPUT_HASH_CHECK_001.json') -Encoding utf8
$record|ConvertTo-Json -Depth 8
