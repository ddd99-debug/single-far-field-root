$ErrorActionPreference = 'Stop'
$c2Workspace = (Get-Location).Path
$c2Root = Join-Path $c2Workspace 'results/c018_topology/T033/route_C/second_author'
if ([IO.Path]::GetFullPath($PSScriptRoot) -ne [IO.Path]::GetFullPath($c2Root)) {
    throw 'Run from the authorized generation workspace; script must be in the C2 directory.'
}
$c2Stamp = [DateTime]::UtcNow.ToString('o')
$c2RelativeSources = @(
    'results/c018_topology/T033/input_binding/TASK.md',
    'results/c018_topology/T033/OBJECT_AND_SCOPE.md',
    'results/c018_topology/T033/route_D/D002_ACTUAL_REMOTE_RESPONSE_SIGN_TEST.md',
    'results/c018_topology/T033/route_D/D003_FULL_DETACHED_BALL_RESPONSE.md',
    'results/c018_topology/T033/route_C/C006_FINITE_CONNECTED_ACTUAL_RESPONSE.md',
    'results/c018_topology/T033/route_C/C007_ACTUAL_NECK_COST_AND_STALLING.md',
    'results/c018_topology/T033/route_C/C009_EXPOSED_ROOT_CLOSURE.md',
    'inputs/c107/corpus_text/34ce50ebb626a991ad2b9a11275a435b719d0817.txt',
    'inputs/c107/corpus_text/690974d442c2316cd8bfd7b91b2c8c91885a408b.txt',
    'inputs/c107/corpus_text/8b1e9947f8dd707ad4a63d1a32ab78560ddd79b9.txt',
    'inputs/c107/corpus_text/40f4c6611b04894875605629f75bbd6a31ade4f2.txt',
    'inputs/c107/corpus_text/a67f1c58f873ebf7316c2e1d47a4a6526abe4176.txt',
    'inputs/c107/corpus_text/d056596fb0a5597298bff152c1d871288e5cb95a.txt',
    'results/c018_topology/T033/route_D/D005_FINITE_ENSEMBLE_AND_CAP_COST.md',
    'results/c018_topology/T033/route_D/D006_CORRELATED_BACKWARD_PAIR_RESPONSE.md',
    'results/c018_topology/T033/route_D/D006_ERRATUM001_ANGULAR_REMAINDER.md',
    'results/c018_topology/T033/route_D/D007_ANGULAR_AVERAGING_AND_FULL_ARRAY_GAP.md',
    'results/c018_topology/T033/prompt_lineage/ROOT_ROTATION_SOURCE_INPUT_001.md',
    'inputs/c107/corpus_text/2510ec7a0f211aa85c758399a6a924e4380ab175.txt',
    'inputs/c107/corpus_text/cdad81ec9fee00ed3443a4e0dd0233f144d5a013.txt',
    'inputs/c107/corpus_text/88b3182f810ea8396ae6c0a39e3c031e3820e2c8.txt',
    'inputs/c107/corpus_text/b00e0081328f4c918aa3fdd5d8ac03b96e98eb0c.txt',
    'results/c018_topology/T002/authors/B/STATEMENT.md',
    'inputs/continuation_077/phase071/SUBMITTED_STATEMENT.md',
    'inputs/c107/corpus_text/a2fc78519d74fbfade696186b20e9b9d1e6a9ed3.txt'
)
$c2SnapshotRoot = Join-Path $c2Root 'source_snapshots'
New-Item -ItemType Directory -Force -Path $c2SnapshotRoot | Out-Null
$c2SourceRecords = foreach ($c2Relative in $c2RelativeSources) {
    $c2Source = Join-Path $c2Workspace $c2Relative
    $c2Digest = (Get-FileHash -LiteralPath $c2Source -Algorithm SHA256).Hash.ToLowerInvariant()
    $c2Snap = $null
    if ($c2Relative -match '/route_D/D00[567]') {
        $c2Name = Split-Path $c2Source -Leaf
        $c2Dest = Join-Path $c2SnapshotRoot $c2Name
        if (Test-Path -LiteralPath $c2Dest) {
            if ((Get-FileHash -LiteralPath $c2Dest -Algorithm SHA256).Hash.ToLowerInvariant() -ne $c2Digest) {
                throw "Existing source snapshot differs: $c2Name. Preserve it and version the new input."
            }
        } else {
            Copy-Item -LiteralPath $c2Source -Destination $c2Dest
        }
        $c2Snap = 'source_snapshots/' + $c2Name
    }
    $c2ReadScope = 'FULL_TEXT_READ_BY_AUTHOR'
    if ($c2Relative -like '*a2fc78519d74fbfade696186b20e9b9d1e6a9ed3.txt') {
        $c2ReadScope = 'FULL selected carrying C033 statement/proof lines149-302, including finite-order boundary lemma and exposed-contact proofs. Additional neighboring lines121-148 and303-314 read for context; entire enclosing compilation NOT read or imported.'
    }
    [ordered]@{
        path = $c2Relative
        sha256 = $c2Digest
        bytes = (Get-Item -LiteralPath $c2Source).Length
        reading_scope = $c2ReadScope
        mathematical_use = 'See DEPENDENCY_SCOPE.md; full read does not mean every section is imported.'
        captured_at_utc = $c2Stamp
        immutable_local_snapshot = $c2Snap
    }
}
@{ sources = @($c2SourceRecords); index_usage = 'Targeted CLAIM_INDEX/BLOB_INDEX navigation only, not a full corpus audit.' } |
    ConvertTo-Json -Depth 8 | Set-Content -Encoding utf8 (Join-Path $c2Root 'SOURCE_READS.json')

$c2Registry = [ordered]@{
    role = 'independent author C2'
    problem_id = 'c018_topology/T033'
    stage = 'CB-7H-01'
    RH_MODE = 'RETHLAS_ONLY'
    lead_reference_supplied = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
    own_native_uuid = 'UNKNOWN'
    requested_model = 'gpt-6-astra'
    requested_reasoning_effort = 'ultra'
    requested_fork = $false
    observed_backend = 'UNKNOWN'
    observed_reasoning_configuration = 'UNKNOWN; no model test or config inspection performed'
    speed = 'FAST_UNCONFIRMED'
    descendants_created_by_this_role = 0
    first_observed_tool_utc = '2026-10-07 21:55:45 UTC'
    inherited_T0 = '21:11:19Z; unchanged'
    inherited_hard_end = '04:11:19Z; unchanged'
    allowed_history = 'Current dispatch/amendments, bound task/scope, directed C107 cores and named current route files.'
    sole_write_directory = $c2Root
    status = 'BOUNDED_AUTHOR_RETURN_READY; NO_CONTEXT_CLOSE_ACTION'
    own_proof_service_requests = 0
    own_outstanding_child_requests = @()
    lifecycle_actions = @()
    forbidden_actions_performed = @()
    other_roles_request_state = 'NOT_INSPECTED_BY_C2'
    recorded_at_utc = $c2Stamp
}
$c2Registry | ConvertTo-Json -Depth 8 | Set-Content -Encoding utf8 (Join-Path $c2Root 'ROLE_REGISTRY.json')

$c2Delta = [ordered]@{
    verdict = 'CHECKPOINT'
    category = 'AUTHOR_RESEARCH'
    canonical_change_requested = $false
    CB = 'UNRESOLVED'
    SC = 'UNRESOLVED'
    truth_axis = 'Scoped author derivations plus an actual sphere-pair countertest; no independent acceptance.'
    targeted_novelty_axis = 'phase063 cone, phase065 ball response/costs and optical identity are reuse; global novelty UNKNOWN.'
    actual_state_axis = 'Local analytic files and byte binding only; no descendants or lifecycle/service/Goal/Git/config/account/DB action.'
    terminal_axis = 'No exact pair, full-class uniqueness, near-root, or useful finite connected full correction.'
    proof_service = 'NOT_SUBMITTED'
    independent_review = 'NOT_RUN'
    formalization = 'NOT_FORMALIZED'
    original_single_member_assignment = 'Complete scoped author proof in PROOF.md; L2 closure and exact/strong/bounded-support nonreach separated.'
    active_mechanism_input = 'ROTATION_FOLLOWTHROUGH pays finite anisotropic response and tests selected geometry against full old C033 contact proof. C2-004/C2-005 retain original D006 repair/countertest; matching M erratum read; D007 L2 averaging unaffected.'
    first_open_arrow = 'Corrected correlated two-material response -> contact-compatible finite full-residual correction with useful cumulative support, interaction and strong-root budgets for the recomputed actual fields.'
    final_ready_written = $false
    root_pause_or_archive_requested_by_leaf = $false
    recorded_at_utc = $c2Stamp
}
$c2Delta | ConvertTo-Json -Depth 8 | Set-Content -Encoding utf8 (Join-Path $c2Root 'STATE_DELTA.json')

$c2Events = @(
    @{event='input_path_recovery'; detail='input_binding/OBJECT_AND_SCOPE.md absent; correct T033/OBJECT_AND_SCOPE.md found and read FULL. This was a path error, not a denied service.'},
    @{event='prior_screen'; detail='Initial broad index output truncated; refined exact entries identified phase063/P_CORE as old positive-cone proof. Directed cores read in full.'},
    @{event='first_calculation'; detail='C2_001 saved Gaussian annular L2 calculation before the requested 22:10Z coordination aim.'},
    @{event='actual_correlation'; detail='Optical tangent and cap combined into bounded-support error floor and coefficient/location cost.'},
    @{event='D006_test'; detail='Source reciprocity and L2 formula reconstructed; angular product remainder corrected and refuted by actual sphere pair with full tail.'},
    @{event='later_erratum'; detail='M independently issued D006 erratum; FULL-read together with D007. No acceptance existed. C2 does not claim exclusive discovery.'},
    @{event='no_service_retry'; detail='No memory/search/fresh service called or retried; no numerical scattering, floats, optimization or model tests.'},
    @{event='metadata_parser_repair'; detail='Binding script attempt1 had a foreach-pipe parser error before execution; original preserved. Attempt2 succeeded with17 sources/23 output hashes. See BINDING_EXECUTION_LOG.txt.'},
    @{event='queued_rotation_followthrough'; detail='ROOT prompt read FULL; full anisotropic capacity response and finite margin derived separately; old complete C033 selected proof read and applied to a selected actual quarter-turn ellipsoid pole/arc. No all-rotation exclusion or cumulative bound asserted.'}
)
$c2EventLines = foreach ($c2Event in $c2Events) { $c2Event | ConvertTo-Json -Compress }
$c2EventLines | Set-Content -Encoding utf8 (Join-Path $c2Root 'EXECUTION_EVENTS.jsonl')

$c2Files = Get-ChildItem -LiteralPath $c2Root -File -Recurse |
    Where-Object { $_.Name -notin @('CHECKSUMS.sha256','CHECKSUM_READBACK.json') } |
    Sort-Object FullName
$c2Lines = foreach ($c2File in $c2Files) {
    $c2RelativeOutput = [IO.Path]::GetRelativePath($c2Root,$c2File.FullName).Replace('\','/')
    $c2Hash = (Get-FileHash -LiteralPath $c2File.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $c2Hash + '  ' + $c2RelativeOutput
}
$c2ChecksumPath = Join-Path $c2Root 'CHECKSUMS.sha256'
$c2Lines | Set-Content -Encoding utf8 $c2ChecksumPath
$c2Checks = foreach ($c2Line in Get-Content -LiteralPath $c2ChecksumPath) {
    if ($c2Line -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed checksum record.' }
    $c2Expected = $Matches[1]
    $c2CheckRelative = $Matches[2]
    $c2Actual = (Get-FileHash -LiteralPath (Join-Path $c2Root $c2CheckRelative) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($c2Actual -ne $c2Expected) { throw "Checksum mismatch: $c2CheckRelative" }
    @{ path=$c2CheckRelative; matches=$true }
}
$c2CheckReport = @{ recorded_at_utc=$c2Stamp; checked_count=@($c2Checks).Count; all_match=$true; checks=@($c2Checks); mathematical_verification=$false }
$c2CheckReport | ConvertTo-Json -Depth 8 | Set-Content -Encoding utf8 (Join-Path $c2Root 'CHECKSUM_READBACK.json')
@{ source_count=@($c2SourceRecords).Count; checksum_count=@($c2Checks).Count; all_match=$true; author_directory=$c2Root } | ConvertTo-Json -Compress
