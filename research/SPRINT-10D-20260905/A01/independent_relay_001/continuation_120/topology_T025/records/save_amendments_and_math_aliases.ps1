$ErrorActionPreference='Stop'
$stageRoot=(Get-Location).Path
$out=Join-Path $stageRoot 'results/c018_topology/T025/records'
$pairs=@(
 @('inputs/c120/CURRENT_DISPATCH/ROOT_STATIC_REVIEW003.md','ROOT_STATIC_REVIEW003.md'),
 @('inputs/c120/CURRENT_DISPATCH/ROOT_STATIC_SCOPE004.md','ROOT_STATIC_SCOPE004.md'),
 @('results/c018_topology/T025/authors/B/computation/EXPLORATORY_BESSEL_RETURN.jsonl','B_EXPLORATORY_BESSEL_RETURN.txt')
)
$rows=foreach($pair in $pairs){
 $source=Join-Path $stageRoot $pair[0];$dest=Join-Path $out $pair[1]
 if(Test-Path -LiteralPath $dest){throw 'Immutable alias exists'}
 Copy-Item -LiteralPath $source -Destination $dest
 $hash=(Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant()
 $destHash=(Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash.ToLowerInvariant()
 [ordered]@{source=$pair[0];alias='results/c018_topology/T025/records/'+$pair[1];bytes=(Get-Item -LiteralPath $source).Length;sha256=$hash;exact_match=($hash -eq $destHash);scope='Root author amendment or finite exact mathematical output; no private stream; not whole-proof verification'}
}
[IO.File]::WriteAllText((Join-Path $out 'AMENDMENT_AND_ALIAS_BINDINGS.json'),($rows|ConvertTo-Json -Depth 6),[Text.UTF8Encoding]::new($false))
Write-Output ($rows|ConvertTo-Json -Depth 6)
