$ErrorActionPreference='Stop'
$stage=[IO.Path]::GetFullPath((Join-Path (Get-Location).Path 'results/c018_topology/T029'))
$manifest=Join-Path $stage 'CHECKSUMS.sha256'
if(Test-Path -LiteralPath $manifest){throw 'Refusing overwrite existing final seal'}
if(Test-Path -LiteralPath (Join-Path $stage 'FINAL_READY.json')){throw 'Already final'}
$required=@('RESULT.md','RESUME.md','PAUSE_HANDOFF.md','OBJECT_AND_SCOPE.md','ACTUAL_FIELD_AND_SECOND_WALL.md','CLAIM_VS_PRIORS.md','ATTEMPTS_AND_FAILURES.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','REQUEST_RECORD.json','TASK_TO_RESULT.json','SOURCE_BINDING_FINAL.json','EVIDENCE_STATUS.md')
foreach($rel in $required){if(-not(Test-Path -LiteralPath (Join-Path $stage $rel))){throw "Missing required $rel"}}
$roles=Get-Content -LiteralPath (Join-Path $stage 'ROLE_REGISTRY.json') -Raw|ConvertFrom-Json
$requests=Get-Content -LiteralPath (Join-Path $stage 'REQUEST_RECORD.json') -Raw|ConvertFrom-Json
if($roles.live_owned_children-ne0-or$requests.visible_native_counts.pending_owned-ne0){throw 'Owned work not safe'}
$local=Get-Content -LiteralPath (Join-Path $stage 'LOCAL_ONLY_INVENTORY.json') -Raw|ConvertFrom-Json
$skip=@('CHECKSUMS.sha256','FINAL_READY.json','evidence/SEAL_STAGE_ACTUAL_RETURN.json','evidence/VERIFY_FINAL_SEAL_ACTUAL_RETURN.json')
$skip+=@($local.excluded_public_bodies.path)
$lines=@();$count=0
foreach($f in (Get-ChildItem -LiteralPath $stage -File -Recurse|Sort-Object FullName)){
 $rel=[IO.Path]::GetRelativePath($stage,$f.FullName).Replace('\','/')
 if($skip-contains$rel){continue}
 $hash=(Get-FileHash -LiteralPath $f.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
 $lines+="$hash  $rel";$count++
}
[IO.File]::WriteAllText($manifest,($lines-join[Environment]::NewLine)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
[ordered]@{sealed_utc=[DateTime]::UtcNow.ToString('o');eligible_files=$count;local_only_excluded=@($local.excluded_public_bodies.path);checksum_sha256=(Get-FileHash -LiteralPath $manifest -Algorithm SHA256).Hash.ToLowerInvariant();seal_tail_files_bound_by_FINAL_READY=@('evidence/SEAL_STAGE_ACTUAL_RETURN.json','evidence/VERIFY_FINAL_SEAL_ACTUAL_RETURN.json');owned_children=0;owned_pending=0;mathematical_acceptance=$false}|ConvertTo-Json -Depth 5
