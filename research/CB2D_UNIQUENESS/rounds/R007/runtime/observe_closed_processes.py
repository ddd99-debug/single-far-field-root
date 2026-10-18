"""Read-only post-close observation, limited to this round's registered identities."""
from publication import *
import os,time
assert (R/'WATCHDOG_FINISHED.json').exists()
assert json.loads((R/'DISPATCH_GATE.json').read_text(encoding='utf-8'))['status']=='CLOSED'
root_ps=str(ROOT).replace("'","''")
own_exclusions=[os.getpid(),os.getppid()]
owned=[]
for p in sorted((R/'owned').glob('*.json')):
 owned.append(json.loads(p.read_text(encoding='utf-8')))
stdio=[]
for p in sorted(R.rglob('PROCESS.json')):
 if p.parent.name!='production_goal_rpc' and not p.parent.name.startswith('pause_retry_'):continue
 started=json.loads(p.read_text(encoding='utf-8'));stop=p.parent/'STOP.json'
 assert stop.exists(),('Owned stdio close not yet recorded',p)
 stdio.append({'process_record':p.relative_to(ROOT).as_posix(),'process':started,'stop':json.loads(stop.read_text(encoding='utf-8'))})
ids=sorted({x['pid'] for x in owned}|{x['process']['pid'] for x in stdio})
ps=r"""$root='%s'; $excluded=@(%s)+@($PID); $ids=@(%s)
$all=@(Get-CimInstance Win32_Process)
$matches=@($all | Where-Object { $_.ProcessId -notin $excluded -and $_.CommandLine -and $_.CommandLine.Replace('/','\').IndexOf($root,[StringComparison]::OrdinalIgnoreCase) -ge 0 } | ForEach-Object { [pscustomobject]@{pid=$_.ProcessId;parent=$_.ParentProcessId;command=$_.CommandLine;created=$_.CreationDate.ToUniversalTime().ToString('o')} })
$observed=@(foreach($id in $ids){$p=$all | Where-Object ProcessId -eq $id; if($p){[pscustomobject]@{pid=$id;present=$true;created=$p.CreationDate.ToUniversalTime().ToString('o')}}else{[pscustomobject]@{pid=$id;present=$false}}})
[pscustomobject]@{r007_command_matches=$matches;registered_pid_observations=$observed} | ConvertTo-Json -Depth 8 -Compress
"""%(root_ps,','.join(map(str,own_exclusions)),','.join(map(str,ids)))
attempts=[]
for attempt in range(8):
 q=subprocess.run(['powershell','-NoProfile','-Command',ps],capture_output=True,timeout=15,creationflags=subprocess.CREATE_NO_WINDOW)
 q.check_returncode();obs=json.loads(q.stdout.decode('utf-8-sig'));attempts.append({'at_utc':now(),**obs})
 if not obs['r007_command_matches']:break
 time.sleep(2)
receipt={'at_utc':now(),'scope':'Read-only CIM observation of exact R007 command paths and registered PIDs; this delivery observer and its parent/query process excluded.',
 'attempts':attempts,'stdio_close_receipts':stdio,'process_kills_performed':False,'other_project_actions':[],
 'no_remaining_R007_command_matches':not attempts[-1]['r007_command_matches'],
 'pid_reuse_rule':'A present registered PID with changed creation time does not identify the former owned process; no action against it.'}
target=R/'POST_CLOSE_PROCESS_OBSERVATION.json';assert not target.exists();put(target,receipt)
assert receipt['no_remaining_R007_command_matches'],receipt
print(json.dumps({'remaining_R007_processes':0,'owned_stdio_close_receipts':len(stdio)}))
