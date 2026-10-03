$ErrorActionPreference='Stop'
$stageRoot=Join-Path (Get-Location) 'results/c018_topology/T009'
$ev=Join-Path $stageRoot 'execution_evidence'
$manifest=Get-Content -Raw INPUT_MANIFEST_C104.json | ConvertFrom-Json
$checks=@(foreach($e in $manifest.entries){
 $item=Get-Item -LiteralPath $e.staged_path
 $h=(Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
 [pscustomobject]@{path=$e.staged_path;bytes=$item.Length;sha256=$h;matches=($h -eq $e.sha256 -and $item.Length -eq $e.bytes)}
})
$checks | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $ev 'INPUT_CHECK_INITIAL.json') -Encoding UTF8
$paths=@('AGENTS.md','FINAL_READY.json','.codex')
foreach($n in 1..8){$tag='T{0:D3}' -f $n; $paths+=('results/c018_topology/'+$tag);$paths+=('memory/c018_topology/'+$tag)}
$all=@(foreach($p in $paths){if(Test-Path -LiteralPath $p){Get-ChildItem -LiteralPath $p -File -Recurse -Force}})
$protected=@(foreach($f in ($all | Sort-Object FullName -Unique)){
 [pscustomobject]@{path=$f.FullName.Substring((Get-Location).Path.Length+1).Replace('\','/');bytes=$f.Length;sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
})
$protected | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $ev 'PROTECTED_INITIAL.json') -Encoding UTF8
[pscustomobject]@{input_count=$checks.Count;input_mismatches=@($checks|Where-Object {-not $_.matches}).Count;protected_count=$protected.Count;utc=[DateTime]::UtcNow.ToString('o');scope='hash checks only; no mathematical certificate replay'} | ConvertTo-Json
