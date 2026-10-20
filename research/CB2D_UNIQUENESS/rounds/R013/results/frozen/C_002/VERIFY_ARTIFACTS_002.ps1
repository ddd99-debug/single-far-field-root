param()
$ErrorActionPreference = 'Stop'

# Artifact integrity only. This script makes no mathematical verification claim.
$stageDir = [System.IO.Path]::GetFullPath($PSScriptRoot)
$workspaceDir = [System.IO.Directory]::GetParent(
    [System.IO.Directory]::GetParent($stageDir).FullName
).FullName
$expectedWorkspace = 'G:\CB2D-R001-20261016\research\CB2D_UNIQUENESS\rounds\R013\native\C'
if (-not $workspaceDir.Equals($expectedWorkspace, [StringComparison]::OrdinalIgnoreCase)) {
    throw "Unexpected workspace: $workspaceDir"
}
$workspacePrefix = $workspaceDir.TrimEnd('\') + '\'

function Resolve-WorkspaceFile([string]$relativePath) {
    $absolutePath = [System.IO.Path]::GetFullPath(
        [System.IO.Path]::Combine($workspaceDir, $relativePath)
    )
    if (-not $absolutePath.StartsWith($workspacePrefix, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Path outside intended workspace: $relativePath"
    }
    if (-not (Test-Path -LiteralPath $absolutePath -PathType Leaf)) {
        throw "Missing file: $relativePath"
    }
    return $absolutePath
}

function Get-ByteRecord([string]$relativePath) {
    $absolutePath = Resolve-WorkspaceFile $relativePath
    $item = Get-Item -LiteralPath $absolutePath
    return [ordered]@{
        path = $relativePath.Replace('\','/')
        bytes = $item.Length
        sha256 = (Get-FileHash -Algorithm SHA256 -LiteralPath $absolutePath).Hash.ToLowerInvariant()
    }
}

$inboxChecks = @()
foreach ($role in @('A_001','B_001','MAIN_001')) {
    $manifestPath = Resolve-WorkspaceFile "input/inbox/$role/FROZEN_MANIFEST.json"
    $manifest = Get-Content -Raw -LiteralPath $manifestPath | ConvertFrom-Json
    foreach ($entry in $manifest.files) {
        $relativePath = "input/inbox/$role/$($entry.path)"
        $record = Get-ByteRecord $relativePath
        $record['expected_sha256'] = ([string]$entry.sha256).ToLowerInvariant()
        $record['expected_bytes'] = [long]$entry.bytes
        $record['matches'] = ($record.sha256 -eq $record.expected_sha256 -and
                              $record.bytes -eq $record.expected_bytes)
        $inboxChecks += $record
        if (-not $record.matches) { throw "Frozen inbox mismatch: $relativePath" }
    }
}

$frozen001Checks = @()
$oldManifest = Resolve-WorkspaceFile 'results/R013_C/CHECKSUMS_001.sha256'
foreach ($line in Get-Content -LiteralPath $oldManifest) {
    if ($line -match '^([0-9a-fA-F]{64})\s+(.+)$') {
        $expectedHash = $Matches[1].ToLowerInvariant()
        $fileName = $Matches[2].Trim()
        $record = Get-ByteRecord "results/R013_C/$fileName"
        $record['expected_sha256'] = $expectedHash
        $record['matches'] = ($record.sha256 -eq $expectedHash)
        $frozen001Checks += $record
        if (-not $record.matches) { throw "Frozen C001 changed: $fileName" }
    } else {
        throw "Malformed frozen C001 checksum line"
    }
}
if ($frozen001Checks.Count -ne 6) { throw 'Unexpected C001 payload count' }

$firstReport = Get-ByteRecord 'results/R013_C/FIRST_REPORT_002.md'
$firstReportExpected = '1208e7eb02000c296c4661eb3460ee5dc14f17e20d9bb60cff7c9de4cd40abfe'
if ($firstReport.sha256 -ne $firstReportExpected) { throw 'Initial C002 report changed' }
$firstInfo = Get-Item -LiteralPath (Resolve-WorkspaceFile 'results/R013_C/FIRST_REPORT_002.md')
$proofInfo = Get-Item -LiteralPath (Resolve-WorkspaceFile 'results/R013_C/CROSS_CHALLENGE_002.md')
if ($firstInfo.CreationTimeUtc -ge $proofInfo.CreationTimeUtc) {
    throw 'First-report-before-repair metadata check failed'
}
$firstReport['creation_time_utc'] = $firstInfo.CreationTimeUtc.ToString('o')
$firstReport['last_write_time_utc'] = $firstInfo.LastWriteTimeUtc.ToString('o')
$firstReport['proof_creation_time_utc'] = $proofInfo.CreationTimeUtc.ToString('o')
$firstReport['created_before_proof'] = $true
$firstReport['unchanged_at_checked_hash'] = $true

$expectedSources = [ordered]@{
    'input/external/Hovsepyan_Vogelius_2507_13986.pdf' = '75c38bcca55240b00f7431bf6c2beb3eb3b14e51c24c612a06a663d602ab6eb6'
    'input/external/Hovsepyan_Vogelius_2507_13986.txt' = '350506f89bf70c02dd28bf23bb07b28c86c40d5aa8a20969cca01993cb4873ee'
    'input/external/Stefanov_Uhlmann_local_obst.pdf' = '8d027c83aada9bc51b6819af120183555514df6285ddc206be6aaf6fa1c55f89'
    'input/external/Stefanov_Uhlmann_local_obst.txt' = '506447281faba21125f0e0c85612f240012db2efc6e9466f66e3682232e325fa'
}
$sourceChecks = @()
foreach ($entry in $expectedSources.GetEnumerator()) {
    $record = Get-ByteRecord $entry.Key
    $record['expected_sha256'] = $entry.Value
    $record['matches'] = ($record.sha256 -eq $entry.Value)
    $sourceChecks += $record
    if (-not $record.matches) { throw "Primary-source hash mismatch: $($entry.Key)" }
}

$historyAndDependencyPaths = @(
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md',
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/EXPOSED_GEOMETRY_DRAFT.md',
    'data/cb2d/CB2D-R001-20261016.refs/R001/math/C/ACTIVE_FILLED_CELLS.md',
    'input/targeted_history/R011/results/frozen/B_001/PERSONAL_DERIVATION_001.md',
    'input/targeted_history/R012/results/frozen/C_002/PERSONAL_DERIVATION_002.md',
    'input/targeted_history/R012/results/frozen/A_001/PERSONAL_DERIVATION_001.md',
    'input/targeted_history/R012/results/frozen/B_002/PERSONAL_DERIVATION_002.md',
    'input/targeted_history/R012/results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md',
    'input/coordinator/COORDINATOR_RECIPROCAL_ANGULAR_MODEL_001.md',
    'input/coordinator/COORDINATOR_SHAPE_PATH_PROBE_002.md',
    'input/coordinator/COORDINATOR_CROSS_CONNECTION_003.md',
    'input/coordinator/COORDINATOR_FINITE_FIBER_PROBE_004.md'
)
$dependencyBytes = @($historyAndDependencyPaths | ForEach-Object { Get-ByteRecord $_ })

$binding = Get-Content -Raw -LiteralPath (Resolve-WorkspaceFile 'input/PROJECT_BINDING.json') | ConvertFrom-Json
$runClock = Get-Content -Raw -LiteralPath (Resolve-WorkspaceFile 'input/RUN_CLOCK.json') | ConvertFrom-Json
$state = Get-Content -Raw -LiteralPath (Resolve-WorkspaceFile 'results/R013_C/STATE_DELTA_002.json') | ConvertFrom-Json
$problem = Get-ByteRecord 'data/cb2d/CB2D-R001-20261016.md'
if ($problem.sha256 -ne $binding.problem_sha256) { throw 'Original problem hash mismatch' }
if ($state.activation_id -ne $binding.activation_id) { throw 'Activation mismatch' }
if ($state.task_commit -ne $binding.fixed_task_commit) { throw 'Task binding mismatch' }
if ($state.math_baseline -ne $binding.baseline) { throw 'Math baseline mismatch' }
if ($state.terminal_verdict -ne 'CHECKPOINT') { throw 'Unexpected global verdict' }
if ($state.whole_verifier_called -or $state.fresh_independent_full_chain_reviewer) {
    throw 'Role/verifier boundary mismatch'
}
$hardEnd = [DateTimeOffset]::FromUnixTimeSeconds([long]$runClock.hard_end_epoch)
$originalStart = [DateTimeOffset]::FromUnixTimeSeconds([long]$runClock.t0_epoch)
if ($hardEnd.ToString('yyyy-MM-ddTHH:mm:ssZ') -ne '2026-10-20T13:40:14Z') {
    throw 'Hard end was changed'
}
if ($originalStart.ToString('yyyy-MM-ddTHH:mm:ssZ') -ne '2026-10-20T07:40:14Z') {
    throw 'Original start was changed'
}
$checkedAt = [DateTimeOffset]::UtcNow
if ($checkedAt -ge $hardEnd) { throw 'Stage validation is past the fixed hard end' }

$taskManifest = Get-Content -Raw -LiteralPath (Resolve-WorkspaceFile 'input/MANIFEST.json') | ConvertFrom-Json
$taskChecks = @()
foreach ($entry in $taskManifest.files) {
    $record = Get-ByteRecord "input/$($entry.path)"
    $record['matches'] = ($record.sha256 -eq $entry.sha256 -and $record.bytes -eq $entry.bytes)
    $taskChecks += $record
    if (-not $record.matches) { throw "Fixed task input mismatch: $($entry.path)" }
}

$required = @(
    'FIRST_REPORT_002.md',
    'CROSS_CHALLENGE_002.md',
    'READ_LEDGER_002.md',
    'RESULT_002.md',
    'STATE_DELTA_002.json',
    'DEPENDENCY_GRAPH_002.mmd',
    'PROGRESS_002.md',
    'VERIFY_ARTIFACTS_002.ps1'
)
foreach ($name in $required) {
    $item = Get-Item -LiteralPath (Resolve-WorkspaceFile "results/R013_C/$name")
    if ($item.Length -le 0) { throw "Empty stage artifact: $name" }
}

$receipt = [ordered]@{
    checked_at_utc = $checkedAt.ToString('o')
    scope = 'Local bytes and metadata only; not proof verification'
    inbox_checks = $inboxChecks
    frozen_C001_checks = $frozen001Checks
    initial_C002_report = $firstReport
    primary_source_checks = $sourceChecks
    dependency_bytes = $dependencyBytes
    original_problem = $problem
    fixed_task_inputs = $taskChecks
}
$receipt | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (
    Join-Path $stageDir 'INPUT_AND_FREEZE_CHECK_002.json'
) -Encoding utf8NoBOM

$validation = [ordered]@{
    checked_at_utc = $checkedAt.ToString('o')
    status = 'PASS_ARTIFACT_INTEGRITY'
    terminal_mathematical_verdict = 'CHECKPOINT'
    mathematical_verification = $false
    all_required_payload_files_nonempty = $true
    state_json_parsed = $true
    frozen_inbox_entries_matched = $inboxChecks.Count
    frozen_C001_payloads_unchanged = $frozen001Checks.Count
    initial_C002_report_unchanged = $true
    initial_report_precedes_new_proof = $true
    primary_source_hashes_matched = $sourceChecks.Count
    original_problem_and_task_binding_matched = $true
    original_t0_utc = $originalStart.ToString('o')
    original_hard_end_utc = $hardEnd.ToString('o')
    before_original_hard_end = $true
    next_manifest_operation = 'Generate self-excluded checksums over all new 002 artifacts and recheck every entry; exact count printed on stdout'
}
$validation | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (
    Join-Path $stageDir 'VALIDATION_002.json'
) -Encoding utf8NoBOM

$newPayload = Get-ChildItem -LiteralPath $stageDir -File |
    Where-Object { $_.Name -like '*_002.*' -and $_.Name -ne 'CHECKSUMS_002.sha256' } |
    Sort-Object Name
$checksumLines = @($newPayload | ForEach-Object {
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $_.FullName).Hash.ToLowerInvariant()
    "$hash  $($_.Name)"
})
$checksumPath = Join-Path $stageDir 'CHECKSUMS_002.sha256'
$checksumLines | Set-Content -LiteralPath $checksumPath -Encoding utf8NoBOM

$verifiedCount = 0
foreach ($line in Get-Content -LiteralPath $checksumPath) {
    if ($line -notmatch '^([0-9a-f]{64})\s+(.+)$') { throw 'Malformed C002 checksum entry' }
    $expectedHash = $Matches[1]
    $name = $Matches[2].Trim()
    $actualHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $stageDir $name)).Hash.ToLowerInvariant()
    if ($actualHash -ne $expectedHash) { throw "C002 checksum mismatch: $name" }
    $verifiedCount++
}
[ordered]@{
    status = 'PASS'
    artifact_checksums_rechecked = $verifiedCount
    frozen_C001_unchanged = $frozen001Checks.Count
    inbox_payload_entries_matched = $inboxChecks.Count
    source_hashes_matched = $sourceChecks.Count
    first_report_preserved = $true
    before_original_hard_end = $true
    proof_certification = $false
} | ConvertTo-Json
