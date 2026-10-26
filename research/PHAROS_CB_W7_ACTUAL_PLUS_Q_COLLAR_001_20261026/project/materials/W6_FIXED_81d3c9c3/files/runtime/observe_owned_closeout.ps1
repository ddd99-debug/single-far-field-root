$ErrorActionPreference='Stop'
$activationRoot=Split-Path -Parent $PSScriptRoot
$records=@()
foreach($role in @('author_001','author_002','review_001')) {
  $roleRoot=Join-Path $PSScriptRoot $role
  $start=Get-Content -LiteralPath (Join-Path $roleRoot 'PROCESS_START.json') -Raw | ConvertFrom-Json
  $returned=Get-Content -LiteralPath (Join-Path $roleRoot 'RETURN.json') -Raw | ConvertFrom-Json
  $closed=Get-Content -LiteralPath (Join-Path $roleRoot 'CLOSE.json') -Raw | ConvertFrom-Json
  if($returned.turn.status -ne 'completed' -or -not $closed.native_return_observed -or $closed.native_exit -ne 0) {throw "Role not cleanly completed: $role"}
  $processChecks=@()
  foreach($kind in @('controller_pid','native_pid')) {
    $ownedPid=[int]$start.$kind
    $observed=Get-CimInstance Win32_Process -Filter "ProcessId=$ownedPid" -ErrorAction Stop
    if($null -eq $observed) {
      $processChecks += [ordered]@{kind=$kind;pid=$ownedPid;present=$false;status='ABSENT'}
    } else {
      $ownsCommand=([string]$observed.CommandLine).Contains('RETHLAS_CB_W6_FROZEN_SOURCE_HALVING_001_20261026')
      $processChecks += [ordered]@{kind=$kind;pid=$ownedPid;present=$true;owned_activation_command=$ownsCommand;creation_utc=$observed.CreationDate.ToUniversalTime().ToString('o');status= if($ownsCommand){'OWNED_STILL_PRESENT'}else{'PID_REUSED_OR_OTHER_OWNER_NOT_TOUCHED'}}
      if($ownsCommand){throw "Owned process still present; do not publish a zero-inflight receipt: $role/$kind"}
    }
  }
  $records += [ordered]@{role=$role;thread_id=$closed.thread_id;turn_id=$closed.turn_id;return_status=$returned.turn.status;return_at=$returned.at;native_exit=$closed.native_exit;closed_at=$closed.at;job_kill_on_owner_exit=$start.kill_on_owner_exit_job;processes=$processChecks}
}
$result=[ordered]@{observed_at=(Get-Date).ToUniversalTime().ToString('o');activation_id='RETHLAS_CB_W6_FROZEN_SOURCE_HALVING_001_20261026_20261026T054855Z';scope='Only this activation registered process IDs; other projects neither stopped nor managed';roles=$records;author_inflight=0;public_review_inflight=0;native_registered_verification_inflight=0;owned_watch_created=$false;owned_processes_stopped_by_force=$false;own_job_objects_closed_on_controller_exit=$true;no_new_dispatch=$true}
$result | ConvertTo-Json -Depth 12 | Set-Content -LiteralPath (Join-Path $PSScriptRoot 'OWNED_TERMINATION_READBACK.json') -Encoding utf8
$result | ConvertTo-Json -Depth 12
