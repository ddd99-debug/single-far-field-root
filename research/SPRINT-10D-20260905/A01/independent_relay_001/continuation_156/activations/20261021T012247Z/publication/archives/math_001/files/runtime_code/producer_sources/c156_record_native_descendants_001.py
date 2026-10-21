from pathlib import Path
from datetime import datetime,timezone
import subprocess,json,sys,os
A=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_156/activations/20261021T012247Z');R=A/'runtime'
sys.path.insert(0,str(R));from hard_stop_watchdog import process_time
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
role=next(r for r in reg['roles'] if r['role']=='verifier_review_001')
assert role['state']=='active' and reg['native_verifications_inflight']==1
root=role['owned_processes'][0];assert process_time(root['pid'])==root['creation_time_100ns']
cmd=['powershell','-NoProfile','-Command','Get-CimInstance Win32_Process | Select-Object ProcessId,ParentProcessId,Name | ConvertTo-Json -Compress']
raw=subprocess.check_output(cmd,encoding='utf8',creationflags=subprocess.CREATE_NO_WINDOW)
all_rows=json.loads(raw);owned_ids={root['pid']};chosen=[]
while True:
 new=[p for p in all_rows if p['ParentProcessId'] in owned_ids and p['ProcessId'] not in owned_ids]
 if not new:break
 for p in new:
  birth=process_time(p['ProcessId'])
  if birth and birth>=root['creation_time_100ns']:
   owned_ids.add(p['ProcessId']);chosen.append({'pid':p['ProcessId'],'parent_pid':p['ParentProcessId'],
     'creation_time_100ns':birth,'kind':'observed_owned_native_descendant','image_name':p['Name'],
     'ownership_basis':'Live ancestry rooted at identity-matched C156 native wrapper; command lines not collected.'})
  else:all_rows.remove(p)
reg2=json.loads((R/'ROLE_REGISTRY.json').read_bytes())
role2=next(r for r in reg2['roles'] if r.get('native_run_id')==role['native_run_id'])
assert role2['state']=='active'
known={(p['pid'],p['creation_time_100ns']) for p in role2['owned_processes']}
role2['owned_processes'] += [p for p in chosen if (p['pid'],p['creation_time_100ns']) not in known]
temp=R/'ROLE_REGISTRY.json.tmp';temp.write_text(json.dumps(reg2,indent=2)+'\n',encoding='utf8');os.replace(temp,R/'ROLE_REGISTRY.json')
out={'at':datetime.now(timezone.utc).isoformat(),'activation_id':reg2['activation_id'],'native_run_id':role['native_run_id'],
 'root_identity':root,'observed_descendants':chosen,'outside_tree_collected':False,'processes_stopped':False,
 'provider_internal_requests':'UNKNOWN','model_role_count_not_inferred_from_process_count':True}
(R/'OWNED_NATIVE_DESCENDANTS.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf8')
print(json.dumps({'observed_owned_descendants':len(chosen),'processes_stopped':False}))
