$ErrorActionPreference = 'Stop'
$taskRoot = (Resolve-Path -LiteralPath '.').Path
$packetRoot = (Resolve-Path -LiteralPath 'results/R008_B').Path
$memorySource = (Resolve-Path -LiteralPath 'memory/cb2d/CB2D-R001-20261016').Path
$snapshotRoot = Join-Path $packetRoot 'memory_snapshot_001'
$qaPath = Join-Path $packetRoot 'QA_LOG_001.json'
$checksumPath = Join-Path $packetRoot 'CHECKSUMS.sha256'
foreach ($target in @($packetRoot,$memorySource,$snapshotRoot,$qaPath,$checksumPath)) {
    if (-not $target.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) {
        throw 'Archive target outside the workspace'
    }
}
foreach ($target in @($snapshotRoot,$qaPath,$checksumPath)) {
    if (Test-Path -LiteralPath $target) { throw 'Immutable archive output already exists; use a new number.' }
}
$required = @('RESULT_001.md','FEEDBACK_CALCULATION_001.md','DIRECT_SINGULAR_REACH_001.md','EXACT_ALGEBRA_CHECK_001.md','READ_LEDGER_001.json','STATE_DELTA_001.json','DEPENDENCY_GRAPH.mmd','AUTHOR_QA_001.md','TASK_RECEIPT_001.md','INPUT_INTEGRITY_001.json')
foreach ($name in $required) {
    if (-not (Test-Path -LiteralPath (Join-Path $packetRoot $name))) { throw "Missing required artifact: $name" }
}
$state = Get-Content -Raw -LiteralPath (Join-Path $packetRoot 'STATE_DELTA_001.json') | ConvertFrom-Json
if ($state.terminal_verdict -ne 'CHECKPOINT' -or $state.target_complete -or $state.ends_R008) { throw 'Invalid checkpoint scope' }
$binding = Get-Content -Raw -LiteralPath 'input/PROJECT_BINDING.json' | ConvertFrom-Json
$problemHash = (Get-FileHash -LiteralPath 'data/cb2d/CB2D-R001-20261016.md' -Algorithm SHA256).Hash.ToLowerInvariant()
if ($problemHash -ne $binding.problem_sha256) { throw 'Original problem hash mismatch' }
$ledger = Get-Content -Raw -LiteralPath (Join-Path $packetRoot 'READ_LEDGER_001.json') | ConvertFrom-Json
$readback = foreach ($entry in $ledger.full_reads) {
    $currentHash = (Get-FileHash -LiteralPath $entry.path -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($currentHash -ne $entry.sha256) { throw "A read original changed: $($entry.path)" }
    [ordered]@{path=$entry.path;unchanged=$true}
}
$index = Get-Content -Raw -LiteralPath 'input/R007_EXACT_INPUTS.json' | ConvertFrom-Json
foreach ($entry in $index.files) {
    $source = Join-Path 'data/cb2d/CB2D-R001-20261016.refs' $entry.path
    if ((Get-Item -LiteralPath $source).Length -ne $entry.bytes) { throw "Input byte mismatch: $source" }
    if ((Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry.sha256) { throw "Input hash mismatch: $source" }
}
$utf8 = [Text.UTF8Encoding]::new($false)
[void](New-Item -ItemType Directory -Path $snapshotRoot)
$memoryCopies = foreach ($entry in (Get-ChildItem -LiteralPath $memorySource -File | Sort-Object Name)) {
    if ($entry.Extension -notin @('.json','.jsonl')) { continue }
    $destination = Join-Path $snapshotRoot $entry.Name
    Copy-Item -LiteralPath $entry.FullName -Destination $destination
    $sourceHash = (Get-FileHash -LiteralPath $entry.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    $copyHash = (Get-FileHash -LiteralPath $destination -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($sourceHash -ne $copyHash) { throw 'Memory snapshot differs from native memory' }
    [ordered]@{name=$entry.Name;bytes=$entry.Length;sha256=$copyHash;source='native append-only memory MCP files'}
}
$jsonFiles = @(Get-ChildItem -LiteralPath $packetRoot -File -Filter '*.json')
foreach ($entry in $jsonFiles) { $null = Get-Content -Raw -LiteralPath $entry.FullName | ConvertFrom-Json }
$qa = [ordered]@{
    completed_at_utc=[DateTime]::UtcNow.ToString('o');
    terminal_verdict='CHECKPOINT';ends_R008=$false;original_problem_sha256=$problemHash;
    required_artifacts=$required;required_artifacts_present=$true;
    indexed_R007_entries_unchanged=$index.files.Count;index_mismatches=0;
    read_originals_unchanged=$readback;json_files_parsed=$jsonFiles.Count;
    memory_snapshot=$memoryCopies;
    mathematical_check='Same-author exact integral and scalar-derivative calculations; no independent proof verification.';
    computational_mathematics_performed=$false;
    new_model_agent_verifier_goal_calls=0;
    scope='Filesystem/readback QA only. Snapshot captures native memory through the mathematical checkpoint; any later archive receipt is an append-only operational event.'
}
[IO.File]::WriteAllText($qaPath,($qa | ConvertTo-Json -Depth 12),$utf8)
$lines = foreach ($entry in (Get-ChildItem -LiteralPath $packetRoot -Recurse -File | Sort-Object FullName)) {
    if ($entry.FullName -eq $checksumPath) { continue }
    $relative = $entry.FullName.Substring($packetRoot.Length + 1).Replace('\','/')
    $hash = (Get-FileHash -LiteralPath $entry.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
    "$hash  $relative"
}
[IO.File]::WriteAllText($checksumPath,(($lines -join "`n") + "`n"),$utf8)
$verified = 0
foreach ($line in Get-Content -LiteralPath $checksumPath) {
    $expectedHash,$relative = $line -split '  ',2
    $full = Join-Path $packetRoot $relative
    if ((Get-FileHash -LiteralPath $full -Algorithm SHA256).Hash.ToLowerInvariant() -ne $expectedHash) {
        throw "Final checksum mismatch: $relative"
    }
    $verified++
}
[ordered]@{status='PASS';artifact_hashes_verified=$verified;indexed_R007_entries_unchanged=$index.files.Count;memory_snapshot_files=$memoryCopies.Count;completed_at_utc=$qa.completed_at_utc;verdict='CHECKPOINT';ends_R008=$false} | ConvertTo-Json -Depth 4
