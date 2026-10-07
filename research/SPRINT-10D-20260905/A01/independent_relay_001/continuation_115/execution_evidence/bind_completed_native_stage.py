"""Bind actual C115 completion and byte guards; no model/Goal/Git writes."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];P=A.parent/'continuation_097/native/generation/results/c018_topology/T020'
sha=lambda b:hashlib.sha256(b).hexdigest()
snap=json.loads((A/'runtime/NATIVE_STAGE_FINAL_SNAPSHOT.json').read_bytes());poll=snap['polls'][0]
assert poll['thread']['id']=='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611' and poll['thread']['status']['type']=='idle'
turn=poll['latestTurn'];assert turn['id']=='01a10c0b-1be6-7cc2-8ec4-7cdd9eb541b8' and turn['status']=='completed' and turn['error'] is None
ready=json.loads((P/'FINAL_READY.json').read_bytes());seal=json.loads((P/'SEAL_REPORT.json').read_bytes())
assert ready['safe_to_pause'] and ready['all_owned_children_closed'] and ready['CB']=='UNRESOLVED' and ready['SC']=='UNRESOLVED'
rows=[]
for role in seal['roles']:
    f=P/role['receipt']; v=json.loads(f.read_bytes()); ret=v.get('result',v.get('actual_return'))
    assert isinstance(ret['previous_status'].get('completed'),str)
    rows.append({'role':role['role'],'id':role['id'],'source':'topology_T020/'+role['receipt'],'sha256':sha(f.read_bytes()),'closed_after_completed':True})
assert len(rows)==5 and {r['role'] for r in rows}=={'A','B','C','R1','R2'}
checks=[]
for line in (P/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    expected,name=line.split(maxsplit=1); name=name.lstrip('*');f=P/name
    assert f.resolve().is_relative_to(P.resolve()) and sha(f.read_bytes())==expected
    checks.append(name)
assert len(checks)==ready['checksum_entries']==337
binding=json.loads((P/'SELECTED_OBJECT_BINDING.json').read_bytes())
for row in binding['files']:
    f=P/row['path'];raw=f.read_bytes();assert len(raw)==row['bytes'] and sha(raw)==row['sha256']
value={'schema':'c115-root-native-stage-completion-v1','observed_utc':datetime.now(timezone.utc).isoformat(),'native_thread_id':poll['thread']['id'],'latest_mathematical_turn_id':turn['id'],'latest_mathematical_turn_status':turn['status'],'latest_turn':turn,'actual_native_thread_status':poll['thread']['status']['type'],'all_C115_owned_roles_closed':True,'actual_role_receipts':rows,'sealed_current_files_byte_equal':True,'checksum_entries_verified':len(checks),'selected_binding_entries_verified':len(binding['files']),'actual_snapshot_sha256':sha((A/'runtime/NATIVE_STAGE_FINAL_SNAPSHOT.json').read_bytes()),'final_ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),'unresolved_nonmathematical_read_execution_handles':[{'owner':'R1','handle':34478,'status':'UNKNOWN','termination_attested':False}],'all_host_executions_terminal_asserted':False,'auto_C116':False,'new_goal_or_lead':False,'goal_status':'Separate supported Goal pause/readback still required'}
f=A/'ROOT_NATIVE_STAGE_COMPLETION.json';assert not f.exists();f.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'native_turn':turn['status'],'thread':poll['thread']['status']['type'],'roles_closed':len(rows),'native_checksums_match':len(checks),'read_handle_34478':'UNKNOWN','Goal_action':False}))
