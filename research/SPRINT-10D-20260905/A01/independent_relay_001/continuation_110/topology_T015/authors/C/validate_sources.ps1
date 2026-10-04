$ErrorActionPreference = 'Stop'
$workspace = 'G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation'
$out = Join-Path $workspace 'results/c018_topology/T015/authors/C'
$target = Join-Path $out 'SOURCE_BINDINGS_001.json'
if (Test-Path -LiteralPath $target) { throw 'Append-only receipt already exists.' }
$manifest = Get-Content -Raw -LiteralPath (Join-Path $workspace 'INPUT_MANIFEST_C110.json') | ConvertFrom-Json
$paths = @(
 'data/c018_topology/T015.md',
 'data/c018_topology/T015/refs/USER_TASK.md',
 'BOUNDARY_C110.json',
 'INPUT_MANIFEST_C110.json',
 'inputs/c110/C109/STATEMENT.md',
 'inputs/c110/C109/PROOF.md',
 'inputs/c110/C109/DEPENDENCIES.md',
 'inputs/c110/C109/ACTUAL_CORE_SOURCE_AND_STEP.md',
 'inputs/c110/C109/REVIEW_COVERAGE.md',
 'inputs/c110/C109/topology_T014/packet02/priors/C037_A.md',
 'inputs/c110/C109/topology_T014/authors/H-full/ORDERED_MAP_AND_COMPLETE_CORE_002.md',
 'inputs/c110/C109/topology_T014/authors/H-full/NONLINEAR_SOURCE_LOAD_003.md',
 'inputs/c110/C109/topology_T014/authors/H-full/SOURCE_KERNEL_ATTACK_004.md',
 'inputs/c110/C109/topology_T014/authors/H-full/S0_FAR_LEVEL_BUDGET_005.md',
 'inputs/c110/C109/topology_T014/authors/H-full/INVERSE_TRANSFER_SOURCE_TEST_006.md',
 'inputs/c110/C109/topology_T014/authors/H-full/ACTUAL_NORMAL_SOURCE_UPPER_BOUNDS_007.md',
 'inputs/c110/C109/topology_T014/authors/H-full/READ_SCOPE_AND_PREDECESSORS.md',
 'inputs/c108/C105/STATEMENT.md',
 'inputs/c108/C105/PROOF.md',
 'inputs/c108/C105/ROOT_SEED_RATIONAL_PHASE_REDUCTION_003.md',
 'inputs/c109/C108/topology_T013/authors/H/ACTUAL_STATE_AND_OPERATOR_001.md',
 'inputs/c109/C108/topology_T013/authors/H/H_OPERATOR_DERIVATION.md',
 'inputs/c109/C108/topology_T013/authors/H/FLUID_COLLAR_GAIN_002.md',
 'inputs/c109/C108/topology_T013/authors/H/ACTUAL_MULTIPLIER_COUNTERTEST_003.md',
 'inputs/c109/C108/topology_T013/authors/H/SCOPE_AND_GAUGE_ADDENDUM_004.md',
 'inputs/c109/C108/topology_T013/authors/H/SEED_BOUND_REPAIR_005.md',
 'inputs/c109/C108/topology_T013/authors/H/SOURCE_CORE_FOLLOWTHROUGH_006.md',
 'inputs/c109/C108/topology_T013/authors/H/PRIOR_COMPARISON.md',
 'inputs/c109/C108/topology_T013/authors/H/BYTE_ACCOUNT.json',
 'inputs/c107/corpus_text/7377b840f3691c2e5d778452fd0699ce8c662108.txt',
 'inputs/c107/corpus_text/104bb9277f9f2fb59c30ce35c969cd1ceb5ec24f.txt',
 'inputs/c107/corpus_text/70394ae8c70ceb144ffa732ecb4b3a7616c71fbc.txt',
 'inputs/c107/corpus_text/2d53382cbce2b0625925ce507bfa4d8be7063363.txt',
 'results/c018_topology/T015/lead/DOMAIN_AND_CORE_TEST_001.md',
 'results/c018_topology/T015/lead/FULL_SOURCE_AND_CORE_TEST_002.md',
 'results/c018_topology/T015/authors/A/ACTUAL_STATE_BUDGET_001.md',
 'results/c018_topology/T015/authors/A/ACTUAL_STATE_BUDGET_002.md',
 'results/c018_topology/T015/authors/B/COMPLETE_REAL_CORE_001.md',
 'results/c018_topology/T015/authors/B/ACTUAL_SOURCE_TEST_002.md'
)
$oldHashes = @{
 '7377b840f3691c2e5d778452fd0699ce8c662108'='4d4fa191980384c97919873fa5e2b9dc1600dd6e15827051cb77455adf692eee'
 '104bb9277f9f2fb59c30ce35c969cd1ceb5ec24f'='d2ac37b2b87fce77ad14d731107462d3cecc0ac063385cc77d83077bfc062e3d'
 '70394ae8c70ceb144ffa732ecb4b3a7616c71fbc'='42407c04e88a7d1230992d98ca8ce1ae78884aafde22fb74dacb34887e87b538'
 '2d53382cbce2b0625925ce507bfa4d8be7063363'='cca4222d9d58d180d9b40042c696d6af8e88ff8fd34c3ffd68e88c8323ce92e7'
}
$records = foreach ($relative in $paths) {
 $path = Join-Path $workspace $relative
 $item = Get-Item -LiteralPath $path
 $sha = (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLowerInvariant()
 $entry = $manifest.entries | Where-Object { $_.staged_path -eq $relative } | Select-Object -First 1
 $expected = if ($entry) { $entry.sha256 } else { $oldHashes[$item.BaseName] }
 $scope = 'FULL_TEXT_READ'
 if ($relative -eq 'inputs/c108/C105/PROOF.md') { $scope = 'PARTIAL_FILE; COMPLETE_MAIN_PROOF_PARTS_I_X_AND_FINAL_THEOREM_LINES_1_1440; EMBEDDED_CORPUS_NOT_READ' }
 if ($relative -eq 'INPUT_MANIFEST_C110.json') { $scope = 'TARGETED_ENTRIES_ONLY' }
 if ($relative -like 'results/*') { $scope = 'FULL_TEXT_READ; CURRENT_AUTHOR_EXPOSURE; HASH_IS_POST_READ_SNAPSHOT; LATER_EDITS_NOT_COVERED' }
 [ordered]@{ path=$relative; bytes=$item.Length; sha256=$sha; expected_sha256=$expected; expected_matches=if ($expected) { $sha -eq $expected } else { $null }; read_scope=$scope }
}
$document = [ordered]@{schema='c110-T015-author-C-read-bindings-v1'; recorded_utc=[DateTime]::UtcNow.ToString('o'); requested_model='gpt-6-astra'; requested_effort='ultra'; backend='UNKNOWN'; hash_is_not_mathematical_verification=$true; records=@($records)}
$document | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $target -Encoding utf8
$bad = @($records | Where-Object { $_.expected_sha256 -and -not $_.expected_matches })
[ordered]@{receipt=$target; sources=$records.Count; expected_hash_mismatches=$bad.Count; status='BYTE_CHECK_ONLY'} | ConvertTo-Json
if ($bad.Count -gt 0) { throw 'Source hash mismatch: inspect receipt.' }
