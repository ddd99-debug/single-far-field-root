$ErrorActionPreference = 'Stop'
$taskRoot = [IO.Path]::GetFullPath((Get-Location).Path)
$taskOut = [IO.Path]::GetFullPath((Join-Path $taskRoot 'results/c018_topology/T015/authors/B'))
if (-not $taskOut.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar)) { throw 'Output outside workspace' }
$sourcePaths = @(
  'data/c018_topology/T015/refs/USER_TASK.md',
  'data/c018_topology/T015.md',
  'BOUNDARY_C110.json',
  'INPUT_MANIFEST_C110.json',
  'inputs/c110/C109/STATEMENT.md',
  'inputs/c110/C109/PROOF.md',
  'inputs/c110/C109/DEPENDENCIES.md',
  'inputs/c110/C109/ACTUAL_CORE_SOURCE_AND_STEP.md',
  'inputs/c110/C109/REVIEW_COVERAGE.md',
  'inputs/c110/C109/topology_T014/authors/H-full/ORDERED_MAP_AND_COMPLETE_CORE_002.md',
  'inputs/c110/C109/topology_T014/authors/H-full/NONLINEAR_SOURCE_LOAD_003.md',
  'inputs/c110/C109/topology_T014/authors/H-full/SOURCE_KERNEL_ATTACK_004.md',
  'inputs/c110/C109/topology_T014/authors/H-full/S0_FAR_LEVEL_BUDGET_005.md',
  'inputs/c110/C109/topology_T014/authors/H-full/INVERSE_TRANSFER_SOURCE_TEST_006.md',
  'inputs/c110/C109/topology_T014/authors/H-full/ACTUAL_NORMAL_SOURCE_UPPER_BOUNDS_007.md',
  'inputs/c110/C109/topology_T014/authors/H-full/READ_SCOPE_AND_PREDECESSORS.md',
  'inputs/c110/C109/topology_T014/packet02/priors/C037_A.md',
  'inputs/c108/C105/STATEMENT.md',
  'inputs/c108/C105/PROOF.md',
  'inputs/c108/C105/DEPENDENCY_SCOPE.md',
  'inputs/c108/C105/CORE_NORMALIZATION_AND_RANK.md',
  'inputs/c108/C105/ROOT_SEED_RATIONAL_PHASE_REDUCTION_003.md',
  'inputs/c108/C105/ROOT_ANALYTIC_BRANCH_SCOPE_TEST_004.md',
  'inputs/c108/C095/manuscript/appendices/infinite_inverse.tex',
  'inputs/c108/C095/manuscript/appendices/certificate.tex',
  'inputs/c109/C108/topology_T013/authors/H/ACTUAL_STATE_AND_OPERATOR_001.md',
  'inputs/c109/C108/topology_T013/authors/H/H_OPERATOR_DERIVATION.md',
  'inputs/c109/C108/topology_T013/authors/H/FLUID_COLLAR_GAIN_002.md',
  'inputs/c109/C108/topology_T013/authors/H/ACTUAL_MULTIPLIER_COUNTERTEST_003.md',
  'inputs/c109/C108/topology_T013/authors/H/SCOPE_AND_GAUGE_ADDENDUM_004.md',
  'inputs/c109/C108/topology_T013/authors/H/SEED_BOUND_REPAIR_005.md',
  'inputs/c109/C108/topology_T013/authors/H/SOURCE_CORE_FOLLOWTHROUGH_006.md',
  'inputs/c107/corpus_text/70394ae8c70ceb144ffa732ecb4b3a7616c71fbc.txt',
  'inputs/c107/corpus_text/a1a91c44f95874f759594d1412dabe875ee9cdff.txt',
  'inputs/c107/corpus_text/9b1fa2cc6a1db5c1900255d33cbdbb9ba297cc8a.txt',
  'inputs/c107/corpus_text/edeab0b345048d2121f72d57f61c235d389b51f7.txt',
  'results/c018_topology/T010/authors/B/COMPLETE_SEED_AND_DERIVATIVE.md',
  'results/c018_topology/T010/authors/B/SHARP_CHORD_COMPARISON_002.md',
  'results/c018_topology/T015/authors/A/FINAL_POINT_AND_SCOPE_004.md',
  'results/c018_topology/T015/authors/C/SEED_RANK_STRUCTURE_TEST_003.md',
  'results/c018_topology/T015/authors/C/SEED_QUADRATIC_PAIRING_TEST_004.md',
  'results/c018_topology/T015/lead/DOMAIN_AND_CORE_TEST_001.md',
  'results/c018_topology/T015/lead/SEED_PENCIL_SIGN_TEST_003.md',
  'results/c018_topology/T015/lead/SEED_SECOND_CORE_AND_TRANSVERSALITY_004.md',
  'results/c018_topology/T015/lead/FIXED_LENS_NORM_CHECK_005.md',
  '.agents/skills/obtain-immediate-conclusions/SKILL.md'
)
$bindings = foreach ($rel in $sourcePaths) {
  $abs = [IO.Path]::GetFullPath((Join-Path $taskRoot $rel))
  if (-not $abs.StartsWith($taskRoot + [IO.Path]::DirectorySeparatorChar)) { throw 'Read outside workspace' }
  $item = Get-Item -LiteralPath $abs
  $scope = 'FULL_READ; scope details in SOURCE_SCOPE and SOURCE_SCOPE_002'
  if ($rel -eq 'inputs/c108/C105/PROOF.md') { $scope = 'PARTIAL: main Parts I-X plus specified source/serialization ranges' }
  if ($rel -eq 'INPUT_MANIFEST_C110.json') { $scope = 'TARGETED_ENTRIES_ONLY' }
  [ordered]@{ path=$abs; bytes=$item.Length; sha256=(Get-FileHash -LiteralPath $abs -Algorithm SHA256).Hash.ToLowerInvariant(); read_scope=$scope; last_write_utc=$item.LastWriteTimeUtc.ToString('o') }
}
function Write-NewUtf8([string]$name,[string]$content) {
  $target=[IO.Path]::GetFullPath((Join-Path $taskOut $name))
  if (-not $target.StartsWith($taskOut + [IO.Path]::DirectorySeparatorChar)) { throw 'Write outside B' }
  $stream=[IO.File]::Open($target,[IO.FileMode]::CreateNew,[IO.FileAccess]::Write)
  try { $bytes=[Text.UTF8Encoding]::new($false).GetBytes($content); $stream.Write($bytes,0,$bytes.Length) } finally { $stream.Dispose() }
}
$json=[ordered]@{ scope='Byte binding, not mathematical acceptance'; utc=[DateTime]::UtcNow.ToString('o'); sources=$bindings } | ConvertTo-Json -Depth 8
Write-NewUtf8 'SOURCE_BINDING_007.json' ($json + "`n")
$jsonFiles=Get-ChildItem -LiteralPath $taskOut -File -Filter '*.json'
foreach ($f in $jsonFiles) { $null=Get-Content -LiteralPath $f.FullName -Raw | ConvertFrom-Json }
$receipt=[ordered]@{ utc=[DateTime]::UtcNow.ToString('o'); source_bindings=$bindings.Count; missing_sources=0; json_files_validated=$jsonFiles.Count; result='completed'; writes='New files in B only'; owned_pending_requests=0; owned_running_requests=0 } | ConvertTo-Json
Write-NewUtf8 'AUDIT_RETURN_007.json' ($receipt + "`n")
$hashLines=Get-ChildItem -LiteralPath $taskOut -File | Where-Object Name -ne 'CHECKSUMS.sha256' | Sort-Object Name | ForEach-Object { (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $_.Name }
Write-NewUtf8 'CHECKSUMS.sha256' (($hashLines -join "`n") + "`n")
$receipt
