$ErrorActionPreference='Stop'
$a=Split-Path -Parent $PSScriptRoot
$contract=Get-Content -LiteralPath (Join-Path $a 'RUN_CONTRACT.json') -Raw|ConvertFrom-Json
$rows=@()
foreach($role in 'author_001','author_002','review_001'){
  $base=Join-Path $a "runtime/$role"
  $launch=Get-Content -LiteralPath (Join-Path $a "runtime/LAUNCH_$role.json") -Raw|ConvertFrom-Json
  $start=Get-Content -LiteralPath (Join-Path $base 'PROCESS_START.json') -Raw|ConvertFrom-Json
  $ret=Get-Content -LiteralPath (Join-Path $base 'RETURN.json') -Raw|ConvertFrom-Json
  $close=Get-Content -LiteralPath (Join-Path $base 'CLOSE.json') -Raw|ConvertFrom-Json
  $checks=@()
  foreach($item in @(@{kind='controller';pid=$launch.controller_pid;at=$launch.creation_time},@{kind='native';pid=$start.native_pid;at=$start.at})){
    $proc=Get-Process -Id $item.pid -ErrorAction SilentlyContinue
    $same=$false
    if($null -ne $proc){
      $same=([Math]::Abs(($proc.StartTime.ToUniversalTime()-[DateTime]::Parse($item.at).ToUniversalTime()).TotalSeconds)-lt 5)
    }
    $checks+=@{kind=$item.kind;pid=$item.pid;pid_present=($null-ne $proc);matching_owned_process_alive=$same;foreign_pid_reuse=($null-ne $proc -and -not $same)}
  }
  $inflight=($ret.turn.status -ne 'completed' -or -not $close.native_return_observed -or $close.native_exit -ne 0 -or @($checks|Where-Object {$_.matching_owned_process_alive}).Count -gt 0)
  $rows+=@{role=$role;thread_id=$close.thread_id;turn_id=$close.turn_id;return_status=$ret.turn.status;native_exit=$close.native_exit;process_checks=$checks;inflight=$inflight}
}
$out=[ordered]@{at=[DateTime]::UtcNow.ToString('o');activation_id=$contract.activation_id;method='Read exact owned launch and return identities; inspect only their PIDs; no termination command';roles=$rows;author_inflight=@($rows|Where-Object {$_.role -like 'author_*' -and $_.inflight}).Count;public_review_inflight=@($rows|Where-Object {$_.role -eq 'review_001' -and $_.inflight}).Count;native_registered_verification_inflight=0;watch_created=$false;other_projects_touched=$false;new_research_dispatch_closed=$true}
$out|ConvertTo-Json -Depth 12|Set-Content -LiteralPath (Join-Path $a 'runtime/OWNED_TERMINATION_READBACK.json') -Encoding utf8NoBOM
$out|ConvertTo-Json -Depth 12
if($out.author_inflight -ne 0 -or $out.public_review_inflight -ne 0){throw 'Owned work is not confirmed closed; no false zero-inflight receipt'}
