$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
$taskOut=Join-Path $taskRoot 'results/c018_topology/T008/authors/A'
$taskManifest=Get-Content -Raw -LiteralPath (Join-Path $taskRoot 'INPUT_MANIFEST_C103.json') | ConvertFrom-Json
$taskFull=@(
 'data/c018_topology/T008.md',
 'data/c018_topology/T008.refs/USER_TASK.md',
 'BOUNDARY_C103.json',
 'INPUT_MANIFEST_C103.json',
 'inputs/c103/ROOT_MATH_CHECKPOINT_001.md',
 'inputs/c103/C095_v003/manuscript/sections/central.tex',
 'inputs/c103/C095_v003/manuscript/appendices/infinite_inverse.tex',
 'inputs/c103/C095_v003/manuscript/appendices/analytic_foundations.tex',
 'inputs/c103/C095_v003/manuscript/appendices/certificate.tex',
 'inputs/c103/C095_v003/revision/ERRATUM_1364.md',
 'inputs/c103/C095_v003/reproducibility/original_certificates/seed_interval_original.py',
 'inputs/c103/C095_v003/reproducibility/original_certificates/radial_original.py',
 'inputs/c103/C095_v003/reproducibility/reproduction_001/CERT.json',
 'inputs/c103/C095_v003/reproducibility/reproduction_001/radial_replay.json',
 'inputs/c103/continuation_102/RESULT.md',
 'inputs/c103/continuation_102/topology_T007/ACTUAL_INFINITE_STATE.md',
 'inputs/c103/continuation_102/topology_T007/TAIL_AND_CORE.md',
 'inputs/c103/continuation_102/topology_T007/authors/A/PROOF.md',
 'inputs/c103/continuation_102/topology_T007/authors/A/CENTERED_TAIL_TEST.md',
 'inputs/c103/continuation_102/topology_T007/authors/A/SOURCE_MULTIPLIER_TEST.md',
 'inputs/c103/continuation_102/topology_T007/authors/B/SOURCE_SPECIFIC_LOCAL_ESTIMATE.md',
 'inputs/c103/continuation_102/topology_T007/authors/B/SOURCE_LAMBDA_CLOSURE_TEST.md',
 'inputs/c103/continuation_102/topology_T007/authors/B/LOCAL_SELECTION_SCOPE_ADDENDUM.md',
 'inputs/c103/continuation_102/topology_T007/authors/B/FLUX_AND_CENTER_RECONSTRUCTION.md',
 'inputs/c103/continuation_102/topology_T007/authors/B/ACTUAL_SOURCE_CORE_TEST.md',
 'inputs/c103/continuation_102/topology_T007/authors/C/TWOWALL_ORDERING_TEST.md',
 'inputs/c103/continuation_101/STATEMENT.md',
 'inputs/c103/continuation_101/PROOF.md',
 'inputs/c103/continuation_100/topology_T005/GLOBAL_RETURN_OR_OBSTRUCTION.md',
 'inputs/c103/continuation_100/topology_T005/authors/A/SOURCE_CENTER_COST_CHECK.md',
 'inputs/c103/continuation_100/topology_T005/authors/A/FINAL_SCOPE_ADDENDUM03.md'
)
$taskSnippets=@(
 'inputs/c103/dependencies/C069_PROOF_REQ2.md',
 'inputs/c103/dependencies/C088_ROOT_HIGH_MULTIPLICITY_SEED_TEST.md',
 'inputs/c103/dependencies/C099_B_PROOF.md',
 'inputs/c103/dependencies/C099_B_SOURCE_ANNIHILATOR.md',
 'inputs/c103/continuation_100/topology_T005/authors/A/CENTERING_ACTUAL_RANGE_CHECK.md',
 'inputs/c103/continuation_100/topology_T005/authors/A/GLOBAL_RETURN_OR_OBSTRUCTION.md'
)
$taskSkills=@('obtain-immediate-conclusions','query-memory','search-math-results','construct-counterexamples','propose-subgoal-decomposition-plans','direct-proving')
$taskRows=@()
foreach($taskPath in ($taskFull+$taskSnippets+@($taskSkills | ForEach-Object {'.agents/skills/'+$_+'/SKILL.md'}))) {
 $taskAbs=[IO.Path]::GetFullPath((Join-Path $taskRoot $taskPath))
 if(-not $taskAbs.StartsWith($taskRoot+[IO.Path]::DirectorySeparatorChar,[StringComparison]::OrdinalIgnoreCase)){throw 'Source outside workspace'}
 if(-not (Test-Path -LiteralPath $taskAbs -PathType Leaf)){throw ('Missing recorded source: '+$taskPath)}
 $taskHash=(Get-FileHash -Algorithm SHA256 -LiteralPath $taskAbs).Hash.ToLowerInvariant()
 $taskEntry=@($taskManifest.entries | Where-Object {$_.staged_path -eq $taskPath})
 $taskExpected=$null
 $taskMatch=$null
 if($taskEntry.Count -gt 0){$taskExpected=$taskEntry[0].sha256; $taskMatch=($taskHash -eq $taskExpected)}
 $taskExposure='FULL_READ'
 $taskUse='SCOPED_MATHEMATICAL_SOURCE_OR_TASK'
 if($taskPath -in $taskSnippets){$taskExposure='SEARCH_SNIPPET_ONLY';$taskUse='HISTORY_NAVIGATION_ONLY_NO_IMPORTED_RESULT'}
 if($taskPath -eq 'inputs/c103/continuation_102/RESULT.md'){$taskUse='LEAD_NAVIGATION_ONLY'}
 if($taskPath.StartsWith('.agents/skills/')){$taskUse='LOCAL_WORKFLOW_SKILL'}
 $taskRows += [ordered]@{path=$taskPath;exposure=$taskExposure;use=$taskUse;bytes=(Get-Item -LiteralPath $taskAbs).Length;sha256=$taskHash;manifest_sha256=$taskExpected;matches_manifest=$taskMatch}
}
$taskPublic=@()
foreach($taskName in @('Bierstone_Milman_1988.pdf','Bierstone_Milman_1988.txt')) {
 $taskFile=Join-Path $taskOut ('downloads/'+$taskName)
 $taskPublic += [ordered]@{path=('results/c018_topology/T008/authors/A/downloads/'+$taskName);sha256=(Get-FileHash -Algorithm SHA256 -LiteralPath $taskFile).Hash.ToLowerInvariant();bytes=(Get-Item -LiteralPath $taskFile).Length;source_url='https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf';exposure='TARGETED_THEOREM_AND_PROOF_REGION_ONLY';theorem_imported=$false;distribution='LOCAL_ONLY'}
}
$taskPayload=[ordered]@{problem_id='c018_topology/T008';role='A';created_utc=[DateTime]::UtcNow.ToString('o');baseline=$taskManifest.baseline;record_type='AUTHOR_EXPOSURE_AND_BYTE_BINDING';manifest_metadata_exposure='Input manifest was read as task metadata; listed verdict-file paths are not verdict-content exposure';prompt_exposure='Current user task and supplied AGENTS instructions; earlier author history; no fresh reviewer history';staged_and_local_sources=$taskRows;public_sources=$taskPublic;reviewer_verdict_files_read=$false;historical_certificates_replayed=$false;unused_torus_audit_read=$false;all_public_corpora_and_raw_streams='LOCAL_ONLY';limitations='Full-read status is recorded from actual reading history, not inferred from hashing. Search snippets are not full proofs. No hash is a mathematical acceptance.'}
$taskPayload | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath (Join-Path $taskOut 'SOURCE_EXPOSURE.json') -Encoding UTF8
$taskBad=@($taskRows | Where-Object {$_.matches_manifest -eq $false})
$taskSummary=[ordered]@{source_count=$taskRows.Count;manifest_bound_count=@($taskRows | Where-Object {$null -ne $_.manifest_sha256}).Count;manifest_mismatches=$taskBad.Count;public_files=$taskPublic.Count;missing_sources=0;algebra_script_executed_successfully=$false}
$taskSummary | ConvertTo-Json -Depth 4
if($taskBad.Count -gt 0){throw 'Source manifest mismatch'}
