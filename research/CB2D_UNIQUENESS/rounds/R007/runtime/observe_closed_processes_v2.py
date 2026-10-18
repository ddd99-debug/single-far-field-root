"""Correct only the observer-ancestor false positive; preserve the first raw observation."""
from publication import *
import os
first_path=R/'POST_CLOSE_PROCESS_OBSERVATION.json'
first=json.loads(first_path.read_text(encoding='utf-8'))
assert all(not p['present'] for a in first['attempts'] for p in a['registered_pid_observations'])
assert all('observe_closed_processes.py' in p['command'] for a in first['attempts'] for p in a['r007_command_matches'])
assert json.loads((R/'DISPATCH_GATE.json').read_text(encoding='utf-8'))['status']=='CLOSED'
assert json.loads((R/'DEADLINE_GOAL_PAUSE_READBACK.json').read_text(encoding='utf-8'))['readback']['goal']['status']=='paused'
owned=[json.loads(p.read_text(encoding='utf-8')) for p in sorted((R/'owned').glob('*.json'))]
ids=sorted({x['pid'] for x in owned}|{x['process']['pid'] for x in first['stdio_close_receipts']})
ps=r"""$root='%s'; $observerPid=%s; $ids=@(%s)
$all=@(Get-CimInstance Win32_Process); $byId=@{}
foreach($proc in $all){$byId[[uint32]$proc.ProcessId]=$proc}
$excluded=@($PID); $walk=[uint32]$observerPid
for($step=0;$step -lt 16 -and $walk -ne 0;$step++){
 if($walk -in $excluded){break}; $excluded+=@($walk)
 $entry=$byId[$walk]; if($null -eq $entry){break}; $walk=[uint32]$entry.ParentProcessId
}
$matches=@($all | Where-Object { $_.ProcessId -notin $excluded -and $_.CommandLine -and $_.CommandLine.Replace('/','\').IndexOf($root,[StringComparison]::OrdinalIgnoreCase) -ge 0 } | ForEach-Object { [pscustomobject]@{pid=$_.ProcessId;parent=$_.ParentProcessId;command=$_.CommandLine;created=$_.CreationDate.ToUniversalTime().ToString('o')} })
$observed=@(foreach($id in $ids){$p=$byId[[uint32]$id]; if($p){[pscustomobject]@{pid=$id;present=$true;created=$p.CreationDate.ToUniversalTime().ToString('o')}}else{[pscustomobject]@{pid=$id;present=$false}}})
[pscustomobject]@{excluded_observer_ancestor_ids=$excluded;r007_command_matches=$matches;registered_pid_observations=$observed} | ConvertTo-Json -Depth 8 -Compress
"""%(str(ROOT).replace("'","''"),os.getpid(),','.join(map(str,ids)))
q=subprocess.run(['powershell','-NoProfile','-Command',ps],capture_output=True,timeout=15,creationflags=subprocess.CREATE_NO_WINDOW)
q.check_returncode();obs=json.loads(q.stdout.decode('utf-8-sig'))
by_pid={x['pid']:x for x in obs['registered_pid_observations']}
live=[x for x in owned if by_pid[x['pid']]['present'] and by_pid[x['pid']].get('created')==x['created']]
result={'at_utc':now(),'first_raw_observation_preserved':True,'first_raw_sha256':hashlib.sha256(first_path.read_bytes()).hexdigest(),
 'correction':'The first read-only observer counted its own grandparent delivery PowerShell. Its exact command is preserved; every registered PID was absent in all eight first observations. This observation excludes the CIM-identified current observer ancestor chain, not arbitrary matching processes.',
 'observation':obs,'live_registered_owned_identities':live,'process_kills_performed':False,'goal_mutations_performed':False,
 'no_remaining_R007_command_matches':not obs['r007_command_matches'],'no_live_registered_owned_identity':not live,
 'other_project_actions':[]}
target=R/'POST_CLOSE_PROCESS_OBSERVATION_002.json';assert not target.exists();put(target,result)
assert result['no_remaining_R007_command_matches'] and result['no_live_registered_owned_identity']
print(json.dumps({'remaining_R007_processes':0,'registered_owned_live':0,'first_observer_false_positive_preserved':True}))
