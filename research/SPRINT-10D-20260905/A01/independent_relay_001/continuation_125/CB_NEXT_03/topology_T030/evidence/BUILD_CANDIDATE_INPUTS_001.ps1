$ErrorActionPreference='Stop'
$dstBase='results/c018_topology/T030/candidate001'
$items=@(
@('inputs/continuation_076/phase070/dependencies/C033.md','dependencies/C033_COMPLETE.md'),
@('results/c018_topology/T002/lead/E_STATEMENT.md','priors/C097_E_STATEMENT.md'),
@('results/c018_topology/T002/lead/E_PROOF.md','priors/C097_E_PROOF.md'),
@('inputs/c107/corpus_text/2b0beb34bd05dae4481bd5791b2b28fe9f5b3cd3.txt','priors/C084_R3_STATEMENT.md'),
@('inputs/c107/corpus_text/4173df8de8edbb183eadc957faa8c5c30aef32c3.txt','priors/C084_R3_PROOF.md'),
@('inputs/c107/corpus_text/5be43f584a38bdfa6849d9447d4a3fdb64c8b926.txt','priors/C088_R2_PROOF.md'),
@('inputs/c107/corpus_text/34a1404d3718e6f549957c3d6a0c516bc88afe4a.txt','priors/C088_HIDDEN_DEFECT.md')
)
$records=@()
foreach($pair in $items){
 $src=$pair[0]; $dst=Join-Path $dstBase $pair[1]
 if(Test-Path -LiteralPath $dst){throw "Refuse overwrite: $dst"}
 $parent=Split-Path -Parent $dst
 New-Item -ItemType Directory -Path $parent -Force | Out-Null
 Copy-Item -LiteralPath $src -Destination $dst
 $srcHash=(Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLowerInvariant()
 $dstHash=(Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToLowerInvariant()
 if($srcHash -ne $dstHash){throw "Copy mismatch: $src"}
 $records+=[ordered]@{source=$src;copy=$pair[1];bytes=(Get-Item -LiteralPath $dst).Length;sha256=$dstHash;equal=$true}
}
$binding=[ordered]@{observed_utc=[DateTime]::UtcNow.ToString('o');records=$records;scope='Exact bytes, not proof truth or semantic read coverage'}
$binding | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $dstBase 'SOURCE_BINDING.json') -Encoding utf8
$binding | ConvertTo-Json -Depth 5

