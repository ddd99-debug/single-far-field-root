$ErrorActionPreference = 'Stop'
$taskWorkspace = (Get-Location).Path
$taskOutputDirectory = Join-Path $taskWorkspace 'results/c018_topology/T034/authors/A'
if ([IO.Path]::GetFullPath($PSScriptRoot) -ne [IO.Path]::GetFullPath($taskOutputDirectory)) { throw 'Unexpected output directory.' }
$taskSources = @(
  'data/c018_topology/T034.md',
  'data/c018_topology/T034.refs/USER_TASK.md',
  'data/c018_topology/T034.refs/INPUT_MANIFEST.json',
  'data/c018_topology/T034.refs/INPUT_READ_RECEIPT.json',
  'data/c018_topology/T034.refs/ROOT_MAIN_DISPATCH.md',
  'results/c018_topology/T034/ACTUAL_OBJECT_AND_SPACES.md',
  'results/c018_topology/T033/RESULT.md',
  'results/c018_topology/T033/REVIEW_COVERAGE.md',
  'results/c018_topology/T033/BRIDGE_MAP.md',
  'results/c018_topology/T033/ACTUAL_STATE_DELTA.md',
  'results/c018_topology/T033/final_candidate002/STATEMENT.md',
  'results/c018_topology/T033/final_candidate002/READ_ORDER_AND_SCOPE.md',
  'results/c018_topology/T033/final_candidate002/PROOF_S_SOURCE_CHAIN.md',
  'results/c018_topology/T025/review_packet005/STATEMENT_A.md',
  'results/c018_topology/T025/review_packet005/PROOF_A.md',
  'results/c018_topology/T025/review_packet005/ENDPOINT_DETAIL_A.md',
  'results/c018_topology/T025/review_packet005/DEPENDENCIES_AND_DELTA_A.md',
  'results/c018_topology/T034/lead/M001_COMPLETE_RADIAL_PHASE_SCREEN.md',
  'results/c018_topology/T034/lead/M002_FOCAL_TYPE_HYPOTHESIS_TO_TEST.md',
  'results/c018_topology/T034/lead/M003_ACTUAL_FOCAL_CHAIN_TO_ATTACK.md',
  'results/c018_topology/T034/lead/M004_TYPE_ONLY_REMAINING_BRANCH_COUNTERTEST.md',
  '.agents/skills/obtain-immediate-conclusions/SKILL.md',
  '.agents/skills/construct-counterexamples/SKILL.md',
  '.agents/skills/search-math-results/SKILL.md'
)
$taskBindings = foreach ($taskSource in $taskSources) {
  $taskSourcePath = Join-Path $taskWorkspace $taskSource
  [ordered]@{
    path = $taskSource
    bytes = (Get-Item -LiteralPath $taskSourcePath).Length
    sha256 = (Get-FileHash -LiteralPath $taskSourcePath -Algorithm SHA256).Hash.ToLowerInvariant()
  }
}
$taskBindingPath = Join-Path $taskOutputDirectory 'SOURCE_BINDING.json'
$taskChecksumPath = Join-Path $taskOutputDirectory 'CHECKSUMS.sha256'
if ((Test-Path -LiteralPath $taskBindingPath) -or (Test-Path -LiteralPath $taskChecksumPath)) { throw 'Closure records already exist; append a new version instead of overwriting.' }
[ordered]@{
  schema = 'author-source-bytes-at-closeout-v1'
  observed_utc = [DateTime]::UtcNow.ToString('o')
  note = 'Hashes establish these current bytes; they are not independent verification or a proof verdict.'
  sources = @($taskBindings)
} | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath $taskBindingPath -Encoding utf8
$taskOutputFiles = Get-ChildItem -LiteralPath $taskOutputDirectory -File | Where-Object Name -ne 'CHECKSUMS.sha256' | Sort-Object Name
$taskChecksumLines = foreach ($taskFile in $taskOutputFiles) {
  '{0}  {1}' -f (Get-FileHash -LiteralPath $taskFile.FullName -Algorithm SHA256).Hash.ToLowerInvariant(), $taskFile.Name
}
$taskChecksumLines | Set-Content -LiteralPath $taskChecksumPath -Encoding utf8
$taskVerifiedCount = 0
foreach ($taskLine in Get-Content -LiteralPath $taskChecksumPath) {
  $taskParts = $taskLine -split '  ', 2
  $taskActualHash = (Get-FileHash -LiteralPath (Join-Path $taskOutputDirectory $taskParts[1]) -Algorithm SHA256).Hash.ToLowerInvariant()
  if ($taskActualHash -ne $taskParts[0]) { throw ('Checksum mismatch: ' + $taskParts[1]) }
  $taskVerifiedCount++
}
[ordered]@{
  files_verified = $taskVerifiedCount
  source_bindings = $taskBindings.Count
  checksum_file_sha256 = (Get-FileHash -LiteralPath $taskChecksumPath -Algorithm SHA256).Hash.ToLowerInvariant()
  checked_utc = [DateTime]::UtcNow.ToString('o')
  descendants_created = 0
  owned_asynchronous_requests = 0
  global_queue = 'UNKNOWN_UNTOUCHED'
} | ConvertTo-Json
