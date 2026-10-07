$ErrorActionPreference='Stop'
$outDir=$PSScriptRoot
$freezePath=Join-Path $outDir 'INITIAL_FREEZE.json'
if(Test-Path -LiteralPath $freezePath){throw 'Initial freeze exists: refusing to replace'}
$names=@('INITIAL_REPORT.md','READ_SCOPE.json','REVIEW_BINDING.json','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','ROLE_RECORD.json','EXACT_CHECKS_ACTUAL_OUTPUT.txt','exact_checks.ps1','RESULT.md','TOOL_STATUS.md')
$binding=@()
foreach($name in $names){
  $p=Join-Path $outDir $name
  $binding+=[ordered]@{path=$name;bytes=(Get-Item -LiteralPath $p).Length;sha256=(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()}
}
$stamp=[DateTime]::UtcNow.ToString('o')
$freeze=[ordered]@{
 stage='C122-BRIDGE-01';role='R3';utc=$stamp
 initial_report_status='FROZEN_INDEPENDENT_BEFORE_PEER_EXPOSURE'
 current_peer_reports_read=$false
 lead_new_math_conclusions_read=$false
 forbidden_interruption_review_read=$false
 external_no_error_opinions_read=$false
 no_carrying_repair_proposal=$true
 primary_source_bytes_unchanged=$true
 files=$binding
}
$freeze|ConvertTo-Json -Depth 8|Set-Content -LiteralPath $freezePath -Encoding utf8
$report=@($binding|Where-Object {$_.path -eq 'INITIAL_REPORT.md'})[0]
$status=[ordered]@{
 role='R3';stage='C122-BRIDGE-01';status='COMPLETED';completed_at_utc=$stamp
 terminal_verdict='CHECKPOINT'
 initial_report_sha256=$report.sha256
 initial_report_frozen=$true
 T1='supported as stated';T2='supported as stated';T3='supported as stated'
 first_unsupported_arrow_in_scope='NONE_IDENTIFIED'
 CB_SC='UNRESOLVED'
 pending_owned_tools=@();pending_owned_requests=@();descendants=@()
 legacy_global_queues='UNKNOWN_UNTOUCHED'
 reviewer_context_closure='LEAD_OWNED_AFTER_COMPLETED_STATUS'
 backend='UNKNOWN';requested_model='gpt-6-astra';requested_effort='max';requested_fork_context=$false
}
$status|ConvertTo-Json -Depth 8|Set-Content -LiteralPath (Join-Path $outDir 'STATUS.json') -Encoding utf8
$hashLines=@()
Get-ChildItem -LiteralPath $outDir -File | Where-Object {$_.Name -ne 'CHECKSUMS.sha256'} | Sort-Object Name | ForEach-Object {
 $hashLines+=((Get-FileHash -LiteralPath $_.FullName -Algorithm SHA256).Hash.ToLower()+'  '+$_.Name)
}
$hashLines|Set-Content -LiteralPath (Join-Path $outDir 'CHECKSUMS.sha256') -Encoding utf8
$status|ConvertTo-Json -Depth 8
