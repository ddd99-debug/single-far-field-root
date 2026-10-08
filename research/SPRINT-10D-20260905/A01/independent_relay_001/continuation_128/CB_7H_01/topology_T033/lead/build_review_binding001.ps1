$ErrorActionPreference='Stop'
$taskBase=(Resolve-Path 'results/c018_topology/T033').Path
$taskPacket=Join-Path $taskBase 'final_candidate002'
$taskManifest=Get-Content -Raw -LiteralPath (Join-Path $taskPacket 'FROZEN_BINDING.json')|ConvertFrom-Json
$taskInputs=foreach($taskRow in $taskManifest.files){
 $taskP=Join-Path $taskPacket $taskRow.path
 $taskHash=(Get-FileHash -LiteralPath $taskP -Algorithm SHA256).Hash.ToLower()
 $taskBytes=(Get-Item -LiteralPath $taskP).Length
 if($taskHash -ne $taskRow.sha256 -or $taskBytes -ne $taskRow.bytes){throw ('Frozen input mismatch: '+$taskRow.path)}
 [pscustomobject]@{path=$taskRow.path;bytes=$taskBytes;sha256=$taskHash;matches_frozen=$true}
}
$taskReviews=foreach($taskR in @('R1','R2','R3','R4')){
 $taskDir=Join-Path $taskBase ('final_reviews/'+$taskR)
 $taskArtifacts=foreach($taskName in @('INITIAL_REPORT.md','INITIAL_BINDING.json','READ_SCOPE.json','EXPOSURE.json')){
  $taskP=Join-Path $taskDir $taskName
  [pscustomobject]@{path=('final_reviews/'+$taskR+'/'+$taskName);bytes=(Get-Item -LiteralPath $taskP).Length;sha256=(Get-FileHash -LiteralPath $taskP -Algorithm SHA256).Hash.ToLower()}
 }
 $taskClose=Join-Path $taskBase ('prompt_lineage/FINAL_'+$taskR+'_normal_close001_return.json')
 $taskRet=Get-Content -Raw -LiteralPath $taskClose|ConvertFrom-Json
 if($null -eq $taskRet.previous_status.completed){throw ('Not completed close: '+$taskR)}
 [pscustomobject]@{role=$taskR;artifacts=$taskArtifacts;normal_close=('prompt_lineage/FINAL_'+$taskR+'_normal_close001_return.json');close_sha256=(Get-FileHash -LiteralPath $taskClose -Algorithm SHA256).Hash.ToLower();previous_status='completed';scope='S1-S3/F1-F2 plus source supplement only';carrying_repair=$false}
}
$taskOut=[ordered]@{recorded_utc=[DateTime]::UtcNow.ToString('o');object='final_candidate002';frozen_binding_sha256=(Get-FileHash -LiteralPath (Join-Path $taskPacket 'FROZEN_BINDING.json') -Algorithm SHA256).Hash.ToLower();inputs=$taskInputs;reviews=$taskReviews;full_chain_independent_native_reviews=4;fresh='NOT_SUBMITTED';formalization='NOT_FORMALIZED';S5_scope='Outside these reports';stage_safe_to_pause='NOT_YET; S5 owned author open';hashes_are_not_proof=$true}
$taskTarget=Join-Path $taskBase 'FINAL_REVIEW_BINDING_001.json'
if(Test-Path -LiteralPath $taskTarget){throw 'Preserve existing binding'}
$taskOut|ConvertTo-Json -Depth 10|Set-Content -LiteralPath $taskTarget -Encoding utf8
[pscustomobject]@{frozen_files=$taskInputs.Count;reviewers=$taskReviews.Count;frozen_mismatches=0;all_four_completed_close=$true;binding_sha256=(Get-FileHash -LiteralPath $taskTarget -Algorithm SHA256).Hash.ToLower()}|ConvertTo-Json
