$ErrorActionPreference='Stop'
$stageRoot=Join-Path (Get-Location).Path 'results/c018_topology/T028'
$oldPacket=Join-Path $stageRoot 'review_packet001'
$newPacket=Join-Path $stageRoot 'review_packet002'
if(Test-Path -LiteralPath $newPacket){throw 'Packet002 exists: no overwrite authorized'}
$oldProof=Join-Path $oldPacket 'PROOF.md'
$oldHash=(Get-FileHash -Algorithm SHA256 -LiteralPath $oldProof).Hash.ToLowerInvariant()
if($oldHash -ne '71308fc90c6253aad65e2ec5389ddbb604f11d8a2d8eaa4b2e2a849857039592'){throw 'Frozen proof hash mismatch'}
$before='The same argument with a factor at most l+1 controls radial radiation derivatives and finite angular derivatives.'
$after='For the first radial radiation derivative, the same argument adds a factor at most l+1. Every fixed angular derivative order is controlled by the bounded-complex-angular majorant and Cauchy estimates already given above; its bound may depend on the derivative order, and no single l+1 bound is asserted for all orders.'
$text=[System.IO.File]::ReadAllText($oldProof)
if(([regex]::Matches($text,[regex]::Escape($before))).Count -ne 1){throw 'Expected one exact changed sentence'}
$newText=$text.Replace($before,$after)
New-Item -ItemType Directory -Path $newPacket | Out-Null
$utf8=New-Object System.Text.UTF8Encoding($false)
[System.IO.File]::WriteAllText((Join-Path $newPacket 'PROOF.md'),$newText,$utf8)
Copy-Item -LiteralPath (Join-Path $oldPacket 'STATEMENT.md') -Destination (Join-Path $newPacket 'STATEMENT.md')
Copy-Item -LiteralPath (Join-Path $oldPacket 'DEPENDENCIES.md') -Destination (Join-Path $newPacket 'DEPENDENCIES.md')
$change=[ordered]@{kind='NONCARRYING_DERIVATIVE_FACTOR_PRECISION';source_packet='review_packet001';source_proof_sha256=$oldHash;exact_before=$before;exact_after=$after;other_content_changes=0;statement_and_dependencies='BYTE_IDENTICAL';status='NEW_BYTES_REQUIRE_SEPARATE_REVIEW_CHECK';new_hypotheses=$false;new_carrying_lemma=$false;new_mathematical_scope=$false;peer_verdict_included=$false}
[System.IO.File]::WriteAllText((Join-Path $newPacket 'CHANGE_NOTE.json'),($change|ConvertTo-Json -Depth 8),$utf8)
$items=@()
foreach($name in @('STATEMENT.md','PROOF.md','DEPENDENCIES.md','CHANGE_NOTE.json')){
$p=Join-Path $newPacket $name
$items += [ordered]@{file=$name;bytes=(Get-Item -LiteralPath $p).Length;sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$binding=[ordered]@{object='T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_002';parent_object='T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001';frozen_utc=[DateTime]::UtcNow.ToString('o');change_scope=$change;files=$items;service_submission='NOT_SUBMITTED';formalization='NOT_FORMALIZED'}
[System.IO.File]::WriteAllText((Join-Path $newPacket 'FROZEN_BINDING.json'),($binding|ConvertTo-Json -Depth 10),$utf8)
$lines=@()
foreach($name in @('STATEMENT.md','PROOF.md','DEPENDENCIES.md','CHANGE_NOTE.json','FROZEN_BINDING.json')){
$p=Join-Path $newPacket $name
$lines += (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$name
}
[System.IO.File]::WriteAllText((Join-Path $newPacket 'CHECKSUMS.sha256'),(($lines -join [char]10)+[char]10),$utf8)
$binding | ConvertTo-Json -Depth 10
