$ErrorActionPreference = 'Stop'
$c121Root = (Get-Location).Path
$c121Out = Join-Path $c121Root 'results/c018_topology/T026/authors/C'
$c121Resolved = (Resolve-Path -LiteralPath $c121Out).Path
if (-not $c121Resolved.StartsWith($c121Root + [IO.Path]::DirectorySeparatorChar, [StringComparison]::OrdinalIgnoreCase)) { throw 'Owned output escapes workspace' }
$c121Paths = @(
 'data/c018_topology/T026/refs/USER_TASK.md',
 'data/c018_topology/T026/refs/USER_AUTHORIZATION.md',
 'BOUNDARY_C121.json',
 'results/c018_topology/T026/ACTUAL_STATIC_OBJECT.md',
 'inputs/c107/corpus_text/6732cfb7aca00c08ed38d11fc765c205435104c2.txt',
 'inputs/c107/corpus_text/410a80c53423ad8ed4c5d318f5c8fcfefba83ac3.txt',
 'inputs/c107/corpus_text/0056ca470586723a45b06af3b1dc438a5540ef4b.txt',
 'inputs/c107/corpus_text/0df0496e3dd6db81508cb7034dfcbf2e49403fe0.txt',
 'inputs/c107/corpus_text/a90a9f75b28ed5885d6fd9f1f14f28493d673a7d.txt',
 'inputs/c107/corpus_text/a364dd23b0f69128647225abf94ff32e373fe698.txt',
 'inputs/c107/corpus_text/04c026ac667826a159310815eaaf315be91cbc00.txt',
 'inputs/c107/corpus_text/0209a5526451476d849fa394e0fd1c0259de64ae.txt',
 'inputs/c107/corpus_text/9993aa5dadb5d7a635d5417cca8fb639ecd5b31c.txt',
 'inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/MASTER_DERIVATION.md',
 'inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/PREN2_MEMBERSHIP_AUDIT.md',
 'inputs/c099/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/CONSTRUCTION_OR_COUNTERMODEL.md',
 'inputs/c108/priors/C098/p002_PROOF.md',
 'results/c018_topology/T025/ERRATA_AND_FINAL_QUALIFICATIONS.md',
 'results/c018_topology/T025/authors/C/003_COMPLETE_WALL_SOURCE_RANGE_AND_RESIDUAL_FLOOR.md',
 'results/c018_topology/T025/authors/C/004_ALL_ORDER_GLOBAL_WALL_AND_SOURCE_COST.md',
 'results/c018_topology/T026/authors/A/003_COMPLETE_SOURCE_GENERATOR.md',
 'results/c018_topology/T026/authors/A/004_ALL_ORDER_SOURCE_AND_CAUCHY_TAILS.md',
 'results/c018_topology/T026/authors/A/005_EXACT_NORMAL_RETURN_CANCELLATION.md',
 'results/c018_topology/T026/authors/B/004_ALGEBRAIC_PHASE_OBSTRUCTION_DRAFT.md',
 'results/c018_topology/T026/authors/B/005_RADIATION_PHASE_RIGIDITY_AND_GENERATOR_TEST.md',
 'results/c018_topology/T026/authors/B/006_DIRECT_TEST_OF_A003_COMPLETE_SOURCE.md'
)
$c121Expected = @{}
$c121Manifest = Get-Content -LiteralPath (Join-Path $c121Root 'INPUT_MANIFEST_C121.json') -Raw | ConvertFrom-Json
foreach ($c121Entry in $c121Manifest.entries) { $c121Expected[$c121Entry.staged_path] = $c121Entry.sha256 }
$c121Rows = foreach ($c121Path in $c121Paths) {
 $c121File = Join-Path $c121Root $c121Path
 $c121Info = Get-Item -LiteralPath $c121File
 $c121Hash = (Get-FileHash -LiteralPath $c121File -Algorithm SHA256).Hash.ToLowerInvariant()
 $c121Want = $c121Expected[$c121Path]
 [ordered]@{path=$c121Path;bytes=$c121Info.Length;sha256=$c121Hash;manifest_expected=$c121Want;manifest_match=$(if ($c121Want) {$c121Hash -eq $c121Want} else {$null});scope='See numbered exposure records; hash snapshot does not imply FULL reading or mathematical validation'}
}
$c121Bindings = [ordered]@{kind='current_closeout_byte_snapshot';not_contemporaneous_read_proof=$true;records=@($c121Rows)}
$c121Bindings | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $c121Out 'READ_BINDINGS.json') -Encoding utf8NoBOM
$c121Calls = [ordered]@{scope='actual visible AUTHOR_C requests through closeout invocation34; corrected by C010';functions_exec_requests=34;exec_command_requests=26;apply_patch_requests=8;clock_requests=3;local_tool_metadata_filters=2;external_web_requests=0;theorem_search_requests=0;memory_service_requests=0;branch_service_requests=0;verify_service_requests=0;fresh_requests=0;goal_requests=0;missing_path_reads=4;truncated_combined_outputs=4;current_invocation='34 administrative binding script; completion is evidenced by its actual tool return';global_queue='UNKNOWN'}
$c121Calls | ConvertTo-Json -Depth 4 | Set-Content -LiteralPath (Join-Path $c121Out 'ACTUAL_TOOL_COUNTS.json') -Encoding utf8NoBOM
$c121Mismatch = @($c121Rows | Where-Object { $_.manifest_match -eq $false })
if ($c121Mismatch.Count -gt 0) { throw ('Selected staged input hash mismatch: ' + ($c121Mismatch.path -join ', ')) }
Get-Content -LiteralPath (Join-Path $c121Out 'STATE_DELTA.json') -Raw | ConvertFrom-Json | Out-Null
Get-Content -LiteralPath (Join-Path $c121Out 'ROLE_REGISTRY.json') -Raw | ConvertFrom-Json | Out-Null
$c121Lines = Get-ChildItem -LiteralPath $c121Out -File | Where-Object { $_.Name -ne 'CHECKSUMS.sha256' } | Sort-Object Name | ForEach-Object { (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant() + '  ' + $_.Name }
$c121Lines | Set-Content -LiteralPath (Join-Path $c121Out 'CHECKSUMS.sha256') -Encoding utf8NoBOM
[ordered]@{owned_files_hashed=$c121Lines.Count;input_snapshots=$c121Rows.Count;manifest_hash_mismatches=$c121Mismatch.Count;result='CHECKPOINT';scope='Administrative byte/JSON checks only; no mathematical computation, service or lifecycle action'} | ConvertTo-Json -Compress
