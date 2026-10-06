$ErrorActionPreference = 'Stop'
$taskRoot = (Get-Location).Path
$ownedRoot = Join-Path $taskRoot 'results/c018_topology/T022/authors/B'
$packetRoot = Join-Path $taskRoot 'inputs/c117/C116/topology_T021/review_packet001'
$packetBinding = Get-Content -Raw (Join-Path $packetRoot 'INPUT_SOURCE_BINDINGS.json') | ConvertFrom-Json
$taskManifest = Get-Content -Raw (Join-Path $taskRoot 'INPUT_MANIFEST_C117.json') | ConvertFrom-Json
$paths = @(
 'data/c018_topology/T022.md',
 'data/c018_topology/T022/refs/USER_TASK.md',
 'data/c018_topology/T022/refs/USER_AUTHORIZATION.md',
 'BOUNDARY_C117.json','CURRENT_GOAL_OBJECTIVE_C117.md','INPUT_MANIFEST_C117.json',
 'results/c018_topology/T022/ACTUAL_FAMILY_AND_SOURCE.md',
 'inputs/c117/C116/RESULT.md','inputs/c117/C116/RESUME.md',
 'inputs/c117/C116/topology_T021/ERRATA_AND_SCOPE_QUALIFICATION.md',
 'inputs/c117/C116/topology_T021/ACTUAL_AUGMENTED_SEED_FAMILY.md',
 'inputs/c117/C116/topology_T021/AUGMENTED_RESPONSE_AND_CONTROL_DRIFT.md',
 'inputs/c117/C116/topology_T021/reviews/R1/FIRST_REPORT.md',
 'inputs/c117/C116/topology_T021/reviews/R1/READ_SCOPE.md',
 'inputs/c117/C116/topology_T021/reviews/R1/INPUT_HASH_VALIDATION.json',
 'inputs/c117/C116/topology_T021/reviews/R2/FIRST_REPORT.md',
 'inputs/c117/C116/topology_T021/reviews/R2/READ_SCOPE.md',
 'inputs/c117/C116/topology_T021/reviews/R2/INPUT_VALIDATION.json',
 'inputs/c117/C116/topology_T021/review_packet001/INPUT_SOURCE_BINDINGS.json',
 'inputs/c108/C107/CORPUS_INDEX_USAGE.md',
 'inputs/c108/C107/REUSE_AND_CORRECTIONS.md',
 '.agents/skills/obtain-immediate-conclusions/SKILL.md',
 '.agents/skills/direct-proving/SKILL.md',
 '.agents/skills/construct-counterexamples/SKILL.md'
)
foreach ($entry in $packetBinding.entries) {
 $paths += 'inputs/c117/C116/topology_T021/review_packet001/' + $entry.packet_file
}
$records = foreach ($rel in $paths) {
 $path = [IO.Path]::GetFullPath((Join-Path $taskRoot $rel))
 if (-not $path.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'outside workspace' }
 $item = Get-Item -LiteralPath $path
 $sha = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
 $expected = @($taskManifest.entries | Where-Object { $_.staged_path.Replace('\','/') -eq $rel })
 $sourceRecord = @($packetBinding.entries | Where-Object { $rel -eq ('inputs/c117/C116/topology_T021/review_packet001/' + $_.packet_file) })
 $match = $null
 if ($expected.Count -gt 0) { $match = ($sha -eq $expected[0].sha256 -and $item.Length -eq $expected[0].bytes) }
 if ($sourceRecord.Count -gt 0) { $match = ($sha -eq $sourceRecord[0].sha256 -and $item.Length -eq $sourceRecord[0].bytes) }
 [ordered]@{path=$rel; bytes=$item.Length; sha256=$sha; matched_expected=$match; semantic_scope='See READ_SCOPE_001.md; hash access is not semantic reading'}
}
$result = [ordered]@{
 utc=[DateTime]::UtcNow.ToString('o'); role='B'; problem_id='c018_topology/T022';
 operation='selected-source hash/length binding only; no mathematical computation';
 checks=@($records); any_mismatch=(@($records | Where-Object { $_.matched_expected -eq $false }).Count -gt 0)
}
$outputPath = Join-Path $ownedRoot 'SOURCE_BINDINGS_001.json'
$logPath = Join-Path $ownedRoot 'BINDING_LOG_001.txt'
if ((Test-Path -LiteralPath $outputPath) -or (Test-Path -LiteralPath $logPath)) { throw 'append-only target already exists' }
$utf8 = [Text.UTF8Encoding]::new($false)
[IO.File]::WriteAllText($outputPath, ($result | ConvertTo-Json -Depth 7) + "`n", $utf8)
$log = "UTC=$($result.utc)`nSelected files=$($records.Count)`nAny mismatch=$($result.any_mismatch)`nNo numerical or proof-service computation.`n"
[IO.File]::WriteAllText($logPath, $log, $utf8)
Write-Output $log
if ($result.any_mismatch) { exit 2 }
