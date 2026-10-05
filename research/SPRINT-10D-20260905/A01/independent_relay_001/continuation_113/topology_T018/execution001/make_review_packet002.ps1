$ErrorActionPreference='Stop'
$stage=(Resolve-Path -LiteralPath 'results/c018_topology/T018').Path
$old=Join-Path $stage 'review_packet001'
$new=Join-Path $stage 'review_packet002'
if(Test-Path -LiteralPath $new){throw 'Refuse to overwrite packet002'}
New-Item -ItemType Directory -Path $new | Out-Null
Get-ChildItem -LiteralPath $old | Where-Object Name -ne 'BINDING.json' | ForEach-Object {Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $new $_.Name) -Recurse -ErrorAction Stop}
$path=Join-Path $new 'PROOF.md'
$txt=[IO.File]::ReadAllText($path)
$start='This follows by clearing 1+lambda rP in (77).'
$stop='Use EXACTLY D_B,D_A from file007(58)--(61)'
$a=$txt.IndexOf($start,[StringComparison]::Ordinal);$b=$txt.IndexOf($stop,$a,[StringComparison]::Ordinal)
if($a -lt 0 -or $b -le $a){throw 'Exact defect paragraph not found'}
$oldBlock=$txt.Substring($a,$b-$a)
$newBlock="This follows by clearing 1+lambda rP in (77). W_P and V_P are`nactual signed ALL-MODE operators. No assertion that V_P is nonzero`nis made. The identities and sufficient tests remain valid if it`nvanishes. Its nonvanishing for this fixed geometry and actual plane`nresponse has not been established here.`n`n"
$txt=$txt.Substring(0,$a)+$newBlock+$txt.Substring($b)
$marker='This pays a source-column comparison across this t slice rather'
$i=$txt.IndexOf($marker,[StringComparison]::Ordinal)
if($i -lt 0){throw 'Exact source-norm qualification location not found'}
$normNote="The bound two concerns only D_t^-1. For the original unscaled`noperator, J_t^-1=D_t^-1 Jhat_t^-1 R_t; the original residual norm`ntherefore also pays R_t. Outer-wall recovery uses (88) with its`nown actual reciprocal/transport costs. No bound two for the whole`nphysical inverse or nonlinear step is claimed.`n`n"
$txt=$txt.Insert($i,$normNote)
[IO.File]::WriteAllText($path,$txt,[Text.UTF8Encoding]::new($false))
$diff=[pscustomobject]@{parent_packet='review_packet001';parent_proof_sha256='52e8a653ea3ed17a7914f43e058c403746de5cf06087f5e690b94bcf017213d6';new_proof_sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant();changes=@([pscustomobject]@{kind='remove unsupported ancillary nonvanishing assertion';old=$oldBlock;new=$newBlock},[pscustomobject]@{kind='explicit norm-scope qualification';insert_before=$marker;inserted=$normNote});statement_bytes_changed=$false;dependencies_bytes_changed=$false;no_new_hypothesis_or_state=$true}
[IO.File]::WriteAllText((Join-Path $new 'REPAIR_TEXT_DIFF.json'),($diff|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$diff|ConvertTo-Json -Depth 8
