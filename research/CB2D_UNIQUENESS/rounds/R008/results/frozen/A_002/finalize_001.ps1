$ErrorActionPreference = 'Stop'
$rRoot = (Get-Location).Path
$rPrefix = $rRoot.TrimEnd([IO.Path]::DirectorySeparatorChar) + [IO.Path]::DirectorySeparatorChar
$rOut = Join-Path $rRoot 'results/R008_A'
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)

function Resolve-InWorkspace([string]$relative) {
    $absolute = (Resolve-Path -LiteralPath (Join-Path $rRoot $relative)).Path
    if (-not $absolute.StartsWith($rPrefix, [StringComparison]::OrdinalIgnoreCase)) {
        throw "Resolved path outside workspace: $relative"
    }
    return $absolute
}
function Write-NewUtf8([string]$path, [string]$content) {
    $stream = [IO.File]::Open($path, [IO.FileMode]::CreateNew, [IO.FileAccess]::Write)
    try {
        $bytes = $utf8NoBom.GetBytes($content)
        $stream.Write($bytes, 0, $bytes.Length)
    } finally { $stream.Dispose() }
}

$fullReads = @(
    'input/NEXT_TASK.md',
    'input/PROJECT_BINDING.json',
    'input/RUN_CLOCK.json',
    'data/cb2d/CB2D-R001-20261016.md',
    '.agents/skills/obtain-immediate-conclusions/SKILL.md',
    '.agents/skills/search-math-results/SKILL.md',
    '.agents/skills/construct-counterexamples/SKILL.md',
    'data/cb2d/CB2D-R001-20261016.refs/R007/REPORT.md',
    'data/cb2d/CB2D-R001-20261016.refs/R007/PROOF_INVENTORY.md',
    'data/cb2d/CB2D-R001-20261016.refs/R007/REVIEW_SCOPE.md',
    'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md',
    'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md',
    'data/cb2d/CB2D-R001-20261016.refs/R007/results/frozen/MAIN_005/PERSONAL_DERIVATION_005.md',
    'data/cb2d/CB2D-R001-20261016.refs/R005/results/reviews/corner_scope/frozen/DEPENDENCIES.md',
    'data/cb2d/CB2D-R001-20261016.refs/R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md',
    'data/cb2d/CB2D-R001-20261016.refs/R005/results/reviews/corner_scope/frozen/C_CORNER_EXCLUSION_CANDIDATE_004_v2.md',
    'data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_ANGULAR_ARRIVALS_001.md',
    'data/cb2d/CB2D-R001-20261016.refs/R003/results/math/M_MIXED_COLLAR_004.md',
    'data/cb2d/CB2D-R001-20261016.refs/R003/results/reviews/final_source_scope/frozen/M_HARMONIC_DEFECT_006.md',
    'data/cb2d/CB2D-R001-20261016.refs/R003/results/reviews/final_source_scope/frozen/M_CORNER_ORIENTATION_005_v2.md',
    'data/cb2d/CB2D-R001-20261016.refs/R003/results/reviews/joined_scope/frozen/A_BOUNDARY_MEASURE_001.md',
    'data/cb2d/CB2D-R001-20261016.refs/R005/results/lanes/C/FINITE_DISK_COMPARISON_AND_ROUTE_DECISION_015.md',
    'data/cb2d/CB2D-R001-20261016.refs/R005/results/lanes/C/EXPLICIT_HARDY_MEASURE_TRANSFER_TEST_014.md',
    'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md',
    'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md',
    'data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/INTERFACE_CHECK.md',
    'data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md',
    'data/cb2d/CB2D-R001-20261016.refs/R001/results/math/B/MONODROMY_SOURCE_PAIRING_001.md',
    'data/cb2d/CB2D-R001-20261016.refs/R005/results/lanes/B/M006_MIXED_HIGH_SHEET_COMPACTNESS.md',
    'data/cb2d/CB2D-R001-20261016.refs/R005/results/math/M_ATOMIC_COORDINATE_BALANCE_001.md',
    'data/cb2d/CB2D-R001-20261016.refs/R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md'
)
$metadataReads = @('input/R007_EXACT_INPUTS.json')
$snippetReads = @(
    'data/cb2d/CB2D-R001-20261016.refs/R005/results/math/M_LOCAL_HARDY_GLOBAL_TRANSFER_010.md',
    'data/cb2d/CB2D-R001-20261016.refs/R005/results/lanes/A/INTERIOR_ALL_MODE_INTERCHANGE_006.md'
)
$idx = Get-Content -Raw -LiteralPath (Resolve-InWorkspace 'input/R007_EXACT_INPUTS.json') | ConvertFrom-Json
$binding = Get-Content -Raw -LiteralPath (Resolve-InWorkspace 'input/PROJECT_BINDING.json') | ConvertFrom-Json
$refPrefix = 'data/cb2d/CB2D-R001-20261016.refs/'
$readEntries = @()
foreach ($path in ($fullReads + $metadataReads + $snippetReads)) {
    $absolute = Resolve-InWorkspace $path
    $file = Get-Item -LiteralPath $absolute
    $hash = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
    $lines = @(Get-Content -LiteralPath $absolute).Count
    $expected = $null
    $fixed = $null
    if ($path.StartsWith($refPrefix + 'R007/')) {
        $key = $path.Substring($refPrefix.Length)
        $entry = @($idx.files | Where-Object { $_.path -eq $key })
        if ($entry.Count -ne 1) { throw "Missing or ambiguous fixed index: $key" }
        $expected = $entry[0].sha256
        $fixed = $entry[0].fixed_commit
        if ($hash -ne $expected -or $file.Length -ne $entry[0].bytes) { throw "Frozen mismatch: $key" }
    }
    if ($path -eq 'data/cb2d/CB2D-R001-20261016.md') {
        $expected = $binding.problem_sha256
        if ($hash -ne $expected) { throw 'Original problem hash mismatch' }
    }
    if ($path.EndsWith('C_CORNER_EXCLUSION_CANDIDATE_004_v2.md')) {
        $expected = 'b856878f894902e69864163a3562f9f5e6eb9c2ba9b390b88d0d23e14624fafb'
        if ($hash -ne $expected) { throw 'Old C exact candidate hash mismatch' }
    }
    $mode = 'full_body_read'
    $range = @(@(1,$lines))
    if ($metadataReads -contains $path) { $mode='machine_metadata_read'; $range=@() }
    if ($snippetReads -contains $path) { $mode='rg_snippets_only_not_bearing'; $range=@() }
    $readEntries += [ordered]@{path=$path;bytes=$file.Length;lines=$lines;sha256=$hash;read_mode=$mode;ranges=$range;expected_sha256=$expected;fixed_commit=$fixed;hash_match=($null -eq $expected -or $hash -eq $expected)}
}
$utc = [DateTime]::UtcNow.ToString('o')
$ledger = [ordered]@{
    round='R008';role='A';problem_id=$binding.problem_id;recorded_utc=$utc;
    baseline=$idx.baseline;current_entry='results/R008_A/RESULT_002.md';
    entries=$readEntries;
    scope_notes=@(
        'Only full_body_read entries are mathematical full-read claims. Metadata parsing and snippet search are distinguished.',
        'Initial combined index/list output was truncated; it is not used as evidence of reading historical proof bodies.',
        'R1 B002 report was completed by explicit line 191-310 and 301-356 rereads after a combined-output truncation.',
        'R003 mixed collar and R005 C014/C015 were separately reread in full after combined-output truncation.',
        'The whole old C nineteen-file audit package and its two old independent reports were not freshly reaudited. Exact used bodies and the original scope document were read; no inherited acceptance label replaces the new derivations.',
        'MAIN005 was fully read; its new jets remain author-level and are not a premise of the new results.',
        'All workspace paths were resolved and checked inside the current workspace; no Git command or external filesystem inspection was performed.'
    )
}
$ledgerPath = Join-Path $rOut 'READ_LEDGER_001.json'
$integrityPath = Join-Path $rOut 'INTEGRITY_001.json'
$checksumPath = Join-Path $rOut 'CHECKSUMS.sha256'
foreach ($target in @($ledgerPath,$integrityPath,$checksumPath)) {
    if (Test-Path -LiteralPath $target) { throw "Refusing overwrite: $target" }
}
foreach ($state in @('STATE_DELTA_001.json','STATE_DELTA_002.json','SEARCH_LOG_001.json','SEARCH_003_RAW.json')) {
    $null = Get-Content -Raw -LiteralPath (Join-Path $rOut $state) | ConvertFrom-Json
}
$memoryDir = Resolve-InWorkspace 'memory/cb2d/CB2D-R001-20261016'
$memoryFiles = @(Get-ChildItem -LiteralPath $memoryDir -File)
$memoryCounts = @()
foreach ($file in $memoryFiles) {
    $count = 0
    if ($file.Extension -eq '.jsonl') {
        foreach ($line in Get-Content -LiteralPath $file.FullName) {
            if ($line.Trim().Length -gt 0) { $null=$line | ConvertFrom-Json; $count++ }
        }
    } elseif ($file.Extension -eq '.json') {
        $null=Get-Content -Raw -LiteralPath $file.FullName | ConvertFrom-Json
    }
    $memoryCounts += [ordered]@{name=$file.Name;jsonl_records=$count}
}
Write-NewUtf8 $ledgerPath (($ledger | ConvertTo-Json -Depth 15) + [Environment]::NewLine)
$artifactEntries = @()
foreach ($file in Get-ChildItem -LiteralPath $rOut -File | Sort-Object Name) {
    $artifactEntries += [ordered]@{name=$file.Name;bytes=$file.Length;sha256=(Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()}
}
$integrity = [ordered]@{
    created_utc=$utc;status='BYTE_CHECK_PASS_NOT_MATHEMATICAL_VERIFICATION';
    current_result='RESULT_002.md';current_state='STATE_DELTA_002.json';current_dependency_graph='DEPENDENCY_GRAPH_002.mmd';
    superseded_001_claims=@('infinity-only weighted support','Green-height corollary');
    exact_R007_inputs_checked=@($readEntries | Where-Object {$null -ne $_.fixed_commit}).Count;
    original_problem_hash_match=$true;old_C_exact_candidate_hash_match=$true;
    full_body_reads=$fullReads.Count;metadata_only_reads=$metadataReads.Count;snippet_only_reads=$snippetReads.Count;
    artifacts_before_integrity=$artifactEntries;memory_snapshot_counts=$memoryCounts;
    no_original_files_overwritten=$true;no_canonical_state_edit=$true;
    mathematical_verification='AUTHOR_SELF_CHECK_ONLY_WITH_RECORDED_CORRECTION';
    external_verifier_calls=0;fresh_nonauthor_reviews=0
}
Write-NewUtf8 $integrityPath (($integrity | ConvertTo-Json -Depth 15) + [Environment]::NewLine)
$checksumLines = @()
$hashFiles = @((Get-ChildItem -LiteralPath $rOut -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'})) + $memoryFiles
foreach ($file in $hashFiles | Sort-Object FullName) {
    if (-not $file.FullName.StartsWith($rPrefix,[StringComparison]::OrdinalIgnoreCase)) { throw 'Output boundary check failed' }
    $relative = $file.FullName.Substring($rPrefix.Length).Replace('\','/')
    $hash = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $checksumLines += "$hash  $relative"
}
Write-NewUtf8 $checksumPath (($checksumLines -join [Environment]::NewLine) + [Environment]::NewLine)
[ordered]@{status='PASS';created_utc=$utc;current_entry='RESULT_002.md';full_reads=$fullReads.Count;frozen_R007_checked=$integrity.exact_R007_inputs_checked;checksummed_files=$checksumLines.Count;mathematical_verification=$integrity.mathematical_verification} | ConvertTo-Json
