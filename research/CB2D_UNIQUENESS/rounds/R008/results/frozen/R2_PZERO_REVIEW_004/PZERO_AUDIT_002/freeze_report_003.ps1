$ErrorActionPreference='Stop'
$base=(Get-Location).Path
$dir=Join-Path $base 'results/R008_R2/PZERO_AUDIT_002'
function HashInfo([string]$p) {
    $a=[IO.Path]::GetFullPath((Join-Path $base $p))
    if (-not $a.StartsWith($base + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw "Outside cwd: $p" }
    [ordered]@{path=$p; sha256=(Get-FileHash -LiteralPath $a -Algorithm SHA256).Hash.ToLowerInvariant(); bytes=(Get-Item -LiteralPath $a).Length}
}
function NewJson([string]$name,$value) {
    $path=Join-Path $dir $name
    $stream=[IO.File]::Open($path,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
    try { $bytes=[Text.UTF8Encoding]::new($false).GetBytes(($value|ConvertTo-Json -Depth 30)+[Environment]::NewLine); $stream.Write($bytes,0,$bytes.Length) }
    finally { $stream.Dispose() }
    (Get-Item -LiteralPath $path).IsReadOnly=$true
}
$inputs=Get-Content -LiteralPath (Join-Path $dir 'INPUT_INTEGRITY_002.json') -Raw | ConvertFrom-Json -AsHashtable
$targetRows=@($inputs.packet_checks | Where-Object { $_.path -match '/(OPEN_P_ZERO_THEOREM_002|SINGULAR_REACH_RESIDUAL_002|ANTECEDENTS_AND_SCOPE_002)\.md
    $h=HashInfo $x.path
    if ($h.sha256 -ne $x.sha256 -or $h.bytes -ne $x.bytes) { throw "Target changed: $($x.path)" }
}
$names=@('FIRST_REPORT_002.md','REVIEW_SCOPE_002.md','INDEPENDENT_RECONSTRUCTION_002.md','RECONSTRUCTION_002_A.md','RECONSTRUCTION_002_B.md','RECONSTRUCTION_002_C.md','READ_LEDGER_002.json','DEPENDENCY_GRAPH.mmd')
$bound=@($names|ForEach-Object{HashInfo "results/R008_R2/PZERO_AUDIT_002/$_"})
$now=[DateTime]::UtcNow.ToString('o')
$binding=[ordered]@{
    kind='Immutable independent nonauthor audit binding for the new local PZERO object'
    frozen_at_utc=$now
    first_observed_this_subround_utc='2026-10-19T03:19:13Z'
    problem_id='cb2d/CB2D-R001-20261016'
    activation_id='CB2D-R008-20261019T012024Z-5719b519'
    RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
    user_declared_same_R2_context='01a151df-3308-7fa1-9114-e63c7c7387a2'
    goal_thread_id_from_existing_binding='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
    T0_utc='2026-10-19T01:20:24.343136Z'
    HARD_END_utc='2026-10-19T07:20:24.343136Z'
    clock_reset_or_extension=$false
    RH_MODE='AUDIT_RH'; uniqueness_mode='UNIQUENESS_ONLY'
    requested_model='gpt-6-astra'; requested_reasoning_effort='ultra'; backend_identity='UNKNOWN'
    role='Same native R2 independent nonauthor auditor'
    evidence='AUDIT_FINDING_ONLY'; terminal_verdict='CHECKPOINT'
    local_finding='No break found in the exact conditional open-P=0 full continuation chain or the independently recomputed residual identities.'
    first_open_arrow='Whole-interval original-source homogeneous control |bar P(t)| <= C integral_between |bar P| near a stationary zero, or equivalent uniqueness closure.'
    M='unproved; no original-mu class exclusion'
    N2='only conditional open-P=0 local continuation; complete N2 unproved'
    X2='not covered'
    original_problem='unproved; no whole blueprint or verification'
    reviewer_repair='none; expansion of supplied arguments only'
    source_targets=@($targetRows|ForEach-Object{HashInfo $_.path})
    frozen_artifacts=$bound
    control_inputs=@(
        (HashInfo 'input/PROJECT_BINDING.json'),
        (HashInfo 'input/RUN_CLOCK.json'),
        (HashInfo 'input/RESUMPTION_AUTHORIZATION_001.md'),
        (HashInfo 'input/NEXT_TASK.md')
    )
    older_MAIN001_scope='unchanged; original 61 archive entries checked unchanged, including frozen first report and addendum'
    old_first_report=(HashInfo 'results/R008_R2/FIRST_REPORT_001.md')
    independent_visibility='Original supplied sources, own actual complete earlier reads, expressly requested exact OLD reports only. No new other-reviewer result or author memory.'
    packet_memory_snapshots='byte hashes only, not text reads or inherited authority'
    complete_read_count=35
    current_complete_reads=22
    reused_own_complete_reads_with_unchanged_hash=13
    frozen_packet_byte_checks=76
    service_or_Lean_certification=$false
    external_search_or_services=$false
    new_model_or_subagent=$false
    Git_or_Goal_operation=$false
    original_round_closed=$false
    native_memory='Real same-problem native responses in native_returns; persistent records are not certification'
    followup_policy='Never overwrite these artifacts. Any later correction must use a new numbered addendum and binding.'
}
NewJson 'BINDING_002.json' $binding
foreach($name in $names) { (Get-Item -LiteralPath (Join-Path $dir $name)).IsReadOnly=$true }
[ordered]@{frozen_at_utc=$now;binding=(HashInfo 'results/R008_R2/PZERO_AUDIT_002/BINDING_002.json');first_report=$bound[0];readonly_files=$names.Count+1}|ConvertTo-Json -Depth 8


 })
if ($targetRows.Count -ne 3) { throw 'Expected exactly three full-path target records' }
foreach($x in $targetRows) {
    $h=HashInfo $x.path
    if ($h.sha256 -ne $x.sha256 -or $h.bytes -ne $x.bytes) { throw "Target changed: $($x.path)" }
}
$names=@('FIRST_REPORT_002.md','REVIEW_SCOPE_002.md','INDEPENDENT_RECONSTRUCTION_002.md','RECONSTRUCTION_002_A.md','RECONSTRUCTION_002_B.md','RECONSTRUCTION_002_C.md','READ_LEDGER_002.json','DEPENDENCY_GRAPH.mmd')
$bound=@($names|ForEach-Object{HashInfo "results/R008_R2/PZERO_AUDIT_002/$_"})
$now=[DateTime]::UtcNow.ToString('o')
$binding=[ordered]@{
    kind='Immutable independent nonauthor audit binding for the new local PZERO object'
    frozen_at_utc=$now
    first_observed_this_subround_utc='2026-10-19T03:19:13Z'
    problem_id='cb2d/CB2D-R001-20261016'
    activation_id='CB2D-R008-20261019T012024Z-5719b519'
    RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
    user_declared_same_R2_context='01a151df-3308-7fa1-9114-e63c7c7387a2'
    goal_thread_id_from_existing_binding='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
    T0_utc='2026-10-19T01:20:24.343136Z'
    HARD_END_utc='2026-10-19T07:20:24.343136Z'
    clock_reset_or_extension=$false
    RH_MODE='AUDIT_RH'; uniqueness_mode='UNIQUENESS_ONLY'
    requested_model='gpt-6-astra'; requested_reasoning_effort='ultra'; backend_identity='UNKNOWN'
    role='Same native R2 independent nonauthor auditor'
    evidence='AUDIT_FINDING_ONLY'; terminal_verdict='CHECKPOINT'
    local_finding='No break found in the exact conditional open-P=0 full continuation chain or the independently recomputed residual identities.'
    first_open_arrow='Whole-interval original-source homogeneous control |bar P(t)| <= C integral_between |bar P| near a stationary zero, or equivalent uniqueness closure.'
    M='unproved; no original-mu class exclusion'
    N2='only conditional open-P=0 local continuation; complete N2 unproved'
    X2='not covered'
    original_problem='unproved; no whole blueprint or verification'
    reviewer_repair='none; expansion of supplied arguments only'
    source_targets=@($inputs.explicit_user_targets|ForEach-Object{HashInfo $_.path})
    frozen_artifacts=$bound
    control_inputs=@(
        (HashInfo 'input/PROJECT_BINDING.json'),
        (HashInfo 'input/RUN_CLOCK.json'),
        (HashInfo 'input/RESUMPTION_AUTHORIZATION_001.md'),
        (HashInfo 'input/NEXT_TASK.md')
    )
    older_MAIN001_scope='unchanged; original 61 archive entries checked unchanged, including frozen first report and addendum'
    old_first_report=(HashInfo 'results/R008_R2/FIRST_REPORT_001.md')
    independent_visibility='Original supplied sources, own actual complete earlier reads, expressly requested exact OLD reports only. No new other-reviewer result or author memory.'
    packet_memory_snapshots='byte hashes only, not text reads or inherited authority'
    complete_read_count=35
    current_complete_reads=22
    reused_own_complete_reads_with_unchanged_hash=13
    frozen_packet_byte_checks=76
    service_or_Lean_certification=$false
    external_search_or_services=$false
    new_model_or_subagent=$false
    Git_or_Goal_operation=$false
    original_round_closed=$false
    native_memory='Real same-problem native responses in native_returns; persistent records are not certification'
    followup_policy='Never overwrite these artifacts. Any later correction must use a new numbered addendum and binding.'
}
NewJson 'BINDING_002.json' $binding
foreach($name in $names) { (Get-Item -LiteralPath (Join-Path $dir $name)).IsReadOnly=$true }
[ordered]@{frozen_at_utc=$now;binding=(HashInfo 'results/R008_R2/PZERO_AUDIT_002/BINDING_002.json');first_report=$bound[0];readonly_files=$names.Count+1}|ConvertTo-Json -Depth 8
