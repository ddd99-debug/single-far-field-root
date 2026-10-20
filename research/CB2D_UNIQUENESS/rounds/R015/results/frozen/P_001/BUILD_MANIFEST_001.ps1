$ErrorActionPreference = 'Stop'
$workspacePath = (Get-Location).Path
$stagePath = Join-Path $workspacePath 'results/R015_P'
$readSpecifications = @(
    @('AGENTS.md', 'complete', 'Current workspace and role contract; tail reread after the combined initial output was truncated.', $false),
    @('input/USER_REQUEST.md', 'complete', 'Current original-p dual-track authorization and role limits.', $false),
    @('input/TASK.md', 'complete', 'P general proof responsibility, stage outputs and round limits.', $false),
    @('input/MATH_AND_ASSESSMENT.md', 'complete', 'Exact R014 scope and nonlinear authorization; proposals are not accepted mathematics.', $false),
    @('input/PROJECT_BINDING.json', 'complete', 'Identity and problem-hash binding; not a live Goal or Git readback.', $false),
    @('input/RUN_CLOCK.json', 'complete', 'Original T0 and unchanged hard deadline.', $false),
    @('input/SOURCE_MAP.json', 'complete', 'Source provenance and historical reading boundaries; not proof acceptance.', $false),
    @('data/cb2d/CB2D-R001-20261016.md', 'complete', 'Authoritative original mathematical statement; old direction-only restriction superseded by current request.', $true),
    @('data/cb2d/CB2D-R001-20261016.refs/R014_REPORT.md', 'complete', 'Previous checkpoint and exact linear/nonlinear scope; no carrying fixed-seed mathematics.', $false),
    @('data/cb2d/CB2D-R001-20261016.refs/R014_REVIEW_SCOPE.md', 'complete', 'Author/nonauthor and verification boundaries.', $false),
    @('data/cb2d/CB2D-R001-20261016.refs/R014_PROOF_INVENTORY.md', 'complete', 'Source index and hashes only; no whole-archive reconstruction.', $false),
    @('data/cb2d/CB2D-R001-20261016.refs/R014_P001.md', 'complete', 'Prior phase-period proof and exactly conserved boundary tensor; combined-output truncation recovered by reading lines 356-end.', $false),
    @('data/cb2d/CB2D-R001-20261016.refs/R014_P002.md', 'complete', 'Prior scoped source-ray exclusion and its nonpromotion; full file covered by initial read and explicit 1-135,136-230,231-end reads.', $false),
    @('data/cb2d/CB2D-R001-20261016.refs/R014_R002.md', 'complete', 'Prior challenge, b versus q, all-mode and real-phase limitations; read in 1-360,361-700,701-end chunks.', $false),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_BOUNDARY_ORDER.md', 'complete', 'Sections 2-4: finite boundary order proof, weighted frequency and planar Helmholtz lift.', $true),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_GEOMETRY.md', 'complete', 'Sections 3-8: accessible geometry, finite transverse graph and connected outer hull; BO supplied separately.', $true),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_ERRATA.md', 'complete', 'Current interpretation of historical dependency wording and exact scope.', $true),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_ACTIVE_CELLS.md', 'complete', 'Complete Q_j domains, all hidden fluid, zero traces, field regularity and hull source. No opposite-field gluing.', $true),
    @('data/cb2d/CB2D-R001-20261016.refs/R001_FULL_SOURCE.md', 'complete', 'Original 2D source, optical and force constants; translation-rotation theorem read but not carrying.', $true),
    @('.agents/skills/obtain-immediate-conclusions/SKILL.md', 'complete', 'Local skill applied with direct-user override: file records replace prohibited MCP memory operations.', $false),
    @('.agents/skills/search-math-results/SKILL.md', 'complete', 'Local retrieval skill adapted to explicit ban on theorem-search MCP retries. Built-in web only; no imported paper theorem.', $false),
    @('.agents/skills/construct-counterexamples/SKILL.md', 'complete', 'Used to test the incoming-smoothing inference; not a physical counterpair construction.', $false)
)
$readRecords = foreach ($spec in $readSpecifications) {
    $filePath = Join-Path $workspacePath $spec[0]
    $item = Get-Item -LiteralPath $filePath
    [ordered]@{
        path = $spec[0]
        actual_read_status = $spec[1]
        scope_and_use = $spec[2]
        carrying = $spec[3]
        bytes = $item.Length
        sha256 = (Get-FileHash -LiteralPath $filePath -Algorithm SHA256).Hash.ToLowerInvariant()
    }
}
$binding = Get-Content -LiteralPath 'input/PROJECT_BINDING.json' -Raw | ConvertFrom-Json
$actualProblemHash = (Get-FileHash -LiteralPath 'data/cb2d/CB2D-R001-20261016.md' -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actualProblemHash -ne $binding.problem_sha256) { throw 'Problem bytes do not match the supplied binding.' }
$firstFreeze = Get-Content -LiteralPath (Join-Path $stagePath 'FIRST_FREEZE_001.json') -Raw | ConvertFrom-Json
$currentProofHash = (Get-FileHash -LiteralPath (Join-Path $stagePath 'PERSONAL_DERIVATION_001.md') -Algorithm SHA256).Hash.ToLowerInvariant()
if ($currentProofHash -ne $firstFreeze.sha256) { throw 'First frozen derivation bytes changed.' }
$ledger = [ordered]@{
    stage = 'P_001'
    generated_at_utc = [DateTime]::UtcNow.ToString('o')
    terminal_verdict = 'CHECKPOINT'
    RH_MODE = 'RETHLAS_ONLY'
    problem_id = 'cb2d/CB2D-R001-20261016'
    allowed_history = 'Fixed current P packet and necessary local dependencies, all within cwd.'
    current_C_work_received_or_read = $false
    total_blindness_claimed = $false
    requested_model = 'gpt-6-astra'
    requested_reasoning_effort = 'ultra'
    backend_weights = 'UNKNOWN'
    problem_hash_matches_supplied_binding = $true
    first_substantive_draft_hash_unchanged = $true
    local_reads = @($readRecords)
    external_reads = @(
        [ordered]@{
            url = 'https://arxiv.org/abs/2610.12206'
            source_type = 'primary author abstract'
            actual_scope = 'Abstract and metadata through successful web tool.'
            carrying = $false
            use = 'Quantifier warning only: input may depend on the two configurations.'
            captured_tool_text = 'sources/WEB_ARXIV_ABSTRACT_001.json'
        },
        [ordered]@{
            url = 'https://arxiv.org/html/2610.12206v1'
            source_type = 'primary author HTML excerpt'
            actual_scope = 'Returned excerpt through the beginning of Lemma 2.1 proof, including Theorem 1.2 and Remark 1.4; not complete paper.'
            carrying = $false
            theorem_imported = $false
            local_download = 'FAILED: Authentication failed, see inner exception.'
            retried_or_bypassed = $false
            captured_tool_text = 'sources/WEB_ARXIV_PARTIAL_HTML_001.json'
            failure_log = 'DOWNLOAD_FAILURE_001.log'
        }
    )
    web_search_queries = @(
        'inverse obstacle scattering single plane wave sound soft nested obstacles Schiffer conjecture uniqueness two dimensions spectral',
        'Dirichlet eigenfunctions momentum matrix Rellich identity boundary products Helmholtz scattering uniqueness',
        'site.arxiv.org single incident plane wave sound soft obstacle uniqueness nodal domains nested eigenfunctions',
        'site.arxiv.org scattering obstacle time delay interior domain difference single plane wave frequency derivative Green identity',
        '"nested" "obstacles" "single" "plane wave" uniqueness',
        '"plane wave" "closed nodal" scattering',
        '"Schiffer" "nested"'
    )
    search_scope = 'Snippets were screening only. No theorem imported from a search hit; no primary theorem-search MCP call or retry.'
    deliberately_not_read_or_imported = @(
        'Current C work', 'R013_MAIN002 (not used)',
        'R014 C003/C004 executable certificate bodies (scope reports only; no replay)',
        'R014 MAIN005 author mathematics',
        'Other archive, external filesystem, Git or live Goal state'
    )
    services_or_nested_roles_used = $false
    memory_persistence_claimed = $false
}
$ledger | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $stagePath 'READ_LEDGER_001.json') -Encoding utf8
$requiredNames = @('PERSONAL_DERIVATION_001.md','RESULT_001.md','STATE_DELTA_001.md','DEPENDENCY_GRAPH_001.json','READ_LEDGER_001.json')
foreach ($name in $requiredNames) {
    if (-not (Test-Path -LiteralPath (Join-Path $stagePath $name) -PathType Leaf)) { throw "Missing required artifact: $name" }
}
$parsedJsonNames = @()
foreach ($item in (Get-ChildItem -LiteralPath $stagePath -Recurse -File -Filter '*.json')) {
    if ($item.Name -eq 'CHECKSUMS_001.json') { continue }
    $null = Get-Content -LiteralPath $item.FullName -Raw | ConvertFrom-Json
    $parsedJsonNames += [IO.Path]::GetRelativePath($stagePath,$item.FullName).Replace('\','/')
}
$files = foreach ($item in (Get-ChildItem -LiteralPath $stagePath -Recurse -File | Sort-Object FullName)) {
    if ($item.Name -eq 'CHECKSUMS_001.json') { continue }
    [ordered]@{
        path = [IO.Path]::GetRelativePath($stagePath,$item.FullName).Replace('\','/')
        bytes = $item.Length
        sha256 = (Get-FileHash -LiteralPath $item.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    }
}
$manifest = [ordered]@{
    stage = 'P_001'
    terminal_verdict = 'CHECKPOINT'
    generated_at_utc = [DateTime]::UtcNow.ToString('o')
    base_directory = 'results/R015_P'
    algorithm = 'SHA256'
    excludes = @('CHECKSUMS_001.json itself: no self-referential digest')
    first_frozen_derivation_unchanged = $true
    supplied_problem_binding_verified = $true
    json_parse_checks = $parsedJsonNames
    mathematics_verification = 'Not a mathematical verification; author-only analytic derivations.'
    files = @($files)
}
$manifest | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $stagePath 'CHECKSUMS_001.json') -Encoding utf8
[ordered]@{
    output_files_hashed = @($files).Count
    local_read_records = @($readRecords).Count
    first_derivation_sha256 = $currentProofHash
    problem_binding_matches = $true
    parsed_json_files = $parsedJsonNames
    checksum_path = 'results/R015_P/CHECKSUMS_001.json'
    mathematical_verification_claimed = $false
} | ConvertTo-Json -Depth 8
