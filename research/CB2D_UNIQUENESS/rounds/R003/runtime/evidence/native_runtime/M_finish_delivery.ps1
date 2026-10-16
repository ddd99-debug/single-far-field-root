$ErrorActionPreference='Stop'
$taskRoot=(Get-Location).Path
if(-not $taskRoot.Replace('\','/').EndsWith('/rounds/R003/runtime/native/generation')){throw 'wrong workspace'}
$pre='results/cb2d/CB2D-R001-20261016/';$utf=[Text.UTF8Encoding]::new($false);$nl=[string][char]10
function Hash-F($p){(Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLowerInvariant()}
function Json-F($p,$o){[IO.File]::WriteAllText($p,($o|ConvertTo-Json -Depth 30),$utf)}
$agents=@([ordered]@{agent_name='/root';agent_status='running'})
foreach($pair in @(@('/root/r003_a','runtime/A_RELEASE_FINAL_RETURN.json'),@('/root/r003_b','runtime/B_RELEASE_FINAL_RETURN.json'),@('/root/r003_r2','runtime/R2_RELEASE_FINAL_RETURN.json'),@('/root/r003_r3','runtime/R3_RELEASE_FINAL_RETURN.json'))){
 $ret=Get-Content $pair[1] -Raw|ConvertFrom-Json
 $agents+=,[ordered]@{agent_name=$pair[0];agent_status=$ret.previous_status}
}
# This is the exact visible list_agents return serialized using the same completed text
# already captured from the actual interface returns; it is not a new provider receipt.
Json-F 'runtime/FINAL_LIVE_ROLE_OBSERVATION.json' ([ordered]@{agents=$agents})
$stop=[ordered]@{
 recorded_at_utc=[DateTime]::UtcNow.ToString('o')
 RUN_ID='01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'
 round='R003'
 T0='2026-10-16T11:20:10Z';HARD_END='2026-10-16T15:20:10Z'
 last_actual_role_tool='collaboration.list_agents'
 final_actual_observation='runtime/FINAL_LIVE_ROLE_OBSERVATION.json'
 observed_active_R003_children=0
 observed_main_phase='delivery only; research and model review stopped'
 release_returns=@('runtime/A_RELEASE_RETURN.json','runtime/A_RELEASE_FINAL_RETURN.json','runtime/B_RELEASE_RETURN.json','runtime/B_RELEASE_FINAL_RETURN.json','runtime/C_RELEASE_RETURN.json','runtime/R1_RELEASE_RETURN.json','runtime/R2_RELEASE_INITIAL_RETURN.json','runtime/R2_RELEASE_FINAL_RETURN.json','runtime/R3_RELEASE_FINAL_RETURN.json')
 lifecycle_note='interrupt_agent returned already-completed statuses; completed children are inactive. Earlier C/R1 were released and are absent from the final live-tree listing.'
 provider_cancellation='UNKNOWN'
 goal_pause='NOT_PERFORMED_BY_MAIN; supervisor owns actual Goal interface'
 publication='NOT_PERFORMED_BY_MAIN; supervisor owns Git and fixed-byte remote readback'
 no_automatic_next_round=$true
}
Json-F 'runtime/STOP_EVIDENCE.json' $stop
Json-F ($pre+'evidence/STOP_EVIDENCE.json') $stop
[IO.File]::WriteAllBytes(($pre+'evidence/FINAL_LIVE_ROLE_OBSERVATION.json'),[IO.File]::ReadAllBytes('runtime/FINAL_LIVE_ROLE_OBSERVATION.json'))
# Verify preserved source bytes and target at the final checkpoint.
$bi=Get-Content 'data/cb2d/CB2D-R001-20261016.refs/BASELINE_INDEX.json' -Raw|ConvertFrom-Json
$baseChecks=@()
foreach($f in $bi.files){
 $ok=(Hash-F $f.local_reference)-eq$f.sha256 -and (Get-Item -LiteralPath $f.local_reference).Length-eq$f.bytes
 $baseChecks+=,[ordered]@{path=$f.local_reference;sha256=$f.sha256;passed=$ok}
 if(-not$ok){throw "baseline changed $($f.local_reference)"}
}
$targetHash=Hash-F 'data/cb2d/CB2D-R001-20261016.md'
if($targetHash-ne'6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'){throw 'target changed'}
# Parent pre-dispatch files and actual-return file mapping.
$ledger=Get-Content 'runtime/DISPATCH_LEDGER.jsonl'|ForEach-Object{$_|ConvertFrom-Json}
$receiptMap=@{1='A_SPAWN_RETURN.json';2='B_SPAWN_RETURN.json';3='C_SPAWN_RETURN.json';8='R1_SPAWN_RETURN.json';12='R2_SPAWN_RETURN.json'}
$dispatchChecks=@()
foreach($d in $ledger){
 $num=[int]([regex]::Match($d.prompt_path,'dispatch_(\d+)').Groups[1].Value)
 $receipt=if($receiptMap.ContainsKey($num)){'runtime/'+$receiptMap[$num]}else{'runtime/M_DISPATCH_'+$num.ToString('000')+'_RETURN.json'}
 $hashOk=(Hash-F $d.prompt_path)-eq$d.sha256
 $exists=Test-Path -LiteralPath $receipt
 $dispatchChecks+=,[ordered]@{path=$d.prompt_path;hash_matches=$hashOk;return_path=$receipt;return_exists=$exists;note=if($num-eq4){'Known terminal-LF transmission difference; exact visible difference note preserved'}else{'File integrity only; not a claimed hidden provider receipt'}}
 if(-not$hashOk -or -not$exists){throw "dispatch evidence incomplete $num"}
}
# Recheck immutable final-source files and independent report freezes.
$mf=Get-Content ($pre+'PROOF_MANIFEST.json') -Raw|ConvertFrom-Json
if((Hash-F ($pre+'PROOF.md'))-ne$mf.compiled_sha256){throw 'compiled hash mismatch'}
$compiled=[IO.File]::ReadAllBytes(($pre+'PROOF.md'))
foreach($p in $mf.parts){
 if((Hash-F $p.path)-ne$p.sha256){throw "proof source changed $($p.path)"}
 $seg=[byte[]]::new($p.bytes);[Buffer]::BlockCopy($compiled,[int]$p.offset,$seg,0,[int]$p.bytes)
 $sh=([BitConverter]::ToString([Security.Cryptography.SHA256]::HashData($seg))).Replace('-','').ToLowerInvariant()
 if($sh-ne$p.sha256){throw 'exact part mismatch'}
}
$reviewChecks=@()
foreach($lane in @('R2','R3')){
 $dir=$pre+'reviews/final_source_scope/'+$lane+'/'
 $fr=Get-Content ($dir+'FIRST_REPORT_FREEZE.json') -Raw|ConvertFrom-Json
 $ok=(Hash-F ($dir+'FIRST_REPORT.md'))-eq$fr.sha256
 $reviewChecks+=,[ordered]@{role=$lane;sha256=$fr.sha256;passed=$ok;frozen_utc=$fr.utc}
 if(-not$ok){throw 'frozen report changed'}
}
# Role checksums are audit evidence; never rewrite a child's checksum file.
$roleChecks=@()
foreach($file in (Get-ChildItem -LiteralPath ($pre+'lanes'),($pre+'reviews') -Recurse -File | Where-Object {$_.Name -like '*CHECKSUMS.sha256'})){
 foreach($line in (Get-Content -LiteralPath $file.FullName)){
  if($line-match '^([0-9a-fA-F]{64})\s+(.+)$'){
   $expected=$Matches[1].ToLowerInvariant();$path=$Matches[2].Replace('\','/')
   $ok=(Test-Path -LiteralPath $path) -and ((Hash-F $path)-eq$expected)
   $roleChecks+=,[ordered]@{checksum_file=$file.FullName.Substring($taskRoot.Length+1).Replace('\','/');path=$path;passed=$ok}
  }
 }
}
$invalid=@($roleChecks|Where-Object{-not$_.passed})
$validation=[ordered]@{utc=[DateTime]::UtcNow.ToString('o');original_target_sha256=$targetHash;baseline_preserved=$true;baseline_files=$baseChecks.Count;baseline_checks=$baseChecks;proof_parts_exact=$true;proof_parts=$mf.parts.Count;proof_sha256=$mf.compiled_sha256;dispatch_checks=$dispatchChecks;final_review_checks=$reviewChecks;role_checksum_checks=$roleChecks;role_checksum_mismatches=$invalid.Count}
Json-F 'runtime/FINAL_VALIDATION.json' $validation
Json-F ($pre+'evidence/FINAL_VALIDATION.json') $validation
$state=Get-Content ($pre+'STATE_DELTA.json') -Raw|ConvertFrom-Json
$state.provenance_limits+=@('Transient root placeholder was created and removed in one earlier call; runtime/M_TRANSIENT_WRITE_NOTE.json preserves this boundary incident','Earlier B release return file serialized literal escapes; preserved unchanged. Fresh final actual return is B_RELEASE_FINAL_RETURN.json.')
$state|Add-Member -NotePropertyName stopped_at_utc -NotePropertyValue $stop.recorded_at_utc
$state|Add-Member -NotePropertyName observed_active_R003_children -NotePropertyValue 0
Json-F ($pre+'STATE_DELTA.json') $state
$status=[ordered]@{updated_at_utc=[DateTime]::UtcNow.ToString('o');round='R003';RUN_ID=$stop.RUN_ID;T0=$stop.T0;HARD_END=$stop.HARD_END;phase='CHECKPOINT frozen; delivery finalization only';active_roles=@('M_delivery');active_R003_children=0;current_formula='D=2pi lim E[L N^2/(L^2+N^2)]; compact unbounded actual R accumulates only at nonisolated joint source zeros';first_open_arrow=$state.first_open_arrow;next_synthesis='None scheduled; no automatic R004';whole_target_verifier='NOT_COVERED';provider_cancellation='UNKNOWN';supervisor_handoff='Pause same Goal and publish R003-only fixed-byte archive after main exits'}
Json-F 'runtime/STATUS.json' $status
$notice=Get-Content 'runtime/SUPERVISOR_NOTICES.md' -Raw
$supervisorState=[ordered]@{read_at_utc=[DateTime]::UtcNow.ToString('o');path='runtime/SUPERVISOR_NOTICES.md';sha256=Hash-F 'runtime/SUPERVISOR_NOTICES.md';last_notice='SUP011 actual endpoint-jet probe executed as M009';new_input_pending=$false}
Json-F ($pre+'evidence/SUPERVISOR_NOTICE_CHECK.json') $supervisorState
# Preserve operational mistakes as mistakes.
$events=[ordered]@{scope='delivery tooling only, no mathematical computation';python_attempt=[ordered]@{chunk_id='bbab08';wall_time_seconds=0.2770893;exit_code=1;original_token_count=0;output='';command='python runtime/M_assemble_delivery.py';note='WindowsApps alias did not run; no artifact claimed from it'};javascript_attempt=[ordered]@{status='Script failed';message="SyntaxError: Unexpected identifier 'n'";effect='No tool was called by that failed parse'};successful_fallback='runtime/M_assemble_delivery.ps1 and M_reassemble_proof.ps1; exact part hashes checked'}
Json-F 'runtime/M_DELIVERY_TOOL_EVENTS.json' $events
Write-Output (($validation|Select-Object utc,baseline_files,proof_parts,proof_sha256,role_checksum_mismatches)|ConvertTo-Json)

