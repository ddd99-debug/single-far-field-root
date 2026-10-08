$ErrorActionPreference='Stop'
$stageRoot=(Get-Location).Path
$authorDir=[IO.Path]::GetFullPath((Join-Path $stageRoot 'results/c018_topology/T036/authors/A'))
function Save-NewJson([string]$name, $value) {
  $target=[IO.Path]::GetFullPath((Join-Path $authorDir $name))
  if (-not $target.StartsWith($authorDir+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Outside author scope' }
  if (Test-Path -LiteralPath $target) { throw ('Immutable output exists: '+$name) }
  [IO.File]::WriteAllText($target,($value|ConvertTo-Json -Depth 30)+[Environment]::NewLine,[Text.UTF8Encoding]::new($false))
}
$readPaths=@(
  'data/c018_topology/T036.md',
  'data/c018_topology/T036.refs/TASK.md',
  'data/c018_topology/T036.refs/MANIFEST.json',
  'data/c018_topology/T036.refs/VERIFIED_INPUT_BINDING.json',
  'data/c018_topology/T036.refs/SOURCE_BINDINGS.json',
  'data/c018_topology/T036.refs/baseline_T035/RESULT.md',
  'data/c018_topology/T036.refs/baseline_T035/topology_T035/review_packet002/STATEMENT.md',
  'results/c018_topology/T036/ACTUAL_OBJECT_AND_SPACES.md',
  'results/c018_topology/T036/prompt_lineage/A_001_ARGS.json',
  'results/c018_topology/T036/prompt_lineage/A_001_RETURN.json',
  'results/c018_topology/T036/lead/M001_SEAM_AND_AVAILABILITY.md',
  'results/c018_topology/T036/lead/M002_ACTUAL_HANDOFF_AND_SOURCE_CORRECTION.md',
  'results/c018_topology/T036/lead/M003_COMPLETE_SEPARATOR_PRIOR_TEST.md',
  'results/c018_topology/T036/lead/M004_THREE_COPY_ACTUAL_TRACE_TEST.md',
  'results/c018_topology/T036/prompt_lineage/ROOT_STEER_001.md',
  'data/c018_topology/T028.refs/sources/10_C033_COMPLETE.md',
  '.agents/skills/obtain-immediate-conclusions/SKILL.md',
  '.agents/skills/construct-counterexamples/SKILL.md'
)
$reads=@(foreach($p in $readPaths) {
  $full=Join-Path $stageRoot $p
  [ordered]@{path=$p;bytes=(Get-Item -LiteralPath $full).Length;sha256=(Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant();read_scope='FULL';basis='Actual Get-Content output read in this author turn'}
})
$bindings=Get-Content -Raw 'data/c018_topology/T036.refs/SOURCE_BINDINGS.json'|ConvertFrom-Json
$checks=@(foreach($b in $bindings.required_baseline_sources) {
  $r=$reads|Where-Object {$_.path -eq $b.staged}
  [ordered]@{path=$b.staged;sha256_equal=($r.sha256 -eq $b.sha256);bytes_equal=($r.bytes -eq $b.bytes);immutable_commit_label=$b.immutable_commit;remote_access_by_this_author=$false}
})
$manifest=Get-Content -Raw 'data/c018_topology/T036.refs/MANIFEST.json'|ConvertFrom-Json
$taskRead=$reads|Where-Object {$_.path -eq 'data/c018_topology/T036.refs/TASK.md'}
$taskCheck=[ordered]@{sha256_equal=($taskRead.sha256 -eq $manifest.files[0].sha256);bytes_equal=($taskRead.bytes -eq $manifest.files[0].bytes)}
if (($checks|Where-Object {-not $_.sha256_equal -or -not $_.bytes_equal}).Count -gt 0 -or -not $taskCheck.sha256_equal -or -not $taskCheck.bytes_equal) { throw 'Binding mismatch' }
$now=[DateTime]::UtcNow.ToString('o')
Save-NewJson 'READ_SCOPE.json' ([ordered]@{recorded_at=$now;full_reads=$reads;baseline_checks=$checks;task_manifest_check=$taskCheck;navigation_only=@('results/c018_topology/T036/authors/C/READ_SCOPE.json (truncated metadata index, not carrying proof)','Targeted filename listing included unrelated T033 matches; their contents were not read');not_imported=@('T035 phase-certificate proof','C084 predecessor proof','C077 predecessor proof','Graph papers','Other author mathematical reports');external_retrieval='NOT_USED'})
$args=Get-Content -Raw 'results/c018_topology/T036/prompt_lineage/A_001_ARGS.json'|ConvertFrom-Json
$receipt=Get-Content -Raw 'results/c018_topology/T036/prompt_lineage/A_001_RETURN.json'|ConvertFrom-Json
Save-NewJson 'ROLE_REGISTRY.json' ([ordered]@{role='AUTHOR A';not_final_reviewer=$true;agent_id=$receipt.return.agent_id;nickname=$receipt.return.nickname;dispatch_started=$receipt.started;requested_model=$args.model;requested_reasoning_effort=$args.reasoning_effort;fork_context=$args.fork_context;backend='UNKNOWN';RH_MODE='RETHLAS_ONLY';history_visibility='Current task, required baselines, explicitly supplied lead notes and exact C033 source; no other author proof used';descendants=@();pending_owned_requests=@();verification_service='NOT_SUBMITTED';final_nonauthor_review='NOT_REQUESTED';lean='NOT_FORMALIZED';write_scope='results/c018_topology/T036/authors/A';current_status='ASSIGNMENT_COMPLETE_READY_TO_RETURN';stage_goal_operation='NONE'})
Save-NewJson 'STATE_DELTA.json' ([ordered]@{schema='author-local-state-delta-v1';recorded_at=$now;problem_id='c018_topology/T036';verdict='CHECKPOINT';control_state_modified=$false;CB='UNRESOLVED';SC='UNRESOLVED';matched_state_obtained=$false;new_carrying_theorem=$false;classification='OLD_APPLICATION_AND_RESEARCHED_MECHANISM_BOUNDARY';strongest_evidence='A005 full actual cap-trace independence plus exact inner-aperture availability and source-normal cancellation test';scope_correction='A006 reconstructs the C033 flat secondary-sheet obstruction; no new sphere theorem';first_open_arrow='Produce an actual source-correlated full Cauchy passage and exit preserving fixed p and complete exterior output on a distinct lawful CB target';verification='NOT_SUBMITTED';independent_acceptance='NONE';canonical_promotion='NONE';global_novelty='UNKNOWN';no_new_batch=$true})
$events=@(
  [ordered]@{event='first_actual_check';artifact='FIRST_CHECK_001.md';summary='Actual sphere fold requires zero complete normal defect, not just zero values'},
  [ordered]@{event='source_scope_repaired';artifact='NONSEPARABLE_BOUNDARY.md';summary='Bounded row sums unrestricted; global source/output and both traces remain required'},
  [ordered]@{event='hidden_component_realized';artifact='PROOF.md';summary='Exact smooth cups have connected own exteriors and hidden common ball'},
  [ordered]@{event='three_copy_followup_complete';artifact='THREE_COPY_FOLLOWTHROUGH_005.md';summary='Full actual trace independence and one-survivor aperture pattern paid'},
  [ordered]@{event='old_scope_reconstructed';artifact='FLAT_CONTACT_COUNTERCHECK_006.md';summary='Full C033 local source read; true inward secondary sheet makes cup failure OLD_APPLICATION'},
  [ordered]@{event='nonseparable_substitute_not_constructed';artifact='NONSEPARABLE_BOUNDARY.md';summary='No new actual source input beyond full normal/exit matching'},
  [ordered]@{event='author_return_ready';artifact='RESULT.md';summary='Finite assignment complete; no owned pending requests; main stage remains unresolved'}
)
$eventsPath=Join-Path $authorDir 'EVENTS.jsonl'
if (Test-Path -LiteralPath $eventsPath) { throw 'Events already exist' }
[IO.File]::WriteAllLines($eventsPath,@($events|ForEach-Object {$_|ConvertTo-Json -Depth 10 -Compress}),[Text.UTF8Encoding]::new($false))
$ownFiles=Get-ChildItem -LiteralPath $authorDir -File | Sort-Object Name
$checksumLines=@($ownFiles|ForEach-Object {((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant())+'  '+$_.Name})
$checksumPath=Join-Path $authorDir 'CHECKSUMS.sha256'
if (Test-Path -LiteralPath $checksumPath) { throw 'Checksum output exists' }
[IO.File]::WriteAllLines($checksumPath,$checksumLines,[Text.UTF8Encoding]::new($false))
[ordered]@{recorded_at=$now;all_baseline_and_task_bindings_match=$true;full_source_read_count=$reads.Count;bound_author_file_count=$ownFiles.Count;pending_owned_requests=0;mathematical_computation='ANALYTIC_ONLY';binding_status='SUCCESS'}|ConvertTo-Json -Depth 5
