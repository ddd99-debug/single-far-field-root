$ErrorActionPreference = 'Stop'
$authorOutput = (Resolve-Path -LiteralPath 'results/c018_topology/T008/authors/B').Path
$workspaceRoot = (Get-Location).Path
$required = @('RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','CORE_RANK_AND_CROSSING.md','ACTUAL_POSITIVE_PHASE_TEST.md','PHASE_CONSTANT_ROW_ADDENDUM.md','ROLE_REGISTRY.json','FINAL_REQUEST_STATE.json','READ_LOG.jsonl','COMMANDS_AND_RETURNS.md','FINAL_NATIVE_MEMORY_RETURNS_LOCAL_ONLY.json')
foreach ($name in $required) {
    if (-not (Test-Path -LiteralPath (Join-Path $authorOutput $name) -PathType Leaf)) { throw "Missing required author artifact: $name" }
}
$jsonFiles = @(Get-ChildItem -LiteralPath $authorOutput -Filter '*.json' -File)
foreach ($file in $jsonFiles) { $null = Get-Content -Raw -LiteralPath $file.FullName | ConvertFrom-Json }
$readRecords = @(Get-Content -LiteralPath (Join-Path $authorOutput 'READ_LOG.jsonl') | ForEach-Object { $_ | ConvertFrom-Json })
$sourceMismatches = @()
foreach ($record in $readRecords) {
    $sourcePath = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $record.path))
    if (-not $sourcePath.StartsWith($workspaceRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Read record escapes workspace' }
    $currentHash = (Get-FileHash -LiteralPath $sourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($currentHash -ne $record.sha256) { $sourceMismatches += $record.path }
}
if ($sourceMismatches.Count -gt 0) { throw ('Source changed since recorded read: ' + ($sourceMismatches -join ', ')) }
$report = [ordered]@{
    scope = 'Artifact integrity and syntax only; no mathematical verification or new numerical computation'
    required_artifacts_present = $true
    json_files_parsed = $jsonFiles.Count
    full_source_read_records = $readRecords.Count
    manifest_matches = @($readRecords | Where-Object { $_.manifest_match -eq $true }).Count
    source_hash_mismatches = $sourceMismatches
    result_sha256 = (Get-FileHash -LiteralPath (Join-Path $authorOutput 'RESULT.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    original_phase_test_sha256 = (Get-FileHash -LiteralPath (Join-Path $authorOutput 'ACTUAL_POSITIVE_PHASE_TEST.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    phase_addendum_sha256 = (Get-FileHash -LiteralPath (Join-Path $authorOutput 'PHASE_CONSTANT_ROW_ADDENDUM.md') -Algorithm SHA256).Hash.ToLowerInvariant()
    owned_pending_requests = 0
}
$reportJson = $report | ConvertTo-Json -Depth 8
Set-Content -LiteralPath (Join-Path $authorOutput 'FINAL_ARTIFACT_CHECK.json') -Value $reportJson -Encoding utf8
$artifactFiles = @(Get-ChildItem -LiteralPath $authorOutput -File -Recurse | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object FullName)
$checksumLines = @($artifactFiles | ForEach-Object {
    $relative = $_.FullName.Substring($authorOutput.Length + 1).Replace('\','/')
    ((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $relative)
})
Set-Content -LiteralPath (Join-Path $authorOutput 'CHECKSUMS.sha256') -Value $checksumLines -Encoding utf8
$reportJson
"Checksum entries: $($checksumLines.Count)"

