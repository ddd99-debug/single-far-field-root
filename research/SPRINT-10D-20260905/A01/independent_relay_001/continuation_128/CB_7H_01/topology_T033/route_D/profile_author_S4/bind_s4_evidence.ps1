$ErrorActionPreference = 'Stop'
$workspace = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
$s4dir = Join-Path $workspace 'results\c018_topology\T033\route_D\profile_author_S4'
if ([IO.Path]::GetFullPath($PSScriptRoot) -ne [IO.Path]::GetFullPath($s4dir)) { throw 'Unexpected script directory' }
$encoding = [Text.UTF8Encoding]::new($false)
$timestamp = [DateTime]::UtcNow.ToString('o')
function Save-S4Json($name, $value) {
    [IO.File]::WriteAllText((Join-Path $s4dir $name), ($value | ConvertTo-Json -Depth 12), $encoding)
}
$sources = @(
    @('results/c018_topology/T033/input_binding/TASK.md','FULL','Author task; read before mathematics'),
    @('results/c018_topology/T033/route_D/fresnel_author_S2/001_EXACT_KERNEL_AND_FRESNEL_SOURCE.md','FULL','Exact finite operator and profile conventions'),
    @('results/c018_topology/T033/route_D/fresnel_author_S2/002_SOLVED_SOURCE_AND_POSITIVE_RADIUS_REALIZATION.md','FULL_REPAIRED_TRUNCATION','Initial combined output truncated inside section 6; lines 146-215 reread and filled that omission'),
    @('results/c018_topology/T033/route_D/M_FRESNEL_LOCAL_FIELD_004.md','FULL','Author mathematical source/cost context; no acceptance inherited'),
    @('results/c018_topology/T033/route_D/M_FRESNEL_COMMON_RADIATION_COST_005.md','FULL','Author source with its coefficient error preserved'),
    @('results/c018_topology/T033/route_D/M_FRESNEL_COMMON_RADIATION_COST_005_ERRATUM_001.md','FULL','Corrected coefficient checked by multiplication'),
    @('results/c018_topology/T033/route_D/second_author/D2_001_FULL_ARRAY_COERCIVITY.md','FULL','Trace-space and fixed-forward foundations only; axial mechanism not imported'),
    @('results/c018_topology/T033/route_D/second_author/D2_004_RADIATION_AND_EXACT_PAIR_TRANSFER.md','FULL','Full flux and reciprocity foundations; axial estimates not imported'),
    @('results/c018_topology/T033/route_D/M_FRESNEL_SHARED_CAP_ENDPOINT_002.md','FULL_NAVIGATION_ONLY','Used to distinguish old common-cap scope; no C033 proof read or acceptance inherited'),
    @('results/c018_topology/T033/route_D/M_FRESNEL_CONNECTION_SCOPE_001.md','SEARCH_ONLY','Targeted rg patterns only; no full-read claim or mathematical dependency'),
    @('.agents/skills/obtain-immediate-conclusions/SKILL.md','FULL','Applied locally with latest write/retry restrictions'),
    @('.agents/skills/direct-proving/SKILL.md','FULL','Applied locally with latest write/retry restrictions'),
    @('.agents/skills/construct-counterexamples/SKILL.md','FULL','Used for testing overstrong inferences, not a claim of a CB counterexample')
)
$records = foreach ($entry in $sources) {
    $sourcePath = [IO.Path]::GetFullPath((Join-Path $workspace $entry[0]))
    if (-not $sourcePath.StartsWith($workspace + '\', [StringComparison]::OrdinalIgnoreCase)) { throw 'Source escapes workspace' }
    [ordered]@{path=$entry[0]; scope=$entry[1]; use=$entry[2]; sha256=(Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant(); bytes=(Get-Item -LiteralPath $sourcePath).Length}
}
Save-S4Json 'READ_SCOPE.json' ([ordered]@{
    role='AUTHOR S4'; timestamp_utc=$timestamp; binding='Closeout digests of explicitly read sources; no pre/post source immutability audit claimed';
    files=@($records); visible_user_steers=@('Initial S4 real common/differential profile assignment','M intact-annulus endpoint proposal','M connected-root qualification','M slow differential-profile cost proposal and derivative-transfer caution');
    metadata_only=@('Tool name/schema discovery for memory/search; none called','Targeted rg file lists under T033 route_D and second_author');
    not_read=@('Current Q reviewer reports','C033 proof source','Root verdict as mathematical premise','Other native or hidden transcripts','Any file outside current generation workspace');
    source_status='AUTHOR_SOURCES_NOT_ACCEPTANCE'
})
Save-S4Json 'ROLE_REGISTRY.json' ([ordered]@{
    role='AUTHOR S4'; stage='T033/CB-7H-01'; problem_id='c018_topology/T033'; same_goal_reference='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611';
    RH_MODE='RETHLAS_ONLY'; model_requested='gpt-6-astra'; reasoning_effort_requested='ultra'; fork_context_requested=$false;
    request_settings_evidence='Visible human role instruction only; no spawn receipt or actual backend echo inspected'; backend='UNKNOWN'; actual_model_echo='UNKNOWN'; actual_effort_echo='UNKNOWN'; fast_service='UNKNOWN';
    history_visibility='Assigned task, explicit local mathematical sources and visible steering only'; role_kind='AUTHOR_NOT_REVIEWER'; descendants_created=0;
    owned_async_requests_pending=0; owned_child_contexts=0; unrelated_runtime_state='UNKNOWN_UNTOUCHED'; write_root=$s4dir;
    first_observed_utc='2026-10-08T00:39:42Z'; closeout_utc=$timestamp; status='RETURNING_NORMALLY_AT_RESEARCH_BOUNDARY'
})
Save-S4Json 'STATE_DELTA.json' ([ordered]@{
    terminal_verdict='CHECKPOINT'; report_tag='AUTHOR_RESEARCH'; canonical_changes=@(); other_files_modified=@();
    results=@('Exact finite paired first and second radius derivatives with all modes and physical weights','Actual-source common transverse derivative and nonlinear cost','Independent-profile radiation/source constraints','Fixed-R complete C1 positive-radius realization argument','Intact-annulus exact endpoint screen in disconnected scope','Slow differential-profile full radiation cost and positive-radius derivative transfer');
    acceptance='AUTHOR_ONLY'; independent_review='NOT_RUN'; verifier='NOT_SUBMITTED'; verifier_reason='No complete carrying CB/SC proof assembled; no module submitted as a terminal proof'; formalization='NOT_FORMALIZED';
    CB='UNRESOLVED'; SC='UNRESOLVED'; nonspherical_correction_input='NOT_CONSTRUCTED_OR_SUPPLIED';
    first_open_arrow='Concrete real nonspherical whole-wall/root correction with its complete source response, all-angle control and legal strong/multiscale geometry budget';
    exclusion_scope='Disconnected finite separated balls with intact complete paired concentric walls and radius gap less than pi/k; not profiled connected arrays when roots destroy the fluid shell';
    stop_reason='RESEARCH_BOUNDARY'; pending_owned_requests=@(); descendants=0; no_goal_pause_or_final_ready_by_leaf=$true; timestamp_utc=$timestamp
})
$event = [ordered]@{event='bounded_author_closeout'; utc=$timestamp; role='AUTHOR S4'; verdict='CHECKPOINT'; modules=@('001','002','003','004'); endpoint_scope='INTACT_DISCONNECTED_BALLS_ONLY'; connected_profile_root_coupling='UNPAID_NOT_EXCLUDED'; verifier='NOT_SUBMITTED'; pending_owned_requests=0; descendants=0; repairs=@('Clarified own-fluid annulus may lie in opponent solid without evaluating opponent field there','Used kappa=4S and delta_R<=1/(4S) on doubled profile intervals')}
[IO.File]::AppendAllText((Join-Path $s4dir 'EVENTS.jsonl'), (($event | ConvertTo-Json -Compress -Depth 6) + [Environment]::NewLine), $encoding)
$outputFiles = Get-ChildItem -LiteralPath $s4dir -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name
$digestLines = foreach ($file in $outputFiles) { (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $file.Name }
[IO.File]::WriteAllText((Join-Path $s4dir 'CHECKSUMS.sha256'), (($digestLines -join "`n") + "`n"), $encoding)
[ordered]@{status='BOUND'; utc=$timestamp; output_files=$outputFiles.Count; source_bindings=$records.Count; directory=$s4dir} | ConvertTo-Json -Compress
