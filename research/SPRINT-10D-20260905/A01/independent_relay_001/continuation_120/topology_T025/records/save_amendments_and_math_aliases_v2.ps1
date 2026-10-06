$ErrorActionPreference='Stop'
$stageRoot=(Get-Location).Path
$stageOut=Join-Path $stageRoot 'results/c018_topology/T025/records'
$specs=@(
 [pscustomobject]@{source='inputs/c120/CURRENT_DISPATCH/ROOT_STATIC_REVIEW003.md';alias='ROOT_STATIC_REVIEW003.md'},
 [pscustomobject]@{source='inputs/c120/CURRENT_DISPATCH/ROOT_STATIC_SCOPE004.md';alias='ROOT_STATIC_SCOPE004.md'},
 [pscustomobject]@{source='results/c018_topology/T025/authors/B/computation/EXPLORATORY_BESSEL_RETURN.jsonl';alias='B_EXPLORATORY_BESSEL_RETURN.txt'}
)
$report=Join-Path $stageOut 'AMENDMENT_AND_ALIAS_BINDINGS.json'
if(Test-Path -LiteralPath $report){throw 'Binding exists'}
$rows=foreach($spec in $specs){
 $srcPath=Join-Path $stageRoot $spec.source
 $dstPath=Join-Path $stageOut $spec.alias
 $existed=Test-Path -LiteralPath $dstPath
 if(-not $existed){Copy-Item -LiteralPath $srcPath -Destination $dstPath}
 $srcHash=(Get-FileHash -LiteralPath $srcPath -Algorithm SHA256).Hash.ToLowerInvariant()
 $dstHash=(Get-FileHash -LiteralPath $dstPath -Algorithm SHA256).Hash.ToLowerInvariant()
 if($srcHash -ne $dstHash){throw 'Existing or copied alias differs; not overwritten'}
 [pscustomobject]@{source=$spec.source;alias='results/c018_topology/T025/records/'+$spec.alias;bytes=(Get-Item -LiteralPath $srcPath).Length;sha256=$srcHash;exact_match=$true;existing_exact_alias_retained=$existed;scope='Visible root author amendment or finite mathematical output, not private stream or whole-proof certificate'}
}
[IO.File]::WriteAllText($report,($rows|ConvertTo-Json -Depth 6),[Text.UTF8Encoding]::new($false))
Write-Output ($rows|ConvertTo-Json -Depth 6)
