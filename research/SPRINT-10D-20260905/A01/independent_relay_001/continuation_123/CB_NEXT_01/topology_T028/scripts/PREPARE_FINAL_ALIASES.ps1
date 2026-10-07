$ErrorActionPreference='Stop'
$stage=Join-Path (Get-Location).Path 'results/c018_topology/T028'
$utf8=New-Object System.Text.UTF8Encoding($false)
$aliasDir=Join-Path $stage 'evidence/text_aliases'
New-Item -ItemType Directory -Path $aliasDir | Out-Null
$rows=@()
foreach($name in @('BINDING_VERIFICATION','BYTE_CHECK002')){
 $source=Join-Path $stage ('reviews/R2/'+$name+'.log')
 $target=Join-Path $aliasDir ('R2_'+$name+'.txt')
 if(Test-Path -LiteralPath $target){throw 'No overwrite of alias'}
 Copy-Item -LiteralPath $source -Destination $target
 $s=(Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant()
 $t=(Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
 if($s -ne $t){throw 'Alias byte mismatch'}
 $rows += [ordered]@{source=$source.Substring($stage.Length+1);alias=$target.Substring($stage.Length+1);bytes=(Get-Item -LiteralPath $source).Length;source_sha256=$s;alias_sha256=$t;scope='METADATA_BYTE_HASH_COMPARISON_ONLY_NO_MATH_NUMERICAL_CLAIM';original_retained=$true}
}
[IO.File]::WriteAllText((Join-Path $aliasDir 'SOURCE_BINDING.json'),($rows|ConvertTo-Json -Depth 8),$utf8)
$graph=Join-Path $stage 'DEPENDENCY_GRAPH.mmd'
$priorGraph=Join-Path $stage 'evidence/DEPENDENCY_GRAPH_BEFORE_CLARIFICATION.mmd'
Copy-Item -LiteralPath $graph -Destination $priorGraph
$append=@'
  MOD --> CLAR["One derivative-factor sentence clarified; original packet001 preserved"]
  CLAR --> FINAL["Final exact object: packet002"]
  FINAL -. separate changed-byte check .-> C1["R1 clarification: no new carrying gap"]
  FINAL -. separate changed-byte check .-> C2["R2 clarification: no new carrying gap"]
  C1 --> LIMIT["Informal native evidence only; no new pair/range"]
  C2 --> LIMIT
  LIMIT --> TERMINAL
'@
[IO.File]::AppendAllText($graph,($append+[char]10),$utf8)
[ordered]@{aliases=$rows;graph_prior_sha256=(Get-FileHash -LiteralPath $priorGraph -Algorithm SHA256).Hash.ToLowerInvariant();graph_update='APPENDED_FINAL_BINDING_EDGES_ONLY_PRIOR_BYTES_RETAINED'}|ConvertTo-Json -Depth 8

