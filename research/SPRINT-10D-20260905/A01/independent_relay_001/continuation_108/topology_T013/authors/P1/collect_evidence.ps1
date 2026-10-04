$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$taskOutput = $PSScriptRoot
$expectedOutput = Join-Path $taskWorkspace 'results/c018_topology/T013/authors/P1'
if ([IO.Path]::GetFullPath($taskOutput) -ne [IO.Path]::GetFullPath($expectedOutput)) { throw 'Run only from the current authorized generation workspace.' }
$manifest = Get-Content -LiteralPath (Join-Path $taskWorkspace 'INPUT_MANIFEST_C108.json') -Raw | ConvertFrom-Json
$selected = @($manifest.entries | Where-Object {
  $_.staged_path -match 'C095/manuscript/(sections/(central|physical_realization|parameter_order)|appendices/(infinite_inverse|analytic_foundations))' -or
  $_.staged_path -match 'C033/EXPOSED_COMPONENT_COMPLETE' -or
  $_.staged_path -match 'priors/C068/p00[23]_' -or
  $_.staged_path -match 'priors/C069/p00[23]_' -or
  $_.staged_path -match 'priors/C072/p00[34]_' -or
  $_.staged_path -match 'priors/C073/p002_' -or
  $_.staged_path -match 'priors/C096/p00[14]_' -or
  $_.staged_path -match 'priors/C106/p00[25]_'
})
$blobIds = @('ee387c97ce5e4b202142b8331765d58909c66359','1b5fd7038d2a7173073c1f4664c1ed659d3cb2f4','ff65ca8edae9a25441544307e80f6258cd8582d1','9170737120de4d28dfc749b64f8669af9f4f362a','434a12fee051b964a438f1abf4d86901011406df')
$rgArguments = @('-n','-F')
foreach ($blobId in $blobIds) { $rgArguments += @('-e',$blobId) }
$rgArguments += 'inputs/c107/BLOB_INDEX.jsonl'
$indexOutput = @(& rg @rgArguments)
if ($LASTEXITCODE -ne 0) { throw 'Targeted frozen BLOB_INDEX lookup failed.' }
$indexOutput | Set-Content -LiteralPath (Join-Path $taskOutput 'INDEX_LOOKUP.txt') -Encoding utf8
$indexEntries = @($indexOutput | ForEach-Object { ($_ -replace '^\d+:','') | ConvertFrom-Json })
$bindings = @()
foreach ($entry in @($selected) + @($indexEntries)) {
  $sourceFile = Join-Path $taskWorkspace $entry.staged_path
  $actualHash = (Get-FileHash -LiteralPath $sourceFile -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($actualHash -ne $entry.sha256) { throw ('Source hash mismatch: ' + $entry.staged_path) }
  $bindings += [ordered]@{ binding=$entry; actual_sha256=$actualHash; matches_expected=$true; read_coverage='See SOURCE_READ_COVERAGE.md; binding does not imply full read.' }
}
foreach ($controlPath in @('data/c018_topology/T013.md','data/c018_topology/T013.refs/USER_TASK.md','BOUNDARY_C108.json','INPUT_MANIFEST_C108.json')) {
  $bindings += [ordered]@{ control_path=$controlPath; actual_sha256=(Get-FileHash -LiteralPath (Join-Path $taskWorkspace $controlPath) -Algorithm SHA256).Hash.ToLowerInvariant(); expected_hash='not separately asserted' }
}
$bindings | ConvertTo-Json -Depth 30 | Set-Content -LiteralPath (Join-Path $taskOutput 'SOURCE_BINDINGS.json') -Encoding utf8
$memoryRecords = @()
foreach ($channel in @('events','immediate_conclusions','toy_examples','counterexamples','big_decisions','subgoals','proof_steps','failed_paths','branch_states')) {
  $memoryPath = Join-Path $taskWorkspace ('memory/c018_topology/T013/' + $channel + '.jsonl')
  if (Test-Path -LiteralPath $memoryPath) {
    foreach ($line in Get-Content -LiteralPath $memoryPath) {
      if (-not [string]::IsNullOrWhiteSpace($line)) {
        $record = $line | ConvertFrom-Json
        if ($record.record.role -eq 'P1' -or $record.record.state.role -eq 'P1') { $memoryRecords += $record }
      }
    }
  }
}
$memoryRecords | ConvertTo-Json -Depth 40 | Set-Content -LiteralPath (Join-Path $taskOutput 'MEMORY_P1_SNAPSHOT.json') -Encoding utf8
$receipt = [ordered]@{ observed_utc=[DateTime]::UtcNow.ToString('o'); selected_manifest_entries=$selected.Count; targeted_blob_entries=$indexEntries.Count; source_hash_mismatches=0; own_memory_records=$memoryRecords.Count; mathematical_computation='NONE'; pending_owned_requests=@() }
$receipt | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $taskOutput 'EVIDENCE_RECEIPT.json') -Encoding utf8
$checksumLines = Get-ChildItem -LiteralPath $taskOutput -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name | ForEach-Object { (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $_.Name }
$checksumLines | Set-Content -LiteralPath (Join-Path $taskOutput 'CHECKSUMS.sha256') -Encoding utf8
$receipt | ConvertTo-Json -Depth 5
