$ErrorActionPreference = 'Stop'
$taskRoot = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$outputRoot = [System.IO.Path]::GetFullPath($PSScriptRoot)
$utf8 = New-Object System.Text.UTF8Encoding($false)

function Get-WorkspacePath([string]$relative) {
    $resolved = [System.IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
    $prefix = $taskRoot.TrimEnd('\') + '\'
    if (-not $resolved.StartsWith($prefix, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "Path is outside the authorized workspace: $relative"
    }
    return $resolved
}

$fullReads = @(
    @('input/USER_REQUEST.md','Current human scope; full text'),
    @('input/TASK.md','Frozen R012 task; full text'),
    @('input/MATH_AND_SOURCES.md','Full mathematical starting packet, including unreviewed gluing'),
    @('input/PROJECT_BINDING.json','Provided identity binding only; no live service verification'),
    @('input/RUN_CLOCK.json','Current activation clock; no inherited window'),
    @('input/FAILURE_AND_PERSISTENCE_LIMITS.md','Full failure/persistence boundaries; refusals not retried'),
    @('input/MANIFEST.json','Expected packet byte/hash metadata'),
    @('data/cb2d/CB2D-R001-20261016.md','Original complete problem statement'),
    @('AGENTS.md','Full local instructions; truncated first display recovered by numbered lines 1-160 and 161-end'),
    @('.agents/skills/obtain-immediate-conclusions/SKILL.md','Applied reasoning procedure; API requirements overridden by current human contract'),
    @('.agents/skills/construct-counterexamples/SKILL.md','Applied to proposed inference tests only; no physical matching search or API calls'),
    @('.agents/skills/direct-proving/SKILL.md','Applied to direct screening of both attacks; fixed-file persistence'),
    @('.agents/skills/identify-key-failures/SKILL.md','Applied to distinguish failed nonvanishing and failed support-growth inference'),
    @('.agents/skills/propose-subgoal-decomposition-plans/SKILL.md','Applied to the two different source mechanisms; no recursive role dispatch'),
    @('data/cb2d/CB2D-R001-20261016.refs/R011/REPORT.md','Full status and actual scope; not a renewed audit'),
    @('data/cb2d/CB2D-R001-20261016.refs/R011/PROOF_INVENTORY.md','Full inventory; referenced unread files distinguished'),
    @('data/cb2d/CB2D-R001-20261016.refs/R011/REVIEW_SCOPE.md','Full limited prior review scope'),
    @('data/cb2d/CB2D-R001-20261016.refs/R011/CONTROL_AND_DELIVERY.md','Full historical control record; not live current control verification'),
    @('data/cb2d/CB2D-R001-20261016.refs/R011/results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md','Full text cumulatively: numbered initial display plus reread lines 306-end recovered truncated tail; sections 2-5 and 7 used'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/C/ACTIVE_FILLED_CELLS.md','Full text cumulatively: initial display plus reread first 28 lines recovered truncated beginning'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/DEPENDENCIES.md','Full dependency/scope index; no implied reading of every indexed proof'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_ERRATA_001.md','Full corrections and dependency limits'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_FULL_SOURCE_RADIATION_001.md','Full source/radiation text; optical normalization used, no access to its historic external Pharos source'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/C/EXPOSED_GEOMETRY_DRAFT.md','Full supplied local exposed geometry proof; historical BO status read with later bridge/erratum'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/C/BOUNDARY_ORDER_AND_TRANSFER.md','Full supplied self-contained bridge proof; referenced original files not accessed'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/reviews/ROOT_ADJUDICATION.md','Full scope adjudication; underlying independent reports not supplied/read here'),
    @('data/cb2d/CB2D-R001-20261016.refs/R001/math/ROOT_TWO_PHASE_CONTACT_001.md','Full local phase-order statement/proof and scoped pressure test; not used to add a new angle restriction')
)

$entries = @()
foreach ($spec in $fullReads) {
    $path = Get-WorkspacePath $spec[0]
    $item = Get-Item -LiteralPath $path
    $count = @(Get-Content -LiteralPath $path).Count
    $entries += [ordered]@{
        path = $spec[0]
        bytes = $item.Length
        sha256 = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
        content_read = 'full_cumulative_display'
        line_ranges_inclusive = @([ordered]@{start=1;end=$count})
        line_count = $count
        purpose_and_limits = $spec[1]
        reading_is_independent_audit = $false
    }
}
$partial = 'data/cb2d/CB2D-R001-20261016.refs/R011/results/frozen/A_001/PERSONAL_DERIVATION_001.md'
$partialPath = Get-WorkspacePath $partial
$entries += [ordered]@{
    path = $partial
    bytes = (Get-Item -LiteralPath $partialPath).Length
    sha256 = (Get-FileHash -LiteralPath $partialPath -Algorithm SHA256).Hash.ToLowerInvariant()
    content_read = 'specified_full_sections_only'
    line_ranges_inclusive = @([ordered]@{start=37;end=131},[ordered]@{start=235;end=413})
    line_count = @(Get-Content -LiteralPath $partialPath).Count
    additional_heading_only_scan = '^#{1,4} '
    purpose_and_limits = 'Section 3 and sections 5-7 read completely to distinguish old geometry/source and limited spectral/area result; section 4 not read; no renewed R1 reconstruction or constants improvement'
    reading_is_independent_audit = $false
}

$ledger = [ordered]@{
    schema = 'CB2D_R012_exact_read_ledger_v1'
    author = 'A_001'
    RH_MODE = 'RETHLAS_ONLY'
    problem_id = 'cb2d/CB2D-R001-20261016'
    activation_id = 'CB2D-R012-20261019T132542Z-e359a6e3'
    generated_utc = [DateTime]::UtcNow.ToString('o')
    requested_model = 'gpt-6-astra'
    requested_reasoning_effort = 'ultra'
    backend_weights = 'UNKNOWN'
    exact_per_file_read_times = 'NOT_RECORDED; no invented per-file timestamps'
    first_recorded_local_clock_utc = '2026-10-19 13:32:51 UTC'
    permitted_history = 'Supplied files inside this native A workspace; no parent, home, other-role or remote reads'
    semantic_read_entries = $entries
    metadata_only_activity = @('rg --files directory/path inventory','SHA256/byte/line-count reads in this delivery script')
    truncation_recovery = @(
        'Combined tool output containing MAIN003/ACTIVE was truncated; MAIN003 lines 306-end and ACTIVE first 28 lines were reread explicitly, completing their text coverage',
        'Combined AGENTS display was truncated; AGENTS numbered lines 1-160 and 161-end were reread explicitly'
    )
    explicitly_not_read = @(
        'R011 R1_002/FIRST_REPORT_002.md and RECONSTRUCTION_002.md: only their metadata and review scope were read in supplied indexes',
        'R011 B_001/C_001/C_002 and MAIN001/MAIN002 original manuscripts: only descriptions/formulas in the supplied MAIN003/report were read',
        'R001 external historic C033/T030/C081/C084/Pharos proof originals cited by local bridge texts',
        'R001 independent review reports referenced in ROOT_ADJUDICATION.md',
        'runtime/ORIGINAL_PROJECT_BINDING_READ.json referenced by PROJECT_BINDING.json',
        'Skill agents/openai.yaml files: file paths enumerated only',
        'Any memory store, configuration, Git state, service state, or file outside this workspace'
    )
    reading_hash_or_model_agreement_is_proof = $false
    generated_output_files = 'Authored in this session; not counted as externally supplied proof reads'
}
[System.IO.File]::WriteAllText((Join-Path $outputRoot 'READ_LEDGER_001.json'), ($ledger | ConvertTo-Json -Depth 12), $utf8)

$checks = @()
$manifest = Get-Content -Raw -LiteralPath (Get-WorkspacePath 'input/MANIFEST.json') | ConvertFrom-Json
foreach ($record in $manifest.files) {
    $relative = 'input/' + $record.path
    $resolved = Get-WorkspacePath $relative
    $actualHash = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
    $actualBytes = (Get-Item -LiteralPath $resolved).Length
    $passed = ($actualHash -eq $record.sha256 -and $actualBytes -eq $record.bytes)
    $checks += [ordered]@{path=$relative;expected_sha256=$record.sha256;actual_sha256=$actualHash;bytes=$actualBytes;passed=$passed}
    if (-not $passed) { throw "Frozen packet mismatch: $relative" }
}
$binding = Get-Content -Raw -LiteralPath (Get-WorkspacePath 'input/PROJECT_BINDING.json') | ConvertFrom-Json
$problemHash = (Get-FileHash -LiteralPath (Get-WorkspacePath 'data/cb2d/CB2D-R001-20261016.md') -Algorithm SHA256).Hash.ToLowerInvariant()
$checks += [ordered]@{path='data/cb2d/CB2D-R001-20261016.md';expected_sha256=$binding.problem_sha256;actual_sha256=$problemHash;passed=($problemHash -eq $binding.problem_sha256)}
if ($problemHash -ne $binding.problem_sha256) { throw 'Original problem hash mismatch' }

$expectedOld = @{
    'data/cb2d/CB2D-R001-20261016.refs/R011/results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md' = '5ed259fbdab286e8696d1f31d80f65e4ae59207c24073d68b2a029e90097dff5'
    'data/cb2d/CB2D-R001-20261016.refs/R011/results/frozen/A_001/PERSONAL_DERIVATION_001.md' = 'f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131'
}
foreach ($relative in $expectedOld.Keys) {
    $actualHash = (Get-FileHash -LiteralPath (Get-WorkspacePath $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
    $passed = ($actualHash -eq $expectedOld[$relative])
    $checks += [ordered]@{path=$relative;expected_sha256=$expectedOld[$relative];actual_sha256=$actualHash;passed=$passed}
    if (-not $passed) { throw "R011 inventory mismatch: $relative" }
}

$null = Get-Content -Raw -LiteralPath (Join-Path $outputRoot 'STATE_DELTA_001.json') | ConvertFrom-Json
$null = Get-Content -Raw -LiteralPath (Join-Path $outputRoot 'READ_LEDGER_001.json') | ConvertFrom-Json
$required = @('PERSONAL_DERIVATION_001.md','RESULT_001.md','STATE_DELTA_001.json','CASE_COVERAGE_001.md','DEPENDENCY_GRAPH_001.mmd','READ_LEDGER_001.json')
foreach ($name in $required) {
    if (-not (Test-Path -LiteralPath (Join-Path $outputRoot $name) -PathType Leaf)) { throw "Missing output $name" }
}
$now = [DateTime]::UtcNow
$deadlineUtc = ([DateTime]$binding.HARD_END_utc).ToUniversalTime()
$log = [ordered]@{
    schema = 'CB2D_R012_metadata_validation_v1'
    created_utc = $now.ToString('o')
    activation_id = $binding.activation_id
    hard_end_utc = $deadlineUtc.ToString('o')
    before_hard_end_at_validation = ($now -lt $deadlineUtc)
    validation_scope = 'Metadata only: frozen input hashes, supplied R011 inventory hashes, JSON parse, required artifact presence'
    mathematical_verification = 'NOT_PERFORMED_BY_SCRIPT'
    source_checks = $checks
    semantic_read_entries = $entries.Count
    output_directory = 'results/R012_A'
    command = 'powershell: & ./results/R012_A/BUILD_DELIVERY_001.ps1'
}
[System.IO.File]::WriteAllText((Join-Path $outputRoot 'DELIVERY_VALIDATION_001.json'), ($log | ConvertTo-Json -Depth 10), $utf8)

$checksumLines = @()
foreach ($file in (Get-ChildItem -LiteralPath $outputRoot -File | Where-Object { $_.Name -ne 'CHECKSUMS_001.sha256' } | Sort-Object Name)) {
    $hash = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $checksumLines += $hash + '  ' + $file.Name
}
[System.IO.File]::WriteAllText((Join-Path $outputRoot 'CHECKSUMS_001.sha256'), (($checksumLines -join "`n") + "`n"), $utf8)
Write-Output ($log | ConvertTo-Json -Depth 10)
Write-Output ('Checksum entries: ' + $checksumLines.Count + '; self excluded')
