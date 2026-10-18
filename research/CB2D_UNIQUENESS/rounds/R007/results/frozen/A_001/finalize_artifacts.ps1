$ErrorActionPreference = 'Stop'
$outputRoot = (Resolve-Path $PSScriptRoot).Path
$workspaceRoot = (Resolve-Path (Join-Path $outputRoot '../..')).Path
$required = @('A001_FULL_SOURCES_AND_CONTINUATION.md','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','READ_LEDGER.json')
foreach ($name in $required) {
    if (-not (Test-Path -LiteralPath (Join-Path $outputRoot $name) -PathType Leaf)) { throw "Missing artifact: $name" }
}
$state = Get-Content -Raw -LiteralPath (Join-Path $outputRoot 'STATE_DELTA.json') | ConvertFrom-Json
$ledger = Get-Content -Raw -LiteralPath (Join-Path $outputRoot 'READ_LEDGER.json') | ConvertFrom-Json
if ($state.terminal_verdict -ne 'CHECKPOINT') { throw 'Unexpected terminal verdict' }
if ($state.problem_id -ne 'cb2d/CB2D-R001-20261016') { throw 'Problem ID mismatch' }
$unchanged = 0
foreach ($entry in $ledger.entries) {
    $target = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $entry.path))
    if (-not $target.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Read path outside workspace' }
    $digest = (Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($digest -ne $entry.sha256) { throw "Read source changed: $($entry.path)" }
    $unchanged++
}
$qa = [ordered]@{
    utc = [datetime]::UtcNow.ToString('o')
    role = 'R007_A'
    required_artifacts_present = $true
    json_parsing = 'PASS'
    unchanged_read_sources = $unchanged
    catalog_bound_originals = @($ledger.entries | Where-Object {$_.catalog_match -eq $true}).Count
    mathematical_check = 'AUTHOR_DERIVATION_ONLY; no computational theorem or independent verification'
    original_problem_status = 'OPEN'
    whole_problem_verifier_called = $false
}
$qa | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $outputRoot 'HASH_QA.json') -Encoding utf8
$files = Get-ChildItem -LiteralPath $outputRoot -File -Recurse | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object FullName
$lines = foreach ($file in $files) {
    $absolute = $file.FullName
    if (-not $absolute.StartsWith($outputRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Artifact outside output directory' }
    $relative = $absolute.Substring($outputRoot.Length + 1).Replace('\','/')
    $digest = (Get-FileHash -LiteralPath $absolute -Algorithm SHA256).Hash.ToLowerInvariant()
    "$digest  $relative"
}
$lines | Set-Content -LiteralPath (Join-Path $outputRoot 'CHECKSUMS.sha256') -Encoding ascii
$qa | ConvertTo-Json -Depth 5
