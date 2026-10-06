$ErrorActionPreference='Stop'
$stageRoot=(Get-Location).Path
$dst=Join-Path $stageRoot 'results/c018_topology/T025/review_packet002'
if(Test-Path -LiteralPath $dst){throw 'Packet002 already exists'}
[IO.Directory]::CreateDirectory($dst) | Out-Null
$utf=[Text.UTF8Encoding]::new($false)
$p1=Join-Path $stageRoot 'results/c018_topology/T025/review_packet001'
foreach($name in @('STATEMENT','PROOF','DEPENDENCIES_AND_DELTA')){
  Copy-Item -LiteralPath (Join-Path $p1 ($name+'.md')) -Destination (Join-Path $dst ($name+'_A.md'))
}
$bPath=Join-Path $stageRoot 'results/c018_topology/T025/authors/B/005_ACTUAL_SHELL_POSITIVE_SIGN_COUNTERTEST.md'
$b=Get-Content -LiteralPath $bPath -Raw
$start=$b.IndexOf('## Object and precise conclusion')
$end=$b.IndexOf('## Dependency/reproducibility and review boundary')
if($start -lt 0 -or $end -le $start){throw 'B proof delimiters absent'}
$body=$b.Substring($start,$end-$start)
$prefix=@'
# Complete proof B: a genuine shell-sign compatibility countertest

This object is separate from Theorem A. It constructs actual smooth radial shell eigenfields, NOT the original-plane response or a matching pair. Read DEFINITIONS_AND_INTERFACES_B.md and EXACT_SEED_B.md first. All references below to the B002 tensor mean the full definitions in the former file; all seed references mean the complete latter file. Historical source paths are provenance, not unseen premises. The complex field's freely selected tau is solely a shell-test parameter and is never a physical source amplitude.

'@
[IO.File]::WriteAllText((Join-Path $dst 'PROOF_B.md'),$prefix+$body,$utf)
$seedPath=Join-Path $stageRoot 'inputs/c108/priors/C104/p002_PROOF.md'
$seed=Get-Content -LiteralPath $seedPath -Raw
$ss=$seed.IndexOf('## 1. Exact seed and complete radial spectrum')
$se=$seed.IndexOf('## 2. Complete exterior continuity and bounded normal data')
if($ss -lt 0 -or $se -le $ss){throw 'Seed delimiters absent'}
[IO.File]::WriteAllText((Join-Path $dst 'EXACT_SEED_B.md'),'# Complete reused seed derivation (exact section extraction)'+"`n`n"+$seed.Substring($ss,$se-$ss),$utf)
$bindings=@(
 [ordered]@{source='results/c018_topology/T025/review_packet001';operation='A statement/proof/dependencies copied byte-exactly';status='mathematical object unchanged'},
 [ordered]@{source='results/c018_topology/T025/authors/B/005_ACTUAL_SHELL_POSITIVE_SIGN_COUNTERTEST.md';sha256=(Get-FileHash -LiteralPath $bPath -Algorithm SHA256).Hash.ToLowerInvariant();operation='exact mathematical body between named headings; new declaration and explicit dependencies'},
 [ordered]@{source='inputs/c108/priors/C104/p002_PROOF.md';sha256=(Get-FileHash -LiteralPath $seedPath -Algorithm SHA256).Hash.ToLowerInvariant();operation='complete section1 copied, including all-degree exclusion and reproducible polynomial recurrence; later dynamic estimates not used'}
)
[IO.File]::WriteAllText((Join-Path $dst 'SOURCE_BINDINGS.json'),($bindings|ConvertTo-Json -Depth 6),$utf)
Write-Output 'Packet002 constructed; not yet frozen until definitions and combined declaration are saved.'
