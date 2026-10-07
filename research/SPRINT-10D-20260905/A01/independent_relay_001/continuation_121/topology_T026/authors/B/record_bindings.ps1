$ErrorActionPreference = 'Stop'
$workspaceB = (Get-Location).Path
$ownedB = Join-Path $workspaceB 'results/c018_topology/T026/authors/B'
$readListB = @(
  @{path='data/c018_topology/T026/refs/USER_TASK.md';coverage='FULL'},
  @{path='data/c018_topology/T026/refs/USER_AUTHORIZATION.md';coverage='FULL'},
  @{path='BOUNDARY_C121.json';coverage='FULL'},
  @{path='results/c018_topology/T026/ACTUAL_STATIC_OBJECT.md';coverage='FULL'},
  @{path='results/c018_topology/T026/prompt_lineage/spawn_B_args.json';coverage='FULL'},
  @{path='results/c018_topology/T026/prompt_lineage/spawn_B_return.json';coverage='FULL'},
  @{path='results/c018_topology/T026/authors/A/003_COMPLETE_SOURCE_GENERATOR.md';coverage='FULL'},
  @{path='results/c018_topology/T026/authors/C/002_FULL_MOMENTS_AND_SHELL_TRANSFER.md';coverage='FULL'},
  @{path='results/c018_topology/T026/authors/C/003_PRIOR_ALERT_AND_FAILED_SHORTCUTS.md';coverage='FULL'},
  @{path='results/c018_topology/T026/lead/003_COMPLETE_FACTOR_AND_SOURCE_TEST.md';coverage='FULL'},
  @{path='inputs/c107/corpus_text/6732cfb7aca00c08ed38d11fc765c205435104c2.txt';coverage='FULL'},
  @{path='inputs/c107/corpus_text/410a80c53423ad8ed4c5d318f5c8fcfefba83ac3.txt';coverage='FULL'},
  @{path='inputs/c107/corpus_text/0056ca470586723a45b06af3b1dc438a5540ef4b.txt';coverage='FULL'},
  @{path='inputs/c107/corpus_text/08f5236cda592564050872b2e1ff399688274b48.txt';coverage='FULL'},
  @{path='inputs/c107/corpus_text/1db06035cfac73fd8d8a2c58cea8314f50eb08e7.txt';coverage='FULL'},
  @{path='inputs/c107/corpus_text/214a7d4cce040f82555aab001a426f68bddd94d7.txt';coverage='PARTIAL: definitions and Lemmas 1-2 full, later certificate not reconstructed'},
  @{path='inputs/c107/corpus_text/59ef1c462fbfa3e01c2286c3c1066f0699fbc1b0.txt';coverage='FULL'},
  @{path='results/c018_topology/T025/review_packet005/PROOF_C.md';coverage='FULL selected proof; B/seed dependencies not reconstructed'},
  @{path='results/c018_topology/T025/review_packet005/PROOF_D.md';coverage='FULL selected proof; B/seed dependencies not reconstructed'},
  @{path='results/c018_topology/T025/ERRATA_AND_FINAL_QUALIFICATIONS.md';coverage='FULL'},
  @{path='inputs/c108/priors/C104/p002_PROOF.md';coverage='PARTIAL: sections 1-5 full'},
  @{path='inputs/c108/priors/C098/p002_PROOF.md';coverage='PARTIAL'}
)
$expectedB = @{}
$manifestB = Get-Content -Raw -LiteralPath (Join-Path $workspaceB 'INPUT_MANIFEST_C121.json') | ConvertFrom-Json
foreach ($entryB in $manifestB.entries) {
  if ($entryB.staged_path -and $entryB.sha256) { $expectedB[$entryB.staged_path.Replace('\','/')] = $entryB.sha256 }
}
$neededB = @{}
foreach ($itemB in $readListB) { $neededB[$itemB.path] = $true }
$indexReaderB = [System.IO.File]::OpenText((Join-Path $workspaceB 'inputs/c107/BLOB_INDEX.jsonl'))
try {
  while (($lineB = $indexReaderB.ReadLine()) -ne $null) {
    $entryB = $lineB | ConvertFrom-Json
    $pathB = $entryB.staged_path.Replace('\','/')
    if ($neededB.ContainsKey($pathB)) { $expectedB[$pathB] = $entryB.sha256 }
  }
} finally { $indexReaderB.Dispose() }
$bindingRowsB = foreach ($itemB in $readListB) {
  $absoluteB = (Resolve-Path -LiteralPath (Join-Path $workspaceB $itemB.path)).Path
  if (-not $absoluteB.StartsWith($workspaceB + [System.IO.Path]::DirectorySeparatorChar, [System.StringComparison]::OrdinalIgnoreCase)) { throw 'Read binding outside workspace' }
  $hashB = (Get-FileHash -LiteralPath $absoluteB -Algorithm SHA256).Hash.ToLowerInvariant()
  $expectedHashB = $expectedB[$itemB.path]
  [ordered]@{path=$itemB.path;bytes=(Get-Item -LiteralPath $absoluteB).Length;sha256=$hashB;read_coverage=$itemB.coverage;expected_sha256=$expectedHashB;binding_status=$(if($expectedHashB){if($hashB -eq $expectedHashB.ToLowerInvariant()){'MATCH'}else{'MISMATCH'}}else{'CURRENT_LOCAL_SNAPSHOT'})}
}
$mismatchesB = @($bindingRowsB | Where-Object binding_status -eq 'MISMATCH')
$recordB = [ordered]@{schema='c121-author-b-read-bindings-v1';utc=[DateTime]::UtcNow.ToString('o');purpose='Metadata byte binding only; no mathematical computation or novelty verdict';records=$bindingRowsB;mismatches=$mismatchesB.Count}
$bindingPathB = Join-Path $ownedB '010_READ_BINDINGS.json'
if (Test-Path -LiteralPath $bindingPathB) { throw 'Append-only output already exists' }
$recordB | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $bindingPathB -Encoding utf8
$checksumPathB = Join-Path $ownedB 'CHECKSUMS.sha256'
if (Test-Path -LiteralPath $checksumPathB) { throw 'Checksum snapshot already exists' }
$checksumRowsB = Get-ChildItem -LiteralPath $ownedB -File | Sort-Object Name | ForEach-Object {
  '{0}  {1}' -f (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant(),$_.Name
}
$checksumRowsB | Set-Content -LiteralPath $checksumPathB -Encoding utf8
[ordered]@{read_bindings=$bindingRowsB.Count;mismatches=$mismatchesB.Count;checksummed_files=$checksumRowsB.Count;B004_sha256=(Get-FileHash -LiteralPath (Join-Path $ownedB '004_ALGEBRAIC_PHASE_OBSTRUCTION_DRAFT.md') -Algorithm SHA256).Hash.ToLowerInvariant();author_result='CHECKPOINT';service='NOT_SUBMITTED'} | ConvertTo-Json
if ($mismatchesB.Count -ne 0) { throw 'Input binding mismatch' }
