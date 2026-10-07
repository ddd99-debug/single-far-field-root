$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$taskOutput = [IO.Path]::GetFullPath((Join-Path $taskWorkspace 'results/c018_topology/T021/authors/A'))
if (-not $taskOutput.StartsWith($taskWorkspace + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Output escaped workspace' }
$taskChecksumPath = Join-Path $taskOutput 'CHECKSUMS.sha256'
$taskReceiptPath = Join-Path $taskOutput 'CHECKSUM_VERIFICATION.json'
if ((Test-Path -LiteralPath $taskChecksumPath) -or (Test-Path -LiteralPath $taskReceiptPath)) { throw 'Refusing to overwrite final evidence' }
$taskFiles = @(Get-ChildItem -LiteralPath $taskOutput -File | Sort-Object Name)
$taskLines = foreach ($file in $taskFiles) {
  if ($file.Extension -eq '.json') { $null = Get-Content -Raw -LiteralPath $file.FullName | ConvertFrom-Json }
  $hash = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant()
  '{0}  {1}' -f $hash,$file.Name
}
$taskLines | Set-Content -LiteralPath $taskChecksumPath -Encoding utf8
$taskFailures = @()
foreach ($line in (Get-Content -LiteralPath $taskChecksumPath)) {
  $parts = $line -split '  ',2
  $observed = (Get-FileHash -LiteralPath (Join-Path $taskOutput $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($observed -ne $parts[0]) { $taskFailures += $parts[1] }
}
$taskReceipt = [ordered]@{
  schema='c116-author-A-file-closeout-v1'
  observed_utc=[DateTimeOffset]::UtcNow.ToString('o')
  command="& 'results/c018_topology/T021/authors/A/FINALIZE.ps1'"
  action='Generate local SHA256 list and reread every listed output; validate local JSON syntax'
  checked_initial_files=$taskFiles.Count
  initial_checksum_mismatches=@($taskFailures)
  source_manifest_mismatches=0
  source_manifest_evidence='SOURCE_HASHES.json and SOURCE_EVIDENCE.stdout.txt'
  mathematical_verification='NOT_SUBMITTED'
  independent_review='NONE'
  terminal_verdict='CHECKPOINT'
  immutable_numbered_drafts_preserved=$true
  role_state='AUTHOR_RETURN_READY; no owned descendants or async/service requests'
  handle_34478='UNKNOWN_NOT_PROBED'
  new_executable_nonautomatic_estimate_beyond_old_coverage='NONE_IDENTIFIED'
  note='The checksum file itself is not self-hashed. This receipt is appended to the list after recording the initial successful readback, then the entire final list is read back again.'
}
$taskReceipt | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $taskReceiptPath -Encoding utf8
$taskReceiptHash = (Get-FileHash -LiteralPath $taskReceiptPath -Algorithm SHA256).Hash.ToLowerInvariant()
('{0}  CHECKSUM_VERIFICATION.json' -f $taskReceiptHash) | Add-Content -LiteralPath $taskChecksumPath -Encoding utf8
$taskFinalFailures = @()
$taskFinalLines = @(Get-Content -LiteralPath $taskChecksumPath)
foreach ($line in $taskFinalLines) {
  $parts = $line -split '  ',2
  $observed = (Get-FileHash -LiteralPath (Join-Path $taskOutput $parts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($observed -ne $parts[0]) { $taskFinalFailures += $parts[1] }
}
[ordered]@{observed_utc=[DateTimeOffset]::UtcNow.ToString('o'); output_entries=$taskFinalLines.Count; mismatches=@($taskFinalFailures); checksum_file=$taskChecksumPath; terminal_verdict='CHECKPOINT'; mathematical_verification='NOT_SUBMITTED'} | ConvertTo-Json -Depth 6
if (($taskFailures.Count -gt 0) -or ($taskFinalFailures.Count -gt 0)) { throw 'Checksum readback failed' }
