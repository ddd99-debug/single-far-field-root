param([string]$RunId = '001')
$ErrorActionPreference = 'Stop'
$workspaceRoot = [IO.Path]::GetFullPath((Get-Location).Path)
$rootPrefix = $workspaceRoot.TrimEnd('\') + '\'
$authorDir = [IO.Path]::GetFullPath($PSScriptRoot)
$expectedDir = [IO.Path]::GetFullPath((Join-Path $workspaceRoot 'results/c018_topology/T009/authors/C'))
if ($authorDir -ne $expectedDir) { throw 'Run inside the authorized generation workspace.' }
if ($RunId -notmatch '^\d{3}$') { throw 'RunId must have three digits.' }
$utf8 = New-Object System.Text.UTF8Encoding($false)
$stdoutPath = Join-Path $authorDir ('FINALIZE_EVIDENCE_' + $RunId + '.stdout.txt')
$stderrPath = Join-Path $authorDir ('FINALIZE_EVIDENCE_' + $RunId + '.stderr.txt')
if ((Test-Path -LiteralPath $stdoutPath) -or (Test-Path -LiteralPath $stderrPath)) { throw 'Preserve prior logs: select a fresh RunId.' }
$log = New-Object 'System.Collections.Generic.List[string]'
function Resolve-WorkspaceFile([string]$relative) {
    $candidate = [IO.Path]::GetFullPath((Join-Path $workspaceRoot $relative))
    if (-not $candidate.StartsWith($rootPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw "Outside workspace: $relative" }
    $resolved = (Resolve-Path -LiteralPath $candidate).Path
    if (-not $resolved.StartsWith($rootPrefix, [StringComparison]::OrdinalIgnoreCase)) { throw "Resolved outside workspace: $relative" }
    return $resolved
}
try {
    $stamp = [DateTime]::UtcNow.ToString('o')
    $log.Add("UTC $stamp; metadata-only audit, no mathematical executable.")
    $expectedHashes = @{}
    foreach ($manifestName in @('INPUT_MANIFEST_C104.json','INPUT_INCREMENT_C104_001.json','INPUT_INCREMENT_C104_002.json')) {
        $manifest = Get-Content -LiteralPath (Resolve-WorkspaceFile $manifestName) -Raw | ConvertFrom-Json
        foreach ($entry in $manifest.entries) {
            $expectedHashes[$entry.staged_path] = @{ hash=$entry.sha256; manifest=$manifestName; source_commit=$entry.source_commit }
        }
    }
    $inventory = Get-Content -LiteralPath (Join-Path $authorDir 'READ_INVENTORY.json') -Raw | ConvertFrom-Json
    $readLines = New-Object 'System.Collections.Generic.List[string]'
    $frozenMatches = 0
    foreach ($entry in $inventory.entries) {
        $resolved = Resolve-WorkspaceFile $entry.path
        $actual = (Get-FileHash -LiteralPath $resolved -Algorithm SHA256).Hash.ToLowerInvariant()
        $expected = $expectedHashes[$entry.path]
        $match = $null
        if ($null -ne $expected) {
            $match = ($actual -eq $expected.hash)
            if (-not $match) { throw "Frozen source hash mismatch: $($entry.path)" }
            $frozenMatches++
        }
        $record = [ordered]@{ path=$entry.path; read_status=$entry.read_status; use=$entry.use; sha256_at_finalization=$actual; bytes=(Get-Item -LiteralPath $resolved).Length; hash_observed_utc=$stamp; hash_is_original_read_time=$false; frozen_manifest=$(if ($expected) {$expected.manifest} else {$null}); expected_frozen_sha256=$(if ($expected) {$expected.hash} else {$null}); frozen_match=$match }
        $readLines.Add(($record | ConvertTo-Json -Compress))
    }
    [IO.File]::WriteAllLines((Join-Path $authorDir 'READ_LOG.jsonl'), $readLines, $utf8)
    $log.Add("Read inventory $($readLines.Count) entries; $frozenMatches frozen manifest hashes matched; partial reads remain partial.")
    $ownRecords = New-Object 'System.Collections.Generic.List[object]'
    $appendCount = 0
    $branchCount = 0
    foreach ($channel in @('immediate_conclusions','toy_examples','counterexamples','big_decisions','subgoals','proof_steps','failed_paths','verification_reports','branch_states','events')) {
        $channelPath = Resolve-WorkspaceFile ('memory/c018_topology/T009/' + $channel + '.jsonl')
        foreach ($line in (Get-Content -LiteralPath $channelPath)) {
            if ($line -notmatch 'C104_AUTHOR_C_physical_constraint') { continue }
            $parsed = $line | ConvertFrom-Json
            if ($parsed.record.branch_id -ne 'C104_AUTHOR_C_physical_constraint') { continue }
            $ownRecords.Add($parsed)
            if ($channel -eq 'branch_states') { $branchCount++ } else { $appendCount++ }
        }
    }
    [IO.File]::WriteAllText((Join-Path $authorDir 'NATIVE_ROLE_RECORDS.json'), (ConvertTo-Json -InputObject @($ownRecords.ToArray()) -Depth 40), $utf8)
    $requests = Get-Content -LiteralPath (Join-Path $authorDir 'REQUEST_RECORD.json') -Raw | ConvertFrom-Json
    if (($appendCount -ne $requests.native_memory_append) -or ($branchCount -ne $requests.native_branch_update)) { throw "Native count mismatch: append=$appendCount branch=$branchCount" }
    $log.Add("Own native persisted entries: append=$appendCount branch_update=$branchCount; counts agree with request record. Search=1 is a reported tool count, not inferred from append side effects.")
    $required = @('RESULT.md','STATEMENT.md','PROOF.md','GEOMETRY_AND_TOPOLOGY.md','ORIGINAL_PLANE_MATCHING.md','ATTEMPTS_AND_FAILURES.md','DEPENDENCY_SCOPE.md','RESUME.md','PAUSE.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_REGISTRY.json','REQUEST_RECORD.json','ERROR_RECORD.json','EXECUTION_AND_EXPOSURE.md','NATIVE_FINAL_RECEIPTS.json','EARLY_COUPLED_DATA_001.md','ACTUAL_TARGET_RADIATION_TEST_002.md','CENTERED_SPECTRAL_DISTANCE_COUNTERTEST_003.md')
    foreach ($name in $required) { if (-not (Test-Path -LiteralPath (Join-Path $authorDir $name) -PathType Leaf)) { throw "Missing output $name" } }
    $jsonFiles = @(Get-ChildItem -LiteralPath $authorDir -Recurse -File -Filter '*.json')
    foreach ($file in $jsonFiles) { $null = Get-Content -LiteralPath $file.FullName -Raw | ConvertFrom-Json }
    foreach ($line in (Get-Content -LiteralPath (Join-Path $authorDir 'READ_LOG.jsonl'))) { $null = $line | ConvertFrom-Json }
    $receipts = Get-Content -LiteralPath (Join-Path $authorDir 'NATIVE_FINAL_RECEIPTS.json') -Raw | ConvertFrom-Json
    if ($receipts.receipts.Count -ne 5) { throw 'Expected five final native receipts.' }
    foreach ($receipt in $receipts.receipts) { if ($receipt.result.isError -or ($receipt.result.structuredContent.status -ne 'ok')) { throw 'Native request failed.' } }
    $beforePath = Join-Path $authorDir 'revisions/CENTERED_SPECTRAL_DISTANCE_COUNTERTEST_003_before_typo_fix.md'
    $beforeHash = (Get-FileHash -LiteralPath $beforePath -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($beforeHash -ne 'c8ab8b3c281426051e4d29caed2c7dc1379c11e38314b63f21de9ca10b380b4b') { throw 'Preserved version hash mismatch.' }
    $latest = Get-Content -LiteralPath (Join-Path $authorDir 'CENTERED_SPECTRAL_DISTANCE_COUNTERTEST_003.md') -Raw
    if ($latest.Contains('estimate,+or')) { throw 'Typographical artifact remains.' }
    $log.Add("Required outputs present; $($jsonFiles.Count) JSON files and read JSONL parsed; all five final native responses successful; pre-fix version hash matched.")
    $log.Add('Terminal verdict CHECKPOINT; candidate NOT_SUBMITTED; no new target state; no mathematical validation claimed by this metadata audit.')
    [IO.File]::WriteAllLines($stdoutPath, $log, $utf8)
    [IO.File]::WriteAllText($stderrPath, '', $utf8)
    $checksumPath = Join-Path $authorDir 'CHECKSUMS.sha256'
    $files = @(Get-ChildItem -LiteralPath $authorDir -Recurse -File | Where-Object { $_.FullName -ne $checksumPath } | Sort-Object FullName)
    $hashLines = foreach ($file in $files) {
        $relative = $file.FullName.Substring($authorDir.Length + 1).Replace('\','/')
        (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $relative
    }
    [IO.File]::WriteAllLines($checksumPath, [string[]]$hashLines, $utf8)
    foreach ($line in (Get-Content -LiteralPath $checksumPath)) {
        $expected = $line.Substring(0,64)
        $relative = $line.Substring(66)
        $actual = (Get-FileHash -LiteralPath (Join-Path $authorDir $relative) -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($actual -ne $expected) { throw "Output checksum readback failed: $relative" }
    }
    $log | Write-Output
    Write-Output "SHA256 readback passed for $($files.Count) author files; CHECKSUMS excludes itself."
} catch {
    $log.Add('ERROR: ' + $_.Exception.Message)
    [IO.File]::WriteAllLines($stdoutPath, $log, $utf8)
    [IO.File]::WriteAllText($stderrPath, ($_ | Out-String), $utf8)
    throw
}
