$ErrorActionPreference='Stop'
$root=Join-Path (Get-Location) 'results/c018_topology/T033/review_candidate001'
$dest=Join-Path $root 'FROZEN_BINDING.json'
if(Test-Path -LiteralPath $dest){throw 'Freeze already exists; never overwrite.'}
$names=@('STATEMENT.md','PROOF.md','DEPENDENCIES.md','CLAIM_DIFFERENCE.md','AUTHOR_SOURCE_BINDING.json')
$entries=foreach($name in $names){$p=Join-Path $root $name;[pscustomobject]@{path=$p;sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower();bytes=(Get-Item -LiteralPath $p).Length}}
$freeze=[ordered]@{candidate='T033/review_candidate001';frozen_utc=[DateTime]::UtcNow.ToString('o');declared_object='Four scoped finite-array conclusions only; no CB/SC endpoint';files=@($entries);correctness='AUTHOR_CANDIDATE_PENDING_NATIVE_RECONSTRUCTION';novelty='TARGETED_COMPARISON_ONLY; broader novelty UNKNOWN';fresh='NOT_SUBMITTED; known denied service not retried';formalization='NOT_FORMALIZED';all_owned_authors='Completed/closed per actual prompt_lineage close receipts; no author active';peer_exposure='No reviewer yet dispatched';source_scope='Proof selected from numbered mathematical sections; no author verdict paragraph included'}
[IO.File]::WriteAllText($dest,($freeze|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$hashes=foreach($name in @($names+'FROZEN_BINDING.json')){$p=Join-Path $root $name;((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()+'  '+$name)}
[IO.File]::WriteAllLines((Join-Path $root 'CHECKSUMS.sha256'),$hashes,[Text.UTF8Encoding]::new($false))
$freeze|ConvertTo-Json -Depth 8
