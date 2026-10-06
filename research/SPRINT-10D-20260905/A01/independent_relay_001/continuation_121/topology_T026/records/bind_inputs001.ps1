$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$base=Join-Path $root 'results/c018_topology/T026'
$m=Get-Content -LiteralPath 'INPUT_MANIFEST_C121.json' -Raw|ConvertFrom-Json
$checks=@();$fail=@()
foreach($e in $m.entries){
 $p=[IO.Path]::GetFullPath((Join-Path $root $e.staged_path))
 if(-not $p.StartsWith($root+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Input alias outside workspace'}
 if(-not(Test-Path -LiteralPath $p)){$fail+=('Missing '+$e.staged_path);continue}
 $f=Get-Item -LiteralPath $p;$h=(Get-FileHash -LiteralPath $p).Hash.ToLower()
 $ok=($f.Length -eq $e.bytes -and $h -eq $e.sha256)
 if(-not $ok){$fail+=('Byte mismatch '+$e.staged_path)}
 $checks+=[ordered]@{path=$e.staged_path;bytes=$f.Length;sha256=$h;match=$ok;semantic_read='NOT_IMPLIED_BY_HASH'}
}
$enc=[Text.UTF8Encoding]::new($false)
$dest=Join-Path $base 'records/INPUT_BYTE_BINDING.json'
if(Test-Path -LiteralPath $dest){throw 'Input binding already exists'}
[IO.File]::WriteAllText($dest,([ordered]@{utc=[DateTime]::UtcNow.ToString('o');baseline=$m.baseline;manifest_sha256=(Get-FileHash -LiteralPath 'INPUT_MANIFEST_C121.json').Hash.ToLower();entries=$checks.Count;failures=$fail;checks=$checks;scope='Manifest parsed fully, byte checks only; no corpus recensus or semantic proof audit'}|ConvertTo-Json -Depth 8),$enc)
foreach($pair in @(@('data/c018_topology/T026/refs/USER_TASK.md','prompt_lineage/WEB_TASK_ORIGINAL.md'),@('data/c018_topology/T026/refs/USER_AUTHORIZATION.md','prompt_lineage/USER_AUTHORIZATION.md'),@('data/c018_topology/T026.md','prompt_lineage/LEAD_DISPATCH.md'))){
 $to=Join-Path $base $pair[1]
 if(Test-Path -LiteralPath $to){throw 'Prompt alias already exists'}
 Copy-Item -LiteralPath $pair[0] -Destination $to
}
$bindings=@()
foreach($f in (Get-ChildItem -LiteralPath (Join-Path $base 'prompt_lineage') -File)){$bindings+=[ordered]@{path=('prompt_lineage/'+$f.Name);bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $f.FullName).Hash.ToLower()}}
[IO.File]::WriteAllText((Join-Path $base 'records/INITIAL_PROMPT_BINDINGS.json'),($bindings|ConvertTo-Json -Depth 6),$enc)
[ordered]@{entries=$checks.Count;failures=$fail.Count;baseline=$m.baseline}|ConvertTo-Json
