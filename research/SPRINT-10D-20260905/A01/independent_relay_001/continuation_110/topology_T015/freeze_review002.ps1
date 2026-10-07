$ErrorActionPreference = 'Stop'
$stage = [IO.Path]::GetFullPath((Join-Path (Get-Location).Path 'results/c018_topology/T015'))
$first = Join-Path $stage 'review_packet001'
$second = Join-Path $stage 'review_packet002'
if (Test-Path -LiteralPath $second) { throw 'Packet002 already exists; never overwrite a freeze.' }
foreach ($r in @('reviews/R1/FIRST_REPORT.md','reviews/R2/FIRST_REPORT.md')) {
 if (-not (Test-Path -LiteralPath (Join-Path $stage $r) -PathType Leaf)) { throw 'Both independent first reports must freeze before packet002.' }
}
$oldBindingPath = Join-Path $first 'BINDING.json'
if ((Get-FileHash -LiteralPath $oldBindingPath -Algorithm SHA256).Hash.ToLowerInvariant() -ne '2d6d2cb9dc51862f684173607da70a5311c0c9028041a285fab3ebb8d872753c') { throw 'Packet001 changed.' }
$old = Get-Content -LiteralPath $oldBindingPath -Raw | ConvertFrom-Json
[IO.Directory]::CreateDirectory($second) | Out-Null
foreach ($f in $old.files) {
 $src=Join-Path $first $f.packet_path
 if ((Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLowerInvariant() -ne $f.sha256) { throw 'Packet001 source mismatch.' }
 $dst=Join-Path $second $f.packet_path
 [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($dst)) | Out-Null
 [IO.File]::WriteAllBytes($dst,[IO.File]::ReadAllBytes($src))
}
$changes=@()
foreach ($rel in @('math/B001.md','math/C002.md')) {
 $dst=Join-Path $second $rel
 $before=[IO.File]::ReadAllText($dst)
 $needle='Vol(A)^-1 integral_Awall (x3-z)h dS'
 if ($rel -eq 'math/B001.md') { $needle='Vol(A)^-1 integral_Awall (x3-z)h dS' }
 if (($before.Split(@($needle),[StringSplitOptions]::None).Count-1) -ne 1) { throw ('Exact repair target not unique: '+$rel) }
 $replacement='Vol(A)^-1 integral_Awall x3 h dS [CENTERED A; corrected and fully reconstructed in CENTER_FRAME_MATH_REPAIR_007.md]'
 $after=$before.Replace($needle,$replacement)
 [IO.File]::WriteAllText($dst,$after,[Text.UTF8Encoding]::new($false))
 $changes += [ordered]@{path=$rel; kind='MATH_REPAIR'; before=$needle; after=$replacement; old_sha256=(Get-FileHash -LiteralPath (Join-Path $first $rel) -Algorithm SHA256).Hash.ToLowerInvariant(); new_sha256=(Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$repairSource=Join-Path $stage 'lead/CENTER_FRAME_MATH_REPAIR_007.md'
[IO.File]::WriteAllBytes((Join-Path $second 'math/CENTER_FRAME_MATH_REPAIR_007.md'),[IO.File]::ReadAllBytes($repairSource))
$errata=@'
# Packet002 mathematical erratum and affected scope

This is a MATH_REPAIR, not metadata and not acceptance. Packet001, both original first reports, original author files and every old mathematical source remain unchanged. The declared corrected object is packet002 plus its complete dependencies and this controlling erratum.

On current centered A the correct functional is V^-1 integral x3 h dS. The expression V^-1 integral (y3-z) hhat dS belongs to uncentered Ahat. B001/C002 had mixed these frames. Their corrected copies here and full repair007 establish the synchronized field/source/normal convention, real center recovery, full high-kernel coordinate change, two Laurent means/modulus, exact second moments and graph conversion, and actual norm factors. The error would otherwise leave a nonzero centered first moment z V'(h)/V; it is not justified by ell(tau)=1.

The byte-exact historical author dependency C109_HFULL002 still contains the same ambiguous/false centered recovery at its section5 lines131–141. That functional is EXCLUDED from carrying reuse and replaced only for this current object by repair007. Its other used ordered-operator/source formulas are checked separately. The accepted C109 forward S/P is unchanged and uses no such barycenter row. No old source is silently repaired.

A's actual S_base uses the correctly centered C105 arc and remains an earlier old-local application. B002/C002/A003 already state the correct centered second-moment row; repair007 supplies its exact frame conversion. The fixed-lens test remains a non-source-compatible operator-domain countertest, now using ell_c for its bounded translation. Full high/core algebra retains its structure and all kernels, but every claimed center rate/reconstruction is now interpreted by repair007. No new physical correction is inferred.

B004–006 raw source/full endpoint feedback/arithmetic, and C003–004 seed pairings, have z=0 and are unaffected. Their finite reproduction outputs and hashes are unchanged. Rank-one, the signed full-inverse pairing, the quadratic low-adjoint sign, a new nonlinear protected range, and original-p CB/SC remain unproved. No new service acceptance is asserted; independent rechecking must bind these exact new bytes.
'@
[IO.File]::WriteAllText((Join-Path $second 'ERRATA.md'),$errata,[Text.UTF8Encoding]::new($false))
$mainPath=Join-Path $second 'REVIEW_PACKET.md'
$main=[IO.File]::ReadAllText($mainPath).Replace('audit object, packet001','audit object, packet002')
$preamble=@'
MATHEMATICAL REPAIR OBJECT: packet002 controls the center-frame assertions. Read ERRATA.md and the complete math/CENTER_FRAME_MATH_REPAIR_007.md before using B001/C002 recovery. These two copied mathematical files have the exact functional correction listed in MATHEMATICAL_DIFF.json. All other original mathematical dependencies and outputs retain their bytes. In particular the historical C109_HFULL002 center-functional paragraph is not a carrying premise. This is a new binding, with no inherited acceptance; all seven finite claims and their stated limitations below are otherwise unchanged. No peer or verifier verdict is part of this packet.

'@
$main=$main.Insert($main.IndexOf("`n")+1,"`n"+$preamble)
[IO.File]::WriteAllText($mainPath,$main,[Text.UTF8Encoding]::new($false))
$diff=[ordered]@{kind='MATH_REPAIR'; unchanged_packet='review_packet001'; changed_math=$changes; full_reconstruction='math/CENTER_FRAME_MATH_REPAIR_007.md'; scope='ERRATA.md'; unchanged_dependencies='All original copied dependencies remain byte-identical, with the precisely excluded historical center-functional paragraph stated in ERRATA.md'; computational_outputs_changed=$false; first_reports_preserved=$true}
[IO.File]::WriteAllText((Join-Path $second 'MATHEMATICAL_DIFF.json'),($diff|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$files=@()
foreach ($f in (Get-ChildItem -LiteralPath $second -Recurse -File | Sort-Object FullName)) {
 $rel=$f.FullName.Substring($second.Length+1).Replace('\','/')
 $oldFile=@($old.files | Where-Object { $_.packet_path -eq $rel })
 $files += [ordered]@{packet_path=$rel; sha256=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant(); bytes=$f.Length; original_packet_sha256=$(if($oldFile.Count){$oldFile[0].sha256}else{$null}); source=$(if($rel -eq 'math/CENTER_FRAME_MATH_REPAIR_007.md'){'lead/CENTER_FRAME_MATH_REPAIR_007.md'}elseif($oldFile.Count){'review_packet001/'+$rel}else{'freeze_review002.ps1 exact current generation'})}
}
$binding=[ordered]@{object='C110 researched-boundary audit packet002, mathematical center-frame repair'; frozen_at_utc=[DateTime]::UtcNow.ToString('o'); prior_binding_sha256='2d6d2cb9dc51862f684173607da70a5311c0c9028041a285fab3ebb8d872753c'; files=$files; outcomes_included=$false; public_full_papers_included=$false; raw_private_streams_included=$false}
[IO.File]::WriteAllText((Join-Path $second 'BINDING.json'),($binding|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$lines=@($files | ForEach-Object { $_.sha256+'  '+$_.packet_path })
$lines += (Get-FileHash -LiteralPath (Join-Path $second 'BINDING.json') -Algorithm SHA256).Hash.ToLowerInvariant()+'  BINDING.json'
[IO.File]::WriteAllText((Join-Path $second 'CHECKSUMS.sha256'),(($lines -join "`n")+"`n"),[Text.UTF8Encoding]::new($false))
[ordered]@{packet='review_packet002'; files=$files.Count; binding_sha256=(Get-FileHash -LiteralPath (Join-Path $second 'BINDING.json') -Algorithm SHA256).Hash.ToLowerInvariant(); checksum_sha256=(Get-FileHash -LiteralPath (Join-Path $second 'CHECKSUMS.sha256') -Algorithm SHA256).Hash.ToLowerInvariant(); classification='MATH_REPAIR, not accepted'} | ConvertTo-Json
