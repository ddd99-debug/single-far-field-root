$ErrorActionPreference='Stop'
$taskBase=(Resolve-Path 'results/c018_topology/T033').Path
$taskRelative=@(
 'input_binding/TASK.md',
 'final_reviews/R2/INITIAL_REPORT.md','final_reviews/R2/EXPOSURE.json','final_reviews/R2/INITIAL_BINDING.json','final_reviews/R2/READ_SCOPE.json','final_reviews/R2/OUTPUT_FORMAT_NOTE_001.json','final_reviews/R2/TOOL_FAILURES_001.json',
 'final_reviews/R3/INITIAL_REPORT_READABLE.md','final_reviews/R3/INITIAL_REPORT.md',
 'route_A/M_PHASE_CYCLE_TEST_001.md','route_A/second_author/DERIVATION.md','route_A/third_author/RESULT.md','route_A/third_author/003_CROSS_TERM_SOURCE_CLOSURE.md',
 'route_A/M_SOURCE_DOMAIN_009_DEFORMED_RECEIVER_TEST.md','TERMINAL_BRIDGE_ASSESSMENT_001.md',
 'PROMPT_PROVENANCE_QUALIFICATION_001.md','prompt_lineage/ROOT_PATH_AMENDMENT_001.md','COMPUTATION_ACCOUNT_001.md','CLAIM_DIFFERENCE_002.md','LITERATURE_SCOPE_007.md'
)
$taskRows=foreach($taskRel in $taskRelative){
 $taskPath=Join-Path $taskBase $taskRel
 [pscustomobject]@{path=$taskRel;bytes=(Get-Item -LiteralPath $taskPath).Length;sha256=(Get-FileHash -LiteralPath $taskPath -Algorithm SHA256).Hash.ToLower();semantic_scope=$(if($taskRel -eq 'final_reviews/R3/INITIAL_REPORT.md'){'FORMAT_COMPARISON; full mathematics read in READABLE companion'}else{'FULL'});hash_time='Current binding, not a reconstructed first-read timestamp'}
}
$taskOut=[ordered]@{recorded_utc=[DateTime]::UtcNow.ToString('o');files=$taskRows;reading_notes=@('Current task fully reread in789ae4/c7b584.','R2 lines1-110 read in preceding context;111-181 in905fd1 and182-end in6b9969; metadata full in5d2689.','R3 readable report fully read in preceding context with section6.2 truncation repaired; exact inline-delimiter relation is separately verified in R3_REPORT_FORMAT_CHECK_001.json.','A2 entire DERIVATION covered by0-205 in e3efed and206-end in d822d4. A3 final cross-source proof full in d822d4.','Hashes do not certify truth or semantic coverage. R4 is not included in this read claim; its initial binding remains pending.');outside_workspace_reads_in_this_record=0;peer_exposure_to_R4=0}
$taskTarget=Join-Path $taskBase 'SOURCE_READS_M_008.json'
if(Test-Path -LiteralPath $taskTarget){throw 'Preserve previous binding; choose a new version'}
$taskOut|ConvertTo-Json -Depth 8|Set-Content -LiteralPath $taskTarget -Encoding utf8
[pscustomobject]@{files=$taskRows.Count;path=$taskTarget;sha256=(Get-FileHash -LiteralPath $taskTarget -Algorithm SHA256).Hash.ToLower()}|ConvertTo-Json
