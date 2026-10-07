$ErrorActionPreference = 'Stop'
$workspacePath = 'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001\continuation_097\native\generation'
$assignedOutput = Join-Path $workspacePath 'results\c018_topology\T028\reviews\R2'
if (-not [string]::Equals([IO.Path]::GetFullPath($PSScriptRoot),[IO.Path]::GetFullPath($assignedOutput),[StringComparison]::OrdinalIgnoreCase)) { throw 'Wrong output directory.' }
foreach ($name in @('CLARIFICATION_REPORT002_BINDING.json','REQUEST_EXPOSURE_STATUS002.json','CHECKSUMS002.sha256')) {
    if (Test-Path -LiteralPath (Join-Path $assignedOutput $name)) { throw "Refusing to overwrite $name" }
}
$readPath = Join-Path $assignedOutput 'READ_HASH_BINDING002.json'
$readRecord = Get-Content -LiteralPath $readPath -Raw | ConvertFrom-Json
foreach ($entry in @($readRecord.packet002_full_reads)+@($readRecord.packet001_rehashed_against_initial_frozen_binding)) {
    $currentHash = (Get-FileHash -LiteralPath $entry.path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($currentHash -cne $entry.sha256 -or (Get-Item -LiteralPath $entry.path).Length -ne $entry.bytes) { throw "Input changed: $($entry.path)" }
}
function Assert-InitialArtifactsPreserved {
    foreach ($entry in $readRecord.preserved_initial_artifacts) {
        $currentHash = (Get-FileHash -LiteralPath (Join-Path $assignedOutput $entry.name) -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($currentHash -cne $entry.sha256) { throw "Initial artifact changed: $($entry.name)" }
    }
}
Assert-InitialArtifactsPreserved
$reportPath = Join-Path $assignedOutput 'CLARIFICATION_REPORT002.md'
$reportHash = (Get-FileHash -LiteralPath $reportPath -Algorithm SHA256).Hash.ToLowerInvariant()
$reportBytes = (Get-Item -LiteralPath $reportPath).Length
$freezeUtc = [DateTime]::UtcNow.ToString('o')
$lf = [string][char]10
$utf8 = [Text.UTF8Encoding]::new($false)
$status = [ordered]@{
    object='T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_002'
    reviewer='R2'
    same_independent_nonauthor_context=$true
    status_utc=$freezeUtc
    current_status='CLARIFICATION_REVIEW_COMPLETE_READY_TO_RETURN'
    previous_turn_return='Returned normally; M observed native completion according to the current user assignment'
    current_turn_return='Ready to return normally after local freeze; no claim that M has already observed this turn completed'
    requested_model='gpt-6-astra'
    requested_reasoning_effort='max'
    actual_model_effort_backend='UNKNOWN; no probe or configuration call'
    global_queue='UNKNOWN'
    requests=@(
        [ordered]@{seq=1; operation='Parallel independent exact hash read and FULL reads of all six packet002 files'; chunks=@('30a940','c52803','bc4713'); observed_utc='2026-10-07T09:07:58.6183445Z'; outcome='ALL_SUCCESS_EXIT_0_FULL_OUTPUT'},
        [ordered]@{seq=2; operation='Read own original checksum manifest and INITIAL_REPORT_BINDING.json'; chunk='7a4436'; observed_utc='2026-10-07T09:09:36.1871999Z'; outcome='SUCCESS_EXIT_0'},
        [ordered]@{seq=3; operation='Create and execute check_clarification002.ps1'; chunk='b3ef88'; observed_utc='2026-10-07T09:11:17.1532151Z'; outcome='SUCCESS_EXIT_0'; detail='Exact single replacement verified across all proof bytes; old packet and all original review artifacts preserved'},
        [ordered]@{seq=4; operation='Write separate CLARIFICATION_REPORT002.md'; outcome='SUCCESS'; detail='Direct derivative check, angular Cauchy check, complete carrying-chain/scope review; no initial artifact edits'},
        [ordered]@{seq=5; operation='Read own exact diff, report size and selected report text'; chunk='06bd33'; observed_utc='2026-10-07T09:13:56.6740345Z'; outcome='SUCCESS_EXIT_0'},
        [ordered]@{seq=6; operation='Create and execute separate clarification freeze script'; outcome='RECORD_CREATED_BY_THIS_SCRIPT'; detail='All old/new input hashes and preserved initial artifact hashes rechecked; execution result separately returned by local tool'}
    )
    exact_computations=@(
        'Ordinal single-span replacement followed by byte-for-byte comparison of complete new proof',
        'First radial radiation derivative coefficient n+1 bounded by l+1',
        'Reverse Hankel coefficient estimate and summable factorial tail with finite low modes retained',
        'Fixed-order angular Cauchy estimates on a fixed complex neighborhood, combined with radial majorant',
        'Entire unchanged chain checked after full packet002 proof read, including uniform epsilon/sine division and first exit'
    )
    new_hypotheses='NONE'
    new_carrying_content='NONE'
    reviewer_authored_repair='NONE'
    source_of_exposure_record='READ_HASH_BINDING002.json'
    new_peer_lead_author_followthrough_or_verifier_exposure='NONE'
    external_requests=@()
    service_denial_retries=@()
    service_submission='NOT_SUBMITTED'
    formalization='NOT_FORMALIZED'
    descendants=@()
    pending_requests=@()
    pending_computations=@()
    initial_artifacts_unchanged=$true
    write_scope=$assignedOutput
}
$statusPath = Join-Path $assignedOutput 'REQUEST_EXPOSURE_STATUS002.json'
[IO.File]::WriteAllText($statusPath,($status | ConvertTo-Json -Depth 12)+$lf,$utf8)
$binding = [ordered]@{
    object='T028_UNIFORM_TWO_TRANSLATION_FIRST_WALL_002'
    reviewer='R2'
    frozen_utc=$freezeUtc
    report_path=$reportPath
    report_bytes=$reportBytes
    report_sha256=$reportHash
    read_hash_binding_sha256=(Get-FileHash -LiteralPath $readPath -Algorithm SHA256).Hash.ToLowerInvariant()
    request_exposure_status_sha256=(Get-FileHash -LiteralPath $statusPath -Algorithm SHA256).Hash.ToLowerInvariant()
    original_initial_report_sha256='2570d9122aab1ac988ec6d0f30aedf725988295d03b740832ce289de948083f5'
    original_initial_report_and_other_artifacts_preserved=$true
    packet001_inputs_rechecked_unchanged=$true
    packet002_inputs_rechecked_unchanged=$true
    exact_change_only=$true
    statement_and_dependencies_byte_identical=$true
    new_proof_sha256='8c16c088f38d9b1939ae57feb896dcb47003ed04f30ac6f1d30ed129c30d41e3'
    verdict='PROVED'
    verdict_scope='Exact restricted first-wall generator theorem, independent informal clarification review of packet002'
    first_unsupported_carrying_implication='NONE'
    new_hypotheses='NONE'
    new_carrying_content='NONE'
    new_mathematical_scope='NONE'
    reviewer_authored_repair='NONE'
    broader_novelty='UNKNOWN'
    actual_pair_increment=0
    attained_range_increment=0
    general_CB_SC='UNRESOLVED'
    service_submission='NOT_SUBMITTED'
    formalization='NOT_FORMALIZED'
    root_acceptance_or_archive_performed=$false
    pending_requests=@()
    pending_computations=@()
    safe_for_normal_return=$true
}
[IO.File]::WriteAllText((Join-Path $assignedOutput 'CLARIFICATION_REPORT002_BINDING.json'),($binding | ConvertTo-Json -Depth 12)+$lf,$utf8)
$newArtifacts = @(
    'CLARIFICATION_REPORT002.md',
    'CLARIFICATION_REPORT002_BINDING.json',
    'REQUEST_EXPOSURE_STATUS002.json',
    'READ_HASH_BINDING002.json',
    'BYTE_CHECK002.log',
    'PROOF_DIFF002.txt',
    'check_clarification002.ps1',
    'freeze_clarification002.ps1'
)
$manifestLines = @()
foreach ($name in $newArtifacts) {
    $hash = (Get-FileHash -LiteralPath (Join-Path $assignedOutput $name) -Algorithm SHA256).Hash.ToLowerInvariant()
    $manifestLines += "$hash  $name"
}
$manifestPath = Join-Path $assignedOutput 'CHECKSUMS002.sha256'
[IO.File]::WriteAllText($manifestPath,($manifestLines -join $lf)+$lf,$utf8)
foreach ($entryLine in (Get-Content -LiteralPath $manifestPath)) {
    if ($entryLine -notmatch '^([0-9a-f]{64})  ([^\\/]+)$') { throw 'Bad new review checksum entry.' }
    $expectedHash=$Matches[1]
    $checkName=$Matches[2]
    $actualHash=(Get-FileHash -LiteralPath (Join-Path $assignedOutput $checkName) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualHash -cne $expectedHash) { throw "New review checksum mismatch: $checkName" }
}
Assert-InitialArtifactsPreserved
Write-Output "Clarification report frozen UTC: $freezeUtc"
Write-Output "Report SHA256: $reportHash"
Write-Output "Report bytes: $reportBytes"
Write-Output "New review checksum entries verified: $($newArtifacts.Count)"
Write-Output 'All original report artifacts, logs, bindings and original checksum manifest remain unchanged.'
Write-Output 'All old and new packet files still match their read bindings.'
Write-Output 'No descendants, requests or computations pending; no service submission; no formalization.'
Write-Output 'Ready for normal return to M.'
