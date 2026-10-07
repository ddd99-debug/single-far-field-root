$ErrorActionPreference='Stop'
$stage=Join-Path (Get-Location) 'results/c018_topology/T018'
$packet=Join-Path $stage 'review_packet001'
$draft=Join-Path $stage 'pre_review_draft001'
New-Item -ItemType Directory -Path $draft -ErrorAction Stop | Out-Null
foreach($name in @('RESULT.md','RESUME.md','EVIDENCE_STATUS.md','ROLE_REGISTRY.md','DEPENDENCY_SCOPE.md','READ_SCOPE.md','ROLE_EXPOSURE.md','COMPUTATION_ACCOUNT.md','PAUSE_HANDOFF.md')) {
  Copy-Item -LiteralPath (Join-Path $stage $name) -Destination (Join-Path $draft $name) -ErrorAction Stop
}
$bindings=[System.Collections.Generic.List[object]]::new()
function Slice-Source($relative,$start,$stop) {
  $absolute=Join-Path $stage $relative
  $txt=[IO.File]::ReadAllText($absolute)
  $a=$txt.IndexOf($start,[StringComparison]::Ordinal)
  $b=$txt.IndexOf($stop,$a,[StringComparison]::Ordinal)
  if($a -lt 0 -or $b -le $a){throw "Missing exact extraction boundary: $relative"}
  $bindings.Add([pscustomobject]@{source=$relative;sha256=(Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant();start_marker=$start;exclusive_stop_marker=$stop;operation='exact contiguous mathematical extraction'})
  return $txt.Substring($a,$b-$a)
}
$part1=Slice-Source 'LEAD_ROTATED_CONORMAL_DIFFERENCE_004.md' '## 1. Object, geometry margin' '## 6. Actual result and its limitations'
$part2=Slice-Source 'authors/A/COMPLETE_CONFORMAL_TRANSPORT_007.md' '## 1. Exact transport' 'For a concrete conversion'
$part3=Slice-Source 'authors/A/SIGNED_FIVE_RESPONSE_TEST_008.md' '## 1. Repair first' '## 7. What this pays'
$qualification=@'

### Binding domain and notation qualification

The real pullback must globally map the reference annulus to the actual exterior and equal the identity near the same outer sphere. Pointwise invertible Jacobians alone do not prove this. One sufficient independent check extends the cutoff through an interior collar and proves ||D(Psi_X composed Psi_star^-1)-I||<1 globally; the contraction perturbation of identity gives injectivity and surjectivity. The cutoff constants and reference inverse bounds must then cover that extension. Use the same old cutoff and norm, or prove the replacement bounds separately.

In V10, sup|M_star|^-1/2 means sup(|M_star|^-1/2), bounded by m_star^-1/2 with m_star=inf|M_star|>0, never the reciprocal of its supremum. Precisely Delta alpha_g=Delta M_s/(2M)-M_star,s Delta M/(2 M M_star). Left and right multipliers act at orders p-1 and p respectively. Complex rotations concern the outer embedding X_1; an inner X_Q rotation needs its additional radial width. The old rotated anchor data are hypotheses at their actual proof domain, not inferred from real uniqueness or extended to all U002 by notation.

'@
$proof="# Complete proof of the declared limited claims`n`nParts I-III use the definitions and hypotheses in STATEMENT/DEFINITIONS. No author or review verdict is a premise. Equation numbers are retained to bind the exact source mathematics; references to older file numbers resolve through DEPENDENCIES.md. No favorable joint test or larger state set is claimed.`n`n# Part I — Full outgoing conormal difference`n`n"+$part1+$qualification+"`n# Part II — Complete conformal transport and its norm bound`n`n"+$part2+"`n# Part III — Constrained source response and signed joint test`n`n"+$part3
[IO.File]::WriteAllText((Join-Path $packet 'PROOF.md'),$proof,[Text.UTF8Encoding]::new($false))
$deps=Join-Path $packet 'dependencies'
New-Item -ItemType Directory -Path $deps -ErrorAction Stop | Out-Null
$sources=@(
@('inputs/c108/C095/manuscript/sections/central.tex','C095_central.tex'),
@('inputs/c108/C095/manuscript/appendices/infinite_inverse.tex','C095_infinite_inverse.tex'),
@('inputs/c108/C095/manuscript/appendices/analytic_foundations.tex','C095_analytic_foundations.tex'),
@('inputs/c108/C105/PROOF.md','C105_PROOF.md'),
@('inputs/c112/C111/topology_T016/packet001/STATEMENT.md','C111_STATEMENT.md'),
@('inputs/c112/C111/topology_T016/packet001/PROOF.md','C111_PROOF.md'),
@('inputs/c112/C111/topology_T016/packet001/dependencies/CENTER_FRAME_MATH_REPAIR_007.md','CENTER_FRAME_REPAIR_007.md')
)
foreach($s in $sources){
 Copy-Item -LiteralPath $s[0] -Destination (Join-Path $deps $s[1]) -ErrorAction Stop
 $bindings.Add([pscustomobject]@{source=$s[0];copy=('dependencies/'+$s[1]);sha256=(Get-FileHash -LiteralPath $s[0] -Algorithm SHA256).Hash.ToLowerInvariant();operation='byte-identical complete dependency copy; historical labels if encountered disclose, never premise'})
}
[IO.File]::WriteAllText((Join-Path $packet 'SOURCE_EXTRACTION_BINDINGS.json'),($bindings | ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
[pscustomobject]@{packet='review_packet001';complete_proof_sha256=(Get-FileHash -LiteralPath (Join-Path $packet 'PROOF.md') -Algorithm SHA256).Hash.ToLowerInvariant();preserved_draft_directory='pre_review_draft001';source_items=$bindings.Count;utc=[DateTime]::UtcNow.ToString('o')} | ConvertTo-Json -Depth 5
