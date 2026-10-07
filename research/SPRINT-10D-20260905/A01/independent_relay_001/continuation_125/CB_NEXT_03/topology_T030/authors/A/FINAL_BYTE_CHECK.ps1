$ErrorActionPreference = 'Stop'
$authorRoot = [IO.Path]::GetFullPath($PSScriptRoot)
$expectedRoot = [IO.Path]::GetFullPath((Join-Path (Get-Location).Path 'results/c018_topology/T030/authors/A'))
if ($authorRoot -ne $expectedRoot) { throw 'Run from the authorized generation workspace.' }
$checksumPath = Join-Path $authorRoot 'CHECKSUMS.sha256'
$receiptPath = Join-Path $authorRoot 'LOCAL_ONLY/FINAL_BYTE_CHECK.json'
if ((Test-Path -LiteralPath $checksumPath) -or (Test-Path -LiteralPath $receiptPath)) { throw 'Append-only closeout files already exist.' }
$jsonFiles = Get-ChildItem -LiteralPath $authorRoot -File -Recurse | Where-Object { $_.Extension -eq '.json' }
foreach ($file in $jsonFiles) { $null = Get-Content -Raw -LiteralPath $file.FullName | ConvertFrom-Json }
$sourcePath = Join-Path (Get-Location).Path 'inputs/continuation_076/phase070/dependencies/C033.md'
$copyPath = Join-Path $authorRoot 'dependencies/C033_COMPLETE_SOURCE.md'
$sourceHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $sourcePath).Hash.ToLowerInvariant()
$copyHash = (Get-FileHash -Algorithm SHA256 -LiteralPath $copyPath).Hash.ToLowerInvariant()
if ($sourceHash -ne $copyHash -or $copyHash -ne 'afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c') { throw 'C033 byte binding failed.' }
$required = @('RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','STATEMENT.md','PROOF.md','READ_SCOPE_002.json','REQUEST_RECORD.md','EXPOSURE_RECORD.md','TASK_TO_RESULT.md','ROLE_REGISTRY.json','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md')
foreach ($relative in $required) { if (-not (Test-Path -LiteralPath (Join-Path $authorRoot $relative) -PathType Leaf)) { throw ('Missing handoff file: ' + $relative) } }
$receipt = [ordered]@{ check_time_utc=[DateTime]::UtcNow.ToString('o'); status='FILE_INTEGRITY_CHECK_ONLY'; json_files_parsed=$jsonFiles.Count; required_handoff_files_present=$required.Count; C033_copy_matches=$true; C033_sha256=$copyHash; mathematical_review='NOT_SUBMITTED'; verifier_called=$false; formalization='NOT_FORMALIZED'; math_numerical_computation=$false }
$utf8 = [Text.UTF8Encoding]::new($false)
$receiptBytes = $utf8.GetBytes(($receipt | ConvertTo-Json -Depth 4) + [Environment]::NewLine)
$stream = [IO.File]::Open($receiptPath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
try { $stream.Write($receiptBytes,0,$receiptBytes.Length) } finally { $stream.Dispose() }
$files = Get-ChildItem -LiteralPath $authorRoot -File -Recurse | Where-Object { $_.FullName -ne $checksumPath } | Sort-Object FullName
$lines = foreach ($file in $files) {
    if (-not $file.FullName.StartsWith($authorRoot + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Checksum target escaped author directory.' }
    $relative = $file.FullName.Substring($authorRoot.Length + 1).Replace('\','/')
    $hash = (Get-FileHash -Algorithm SHA256 -LiteralPath $file.FullName).Hash.ToLowerInvariant()
    $hash + '  ' + $relative
}
$checksumBytes = $utf8.GetBytes(($lines -join "`n") + "`n")
$stream = [IO.File]::Open($checksumPath,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
try { $stream.Write($checksumBytes,0,$checksumBytes.Length) } finally { $stream.Dispose() }
foreach ($line in (Get-Content -LiteralPath $checksumPath)) {
    $hash = $line.Substring(0,64)
    $relative = $line.Substring(66)
    $actualHash = (Get-FileHash -Algorithm SHA256 -LiteralPath (Join-Path $authorRoot $relative)).Hash.ToLowerInvariant()
    if ($hash -ne $actualHash) { throw ('Checksum readback failed: ' + $relative) }
}
[ordered]@{ result='All author file hashes read back successfully'; bound_files=$files.Count; checksum_file_sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $checksumPath).Hash.ToLowerInvariant(); source_copy_sha256=$copyHash; mathematical_acceptance='NONE'; pending_owned_shell_session=$false } | ConvertTo-Json
