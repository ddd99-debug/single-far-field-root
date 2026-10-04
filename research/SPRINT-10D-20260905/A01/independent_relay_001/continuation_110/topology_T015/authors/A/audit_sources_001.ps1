$ErrorActionPreference = 'Stop'
$workspaceA = (Get-Location).Path
$outA = Join-Path $workspaceA 'results/c018_topology/T015/authors/A'
$manifestA = Get-Content -LiteralPath (Join-Path $workspaceA 'INPUT_MANIFEST_C110.json') -Raw | ConvertFrom-Json
$pathsA = @(
 'inputs/c108/C105/STATEMENT.md',
 'inputs/c108/C105/PROOF.md',
 'inputs/c110/C109/STATEMENT.md',
 'inputs/c110/C109/PROOF.md',
 'inputs/c110/C109/DEPENDENCIES.md',
 'inputs/c110/C109/REVIEW_COVERAGE.md',
 'inputs/c110/C109/ACTUAL_CORE_SOURCE_AND_STEP.md',
 'inputs/c110/C109/topology_T014/packet02/priors/C037_A.md',
 'inputs/c110/C109/topology_T014/authors/H-full/ORDERED_MAP_AND_COMPLETE_CORE_002.md',
 'inputs/c110/C109/topology_T014/authors/H-full/NONLINEAR_SOURCE_LOAD_003.md',
 'inputs/c110/C109/topology_T014/authors/H-full/SOURCE_KERNEL_ATTACK_004.md',
 'inputs/c110/C109/topology_T014/authors/H-full/S0_FAR_LEVEL_BUDGET_005.md',
 'inputs/c110/C109/topology_T014/authors/H-full/INVERSE_TRANSFER_SOURCE_TEST_006.md',
 'inputs/c110/C109/topology_T014/authors/H-full/ACTUAL_NORMAL_SOURCE_UPPER_BOUNDS_007.md',
 'inputs/c109/C108/topology_T013/authors/H/H_OPERATOR_DERIVATION.md',
 'inputs/c109/C108/topology_T013/authors/H/ACTUAL_MULTIPLIER_COUNTERTEST_003.md',
 'inputs/c109/C108/topology_T013/authors/H/SEED_BOUND_REPAIR_005.md',
 'inputs/c109/C108/topology_T013/authors/H/SOURCE_CORE_FOLLOWTHROUGH_006.md'
)
$receiptA = foreach ($pA in $pathsA) {
 $entryA = @($manifestA.entries | Where-Object { $_.staged_path -eq $pA })
 if ($entryA.Count -ne 1) { throw "Missing or duplicate manifest entry: $pA" }
 $fullA = [IO.Path]::GetFullPath((Join-Path $workspaceA $pA))
 if (-not $fullA.StartsWith($workspaceA + [IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)) { throw 'Source outside workspace' }
 $actualA = (Get-FileHash -LiteralPath $fullA -Algorithm SHA256).Hash.ToLowerInvariant()
 [pscustomobject]@{path=$pA;sha256=$actualA;expected_sha256=$entryA[0].sha256;matches=($actualA -eq $entryA[0].sha256);blob_oid=$entryA[0].blob_oid;bytes=(Get-Item -LiteralPath $fullA).Length}
}
$targetA = Join-Path $outA 'SOURCE_HASH_RECEIPT_001.json'
if (Test-Path -LiteralPath $targetA) { throw 'Append-only receipt already exists' }
[pscustomobject]@{utc=[DateTime]::UtcNow.ToString('o');scope='Byte integrity only, not proof verification';entries=$receiptA} | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $targetA -Encoding utf8
$receiptA | Select-Object path,matches | ConvertTo-Json -Depth 3
if (@($receiptA | Where-Object { -not $_.matches }).Count -gt 0) { throw 'Input hash mismatch' }
