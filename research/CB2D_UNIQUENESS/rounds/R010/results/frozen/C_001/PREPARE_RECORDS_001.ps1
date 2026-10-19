$ErrorActionPreference = 'Stop'
$runRoot = (Get-Location).ProviderPath
$ownDir = [IO.Path]::GetFullPath((Join-Path $runRoot 'results/R010_C'))
if (-not $ownDir.StartsWith($runRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Output outside workspace' }
function Write-OwnJson([string]$name, $value) {
    $target = [IO.Path]::GetFullPath((Join-Path $ownDir $name))
    if (-not $target.StartsWith($ownDir + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Output outside own directory' }
    $value | ConvertTo-Json -Depth 30 | Set-Content -LiteralPath $target -Encoding utf8
}
function File-Facts([string]$relative) {
    $target = [IO.Path]::GetFullPath((Join-Path $runRoot $relative))
    if (-not $target.StartsWith($runRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Input outside workspace' }
    $item = Get-Item -LiteralPath $target
    [ordered]@{ path=$relative; bytes=$item.Length; sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $target).Hash.ToLowerInvariant() }
}
$at = [DateTimeOffset]::UtcNow.ToString('o')
$activation = 'CB2D-R010-20261019T074408Z-a723e674'
$problemId = 'cb2d/CB2D-R001-20261016'
$refPrefix = 'data/cb2d/CB2D-R001-20261016.refs/'
$fullRefs = @(
    'R001/DEPENDENCIES.md',
    'R001/math/C/ACTIVE_FILLED_CELLS.md',
    'R001/math/ROOT_ERRATA_001.md',
    'R001/reviews/ROOT_ADJUDICATION.md',
    'R001/math/ROOT_FULL_SOURCE_RADIATION_001.md',
    'R001/PLANAR_STARTING_IDENTITIES.md',
    'R009/REPORT.md',
    'R009/REPORT_SCOPE_NOTE_001.md',
    'R009/REVIEW_SCOPE.md',
    'R009/DEPENDENCIES.md',
    'R009/results/frozen/C_001/PERSONAL_DERIVATION_001.md',
    'R008/DIRECT_N2X2_001.md'
)
$otherFull = @(
    'AGENTS.md',
    'input/EXACT_INPUTS.json',
    'input/USER_INSTRUCTION.md',
    'input/TASK.md',
    'input/REVIEW_AND_SOURCES.md',
    'input/PROJECT_BINDING.json',
    'input/RUN_CLOCK.json',
    'input/FAILURE_AND_PERSISTENCE_LIMITS.md',
    'input/MANIFEST.json',
    'input/TASK_VERIFICATION.json',
    'input/ENVIRONMENT_READONLY.json',
    'input/USER_INSTRUCTION_BINDING.json',
    'data/cb2d/CB2D-R001-20261016.md',
    '.agents/skills/obtain-immediate-conclusions/SKILL.md',
    '.agents/skills/construct-counterexamples/SKILL.md',
    '.agents/skills/direct-proving/SKILL.md',
    '.agents/skills/identify-key-failures/SKILL.md'
)
$exact = Get-Content -Raw -LiteralPath (Join-Path $runRoot 'input/EXACT_INPUTS.json') | ConvertFrom-Json
$refRows = foreach ($entry in $exact.files) {
    $facts = File-Facts ($refPrefix + $entry.reference_path)
    [ordered]@{
        path=$facts.path; bytes=$facts.bytes; sha256=$facts.sha256
        fixed_commit=$entry.fixed_commit; blob=$entry.blob
        expected_bytes=$entry.bytes; expected_sha256=$entry.sha256
        exact_match=($facts.bytes -eq $entry.bytes -and $facts.sha256 -eq $entry.sha256)
        read_mode=$(if ($fullRefs -contains $entry.reference_path) {'FULL_NEW_READ'} else {'INDEX_AND_HASH_ONLY'})
        read_evidence=$(if ($fullRefs -contains $entry.reference_path) {'Complete Get-Content -Raw output read in this author conversation; not inferred from hash.'} else {'EXACT_INPUTS listing, file inventory and hash only; not used as an unread proof premise.'})
        prior_full_read_reused=$false
    }
}
$fullRows = foreach ($path in $otherFull) {
    $facts = File-Facts $path
    [ordered]@{path=$facts.path; bytes=$facts.bytes; sha256=$facts.sha256; read_mode='FULL_NEW_READ'; read_evidence='Complete Get-Content -Raw output read in this conversation.'; prior_full_read_reused=$false}
}
$binding = Get-Content -Raw -LiteralPath (Join-Path $runRoot 'input/PROJECT_BINDING.json') | ConvertFrom-Json
$problemFacts = File-Facts 'data/cb2d/CB2D-R001-20261016.md'
$taskVerification = Get-Content -Raw -LiteralPath (Join-Path $runRoot 'input/TASK_VERIFICATION.json') | ConvertFrom-Json
$taskRows = foreach ($entry in $taskVerification.checks) {
    $localPath = 'input/' + ($entry.path -split '/')[-1]
    $facts = File-Facts $localPath
    [ordered]@{path=$localPath; bytes=$facts.bytes; sha256=$facts.sha256; expected_bytes=$entry.bytes; expected_sha256=$entry.sha256; exact_match=($facts.bytes -eq $entry.bytes -and $facts.sha256 -eq $entry.sha256)}
}
$instructionBinding = Get-Content -Raw -LiteralPath (Join-Path $runRoot 'input/USER_INSTRUCTION_BINDING.json') | ConvertFrom-Json
$instructionFacts = File-Facts 'input/USER_INSTRUCTION.md'
$validation = [ordered]@{
    generated_at_utc=$at; purpose='Byte and binding validation only, not proof verification'
    reference_checks=$refRows
    task_checks=$taskRows
    problem_check=[ordered]@{actual_sha256=$problemFacts.sha256; expected_sha256=$binding.problem_sha256; exact_match=($problemFacts.sha256 -eq $binding.problem_sha256)}
    user_instruction_check=[ordered]@{bytes=$instructionFacts.bytes; sha256=$instructionFacts.sha256; expected_bytes=$instructionBinding.bytes; expected_sha256=$instructionBinding.sha256; exact_match=($instructionFacts.bytes -eq $instructionBinding.bytes -and $instructionFacts.sha256 -eq $instructionBinding.sha256)}
}
Write-OwnJson 'INPUT_VALIDATION_001.json' $validation
Write-OwnJson 'READ_LEDGER_001.json' ([ordered]@{
    problem_id=$problemId; activation_id=$activation; RH_MODE='RETHLAS_ONLY'; author='C'
    generated_at_utc=$at; context='fresh-context author, history-aware supplied packet; not blind auditor'
    order='EXACT_INPUTS index/range screen, original task/problem and selected full proofs, then exact hash checks; no hash presented as a full read'
    reading_interval='First clock observation 2026-10-19T07:52:00Z through record generation; individual read times not fabricated'
    full_new_reference_count=$fullRefs.Count; index_only_reference_count=($refRows.Count-$fullRefs.Count)
    prior_full_reads_reused=@(); references=$refRows; instructions_and_skills=$fullRows
    source_requests='SOURCE_REQUEST_001.md'
    review_scope='R001 ROOT_ADJUDICATION and R009 REVIEW_SCOPE read in full. R001 FIRST_REPORT files only indexed; S8 SECOND_REPORT files absent. No inherited whole-chain acceptance claimed.'
    actual_dependency_scope='Conditional strict nesting; no finite-order theorem, exposed-geometry theorem or switching-vertex theorem imported into the new calculations.'
    skill_persistence_override='Current bounded-round user instruction requires visible local files instead of memory tools; all records stay here, not in memory storage.'
})
$firstOpen = 'Complete original single-plane source realization on both true walls and all outer-circle source modes excludes a nonzero annular Dirichlet field carrying the specific conjugate pair and correctly oriented flux/energy identities.'
Write-OwnJson 'STATE_DELTA_001.json' ([ordered]@{
    terminal_verdict='CHECKPOINT'; grade='D'; authority='AUTHOR_DERIVATION_ONLY'; canonical_edits=$false
    problem_id=$problemId; activation_id=$activation; RH_MODE='RETHLAS_ONLY'; mode='UNIQUENESS_ONLY'
    historical_main_id=$binding.RUN_ID; historical_goal_thread_id=$binding.goal_thread_id
    native_identity_live_readback='NOT_PERFORMED_BY_THIS_AUTHOR; uses supplied immutable binding, no replacement identity'
    requested_model='gpt-6-astra'; requested_reasoning_effort='ultra'; actual_backend_weights='UNKNOWN'
    T0_utc='2026-10-19T07:44:08+00:00'; HARD_END_utc='2026-10-19T13:44:08+00:00'; clock_reset=$false
    generated_at_utc=$at; phase='C first-stage delivery; outer R010 remains active'
    T=0; S=0; I=0; new_actual_classes_excluded=0
    author_calculations=@(
        [ordered]@{id='C-A1'; statement='Exact source-generated conjugation is an involution, with full outer-circle source correction'; evidence='PERSONAL_DERIVATION_001.md sections 1.2-1.5, equations (1)-(8b)'; independent_acceptance=$false},
        [ordered]@{id='C-A2'; statement='Actual normal-source phase tensor, strict radiation signs, correct annulus cancellation and retained curvature energy'; evidence='PERSONAL_DERIVATION_001.md sections 2.1-2.6, equations (9)-(21)'; independent_acceptance=$false; novelty_scope='No priority claim over missing R005/R006 originals'},
        [ordered]@{id='C-D1'; statement='Abstract loop has strict tensor/force signs and zero projected-phase degree'; evidence='PERSONAL_DERIVATION_001.md section 3, equation (18)'; physical_instance=$false; independent_acceptance=$false}
    )
    target_status=[ordered]@{M='OPEN_UNCHANGED'; N2='OPEN'; X2='OPEN'; CB2D='OPEN'}
    first_open_arrow=$firstOpen
    whole_problem_blueprint=$false; whole_problem_verification_called=$false; independent_audits=0
    prior_missing_and_denied_records=[ordered]@{
        source='input/FAILURE_AND_PERSISTENCE_LIMITS.md and fixed R009 scope/report'
        R008_final_memory_append='MISSING_UNREPAIRED'
        R009_memory_and_search='PRIOR_AUTO_REVIEW_DENIALS_PRESERVED'
        original_denial_receipts_supplied_in_this_packet=$false
        retries=0; alternate_channels=0; direct_memory_writes=0; fabricated_success_receipts=0
    }
    prohibited_operations_performed=[ordered]@{nested_models=0; agents=0; verifier_calls=0; Git_changes=0; Goal_changes=0; service_changes=0; permission_changes=0; shared_configuration_changes=0; canonical_control_changes=0}
    write_scope='results/R010_C/'
    next_ownership='Outer coordinator confluence; no automatic next round or claimed Goal pause'
})
Write-OwnJson 'REASONING_RECORD_001.json' ([ordered]@{
    terminal_verdict='CHECKPOINT'; problem_id=$problemId; activation_id=$activation; generated_at_utc=$at
    storage='Visible author artifact only; not a native memory receipt'
    immediate_conclusions=@(
        [ordered]@{statement='The actual annulus outward normal is minus the inner material normal'; justification_type='by_definition'; is_fragile=$false; scope='strict N2 branch'},
        [ordered]@{statement='The plane-annihilated derivative is outgoing for the original field'; justification_type='calculation'; is_fragile=$false; scope='each actual original exterior'},
        [ordered]@{statement='A smooth radiation correction might create more annular kernel directions'; justification_type='candidate'; is_fragile=$true; fragility_reason='The full transform may be an involution; a correction need not be an independently zero-wall field'; outcome='Directly screened: no rank growth'}
    )
    proof_steps=@(
        [ordered]@{plan_id='CONJUGATION'; attempt_type='direct'; status='screened_no_exclusion'; solved_substeps=@('exact full-kernel difference','normal-source conjugation','all enclosing-circle source modes','second iterate and two-phase independence'); first_failed_inference='Detaching the smooth correction as a third zero-wall field'; evidence='Equations (1)-(8b)'},
        [ordered]@{plan_id='DERIVATIVE_FLUX'; attempt_type='direct'; status='screened_no_exclusion'; solved_substeps=@('original p annihilation','full boundary jet','radiation constant','phase tensor','inner-normal reversal','real curvature energy'); first_failed_inference='Adding the two material-normal positive radiation terms on the annulus'; evidence='Equations (9)-(21)'}
    )
    counterexample_checks=@(
        [ordered]@{target_claim='Strict phase-tensor/force/radiation-matrix signs imply nonzero phase degree'; result='ABSTRACT_IMPLICATION_FAILS'; example='z(t)=sqrt(1-epsilon cos t) exp[-i(k epsilon/4)cos(2t)], 0<epsilon<1'; assumptions_satisfied=@('smooth nonzero periodic complex function','negative forward vector moment','strict longitudinal/transverse tensor signs','positive constructed derivative-flux matrix'); failed_conclusion='Degree is zero'; physical_original_problem_instance=$false; missing_physical_assumptions=@('actual Helmholtz field','complete original source representation','equal-data material pair'); evidence='Equation (18)'}
    )
    failed_paths=@(
        [ordered]@{plan_id='CONJUGATION'; type='exact_closure'; reason='Second iterate is identity; no extra independent eigenfield follows'},
        [ordered]@{plan_id='DERIVATIVE_FLUX'; type='normal_sign_error_in_candidate_closure'; reason='Inner material normal is the negative annulus outward normal'},
        [ordered]@{plan_id='DERIVATIVE_REAL_PART'; type='missing_sign_not_false_claim'; reason='The retained derivative energy is neither removed nor shown sign-definite'},
        [ordered]@{record_type='key_failures_summary'; failed_plan_ids=@('CONJUGATION','DERIVATIVE_FLUX'); common_failures=@('Exact consequences remain compatible with the retained two-phase field','Nonzero radiation or smooth correction is not independently a new zero-wall field','Whole-wall moment signs do not control unweighted degree'); implications_for_next_plans=@('Do not iterate the same conjugation expecting rank growth','Do not add material-normal fluxes across an annulus','Any next exclusion must use physical source information beyond these aggregate identities; pointwise full real-kernel conditions are recorded in (22)')}
    )
    events=@([ordered]@{event_type='first_stage_confluence_requested'; meaning='Both actual attacks and the non-dominant abstract challenge completed; deliver to existing outer coordinator, not an automatic new round'})
})
$failed = @($refRows | Where-Object { -not $_.exact_match }) + @($taskRows | Where-Object { -not $_.exact_match })
if ($failed.Count -gt 0 -or -not $validation.problem_check.exact_match -or -not $validation.user_instruction_check.exact_match) { throw 'Input mismatch retained in INPUT_VALIDATION_001.json' }
[ordered]@{generated_at_utc=$at; fixed_reference_matches=$refRows.Count; task_file_matches=$taskRows.Count; full_new_reference_reads=$fullRefs.Count; index_only_reference_reads=($refRows.Count-$fullRefs.Count); records_written=4; mathematical_computation='none; analytic derivation only'} | ConvertTo-Json
