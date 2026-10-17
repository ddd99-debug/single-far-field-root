$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$outDir=Join-Path $taskRoot 'results/c145'
$reviewDir=Join-Path $outDir 'review_003'
$utf8=[System.Text.UTF8Encoding]::new($false)
if(Test-Path -LiteralPath $reviewDir){throw 'review_003 exists; immutable bytes cannot be overwritten'}
[void](New-Item -ItemType Directory -Path $reviewDir)
$depDir=Join-Path $reviewDir 'dependencies'
[void](New-Item -ItemType Directory -Path $depDir)
$oldHashes=@{}
foreach($name in @('STATEMENT_PACKET_002.md','PROOF_PACKET_002.md','DEPENDENCIES_PACKET_002.md','DEPENDENCY_PROVISION.json')){
 $path=Join-Path $outDir ('review_002/'+$name)
 $oldHashes[$path]=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash
}
$records=@()
$parts=@('DERIVATION_014_POST_CROSSING_LOCAL_Q_LOOP_AND_CONTACT_PERIOD.md','DERIVATION_015_ENLARGED_ENVELOPE_AND_COMPLETE_RETURN.md','APPENDIX_016_CAP_SOURCE_DISTRIBUTIONS.md')
$builder=[System.Text.StringBuilder]::new()
[void]$builder.AppendLine('# Complete new proof — C145 packet003')
[void]$builder.AppendLine('SUBMITTED_AUTHOR_CANDIDATE. Exact scope is STATEMENT_PACKET_003. No genuine nonphysical zero-wall return, nonlocal Q arrival or T_QN is claimed. All prior full dependencies are supplied separately, not replaced by verdicts.')
foreach($name in $parts){
 $src=Join-Path $outDir $name
 Copy-Item -LiteralPath $src -Destination (Join-Path $depDir $name)
 $records+=@{source_workspace_path='results/c145/'+$name;frozen_workspace_path='results/c145/review_003/dependencies/'+$name;sha256=(Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $src).Length;role='new_carrying_original_complete'}
 [void]$builder.AppendLine("`n---`n")
 [void]$builder.AppendLine('Complete source: '+$name)
 [void]$builder.AppendLine([System.IO.File]::ReadAllText($src))
}
[System.IO.File]::WriteAllText((Join-Path $outDir 'PROOF_PACKET_003.md'),$builder.ToString(),$utf8)
foreach($name in @('STATEMENT_PACKET_003.md','PROOF_PACKET_003.md','DEPENDENCIES_PACKET_003.md')){
 Copy-Item -LiteralPath (Join-Path $outDir $name) -Destination (Join-Path $reviewDir $name)
}
$previous=Get-Content -LiteralPath (Join-Path $outDir 'review_002/DEPENDENCY_PROVISION.json') -Raw | ConvertFrom-Json
foreach($record in $previous.files){
 $src=Join-Path $taskRoot $record.frozen_workspace_path
 $name=[System.IO.Path]::GetFileName($src)
 $hash=(Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLowerInvariant()
 if($hash -ne $record.sha256){throw ('Previous frozen dependency mismatch: '+$name)}
 Copy-Item -LiteralPath $src -Destination (Join-Path $depDir $name)
 $records+=@{source_workspace_path=$record.frozen_workspace_path;frozen_workspace_path='results/c145/review_003/dependencies/'+$name;sha256=$hash;bytes=(Get-Item -LiteralPath $src).Length;role='complete_prior_physical_or_endpoint_dependency_exact_consumption_in_dependencies';prior_binding=$record}
}
foreach($name in @('STATEMENT_PACKET_002.md','PROOF_PACKET_002.md','DEPENDENCIES_PACKET_002.md')){
 $src=Join-Path $outDir ('review_002/'+$name)
 $destName='C145_review002_'+$name
 Copy-Item -LiteralPath $src -Destination (Join-Path $depDir $destName)
 $records+=@{source_workspace_path='results/c145/review_002/'+$name;frozen_workspace_path='results/c145/review_003/dependencies/'+$destName;sha256=(Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $src).Length;role='complete_previous_endpoint_packet_no_verdict_inherited'}
}
$src=Join-Path $outDir 'ACCEPTANCE_REVIEW_002.json'
Copy-Item -LiteralPath $src -Destination (Join-Path $depDir 'ACCEPTANCE_REVIEW_002.json')
$records+=@{source_workspace_path='results/c145/ACCEPTANCE_REVIEW_002.json';frozen_workspace_path='results/c145/review_003/dependencies/ACCEPTANCE_REVIEW_002.json';sha256=(Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $src).Length;role='actual_previous_review_provenance_only'}
$provision=@{activation='C145_20261017T013338Z';prepared_utc=[DateTime]::UtcNow.ToString('o');provision_kind='complete_frozen_author_workspace_files';native_verifier_provision_done_by_author=$false;files=$records}
[System.IO.File]::WriteAllText((Join-Path $reviewDir 'DEPENDENCY_PROVISION.json'),($provision|ConvertTo-Json -Depth 20),$utf8)
$packet=@()
foreach($name in @('STATEMENT_PACKET_003.md','PROOF_PACKET_003.md','DEPENDENCIES_PACKET_003.md','DEPENDENCY_PROVISION.json')){
 $path=Join-Path $reviewDir $name
 $packet+=@{path='results/c145/review_003/'+$name;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $path).Length}
}
foreach($path in $oldHashes.Keys){if((Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $oldHashes[$path]){throw 'Old frozen packet bytes changed'}}
$ready=@{activation='C145_20261017T013338Z';T0_utc='2026-10-17T01:33:38Z';prepared_utc=[DateTime]::UtcNow.ToString('o');review_id='review_003';status='FROZEN_AUTHOR_CANDIDATE_READY_FOR_OUTER_COORDINATOR';RH_MODE='RETHLAS_ONLY';history_visibility='V2_FULL_HISTORY';model_requested='gpt-6-astra';effort_requested='ultra';tier_requested='priority';author_invoked_verifier=$false;independent_verdict=$null;T_QN_closed=$false;new_original_pair_exclusion=$false;scope='014 actual local Q loop versus incomplete pointwise allocation; nonzero full same-shell contact compensation and all-mode comparison;015 new quantitative overlap gluing and complete OFF-Q physical return;016 topology and distribution interpretation';scope_exclusions=@('genuine nonphysical zero-wall return','nonlocal same-Q arrival','new nonautomatic incoming obstruction','T_QN');packet_files=$packet;complete_dependency_file_count=$records.Count;previous_packet_bytes_unchanged=$true;submission_controller='outer coordinator only; no parallel native request'}
$readyText=$ready|ConvertTo-Json -Depth 12
[System.IO.File]::WriteAllText((Join-Path $reviewDir 'REVIEW_READY_003.json'),$readyText,$utf8)
[System.IO.File]::WriteAllText((Join-Path $outDir 'REVIEW_READY_003.json'),$readyText,$utf8)
$checks=@()
foreach($item in(Get-ChildItem -LiteralPath $reviewDir -Recurse -File|Sort-Object FullName)){
 $rel=$item.FullName.Substring($reviewDir.Length+1).Replace('\','/')
 $checks+=(Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+$rel
}
[System.IO.File]::WriteAllText((Join-Path $reviewDir 'CHECKSUMS.sha256'),(($checks -join "`n")+"`n"),$utf8)
Write-Output $readyText
