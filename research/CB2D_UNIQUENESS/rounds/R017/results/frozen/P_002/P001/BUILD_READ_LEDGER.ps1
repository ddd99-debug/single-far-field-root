$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$outputDir = Join-Path $taskRoot 'results/cb2d/CB2D-R001-20261016/P001'
$sourceDir = 'data/cb2d/CB2D-R001-20261016.refs'
$readScopes = [ordered]@{
    'AGENTS.md' = 'FULL; current local overlay and overriding current-round contract'
    'data/cb2d/CB2D-R001-20261016.md' = 'FULL; authoritative original physical problem; direction override only'
    'input/USER_REQUEST.md' = 'FULL; staged visible user request'
    'input/TASK.md' = 'FULL; actual input/ location after failed root-level reads'
    'input/MATH_TARGETS.md' = 'FULL; standard endpoint and gate scope'
    'input/SOURCE_MAP.json' = 'FULL; map, not proof acceptance'
    'input/MANIFEST.json' = 'FULL; frozen task-byte expectations'
    'input/PROJECT_BINDING.json' = 'FULL; read-only local binding, no live service/Git verification'
    'input/RUN_CLOCK.json' = 'FULL; original R017 clock retained'
    'input/INPUT_BINDING.json' = 'FULL; staged hashes and provenance'
    'input/EXACT_INPUTS.json' = 'FULL; reference byte expectations, remapped by id to the provided data refs directory'
    "$sourceDir/R016_REPORT.md" = 'FULL; reread individually after initial long result'
    "$sourceDir/R016_PROOF_INVENTORY.md" = 'FULL; scope/provenance, not reacceptance'
    "$sourceDir/R016_REVIEW_SCOPE.md" = 'FULL; reread individually, old EPERM boundary preserved'
    "$sourceDir/R001_FULL_SOURCE.md" = 'FULL; carrying source Green identity, constants and normal signs reconstructed'
    "$sourceDir/R001_ERRATA.md" = 'FULL; historical scope corrections retained'
    "$sourceDir/R001_GEOMETRY.md" = 'FULL; branch/topology context only; no new X2 claim depends on its BO chain'
    "$sourceDir/R016_C001.md" = 'FULL mathematical text by combined/ranged reads; sections 2,4,5,7 read in full; no old code or numerical replay'
    "$sourceDir/R016_P001.md" = 'FULL; gauge/operator route failures and deduplication'
    "$sourceDir/R016_P002.md" = 'FULL mathematical text by combined/ranged reads; zero-wall/current/shear/body cancellation retained'
    "$sourceDir/R016_MAIN003.md" = 'FULL mathematical text by combined/ranged reads; first 105 lines separately recovered; no old certificate execution'
    '.agents/skills/obtain-immediate-conclusions/SKILL.md' = 'FULL; fixed-file override applied'
    '.agents/skills/construct-counterexamples/SKILL.md' = 'FULL; fixed-file override applied'
    '.agents/skills/search-math-results/SKILL.md' = 'FULL; prohibited theorem-search/memory defaults not followed'
    '.agents/skills/direct-proving/SKILL.md' = 'FULL; direct screening in this author context only'
    '.agents/skills/propose-subgoal-decomposition-plans/SKILL.md' = 'FULL; distinct mechanisms persisted locally'
    '.agents/skills/identify-key-failures/SKILL.md' = 'FULL; failures retained without new roles'
}
$referenceManifest = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'input/EXACT_INPUTS.json') | ConvertFrom-Json
$taskManifest = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'input/MANIFEST.json') | ConvertFrom-Json
$binding = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'input/PROJECT_BINDING.json') | ConvertFrom-Json
$inputBinding = Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'input/INPUT_BINDING.json') | ConvertFrom-Json
$records = foreach ($relative in $readScopes.Keys) {
    $absolute = [System.IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
    if (-not $absolute.StartsWith($taskRoot + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Out-of-workspace read rejected by ledger builder' }
    $item = Get-Item -LiteralPath $absolute
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $absolute).Hash.ToLowerInvariant()
    $expected = $null
    $origin = $null
    if ($relative.StartsWith($sourceDir + '/')) {
        $id = [System.IO.Path]::GetFileNameWithoutExtension($relative)
        $entry = $referenceManifest.files | Where-Object { $_.id -eq $id }
        $expected = $entry.sha256
        $origin = [ordered]@{ ref = $entry.ref; repository_path = $entry.path; staged_manifest_local_path = $entry.local }
    } elseif ($relative -in @('input/TASK.md','input/MATH_TARGETS.md','input/SOURCE_MAP.json')) {
        $name = [System.IO.Path]::GetFileName($relative)
        $entry = $taskManifest.files | Where-Object { $_.path -eq $name }
        $expected = $entry.sha256
    } elseif ($relative -eq 'data/cb2d/CB2D-R001-20261016.md') {
        $expected = $binding.problem_sha256
    } elseif ($relative -eq 'input/USER_REQUEST.md') {
        $expected = $inputBinding.user_request.sha256
    }
    [ordered]@{ path = $relative; bytes = $item.Length; sha256 = $hash; expected_sha256 = $expected; matches_expected = $(if ($expected) { $hash -eq $expected } else { $null }); read_scope = $readScopes[$relative]; origin = $origin }
}
$mismatches = @($records | Where-Object { $_.matches_expected -eq $false })
$ledger = [ordered]@{
    activation_id = 'CB2D-R017-20261021T073820Z-74452e8e'
    RH_MODE = 'RETHLAS_ONLY'
    author = 'P001'
    generated_utc = [DateTime]::UtcNow.ToString('o')
    scope = 'Actual mathematical reading is recorded separately from hash comparison. No current-round C/main/R draft was read.'
    expected_hash_mismatches = $mismatches.Count
    records = @($records)
    staged_but_not_read_as_proofs = @('R001_ACTIVE_CELLS.md','R001_BOUNDARY_ORDER.md','R013_MAIN002.md','R013_REVIEW_SCOPE.md')
    external = @([ordered]@{ id = 'Savina-1009.1262'; url = 'https://arxiv.org/abs/1009.1262'; read_scope = 'Search result metadata/snippet only; PDF download authentication failure; no proof read'; carrying = $false })
    no_external_filesystem_content_read = $true
    source_replay = 'NONE'
    old_memory_and_search_refusals = 'PRESERVED; no calls or retries'
}
$ledger | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath (Join-Path $outputDir 'READ_LEDGER.json') -Encoding utf8
[ordered]@{ files_hashed = $records.Count; expected_hash_comparisons = @($records | Where-Object { $null -ne $_.matches_expected }).Count; expected_hash_mismatches = $mismatches.Count } | ConvertTo-Json
if ($mismatches.Count -gt 0) { throw 'Input hash mismatch; do not promote staged identity' }
