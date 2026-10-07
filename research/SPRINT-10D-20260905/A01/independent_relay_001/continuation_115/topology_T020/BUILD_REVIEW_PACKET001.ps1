$ErrorActionPreference='Stop'
$base=(Get-Location).Path
$stage=Join-Path $base 'results/c018_topology/T020'
$packet=Join-Path $stage 'review_packet001'
$enc=New-Object System.Text.UTF8Encoding($false)
$nl=[string][char]10
function Read-Local([string]$rel){[System.IO.File]::ReadAllText((Join-Path $base $rel))}
function Segment([string]$text,[string]$start,[string]$end){
 $i=$text.IndexOf($start); if($i -lt 0){throw "Missing start $start"}
 $j=$text.IndexOf($end,$i+$start.Length);if($j -lt 0){throw "Missing end $end"}
 $text.Substring($i,$j-$i)
}
$a=Read-Local 'results/c018_topology/T020/authors/A/SCOPE_CORRECTION_AND_FORWARD_PAYMENT_007.md'
$b=Read-Local 'results/c018_topology/T020/authors/B/DERIVATION_REPAIRED_009.md'
$c=Read-Local 'results/c018_topology/T020/authors/C/SECANT_REPAIRED_007.md'
$jets=Read-Local 'results/c018_topology/T020/authors/A/PHYSICAL_JETS_003.md'
$endpoint=Read-Local 'results/c018_topology/T020/lead/006_ENDPOINT_NORM_INTERFACE.md'
$partA=Segment $a '## 2. The exact majorants' '## 7. What this changes'
$partA+=$nl+$a.Substring($a.IndexOf('## 8. Endpoint-estimate'))
$partB=Segment $b '## 4. Finite source' '## 10. Substituting'
$partB+=$nl+(Segment $b '## 11. Flux' '## 12. Reproducibility')
$partC=Segment $c '## 3. Real physical source' '## 5. Current walls'
$partC+=$nl+(Segment $c '## 6. Physical input' '## 7. Endpoint')
$parts=@(
 '# Complete mathematical proof of the declared bounded object',
 'All occurrences of Part I section5 estimation width are implemented at H_g=H_infty followed by restriction as its section8 states. Part I-A then proves norm holomorphy for this one actual residual curve at H_g from its uniform endpoint bound. No estimate in H_f alone is fed to an H_g-domain K.',
 '# Part I. Old common-domain predictor and complete transfer',
 $partA,
 '# Part I-A. Endpoint norm interface',
 $endpoint.Substring($endpoint.IndexOf('Let H_g=')),
 '# Part I-B. Full physical affine jets, charts and source',
 (Segment $jets '## 1. Spaces' '## First open arrow'),
 '# Part II. Linked real-source complete moving-wall return',
 $partB,
 '# Part III. Real/complex physical source costs and flux',
 $partC,
 '# Endpoint scope',
 'As real z tends to infinity beta*z tends to1/D and (1-t)*u tends to eps*U/D. The phase tends to chi_star+arg(a_path+i*t0*C). For U nonzero the entire h wave remains; U=0 is not excluded. This is a statement about the explicit source, not legality or matching of an endpoint. No new zero or current-region inverse is concluded.'
)
[IO.File]::WriteAllText((Join-Path $packet 'PROOF.md'),($parts -join ($nl+$nl))+$nl,$enc)
$defs='# Full actual definitions and OLD reduction premises'+$nl+$nl+'In Part II d=1-t0 is a scalar; d_plane is the original plane direction. Q is geometry modulus, q(z) a source-path scalar, z is not the barycenter. These names add no physical controls.'+$nl+$nl+(Segment $b '## 2. Exactly' '## 4. Finite source')
[IO.File]::WriteAllText((Join-Path $packet 'DEFINITIONS.md'),$defs,$enc)
$copies=@(
 @('inputs/c108/C105/PROOF.md','C105_PROOF.md'),
 @('inputs/c108/C105/STATEMENT.md','C105_STATEMENT.md'),
 @('inputs/c112/C111/topology_T016/packet001/PROOF.md','C111_PROOF.md'),
 @('inputs/c112/C111/topology_T016/packet001/STATEMENT.md','C111_STATEMENT.md'),
 @('inputs/c108/C095/manuscript/sections/central.tex','C095_central.tex'),
 @('inputs/c108/C095/manuscript/appendices/infinite_inverse.tex','C095_infinite_inverse.tex'),
 @('inputs/c108/C095/manuscript/appendices/analytic_foundations.tex','C095_analytic_foundations.tex'),
 @('inputs/c115/C114/topology_T019/review_packet002/DEFINITIONS.md','C114_DEFINITIONS.md'),
 @('inputs/c111/C110/topology_T015/review_packet002/math/CENTER_FRAME_MATH_REPAIR_007.md','C110_CENTER_REPAIR.md'),
 @('inputs/c113/C112/topology_T017/authors/C/OFF_ZERO_FULL_PDE_DERIVATION_002.md','C112_OFF_ZERO_PDE.md')
)
$od=Join-Path $packet 'originals'; New-Item -ItemType Directory -Path $od -Force|Out-Null
$copyRows=@()
foreach($p in $copies){
 $src=Join-Path $base $p[0];$dst=Join-Path $od $p[1]
 [IO.File]::Copy($src,$dst,$false)
 $hs=(Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLower()
 $hd=(Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToLower()
 if($hs -ne $hd){throw 'Copy hash mismatch'}
 $copyRows+=[pscustomobject]@{source=$p[0];copy=('originals/'+$p[1]);sha256=$hs;bytes=(Get-Item -LiteralPath $dst).Length}
}
$assembly=@()
foreach($p in @('authors/A/SCOPE_CORRECTION_AND_FORWARD_PAYMENT_007.md','authors/A/PHYSICAL_JETS_003.md','authors/B/DERIVATION_REPAIRED_009.md','authors/C/SECANT_REPAIRED_007.md','lead/006_ENDPOINT_NORM_INTERFACE.md')){
 $src=Join-Path $stage $p
 $assembly+=[pscustomobject]@{path=$p;sha256=(Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLower();scope='mathematical sections assembled; no result/status or peer verdict supplied'}
}
$rows=@(Get-ChildItem -LiteralPath $packet -File -Recurse|Sort-Object FullName|ForEach-Object{
 [pscustomobject]@{path=$_.FullName.Substring($packet.Length+1).Replace('\','/');bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower()}
})
$binding=[ordered]@{frozen_utc=[DateTime]::UtcNow.ToString('o');scope='same exact bounded research object; no service verdict';originals=$copyRows;assembly_sources=$assembly;files=$rows;self_hash_excluded=$true}
[IO.File]::WriteAllText((Join-Path $packet 'BINDING.json'),($binding|ConvertTo-Json -Depth 9),$enc)
$lines=@($rows|ForEach-Object{$_.sha256+'  '+$_.path})
$lines+=(Get-FileHash -LiteralPath (Join-Path $packet 'BINDING.json') -Algorithm SHA256).Hash.ToLower()+'  BINDING.json'
[IO.File]::WriteAllText((Join-Path $packet 'CHECKSUMS.sha256'),($lines -join $nl)+$nl,$enc)
[pscustomobject]@{frozen_utc=$binding.frozen_utc;files=$rows.Count;statement_sha256=(Get-FileHash -LiteralPath (Join-Path $packet 'STATEMENT.md') -Algorithm SHA256).Hash.ToLower();proof_sha256=(Get-FileHash -LiteralPath (Join-Path $packet 'PROOF.md') -Algorithm SHA256).Hash.ToLower();binding_sha256=(Get-FileHash -LiteralPath (Join-Path $packet 'BINDING.json') -Algorithm SHA256).Hash.ToLower()}|ConvertTo-Json

