$ErrorActionPreference = 'Stop'
$workspace = [System.IO.Path]::GetFullPath((Join-Path $PSScriptRoot '../..'))
$requiredNames = @(
    'PERSONAL_DERIVATION_001.md',
    'READ_LEDGER_001.json',
    'CASE_COVERAGE_001.md',
    'STATE_DELTA_001.json',
    'RESULT.md',
    'STATE_DELTA.json',
    'DEPENDENCY_GRAPH.mmd'
)
foreach ($name in $requiredNames) {
    if (-not (Test-Path -LiteralPath (Join-Path $PSScriptRoot $name) -PathType Leaf)) {
        throw "Missing required output: $name"
    }
}
$state = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'STATE_DELTA_001.json') | ConvertFrom-Json
$stateAlias = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'STATE_DELTA.json') | ConvertFrom-Json
$ledger = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'READ_LEDGER_001.json') | ConvertFrom-Json
if ($state.verdict -ne 'CHECKPOINT' -or $stateAlias.verdict -ne 'CHECKPOINT') { throw 'Wrong terminal verdict' }
if ($state.target_status.complete_X0 -ne 'unproved') { throw 'Unexpected full-X0 promotion' }
if ($state.new_accepted_claims.Count -ne 0) { throw 'Unexpected accepted claim' }
if ($state.full_X0_candidate_count -ne 0 -or $state.whole_problem_verifier_submissions -ne 0) { throw 'Unexpected verification/candidate claim' }
if ((Get-FileHash -LiteralPath (Join-Path $PSScriptRoot 'STATE_DELTA.json')).Hash -ne
    (Get-FileHash -LiteralPath (Join-Path $PSScriptRoot 'STATE_DELTA_001.json')).Hash) { throw 'State aliases differ' }
$verifiedCount = 0
foreach ($entry in $ledger.entries) {
    $sourcePath = [System.IO.Path]::GetFullPath((Join-Path $workspace $entry.path))
    $prefix = $workspace.TrimEnd('\','/') + [System.IO.Path]::DirectorySeparatorChar
    if (-not $sourcePath.StartsWith($prefix,[System.StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace' }
    $sha = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($sha -ne $entry.sha256_verified) { throw ('Source changed: ' + $entry.path) }
    $verifiedCount++
}
$originalProblemHash = '6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'
$currentProblemHash = (Get-FileHash -LiteralPath (Join-Path $workspace 'data/cb2d/CB2D-R001-20261016.md') -Algorithm SHA256).Hash.ToLowerInvariant()
if ($currentProblemHash -ne $originalProblemHash) { throw 'Original problem hash differs from binding' }
$mainPath = Join-Path $PSScriptRoot 'PERSONAL_DERIVATION_001.md'
$mainLines = @(Get-Content -LiteralPath $mainPath)
$openDisplays = @($mainLines | Where-Object { $_.Trim() -eq '\[' }).Count
$closeDisplays = @($mainLines | Where-Object { $_.Trim() -eq '\]' }).Count
if ($openDisplays -ne $closeDisplays) { throw 'Unbalanced display delimiters' }
$stateText = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'STATE_DELTA_001.json')
$report = [ordered]@{
    validation_utc = [DateTime]::UtcNow.ToString('o')
    kind = 'artifact consistency and byte-integrity checks only'
    mathematical_verification = 'No proof service, formal proof, independent model, or numerical certificate'
    required_artifacts_present = $requiredNames
    json_parsing = 'success'
    state_alias_bytes_match = $true
    terminal_verdict = $state.verdict
    accepted_claim_count = $state.new_accepted_claims.Count
    source_hashes_rechecked = $verifiedCount
    reference_manifest_matches = @($ledger.entries | Where-Object {$_.manifest_bytes_match -eq $true}).Count
    authoritative_problem_hash_matches = $true
    derivation_lines = $mainLines.Count
    display_pairs = $openDisplays
    prior_operational_failure = 'One read-ledger grouping error was corrected; the failed run wrote no ledger. One tool-script parse error executed no operation. See AUTHOR_CHECK_001.md.'
    first_open_arrow = $state.first_open_arrow
    numeric_or_executable_mathematical_claims = 0
    external_search_or_memory_retry = $false
}
$reportPath = Join-Path $PSScriptRoot 'VALIDATION_001.json'
[System.IO.File]::WriteAllText($reportPath, ($report | ConvertTo-Json -Depth 8), [System.Text.UTF8Encoding]::new($false))
Write-Output ([ordered]@{artifacts='present';source_hashes_rechecked=$verifiedCount;reference_manifest_matches=$report.reference_manifest_matches;json='parsed';verdict=$state.verdict;display_pairs=$openDisplays;mathematical_verification='not performed'} | ConvertTo-Json -Compress)
