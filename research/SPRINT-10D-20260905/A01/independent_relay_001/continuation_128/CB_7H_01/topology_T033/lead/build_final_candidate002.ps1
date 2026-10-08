$ErrorActionPreference='Stop'
$base='results/c018_topology/T033'
$dest=Join-Path $base 'final_candidate002'
$items=@(
 @('route_A/shape_moment_author_S3/PROOF.md','PROOF_S_MOMENT.md'),
 @('route_D/fresnel_author_S2/001_EXACT_KERNEL_AND_FRESNEL_SOURCE.md','PROOF_F_SETUP.md'),
 @('route_D/fresnel_author_S2/002_SOLVED_SOURCE_AND_POSITIVE_RADIUS_REALIZATION.md','PROOF_F_MAIN.md'),
 @('route_D/second_author/D2_001_FULL_ARRAY_COERCIVITY.md','DEP_FULL_SPHERE_SPACES_AND_FORWARD.md'),
 @('route_D/second_author/D2_004_RADIATION_AND_EXACT_PAIR_TRANSFER.md','DEP_COMPLETE_FLUX_RECIPROCITY.md')
)
$records=@()
foreach($item in $items){
 $src=Join-Path $base $item[0]; $out=Join-Path $dest $item[1]
 if(Test-Path -LiteralPath $out){throw "Refuse overwrite: $out"}
 Copy-Item -LiteralPath $src -Destination $out
 $records+=@{source=$src;packet_path=$out;bytes=(Get-Item -LiteralPath $out).Length;sha256=(Get-FileHash -LiteralPath $out -Algorithm SHA256).Hash.ToLowerInvariant();scope='full exact copied original; argument use specified in DEPENDENCIES.md'}
}
$old='inputs/c107/corpus_text/321780ac1755f114913043e10a62106574baf263.txt'
$oldout=Join-Path $dest 'DEP_C090_C091.md'
if(Test-Path -LiteralPath $oldout){throw "Refuse overwrite: $oldout"}
Copy-Item -LiteralPath $old -Destination $oldout
$records+=@{source=$old;packet_path=$oldout;bytes=(Get-Item -LiteralPath $oldout).Length;sha256=(Get-FileHash -LiteralPath $oldout -Algorithm SHA256).Hash.ToLowerInvariant();scope='C090 complete forward proof carrying for finite smooth variation; C091 complete efficiency countercheck prior, not new theorem'}
$records | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $dest 'SOURCE_COPY_BINDING.json') -Encoding utf8
$records | Select-Object packet_path,bytes,sha256 | ConvertTo-Json -Depth 4
