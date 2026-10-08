$ErrorActionPreference='Stop'
$taskBase=(Resolve-Path 'results/c018_topology/T033').Path
$taskLineage=Join-Path $taskBase 'prompt_lineage'
$taskRows=@()
foreach($taskFile in (Get-ChildItem -LiteralPath $taskLineage -File | Where-Object {$_.Name -match 'spawn.*return.*\.json$'} | Sort-Object Name)) {
  $taskJ=Get-Content -Raw -LiteralPath $taskFile.FullName | ConvertFrom-Json
  $taskReturn=$taskJ
  if($taskJ.actual_return){$taskReturn=$taskJ.actual_return}
  $taskPrefix=($taskFile.Name -replace '_spawn.*$','')
  $taskClose=@(Get-ChildItem -LiteralPath $taskLineage -File | Where-Object {$_.Name -like ($taskPrefix+'_normal_close*_return.json')})
  $taskCloseStatus='NO_CURRENT_CLOSE_RECEIPT'
  if($taskClose.Count -gt 0) {
    $taskCJ=Get-Content -Raw -LiteralPath $taskClose[-1].FullName | ConvertFrom-Json
    if($taskCJ.actual_return){$taskCJ=$taskCJ.actual_return}
    $taskCloseStatus=$taskCJ.previous_status
  }
  $taskRows += [ordered]@{role=$taskPrefix;agent_id=$taskReturn.agent_id;nickname=$taskReturn.nickname;spawn_receipt=('prompt_lineage/'+$taskFile.Name);receipt_sha256=(Get-FileHash -LiteralPath $taskFile.FullName -Algorithm SHA256).Hash.ToLower();close_receipts=@($taskClose | ForEach-Object {'prompt_lineage/'+$_.Name});previous_status_at_close=$taskCloseStatus;missing_full_spawn_return=($taskFile.Name -eq 'B_spawn_return_recovery001.json')}
}
$taskOut=[ordered]@{created_utc=[DateTime]::UtcNow.ToString('o');scope='Actual saved spawn/normal-close receipts; no hidden backend request count';unique_child_count=$taskRows.Count;rows=$taskRows;pending_cold_role='R4 planned but not issued at this snapshot';backend='UNKNOWN';global_queue='UNKNOWN';legacy34478='UNKNOWN_UNTOUCHED';main='same original lead; not a new child';note='Null ID from an unexpected receipt wrapper must be resolved from actual receipt, not invented. B full native return remains MISSING.'}
$taskOut | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $taskBase 'TASK_TO_RESULT_RECEIPTS_001.json') -Encoding utf8
$taskRows | Select-Object role,agent_id,previous_status_at_close | ConvertTo-Json -Depth 5
