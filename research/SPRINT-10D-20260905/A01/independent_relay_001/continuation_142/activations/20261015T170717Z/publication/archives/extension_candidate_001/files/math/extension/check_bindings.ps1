param(
    [string]$ReportName = 'BINDING_CHECK.json',
    [string]$LineageName = 'LINEAGE.json'
)
$ErrorActionPreference = 'Stop'
$workspace = [System.IO.Path]::GetFullPath((Get-Location).Path)
$extensionRoot = [System.IO.Path]::GetFullPath((Join-Path $workspace 'results/c142/extension'))
$utf8 = New-Object System.Text.UTF8Encoding($false)
function Workspace-Path([string]$Relative) {
    $candidatePath = [System.IO.Path]::GetFullPath((Join-Path $workspace $Relative))
    if (-not $candidatePath.StartsWith($workspace + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "Outside-workspace path rejected: $Relative"
    }
    return $candidatePath
}
function Measure-Local([string]$Relative) {
    $measuredPath = Workspace-Path $Relative
    $entry = Get-Item -LiteralPath $measuredPath
    [pscustomobject]@{
        path = $Relative
        bytes = $entry.Length
        sha256 = (Get-FileHash -LiteralPath $measuredPath -Algorithm SHA256).Hash.ToLowerInvariant()
    }
}
function Read-Json([string]$Relative) {
    Get-Content -LiteralPath (Workspace-Path $Relative) -Raw | ConvertFrom-Json
}
function Output-Path([string]$Name) {
    if ([System.IO.Path]::GetFileName($Name) -cne $Name) { throw 'Output must be a filename in extension/.' }
    $outputPath = [System.IO.Path]::GetFullPath((Join-Path $extensionRoot $Name))
    if (-not $outputPath.StartsWith($extensionRoot + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Output escaped extension/.' }
    if (Test-Path -LiteralPath $outputPath) { throw "Preserve existing output; choose a fresh name: $Name" }
    return $outputPath
}
$reportPath = Output-Path $ReportName
$lineagePath = Output-Path $LineageName
$ready = Read-Json 'results/c142/REVIEW_READY.json'
$acceptance = Read-Json 'results/c142/ACCEPTANCE.json'
$gate = Read-Json 'results/c142/EXTENSION_GATE.json'
$requestBinding = Read-Json 'results/c142/review_001/REQUEST_BINDING.json'
$nativeRequest = Read-Json 'results/c142/review_001/NATIVE_REQUEST_BINDING.json'
$nativeReturn = Read-Json 'results/c142/review_001/NATIVE_RETURN_BINDING.json'
$finalPacket = Read-Json 'results/c142/review_001/FINAL_PACKET_BINDING.json'
$request = Read-Json 'results/c142/review_001/REQUEST.json'
$actual = Read-Json 'results/c142/review_001/ACTUAL_RESPONSE.json'
$native = Read-Json 'results/c142/review_001/NATIVE_VERIFICATION.json'
$mainFiles = @()
foreach ($entry in $ready.files) {
    $working = Measure-Local $entry.working_path
    $frozen = Measure-Local $entry.frozen_path
    $mainFiles += [pscustomobject]@{
        name = $entry.name
        declared_sha256 = $entry.sha256
        working = $working
        frozen = $frozen
        unchanged = ($working.sha256 -eq $entry.sha256 -and $frozen.sha256 -eq $entry.sha256 -and $working.bytes -eq $entry.bytes -and $frozen.bytes -eq $entry.bytes)
    }
}
$reviewFiles = @()
foreach ($entry in $requestBinding.files) {
    $measured = Measure-Local ('results/c142/review_001/' + $entry.file)
    $reviewFiles += [pscustomobject]@{
        file = $entry.file
        declared_sha256 = $entry.sha256
        measured = $measured
        unchanged = ($measured.sha256 -eq $entry.sha256 -and $measured.bytes -eq $entry.bytes)
    }
}
$sourceManifest = Read-Json 'data/c142.refs/SOURCE_BINDINGS.json'
$sources = @()
foreach ($source in $sourceManifest.sources) {
    $measured = Measure-Local ('data/c142.refs/' + $source.local_name)
    $sources += [pscustomobject]@{
        local = $measured
        supplied_remote_ref = $source.ref
        supplied_remote_path = $source.path
        declared_sha256 = $source.sha256
        declared_bytes = $source.bytes
        matches = ($measured.sha256 -eq $source.sha256 -and $measured.bytes -eq $source.bytes)
    }
}
$originalInputs = @()
foreach ($entry in $ready.exact_task_and_author_note_inputs) {
    $measured = Measure-Local $entry.local_path
    $originalInputs += [pscustomobject]@{
        local = $measured
        declared_sha256 = $entry.sha256
        matches = ($measured.sha256 -eq $entry.sha256 -and $measured.bytes -eq $entry.bytes)
    }
}
$newInputs = @(
    'results/c142/extension/INPUT_PROMPT.md',
    'results/c142/extension/INPUT_FOLLOWUPS.md',
    'data/c142.refs/COORDINATOR_EXTENSION_BOUND_002.md',
    'data/c142.refs/COORDINATOR_EXTENSION_BOUND_002_ERRATUM.md'
) | ForEach-Object { Measure-Local $_ }
$evidenceNames = @(
    'results/c142/ACCEPTANCE.json',
    'results/c142/EXTENSION_GATE.json',
    'results/c142/REVIEW_READY.json',
    'results/c142/FREEZE_CHECK.json',
    'results/c142/review_001/REQUEST.json',
    'results/c142/review_001/ACTUAL_RESPONSE.json',
    'results/c142/review_001/NATIVE_VERIFICATION.json',
    'results/c142/review_001/REQUEST_BINDING.json',
    'results/c142/review_001/NATIVE_REQUEST_BINDING.json',
    'results/c142/review_001/NATIVE_RETURN_BINDING.json',
    'results/c142/review_001/FINAL_PACKET_BINDING.json',
    'results/c142/review_001/DEPENDENCY_PROVISION.json',
    'results/c142/review_001/SUPPLEMENTAL_PROVISION.json',
    'results/c142/TOOL_AND_RUN_RECORD.md'
)
$evidence = @($evidenceNames | ForEach-Object { Measure-Local $_ })
$reqHash = (Measure-Local 'results/c142/review_001/REQUEST.json').sha256
$responseHash = (Measure-Local 'results/c142/review_001/ACTUAL_RESPONSE.json').sha256
$nativeHash = (Measure-Local 'results/c142/review_001/NATIVE_VERIFICATION.json').sha256
$mainProof = Get-Content -LiteralPath (Workspace-Path 'results/c142/PROOF.md') -Raw
$mainStatement = Get-Content -LiteralPath (Workspace-Path 'results/c142/STATEMENT.md') -Raw
$actualCanonical = ($actual | ConvertTo-Json -Depth 50 -Compress).Replace('\r\n','\n')
$nativeCanonical = ($native | ConvertTo-Json -Depth 50 -Compress).Replace('\r\n','\n')
$checks = [ordered]@{
    all_main_working_and_frozen_files_unchanged = (@($mainFiles | Where-Object { -not $_.unchanged }).Count -eq 0)
    all_review_packet_files_unchanged = (@($reviewFiles | Where-Object { -not $_.unchanged }).Count -eq 0)
    all_historical_source_sha256_and_byte_counts_match = (@($sources | Where-Object { -not $_.matches }).Count -eq 0)
    all_original_task_inputs_unchanged = (@($originalInputs | Where-Object { -not $_.matches }).Count -eq 0)
    main_proof_matches_user_bound_hash = ((Measure-Local 'results/c142/PROOF.md').sha256 -eq 'f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353')
    main_request_contains_frozen_proof_verbatim = $request.proof.Contains($mainProof)
    main_statement_contains_request_statement_verbatim = $mainStatement.Contains($request.statement)
    request_hash_matches_all_bindings = ($reqHash -eq $acceptance.request_sha256 -and $reqHash -eq $requestBinding.request_sha256 -and $reqHash -eq $nativeRequest.request_sha256 -and $reqHash -eq $nativeReturn.request_sha256 -and $reqHash -eq $finalPacket.request_sha256)
    actual_response_hash_matches_acceptance_and_gate = ($responseHash -eq $acceptance.response_sha256 -and $responseHash -eq $gate.main_response_sha256)
    native_return_hash_matches_binding = ($nativeHash -eq $nativeReturn.native_verification_sha256)
    actual_response_semantically_matches_native_return = ($actualCanonical -ceq $nativeCanonical)
    actual_main_correct_no_critical_errors_no_gaps = ($actual.verdict -eq 'correct' -and @($actual.verification_report.critical_errors).Count -eq 0 -and @($actual.verification_report.gaps).Count -eq 0)
    acceptance_and_gate_bind_same_main_proof = ($acceptance.proof_sha256 -eq $gate.main_proof_sha256 -and $acceptance.proof_sha256 -eq $ready.proof_sha256)
    gate_open_with_two_hours_remaining_at_check = ($gate.gate -eq 'OPEN' -and $gate.main_actual_correct -and $gate.remaining_to_closeout_seconds -gt 7200)
}
$allPassed = @($checks.Values | Where-Object { $_ -ne $true }).Count -eq 0
$timestamp = [DateTime]::UtcNow.ToString('o')
$report = [ordered]@{
    checked_at_utc = $timestamp
    activation_id = 'C142_20261015T170717Z'
    all_checks_passed = $allPassed
    checks = $checks
    main_files = $mainFiles
    review_files = $reviewFiles
    historical_source_count = $sources.Count
    main_native_run_id = $acceptance.native_run_id
    supplied_native_prompt_binding = [ordered]@{
        exact_logical_match = $nativeRequest.exact_logical_match
        windows_newline_match = $nativeRequest.windows_newline_match
        native_prompt_sha256 = $nativeRequest.native_prompt_sha256
        independently_reopened_external_prompt = $false
        backend_attestation = 'UNKNOWN'
    }
    extension_independent_acceptance = $false
    mathematical_verification_by_this_script = $false
    scope = 'Local byte and supplied binding checks only; no external path reads, remote authentication, review dispatch or publication.'
}
$lineage = [ordered]@{
    recorded_at_utc = $timestamp
    activation_id = 'C142_20261015T170717Z'
    original_T0_utc = '2026-10-15T17:07:17.830545Z'
    original_closeout_utc = '2026-10-16T02:37:17.830545Z'
    original_hard_stop_utc = '2026-10-16T03:07:17.830545Z'
    text_prompt_capture = 'The complete extension user instruction and two follow-ups are preserved as text. Original transport bytes are not available; hashes bind these saved local text artifacts.'
    original_task_and_author_inputs = $originalInputs
    extension_prompt_and_new_author_notes = $newInputs
    staged_historical_sources = $sources
    main_acceptance_and_binding_evidence = $evidence
    main_frozen_files = $mainFiles
    source_identity_scope = 'Measured local SHA256/byte counts against staged fixed-ref declarations; no fresh remote authentication.'
    notes = @('Author notes are research inputs, not accepted premises.','Note 002 original and erratum remain separate unchanged files.','Main acceptance does not accept this extension.','External paths inside coordinator binding metadata were not accessed.')
}
[System.IO.File]::WriteAllText($reportPath, ($report | ConvertTo-Json -Depth 30) + [Environment]::NewLine, $utf8)
[System.IO.File]::WriteAllText($lineagePath, ($lineage | ConvertTo-Json -Depth 30) + [Environment]::NewLine, $utf8)
Write-Output "all_checks_passed=$allPassed; main_files=$($mainFiles.Count); review_files=$($reviewFiles.Count); historical_sources=$($sources.Count)"
foreach ($key in $checks.Keys) { Write-Output "$key=$($checks[$key])" }
if (-not $allPassed) { throw 'A binding check failed; reports have been preserved.' }
