$ErrorActionPreference='Stop'
$taskRoot=Join-Path (Get-Location).Path 'results/c018_topology/T027'
$packet=Join-Path $taskRoot 'frozen_user_stop001'
$checks=@()
$binding=Get-Content -LiteralPath (Join-Path $packet 'SOURCE_BINDING.json') -Raw | ConvertFrom-Json
foreach($entry in $binding.current_candidate_copies){
 $source=Join-Path (Get-Location).Path $entry.source
 $dest=Join-Path $taskRoot $entry.destination
 $s=(Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant()
 $d=(Get-FileHash -LiteralPath $dest -Algorithm SHA256).Hash.ToLowerInvariant()
 if($s -ne $entry.sha256 -or $d -ne $entry.sha256){throw "Candidate bytes changed: $($entry.source)"}
 $checks += [ordered]@{file=$entry.destination;status='BYTE_IDENTICAL_TO_PRE_STOP_CANDIDATE';sha256=$d}
}
$c033=(Get-FileHash -LiteralPath (Join-Path $packet 'C033_COMPLETE.md') -Algorithm SHA256).Hash.ToLowerInvariant()
if($c033 -ne 'afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c'){throw 'C033 binding mismatch'}
$packetCount=0
foreach($line in Get-Content -LiteralPath (Join-Path $packet 'CHECKSUMS.sha256')){
 if($line -notmatch '^([0-9a-f]{64})  (.+)$'){throw 'Malformed packet checksum'}
 $expected=$Matches[1];$rel=$Matches[2]
 if((Get-FileHash -LiteralPath (Join-Path $packet $rel) -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expected){throw "Packet hash mismatch $rel"}
 $packetCount++
}
$requests=Get-Content -LiteralPath (Join-Path $taskRoot 'REQUEST_RECORD.json') -Raw | ConvertFrom-Json
if($requests.counts.author_spawn_requests -ne 6 -or $requests.counts.close_requests -ne 6 -or $requests.counts.reviewer_spawns -ne 0 -or $requests.counts.verifier_requests -ne 0){throw 'Unexpected request counts'}
$state=Get-Content -LiteralPath (Join-Path $taskRoot 'STATE_DELTA.json') -Raw | ConvertFrom-Json
if($state.current_owned_open_roles -ne 0 -or $state.terminal_verdict -ne 'CHECKPOINT'){throw 'Unsafe local state'}
$alias=Get-Content -LiteralPath (Join-Path $taskRoot 'mathematical_outputs/ALIAS_BINDING.json') -Raw | ConvertFrom-Json
$src=Join-Path (Get-Location).Path $alias.source
$dst=Join-Path $taskRoot $alias.destination
if((Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash -ne (Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash){throw 'Math log alias mismatch'}
$required=@('RESULT.md','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','FINAL_VERDICT.md','ROLE_REGISTRY.md','ROLE_EXPOSURE.md','TASK_TO_RESULT.md','REQUEST_RECORD.json','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','REVIEW_COVERAGE.md','COMPUTATION_ACCOUNT.md','ATTEMPTS_AND_FAILURES.md')
foreach($name in $required){if(-not (Test-Path -LiteralPath (Join-Path $taskRoot $name))){throw "Missing $name"}}
$large=@(Get-ChildItem -LiteralPath $taskRoot -Recurse -File | Where-Object {$_.Length -gt 1000000} | ForEach-Object {$_.FullName.Substring($taskRoot.Length+1).Replace('\','/')})
$report=[ordered]@{
checked_at_utc=[DateTime]::UtcNow.ToString('o')
status='LOCAL_PRESERVATION_AND_LIFECYCLE_CHECKS_PASS'
mathematical_correctness='NOT_TESTED_BY_THIS_CHECK; AUTHOR_RESEARCH'
candidate_copy_checks=$checks
packet_checksum_entries_verified=$packetCount
C033_complete_sha256=$c033
math_log_alias='BYTE_IDENTICAL'
required_documents_present=$required
files_over_1000000_bytes=$large
current_owned_open_roles=0
B1_qualification='running close then not_found; activity of last reactivation UNKNOWN; qualification preserved'
reviewers_dispatched=0
service_calls=0
unknown_legacy_and_global_queue='UNKNOWN_UNTOUCHED'
goal_pause_readback='ROOT_ACTION_NOT_DONE_BY_MATH'
}
$report | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $taskRoot 'INTEGRITY_CHECK.json') -Encoding utf8NoBOM
$report | ConvertTo-Json -Depth 10

