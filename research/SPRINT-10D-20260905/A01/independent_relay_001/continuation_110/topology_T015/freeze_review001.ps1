$ErrorActionPreference='Stop'
$taskRoot=(Resolve-Path -LiteralPath '.').Path
$taskStage=Join-Path $taskRoot 'results/c018_topology/T015'
$taskPacket=Join-Path $taskStage 'review_packet001'
$taskPairs=@(
@('results/c018_topology/T015/REVIEW_PACKET_SOURCE.md','REVIEW_PACKET.md'),
@('results/c018_topology/T015/ACTUAL_STATE_BUDGET.md','math/ACTUAL_STATE_BUDGET.md'),
@('results/c018_topology/T015/REAL_OPERATOR_AND_EFFECTIVE_CORE.md','math/REAL_OPERATOR_AND_EFFECTIVE_CORE.md'),
@('results/c018_topology/T015/NONLINEAR_STEP_AND_GEOMETRY_BUDGET.md','math/NONLINEAR_STEP_AND_GEOMETRY_BUDGET.md'),
@('results/c018_topology/T015/authors/A/ACTUAL_STATE_BUDGET_002.md','math/A002.md'),
@('results/c018_topology/T015/authors/A/NONLINEAR_ANNULUS_BUDGET_003.md','math/A003.md'),
@('results/c018_topology/T015/authors/A/FINAL_POINT_AND_SCOPE_004.md','math/A004.md'),
@('results/c018_topology/T015/authors/B/COMPLETE_REAL_CORE_001.md','math/B001.md'),
@('results/c018_topology/T015/authors/B/ACTUAL_SOURCE_TEST_002.md','math/B002.md'),
@('results/c018_topology/T015/authors/B/SIGNED_SOURCE_PAIRING_004.md','math/B004.md'),
@('results/c018_topology/T015/authors/B/RANK_ONE_SIGNED_TARGET_005.md','math/B005.md'),
@('results/c018_topology/T015/authors/B/RANK_CHORD_MAJORANT_FAILURE_006.md','math/B006.md'),
@('results/c018_topology/T015/authors/B/seed_source_pairing_exact_003.js','math/code/seed_source_pairing_exact_003.js'),
@('results/c018_topology/T015/authors/B/SEED_SOURCE_PAIRING_EXACT_003.json','math/code/SEED_SOURCE_PAIRING_EXACT_003.json'),
@('results/c018_topology/T015/authors/B/seed_source_pairing_crosscheck_004.js','math/code/seed_source_pairing_crosscheck_004.js'),
@('results/c018_topology/T015/authors/B/SEED_SOURCE_PAIRING_CROSSCHECK_004.json','math/code/SEED_SOURCE_PAIRING_CROSSCHECK_004.json'),
@('results/c018_topology/T015/authors/B/RANK_TARGET_ARITHMETIC.json','math/code/RANK_TARGET_ARITHMETIC.json'),
@('results/c018_topology/T015/authors/B/RANK_MAJORANT_ARITHMETIC.json','math/code/RANK_MAJORANT_ARITHMETIC.json'),
@('results/c018_topology/T015/authors/C/LAURENT_DOMAIN_TEST_001.md','math/C001.md'),
@('results/c018_topology/T015/authors/C/PHYSICAL_PHASE_AND_CORE_002.md','math/C002.md'),
@('results/c018_topology/T015/authors/C/SEED_RANK_STRUCTURE_TEST_003.md','math/C003.md'),
@('results/c018_topology/T015/authors/C/SEED_QUADRATIC_PAIRING_TEST_004.md','math/C004.md'),
@('results/c018_topology/T015/lead/DOMAIN_AND_CORE_TEST_001.md','math/LEAD001.md'),
@('results/c018_topology/T015/lead/FULL_SOURCE_AND_CORE_TEST_002.md','math/LEAD002.md'),
@('results/c018_topology/T015/lead/SEED_PENCIL_SIGN_TEST_003.md','math/LEAD003.md'),
@('results/c018_topology/T015/lead/SEED_SECOND_CORE_AND_TRANSVERSALITY_004.md','math/LEAD004.md'),
@('results/c018_topology/T015/lead/FIXED_LENS_NORM_CHECK_005.md','math/LEAD005.md'),
@('results/c018_topology/T015/lead/SOURCE_NORMALIZED_CURVATURE_TEST_006.md','math/LEAD006.md'),
@('results/c018_topology/T015/lead/pencil_sign_exact.cjs','math/code/pencil_sign_exact.cjs'),
@('results/c018_topology/T015/lead/pencil_sign_exact.stdout.txt','math/code/pencil_sign_exact.stdout.txt'),
@('inputs/c110/C109/STATEMENT.md','dependencies/C109_STATEMENT.md'),
@('inputs/c110/C109/PROOF.md','dependencies/C109_PROOF.md'),
@('inputs/c110/C109/DEPENDENCIES.md','dependencies/C109_DEPENDENCIES.md'),
@('inputs/c110/C109/topology_T014/packet02/priors/C037_A.md','dependencies/C037_A.md'),
@('inputs/c110/C109/topology_T014/authors/H-full/ORDERED_MAP_AND_COMPLETE_CORE_002.md','dependencies/C109_HFULL002.md'),
@('inputs/c110/C109/topology_T014/authors/H-full/NONLINEAR_SOURCE_LOAD_003.md','dependencies/C109_HFULL003.md'),
@('inputs/c110/C109/topology_T014/authors/H-full/S0_FAR_LEVEL_BUDGET_005.md','dependencies/C109_HFULL005.md'),
@('inputs/c110/C109/topology_T014/authors/H-full/INVERSE_TRANSFER_SOURCE_TEST_006.md','dependencies/C109_HFULL006.md'),
@('inputs/c110/C109/topology_T014/authors/H-full/ACTUAL_NORMAL_SOURCE_UPPER_BOUNDS_007.md','dependencies/C109_HFULL007.md'),
@('inputs/c108/C105/PROOF.md','dependencies/C105_PROOF.md'),
@('inputs/c108/C105/STATEMENT.md','dependencies/C105_STATEMENT.md'),
@('inputs/c108/C095/manuscript/sections/central.tex','dependencies/C095_central.tex'),
@('inputs/c108/C095/manuscript/appendices/infinite_inverse.tex','dependencies/C095_infinite_inverse.tex'),
@('inputs/c108/C095/manuscript/appendices/analytic_foundations.tex','dependencies/C095_analytic_foundations.tex'),
@('inputs/c108/C095/manuscript/appendices/certificate.tex','dependencies/C095_certificate.tex'),
@('inputs/c105/C095_v003/reproducibility/reproduction_001/CERT.json','dependencies/C095_CERT.json'),
@('inputs/c105/C095_v003/reproducibility/reproduction_001/seed_interval.py','dependencies/C095_seed_interval.py'),
@('inputs/c105/continuation_103/topology_T008/authors/B/CORE_RANK_AND_CROSSING.md','dependencies/C103_B_CORE.md'),
@('results/c018_topology/T010/authors/B/COMPLETE_SEED_AND_DERIVATIVE.md','dependencies/C105_B_SEED.md'),
@('results/c018_topology/T010/authors/B/SHARP_CHORD_COMPARISON_002.md','dependencies/C105_B_CHORD.md'),
@('inputs/c109/C108/topology_T013/authors/H/ACTUAL_MULTIPLIER_COUNTERTEST_003.md','dependencies/C108_H003.md'),
@('inputs/c109/C108/topology_T013/authors/H/SCOPE_AND_GAUGE_ADDENDUM_004.md','dependencies/C108_H004.md'),
@('inputs/c109/C108/topology_T013/authors/H/H_OPERATOR_DERIVATION.md','dependencies/C108_H_OPERATOR.md'),
@('inputs/c107/corpus_text/70394ae8c70ceb144ffa732ecb4b3a7616c71fbc.txt','dependencies/C102_TAIL_CORE.txt'),
@('inputs/c107/corpus_text/104bb9277f9f2fb59c30ce35c969cd1ceb5ec24f.txt','dependencies/C102_MULTIPLIER.txt')
)
foreach($taskPair in $taskPairs){
 $taskSource=[IO.Path]::GetFullPath((Join-Path $taskRoot $taskPair[0]))
 if(-not $taskSource.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Source outside workspace'}
 if(-not (Test-Path -LiteralPath $taskSource -PathType Leaf)){throw ('Missing exact source: '+$taskPair[0])}
}
if(Test-Path -LiteralPath $taskPacket){throw 'Packet already exists; immutable freeze'}
New-Item -ItemType Directory -Path $taskPacket | Out-Null
$taskBindings=@()
foreach($taskPair in $taskPairs){
 $taskSource=Join-Path $taskRoot $taskPair[0]
 $taskDestination=Join-Path $taskPacket $taskPair[1]
 New-Item -ItemType Directory -Path (Split-Path -Parent $taskDestination) -Force | Out-Null
 Copy-Item -LiteralPath $taskSource -Destination $taskDestination
 $taskSha=(Get-FileHash -LiteralPath $taskSource -Algorithm SHA256).Hash.ToLowerInvariant()
 $taskCopied=(Get-FileHash -LiteralPath $taskDestination -Algorithm SHA256).Hash.ToLowerInvariant()
 if($taskSha -ne $taskCopied){throw 'Copy mismatch'}
 $taskBindings+= [ordered]@{source=$taskPair[0];packet_path=$taskPair[1];sha256=$taskSha;bytes=(Get-Item -LiteralPath $taskSource).Length}
}
$taskManifest=[ordered]@{object='C110 researched-boundary audit packet001';frozen_at_utc=[DateTime]::UtcNow.ToString('o');files=$taskBindings;outcomes_included=$false;public_full_papers_included=$false;raw_private_streams_included=$false}
[IO.File]::WriteAllText((Join-Path $taskPacket 'BINDING.json'),($taskManifest|ConvertTo-Json -Depth 8),[Text.UTF8Encoding]::new($false))
$taskLines=Get-ChildItem -LiteralPath $taskPacket -File -Recurse | Sort-Object FullName | ForEach-Object { (Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLowerInvariant()+'  '+[IO.Path]::GetRelativePath($taskPacket,$_.FullName).Replace('\','/') }
[IO.File]::WriteAllLines((Join-Path $taskPacket 'CHECKSUMS.sha256'),$taskLines,[Text.UTF8Encoding]::new($false))
[ordered]@{files=$taskBindings.Count;binding_sha256=(Get-FileHash -LiteralPath (Join-Path $taskPacket 'BINDING.json')).Hash.ToLowerInvariant();checksums_sha256=(Get-FileHash -LiteralPath (Join-Path $taskPacket 'CHECKSUMS.sha256')).Hash.ToLowerInvariant()}|ConvertTo-Json -Compress
