$ErrorActionPreference='Stop'
$workspaceRoot=(Get-Location).Path
$authorRoot=$PSScriptRoot
$encoding=New-Object System.Text.UTF8Encoding($false)
$sources=@('data/c018_topology/T011.md','data/c018_topology/T011.refs/USER_TASK.md','BOUNDARY_C106.json','INPUT_MANIFEST_C106.json','inputs/c106/C095_v003/manuscript/sections/central.tex','inputs/c106/C095_v003/manuscript/sections/physical_realization.tex','inputs/c106/C095_v003/manuscript/appendices/torus_operator.tex','inputs/c106/C095_v003/manuscript/appendices/compact_return.tex','inputs/c106/C095_v003/manuscript/appendices/editorial_scope.tex','inputs/c106/continuation_096/PROOF.md','inputs/c106/C033/EXPOSED_COMPONENT_COMPLETE.md','inputs/c106/C033/HISTORICAL_CONTRIBUTION_CORRECTION.md','inputs/c106/continuation_103/STATEMENT.md','data/c018_topology/T011.refs/ROOT_RESEARCH_NOTE_001.md','results/c018_topology/T011/lead/SCREEN_LIMIT_HOSTILE_CHECK_001.md','results/c018_topology/T011/lead/ANNULAR_WEB_TRACE_TEST_001.md','results/c018_topology/T011/lead/FULL_SPHERE_MULTIPLIER_PROOF_001.md','.agents/skills/obtain-immediate-conclusions/SKILL.md','.agents/skills/search-math-results/SKILL.md','.agents/skills/construct-counterexamples/SKILL.md','.agents/skills/direct-proving/SKILL.md','.agents/skills/propose-subgoal-decomposition-plans/SKILL.md')
$manifest=Get-Content -Raw (Join-Path $workspaceRoot 'INPUT_MANIFEST_C106.json') | ConvertFrom-Json
$rows=@()
foreach($relative in $sources){
  $target=Join-Path $workspaceRoot $relative
  $digest=(Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLower()
  $entry=@($manifest.entries | Where-Object staged_path -eq $relative)
  $expected=$null
  if($entry.Count -eq 1){$expected=$entry[0].sha256}
  $rows+=@{path=$relative;bytes=(Get-Item -LiteralPath $target).Length;sha256=$digest;frozen_manifest_expected=$expected;equals_expected=($(if($null -eq $expected){$null}else{$expected -eq $digest}))}
}
$publicRows=@()
foreach($item in Get-ChildItem -LiteralPath (Join-Path $authorRoot 'downloads') -File){$publicRows+=@{path=('downloads/'+$item.Name);bytes=$item.Length;sha256=(Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLower();local_only=$true}}
$inputBinding=[ordered]@{timestamp_utc=[DateTime]::UtcNow.ToString('o');source_binding_basis='Closeout live hashes; source reading and dependency roles are in SOURCE_AND_EXPOSURE.md';sources=$rows;public_sources=$publicRows}
[System.IO.File]::WriteAllText((Join-Path $authorRoot 'SOURCE_BINDING.json'),($inputBinding | ConvertTo-Json -Depth 10),$encoding)
$candidate=[ordered]@{timestamp_utc=[DateTime]::UtcNow.ToString('o');role='AUTHOR_A';status='AUTHOR_RESEARCH_PENDING_INDEPENDENT_REVIEW';verification='NOT_SUBMITTED';object='A106-W aligned Gaussian-web fixed-family exclusion';files=@();acceptance_inherited=$false}
foreach($name in @('STATEMENT.md','PROOF.md','DEPENDENCY_SCOPE.md','FOLLOW_THROUGH.md','SOURCE_AND_EXPOSURE.md','SOURCE_BINDING.json')){$path=Join-Path $authorRoot $name;$candidate.files+=@{path=$name;bytes=(Get-Item -LiteralPath $path).Length;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()}}
[System.IO.File]::WriteAllText((Join-Path $authorRoot 'CANDIDATE_BINDING.json'),($candidate | ConvertTo-Json -Depth 10),$encoding)
$checksumLines=@()
foreach($item in Get-ChildItem -LiteralPath $authorRoot -File -Recurse | Sort-Object FullName){if($item.Name -eq 'CHECKSUMS.sha256'){continue};$relative=$item.FullName.Substring($authorRoot.Length+1).Replace('\','/');$checksumLines+=((Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLower()+'  '+$relative)}
[System.IO.File]::WriteAllText((Join-Path $authorRoot 'CHECKSUMS.sha256'),(($checksumLines -join "`n")+"`n"),$encoding)
@{source_files=$rows.Count;frozen_mismatches=@($rows | Where-Object equals_expected -eq $false).Count;public_corpus_files=$publicRows.Count;candidate=$candidate;checksummed_files=$checksumLines.Count} | ConvertTo-Json -Depth 10
