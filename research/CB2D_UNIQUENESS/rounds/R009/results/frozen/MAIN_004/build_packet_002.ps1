$ErrorActionPreference='Stop'
$root=(Get-Location).Path
if($root -ne 'G:\CB2D-R001-20261016\research\CB2D_UNIQUENESS\rounds\R009\native\generation'){throw 'Wrong workspace'}
$outDir='results/R009_MAIN'
$now=[DateTime]::UtcNow.ToString('o')
$utf8=New-Object System.Text.UTF8Encoding($false)
function Write-NewJson($name,$obj){
 $path=Join-Path $outDir $name
 if(Test-Path -LiteralPath $path){throw "Refuse overwrite: $path"}
 [IO.File]::WriteAllText((Join-Path $root $path),($obj|ConvertTo-Json -Depth 16),$utf8)
}
function Record($path,$scope,$use){
 [ordered]@{path=$path;sha256=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower();bytes=(Get-Item -LiteralPath $path).Length;scope=$scope;dependency_use=$use}
}
$packetChecks=@()
foreach($folder in @('input/round2/A_001','input/round2/B_001','input/round2/C_001')){
 $m=Get-Content -Raw (Join-Path $folder 'FROZEN_MANIFEST.json')|ConvertFrom-Json
 foreach($f in $m.files){
  $path=Join-Path $folder $f.path
  $actual=(Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash.ToLower()
  $ok=($actual -eq $f.sha256 -and (Get-Item -LiteralPath $path).Length -eq $f.bytes)
  $packetChecks+=[ordered]@{path=$path;sha256=$actual;bytes=(Get-Item -LiteralPath $path).Length;matches_frozen=$ok}
  if(-not $ok){throw "Frozen mismatch: $path"}
 }
}
$oldManifest=Get-Content -Raw "$outDir/MANIFEST_001.json"|ConvertFrom-Json
$oldChecks=@()
foreach($f in $oldManifest.files){
 $ok=((Get-FileHash -LiteralPath $f.path -Algorithm SHA256).Hash.ToLower() -eq $f.sha256 -and (Get-Item -LiteralPath $f.path).Length -eq $f.bytes)
 $oldChecks+=[ordered]@{path=$f.path;unchanged=$ok}
 if(-not $ok){throw "001 mutation: $($f.path)"}
}
$full=@()
foreach($p in @('AGENTS.md','input/TASK.md','input/MATH_AND_SOURCES.md','input/PROJECT_BINDING.json','input/RUN_CLOCK.json','input/MEMORY_CONTINUITY_LIMIT.md','data/cb2d/CB2D-R001-20261016.md','input/round2/COORDINATOR_SOURCE_SCREEN_001.md')){
 $full+=Record $p 'FULL_CURRENT_STAGE' 'Current authority/source scope. Coordinator screen is an old-failure index, not a new theorem.'
}
foreach($roleName in @('A','B','C')){
 $folder='input/round2/'+$roleName+'_001'
 $full+=Record ($folder+'/FROZEN_MANIFEST.json') 'FULL_METADATA_CURRENT_STAGE' 'Exact local identity; all bound files checked, not all proof bodies read.'
 $full+=Record ($folder+'/PERSONAL_DERIVATION_001.md') 'FULL_CURRENT_STAGE' 'Cross-draft reconstruction; author D only. A initial combined truncation repaired lines 46-146.'
 $full+=Record ($folder+'/DEPENDENCY_GRAPH.mmd') 'FULL_CURRENT_STAGE' 'Dependency scope inspection, not substitute for source proof.'
}
$full+=Record "$outDir/PERSONAL_DERIVATION_001_v2.md" 'FULL_REREAD_CURRENT_STAGE' 'Trace-distance and forced Gram barriers, not independently reviewed.'
$full+=Record 'input/round2/A_001/SELF_CHECK_001.md' 'FULL_CURRENT_STAGE' 'Same-author scope only.'
$full+=Record 'input/round2/B_001/WORKING_CALCULATIONS_001.md' 'FULL_CURRENT_STAGE' 'Actual loop endpoints and nonzero annihilator wall data.'
$full+=Record 'input/round2/C_001/AUTHOR_SELF_CHECK_001.md' 'FULL_CURRENT_STAGE' 'Disk signed-order and proof limits.'
$ref='data/cb2d/CB2D-R001-20261016.refs'
$full+=Record "$ref/R002/results/math/M_GLOBAL_LOG_LIFT_004.md" 'FULL_CURRENT_STAGE' 'Original connected S, canonical R and same lift; no end exclusion.'
$full+=Record "$ref/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md" 'FULL_CURRENT_STAGE' 'Full E/Ec/J/log and normalized source-ratio logs.'
$full+=Record "$ref/R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md" 'FULL_CURRENT_STAGE' 'Self-contained 2D source normalization only; no outside source accessed.'
foreach($s in @('direct-proving','construct-counterexamples','identify-key-failures')){
 $full+=Record ".agents/skills/$s/SKILL.md" 'FULL_CURRENT_STAGE' 'Local skill, subject to no-native-retry/no-agent overrides.'
}
$metadata=@()
foreach($roleName in @('A','B','C')){
 $metadata+=Record ('input/round2/'+$roleName+'_001/READ_LEDGER_001.json') 'STRUCTURED_METADATA_SELECTION' 'Inspected exposed paths/hashes/read-mode fields; not a reading of all referenced proofs. Initial oversized A display not counted full.'
}
$prior=Get-Content -Raw "$outDir/READ_LEDGER_001.json"|ConvertFrom-Json
$reuse=@()
$wanted=@(
 "$ref/R008/results/frozen/MAIN_001/PERSONAL_DERIVATION_001_v2.md",
 "$ref/R008/results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md",
 "$ref/R008/results/frozen/MAIN_005/FINAL_CLAIM_LEDGER_005.json",
 "$ref/R007/results/frozen/B_002/B002_SOURCE_REGULARITY_ATTACK.md",
 "$ref/R007/results/frozen/R1_B_CONTINUATION_003/FIRST_REPORT_003.md",
 "$ref/R008/results/frozen/R1_MU_REVIEW_RESUME_004/FIRST_REPORT_001.md",
 "$ref/R008/results/frozen/R2_AUDIT_CLOSE_003/FIRST_REPORT_001.md",
 "$ref/R005/results/PROOF.md",
 "$ref/R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md"
)
foreach($p in $wanted){
 $e=@(($prior.current_reads+$prior.prior_full_read_reuse)|Where-Object {$_.path -eq $p})|Select-Object -First 1
 if(-not $e){throw "Missing prior reading evidence: $p"}
 $rec=Record $p 'VERIFIED_PRIOR_FULL_READ_REUSE_NOT_CURRENT_FULL_READ' 'Exact inherited scope only; not fresh audit of all historical dependencies.'
 if($rec.sha256 -ne $e.sha256){throw "Prior hash mismatch: $p"}
 $rec.prior_ledger='results/R009_MAIN/READ_LEDGER_001.json';$rec.prior_scope=$e.scope
 $reuse+=$rec
}
Write-NewJson 'READ_LEDGER_002.json' ([ordered]@{
 recorded_utc=$now;round='R009';stage='MAIN002';current_reads=$full;metadata_only=$metadata;prior_read_reuse=$reuse;
 limitations=@('A combined truncation repaired lines 46-146.','C assembled derivation Parts I-III read fully; separate component files hash checked, not separately reread.','No new R005 nineteen-antecedent audit.','Another author reading ledger is not reading its sources.','No private reasoning or outside workspace accessed.')
})
Write-NewJson 'STATE_DELTA_002.json' ([ordered]@{
 recorded_utc=$now;RH_MODE='RETHLAS_ONLY';round='R009';stage='MAIN002';run_id='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf';problem_id='cb2d/CB2D-R001-20261016';activation='CB2D-R009-20261019T044601Z-54288054';
 requested_model='gpt-6-astra';requested_reasoning_effort='ultra';backend_identity='UNKNOWN';configuration_evidence='Current explicit authorization; no independent backend-weight receipt.';
 T0='2026-10-19T04:46:01.745453Z';HARD_END='2026-10-19T10:46:01.745453Z';round_ended=$false;stage_verdict='CHECKPOINT';new_work_grade='D';proof_status='AUTHOR_RESEARCH_NOT_INDEPENDENTLY_REVIEWED';
 attempts=@('Actual S reflection and two-point product: full W/J/E, tensor-versus-single-source distinction.','Direct-N2 algebra screen: abstract ordered unitary reciprocal operators have same nonzero original-plane column and nonzero difference.','Further actual-source attack at fixed k on original outer physical oval: high-tangential-frequency single-source covariance limit with complete remainder estimates.');
 strongest_actual_formula='N^2 B_epsilon,N -> -(1/4) integral_Gamma+ f_epsilon,+ |chi|^2, nonzero for an actual q+ patch; tensor source difference is nevertheless zero.';
 strongest_formula_scope='Hypothetical original strict nested pair; actual q-/q+, original fixed k,p; mathematical test weights only. No actual arrival class excluded.';
 first_open_arrow='Original fixed unit plane, complete actual two-wall source and same-S global association exclude an existing finite-layer nondegenerate mixed collar.';
 next_decision='On receipt of frozen A/B second proofs, determine whether their pairing controls single-source K or only tensor products; test full W/J/E against the nonzero covariance residual.';
 M='UNPROVED';N2='UNPROVED';X2='NOT_COVERED';original_CB2D='UNPROVED';T='NOT_ACHIEVED';S='NOT_ACHIEVED';I='NOT_ESTABLISHED';D='ACTUAL_FORMULAS_AND_METHOD_TESTS';
 R005_C='Inherited scoped AUDIT_FINDING_ONLY: same-source/S/original-mu positive Mixed, not reaudited.';
 native_memory_actions_this_stage=@();native_memory_status='NOT_WRITTEN; prior refusal not retried';theorem_search_this_stage='NOT_RETRIED';new_agents=0;model_changes=0;verifier_calls=0;goal_git_services_permissions_actions=@()
})
Write-NewJson 'ARTIFACT_CHECK_002.json' ([ordered]@{
 recorded_utc=$now;packet_file_count=$packetChecks.Count;packet_checks=$packetChecks;old_001_checks=$oldChecks;
 old_manifest_sha256=(Get-FileHash "$outDir/MANIFEST_001.json").Hash.ToLower();old_checksums_sha256=(Get-FileHash "$outDir/CHECKSUMS.sha256").Hash.ToLower();
 mathematics_independently_reviewed=$false;hashes_are_not_proof=$true
})
$names=@('PERSONAL_DERIVATION_002.md','ACTUAL_OVAL_COVARIANCE_002.md','CONFLUENCE_002.md','RESULT_002.md','READ_LEDGER_002.json','STATE_DELTA_002.json','DEPENDENCIES_002.md','DEPENDENCY_GRAPH_002.mmd','OPERATIONS_NOTE_002.md','ARTIFACT_CHECK_002.json','build_packet_002.ps1')
$files=@(foreach($name in $names){$p=Join-Path $outDir $name;[ordered]@{path=$p.Replace('\','/');sha256=(Get-FileHash -LiteralPath $p).Hash.ToLower();bytes=(Get-Item -LiteralPath $p).Length}})
Write-NewJson 'MANIFEST_002.json' ([ordered]@{created_utc=$now;stage='R009_MAIN002';activation='CB2D-R009-20261019T044601Z-54288054';proofs=@('PERSONAL_DERIVATION_002.md','ACTUAL_OVAL_COVARIANCE_002.md');files=$files;round_ended=$false;proof_status='AUTHOR_RESEARCH_D';full_target_verified=$false})
$manifestPath="$outDir/MANIFEST_002.json"
$checksumLines=@($files|ForEach-Object {$_.sha256+'  '+$_.path})
$checksumLines+=((Get-FileHash $manifestPath).Hash.ToLower()+'  '+$manifestPath)
$checksumPath=Join-Path $outDir 'CHECKSUMS_002.sha256'
if(Test-Path $checksumPath){throw 'Refuse checksum overwrite'}
[IO.File]::WriteAllText((Join-Path $root $checksumPath),($checksumLines -join [Environment]::NewLine)+[Environment]::NewLine,$utf8)
[ordered]@{written_stage='MAIN002';new_manifest_files=$files.Count;packet_files_checked=$packetChecks.Count;old_001_files_unchanged=$oldChecks.Count;manifest_sha256=(Get-FileHash $manifestPath).Hash.ToLower();checksums_sha256=(Get-FileHash $checksumPath).Hash.ToLower();utc=$now}|ConvertTo-Json

