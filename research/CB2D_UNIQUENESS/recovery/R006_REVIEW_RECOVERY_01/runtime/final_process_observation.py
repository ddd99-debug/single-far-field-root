"""Observe only recovery-owned process identities after independent closure."""
from pathlib import Path
import json,subprocess,datetime,os
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
assert (R/'WATCHDOG_FINISHED.json').exists(),'Independent close has not returned'
assert (R/'production_goal_rpc/STOP.json').exists(),'Owned control client has not exited'
known=[]
for p in (R/'owned').glob('*.json'):
 e=json.loads(p.read_text(encoding='utf-8'));known.append({'source':str(p),'pid':e['pid']})
for role in ['main','checker','adjudication']:
 p=R/role/'PROCESS.json'
 if p.exists():e=json.loads(p.read_text(encoding='utf-8'));known.append({'source':str(p),'pid':e['pid']})
for p in [R/'WATCHDOG_ARMED.json',R/'production_goal_rpc/PROCESS.json']:
 e=json.loads(p.read_text(encoding='utf-8'));known.append({'source':str(p),'pid':e['pid']})
ids=','.join(str(e['pid']) for e in known)
root_literal=str(ROOT).replace("'","''")
script="@(Get-CimInstance Win32_Process | Where-Object { ($_.ProcessId -in @("+ids+")) -or (($_.Name -in @('codex.exe','python.exe','pythonw.exe','node.exe')) -and $_.CommandLine -and $_.CommandLine.Contains('"+root_literal+"')) } | Select-Object ProcessId,ParentProcessId,Name,CommandLine,@{n='CreatedUtc';e={$_.CreationDate.ToUniversalTime().ToString('o')}}) | ConvertTo-Json -Depth 3 -Compress"
r=subprocess.run(['powershell','-NoProfile','-Command',script],capture_output=True,timeout=20)
assert r.returncode==0
all_processes=json.loads(r.stdout.decode('utf-8-sig'))
if isinstance(all_processes,dict):all_processes=[all_processes]
if all_processes is None:all_processes=[]
by_id={e['ProcessId']:e for e in all_processes}
observations=[dict(k,present=k['pid'] in by_id,observation=by_id.get(k['pid'])) for k in known]
models={'codex.exe','python.exe','pythonw.exe','node.exe'}
observer_chain=[];cursor=os.getpid()
while cursor in by_id:
 e=by_id[cursor]
 if e['Name'].lower() not in {'python.exe','pythonw.exe'} or str(Path(__file__).resolve()).lower() not in (e.get('CommandLine') or '').lower():break
 observer_chain.append(e);cursor=e['ParentProcessId']
excluded={e['ProcessId'] for e in observer_chain}
assert os.getpid() in excluded,'The observing process was not independently located'
matches=[e for e in all_processes if e['ProcessId'] not in excluded and e['Name'].lower() in models and str(ROOT).lower() in (e.get('CommandLine') or '').lower()]
report={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'known_identities':observations,'recovery_path_model_or_service_matches':matches,'observing_python_pid_excluded':os.getpid(),'verified_observer_ancestry_excluded':observer_chain,'any_known_pid_present':any(e['present'] for e in observations),'no_recovery_models_or_services':not matches and not any(e['present'] for e in observations),'other_project_processes_modified':False,'scope':'Read-only Windows process observation; exclude only this exact audit script and its verified Python launcher ancestry. No provider-side cancellation attestation.'}
(ROOT/'delivery/FINAL_PROCESS_OBSERVATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'known':len(known),'remaining_known_pids':sum(e['present'] for e in observations),'path_matches':len(matches),'no_recovery_models_or_services':report['no_recovery_models_or_services']}))
