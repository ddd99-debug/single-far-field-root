# Reproduce from the R1 workspace root. Reads only this workspace.
# Creates/refreshes only results/R009_R1 validation metadata and checksum manifest.
$ErrorActionPreference = 'Stop'
$reviewBase = (Resolve-Path -LiteralPath '.').Path
$reviewOut = (Resolve-Path -LiteralPath 'results/R009_R1').Path
if (-not $reviewOut.StartsWith($reviewBase + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
    throw 'Output directory escaped the workspace.'
}
$reviewRequired = @(
    'FIRST_REPORT_004.md', 'FIRST_REPORT_FREEZE_004.json',
    'PERSONAL_RECONSTRUCTION_004.md', 'RESULT_004.md',
    'READ_LEDGER_004.json', 'STATE_DELTA_004.json',
    'DEPENDENCY_GRAPH_004.mmd', 'EXECUTION_LOG_004.json',
    'EXACT_COEFFICIENT_CHECK_004.js', 'EXACT_COEFFICIENT_LOG_004.json',
    'MEMORY_INIT_REQUEST_004.json', 'MEMORY_INIT_RESPONSE_004.json',
    'MEMORY_PROOF_004.json', 'MEMORY_AUDIT_FINDING_004.json',
    'MEMORY_BRANCH_FINAL_004.json', 'PYTHON_ATTEMPT_FAILURE_004.json'
)
foreach ($reviewName in $reviewRequired) {
    if (-not (Test-Path -LiteralPath (Join-Path $reviewOut $reviewName) -PathType Leaf)) {
        throw "Missing required artifact: $reviewName"
    }
}
$reviewBinding = Get-Content -LiteralPath 'input/FROZEN_REVIEW_BINDING.json' -Raw | ConvertFrom-Json
$reviewInputChecks = foreach ($reviewEntry in $reviewBinding) {
    if ($reviewEntry.relative -in @(
        'input/frozen_MAIN_002/ACTUAL_OVAL_COVARIANCE_002.md',
        'input/frozen_MAIN_002/PERSONAL_DERIVATION_002.md'
    )) {
        $reviewActual = (Get-FileHash -Algorithm SHA256 -LiteralPath $reviewEntry.relative).Hash.ToLowerInvariant()
        $reviewBytes = (Get-Item -LiteralPath $reviewEntry.relative).Length
        if ($reviewActual -ne $reviewEntry.sha256 -or $reviewBytes -ne $reviewEntry.bytes) {
            throw "Frozen input mismatch: $($reviewEntry.relative)"
        }
        [pscustomobject]@{path=$reviewEntry.relative;sha256=$reviewActual;bytes=$reviewBytes;match=$true}
    }
}
$reviewActivation = Get-Content -LiteralPath 'input/ACTIVATION_BINDING.json' -Raw | ConvertFrom-Json
$reviewProblemHash = (Get-FileHash -Algorithm SHA256 -LiteralPath 'data/cb2d/CB2D-R001-20261016.md').Hash.ToLowerInvariant()
if ($reviewProblemHash -ne $reviewActivation.problem_sha256) { throw 'Original problem hash mismatch.' }
$reviewFreeze = Get-Content -LiteralPath (Join-Path $reviewOut 'FIRST_REPORT_FREEZE_004.json') -Raw | ConvertFrom-Json
$reviewFirstHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $reviewFreeze.file).Hash.ToLowerInvariant()
if ($reviewFirstHash -ne $reviewFreeze.sha256) { throw 'Immutable first report changed.' }
$reviewProofHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $reviewOut 'PERSONAL_RECONSTRUCTION_004.md')).Hash.ToLowerInvariant()
$reviewMemoryProof = Get-Content -LiteralPath (Join-Path $reviewOut 'MEMORY_PROOF_004.json') -Raw | ConvertFrom-Json
if ($reviewProofHash -ne $reviewMemoryProof.request.record.artifact_sha256) { throw 'Proof and native memory hash differ.' }
$reviewState = Get-Content -LiteralPath (Join-Path $reviewOut 'STATE_DELTA_004.json') -Raw | ConvertFrom-Json
if ($reviewState.terminal_verdict -ne 'CHECKPOINT' -or $reviewState.report_kind -ne 'AUDIT_FINDING_ONLY') {
    throw 'Unexpected report status.'
}
if ($reviewState.claim_change.promotion -or $reviewState.unchanged.r009_closed) { throw 'Unexpected promotion or R009 closure.' }
$reviewExact = Get-Content -LiteralPath (Join-Path $reviewOut 'EXACT_COEFFICIENT_LOG_004.json') -Raw | ConvertFrom-Json
if ($reviewExact.rows.Count -ne 17 -or $reviewExact.outer_quadratic_coefficient -ne '-1/4') {
    throw 'Unexpected exact-check log.'
}
foreach ($reviewRow in $reviewExact.rows) {
    if (-not $reviewRow.exact -or $reviewRow.LJ_normalized_coefficient -ne '0' -or
        $reviewRow.LQ_normalized_coefficient -ne $reviewRow.Jprime_normalized_coefficient) {
        throw 'Exact coefficient log contains a failed equality.'
    }
}
$reviewJsonFiles = @(Get-ChildItem -LiteralPath $reviewOut -File -Filter '*.json')
foreach ($reviewJson in $reviewJsonFiles) {
    $null = Get-Content -LiteralPath $reviewJson.FullName -Raw | ConvertFrom-Json
}
$reviewLog = [ordered]@{
    validated_at_utc=[DateTime]::UtcNow.ToString('o')
    kind='artifact integrity and scoped-state validation; not mathematical proof certification'
    frozen_inputs=$reviewInputChecks
    original_problem_sha256=$reviewProblemHash
    first_report_sha256=$reviewFirstHash
    first_report_unchanged=$true
    final_reconstruction_sha256=$reviewProofHash
    proof_native_memory_hash_matches=$true
    required_artifacts_present=$true
    json_files_parsed_before_this_log=$reviewJsonFiles.Count
    exact_coefficient_rows=17
    exact_outer_quadratic_coefficient='-1/4'
    report_kind=$reviewState.report_kind
    terminal_verdict=$reviewState.terminal_verdict
    grade='D'
    promotion=$false
    r009_closed=$false
    T0=$reviewActivation.T0_utc
    hard_end=$reviewActivation.HARD_END_utc
    intermediate_check_note='BINDING_AND_FREEZE_CHECK_004.json records a prior reconstruction hash before final dependency ordering and notation clarification; this log identifies the final proof.'
}
$reviewLog | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $reviewOut 'FINAL_VALIDATION_004.json') -Encoding utf8
$reviewFiles = @(Get-ChildItem -LiteralPath $reviewOut -File | Where-Object { $_.Name -ne 'CHECKSUMS_004.sha256' } | Sort-Object Name)
$reviewLines = foreach ($reviewFile in $reviewFiles) {
    $reviewHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $reviewFile.FullName).Hash.ToLowerInvariant()
    $reviewRelative = [IO.Path]::GetRelativePath($reviewBase, $reviewFile.FullName).Replace('\','/')
    "$reviewHash  $reviewRelative"
}
$reviewManifest = Join-Path $reviewOut 'CHECKSUMS_004.sha256'
$reviewLines | Set-Content -LiteralPath $reviewManifest -Encoding utf8
foreach ($reviewLine in (Get-Content -LiteralPath $reviewManifest)) {
    if ($reviewLine -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Malformed checksum line.' }
    $reviewExpectedHash = $Matches[1]
    $reviewRelativePath = $Matches[2]
    $reviewResolved = (Resolve-Path -LiteralPath (Join-Path $reviewBase $reviewRelativePath)).Path
    if (-not $reviewResolved.StartsWith($reviewOut + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) {
        throw 'Checksum target outside this review output directory.'
    }
    $reviewComputed = (Get-FileHash -Algorithm SHA256 -LiteralPath $reviewResolved).Hash.ToLowerInvariant()
    if ($reviewComputed -ne $reviewExpectedHash) { throw "Checksum mismatch: $reviewRelativePath" }
}
[pscustomobject]@{
    all_final_checks_passed=$true
    artifacts_hashed_and_verified=$reviewFiles.Count
    first_report_sha256=$reviewFirstHash
    reconstruction_sha256=$reviewProofHash
    checksum_manifest_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $reviewManifest).Hash.ToLowerInvariant()
    verdict='CHECKPOINT'
    finding_kind='AUDIT_FINDING_ONLY'
    grade='D'
    r009_closed=$false
} | ConvertTo-Json -Depth 4

