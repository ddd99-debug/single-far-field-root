$ErrorActionPreference='Stop'
$base=(Get-Location).Path
$stage=Join-Path $base 'results/c018_topology/T020'
$old=Join-Path $stage 'review_packet001'
$new=Join-Path $stage 'review_packet002'
$enc=New-Object System.Text.UTF8Encoding($false)
$nl=[string][char]10
if(Test-Path -LiteralPath $new){throw 'Packet002 already exists'}
New-Item -ItemType Directory -Path $new|Out-Null
Get-ChildItem -LiteralPath $old -File -Recurse|ForEach-Object{
 $rel=$_.FullName.Substring($old.Length+1)
 if($rel -in @('BINDING.json','CHECKSUMS.sha256')){return}
 $dst=Join-Path $new $rel
 New-Item -ItemType Directory -Path (Split-Path -Parent $dst) -Force|Out-Null
 [IO.File]::Copy($_.FullName,$dst,$false)
}
$proof=[IO.File]::ReadAllText((Join-Path $new 'PROOF.md'))
$start=$proof.IndexOf('The C114 input identification at this actual t uses beta_true=R1:')
$end=$proof.IndexOf('Write Fphys=', $start)
if($start -lt 0 -or $end -lt 0){throw 'Exact collateral block absent'}
$removed=$proof.Substring($start,$end-$start)
$replacement=@'
The raw residual in this packet retains its displayed fixed denominator and
the actual beta=1/(eps+q). All derivatives must be computed from that complete
incident and the changing actual fields. No separate finite input-identification
or unspecified M1 correction theorem is asserted here. The finite chart
reconstruction keeps R_x r_chart as stated and derived in Part II section11;
the source and flux identities below do not pay its nonlinear size.

'@
$proof=$proof.Substring(0,$start)+$replacement+$proof.Substring($end)
$oldChart='C114 packet002 proof(9) corrects the initial C4.13 omission.'
$newChart='Indeed Taylor expansion at fixed external t gives R(x+Delta)-R(x)-R_x Delta_lin = R_x r_chart + integral_0^1 (1-theta) R_xx(x+theta Delta)[Delta,Delta] dtheta, for Delta=Delta_lin+r_chart, on its actual C2 domain.'
if(!$proof.Contains($oldChart)){throw 'Chart sentence absent'}
$proof=$proof.Replace($oldChart,$newChart)
$oldFlux='In R3 both the physical trace and'
$newFlux='In the exact identity Rsec=beta M_xi(J0+zJ1), both the physical trace and'
if(!$proof.Contains($oldFlux)){throw 'Flux reference absent'}
$proof=$proof.Replace($oldFlux,$newFlux)
$gate=@'
Domain restriction for ALL formulas in this section: the guarded Green
construction below estimates Z,L and Fsec in W=A_H^(1/4) with H<H_e<h<H_g.
Its paired enclosures use the fixed old K only IF that map has separately
paid domain W and a bounded W-to-real-core norm. No H_g-only K may receive
this lower-width estimate. Part I-A upgrades the AFFINE residual on its
own fully bounded complex disk; it is not a proved upgrade for these
secant numerator maps. This section asserts no instantiated endpoint-width
secant enclosure without additional actual norm evidence.
'@
$marker='## 9. Full Green tail and a signed finite-return enclosure'
if(!$proof.Contains($marker)){throw 'Section9 marker absent'}
$proof=$proof.Replace($marker,$marker+$nl+$nl+$gate)
[IO.File]::WriteAllText((Join-Path $new 'PROOF.md'),$proof,$enc)
$statement=[IO.File]::ReadAllText((Join-Path $new 'STATEMENT.md'))
$statement+=$nl+$nl+'Exact scope clarification for item5: Part II section9 is only a lower-width conditional secant enclosure. It is not instantiated for a fixed K known only at H_g. No correctness assertion about an unprovided File004/M1 finite correction is part of this declared object.'+$nl
[IO.File]::WriteAllText((Join-Path $new 'STATEMENT.md'),$statement,$enc)
$deps=[IO.File]::ReadAllText((Join-Path $new 'DEPENDENCIES.md'))
$deps+=$nl+$nl+'Packet002 change boundary: collateral assertions about an unprovided File004/M1 finite correction and a historical C114 equation are removed. The chart term is justified directly by the displayed Taylor identity. The lower-width secant/K domain prerequisite is explicit. No new inverse, norm upgrade for Z/L, state or endpoint is added. All original-copy bytes and DEFINITIONS are unchanged.'+$nl
[IO.File]::WriteAllText((Join-Path $new 'DEPENDENCIES.md'),$deps,$enc)
$diff=@(
 '# Exact packet001 to packet002 changes',
 'Packet001 remains immutable. This is a separately bound proof/scope revision, not inherited acceptance.',
 '## 1 Removed collateral paragraph, exact old text',
 $removed,
 '## Replacement, exact new text',
 $replacement,
 '## 2 Historical chart sentence',
 'OLD: '+$oldChart,
 'NEW: '+$newChart,
 '## 3 Orphan flux label',
 'OLD: '+$oldFlux,
 'NEW: '+$newFlux,
 '## 4 Added explicit lower-width K-domain gate',
 $gate,
 '## 5 Statement/dependency changes',
 'Only the two appended scope paragraphs shown in the new files were added. DEFINITIONS and all ten originals are byte-identical. No displayed beta, moving-wall return, physical source bound, forward-budget or endpoint-norm formula was changed.',
 '## Mathematical effect',
 'No assertion is made about whether the omitted M1 identity is true or false. It was not supplied in packet001. Packet002 withdraws that collateral assertion because it is not needed for the declared finite forward/return calculation. The secant same-domain gate remains an explicit condition, not an achieved endpoint-width bound. No new carrying repair has been borrowed from a reviewer.'
)
[IO.File]::WriteAllText((Join-Path $new 'DIFF_AND_SCOPE.md'),($diff -join ($nl+$nl))+$nl,$enc)
$oldBinding=Get-Content -LiteralPath (Join-Path $old 'BINDING.json') -Raw|ConvertFrom-Json
$rows=@(Get-ChildItem -LiteralPath $new -Recurse -File|Sort-Object FullName|ForEach-Object{
 [pscustomobject]@{path=$_.FullName.Substring($new.Length+1).Replace([char]92,[char]47);bytes=$_.Length;sha256=(Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower()}
})
$binding=[ordered]@{frozen_utc=[DateTime]::UtcNow.ToString('o');predecessor_packet='review_packet001';predecessor_proof_sha256=(Get-FileHash -LiteralPath (Join-Path $old 'PROOF.md') -Algorithm SHA256).Hash.ToLower();scope='Exact narrowed literal object; no new state or service verdict';originals=$oldBinding.originals;assembly_sources=$oldBinding.assembly_sources;revision='Lead-authored explicit deletion/scope clarification and self-contained chart identity; DIFF_AND_SCOPE';files=$rows;self_hash_excluded=$true}
[IO.File]::WriteAllText((Join-Path $new 'BINDING.json'),($binding|ConvertTo-Json -Depth 10),$enc)
$lines=@($rows|ForEach-Object{$_.sha256+'  '+$_.path})
$lines+=(Get-FileHash -LiteralPath (Join-Path $new 'BINDING.json') -Algorithm SHA256).Hash.ToLower()+'  BINDING.json'
[IO.File]::WriteAllText((Join-Path $new 'CHECKSUMS.sha256'),($lines -join $nl)+$nl,$enc)
[pscustomobject]@{frozen_utc=$binding.frozen_utc;statement_sha256=(Get-FileHash -LiteralPath (Join-Path $new 'STATEMENT.md') -Algorithm SHA256).Hash.ToLower();proof_sha256=(Get-FileHash -LiteralPath (Join-Path $new 'PROOF.md') -Algorithm SHA256).Hash.ToLower();binding_sha256=(Get-FileHash -LiteralPath (Join-Path $new 'BINDING.json') -Algorithm SHA256).Hash.ToLower();files=$rows.Count}|ConvertTo-Json

