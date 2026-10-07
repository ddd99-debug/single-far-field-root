$ErrorActionPreference = 'Stop'
$workspacePath = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
$assignedOutput = Join-Path $workspacePath 'results\c018_topology\T028\reviews\R2'
if (-not [string]::Equals([IO.Path]::GetFullPath($PSScriptRoot), [IO.Path]::GetFullPath($assignedOutput), [StringComparison]::OrdinalIgnoreCase)) {
    throw 'This script may write only in the assigned R2 directory.'
}
$reportBindingPath = Join-Path $assignedOutput 'INITIAL_REPORT_BINDING.json'
if (Test-Path -LiteralPath $reportBindingPath) {
    throw 'The initial report already has a freeze binding. Do not overwrite it.'
}
$readBindingPath = Join-Path $assignedOutput 'READ_HASH_BINDING.json'
$readBinding = Get-Content -LiteralPath $readBindingPath -Raw | ConvertFrom-Json
$currentInputRows = @()
foreach ($entry in $readBinding.packet_inputs) {
    $fileInfo = Get-Item -LiteralPath $entry.path
    $observedHash = (Get-FileHash -LiteralPath $entry.path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($observedHash -cne $entry.sha256 -or $fileInfo.Length -ne $entry.bytes) {
        throw "Frozen packet changed before review closeout: $($entry.path)"
    }
    $currentInputRows += [ordered]@{
        path = $entry.path
        bytes = $fileInfo.Length
        sha256 = $observedHash
        still_matches_initial_read = $true
    }
}
$reportPath = Join-Path $assignedOutput 'INITIAL_REPORT.md'
$reportInfo = Get-Item -LiteralPath $reportPath
$reportHash = (Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLowerInvariant()
$freezeUtc = [DateTime]::UtcNow.ToString('o')
$utf8NoBom = [Text.UTF8Encoding]::new($false)
$lineFeed = [string][char]10
$requestRecord = [ordered]@{
    object = 'T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001'
    reviewer = 'R2'
    role = 'Independent NONAUTHOR reviewer'
    current_status = 'INITIAL_REPORT_FROZEN_READY_TO_RETURN'
    status_utc = $freezeUtc
    initial_observed_utc = '2026-10-07T08:39:22.9020332Z'
    requested_model = 'gpt-6-astra'
    requested_reasoning_effort = 'max'
    requested_fork_context = $false
    actual_backend = 'UNKNOWN'
    actual_model_effort_independently_verified = $false
    global_queue = 'UNKNOWN'
    requests_and_computations = @(
        [ordered]@{
            seq = 1
            operation = 'Read byte sizes and SHA256 of exactly the five assigned packet files; obtain local UTC; inspect available tool metadata only'
            observed_tool_chunk = '71c783'
            outcome = 'SUCCESS'
            observed_utc = '2026-10-07T08:39:22.9020332Z'
            detail = 'All three supplied hashes matched. Metadata filtering invoked no memory, search, verification, or model service.'
        },
        [ordered]@{
            seq = 2
            operation = 'Two independent packet reads, awaited using Promise.allSettled'
            observed_tool_chunks = @('95a2db','32a9ab')
            outcome = 'SUCCESS'
            detail = 'FULL raw text of STATEMENT.md, PROOF.md, DEPENDENCIES.md, FROZEN_BINDING.json, CHECKSUMS.sha256 returned without truncation.'
        },
        [ordered]@{
            seq = 3
            operation = 'Read complete proof and statement with line numbers'
            observed_tool_chunk = 'e7e911'
            outcome = 'SUCCESS'
            detail = 'Proof lines 1-100 and statement lines 1-14.'
        },
        [ordered]@{
            seq = 4
            operation = 'Read only permitted Appendix lines 247-367'
            observed_tool_chunk = 'd0f60e'
            observed_utc = '2026-10-07T08:40:54.0704704Z'
            outcome = 'SUCCESS'
            detail = 'PARTIAL historical read only; no historical linked file or command executed.'
        },
        [ordered]@{
            seq = 5
            operation = 'Ensure assigned R2 output directory exists'
            observed_tool_chunk = '816376'
            observed_utc = '2026-10-07T08:45:41.0656772Z'
            outcome = 'SUCCESS'
        },
        [ordered]@{
            seq = 6
            operation = 'Attempt to create own binding script through functions.exec'
            outcome = 'LOCAL_PREEXECUTION_SYNTAX_ERROR'
            actual_error = 'SyntaxError: missing ) after argument list'
            detail = 'JavaScript template delimiter conflicted with a PowerShell newline escape. No nested tool or filesystem mutation ran from that failed request. This was not a service denial and did not trigger any prohibited retry.'
        },
        [ordered]@{
            seq = 7
            operation = 'Create binding script with newline represented as char 10; edit own hash boolean variable name before execution'
            outcome = 'SUCCESS'
            detail = 'Only verify_read_binding.ps1 under R2 was changed.'
        },
        [ordered]@{
            seq = 8
            operation = 'Execute verify_read_binding.ps1'
            observed_tool_chunk = '3f2b2a'
            observed_utc = '2026-10-07T08:48:37.5023273Z'
            outcome = 'SUCCESS_EXIT_0'
            artifacts = @('READ_HASH_BINDING.json','BINDING_VERIFICATION.log','PRIOR_EXCERPT_247_367.txt')
            detail = 'All five hashes, three bound byte counts, object identity and checksum manifest agreed; exact authorized prior excerpt bound.'
        },
        [ordered]@{
            seq = 9
            operation = 'Create INITIAL_REPORT.md with complete independent proof reconstruction'
            outcome = 'SUCCESS'
            detail = 'No frozen packet edits; no carrying repair submitted.'
        },
        [ordered]@{
            seq = 10
            operation = 'Inspect own report size, own read/hash binding, and scoped report text'
            observed_tool_chunk = '77ebd8'
            observed_utc = '2026-10-07T08:56:04.9217717Z'
            outcome = 'SUCCESS'
            detail = 'Read only own R2 artifacts; no peer or verifier exposure.'
        },
        [ordered]@{
            seq = 11
            operation = 'Create and run own closeout script; rehash exact packet; bind report and generate review checksum manifest'
            outcome = 'LOCAL_CLOSEOUT_RECORDED_BY_THIS_SCRIPT'
            detail = 'Exact frozen input bytes checked again immediately before this record. Final execution result is reported by the local tool call.'
        }
    )
    exact_mathematical_checks = @(
        'Frobenius recurrences, Wronskian, finite low-mode nonvanishing, regular and singular tails',
        'Reverse Hankel-coefficient ratio, full outgoing majorant and radiation derivative',
        'Farfield sign, exact sphere normal coefficients, nonzero transverse normal point',
        'Both incident and outgoing translation signs; complete cutoff sources and material containment',
        'Exterior Green identity, all-mode outgoing uniqueness, connected-domain continuation',
        'Optical cross-term sign and normalization, plus independent sphere-series normalization check',
        'Complex modulus algebra, transverse reflection, positivity of J for every nonzero separation',
        'Uniform real root rectangle, exact sphere endpoint zeros, smooth divisions at epsilon=0 and both sine zeros',
        'Arbitrary parameter-dependent weights, first exit without star-shapedness, full endpoint topology'
    )
    numerical_scattering_or_scan_performed = $false
    external_service_requests = @()
    service_denial_retries = @()
    verification_service_submission = 'NOT_SUBMITTED_BY_R2'
    verification_service_verdict = $null
    new_author_carrying_content = $false
    peer_or_verifier_verdict_read_before_initial_freeze = $false
    author_lineage_files_opened = @()
    missing_dependency_requests = @()
    owned_children = @()
    pending_requests = @()
    pending_computations = @()
    write_scope = $assignedOutput
    report_sha256 = $reportHash
    root_acceptance_decided = $false
    canonical_state_modified = $false
    packet_modified = $false
}
$statusPath = Join-Path $assignedOutput 'REQUEST_COMPUTATION_STATUS.json'
[IO.File]::WriteAllText($statusPath, ($requestRecord | ConvertTo-Json -Depth 12) + $lineFeed, $utf8NoBom)
$reportBinding = [ordered]@{
    object = 'T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_001'
    reviewer = 'R2'
    initial_report_frozen_utc = $freezeUtc
    report_path = $reportPath
    report_bytes = $reportInfo.Length
    report_sha256 = $reportHash
    read_hash_binding_sha256 = (Get-FileHash -LiteralPath $readBindingPath -Algorithm SHA256).Hash.ToLowerInvariant()
    request_status_sha256 = (Get-FileHash -LiteralPath $statusPath -Algorithm SHA256).Hash.ToLowerInvariant()
    packet_inputs_at_freeze = $currentInputRows
    verdict = 'PROVED'
    verdict_scope = 'Independent informal review of exact restricted first-wall generator theorem only'
    first_unsupported_carrying_implication = 'NONE'
    precision_qualification = 'A single l+1 factor is not a literal bound for all higher angular derivative orders; printed factorial/geometric majorants provide the needed convergence.'
    new_author_carrying_content = $false
    peer_or_verifier_exposure_before_freeze = $false
    service_verification_performed = $false
    root_acceptance_or_archive_performed = $false
    finished_before_aim_utc = ([DateTime]::UtcNow -lt [DateTime]::Parse('2026-10-07T09:03:58Z').ToUniversalTime())
    pending_requests = @()
    safe_to_return_normally = $true
}
[IO.File]::WriteAllText($reportBindingPath, ($reportBinding | ConvertTo-Json -Depth 12) + $lineFeed, $utf8NoBom)
$artifactNames = @(
    'INITIAL_REPORT.md',
    'INITIAL_REPORT_BINDING.json',
    'REQUEST_COMPUTATION_STATUS.json',
    'READ_HASH_BINDING.json',
    'BINDING_VERIFICATION.log',
    'PRIOR_EXCERPT_247_367.txt',
    'verify_read_binding.ps1',
    'freeze_initial_report.ps1'
)
$checksumLines = @()
foreach ($artifactName in $artifactNames) {
    $artifactPath = Join-Path $assignedOutput $artifactName
    $artifactHash = (Get-FileHash -LiteralPath $artifactPath -Algorithm SHA256).Hash.ToLowerInvariant()
    $checksumLines += "$artifactHash  $artifactName"
}
$checksumPath = Join-Path $assignedOutput 'CHECKSUMS.sha256'
[IO.File]::WriteAllText($checksumPath, ($checksumLines -join $lineFeed) + $lineFeed, $utf8NoBom)
foreach ($checksumLine in (Get-Content -LiteralPath $checksumPath)) {
    if ($checksumLine -notmatch '^([0-9a-f]{64})  (.+)$') { throw 'Invalid review checksum line.' }
    $expectedArtifactHash = $Matches[1]
    $checkName = $Matches[2]
    $checkedArtifactHash = (Get-FileHash -LiteralPath (Join-Path $assignedOutput $checkName) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($checkedArtifactHash -cne $expectedArtifactHash) { throw "Review checksum mismatch: $checkName" }
}
Write-Output "Initial report frozen UTC: $freezeUtc"
Write-Output "Report SHA256: $reportHash"
Write-Output "Report bytes: $($reportInfo.Length)"
Write-Output "Verified review manifest entries: $($artifactNames.Count)"
Write-Output 'All five input packet files still match the initial read binding.'
Write-Output 'Owned children: 0; pending requests: 0; service submissions: 0.'
Write-Output 'Local closeout complete; ready for normal return to M.'
