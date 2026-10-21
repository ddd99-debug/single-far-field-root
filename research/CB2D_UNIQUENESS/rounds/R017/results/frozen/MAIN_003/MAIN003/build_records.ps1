$ErrorActionPreference = 'Stop'
$workspace = [IO.Path]::GetFullPath((Get-Location).Path)
$out = Join-Path $workspace 'results/cb2d/CB2D-R001-20261016/MAIN003'
$entries = [Collections.Generic.List[object]]::new()
function Local-Path([string]$relative) {
    $p = [IO.Path]::GetFullPath((Join-Path $workspace $relative))
    if (-not $p.StartsWith($workspace + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $relative" }
    return $p
}
function Add-Read([string]$relative,[string]$scope,[string]$kind,[string]$use,[string]$prior='') {
    $p = Local-Path $relative
    $entry = [ordered]@{
        path=$relative; sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()
        bytes=(Get-Item -LiteralPath $p).Length; scope=$scope; reading_kind=$kind
        dependency_use=$use; prior_evidence=$prior; execution='NONE; byte checks do not execute source'
    }
    $entries.Add($entry)
}
$priorLedgerPath = 'results/cb2d/CB2D-R001-20261016/MAIN002/READ_LEDGER.json'
$prior = Get-Content -LiteralPath (Local-Path $priorLedgerPath) -Raw | ConvertFrom-Json
function Reuse([string]$relative,[string]$use) {
    $old = @($prior.entries | Where-Object { $_.path -eq $relative })
    if ($old.Count -ne 1) { throw "Prior ledger entry missing/ambiguous: $relative" }
    $hash = (Get-FileHash -LiteralPath (Local-Path $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($hash -ne $old[0].sha256) { throw "Cannot reuse changed bytes: $relative" }
    Add-Read $relative ("PRIOR scope: " + $old[0].scope + "; no new full reading") 'VERIFIED_SAME_SESSION_READ_REUSE' $use ($priorLedgerPath + '; sha256 c93778674d4dd17e27623b6540137edde5ad3365c20dce2a1664db3268c9c191')
}
Add-Read 'input/RUN_CLOCK.json' 'FULL' 'CURRENT_FULL' 'Original R017 clock; no reset'
Add-Read 'input/PROJECT_BINDING.json' 'FULL' 'CURRENT_FULL' 'Supplied same main/problem/activation binding; no live Goal/control claim'
Add-Read 'AGENTS.md' 'Current final 26 lines read; prior complete MAIN001 reading reused by hash' 'PARTIAL_PLUS_PRIOR_REUSE' 'Current fixed-file/no-spawn/no-memory override' 'READ_LEDGER_001.json entry AGENTS.md, complete prior read'
Add-Read 'data/cb2d/CB2D-R001-20261016.md' 'FULL 60 lines' 'CURRENT_FULL' 'Exact original physical statement; dual-track changes direction only'
Reuse 'input/TASK.md' 'Current target, stage and scope contract'
Reuse 'input/MATH_TARGETS.md' 'Complete-kernel and source endpoint definitions'
Reuse 'input/USER_REQUEST.md' 'Current dual-track authority'
Add-Read '.agents/skills/identify-key-failures/SKILL.md' 'FULL' 'CURRENT_FULL' 'Failure synthesis; memory operations overridden by explicit fixed-file contract'

$pbase='input/inbox/ADJUDICATION_001/P_002/P002/'
Add-Read ($pbase+'PERSONAL_DERIVATION.md') 'FULL 366 lines; full untruncated carrying-body read' 'CURRENT_FULL' 'Conjugated-square identity, actual pressure, large-weight scope, full outgoing derivative cap, body terms'
foreach($name in @('RESULT.md','AUTHOR_SELF_CHECK.md','FAILURES_AND_SOURCES.json','READ_LEDGER.md')) {
    Add-Read ($pbase+$name) 'FULL' 'CURRENT_FULL' 'Author claim, failure or evidence scope; no independent acceptance by label'
}
Add-Read ($pbase+'MANIFEST.json') 'FULL metadata; file entries parsed and hashes checked' 'METADATA_ONLY' 'Bound author bytes; checker/source files not thereby read or executed'
Add-Read ($pbase+'READ_LEDGER.json') 'Whole JSON byte-bound only; not semantically read this stage' 'HASH_ONLY' 'No claim to repeat the source readings named in P ledger'

$rbase='input/inbox/ADJUDICATION_001/R_003/R003/'
Add-Read ($rbase+'CHALLENGE.md') 'FULL; initial combined display truncation repaired by ranges 1-160 and 161-end' 'CURRENT_FULL' 'Actual full scoped reconstruction and nonleading allocation challenge'
foreach($name in @('FIRST_REPORT.md','AUTHOR_ADDENDUM.md','RESULT.md','REVIEW_MATRIX.md','TARGET_HASHES.json','FIRST_REPORT_FREEZE.json','FAILURE_RECORD.json','STATE_DELTA.json','READ_LEDGER.json')) {
    Add-Read ($rbase+$name) 'FULL' 'CURRENT_FULL' 'Immutable first report, exact review/provenance scope, or separately authored one-obstacle proof; no inherited self-acceptance'
}
Add-Read ($rbase+'MANIFEST.json') 'Metadata read; all entries parsed/verified; truncated display repaired for final entries' 'METADATA_ONLY' 'Exact frozen byte binding only'
foreach($role in @('P_002','R_003')) {
    Add-Read ("input/inbox/ADJUDICATION_001/$role/FROZEN_MANIFEST.json") 'Header displayed; complete file-entry table parsed for hash/size comparisons; origin source path not followed' 'METADATA_ONLY' '90 total received files byte-checked; no reading claim for all payloads'
}
foreach($name in @('SOURCE_VERSION_HISTORY.md','SOURCES.md','EVENTS.md')) {
    Add-Read ("input/inbox/ADJUDICATION_001/$name") 'FULL' 'CURRENT_FULL' 'C provenance and actual author execution scope, including reconstructed historical sources'
}
Add-Read 'data/cb2d/CB2D-R001-20261016.refs/R001_ERRATA.md' 'FULL 10 lines' 'CURRENT_FULL' 'Exact attribution correction; no new contact-theorem dependency'
Reuse 'data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md' 'Original complete source/Green/radiation normalization; unrelated theorems not newly accepted'
Add-Read 'results/cb2d/CB2D-R001-20261016/PERSONAL_DERIVATION_001.md' 'Current lines 1-55; complete prior authorship/reading reused by exact hash' 'PARTIAL_PLUS_PRIOR_REUSE' 'Attribution description; source, optical and finite-dilation proof' 'MAIN001 complete authored body; MAIN002 prior ledger same hash'
Add-Read 'results/cb2d/CB2D-R001-20261016/MAIN002/PERSONAL_DERIVATION.md' 'Current lines 38-227 and 264-358; complete prior authorship/reading reused by exact hash' 'PARTIAL_PLUS_PRIOR_REUSE' 'Translation/contact, both source updates, exact mass/optical closure' 'MAIN002 complete authored body and frozen manifest'
Add-Read 'results/cb2d/CB2D-R001-20261016/READ_LEDGER_001.json' 'First 32 lines read; remaining entries metadata only' 'PARTIAL_METADATA' 'Prior full reading provenance; not a new read of indexed proofs'
Add-Read $priorLedgerPath 'First 75 lines plus selected proof/source/review entries; whole JSON parsed administratively' 'PARTIAL_METADATA' 'Current reuse requires identical hash; source read scopes not inflated'
foreach($relative in @(
 'input/inbox/CONFLUENCE_001/P_001/P001/PERSONAL_DERIVATION.md',
 'input/inbox/CONFLUENCE_001/C_001/C001/PERSONAL_DERIVATION.md',
 'input/inbox/CONFLUENCE_001/C_001/C001/NUMERICAL_EVIDENCE.md',
 'input/inbox/CONFLUENCE_001/C_001/C001/NUMERICAL_SUMMARY.json',
 'input/inbox/CONFLUENCE_001/R_001/R001/PERSONAL_DERIVATION.md',
 'input/inbox/CONFLUENCE_001/R002/TARGETED_REVIEW.md',
 'input/inbox/CONFLUENCE_001/R002/FIRST_REPORT.md',
 'input/inbox/CONFLUENCE_001/COORDINATOR_ANTIPODAL_SCREEN_001.md',
 'input/inbox/CONFLUENCE_001/R002_INTERFACE_CHECK.md'
)) { Reuse $relative 'Prior exact carrying formula/provenance/scope reused; no new whole-body reading or expanded acceptance' }

$recorded=(Get-Date -AsUTC -Format o)
$ledger=[ordered]@{
    stage='R017_MAIN003'; recorded_utc=$recorded; problem_id='cb2d/CB2D-R001-20261016'
    rule='FULL means actual body read. Hash/manifest acquisition is not proof reading. Prior scopes retain exact identity.'
    current_external_sources_imported=@(); code_or_source_replays=0; entries=$entries.ToArray()
    current_tool_failure='P002/SELF_CHECK.md PATH_NOT_FOUND; actual AUTHOR_SELF_CHECK.md then read fully'
    current_output_truncations='Repaired for full carrying bodies. Administrative metadata was also parsed and not promoted to proof reads.'
}
$state=[ordered]@{
    stage='R017_MAIN003'; recorded_utc=$recorded
    problem_id='cb2d/CB2D-R001-20261016'; native_main='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
    activation_id='CB2D-R017-20261021T073820Z-74452e8e'; RH_MODE='RETHLAS_ONLY'; mode='TERMINAL_DUAL_TRACK'
    requested_model='gpt-6-astra'; requested_effort='ultra'; backend_weights='UNKNOWN'
    T0_utc='2026-10-21T07:38:20Z'; hard_end_utc='2026-10-21T13:38:20Z'; stage_target_utc='2026-10-21T10:30:00Z'
    verdict='CHECKPOINT'; classification='D'; new_individual_pair_exclusions=0
    new_mathematical_content=@(
      'Personal reconstruction of R003 single-obstacle commutator with both original source sheets and complete incident/radiation caps; author-level only',
      'Explicit full unmatched pressure remainder E_tau(T,Lambda_out T), preserving tangential transport and all original-source cross terms; author reconstruction',
      'Cross-check of both actual density updates with old exact finite mass/optical closure; no new exclusion'
    )
    accepted_scoped_evidence=@(
      'One R003 nonauthor analytical reconstruction of exact MAIN002 claims and specified MAIN001/P001 ranges; AUDIT_FINDING_ONLY',
      'One R003 nonauthor analytical reconstruction of P002 sections 3-8; finite weights conditional, only eventual large weights universally compatible for nested actual sources',
      'Prior one R002 narrow antipodal geometric exclusion remains unchanged'
    )
    not_promoted=@(
      'R003 AUTHOR_ADDENDUM and MAIN003 new algebra are not independently accepted',
      'R001 time-reversal and abstract operator work stays author-grade',
      'C001 reported finite response decrease and approximate angular tails have no reviewer raw-code audit/replay or continuum error certificate',
      'R005 C retains only same actual source/S/original mu conditional positive mixed mass',
      'Old limited scope and missing historical execution/persistence remain unchanged'
    )
    citation_correction='New ATTRIBUTION_CORRECTION.md only; MAIN001 section 1 errata-description inaccurate, no source algebra repair and no frozen edit'
    first_open_arrow='Exclude or actually realize the entire original-plane outer source in the COMPLETE annular normal image on a distinct legal pair, with both phases, all kernels and physical closure'
    status_by_target=[ordered]@{
      'N2[2]'='UNPROVED'; U='UNPROVED'; B='NOT_CONSTRUCTED'; certified_near_root='NONE'
      general_N2='UNPROVED'; X2='UNPROVED'; X0='UNPROVED'; M='UNPROVED'; original_CB2D='UNPROVED'
    }
    single_next_decision='Recommend bounded CHECKPOINT / NO-GO for further allocation to the supplied closures and C001 merely from its present decrease; coordinator decides actual control/delivery separately'
    not_a_claim_of=@('mathematical exhaustion','universal finite-weight compatibility','no future corrected geometry','round shutdown completed','terminal acceptance')
    physical_invariants='Original fixed k,d and unit p; all actual walls/q/normal zeros/kernels/tails/regular terms/body/off-root transport; hidden X2 fluids retained'
    numerical_or_solver_executions=0; new_models=0; memory_operations=0; whole_verifier_calls=0
    historical_EPERM_replay='MISSING and not retried'
    Goal_Git_service_permission_control_actions=0; round_shutdown_performed=$false; new_round_authorized=$false
}
foreach($item in @(@('READ_LEDGER.json',$ledger),@('STATE_DELTA.json',$state))) {
    $destination=Join-Path $out $item[0]
    if(Test-Path -LiteralPath $destination){throw "Refusing to overwrite $destination"}
    [IO.File]::WriteAllText($destination,($item[1] | ConvertTo-Json -Depth 12),[Text.UTF8Encoding]::new($false))
}
[ordered]@{recorded_utc=$recorded; read_entries=$entries.Count; created=@('READ_LEDGER.json','STATE_DELTA.json'); old_files_written=0} | ConvertTo-Json
