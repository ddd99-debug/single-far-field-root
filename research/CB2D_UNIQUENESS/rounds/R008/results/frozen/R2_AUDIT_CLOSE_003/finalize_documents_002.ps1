$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$base=Join-Path $root 'results/R008_R2'
$utf8=New-Object System.Text.UTF8Encoding($false)
function Hash([string]$p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
function WriteNew([string]$name,[string]$s){
 $b=$utf8.GetBytes($s)
 $f=[IO.File]::Open((Join-Path $base $name),[IO.FileMode]::CreateNew,[IO.FileAccess]::Write,[IO.FileShare]::Read)
 try{$f.Write($b,0,$b.Length)}finally{$f.Dispose()}
}
$old=Get-Content -LiteralPath (Join-Path $base 'BINDING_001.json') -Raw | ConvertFrom-Json
$check=Get-Content -LiteralPath (Join-Path $base 'RESUMPTION_CHECK_002.json') -Raw | ConvertFrom-Json
if(-not $check.all_checks_pass){throw 'Prerequisite delivery check failed'}
WriteNew 'ADDENDUM_002.md' ([IO.File]::ReadAllText((Join-Path $base 'ADDENDUM_READY_002.md')))
$binding=[ordered]@{
 id='R008_R2_ADDENDUM_002';kind='Administrative delivery correction only';role='R2';RH_MODE='AUDIT_RH'
 created_utc=[DateTime]::UtcNow.ToString('o');evidence_level='AUDIT_FINDING_ONLY';terminal_verdict='CHECKPOINT'
 activation_id=$old.activation_id;T0_utc=$old.T0_utc;HARD_END_utc=$old.HARD_END_utc
 native_R2_context_reported_by_user='01a151df-3308-7fa1-9114-e63c7c7387a2'
 original_freeze_utc=$old.frozen_utc
 original_binding_sha256=Hash (Join-Path $base 'BINDING_001.json')
 original_first_report_sha256=Hash (Join-Path $base 'FIRST_REPORT_001.md')
 original_scope_sha256=Hash (Join-Path $base 'REVIEW_SCOPE_001.md')
 original_read_ledger_sha256=Hash (Join-Path $base 'READ_LEDGER_001.json')
 target_sha256=Hash (Join-Path $root $old.frozen_target)
 resumption_authorization_sha256=Hash (Join-Path $root 'input/RESUMPTION_AUTHORIZATION_001.md')
 addendum_sha256=Hash (Join-Path $base 'ADDENDUM_002.md')
 resumption_check_sha256=Hash (Join-Path $base 'RESUMPTION_CHECK_002.json')
 interruption_basis='User-reported cross-chat control event; not independently queried through Goal/service'
 original_completion_backdated=$false;old_files_overwritten=$false
 mathematical_finding_changed=$false;new_mathematical_object=$false;accepted_math_repairs=@()
 actual_delta='Correct premature checksum/delivery completion wording; complete delivery now'
 requested_model='gpt-6-astra';requested_reasoning_effort='ultra';backend_identity='UNKNOWN'
 M='UNPROVED';N2='UNPROVED';X2='NOT_COVERED';original_problem='UNPROVED';round_closed=$false
}
if($binding.original_first_report_sha256 -ne $old.first_report_sha256 -or $binding.target_sha256 -ne $old.frozen_target_sha256){throw 'Frozen binding mismatch'}
WriteNew 'BINDING_002.json' ($binding|ConvertTo-Json -Depth 12)
$state=[ordered]@{
 role='R2';RH_MODE='AUDIT_RH';status='CHECKPOINT';evidence_level='AUDIT_FINDING_ONLY'
 created_utc=[DateTime]::UtcNow.ToString('o');activation_id=$old.activation_id
 original_first_report_frozen=$true;original_bytes_preserved=$true;mathematical_audit_complete=$true
 administrative_completion_requires='Actual DELIVERY_CHECK_002 pass and CHECKSUMS.sha256 generation; see manifest timestamp'
 original_STATE_DELTA_completion_corrected='Prior bounded_audit_done did not establish that missing checksums existed'
 new_mathematical_audit=$false;new_author_or_reviewer_input=$false;accepted_math_repairs=@()
 first_open_arrow=$old.first_open_arrow
 M='UNPROVED';N2='UNPROVED';X2='NOT_COVERED';original_problem='UNPROVED'
 external_service_correct=$null;lean_certificate=$null;round_closed=$false
 canonical_control_modified=$false;goal_or_git_called=$false
}
WriteNew 'STATE_DELTA_002.json' ($state|ConvertTo-Json -Depth 12)
foreach($n in @('ADDENDUM_002.md','BINDING_002.json','RESULT_002.md','STATE_DELTA_002.json')){
 (Get-Item -LiteralPath (Join-Path $base $n)).IsReadOnly=$true
}
[ordered]@{created_utc=$binding.created_utc;addendum_sha256=$binding.addendum_sha256;binding_sha256=Hash (Join-Path $base 'BINDING_002.json');original_report_preserved=$true;mathematical_change=$false}|ConvertTo-Json
