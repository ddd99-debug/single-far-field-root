$ErrorActionPreference = 'Stop'
$workspaceRoot = (Get-Location).Path
$authorRoot = Join-Path $workspaceRoot 'results/c018_topology/T019/authors/C'
if ([IO.Path]::GetFullPath($authorRoot) -ne [IO.Path]::GetFullPath($PSScriptRoot)) { throw 'Run from the authorized generation workspace' }
$utf8 = [Text.UTF8Encoding]::new($false)
function Write-NewUtf8([string]$leaf, [string]$value) {
    $path = Join-Path $authorRoot $leaf
    $stream = [IO.File]::Open($path, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
    try { $bytes=$utf8.GetBytes($value); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
$manifest = Get-Content -Raw -LiteralPath (Join-Path $workspaceRoot 'INPUT_MANIFEST_C114.json') | ConvertFrom-Json
$paths = @(
 'AGENTS.md', 'BOUNDARY_C114.json', 'INPUT_MANIFEST_C114.json',
 'data/c018_topology/T019.md', 'data/c018_topology/T019/refs/USER_TASK.md',
 '.agents/skills/direct-proving/SKILL.md', '.agents/skills/construct-counterexamples/SKILL.md', '.agents/skills/search-math-results/SKILL.md',
 'results/c018_topology/T019/EXACT_PLANE_PENCIL.md',
 'results/c018_topology/T019/prompt_lineage/001_received_steering.txt',
 'inputs/c114/C113/topology_T018/review_packet002/STATEMENT.md',
 'inputs/c114/C113/topology_T018/review_packet002/DEFINITIONS.md',
 'inputs/c114/C113/topology_T018/review_packet002/DEPENDENCIES.md',
 'inputs/c114/C113/topology_T018/review_packet002/PROOF.md',
 'inputs/c114/C113/topology_T018/review_packet002/dependencies/C111_STATEMENT.md',
 'inputs/c114/C113/topology_T018/review_packet002/dependencies/C111_PROOF.md',
 'inputs/c114/C113/topology_T018/review_packet002/dependencies/CENTER_FRAME_REPAIR_007.md',
 'inputs/c114/C113/topology_T018/review_packet002/dependencies/C095_central.tex',
 'inputs/c114/C113/topology_T018/review_packet002/dependencies/C095_infinite_inverse.tex',
 'inputs/c114/C113/topology_T018/review_packet002/dependencies/C105_PROOF.md',
 'inputs/c108/C105/PROOF.md', 'inputs/c108/C105/NONLINEAR_STEP_AND_BUDGET.md',
 'results/c018_topology/T019/lead/003_SOURCE_CYCLIC_TEST.md',
 'results/c018_topology/T019/lead/002_FLUX_RESERVE_SCOPE.md',
 'results/c018_topology/T019/authors/A/002_COMPLETE_REAL_PENCIL_AND_ANCHOR.md',
 'results/c018_topology/T019/authors/A/004_CENTER_SHEAR_AND_SIGNED_BLOCK.md',
 'results/c018_topology/T019/authors/B/PAIRED_OUTER_COLUMN_002.md',
 'results/c018_topology/T019/authors/B/UNELIMINATED_PRINCIPAL_003.md',
 'results/c018_topology/T019/authors/B/ACTUAL_HEAD_AND_HOSTILE_TESTS_004.md',
 'results/c018_topology/T019/prompt_lineage/006_actual_C.payload.json',
 'results/c018_topology/T019/prompt_lineage/009_author_C_steering.payload.json',
 'results/c018_topology/T019/prompt_lineage/010_author_C_steering_return.json'
)
$records = foreach ($relative in $paths) {
    $path=Join-Path $workspaceRoot $relative
    $item=Get-Item -LiteralPath $path
    $hash=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
    $expected=@($manifest.entries | Where-Object { $_.staged_path -eq $relative })
    [ordered]@{path=$relative;bytes=$item.Length;sha256=$hash;manifest_sha256=if($expected.Count){$expected[0].sha256}else{$null};manifest_match=if($expected.Count){$hash -eq $expected[0].sha256}else{$null};scope='Read scope detailed in READ_SCOPE.md; hash is closeout byte snapshot, not mathematical acceptance'}
}
$capturedUtc=[DateTime]::UtcNow.ToString('o')
Write-NewUtf8 'READ_BINDINGS.json' (([ordered]@{captured_utc=$capturedUtc;files=$records})|ConvertTo-Json -Depth 8)
$lineage=Join-Path $authorRoot 'request_lineage'
if(Test-Path -LiteralPath $lineage){throw 'Append-only lineage directory already exists'}
New-Item -ItemType Directory -Path $lineage | Out-Null
$copies = @(
 '006_actual_C.payload.json',
 '009_author_C_steering.payload.json',
 '010_author_C_steering_return.json'
)
$copyRecords=foreach($leaf in $copies){
    $src=Join-Path $workspaceRoot ('results/c018_topology/T019/prompt_lineage/'+$leaf)
    $dst=Join-Path $lineage $leaf
    $bytes=[IO.File]::ReadAllBytes($src)
    $stream=[IO.File]::Open($dst,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
    try{$stream.Write($bytes,0,$bytes.Length)}finally{$stream.Dispose()}
    $sh=(Get-FileHash -LiteralPath $src -Algorithm SHA256).Hash
    $dh=(Get-FileHash -LiteralPath $dst -Algorithm SHA256).Hash
    if($sh-ne$dh){throw 'Lineage byte mismatch'}
    [ordered]@{source=$src.Substring($workspaceRoot.Length+1).Replace('\','/');local='request_lineage/'+$leaf;sha256=$dh.ToLowerInvariant();exact_byte_copy=$true}
}
Write-NewUtf8 'REQUEST_RECORD.json' (([ordered]@{
 schema='C114-bounded-author-C-actual-requests-v1';
 captured_utc=$capturedUtc;
 first_observed_clock_utc='2026-10-05 09:34:03 UTC';
 T0='2026-10-05T09:14:18Z';
 role='AUTHOR_C';native_role_id='01a10b69-98b2-7640-8927-59d72a0e2007';
 model_requested='gpt-6-astra';reasoning_effort_requested='ultra';fork_context=$false;backend='UNKNOWN';
 role_id_evidence='Actual archived follow-up target; no model test performed';
 received_request_bindings=$copyRecords;
 received_followup_submission_id='01a10b71-554b-7133-9229-73a2810e3ebe';
 received_followup_send_utc='2026-10-05 09:42:19 UTC';
 inbound_send_actor='Lead; this author made no messaging call';
 actual_author_operations=@('workspace-only shell reads and path discovery','local skill reads','add-only mathematical artifact writes in author C directory','UTC clock reads','one tiny exact integer flux comparison with saved source/raw stdout','closeout byte hashes and exact inbound payload copies');
 model_requests_by_author=0;external_search_requests=0;memory_requests=0;verification_requests=0;doctor_requests=0;service_requests=0;descendant_requests=0;outbound_messages=0;
 prior_denials='Known from task only; no retry or bypass by this role';
 math_execution=@{script='exact_flux_check.ps1';stdout='exact_flux_check.stdout.json';exit_code=0;scope='912421 < 921600 only; no actual-anchor scattering computation'};
 failed_reads=@('Initial author C directory absent before creation','lead/002_CONSTANT_DIRECTION.md absent; correct 002_FLUX_RESERVE_SCOPE.md subsequently read');
 forbidden_operations_executed=0;pending_owned_requests=0;owned_children=0;global_queue='UNKNOWN';
 mathematical_service_status='NOT_SUBMITTED / NOT_EXECUTED / NO_MATHEMATICAL_VERDICT';
 complete_main_proof_assembled=$false;
 terminal_verdict='CHECKPOINT';
 FINAL_READY_written=$false
})|ConvertTo-Json -Depth 10)
Write-NewUtf8 'ROLE_REGISTRY.json' (([ordered]@{
 role='AUTHOR_C';role_id='01a10b69-98b2-7640-8927-59d72a0e2007';
 parent_same_topology_native='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';
 RH_MODE='RETHLAS_ONLY';history_visibility='HISTORY_AWARE';model='gpt-6-astra';reasoning_effort='ultra';fork_context=$false;backend='UNKNOWN';
 role_status='Bounded work complete at researched mechanism boundary; returning normally';
 descendants=@();reviewers=@();pending_requests=0;lead_or_root_actions_performed=$false
})|ConvertTo-Json -Depth 8)
[ordered]@{captured_utc=$capturedUtc;read_files=$records.Count;manifest_hash_mismatches=@($records|Where-Object{$_.manifest_match -eq $false}).Count;exact_inbound_copies=$copyRecords.Count;pending_owned_requests=0}|ConvertTo-Json
