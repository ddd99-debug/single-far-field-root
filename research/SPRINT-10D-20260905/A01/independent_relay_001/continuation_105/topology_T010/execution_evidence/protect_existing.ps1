$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$stage=Join-Path $workspace 'results/c018_topology/T010'
$out=Join-Path $stage 'execution_evidence/PROTECTED_INITIAL.json'
if(Test-Path -LiteralPath $out){throw 'Initial inventory already exists'}
$files=@()
foreach($dir in @('results','memory','.agents','.codex')){
 $base=Join-Path $workspace $dir
 if(Test-Path -LiteralPath $base){$files+=Get-ChildItem -LiteralPath $base -Recurse -File -Force|Where-Object{
  $rel=$_.FullName.Substring($workspace.Length+1).Replace('\','/')
  -not $rel.StartsWith('results/c018_topology/T010/') -and -not $rel.StartsWith('memory/c018_topology/T010/')
 }}
}
foreach($name in @('AGENTS.md','FINAL_READY.json')){if(Test-Path -LiteralPath (Join-Path $workspace $name)){$files+=Get-Item -LiteralPath (Join-Path $workspace $name)}}
$entries=@($files|Sort-Object FullName -Unique|ForEach-Object{[ordered]@{path=$_.FullName.Substring($workspace.Length+1).Replace('\','/');bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}})
$result=[ordered]@{observed_utc=[DateTime]::UtcNow.ToString('o');scope='Prior result/memory and native local skill/config bytes; no external path or service access';entries=$entries}
[IO.File]::WriteAllText($out,($result|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
[ordered]@{entries=$entries.Count;inventory_sha256=(Get-FileHash -LiteralPath $out -Algorithm SHA256).Hash.ToLowerInvariant()}|ConvertTo-Json
