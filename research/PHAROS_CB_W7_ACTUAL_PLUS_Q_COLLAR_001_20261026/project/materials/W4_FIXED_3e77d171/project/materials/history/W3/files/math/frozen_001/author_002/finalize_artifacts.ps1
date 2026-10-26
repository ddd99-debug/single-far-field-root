$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$taskOut = Join-Path $taskRoot 'results/W3_ENTRY'
$utf8 = [System.Text.UTF8Encoding]::new($false)

function Inside([string]$relative) {
    $resolved = [System.IO.Path]::GetFullPath((Join-Path $taskRoot $relative))
    if (-not $resolved.StartsWith($taskRoot + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw "Outside workspace: $relative"
    }
    return $resolved
}
function JsonFile([string]$name, $value) {
    $dest = Inside ('results/W3_ENTRY/' + $name)
    [System.IO.File]::WriteAllText($dest, ($value | ConvertTo-Json -Depth 30) + "`n", $utf8)
}
function Reading([string]$path, [string]$mode, $ranges, [string]$use, [string]$searchPattern = '') {
    $absolute = Inside $path
    $lines = [System.IO.File]::ReadAllLines($absolute)
    if ($mode -eq 'personally_full_read') { $ranges = @(@(1, $lines.Count)) }
    $matches = @()
    if ($searchPattern) {
        $matches = @(Select-String -LiteralPath $absolute -Pattern $searchPattern | ForEach-Object { $_.LineNumber })
    }
    return [ordered]@{
        path = $path
        sha256 = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
        total_lines = $lines.Count
        status = $mode
        confirmed_ranges_inclusive_1_based = @($ranges)
        additional_search_match_lines_only = $matches
        use = $use
    }
}

$reads = @()
$reads += Reading 'data/W3_ENTRY.md' 'personally_full_read' @() 'Authoritative full W3 task; finite user overrides take precedence.'
foreach ($name in @('STATEMENT.md','PROOF.md','PARAMETER_WINDOW.md','ENTRY_AND_CUMULATIVE_BUDGET.md','FAILED_PATHS.md','RESULT.md')) {
    $reads += Reading ('input/author001_frozen/' + $name) 'personally_full_read' @() 'Frozen unreviewed author proposal, not accepted proof authority.'
}
$reads += Reading '.codex/config.toml' 'personally_full_read' @() 'Configured model/effort and disabled model-backed roles; not runtime attestation.'
foreach ($name in @('obtain-immediate-conclusions','direct-proving','construct-counterexamples')) {
    $reads += Reading ('.agents/skills/' + $name + '/SKILL.md') 'personally_full_read' @() 'Local proof/memory skill, subject to explicit finite overrides.'
}
$w1 = 'input/public_corpus/0a06d267ef34e568202ecff50ab74f23b8da9539c350810f4f84ac5142e27321.md'
$reads += Reading $w1 'personally_partial_read' @(@(74,232),@(300,355)) 'Macro source/optical choices, actual initial transfer and first outer path, control-price scope.' '^#|Lbar|C_source|source|strong|n_star|delta|eta|varepsilon'
$w2 = 'input/public_corpus/W2/files/native/author_001/results/W2/PROOF.md'
$reads += Reading $w2 'personally_partial_read' @(@(1,164),@(198,323),@(325,489),@(491,530)) 'Complete weak response, finite-test identity, realized selector, low/high geometry costs and ordinary branch.' '^#|Cerr|C_err|N_\*|alpha|C6|kappa|Y_plus|Lbar'
$ac6 = 'input/public_corpus/20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c.md'
$reads += Reading $ac6 'personally_partial_read' @(@(984,1108)) 'Original n,h intersection and complete error moduli at the same roots.' '^#|46|45|54|source|强|Y_\+|Y\+|s\^3|s³|Eplus|E_\+'
$affc = 'input/public_corpus/564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4.md'
$reads += Reading $affc 'personally_partial_read' @(@(338,559),@(632,681),@(849,903)) 'Full separated kernels, periodic quadrature, scalar source expansion, all-column physical transfer.' '^#|K_0|K0|K_1|K1|e_mass|45|46|Yplus|C_R|source.*expan|source.*error|R_src|Eplus|E_\+'
foreach ($path in @(
    'input/public_corpus/W2/files/native/author_001/results/W2/COSTS_AND_REPEATABILITY.md',
    'input/public_corpus/W2/files/review/PUBLIC_FINAL_RESPONSE.txt',
    'input/public_corpus/W2/files/review/NATIVE_REGISTRATION_STATUS.json',
    'input/public_corpus/W2/files/input/EXECUTION_CONTRACT.md',
    'input/public_corpus/W2/files/coordinator/RESULT.md'
)) {
    $reads += Reading $path 'personally_full_read' @() 'Historical costs/evidence/scope only; no new acceptance and no replay of registration.'
}
$reads += Reading 'input/public_corpus/W2/INDEX.md' 'personally_partial_read' @(@(1,5)) 'Confirmed header; long incidental listing not counted as a complete read.'
$metadata = @(
    @{path='input/public_corpus/BOUND_SOURCE_INDEX.json';fields=@('path','sha256');note='All records in projected fields.'},
    @{path='input/public_corpus/W2_BOUND_SOURCE_INDEX.json';fields=@('path','sha256');note='All records in projected fields.'},
    @{path='input/public_corpus/ADDITIONAL_CORE_INDEX.json';fields=@('sha256','representative','fact_id');note='All records in projected fields; logical-path histories not counted.'},
    @{path='input/public_corpus/W2/files/native/author_001/results/W2/DEPENDENCIES.json';fields=@('problem_id','state','evidence_level','new_external_papers','inherited_primary_paper_scope','W2_review','formalization','canonical_promotion');note='Projected fields; truncated incidental raw metadata is not a complete personal read.'},
    @{path='input/public_corpus/W2/files/input/SOURCE_LOCK.json';fields=@('W1_evidence','reading_inheritance','protected_policy');note='Projected evidence/scope fields; historical reading counts not inherited as personal reads.'}
)
foreach ($entry in $metadata) {
    $entry.sha256 = (Get-FileHash -LiteralPath (Inside $entry.path) -Algorithm SHA256).Hash.ToLowerInvariant()
}
JsonFile 'PERSONAL_READING.json' ([ordered]@{
    reader='native author_002 job2'; problem_id='W3_ENTRY'; RH_MODE='RETHLAS_ONLY'
    history_visibility='Task, frozen author001, explicitly staged public corpus only'
    read_boundary='No reads outside this workspace. Global rh-workflow skill not read: no local copy was present.'
    policy='Only confirmed delivered ranges count. Retrieval, hashing, filenames, inherited receipts and truncated incidental output are not full reads.'
    confirmed_reads=$reads; projected_metadata_reads=$metadata
    original_history_fully_reread=$false; original_source_existence_independently_reconstructed=$false
    remote_sources_consulted=@(); new_external_papers=@()
})

$requiredHashes = @{
    $w1='0a06d267ef34e568202ecff50ab74f23b8da9539c350810f4f84ac5142e27321'
    $w2='18183d6d3930aaee81978f1e74f94d636f3ef72270e04b6e1d4be54c6b678327'
    $ac6='20e70b323da6fa057ad2c598f9c218ea7d424935318fd8576546b48c7645a18c'
    $affc='564e8b7342aed0d9816ad4a33cc72e218f1a5336e0ecd9ea7997baa16cdc20b4'
}
foreach ($path in $requiredHashes.Keys) {
    $actualHash=(Get-FileHash -LiteralPath (Inside $path) -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualHash -ne $requiredHashes[$path]) { throw "Source hash mismatch: $path" }
}
$depSources = @($reads | Where-Object { $_.path.StartsWith('input/') } | ForEach-Object {
    [ordered]@{path=$_.path;sha256=$_.sha256;status=$_.status;ranges=$_.confirmed_ranges_inclusive_1_based;use=$_.use}
})
JsonFile 'DEPENDENCIES.json' ([ordered]@{
    problem_id='W3_ENTRY'; role='native_author_job2'; RH_MODE='RETHLAS_ONLY'
    verdict='CHECKPOINT'; original_target='data/W3_ENTRY.md'
    authority='No root/control promotion. Independent nonauthor review is reserved to root.'
    sources=$depSources
    mathematical_boundary=@{
        historical_initial_source='Conditional to W1/ac6/affc complete source, positive h, full six-root existence and transfer interfaces; not reconstructed here.'
        W2='Consume scoped complete finite theorem and personally checked carrying intervals; original endpoint and selector fixed.'
        job1='Unreviewed author proposal; renewal, homogeneous realization, transport and safe-trajectory lemmas remain author dependencies.'
        new_derivations=@('PROOF (1)-(7): realized-selector strong increment correlations','PROOF (9)-(13): full-source upstream observer transfer','PROOF (14)-(18), (15a): actual source/price substitutions and first-block upstream bound','PROOF (22)-(24): full ambient travel bound and budget-specific residual floor')
        inherited_microlocal='W2 section0 retains repaired N37 and its Grubb/Taylor smooth scalar classical-calculus assumptions; no new paper import or personal PDF-reading claim.'
    }
    outstanding='Actual D0 data imply a finite halving update/block within the actual remaining ambient budget; tested ordinary price row PROOF (16) is unpaid.'
    actual_finite_halving_paid=$false; useful_cumulative_advance_paid=$false
    actual_interval_empty_proved=$false; obstruction_scope='Only the explicitly small total C1-debit class in PROOF section5.'
    registration='BLOCKED_UNCHANGED'; independent_review='NOT_RUN'; formalization='NOT_RUN'
    new_external_papers=@(); numerical_computational_claims=@()
    reproduction='Read listed intervals, preserve original source/selector, check symbolic substitutions in PROOF. finalize_artifacts.ps1 checks file integrity only.'
})

$log = [System.Collections.Generic.List[string]]::new()
$log.Add('Artifact-only checks. No proof verification, numerical scattering solve, or scan.')
$log.Add('Four carrying original source SHA-256 values matched their frozen identifiers.')
foreach ($file in Get-ChildItem -LiteralPath $taskOut -File -Filter '*.json') {
    $null = Get-Content -LiteralPath $file.FullName -Raw | ConvertFrom-Json
    $log.Add('JSON parsed: ' + $file.Name)
}
foreach ($name in @('PROOF.md','RESULT.md','FAILED_ATTEMPTS.md','ACTUAL_ENTRY_TABLE.md','DEPENDENCIES.json','PERSONAL_READING.json','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd')) {
    $file = Get-Item -LiteralPath (Inside ('results/W3_ENTRY/' + $name))
    if ($file.Length -eq 0) { throw "Empty required output: $name" }
    $log.Add('Required output present: ' + $name)
}
if (Test-Path -LiteralPath (Inside 'results/W3_ENTRY/blueprint_verified.md')) { throw 'Unexpected verified blueprint' }
$log.Add('No blueprint_verified.md produced.')
$log.Add('Sources remained read-only in this script; all writes confined to results/W3_ENTRY.')
[System.IO.File]::WriteAllLines((Inside 'results/W3_ENTRY/ARTIFACT_CHECKS.log'), $log, $utf8)
$checksumLines = @(Get-ChildItem -LiteralPath $taskOut -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name | ForEach-Object {
    (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $_.Name
})
[System.IO.File]::WriteAllLines((Inside 'results/W3_ENTRY/CHECKSUMS.sha256'), $checksumLines, $utf8)
Write-Output ($log -join "`n")
Write-Output ('Checksums written for ' + $checksumLines.Count + ' output files.')
