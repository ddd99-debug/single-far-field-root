$ErrorActionPreference = 'Stop'

# Hashing/reading-boundary reproducibility only. No mathematical scan or service.
# All reads and writes are explicit; author provenance paths are not opened.
$taskRoot = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
$q2Root = Join-Path $taskRoot 'results/c018_topology/T033/reviews/Q2'
$packetPrefix = 'results/c018_topology/T033/review_candidate001/'
$reportPath = Join-Path $q2Root 'INITIAL_REPORT.md'
$utf8NoBom = [System.Text.UTF8Encoding]::new($false)

if (-not (Test-Path -LiteralPath $reportPath -PathType Leaf)) {
    throw 'The complete independent report must exist before bindings are generated.'
}
foreach ($name in @('READ_BINDING.json','EXPOSURE.json','FINAL_STATUS.json','CHECKSUMS.sha256')) {
    if (Test-Path -LiteralPath (Join-Path $q2Root $name)) {
        throw "Refusing to replace frozen review output $name. Use a numbered addendum."
    }
}

$specifications = @(
    @{file='STATEMENT.md'; bytes=5160; lines=42; sha='19dee85af3b22fceedb9af7d6cdc32b9c57be58743d53d7cdb8902b4cdafc5fb'; ranges=@(@(1,42)); receipts=@('601a11')},
    @{file='PROOF.md'; bytes=43977; lines=705; sha='38601d89e17c5d4d649f47cb3a0562fb6fe79557dd4acc8149cf18308d1d79c7'; ranges=@(@(1,140),@(141,280),@(281,420),@(421,560),@(561,705)); receipts=@('9ab21c','fc6529','b1ba87','417d5c','ee992c')},
    @{file='DEPENDENCIES.md'; bytes=3251; lines=17; sha='6f4591088e570e183b6f8b94ce05d07b842a2947bad874264693c200a62ce840'; ranges=@(@(1,17)); receipts=@('601a11')},
    @{file='CLAIM_DIFFERENCE.md'; bytes=1793; lines=12; sha='f1dcb4e0ca1e126dd0d9db36e31bda14c2ec01669622f6e5d3c7a522c46776ff'; ranges=@(@(1,12)); receipts=@('601a11')},
    @{file='AUTHOR_SOURCE_BINDING.json'; bytes=1445; lines=22; sha='a04d80dd8f05c11761c4eb2ed35bd694dfddf5e60617e9bf1030f2ace8f22c57'; ranges=@(@(1,22)); receipts=@('601a11')},
    @{file='FROZEN_BINDING.json'; bytes=2412; lines=39; sha='8cd2f3e1c234adf883757cfb72829cde99e54e938ae05a6c43b3ea9edb0352f7'; ranges=@(@(1,39)); receipts=@('601a11')},
    @{file='CHECKSUMS.sha256'; bytes=507; lines=6; sha='1adaedbbf7fd8b29cf028ed35a80cd1414716641e38f7b96a0415fbfb1a05f90'; ranges=@(@(1,6)); receipts=@('b5db64')},
    @{relative='inputs/c107/corpus_text/8b1e9947f8dd707ad4a63d1a32ab78560ddd79b9.txt'; bytes=20920; lines=170; sha='db86401d8dbfbc8a50e73caadf38ef3337c654f07e60112ab28886a2cb86d258'; ranges=@(@(1,120),@(121,170)); receipts=@('bd3847','fcdcc8')},
    @{relative='inputs/c107/corpus_text/34ce50ebb626a991ad2b9a11275a435b719d0817.txt'; bytes=35221; lines=274; sha='095778151b4418455356e4f400961960ab5e73f642f0f6e07d5dd8b83f6a0d6e'; ranges=@(@(1,120),@(121,200),@(201,274)); receipts=@('bd3847','03064e','ccd48b')}
)

$records = @()
foreach ($spec in $specifications) {
    $relative = if ($spec.ContainsKey('relative')) { $spec.relative } else { $packetPrefix + $spec.file }
    $absolute = Join-Path $taskRoot $relative
    $info = Get-Item -LiteralPath $absolute
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $absolute).Hash.ToLowerInvariant()
    $lineCount = @(Get-Content -LiteralPath $absolute).Count
    if ($hash -ne $spec.sha -or $info.Length -ne $spec.bytes -or $lineCount -ne $spec.lines) {
        throw "Frozen input mismatch: $relative"
    }
    $isPrior = $relative.StartsWith('inputs/')
    $records += [ordered]@{
        relative_path = $relative
        absolute_path = $absolute
        bytes = $info.Length
        line_count = $lineCount
        sha256 = $hash
        expected_sha256 = $spec.sha
        expected_match = $true
        read_status = 'FULL'
        read_ranges_inclusive = $spec.ranges
        tool_chunk_receipts = $spec.receipts
        truncation_remaining = $false
        purpose = $(if ($isPrior) {'limited_nearest_prior_comparison_only'} else {'frozen_candidate_review'})
        transitive_dependencies_read = $(if ($isPrior) {'PARTIAL: referenced S/P appendices, programs and predecessors not read or reaudited'} else {'designated classical dependency chain reconstructed; author originals not read'})
    }
}

$manifestLines = Get-Content -LiteralPath (Join-Path $taskRoot ($packetPrefix + 'CHECKSUMS.sha256'))
$manifestChecks = @()
foreach ($line in $manifestLines) {
    if ($line -notmatch '^([a-fA-F0-9]{64})  (.+)$') { throw 'Invalid checksum manifest entry.' }
    $expected = $Matches[1].ToLowerInvariant()
    $filename = $Matches[2]
    $matching = @($records | Where-Object { $_.relative_path -eq ($packetPrefix + $filename) })
    if ($matching.Count -ne 1 -or $matching[0].sha256 -ne $expected) {
        throw "Manifest mismatch or unallowlisted entry: $filename"
    }
    $manifestChecks += [ordered]@{file=$filename;sha256=$expected;match=$true}
}
if ($manifestChecks.Count -ne 6) { throw 'Expected exactly six packet manifest entries.' }

$frozen = Get-Content -Raw -LiteralPath (Join-Path $taskRoot ($packetPrefix + 'FROZEN_BINDING.json')) | ConvertFrom-Json
$frozenChecks = @()
foreach ($entry in $frozen.files) {
    $normalized = [System.IO.Path]::GetFullPath($entry.path)
    $matching = @($records | Where-Object { [System.IO.Path]::GetFullPath($_.absolute_path) -eq $normalized })
    if ($matching.Count -ne 1 -or $matching[0].sha256 -ne $entry.sha256 -or $matching[0].bytes -ne $entry.bytes) {
        throw 'FROZEN_BINDING file record mismatch.'
    }
    $frozenChecks += [ordered]@{path=$entry.path;sha256=$entry.sha256;bytes=$entry.bytes;match=$true}
}

$timestamp = [DateTime]::UtcNow.ToString('o')
$reportHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $reportPath).Hash.ToLowerInvariant()

$readBinding = [ordered]@{
    role = 'Q2'
    task = 'T033 / CB-7H-01 / review_candidate001'
    frozen_utc = $timestamp
    workspace = $taskRoot
    scope = 'Seven frozen packet files and the two expressly named prior core files only'
    initial_report_sha256 = $reportHash
    all_inputs_full_text_read = $true
    all_expected_hashes_and_sizes_match = $true
    read_commands = 'Bounded Get-Content slices with one-based line numbers; Get-FileHash SHA256. Receipt identifiers name shell output chunks, not private reasoning.'
    files = $records
    packet_manifest_checks = $manifestChecks
    frozen_binding_checks = $frozenChecks
    author_source_binding = [ordered]@{
        packet_json_read = $true
        original_author_files_opened = $false
        original_author_hashes_independently_verified = $false
        treatment = 'Provenance metadata only; not a mathematical or extraction-integrity premise'
    }
    output_rule = 'Only Q2 directory written; INITIAL_REPORT immutable after freeze; corrections must be numbered addenda'
}

$exposure = [ordered]@{
    role = 'NEW_NONAUTHOR_Q2'
    task = 'T033 / CB-7H-01'
    frozen_utc = $timestamp
    model = [ordered]@{
        requested = 'gpt-6-astra'
        requested_reasoning_effort = 'ultra'
        fork_context = $false
        serving_model_independently_attested = $false
        backend = 'UNKNOWN'
        fast = 'FAST_UNCONFIRMED'
    }
    authorized_reads = @($records | ForEach-Object { $_.relative_path })
    excluded_material_read = [ordered]@{
        other_reviewer_reports = $false
        reviewer_directory_inventory = $false
        route_results = $false
        author_originals = $false
        author_assessments_outside_authorized_priors = $false
        root_or_coordinator_verdicts = $false
        old_verifier_responses = $false
        memory_or_hidden_transcripts = $false
    }
    unavoidable_labels_encountered = @(
        [ordered]@{
            path = $packetPrefix + 'FROZEN_BINDING.json'
            ranges = @(@(32,38))
            content = 'Author-candidate/pending status; novelty unknown; NOT_SUBMITTED/known denied service metadata; author closure and peer-exposure claims.'
            treatment = 'Metadata recorded only. No receipts or verifier response read; no correctness or scheduling fact inferred beyond user instruction.'
        },
        [ordered]@{
            path = $packetPrefix + 'AUTHOR_SOURCE_BINDING.json'
            ranges = @(@(1,22))
            content = 'Four author-original path/hash/size provenance records.'
            treatment = 'Original files not opened or hashed; no author assessment imported.'
        },
        [ordered]@{
            path = $packetPrefix + 'PROOF.md'
            ranges = @(@(3,7),@(431,431),@(667,667))
            content = 'Candidate/provenance language and old D2 module/erratum references.'
            treatment = 'Only the supplied mathematical chain used. Unread author modules and historical statuses are not premises.'
        },
        [ordered]@{
            path = 'inputs/c107/corpus_text/8b1e9947f8dd707ad4a63d1a32ab78560ddd79b9.txt'
            ranges = @(@(1,3),@(11,11),@(162,170))
            content = 'Complete-new-proof, author-only, antecedent/new contribution, and negative verified-near-root language in the authorized prior original.'
            treatment = 'Historical characterization disregarded. Mathematical content compared only for limited nearest-prior scope; old chain not reaccepted.'
        },
        [ordered]@{
            path = 'inputs/c107/corpus_text/34ce50ebb626a991ad2b9a11275a435b719d0817.txt'
            ranges = @(@(1,3),@(71,81),@(262,274))
            content = 'Historical complete/new/frozen language; successful numerical-output claims; contribution labels; no-root/UNRESOLVED and retrieval-error statements.'
            treatment = 'No numerical output or predecessor verdict revalidated. These labels do not support the present correctness or novelty finding.'
        }
    )
    independent_reconstruction_before_external_review_exposure = $true
    exposure_to_other_review_conclusions = $false
    private_reasoning_exported = $false
    actions = [ordered]@{
        descendants_spawned = 0
        author_contacts = 0
        search_or_memory_calls = 0
        verification_service_calls = 0
        goal_git_service_config_account_permission_database_actions = 0
        scattering_scans = 0
        lean_or_installs = 0
        context_self_close = $false
    }
}

$finalStatus = [ordered]@{
    role = 'Q2'
    task = 'T033 / CB-7H-01 / review_candidate001'
    frozen_utc = $timestamp
    state = 'INITIAL_REPORT_FROZEN'
    terminal_verdict = 'CHECKPOINT'
    mathematical_correctness = 'All four scoped conclusions independently reconstructed under the designated classical dependency boundary'
    first_unsupported_line = 'NONE within the four submitted conclusions'
    actual_mathematical_errors_found = @()
    carrying_patch_proposed = $false
    reviewer_authored_expansions = 'Sections 2, 4, 5 and 6 contain independent expanded derivations; adoption into a revised carrying proof requires another nonauthor audit and a new binding'
    novelty = 'Limited comparison with two FULL-read cores only; transitive prior audit partial; current earlier drafts and broader firstness unresolved'
    physical_scope = 'Actual finite positive-radius sphere-augmented solutions on both own exteriors; disconnected materials; common new exposed sphere walls; growing support; no limiting material'
    original_cb_sc_complete = $false
    first_open_terminal_arrow = 'Construct or exclude a complete original-p two-material correction with all old/new wall and source feedback and cumulative admissible geometry costs paid.'
    independent_service_status = 'NOT_SUBMITTED'
    input_bindings_match = $true
    initial_report = [ordered]@{
        path = 'INITIAL_REPORT.md'
        sha256 = $reportHash
        immutable = $true
        corrections = 'Numbered addenda only'
    }
    owned_contexts_opened = 0
    pending_requests = @()
    return_mode = 'Return normally; do not self-close; only M schedules'
}

foreach ($entry in @(
    @{name='READ_BINDING.json'; data=$readBinding},
    @{name='EXPOSURE.json'; data=$exposure},
    @{name='FINAL_STATUS.json'; data=$finalStatus}
)) {
    $json = $entry.data | ConvertTo-Json -Depth 16
    [System.IO.File]::WriteAllText((Join-Path $q2Root $entry.name), $json + [Environment]::NewLine, $utf8NoBom)
}

$outputNames = @('INITIAL_REPORT.md','READ_BINDING.json','EXPOSURE.json','FINAL_STATUS.json','verify_and_bind.ps1')
$outputChecks = foreach ($name in $outputNames) {
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $q2Root $name)).Hash.ToLowerInvariant()
    "$hash  $name"
}
[System.IO.File]::WriteAllText((Join-Path $q2Root 'CHECKSUMS.sha256'), ($outputChecks -join [Environment]::NewLine) + [Environment]::NewLine, $utf8NoBom)
(Get-Item -LiteralPath $reportPath).IsReadOnly = $true

[ordered]@{
    state='INITIAL_REPORT_FROZEN'
    report_sha256=$reportHash
    input_count=$records.Count
    input_manifest_matches=$manifestChecks.Count
    frozen_binding_matches=$frozenChecks.Count
    outputs=$outputNames + @('CHECKSUMS.sha256')
    terminal_verdict='CHECKPOINT'
} | ConvertTo-Json -Depth 4
