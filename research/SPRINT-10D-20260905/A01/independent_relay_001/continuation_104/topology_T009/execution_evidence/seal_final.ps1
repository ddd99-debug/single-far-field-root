$ErrorActionPreference='Stop'
$workspace=(Get-Location).Path
$stage=[IO.Path]::GetFullPath((Join-Path $workspace 'results/c018_topology/T009'))
$utf8=[Text.UTF8Encoding]::new($false)
function HashFile([string]$path){(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()}
function WriteNewJson([string]$path,$obj){
 $bytes=$utf8.GetBytes(($obj|ConvertTo-Json -Depth 30)+"`n")
 $stream=[IO.File]::Open($path,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::None)
 try{$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
}
function Require([bool]$test,[string]$message){if(-not $test){throw $message}}
Require ($stage.StartsWith($workspace+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) 'Stage escaped workspace'
Require (-not(Test-Path -LiteralPath (Join-Path $stage 'FINAL_READY.json'))) 'Readiness already exists; do not reseal'
$required=@('BASELINE_DOMAIN.md','JOINT_SPECTRAL_RADIATION_SYSTEM.md','ACTUAL_STATE_REGION.md','FULL_TAIL_AND_GEOMETRY_BUDGET.md','ATTEMPTS_AND_FAILURES.md','RESULT.md','STATEMENT.md','PROOF.md','DEPENDENCY_SCOPE.md','REUSE_MAP.md','REVIEW_COVERAGE.md','COMPUTATION_ACCOUNT.md','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.md','ROLE_EXPOSURE.md','REQUEST_RECORD.md','EVIDENCE_STATUS.md')
foreach($name in $required){Require (Test-Path -LiteralPath (Join-Path $stage $name) -PathType Leaf) ('Required file missing: '+$name)}
$expected=[ordered]@{
 'submission02/STATEMENT.md'='a27e3528d325339dc9671cb58efd71a44b72cdc37b22bca818638c4b956cc20c'
 'submission02/SERVICE_PROOF.md'='22c14ab78d639aa648f21dd9262e32cf568dafafce176cb3954fde6a3919e3f5'
 'STATEMENT.md'='a27e3528d325339dc9671cb58efd71a44b72cdc37b22bca818638c4b956cc20c'
 'PROOF.md'='22c14ab78d639aa648f21dd9262e32cf568dafafce176cb3954fde6a3919e3f5'
 'reviews/R1/FIRST_REPORT.md'='0edf5756f48919fe99fc1b5d32446a5cc337dd33e0987eb75edeadc9b6b0f535'
 'reviews/R2/FIRST_REPORT.md'='63b959426e21e6fa41fe79f2d62996523e6ebaf6f4db93b43b7e330fd409f52d'
 'verification/REQUEST_001.json'='77f9ed30420cc833fa0c86f37f978cdbbf1107da1998e3d2972da340ec019ad1'
 'verification/RETURN_001.json'='50ee88752a2cea49da0d7838adf9080e4ce0c4e62f4f7ca3c8b9b43ac7e93166'
}
foreach($entry in $expected.GetEnumerator()){Require ((HashFile (Join-Path $stage $entry.Key)) -eq $entry.Value) ('Exact evidence mismatch: '+$entry.Key)}
$protectedReport=Get-ChildItem -LiteralPath (Join-Path $stage 'execution_evidence') -Filter 'INTEGRITY_*.json' | Sort-Object Name | Select-Object -Last 1
$protected=Get-Content -Raw -LiteralPath $protectedReport.FullName | ConvertFrom-Json
Require ($protected.protected_entries -eq 2421 -and @($protected.protected_mismatches).Count -eq 0) 'Protected file integrity failed'
foreach($packet in $protected.packets){Require (@($packet.mismatches).Count -eq 0) 'Packet integrity failed'}
$roleAudit=Get-Content -Raw -LiteralPath (Join-Path $stage 'execution_evidence/ROLE_MANIFEST_INTEGRITY.json')|ConvertFrom-Json
Require ($roleAudit.total_mismatches -eq 0) 'Role manifest audit failed'
$closes=@('execution_evidence/CLOSE_AUTHORS_AC_002.json','execution_evidence/CLOSE_AUTHOR_B_002.json','execution_evidence/CLOSE_R1.json','execution_evidence/CLOSE_R2.json')
$ac=Get-Content -Raw -LiteralPath (Join-Path $stage $closes[0])|ConvertFrom-Json
Require (@($ac.actual_returns).Count -eq 2) 'Missing author close returns'
foreach($item in $ac.actual_returns){Require ($item.status -eq 'fulfilled' -and [bool]$item.value.previous_status.completed) 'Author A/C did not complete'}
foreach($name in $closes[1..3]){$item=Get-Content -Raw -LiteralPath (Join-Path $stage $name)|ConvertFrom-Json;Require ([bool]$item.actual_return.previous_status.completed) ('Close not completed: '+$name)}
$completion=Get-Content -Raw -LiteralPath (Join-Path $stage 'verification/COMPLETION_001.json')|ConvertFrom-Json
Require ($completion.request_returned -eq $true -and $completion.owned_pending_service_requests -eq 0) 'Service still pending'
$returned=Get-Content -Raw -LiteralPath (Join-Path $stage 'verification/RETURN_001.json')|ConvertFrom-Json
Require ($returned.isError -eq $false -and $returned.structuredContent.verdict -eq 'correct') 'Service return not correct'
Require (@($returned.structuredContent.verification_report.critical_errors).Count -eq 0 -and @($returned.structuredContent.verification_report.gaps).Count -eq 0) 'Service has a critical error or gap'
$request=Get-Content -Raw -LiteralPath (Join-Path $stage 'verification/REQUEST_001.json')|ConvertFrom-Json
$sha=[Security.Cryptography.SHA256]::Create()
try{
 foreach($pair in @(@('statement','submission02/STATEMENT.md'),@('proof','submission02/SERVICE_PROOF.md'))){
  $hash=[BitConverter]::ToString($sha.ComputeHash($utf8.GetBytes($request.($pair[0])))).Replace('-','').ToLowerInvariant()
  Require ($hash -eq $expected[$pair[1]]) ('Service argument mismatch: '+$pair[0])
 }
}finally{$sha.Dispose()}
$mathAliases=Get-Content -Raw -LiteralPath (Join-Path $stage 'MATHEMATICAL_EVIDENCE_BINDING.json')|ConvertFrom-Json
foreach($entry in $mathAliases.entries){
 Require ((HashFile (Join-Path $stage $entry.source)) -eq $entry.sha256) 'Mathematical source output mismatch'
 Require ((HashFile (Join-Path $stage $entry.alias)) -eq $entry.sha256) 'Mathematical alias mismatch'
 Require ((HashFile (Join-Path $stage $entry.code)) -eq $entry.code_sha256) 'Mathematical code mismatch'
}
$memoryRoot=Join-Path $workspace 'memory/c018_topology/T009'
$memoryFiles=@(Get-ChildItem -LiteralPath $memoryRoot -Recurse -File|Sort-Object FullName|ForEach-Object{[ordered]@{path=$_.FullName.Substring($workspace.Length+1).Replace('\','/');bytes=$_.Length;sha256=(HashFile $_.FullName)}})
WriteNewJson (Join-Path $stage 'MEMORY_BINDING.json') ([ordered]@{observed_utc=[DateTime]::UtcNow.ToString('o');problem_id='c018_topology/T009';scope='Current native append-only memory; raw event streams remain local-only';files=$memoryFiles})
$deltaPath=Join-Path $stage 'STATE_DELTA.json'
[IO.File]::Copy($deltaPath,(Join-Path $stage 'revisions/STATE_DELTA_PRESEAL_012.json'),$false)
$delta=Get-Content -Raw -LiteralPath $deltaPath|ConvertFrom-Json
Require ($delta.authors_returned_closed -eq 3 -and $delta.reviewers_returned_closed -eq 2 -and $delta.service_returned -eq 1 -and $delta.service_pending -eq 0) 'State count mismatch'
$delta.safe_to_pause=$true
[IO.File]::WriteAllText($deltaPath,($delta|ConvertTo-Json -Depth 20)+"`n",$utf8)
$finalIntegrity=[ordered]@{
 observed_utc=[DateTime]::UtcNow.ToString('o');status='PASS';mathematical_scope='Accepted standalone local physical lower-cost theorem only; no new terminal bridge';required_files_checked=$required;exact_evidence_hashes=$expected
 protected_report=$protectedReport.FullName.Substring($stage.Length+1).Replace('\','/');protected_report_sha256=(HashFile $protectedReport.FullName);protected_count=2421;protected_mismatches=0;packet_mismatches=0;role_manifest_mismatches=0
 author_close_receipts=$closes[0..1];reviewer_close_receipts=$closes[2..3];authors_closed=3;reviewers_closed=2;service_returned=1;owned_pending=0
 service_argument_bytes_match=$true;mathematical_aliases_checked=$mathAliases.entries.Count;memory_binding_sha256=(HashFile (Join-Path $stage 'MEMORY_BINDING.json'));goal_status='NOT_OPERATED_OR_ATTESTED';backend_and_global_queue='UNKNOWN'
}
WriteNewJson (Join-Path $stage 'FINAL_INTEGRITY.json') $finalIntegrity
$checksumPath=Join-Path $stage 'CHECKSUMS.sha256'
Require (-not(Test-Path -LiteralPath $checksumPath)) 'Root checksum already exists; preserve and inspect instead of overwriting'
$files=@(Get-ChildItem -LiteralPath $stage -Recurse -File|Where-Object{$_.FullName -ne $checksumPath -and $_.FullName -ne (Join-Path $stage 'FINAL_READY.json')}|Sort-Object FullName)
$lines=@($files|ForEach-Object{(HashFile $_.FullName)+'  '+$_.FullName.Substring($stage.Length+1).Replace('\','/')})
[IO.File]::WriteAllText($checksumPath,($lines -join "`n")+"`n",$utf8)
$verified=0
foreach($line in [IO.File]::ReadAllLines($checksumPath)){
 Require ($line -match '^([0-9a-f]{64})  (.+)$') 'Invalid checksum line'
 $target=[IO.Path]::GetFullPath((Join-Path $stage $Matches[2]));$want=$Matches[1]
 Require ($target.StartsWith($stage+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) 'Checksum path escaped stage'
 Require ((HashFile $target) -eq $want) ('Final checksum mismatch: '+$target)
 $verified++
}
$ready=[ordered]@{
 stage='C104';problem_id='c018_topology/T009';same_native_goal_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';created_utc=[DateTime]::UtcNow.ToString('o');safe_to_pause=$true
 terminal_verdict='CHECKPOINT';terminal_contribution='NO_NEW_TERMINAL_BRIDGE';CB='UNRESOLVED';SC='UNRESOLVED';formalization='NOT_FORMALIZED';selected_packet='submission02';exact_evidence_hashes=$expected
 scope='Actual nested axial smooth ball-like O(t) C3 states: determined monopole and general-real-rate wall/core lower costs. No nonlinear continuation, new state or original-plane endpoint. Positive order-one speed can be integrable.'
 first_open_arrow='Real legal rates satisfying both complete core equations with full-tail analytic and nonlinear geometric control beyond the old SECTION.'
 next_decision='Require that actual joint construction input before reopening continuation.'
 authors_returned_closed=3;reviewers_returned_closed=2;distinct_children=5;service_issued=1;service_returned=1;service_verdict='correct';critical_errors=@();gaps=@();owned_pending_requests=0;hidden_backend_and_global_queue='UNKNOWN'
 final_integrity_sha256=(HashFile (Join-Path $stage 'FINAL_INTEGRITY.json'));checksums_path='CHECKSUMS.sha256';checksums_sha256=(HashFile $checksumPath);checksum_entries_readback_verified=$verified;checksum_exclusions=@('CHECKSUMS.sha256','FINAL_READY.json')
 root_owns_goal_pause_readback_and_archive=$true;goal_status='NOT_OPERATED_OR_ATTESTED';automatic_C105=$false;frozen_originals_preserved=$true;safe_normal_math_turn_exit=$true
}
WriteNewJson (Join-Path $stage 'FINAL_READY.json') $ready
$readback=Get-Content -Raw -LiteralPath (Join-Path $stage 'FINAL_READY.json')|ConvertFrom-Json
Require ($readback.safe_to_pause -eq $true -and $readback.owned_pending_requests -eq 0 -and $readback.checksum_entries_readback_verified -eq $files.Count) 'Readiness readback mismatch'
[ordered]@{status='SEALED';safe_to_pause=$true;checksum_entries=$verified;checksums_sha256=(HashFile $checksumPath);final_integrity_sha256=(HashFile (Join-Path $stage 'FINAL_INTEGRITY.json'));final_ready_sha256=(HashFile (Join-Path $stage 'FINAL_READY.json'));owned_pending=0;goal_status='NOT_OPERATED_OR_ATTESTED'}|ConvertTo-Json -Depth 6
