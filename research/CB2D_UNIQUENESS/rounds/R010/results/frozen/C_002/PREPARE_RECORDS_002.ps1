$ErrorActionPreference='Stop'
$runRoot=(Get-Location).ProviderPath
$ownDir=[IO.Path]::GetFullPath((Join-Path $runRoot 'results/R010_C'))
if(-not $ownDir.StartsWith($runRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Own directory outside workspace'}
function Facts([string]$relative){
    $target=[IO.Path]::GetFullPath((Join-Path $runRoot $relative))
    if(-not $target.StartsWith($runRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Input outside workspace'}
    $item=Get-Item -LiteralPath $target
    [ordered]@{path=$relative;bytes=$item.Length;sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $target).Hash.ToLowerInvariant()}
}
function WriteJson([string]$name,$value){
    if($name -notmatch '_002\.json$'){throw 'Only new 002 JSON files may be written'}
    $target=[IO.Path]::GetFullPath((Join-Path $ownDir $name))
    if(-not $target.StartsWith($ownDir+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Output outside own directory'}
    $value | ConvertTo-Json -Depth 30 | Set-Content -LiteralPath $target -Encoding utf8
}
$at=[DateTimeOffset]::UtcNow.ToString('o')
$problemId='cb2d/CB2D-R001-20261016'
$activation='CB2D-R010-20261019T074408Z-a723e674'
$oldChecks=Get-Content -LiteralPath (Join-Path $ownDir 'CHECKSUMS.sha256')
$oldRows=foreach($line in $oldChecks){
    if($line -notmatch '^([0-9a-f]{64})  (.+)$'){throw 'Malformed 001 checksum line'}
    $expected=$Matches[1];$name=$Matches[2]
    $f=Facts ('results/R010_C/'+$name)
    if($f.sha256 -ne $expected){throw "001 preservation failure: $name"}
    [ordered]@{path=$f.path;expected_sha256=$expected;actual_sha256=$f.sha256;unchanged=$true}
}
$oldManifestFacts=Facts 'results/R010_C/CHECKSUMS.sha256'
$invBinding=Get-Content -Raw -LiteralPath (Join-Path $runRoot 'input/followup_sources/R009_PROOF_INVENTORY_BINDING.json') | ConvertFrom-Json
$invFacts=Facts 'input/followup_sources/R009_PROOF_INVENTORY.md'
if($invFacts.sha256 -ne $invBinding.sha256 -or $invFacts.bytes -ne $invBinding.bytes){throw 'Inventory fixed binding mismatch'}
$followups=@(
    [ordered]@{path='input/followup_sources/R009_PROOF_INVENTORY.md';mode='FULL_NEW_READ';scope='Whole file';expected_sha256=$invBinding.sha256;binding='Coordinator fixed-ref byte binding verified';ref=$invBinding.ref},
    [ordered]@{path='input/followup_sources/R009_PROOF_INVENTORY_BINDING.json';mode='FULL_NEW_READ';scope='Whole file';expected_sha256=$null;binding='Supplied metadata read';ref=$invBinding.ref},
    [ordered]@{path='input/followup_sources/SOURCE_PHASE_DEDUP_001.md';mode='FULL_NEW_READ';scope='Whole note; provenance diagnostic, not independent review';expected_sha256='8f29b0739c3c0c6d289d1b0097cc8a24e68ff00da5847d5b39a3ae1f5c6092d3';binding='Own first observed SHA256, not independent Git retrieval';ref='coordinator followup packet'},
    [ordered]@{path='input/followup_sources/R009_B001/PERSONAL_DERIVATION_001.md';mode='PARTIAL_NEW_READ_PLUS_INDEX';scope='Complete section 3, lines 177-294; other sections indexed only';expected_sha256='f0f946691c356baeae926cb3a559457c2e04a8aeeffb60f5257df5e0c7564fe8';binding='Own first observed SHA256; fixed baseline supplied by user, no Git operation';ref='921098754f8c262631d4b9f9b69273fa2c3ca8cd'},
    [ordered]@{path='input/followup_sources/R009_B001/WORKING_CALCULATIONS_001.md';mode='FULL_NEW_READ';scope='Whole file';expected_sha256='8cfb3c31ec3dbc1835917a012e16f542ad56fb61860433ee3c1f2ae99e4ee689';binding='Own first observed SHA256; fixed baseline supplied by user';ref='921098754f8c262631d4b9f9b69273fa2c3ca8cd'}
)
$followupRows=foreach($row in $followups){
    $f=Facts $row.path
    if($null -ne $row.expected_sha256 -and $f.sha256 -ne $row.expected_sha256){throw "Followup changed during stage: $($row.path)"}
    [ordered]@{path=$f.path;bytes=$f.bytes;sha256=$f.sha256;read_mode=$row.mode;scope=$row.scope;binding=$row.binding;fixed_ref=$row.ref;expected_sha256=$row.expected_sha256}
}
$priorLedger=Get-Content -Raw -LiteralPath (Join-Path $ownDir 'READ_LEDGER_001.json') | ConvertFrom-Json
$priorEntries=@($priorLedger.references)+@($priorLedger.instructions_and_skills)
$reusePaths=@(
    'data/cb2d/CB2D-R001-20261016.md',
    'input/USER_INSTRUCTION.md','input/TASK.md','input/REVIEW_AND_SOURCES.md',
    'input/PROJECT_BINDING.json','input/RUN_CLOCK.json','input/FAILURE_AND_PERSISTENCE_LIMITS.md','input/EXACT_INPUTS.json',
    'AGENTS.md',
    'data/cb2d/CB2D-R001-20261016.refs/R001/DEPENDENCIES.md',
    'data/cb2d/CB2D-R001-20261016.refs/R001/PLANAR_STARTING_IDENTITIES.md',
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_FULL_SOURCE_RADIATION_001.md',
    'data/cb2d/CB2D-R001-20261016.refs/R009/results/frozen/C_001/PERSONAL_DERIVATION_001.md',
    'data/cb2d/CB2D-R001-20261016.refs/R008/DIRECT_N2X2_001.md',
    '.agents/skills/obtain-immediate-conclusions/SKILL.md',
    '.agents/skills/identify-key-failures/SKILL.md'
)
$reuseRows=foreach($path in $reusePaths){
    $old=@($priorEntries | Where-Object {$_.path -eq $path})
    if($old.Count -ne 1 -or $old[0].read_mode -ne 'FULL_NEW_READ'){throw "No full prior read receipt for $path"}
    $f=Facts $path
    if($f.sha256 -ne $old[0].sha256){throw "Prior full-read bytes changed: $path"}
    [ordered]@{path=$path;bytes=$f.bytes;sha256=$f.sha256;read_mode='FULL_PRIOR_READ_REUSED';same_hash=$true;prior_ledger='READ_LEDGER_001.json';new_full_read_claimed=$false}
}
$rereadPaths=@('.agents/skills/direct-proving/SKILL.md','.agents/skills/construct-counterexamples/SKILL.md','results/R010_C/STATE_DELTA_001.json','results/R010_C/CHECKSUMS.sha256')
$rereadRows=foreach($path in $rereadPaths){$f=Facts $path;[ordered]@{path=$path;bytes=$f.bytes;sha256=$f.sha256;read_mode='FULL_REREAD_IN_002';scope='Whole file'}}
WriteJson 'INPUT_BINDING_002.json' ([ordered]@{
    problem_id=$problemId;activation_id=$activation;RH_MODE='RETHLAS_ONLY';generated_at_utc=$at
    stage_first_clock='2026-10-19T08:21:34Z';T0_utc='2026-10-19T07:44:08Z';HARD_END_utc='2026-10-19T13:44:08Z';clock_reset=$false
    old_manifest_sha256=$oldManifestFacts.sha256;old_files=$oldRows;followup_sources=$followupRows
    inventory_binding_verified=$true;Git_or_external_retrieval_performed=$false
    original_problem_sha256=(Facts 'data/cb2d/CB2D-R001-20261016.md').sha256
    same_main_and_goal='Inherited supplied PROJECT_BINDING; no live control call or replacement identity'
})
WriteJson 'READ_LEDGER_002.json' ([ordered]@{
    problem_id=$problemId;activation_id=$activation;author='C';context='Same continuing C context, not fresh nonauthor audit';RH_MODE='RETHLAS_ONLY';generated_at_utc=$at
    new_source_reads=$followupRows;reused_complete_reads=$reuseRows;complete_rereads=$rereadRows
    own_001_math='Same-context full prior derivation retained; checksum verified; not recounted as a new full read'
    source_status=[ordered]@{
        R009_PROOF_INVENTORY='NOW_SUPPLIED_AND_FULLY_READ_AT_EXACT_BINDING'
        R009_B001='SECTION_3_FULL_READ_ONLY; working calculations full read'
        SOURCE_PHASE_DEDUP='FULL_READ; provenance diagnosis, no independent acceptance'
        R005_R006_requested_originals='STILL_MISSING; no invented read or review'
        R001_S8_SECOND_REPORTS='STILL_MISSING; no expansion of FIRST_REPORT scope'
        corner_diagnostic='Filename listed only; not read or used in this direct N2 calculation'
    }
    source_phase_update='C001 longitudinal strict sign is a combination of R009 B001 section 3 and R001 force identity, not a new I result; 001 remains immutable'
    hash_is_not_full_read=$true;memory_or_search_retry=$false
})
$firstOpen='For every original legal strictly nested geometry and the fixed unit plane, prove that the two complete pointwise residuals r_plus and r_minus cannot both vanish, retaining the full common-material resonant completion.'
WriteJson 'STATE_DELTA_002.json' ([ordered]@{
    terminal_verdict='CHECKPOINT';grade='D';authority='AUTHOR_DERIVATION_ONLY';problem_id=$problemId;activation_id=$activation;RH_MODE='RETHLAS_ONLY';mode='UNIQUENESS_ONLY'
    generated_at_utc=$at;requested_model='gpt-6-astra';requested_reasoning_effort='ultra';actual_backend_weights='UNKNOWN'
    T0_utc='2026-10-19T07:44:08Z';HARD_END_utc='2026-10-19T13:44:08Z';clock_reset=$false
    T=0;S=0;I=0;new_actual_classes_excluded=0
    new_author_work=@(
        [ordered]@{id='C002_BLOCK';content='Complete annular trace-source matrix: four equal blocks, full kernel equals radiation nullspace, exact common-material resonance interpretation';evidence='PERSONAL_DERIVATION_002.md (1)-(11)'},
        [ordered]@{id='C002_COMPATIBILITY';content='Original-plane forcing always lies in range; forced complementary coefficient and exact compatible optical equality';evidence='PERSONAL_DERIVATION_002.md (12)-(16)'},
        [ordered]@{id='C002_RESIDUAL';content='Both full-wall residuals vanish iff complete original source realization exists; unique nullspace completion';evidence='PERSONAL_DERIVATION_002.md (17)-(19)'},
        [ordered]@{id='C002_ALL_MODES';content='Full enclosing-circle J/H1/H2 coefficients and original nonzero source; full interior Hankel coefficients, pivot completion and remaining infinite residual';evidence='PERSONAL_DERIVATION_002.md (20)-(27)'}
    )
    first_open_arrow=$firstOpen
    target_status=[ordered]@{N2='OPEN';M='OPEN_UNCHANGED';X2='OPEN_UNCHANGED';CB2D='OPEN'}
    decision='Freeze this projected Fredholm incompatibility route at exact compatibility; retain complete residual for coordinator synthesis; no repeated flux or default reflection restart'
    independent_review='NONE';whole_problem_blueprint=$false;verifier_calls=0
    scope_correction_to_001='Longitudinal phase-flux strict sign has direct old-source provenance; no 001 bytes edited and no prior I promotion reversed because none was claimed'
    prior_denials_and_missing_receipts='UNCHANGED; no native memory/search calls, alternative channel, direct memory write or fabricated success'
    operations=[ordered]@{nested_models=0;agents=0;memory_search_retries=0;verifier=0;Git=0;Goal=0;services=0;permissions=0;shared_configuration=0;canonical_control=0}
    write_scope='Only new *_002 files in results/R010_C/';old_manifest_entries_unchanged=$true
    outer_round_ended=$false;Goal_paused_by_author=$false;automatic_next_round=$false
})
WriteJson 'REASONING_RECORD_002.json' ([ordered]@{
    terminal_verdict='CHECKPOINT';problem_id=$problemId;activation_id=$activation;generated_at_utc=$at;storage='Visible file record, not native memory'
    selected_plan='Test the original fixed plane against the complete annular eigenkernel and exact full-source Cauchy image'
    genuinely_new_input_for_this_stage='Complete real-kernel interior source values and all original enclosing-circle source modes, with both wall traces of every annular eigenfunction'
    proof_steps=@(
        [ordered]@{id='P1';status='COMPUTED_AUTHOR_ONLY';step='Signed zero extension and four source blocks';result='All four blocks equal H; both right sides equal b';evidence='(1)-(7)'},
        [ordered]@{id='P2';status='COMPUTED_AUTHOR_ONLY';step='Retain and identify all nullspace directions';result='ker H=ker B=N; N exactly the common-material resonance extensions';evidence='(8)-(12)'},
        [ordered]@{id='P3';status='COMPUTED_NO_EXCLUSION';step='Actual original-plane Fredholm compatibility';result='b is always in ran H; c0 forced, all N retained';evidence='(13)-(15)'},
        [ordered]@{id='P4';status='COMPUTED_NO_EXCLUSION';step='Positive radiation check';result='Projected source satisfies exact optical equality, not contrary sign';evidence='(16)'},
        [ordered]@{id='P5';status='COMPUTED_EQUIVALENCE_ONLY';step='Complete original pointwise source and resonant completion';result='Two residuals zero iff full original source realization; no generic nonzero residual established';evidence='(17)-(19)'},
        [ordered]@{id='P6';status='COMPUTED_NO_EXCLUSION';step='All physical-circle channels';result='Every original source mode holds identically in p minus outgoing layer; annular Cauchy defect remains';evidence='(20)-(23), including incoming Hankel coefficient a_n/2'},
        [ordered]@{id='P7';status='COMPUTED_EQUIVALENCE_ONLY';step='Full interior Hankel coefficients';result='Finite pivots fix the only possible resonance completion; all remaining signed-order residuals unpaid';evidence='(24)-(27)'}
    )
    failed_paths=@(
        [ordered]@{claim='Original plane fails the projected source compatibility';finding='Exact universal compatibility (13) defeats that inference; no physical pair counterexample claimed'},
        [ordered]@{claim='Positive B supplies a sign contradiction';finding='Exact optical equality (16) is compatible; K positivity not assumed and N not discarded'},
        [ordered]@{claim='Infinitely many fixed circle modes contradict finite kernel dimension';finding='Explicit incoming a_n/2 is present independently; complete Cauchy matching (23) still missing'},
        [ordered]@{claim='The full remaining residual is nonzero for every original nested geometry';finding='OPEN_NOT_DISPROVED; equivalent to the actual N2 exclusion, not established by the representation'}
    )
    non_dominant_challenge=[ordered]@{
        quantified_arrows='See section 8';physical_counterexample_search=$false;free_source_optimization=$false
        forbidden_assumptions_checked=@('positivity of full real source matrix','analytic boundary','nonresonance of either material','deletion of annular or material eigenmodes','extra incident physical solution','smooth entire incident spectrum from smooth q','finite dimension excludes Dirac','hidden X2 field equality')
        result='None introduced; residual equivalence not promoted'
    }
    stage_decision='Deliver worked compatibility/residual checkpoint to existing coordinator; no automatic next round'
})
[ordered]@{generated_at_utc=$at;old_001_files_verified=$oldRows.Count;new_source_rows=$followupRows.Count;prior_full_reads_reused=$reuseRows.Count;inventory_fixed_bytes='MATCH';records_written=4;math_computation='Analytic only; no numerical certificate'} | ConvertTo-Json
