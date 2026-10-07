$ErrorActionPreference='Stop'
$work=(Get-Location).Path
$out=Join-Path $work 'results/c018_topology/T030'
$deps=Get-Content -LiteralPath 'data/c018_topology/T030.refs/DEPENDENCY_INPUTS.json' -Raw|ConvertFrom-Json
$rows=@()
foreach($s in $deps.sources){
 $p=Join-Path $work $s.native_reference
 $hash=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()
 $bytes=(Get-Item -LiteralPath $p).Length
 if($hash-ne$s.sha256-or$bytes-ne$s.bytes){throw "Input mismatch $($s.native_reference)"}
 $rows+=[ordered]@{path=$s.native_reference;sha256=$hash;bytes=$bytes;equal=$true;semantic_read='FULL; source05 truncated aggregate repaired by full standalone read';truth_from_hash=$false}
}
$task=Join-Path $work 'data/c018_topology/T030.refs/TASK.md'
$th=(Get-FileHash -LiteralPath $task -Algorithm SHA256).Hash.ToLowerInvariant()
if($th-ne'655c3de23a4aa695d06c931c62bec48baf0803084e8e86e059626295105e1ac6'){throw 'Task mismatch'}
$record=[ordered]@{at_utc=[DateTime]::UtcNow.ToString('o');task_sha256=$th;task_bytes=(Get-Item -LiteralPath $task).Length;sources=$rows;no_Git_or_Goal_action=$true}
$dest=Join-Path $out 'INPUT_HASH_CHECK_001.json'
if(Test-Path -LiteralPath $dest){throw 'Refusing overwrite'}
[IO.File]::WriteAllText($dest,($record|ConvertTo-Json -Depth 6),[Text.UTF8Encoding]::new($false))
[ordered]@{task_equal=$true;sources_equal=$rows.Count;output='results/c018_topology/T030/INPUT_HASH_CHECK_001.json'}|ConvertTo-Json
