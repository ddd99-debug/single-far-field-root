$ErrorActionPreference = 'Stop'
$c141Root = (Get-Location).Path
$c141Out = Join-Path $c141Root 'results/c141'
$c141ManifestPath = Join-Path $c141Out 'REVIEW_READY.json'
$c141Utf8 = New-Object System.Text.UTF8Encoding($false)
if (Test-Path -LiteralPath $c141ManifestPath) {
    throw 'A frozen REVIEW_READY.json already exists. Preserve it; do not silently refreeze.'
}
if (Test-Path -LiteralPath (Join-Path $c141Out 'blueprint_verified.md')) {
    throw 'Unexpected verified blueprint: no independent review is being claimed by this author.'
}

function Get-C141FrozenFile([string]$FullPath) {
    $bytes = [System.IO.File]::ReadAllBytes($FullPath)
    $sha = [System.Security.Cryptography.SHA256]::Create()
    try {
        $relative = $FullPath.Substring($c141Root.Length).TrimStart([char[]]'\/').Replace('\', '/')
        [ordered]@{
            path = $relative
            bytes = $bytes.Length
            sha256 = [System.BitConverter]::ToString($sha.ComputeHash($bytes)).Replace('-', '').ToLowerInvariant()
        }
    } finally { $sha.Dispose() }
}

$proofPath = Join-Path $c141Out 'PROOF.md'
$taskPath = Join-Path $c141Root 'data/c141.md'
$proof = [System.IO.File]::ReadAllText($proofPath)
$task = [System.IO.File]::ReadAllText($taskPath)
$sourceCheck = [System.IO.File]::ReadAllText((Join-Path $c141Out 'SOURCE_CHECK.json')) | ConvertFrom-Json
$inputBinding = [System.IO.File]::ReadAllText((Join-Path $c141Root 'data/c141.refs/INPUT_BINDING.json')) | ConvertFrom-Json
$taskDeclared = @($inputBinding.files | Where-Object { $_.file -eq 'TASK.md' })[0]
$taskMeasured = Get-C141FrozenFile $taskPath
$verbatim = $proof.Contains($task)
$hasFinal = $proof.Contains('# theorem T_pro_all')
$sourceMatch = $sourceCheck.all_match -and $sourceCheck.C048_request_1.statement_matches -and $sourceCheck.C048_request_1.proof_matches
$taskMatch = $taskMeasured.sha256 -eq $taskDeclared.sha256 -and $taskMeasured.bytes -eq $taskDeclared.bytes
if (-not $verbatim -or -not $hasFinal -or -not $sourceMatch -or -not $taskMatch) {
    throw 'Pre-freeze input, source, or exact-statement check failed.'
}
[System.IO.File]::WriteAllBytes((Join-Path $c141Out 'blueprint.md'), [System.IO.File]::ReadAllBytes($proofPath))
$precheck = [ordered]@{
    full_original_task_embedded_verbatim = $verbatim
    original_task_matches_fixed_input_binding = $taskMatch
    final_target_section_present = $hasFinal
    historical_source_checks_match = $sourceMatch
    historical_source_count = @($sourceCheck.sources).Count
    proof_blueprint_byte_identical = ((Get-C141FrozenFile $proofPath).sha256 -eq (Get-C141FrozenFile (Join-Path $c141Out 'blueprint.md')).sha256)
    mathematical_verification = 'NOT_PERFORMED_BY_THIS_SCRIPT'
    independent_review = 'PENDING_COORDINATOR'
}
[System.IO.File]::WriteAllText((Join-Path $c141Out 'FREEZE_CHECK.json'), ($precheck | ConvertTo-Json -Depth 8) + "`n", $c141Utf8)

$packetFiles = @(
    Get-ChildItem -LiteralPath $c141Out -File | Where-Object { $_.Name -notin @('REVIEW_READY.json', 'CHECKSUMS.sha256') }
    Get-ChildItem -LiteralPath (Join-Path $c141Root 'memory/c141') -File
) | Sort-Object FullName
$files = @($packetFiles | ForEach-Object { Get-C141FrozenFile $_.FullName })
$checksumText = (($files | ForEach-Object { $_.sha256 + '  ' + $_.path }) -join "`n") + "`n"
$checksumPath = Join-Path $c141Out 'CHECKSUMS.sha256'
[System.IO.File]::WriteAllText($checksumPath, $checksumText, $c141Utf8)
$files += Get-C141FrozenFile $checksumPath

$carryingNames = @(
    'C048_P.md', 'C048_S.md', 'C048_req1.json', 'C048_resp1_body.json', 'C048_ACCEPT.md',
    'C140_PROOF.md', 'C140_DEPENDENCIES.md', 'C140_DOMAIN_AND_ENDS.md', 'C140_ACCEPTANCE.json', 'C140_review_001_ACTUAL_RESPONSE.json',
    'C139_PROOF.md', 'C139_DEPENDENCIES.md', 'C139_ACCEPTANCE.json', 'C139_review_001_ACTUAL_RESPONSE.json'
)
$carrying = @($sourceCheck.sources | Where-Object { $_.local_name -in $carryingNames } | ForEach-Object {
    [ordered]@{
        local_path = 'data/c141.refs/' + $_.local_name
        repository = 'ddd99-debug/single-far-field-root'
        fixed_commit = $_.ref
        fixed_remote_path = $_.path
        bytes = $_.measured.bytes
        sha256 = $_.measured.sha256
        git_blob_sha1 = $_.measured.git_blob_sha1
    }
})
$proofMeasured = Get-C141FrozenFile $proofPath
$manifest = [ordered]@{
    task = 'C141'
    problem_id = 'c141'
    run_id = 'C141_20261015T134639Z'
    frozen_at_utc = [DateTime]::UtcNow.ToString('o')
    immutable_T0_utc = '2026-10-15T13:46:39Z'
    HARD_END_utc = '2026-10-15T17:46:39Z'
    RH_MODE = 'RETHLAS_ONLY'
    HISTORY_VISIBILITY = 'V2_FULL_HISTORY'
    ready_for_coordinator_owned_native_review = $true
    object_kind = 'COMPLETE_MATURE_AUTHOR_CANDIDATE'
    theorem = 'T_pro_all'
    full_target = $true
    restricted_intermediate_only = $false
    exact_scope = 'Every real k>0, prolate reference axis b, independently fixed arbitrary real unit direction d, original coefficient-one exp(ik d.x), complete complex far field, and every task-defined smooth CB competitor; no added relative-position, focal inclusion, symmetry, smallness, simplicity, or direction assumption.'
    verdict = 'CHECKPOINT'
    independent_acceptance = $false
    verified_blueprint_created = $false
    author_identified_mathematical_gaps = @()
    first_open_arrow = 'exact frozen full T_pro_all packet and carrying sources -> coordinator-owned independent native review binding the exact bytes'
    independent_review_dispatched_by_author = $false
    Horizon_dispatched_by_author = $false
    new_actors_spawned = 0
    model_requested = 'gpt-6-astra'
    effort_requested = 'ultra'
    tier_requested = 'priority'
    backend_attestation = 'UNKNOWN'
    proof = $proofMeasured
    input = [ordered]@{ fixed_commit = $taskDeclared.ref; fixed_remote_path = $taskDeclared.path; local = $taskMeasured }
    files = @($files)
    carrying_read_only_sources = $carrying
    unaccepted_context = @($sourceCheck.coordinator_notes)
    source_identity_record = 'results/c141/SOURCE_CHECK.json'
    no_predecessor_packages_recopied = $true
    remote_upload_by_author = $false
    coordinator_action = 'Submit this exact frozen full proof together with the carrying originals; preserve actual review returns and repairs separately.'
    manifest_hash_rule = 'The manifest does not contain its own hash. Its hash is returned after creation; CHECKSUMS excludes itself and this manifest.'
}
[System.IO.File]::WriteAllText($c141ManifestPath, ($manifest | ConvertTo-Json -Depth 24) + "`n", $c141Utf8)

$readback = [System.IO.File]::ReadAllText($c141ManifestPath) | ConvertFrom-Json
foreach ($entry in $readback.files) {
    $again = Get-C141FrozenFile (Join-Path $c141Root $entry.path)
    if ($again.sha256 -ne $entry.sha256 -or $again.bytes -ne $entry.bytes) { throw ('Frozen readback mismatch: ' + $entry.path) }
}
foreach ($entry in $readback.carrying_read_only_sources) {
    $again = Get-C141FrozenFile (Join-Path $c141Root $entry.local_path)
    if ($again.sha256 -ne $entry.sha256 -or $again.bytes -ne $entry.bytes) { throw ('Source readback mismatch: ' + $entry.local_path) }
}
[ordered]@{
    ready = $true
    theorem = $readback.theorem
    full_target = $readback.full_target
    verdict = $readback.verdict
    frozen_at_utc = $readback.frozen_at_utc
    proof = $readback.proof
    manifest = Get-C141FrozenFile $c141ManifestPath
    frozen_files_read_back = @($readback.files).Count
    carrying_sources_read_back = @($readback.carrying_read_only_sources).Count
    all_readbacks_match = $true
} | ConvertTo-Json -Depth 8
