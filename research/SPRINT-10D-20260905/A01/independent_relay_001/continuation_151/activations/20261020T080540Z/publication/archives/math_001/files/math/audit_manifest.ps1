$ErrorActionPreference = 'Stop'
$workspaceRoot = (Get-Location).Path
$expectedSuffix = '\continuation_151\activations\20261020T080540Z\native\generation'
if (-not $workspaceRoot.EndsWith($expectedSuffix, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Unexpected workspace; no files were written.'
}
$utf8 = [Text.UTF8Encoding]::new($false)

function Get-WorkspacePath([string]$relative) {
    $absolute = [IO.Path]::GetFullPath([IO.Path]::Combine($workspaceRoot, $relative))
    $prefix = $workspaceRoot.TrimEnd('\') + '\'
    if (-not $absolute.StartsWith($prefix, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Path outside workspace: $relative"
    }
    return $absolute
}
function Write-WorkspaceText([string]$relative, [string]$text) {
    $destination = Get-WorkspacePath $relative
    $temporary = Get-WorkspacePath ($relative + '.tmp')
    [IO.File]::WriteAllText($temporary, $text, $utf8)
    Move-Item -LiteralPath $temporary -Destination $destination -Force
}
function Get-FileRecord([string]$relative, [string]$status, [string]$purpose) {
    $absolute = Get-WorkspacePath $relative
    [ordered]@{
        path = $relative.Replace('\','/')
        status = $status
        lines = [IO.File]::ReadAllLines($absolute).Length
        bytes = (Get-Item -LiteralPath $absolute).Length
        sha256 = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
        purpose = $purpose
    }
}

$fixedNames = @(
    'TASK.md','MATHEMATICAL_PROGRAM.md','C150_ASSESSMENT.md','HOSTILE_REVIEW.md',
    'EXECUTION_CONTRACT.md','SOURCES.md','SOURCE_BINDINGS.json','READ_SCOPE.md',
    'COORDINATOR_HANDOFF.md','DESIGN_REVIEW.md'
)
$fullyReadIds = @(
    'SRC_001','SRC_003','SRC_004','SRC_005','SRC_006','SRC_007','SRC_008','SRC_009',
    'SRC_026','SRC_027','SRC_032','SRC_039','SRC_040','SRC_045'
)
$sourceMap = Get-Content -LiteralPath (Get-WorkspacePath 'data/c151.refs/FIXED_SOURCE_MAP.json') -Raw | ConvertFrom-Json
$fixedRecords = @($fixedNames | ForEach-Object {
    Get-FileRecord "data/c151.refs/fixed_input/$_" 'FULLY_READ' 'Mandatory fixed input; proposals and historical scope not treated as acceptance'
})
$sourceRecords = @()
$hashChecks = @()
foreach ($entry in $sourceMap) {
    if ($entry.id -in $fullyReadIds) {
        $record = Get-FileRecord $entry.local 'FULLY_READ_CONTENT' $entry.label
        $record['source_id'] = $entry.id
        $record['immutable_commit'] = $entry.ref
        $record['expected_sha256'] = $entry.sha256
        $matches = $record.sha256 -eq $entry.sha256
        $record['binding_matches'] = $matches
        if (-not $matches) { throw "Immutable binding mismatch: $($entry.id)" }
        if ($entry.id -eq 'SRC_003') {
            $record['read_intervals'] = @(@(1,2284))
            $record['consumption'] = 'Complete review004 proof, including every inline ancestor; reconstructed in memory/c151/proof_steps/0001'
        } elseif ($entry.id -eq 'SRC_004') {
            $record['direct_read_intervals'] = @(@(1,137),@(2424,3867))
            $record['duplicate_content_consumed'] = [ordered]@{
                interval = @(138,2421)
                exactly_embeds = 'SRC_003 lines1-2284, fully read separately'
            }
            $record['blank_separators'] = @(2422,2423)
            $record['consumption'] = 'Complete review007 mathematical content, with exact duplicate embedding checked; no reliance on restoration alone'
        } else {
            $record['read_intervals'] = @(@(1,$record.lines))
        }
        $sourceRecords += $record
        $hashChecks += [ordered]@{source_id=$entry.id; matches=$matches}
    } else {
        $sourceRecords += [ordered]@{
            source_id=$entry.id
            path=$entry.local
            immutable_commit=$entry.ref
            expected_sha256=$entry.sha256
            status='RESTORED_LOCATOR_ONLY_NOT_READ_AS_SEPARATE_DOCUMENT'
            consumed_as_separate_premise=$false
            note='Where complete antecedent text is inline in SRC_003/004, that inline text was read; this does not assert a separate read of this file.'
        }
    }
}
$seedText = [IO.File]::ReadAllText((Get-WorkspacePath 'data/c151.refs/SRC_003'))
$carryText = [IO.File]::ReadAllText((Get-WorkspacePath 'data/c151.refs/SRC_004'))
$offset = $carryText.IndexOf($seedText, [StringComparison]::Ordinal)
if ($offset -lt 0) { throw 'Complete review004 text is not exactly embedded in review007.' }
$embeddingStart = 1 + ([regex]::Matches($carryText.Substring(0,$offset), "`n")).Count
if ($embeddingStart -ne 138) { throw 'Unexpected proof embedding start line.' }

$otherReads = @(
    (Get-FileRecord 'data/c151.md' 'FULLY_READ' 'Original complete local task'),
    (Get-FileRecord 'data/c151.refs/FIXED_SOURCE_MAP.json' 'PARSED_LOCATOR' 'Immutable object locations and hashes; not a proof'),
    (Get-FileRecord 'data/c151.refs/COORDINATOR_001_PHYSICAL_TWO_SIDED_TEST.md' 'FULLY_READ_UNACCEPTED' 'Candidate alternative tested, not imported as theorem'),
    (Get-FileRecord 'data/c151.refs/COORDINATOR_002_CHARACTERISTIC_FRONT_TEST.md' 'FULLY_READ_UNACCEPTED' 'Characteristic-front diagnostic'),
    (Get-FileRecord 'data/c151.refs/COORDINATOR_004_ANALYTIC_WALL_CYCLE_TEST.md' 'FULLY_READ_UNACCEPTED' 'Concrete analytic-wall cycle test'),
    (Get-FileRecord 'data/c151.refs/COORDINATOR_005_CYCLE_BUDGET_SCOPE.md' 'FULLY_READ_UNACCEPTED' 'Full old-atlas scope and real-source horizontal bound'),
    (Get-FileRecord 'data/c151.refs/COORDINATOR_006_SOFT_LEVEL_TEST.md' 'FULLY_READ_UNACCEPTED' 'Pullback idea tested with actual three-variable map; overbroad axial scope withdrawn'),
    (Get-FileRecord 'data/c151.refs/COORDINATOR_007_CAP_NORMAL_MARGIN.md' 'FULLY_READ_UNACCEPTED' 'Right-cap normal input; axial full-cap interpretation withdrawn'),
    (Get-FileRecord 'data/c151.refs/COORDINATOR_ERRATA_001_SOFT_MAP_SCOPE.md' 'FULLY_READ_COORDINATOR_CORRECTION' 'Scope correction, not mathematical acceptance'),
    (Get-FileRecord 'results/c151/review_001/WIRE_REQUEST_BINDING.json' 'FULLY_READ' 'Author and actual native wire payload distinction'),
    (Get-FileRecord 'results/c151/review_001/PRE_SUBMISSION_BYTE_CHECK.json' 'FULLY_READ' 'Coordinator wire packaging check'),
    (Get-FileRecord 'results/c151/review_001/PRE_SUBMISSION_BYTE_CHECK_FAILURE_001.json' 'FULLY_READ' 'Preserved pre-dispatch packaging failure, not mathematical rejection'),
    (Get-FileRecord 'results/c151/review_001/NATIVE_CALL_STARTED.json' 'FULLY_READ' 'Coordinator-owned run start; no external paths accessed'),
    (Get-FileRecord 'results/c151/review_001/NATIVE_REQUEST.json' 'PARSED_AND_FULL_PROOF_TEXT_CONTAINMENT_CHECKED' 'Actual wire hash; contains exact author proof and full SRC004 after CRLF normalization; no verdict'),
    (Get-FileRecord '.agents/skills/obtain-immediate-conclusions/SKILL.md' 'FULLY_READ' 'Local adaptive reasoning instructions'),
    (Get-FileRecord '.agents/skills/search-math-results/SKILL.md' 'FULLY_READ' 'Local retrieval instructions'),
    (Get-FileRecord '.agents/skills/construct-counterexamples/SKILL.md' 'FULLY_READ' 'Weaker-claim hostile test'),
    (Get-FileRecord '.agents/skills/direct-proving/SKILL.md' 'FULLY_READ' 'Direct mechanism screening')
)
if (Test-Path -LiteralPath (Get-WorkspacePath 'AGENTS.md')) {
    $otherReads += Get-FileRecord 'AGENTS.md' 'FULLY_READ' 'Native contract subject to exact current TASK/execution precedence'
}
$readScope = [ordered]@{
    activation='C151_20261020T080540Z'
    recorded_utc=[DateTime]::UtcNow.ToString('o')
    restoration_is_not_reading=$true
    fixed_input=$fixedRecords
    source_documents=$sourceRecords
    other_reads=$otherReads
    exact_duplicate_embedding=[ordered]@{
        source='SRC_003'
        destination='SRC_004'
        exact_text_containment=$true
        start_line=$embeddingStart
        end_line=2421
        source_full_lines=2284
    }
    external_reference=[ordered]@{
        title='A. Martinez, Prolongement des solutions holomorphes de problemes aux limites (1985)'
        primary_url='https://www.numdam.org/item/AIF_1985__35_1_93_0/'
        metadata_page_read=$true
        theorem_proof_read=$false
        workspace_pdf_download='FAILED: Authentication failed, see inner exception.'
        imported_as_proof_premise=$false
    }
    native_theorem_search='Discovery returned unsupported call; no theorem-search result used'
    no_external_model_call_by_author=$true
    reconstructed_in='memory/c151/proof_steps/0001_baseline_reconstruction.md'
}
Write-WorkspaceText 'results/c151/READ_SCOPE.json' ($readScope | ConvertTo-Json -Depth 15)

$state = [ordered]@{
    problem_id='c151'
    activation='C151_20261020T080540Z'
    terminal_verdict='CHECKPOINT'
    author_status='MATHEMATICAL_CHECKPOINT'
    runtime_exit_evidence='NOT_ATTESTED_BY_THIS_FILE'
    t0_utc='2026-10-20T08:05:40.248Z'
    priority_freeze_utc='2026-10-20T16:05:40.248Z'
    closeout_utc='2026-10-20T17:35:40.248Z'
    hard_end_utc='2026-10-20T18:05:40.248Z'
    recorded_utc=[DateTime]::UtcNow.ToString('o')
    early_checkpoint_basis='Primary mechanism decision plus repaired actual-data transfer, complete initial period atlas, corrected pullback/conormal test and full-old-atlas assessment; future integrated certificate remains unpaid'
    rh_mode='RETHLAS_ONLY'
    history_visibility='V2_FULL_HISTORY'
    requested_model='gpt-6-astra'
    requested_reasoning='ultra'
    requested_service_tier='priority'
    backend_attestation='UNKNOWN'
    canonical_state_changed=$false
    mathematical_target_changed=$false
    actual_new_exterior_field_domains=@()
    new_independent_acceptances=@()
    new_review_packets=@([ordered]@{
        id='review_001'
        scope='Initial complete-period atlas, exact rim jump, corrected full soft-map conormal and local source-motion estimates'
        status='INFLIGHT'
        author_request_sha256='f4a7c006a2db9aa089ca882737a8508d39470700c05517e991f873345b01bf14'
        native_request_sha256='0d0e1e56d54a874f6416b2054d00135a5cb4805efb3196226c0549de999d88ee'
        native_run_id='20261020T093651Z_686660aac6e7'
        submission_owner='COORDINATOR'
        native_verdict=$null
        mathematical_acceptance=$false
        wire_packaging_correction='Separate native proof embeds full SRC004, including SRC003; original frozen author bytes preserved'
    })
    complete_inner_disk_full_I='NOT_ESTABLISHED'
    inherited_complete_class_interval='[b,b+s_tr], s_tr=min(s0,mu_src/(4M1)); C0!=0'
    complete_class_interval_delta='NONE'
    useful_same_Q_middle='NOT_ESTABLISHED'
    T_QN='UNPROVED'
    general_CB='UNPROVED'
    tools_and_diagnostics=@(
        'Actual contact accessibility and regular-simple characteristic-front calculation',
        'Full single/double-layer tangential calibration with cuts and compensation',
        'Exact nonanalytic smooth-boundary Helmholtz series for weaker implication',
        'Actual interior identity without spectral inverse',
        'Fixed complete-disk boundary and real-rim Cauchy-transfer failure',
        'Corrected mixed-branch transfer retains actual exterior jump and full period',
        'Complete initial soft-shell and N/planar field-period atlas with exact real-rim jump',
        'Actual three-variable soft pullback and nondegenerate cap conormal modulus bound',
        'Local complete source-cycle motion, with no global integrated budget claim',
        'Complete old-atlas assessment of the remaining fixed history'
    )
    first_open_arrow=[ordered]@{
        id='F_EXTERNAL_CAUCHY_TO_COMPLETE_K_IN_TR'
        statement='Original correlated physical Cauchy data -> actual exterior Cauchy germ on the entire fixed K_in^tr, both phases, all mu, full open matches, all jumps and positive compact margin'
    }
    preserved_original_failures=@(
        'SRC_006: full translated inner source history not paid',
        'SRC_007: restricted logarithmic/atlas failures, not a universal no-go',
        'SRC_008: phase-cut -S retains -U^G and remains AUTHOR_RESEARCH',
        'U=PH leaves H|Q as input, not an automatic transport equation'
    )
    author_spawned_roles=0
    author_verifier_submissions=0
    active_model_roles_reported=@('coordinator','author','one independent native verifier')
    max_total_active_model_roles=3
    coordinator_review_scheduling='ONE_NATIVE_REVIEW_INFLIGHT; coordinator user report and local start/binding records checked'
    coordinator_native_run_id='20261020T093651Z_686660aac6e7'
    goal_operations=0
    old_goal_status='NOT_QUERIED'
    horizon_calls=0
    lean_builds=0
    process_management_actions=0
    account_config_permissions_changes=0
    github_publication_actions=0
    external_models_called_by_author=0
    memory_mode='APPEND_ONLY_ORDINARY_WORKSPACE_FILES'
    auto_next_round=$false
    mathematical_computations='SYMBOLIC_DERIVATIONS_ONLY; no numerical certificate'
}
Write-WorkspaceText 'results/c151/STATE_DELTA.json' ($state | ConvertTo-Json -Depth 12)

$blueprintIntro = @'
# C151 working research blueprint

Status: CHECKPOINT; no verified proof is claimed.
This is the native working dossier, not blueprint_verified.md.

The concrete derivations are supplied in the following ordinary files:

- memory/c151/proof_steps/0001_baseline_reconstruction.md
- memory/c151/proof_steps/0002_physical_contact_domain.md
- memory/c151/proof_steps/0003_full_layer_calibration.md
- memory/c151/proof_steps/0004_actual_two_sided_transfer.md
- memory/c151/proof_steps/0005_fixed_rim_and_scope.md
- memory/c151/proof_steps/0006_analytic_wall_cycles_and_full_atlas_test.md
- memory/c151/proof_steps/0007_actual_soft_pullback_and_cap_margin.md
- memory/c151/proof_steps/0008_complete_old_atlas_remainder_assessment.md
- memory/c151/counterexamples/0001_fixed_order_is_not_analytic.md

Their exact source texts, used ranges and immutable bindings are in
READ_SCOPE.json and the supplied local SRC_003/SRC_004 packets.
No C151 diagnostic inherits an earlier verifier return.
The narrow frozen review001 is in coordinator-owned native review,
run20261020T093651Z_686660aac6e7. No verdict or acceptance is asserted.
Coordinator erratum001 withdraws the overbroad axial full-cap formula.

# Original complete target

## statement

<!-- BEGIN exact data/c151.md content -->
'@
$originalInput = [IO.File]::ReadAllText((Get-WorkspacePath 'data/c151.md'))
$blueprintEnd = @'
<!-- END exact data/c151.md content -->

## proof

Not established. The first open arrow is actual exterior Cauchy-germ
continuation on the complete fixed K_in^tr with both phases, every mu,
full open physical matching, retained jumps and positive compact margin.
RESULT.md records the concrete primary failure and the evaluated
substantive alternative. No verified blueprint is produced.
'@
Write-WorkspaceText 'results/c151/blueprint.md' ($blueprintIntro + "`n" + $originalInput + "`n" + $blueprintEnd)

$required = @(
    'RESULT.md','ACTUAL_CAUCHY_INPUT.md','INNER_DISK_CONTINUATION.md',
    'COMPLETE_CLASS_HISTORY.md','ACCEPTED_SCOPE_MAP.md','STATE_DELTA.json',
    'DEPENDENCY_GRAPH.mmd','READ_SCOPE.json','PAUSE_HANDOFF.md','RESUME.md',
    'MATH_START.md','blueprint.md'
)
$fileChecks = @($required | ForEach-Object {
    $path = Get-WorkspacePath "results/c151/$_"
    if (-not [IO.File]::Exists($path)) { throw "Missing deliverable: $_" }
    [ordered]@{file=$_; exists=$true; bytes=(Get-Item -LiteralPath $path).Length}
})
$null = Get-Content -LiteralPath (Get-WorkspacePath 'results/c151/STATE_DELTA.json') -Raw | ConvertFrom-Json
$null = Get-Content -LiteralPath (Get-WorkspacePath 'results/c151/READ_SCOPE.json') -Raw | ConvertFrom-Json
$blueprint = [IO.File]::ReadAllText((Get-WorkspacePath 'results/c151/blueprint.md'))
$exactInputIncluded = $blueprint.Contains($originalInput)
if (-not $exactInputIncluded) { throw 'Blueprint did not preserve the complete input text.' }
$verifiedExists = Test-Path -LiteralPath (Get-WorkspacePath 'results/c151/blueprint_verified.md')
if ($verifiedExists) { throw 'Unexpected verified blueprint; this author has no new verification.' }
$packetManifest = Get-Content -LiteralPath (Get-WorkspacePath 'results/c151/review_001/PACKET_SHA256.json') -Raw | ConvertFrom-Json
$packetChecks = @()
foreach ($frozenFile in $packetManifest.files) {
    $frozenDigest = (Get-FileHash -LiteralPath (Get-WorkspacePath ("results/c151/review_001/"+$frozenFile.path)) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($frozenDigest -ne $frozenFile.sha256) { throw "Frozen author bytes changed: $($frozenFile.path)" }
    $packetChecks += [ordered]@{file=$frozenFile.path;matches=$true}
}
$nativePath = Get-WorkspacePath 'results/c151/review_001/NATIVE_REQUEST.json'
$nativeDigest = (Get-FileHash -LiteralPath $nativePath -Algorithm SHA256).Hash.ToLowerInvariant()
if ($nativeDigest -ne '0d0e1e56d54a874f6416b2054d00135a5cb4805efb3196226c0549de999d88ee') { throw 'Native wire hash mismatch.' }
$nativeRequest = Get-Content -LiteralPath $nativePath -Raw | ConvertFrom-Json
$authorProof = [IO.File]::ReadAllText((Get-WorkspacePath 'results/c151/review_001/PROOF.md'))
$wireProof = $nativeRequest.proof.Replace("`r`n","`n")
if (-not $wireProof.Contains($authorProof.Replace("`r`n","`n"))) { throw 'Author proof missing from native proof argument.' }
if (-not $wireProof.Contains($carryText.Replace("`r`n","`n"))) { throw 'Full dependency body missing from native proof argument.' }
$validation = [ordered]@{
    checked_utc=[DateTime]::UtcNow.ToString('o')
    required_files=$fileChecks
    immutable_binding_checks=$hashChecks
    exact_proof_embedding=$true
    original_complete_input_in_blueprint=$exactInputIncluded
    json_parse_passed=$true
    verified_blueprint_exists=$verifiedExists
    frozen_author_packet_checks=$packetChecks
    native_wire_request_sha256=$nativeDigest
    actual_wire_proof_contains_author_proof_and_full_SRC004=$true
    native_review_status='INFLIGHT; no verdict or acceptance asserted'
    mathematical_status='AUTHOR_RESEARCH; metadata checks are not independent proof verification'
    checksum_self_exclusion='CHECKSUMS.sha256 is excluded from itself'
}
Write-WorkspaceText 'results/c151/VALIDATION.json' ($validation | ConvertTo-Json -Depth 10)

$paths = [Collections.Generic.HashSet[string]]::new([StringComparer]::OrdinalIgnoreCase)
foreach ($directory in @('results/c151','memory/c151')) {
    Get-ChildItem -LiteralPath (Get-WorkspacePath $directory) -File -Recurse | ForEach-Object {
        $relative = [IO.Path]::GetRelativePath($workspaceRoot,$_.FullName).Replace('\','/')
        if ($relative -ne 'results/c151/CHECKSUMS.sha256' -and -not $relative.EndsWith('.tmp')) {
            $null = $paths.Add($relative)
        }
    }
}
foreach ($record in $fixedRecords + $otherReads) { $null = $paths.Add($record.path) }
foreach ($entry in $sourceMap) {
    if ($entry.id -in $fullyReadIds) { $null = $paths.Add($entry.local) }
}
$checksumLines = @($paths | Sort-Object | ForEach-Object {
    $digest = (Get-FileHash -LiteralPath (Get-WorkspacePath $_) -Algorithm SHA256).Hash.ToLowerInvariant()
    "$digest  $_"
})
Write-WorkspaceText 'results/c151/CHECKSUMS.sha256' (($checksumLines -join "`n") + "`n")
[ordered]@{
    validation='PASS'
    mathematical_verdict='CHECKPOINT'
    immutable_source_bindings_checked=$hashChecks.Count
    checksummed_files=$checksumLines.Count
    exact_input_in_blueprint=$exactInputIncluded
    exact_proof_embedding_start_line=$embeddingStart
    new_verifier_submission=$false
} | ConvertTo-Json
