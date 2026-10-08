$ErrorActionPreference='Stop'
$taskStage=[IO.Path]::GetFullPath((Join-Path (Get-Location).Path 'results/c018_topology/T034'))
$taskUtf8=[Text.UTF8Encoding]::new($false)
$taskChecksum=Join-Path $taskStage 'CHECKSUMS.sha256'
$taskFinal=Join-Path $taskStage 'FINAL_READY.json'
if ((Test-Path -LiteralPath $taskChecksum) -or (Test-Path -LiteralPath $taskFinal)) {throw 'Final seal is append-only and may be written only once'}
$taskRoles=Get-Content -LiteralPath (Join-Path $taskStage 'ROLE_REGISTRY.json') -Raw | ConvertFrom-Json
if (!$taskRoles.all_owned_roles_normally_closed -or $taskRoles.owned_current_roles_pending -ne 0 -or $taskRoles.current_service_requests_pending -ne 0) {throw 'Owned work is not safely closed'}
foreach ($taskRole in $taskRoles.roles) {
    $taskClose=Get-Content -LiteralPath (Join-Path $taskStage $taskRole.close_return_path) -Raw | ConvertFrom-Json
    if ($taskClose.previous_status.PSObject.Properties.Name -notcontains 'completed') {throw 'Actual completed close is missing'}
}
$taskLines=@()
foreach ($taskFile in Get-ChildItem -LiteralPath $taskStage -Recurse -File | Sort-Object FullName) {
    if ($taskFile.FullName -eq $taskChecksum -or $taskFile.FullName -eq $taskFinal) {continue}
    $taskRel=$taskFile.FullName.Substring($taskStage.Length+1).Replace('\','/')
    $taskHash=(Get-FileHash -LiteralPath $taskFile.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $taskLines+=($taskHash+'  '+$taskRel)
}
[IO.File]::WriteAllText($taskChecksum,($taskLines -join "`n")+"`n",$taskUtf8)
$taskVerified=0
foreach ($taskLine in Get-Content -LiteralPath $taskChecksum) {
    if ($taskLine -notmatch '^([0-9a-f]{64})  (.+)$') {throw 'Malformed stage checksum'}
    $taskExpected=$Matches[1];$taskRel=$Matches[2]
    $taskP=[IO.Path]::GetFullPath((Join-Path $taskStage $taskRel))
    if (!$taskP.StartsWith($taskStage+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) {throw 'Checksum target escapes current stage'}
    if ((Get-FileHash -LiteralPath $taskP -Algorithm SHA256).Hash.ToLowerInvariant() -ne $taskExpected) {throw ('Stage checksum mismatch: '+$taskRel)}
    $taskVerified++
}
$taskNow=(Get-Date).ToUniversalTime()
$taskT0=[DateTimeOffset]::Parse('2026-10-08T03:32:30Z')
$taskReady=[ordered]@{
    problem_id='c018_topology/T034';logical_stage='CB-POST-7H-01';native_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
    T0=$taskT0.ToString('o');hard_end='2026-10-08T06:32:30Z';sealed_utc=$taskNow.ToString('o');elapsed_seconds=[Math]::Round((([DateTimeOffset]$taskNow)-$taskT0).TotalSeconds,3)
    terminal_verdict='CHECKPOINT';evidence='AUTHOR_RESEARCH';safe_to_pause=$true;safe_scope='Current visible owned T034 work only; unknown legacy/global work untouched'
    authors_created=3;authors_observed_completed=3;authors_normally_closed=3;reviewers_created=0;owned_roles_pending=0
    service_requests_issued=0;service_requests_returned=0;service_requests_pending=0;fresh='NOT_SUBMITTED';review='NOT_DISPATCHED_NO_MATURE_USEFUL_RESPONSE_OBJECT';formalization='NOT_FORMALIZED'
    first_open_arrow='Actual complete same-source identities -> quantitatively favorable real whole-wall gain compared with the same strong geometry and full finite remainder budget'
    new_paid_step=$false;new_matching_state=$false;controlled_near_root=$false;protected_matching_range=$false;original_plane_endpoint=$false;CB='UNRESOLVED';SC='UNRESOLVED'
    stop_reason='RESEARCHED_MECHANISM_BOUNDARY_NOT_TIMEOUT_OR_QUOTA_EXHAUSTION';next_batch='NO_AUTOMATIC_CONTINUATION'
    goal_control='PAUSED_PER_ROOT_PRIOR_READBACK; ROOT_OWNS_FINAL_SUPPORTED_PAUSE_READBACK';goal_api_called=$false;git_publication_performed=$false
    requested_model='gpt-6-astra';requested_effort='ultra';backend='UNKNOWN';fast='FAST_UNCONFIRMED';global_queue='UNKNOWN_UNTOUCHED';legacy34478='UNKNOWN_UNTOUCHED'
    files_verified=$taskVerified;checksum_scope='All current files existing at seal except CHECKSUMS.sha256 and FINAL_READY.json; this marker binds the checksum file without a self-hash cycle'
    checksums_sha256=(Get-FileHash -LiteralPath $taskChecksum -Algorithm SHA256).Hash.ToLowerInvariant()
    result_sha256=(Get-FileHash -LiteralPath (Join-Path $taskStage 'RESULT.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    failure_object_sha256=(Get-FileHash -LiteralPath (Join-Path $taskStage 'ACTUAL_RESPONSE_AND_FAILURE.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    roles_sha256=(Get-FileHash -LiteralPath (Join-Path $taskStage 'ROLE_REGISTRY.json') -Algorithm SHA256).Hash.ToLowerInvariant()
    source_binding_sha256=(Get-FileHash -LiteralPath (Join-Path $taskStage 'SOURCE_BINDING.json') -Algorithm SHA256).Hash.ToLowerInvariant()
    local_only_inventory_sha256=(Get-FileHash -LiteralPath (Join-Path $taskStage 'LOCAL_ONLY_INVENTORY_001.json') -Algorithm SHA256).Hash.ToLowerInvariant()
}
[IO.File]::WriteAllText($taskFinal,($taskReady | ConvertTo-Json -Depth 12)+"`n",$taskUtf8)
$taskReadback=Get-Content -LiteralPath $taskFinal -Raw | ConvertFrom-Json
if (!$taskReadback.safe_to_pause -or $taskReadback.files_verified -ne $taskVerified) {throw 'Final marker readback mismatch'}
[ordered]@{final_ready_path=$taskFinal;final_ready_sha256=(Get-FileHash -LiteralPath $taskFinal -Algorithm SHA256).Hash.ToLowerInvariant();sealed_utc=$taskReadback.sealed_utc;files_verified=$taskVerified;safe_to_pause=$taskReadback.safe_to_pause;owned_roles_closed=3;reviewers=0;service_pending=0;verdict=$taskReadback.terminal_verdict} | ConvertTo-Json
