$ErrorActionPreference='Stop'
$bridgePath=(Resolve-Path -LiteralPath 'results/c018_topology/T027/resume_bridge001').Path.TrimEnd('\','/')
$utf8=[System.Text.UTF8Encoding]::new($false)
function Path-B([string]$rel){
 $p=[System.IO.Path]::GetFullPath((Join-Path $bridgePath $rel))
 if(-not $p.StartsWith($bridgePath+[System.IO.Path]::DirectorySeparatorChar,[System.StringComparison]::OrdinalIgnoreCase)){throw 'Outside bridge output boundary'}
 return $p
}
function SHA([string]$p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
function Load-J([string]$rel){Get-Content -LiteralPath (Path-B $rel) -Raw|ConvertFrom-Json}
function New-J([string]$rel,$obj){
 $p=Path-B $rel
 if(Test-Path -LiteralPath $p){throw ('Refuse overwrite '+$rel)}
 [System.IO.File]::WriteAllText($p,($obj|ConvertTo-Json -Depth 30),$utf8)
}
foreach($f in @('FINAL_READY.json','CHECKSUMS.sha256','FINAL_INTEGRITY.json')){
 if(Test-Path -LiteralPath (Path-B $f)){throw ('Already sealed or prior partial seal: '+$f)}
}
$required=@('RESULT.md','RESUME.md','PAUSE_HANDOFF.md','CLAIM_DISPOSITION.md','RESUMABLE_FRONTIER.md','NEXT_DECISION.md','REVIEW_BINDING.json','REVIEW_COVERAGE.md','ROLE_REGISTRY.md','ROLE_EXPOSURE.md','NATIVE_REQUEST_REGISTRY.json','TASK_TO_RESULT.md','CONTINUITY_LEDGER.md','USAGE_SEGMENT_LOG.md','COMPUTATION_ACCOUNT.md','PACKAGING_SCOPE.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','MATH_SOURCE_INTEGRITY.json','DEPENDENCY_COVERAGE.md','ROUTE_SELF_REVIEW.md','SCOPE_QUALIFICATION_001.md')
foreach($f in $required){
 if(-not (Test-Path -LiteralPath (Path-B $f)) -or (Get-Item -LiteralPath (Path-B $f)).Length -eq 0){throw ('Missing/empty required artifact '+$f)}
}
$registry=Load-J 'NATIVE_REQUEST_REGISTRY.json'
if($registry.current_owned_live_contexts -ne 0 -or $registry.owned_pending_requests.Count -ne 0 -or $registry.actual_close_calls -ne 4){throw 'Owned work not safely closed'}
foreach($r in $registry.roles){
 if($r.close_previous_status -ne 'completed' -or $r.status -ne 'COMPLETED_THEN_NORMALLY_CLOSED'){throw 'Nonterminal owned role'}
 if($r.model -ne 'gpt-6-astra' -or $r.reasoning_effort -ne 'max' -or $r.fork_context -ne $false){throw 'Request mismatch'}
}
$reviews=Load-J 'REVIEW_BINDING.json'
if($reviews.independent_native_reports -ne 3 -or $reviews.carrying_repairs -ne 0){throw 'Unexpected review scope'}
foreach($r in $reviews.reports){
 if((SHA (Path-B $r.path)) -ne $r.sha256){throw 'Frozen initial report changed'}
}
$source=Load-J 'MATH_SOURCE_INTEGRITY.json'
if(-not $source.all_matched -or $source.checked_source_count -ne 45){throw 'Missing source preservation check'}
$leafChecks=Load-J 'records/009_CLOSED_ROLE_CHECKSUM_RETURN.json'
if($leafChecks.exit_code -ne 0 -or $leafChecks.checked.total -ne 72){throw 'Closed-role inventory check absent'}
$alias=Load-J 'evidence_aliases/R1_LOG_ALIAS_BINDING.json'
foreach($a in $alias){
 if((SHA (Path-B $a.original_path)) -ne $a.sha256 -or (SHA (Path-B $a.alias_path)) -ne $a.sha256){throw 'Math output alias mismatch'}
}
$jsonCount=0
foreach($f in Get-ChildItem -LiteralPath $bridgePath -Recurse -File -Filter '*.json'){
 $null=Get-Content -LiteralPath $f.FullName -Raw|ConvertFrom-Json
 $jsonCount++
}
$now=[DateTime]::UtcNow.ToString('o')
$integrity=[ordered]@{checked_utc=$now;required_artifacts=$required;json_files_parsed_before_seal=$jsonCount;bound_sources=45;bound_source_check_path='MATH_SOURCE_INTEGRITY.json';closed_role_files_previously_verified=72;reports_frozen_unchanged=3;current_owned_roles_completed_closed=4;owned_pending_requests=@();math_log_aliases_byte_exact=$true;service_calls=0;service_status='NOT_SUBMITTED';formalization='NOT_FORMALIZED';mathematical_acceptance_not_inferred_from_hash=$true;checksum_rule='CHECKSUMS.sha256 binds all current B files except itself and FINAL_READY.json. FINAL_READY binds that checksum and primary output files; no self-hash cycle.'}
New-J 'FINAL_INTEGRITY.json' $integrity
$lines=[System.Collections.Generic.List[string]]::new()
foreach($f in (Get-ChildItem -LiteralPath $bridgePath -Recurse -File|Sort-Object FullName)){
 $rel=$f.FullName.Substring($bridgePath.Length+1).Replace('\','/')
 if($rel -in @('CHECKSUMS.sha256','FINAL_READY.json')){continue}
 $lines.Add((SHA $f.FullName)+'  '+$rel)
}
$checksumPath=Path-B 'CHECKSUMS.sha256'
[System.IO.File]::WriteAllText($checksumPath,([string]::Join([Environment]::NewLine,$lines)+[Environment]::NewLine),$utf8)
$primary=@()
foreach($f in @('RESULT.md','CLAIM_DISPOSITION.md','NEXT_DECISION.md','REVIEW_BINDING.json','NATIVE_REQUEST_REGISTRY.json','FINAL_INTEGRITY.json','STATE_DELTA.json')){
 $p=Path-B $f
 $primary += [pscustomobject]@{path=$f;bytes=(Get-Item -LiteralPath $p).Length;sha256=(SHA $p)}
}
$ready=[ordered]@{
 stage='C122-BRIDGE-01'
 problem_id='c018_topology/T027/resume_bridge001'
 same_native_goal_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
 recorded_utc=[DateTime]::UtcNow.ToString('o')
 unified_T_bridge='2026-10-07T05:15:01Z'
 hard_end='2026-10-07T08:15:01Z'
 safe_to_pause=$true
 whole_stage_boundary='Three complete independent cold reviews plus actual bounded construction follow-through; documented mechanism exhausted without useful feedback estimate'
 terminal_project_verdict='CHECKPOINT'
 T1_T2_T3='EXACT_UNCHANGED_FROZEN_SCOPE_INDEPENDENTLY_SUPPORTED'
 new_author_followthrough='AUTHOR_RESEARCH_ONLY'
 new_geometry_coverage=0
 new_original_p_matched_states=0
 new_protected_ranges=0
 CB='UNRESOLVED'
 SC='UNRESOLVED'
 first_open_arrow='Useful coherent control of actual E and geometric/radiation terms in complete F17'
 unique_decision='Pause automatic finite-torus transport expansion; preserve exact scoped screen and actual frontier'
 owned_roles=$registry.roles
 owned_live_contexts=0
 owned_pending_requests=@()
 service_requests_issued=0
 service_status='NOT_SUBMITTED'
 formalization='NOT_FORMALIZED'
 backend_global_queues='UNKNOWN_UNTOUCHED'
 legacy34478='UNKNOWN_UNTOUCHED'
 historical_B1='previous_status running after queued steer; later not_found; final reactivation activity UNKNOWN'
 goal_control_status='OWNER_REPORTED_PAUSED; no lead Goal API observation or resume claim'
 finite_turn_status='READY_TO_RETURN_NORMALLY'
 root_archive='ROOT_OWNED_PENDING; not performed by mathematical roles'
 protected_history='PR91, original heads/index/fork, old evidence, C064 and canonical untouched by owned actions'
 automatic_next_stage=$false
 checksums_file='CHECKSUMS.sha256'
 checksums_sha256=(SHA $checksumPath)
 checksummed_file_count=$lines.Count
 exact_review_reports=$reviews.reports
 primary_artifacts=$primary
}
New-J 'FINAL_READY.json' $ready
$readback=Load-J 'FINAL_READY.json'
if(-not $readback.safe_to_pause -or $readback.owned_live_contexts -ne 0 -or (SHA $checksumPath) -ne $readback.checksums_sha256){throw 'Final readiness readback failed'}
Write-Output ('SEALED '+$readback.recorded_utc)
Write-Output ('FILES '+$lines.Count)
Write-Output ('CHECKSUMS_SHA256 '+$readback.checksums_sha256)
Write-Output ('FINAL_READY_SHA256 '+(SHA (Path-B 'FINAL_READY.json')))
Write-Output 'safe_to_pause=true; owned live/pending=0; T1-T3 scoped native support; P/M author-only; CB/SC unresolved.'

