$ErrorActionPreference='Stop'
$stage=Join-Path (Get-Location).Path 'results/c018_topology/T026'
$required=@('ACTUAL_STATIC_OBJECT.md','PHASE_RESOLVED_CAUCHY_MATCHING.md','CONSTRUCTION_VS_RIGIDITY.md','FULL_SOURCE_TOPOLOGY_AND_TAILS.md','NEAREST_PRIORS_AND_INCREMENT.md','ATTEMPTS_AND_FAILURES.md','RESULT.md','RESUME.md','PAUSE.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','REQUEST_RECORD.json','TASK_TO_RESULT.json')
foreach($n in $required){if(-not(Test-Path -LiteralPath (Join-Path $stage $n))){throw "Missing $n"}}
$roles=Get-Content -LiteralPath (Join-Path $stage 'ROLE_REGISTRY.json') -Raw|ConvertFrom-Json
$req=Get-Content -LiteralPath (Join-Path $stage 'REQUEST_RECORD.json') -Raw|ConvertFrom-Json
$inp=Get-Content -LiteralPath (Join-Path $stage 'records/FINAL_INPUT_READBACK.json') -Raw|ConvertFrom-Json
$delta=Get-Content -LiteralPath (Join-Path $stage 'STATE_DELTA.json') -Raw|ConvertFrom-Json
if($roles.actual_authors_count -ne 3 -or $roles.owned_pending -ne 0){throw 'Role mismatch'}
foreach($rr in $roles.actual_authors){if($rr.status -ne 'COMPLETED_THEN_ACTUALLY_CLOSED'){throw 'Open role'}}
if($req.issued -ne 21 -or $req.returned -ne 21 -or $req.pending -ne 0){throw 'Request mismatch'}
if($inp.failures.Count -ne 0 -or $inp.entries -ne 1200){throw 'Input mismatch'}
if($delta.CB -ne 'UNRESOLVED' -or $delta.SC -ne 'UNRESOLVED' -or $delta.verifier_requests -ne 0){throw 'Scope mismatch'}
$missing=@()
foreach($rr in $req.requests){
 foreach($bf in @($rr.arguments,$rr.actual_return)){
  $p=Join-Path (Get-Location).Path $bf.path
  if((Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower() -ne $bf.sha256){$missing+=$bf.path}
 }
}
if($missing.Count -ne 0){throw 'Native receipt changed'}
$report=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');required_files=$required.Count;authors_actually_closed=3;native_issued=21;native_returned=21;owned_pending=0;reviewers=0;verifier_requests=0;input_aliases_unchanged=1200;input_mismatches=0;literal_native_receipt_hash_mismatches=0;CB='UNRESOLVED';SC='UNRESOLVED';independent_evidence='NOT_DISPATCHED / NOT_SUBMITTED / NOT_FORMALIZED';goal_status='NOT_QUERIED';backend_and_hidden_global_queues='UNKNOWN';safe_boundary='Researched joint real-wall/source gain remains unproved';files_over_archive_size=@(Get-ChildItem -LiteralPath $stage -Recurse -File|Where-Object Length -gt 1000000|ForEach-Object {$_.FullName.Substring($stage.Length+1)})}
$dest=Join-Path $stage 'records/SAFE_CLOSE_CHECK.json'
if(Test-Path -LiteralPath $dest){throw 'Safe check already exists'}
[IO.File]::WriteAllText($dest,($report|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$report|ConvertTo-Json -Depth 8

