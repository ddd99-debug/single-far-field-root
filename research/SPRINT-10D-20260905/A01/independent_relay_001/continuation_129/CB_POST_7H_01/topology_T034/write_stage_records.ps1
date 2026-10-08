$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$taskStage = Join-Path $taskWorkspace 'results/c018_topology/T034'
$taskEncoding = [Text.UTF8Encoding]::new($false)
function Write-NewTaskJson([string]$Name, $Value) {
    $taskPath = Join-Path $taskStage $Name
    if (Test-Path -LiteralPath $taskPath) { throw "Append-only destination exists: $Name" }
    [IO.File]::WriteAllText($taskPath, ($Value | ConvertTo-Json -Depth 40) + "`n", $taskEncoding)
}
function TaskHash([string]$Path) { (Get-FileHash -LiteralPath $Path -Algorithm SHA256).Hash.ToLowerInvariant() }
$taskNow = (Get-Date).ToUniversalTime().ToString('o')
$taskRoleRows = @()
foreach ($taskRole in @('A','B','C')) {
    $taskPrefix = Join-Path $taskStage ('prompt_lineage/' + $taskRole)
    $taskSpawn = Get-Content -LiteralPath ($taskPrefix+'_spawn_args.json') -Raw | ConvertFrom-Json
    $taskReturn = Get-Content -LiteralPath ($taskPrefix+'_spawn_return.json') -Raw | ConvertFrom-Json
    $taskWait = Get-Content -LiteralPath ($taskPrefix+'_wait001_return.json') -Raw | ConvertFrom-Json
    $taskClose = Get-Content -LiteralPath ($taskPrefix+'_close001_return.json') -Raw | ConvertFrom-Json
    if ($taskSpawn.model -ne 'gpt-6-astra' -or $taskSpawn.reasoning_effort -ne 'ultra' -or $taskSpawn.fork_context -ne $false) { throw 'Request pair/fork mismatch' }
    if ($taskClose.previous_status.PSObject.Properties.Name -notcontains 'completed') { throw 'Role not normally completed at close' }
    $taskWaitStatus = $taskWait.status.PSObject.Properties[$taskReturn.agent_id].Value
    if ($taskWaitStatus.PSObject.Properties.Name -notcontains 'completed') { throw 'Completion observation missing' }
    $taskRoleRows += [ordered]@{
        role=$taskRole; kind='AUTHOR'; native_uuid=$taskReturn.agent_id; nickname=$taskReturn.nickname
        requested_model=$taskSpawn.model; requested_effort=$taskSpawn.reasoning_effort; fork_context=$taskSpawn.fork_context
        actual_backend='UNKNOWN'; fast='FAST_UNCONFIRMED'; descendants_reported=0
        final_status='COMPLETED_THEN_NORMALLY_CLOSED'; previous_status_at_close='completed'
        spawn_args_path='prompt_lineage/'+$taskRole+'_spawn_args.json'; spawn_args_sha256=(TaskHash ($taskPrefix+'_spawn_args.json'))
        spawn_return_path='prompt_lineage/'+$taskRole+'_spawn_return.json'; spawn_return_sha256=(TaskHash ($taskPrefix+'_spawn_return.json'))
        final_message_return_path='prompt_lineage/'+$taskRole+'_wait001_return.json'; final_message_return_sha256=(TaskHash ($taskPrefix+'_wait001_return.json'))
        close_return_path='prompt_lineage/'+$taskRole+'_close001_return.json'; close_return_sha256=(TaskHash ($taskPrefix+'_close001_return.json'))
        request_file_created_utc=(Get-Item -LiteralPath ($taskPrefix+'_spawn_args.json')).CreationTimeUtc.ToString('o')
        return_file_created_utc=(Get-Item -LiteralPath ($taskPrefix+'_spawn_return.json')).CreationTimeUtc.ToString('o')
        time_scope='Observed file times, not claimed exact backend request/execution timestamps; original native arguments and returns are preserved.'
    }
}
Write-NewTaskJson 'ROLE_REGISTRY.json' ([ordered]@{
    problem_id='c018_topology/T034'; recorded_utc=$taskNow; roles=$taskRoleRows
    authors_created=3; reviewers_created=0; visible_peak_including_lead=4
    peak_is_platform_hard_limit=$false; owned_current_roles_pending=0; all_owned_roles_normally_closed=$true
    current_service_requests_issued=0; current_service_requests_returned=0; current_service_requests_pending=0
    hidden_backend_requests='UNKNOWN'; global_queue='UNKNOWN_UNTOUCHED'; legacy34478='UNKNOWN_UNTOUCHED'
})
$taskRequests=@()
foreach ($taskArgFile in Get-ChildItem -LiteralPath (Join-Path $taskStage 'prompt_lineage') -Filter '*_args.json' -File | Sort-Object Name) {
    $taskReturnPath=$taskArgFile.FullName.Replace('_args.json','_return.json')
    if (!(Test-Path -LiteralPath $taskReturnPath)) { throw ('Missing actual return: '+$taskArgFile.Name) }
    $taskRequests += [ordered]@{args_path='prompt_lineage/'+$taskArgFile.Name; args_sha256=(TaskHash $taskArgFile.FullName); return_path='prompt_lineage/'+[IO.Path]::GetFileName($taskReturnPath); return_sha256=(TaskHash $taskReturnPath)}
}
Write-NewTaskJson 'REQUEST_RECORD.json' ([ordered]@{recorded_utc=$taskNow; records=$taskRequests; scope='Exact saved visible native argument/return files; no hidden transcript export'; reviews='NOT_DISPATCHED_NO_MATURE_USEFUL_RESPONSE_OBJECT'; fresh='NOT_SUBMITTED_KNOWN_DENIAL_NOT_RETRIED'})
$taskSourceSpec=@(
 @('data/c018_topology/T034.md','FULL','current authority'),
 @('data/c018_topology/T034.refs/USER_TASK.md','FULL','exact user task'),
 @('data/c018_topology/T034.refs/INPUT_MANIFEST.json','FULL','byte metadata, not truth'),
 @('data/c018_topology/T034.refs/INPUT_READ_RECEIPT.json','FULL','ROOT supplied receipt, not M remote action'),
 @('data/c018_topology/T034.refs/ROOT_MAIN_DISPATCH.md','FULL','current finite role/lifecycle authority'),
 @('data/c018_topology/T034.refs/BASELINE_ROOT_RESULT.md','FULL','historical scoped outcome'),
 @('data/c018_topology/T034.refs/BASELINE_ROOT_TIMING.md','FULL','historical timing correction'),
 @('data/c018_topology/T034.refs/BASELINE_ROOT_RESUME.md','FULL','historical final updates'),
 @('results/c018_topology/T033/RESULT.md','FULL','baseline disposition'),
 @('results/c018_topology/T033/REVIEW_COVERAGE.md','FULL','historical review scope, not new premise'),
 @('results/c018_topology/T033/BRIDGE_MAP.md','FULL','prior route scope'),
 @('results/c018_topology/T033/ACTUAL_STATE_DELTA.md','FULL','old finite descent retained'),
 @('results/c018_topology/T033/final_candidate002/STATEMENT.md','FULL','exact old scoped statement'),
 @('results/c018_topology/T033/final_candidate002/READ_ORDER_AND_SCOPE.md','FULL','old dependency scope'),
 @('results/c018_topology/T033/final_candidate002/PROOF_S_SOURCE_CHAIN.md','FULL','method/source ancestry reconstructed'),
 @('results/c018_topology/T033/final_candidate002/PROOF_S_MOMENT.md','FULL','comparison only; sphere sign not transplanted'),
 @('results/c018_topology/T033/final_candidate002/DEP_C090_C091.md','PARTIAL','FULL C090 statement/proof lines223-end; C091 preceding proof UNREAD; necessary output truncation repaired'),
 @('results/c018_topology/T025/review_packet005/STATEMENT_A.md','FULL','actual prolate scope'),
 @('results/c018_topology/T025/review_packet005/PROOF_A.md','FULL','actual source/radial/forward chain'),
 @('results/c018_topology/T025/review_packet005/ENDPOINT_DETAIL_A.md','FULL','all-degree endpoint bounds'),
 @('results/c018_topology/T025/review_packet005/DEPENDENCIES_AND_DELTA_A.md','FULL','scope and ancestry')
)
$taskSources=@()
foreach ($taskS in $taskSourceSpec) {
    $taskP=Join-Path $taskWorkspace $taskS[0]
    $taskSources += [ordered]@{path=$taskS[0];bytes=(Get-Item -LiteralPath $taskP).Length;sha256=(TaskHash $taskP);semantic_read_scope=$taskS[1];use=$taskS[2]}
}
Write-NewTaskJson 'SOURCE_BINDING.json' ([ordered]@{recorded_utc=$taskNow;hash_timing='Observed after semantic reads; not invented hash-at-read receipts';source_truth='No hash or prior verdict is a mathematical premise';files=$taskSources})
$taskInputChecks=@()
foreach ($taskName in @('USER_TASK.md','INPUT_MANIFEST.json','INPUT_READ_RECEIPT.json','ROOT_MAIN_DISPATCH.md')) {
    $taskSrc=Join-Path $taskWorkspace ('data/c018_topology/T034.refs/'+$taskName)
    $taskCopy=Join-Path $taskStage ('input_binding/'+$taskName)
    $taskEqual=(TaskHash $taskSrc) -eq (TaskHash $taskCopy)
    if (!$taskEqual) { throw ('Input copy mismatch: '+$taskName) }
    $taskInputChecks += [ordered]@{file=$taskName;equal=$taskEqual;sha256=(TaskHash $taskCopy)}
}
if ((TaskHash (Join-Path $taskStage 'input_binding/USER_TASK.md')) -ne '529ea0b8d03a65184827b4ce3049ae50308240b16612a50049217561895cb62c') { throw 'Fixed task SHA mismatch' }
$taskChildChecks=@()
foreach ($taskRole in @('A','B','C')) {
    $taskChild=Join-Path $taskStage ('authors/'+$taskRole)
    $taskCount=0
    foreach ($taskLine in Get-Content -LiteralPath (Join-Path $taskChild 'CHECKSUMS.sha256')) {
        if ([string]::IsNullOrWhiteSpace($taskLine)) {continue}
        if ($taskLine -notmatch '^([0-9a-fA-F]{64})\s+(.+)$') {throw 'Malformed child checksum'}
        $taskExpected=$Matches[1].ToLowerInvariant(); $taskRelative=$Matches[2]
        $taskChildPath=[IO.Path]::GetFullPath((Join-Path $taskChild $taskRelative))
        if (!$taskChildPath.StartsWith($taskChild+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) {throw 'Child checksum path escapes directory'}
        if ((TaskHash $taskChildPath) -ne $taskExpected) {throw ('Child hash mismatch: '+$taskRole+'/'+$taskRelative)}
        $taskCount++
    }
    $taskChildChecks += [ordered]@{role=$taskRole;files_verified=$taskCount;all_listed_hashes_match=$true}
}
Write-NewTaskJson 'INTEGRITY_PRESEAL.json' ([ordered]@{recorded_utc=$taskNow;input_copies=$taskInputChecks;child_files=$taskChildChecks;native_completion_and_close_receipts_checked=$true;old_sources_written=$false;scope='File/receipt integrity only, not proof verification'})
Write-NewTaskJson 'LOCAL_ONLY_INVENTORY_001.json' ([ordered]@{recorded_utc=$taskNow;scope='Persisted files in current T034 only';files=@();explanation='No public body download succeeded; no raw private item/session stream, hidden instructions, credentials or account/config body exported. Existing runtime/public tool streams were not copied. Empty list does not describe all historical workspace/runtime storage.'})
Write-NewTaskJson 'SESSION_AND_EXECUTION.json' ([ordered]@{
 problem_id='c018_topology/T034';logical_stage='CB-POST-7H-01';native_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';goal_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
 goal_control='PAUSED_PER_ROOT_SUPPORTED_READBACK';goal_api_called_by_M=$false;goal_resume_claim=$false;finite_turn='SAME_SUPPORTED_CONTEXT; main return pending FINAL_READY'
 RH_MODE='RETHLAS_ONLY';history='HISTORY_AWARE_TARGETED';task_commit='3038d490001286b22a79a3d24d6a7ea027fddedd';baseline='b745d6a2764287594f39b27269f88a81f9a5359c'
 T0='2026-10-08T03:32:30Z';first_convergence='2026-10-08T04:22:30Z';preferred_math_return='2026-10-08T05:42:30Z';hard_end='2026-10-08T06:32:30Z';recorded_utc=$taskNow
 usage_source='ROOT visible shared-account observations only';usage_start_percent=79;usage_035751_percent=79;latest_visible_percent=80;latest_sample_utc='NOT_SPECIFIED_IN_ROOT_UPDATE003';stop_new_dispatch_percent=85;hard_cap_percent=87;exact_task_billing='UNKNOWN';quota_exhaustion_claim=$false
 requested_model='gpt-6-astra';requested_effort='ultra';backend='UNKNOWN';fast='FAST_UNCONFIRMED';visible_peak_including_M=4;platform_hard_limit_claim=$false
 mathematical_numerical_solves=0;new_float_scattering=0;new_services=0;denied_memory_search_fresh_retries=0;reviewers_created=0;stop_reason='RESEARCHED_SOURCE_SIGN_AND_COST_BOUNDARY';next_batch='NOT_AUTOMATICALLY_AUTHORIZED'
})
Write-NewTaskJson 'STATE_DELTA.json' ([ordered]@{
 problem_id='c018_topology/T034';terminal_verdict='CHECKPOINT';evidence='AUTHOR_RESEARCH';carrying_new_response_theorem_adopted=$false
 correctness='Analytic author derivations and lead reconstruction, no independent current acceptance';targeted_novelty='Scoped actual prolate source checks relative to read T025/T033; ordinary forward and translation methods reuse; world/corpus priority UNKNOWN'
 actual_new_paid_step=$false;exact_matching_state=$false;controlled_nondiagonal_near_root=$false;protected_matching_range=$false;original_plane_endpoint=$false
 supporting_upper_cost_improvement='Exact transverse quartic upper bound coefficient3/8 versus crude1, but favorable correlation unsigned';old_T033_S3_finite_descent='PRESERVED_AT_ORIGINAL_SCOPE'
 CB='UNRESOLVED';SC='UNRESOLVED';first_open_arrow='Actual complete same-source identities -> quantitatively favorable real whole-wall gain compared with the same strong geometry and finite remainder budget'
 decision='Freeze this researched expansion; no automatic continuation; later explicit discovery may target actual low/off-diagonal source phase with full cost'
 review='NOT_DISPATCHED_NO_MATURE_USEFUL_RESPONSE_OBJECT';fresh='NOT_SUBMITTED';formalization='NOT_FORMALIZED';owned_roles_all_closed=$true;owned_service_pending=0;global_hidden_queue='UNKNOWN_UNTOUCHED';legacy34478='UNKNOWN_UNTOUCHED';canonical_promotion=$false
})
[ordered]@{recorded_utc=$taskNow;roles=$taskRoleRows.Count;native_argument_return_pairs=$taskRequests.Count;source_bindings=$taskSources.Count;input_checks=$taskInputChecks;child_checks=$taskChildChecks;stage_records_created=$true} | ConvertTo-Json -Depth 8
