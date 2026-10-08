from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
B=R/'continuation_130/CB_PHASE_CERT_01';G=R/'continuation_097/native/generation'
sha=lambda x:hashlib.sha256(x).hexdigest()
def save(name,v):
    p=B/name;assert not p.exists();p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
P=G/'results/c018_topology/T034'
rows=[{'path':f.relative_to(P).as_posix(),'bytes':len(f.read_bytes()),'sha256':sha(f.read_bytes())} for f in sorted(P.rglob('*')) if f.is_file()]
save('runtime/PROTECTED_NATIVE_T034_001.json',{'observed_utc':datetime.now(timezone.utc).isoformat(),'protected_native':str(P),'files':rows,'current_stage_does_not_modify':True})
lineage=[]
for f in sorted((B/'prompt_lineage').glob('*.json')):
    raw=f.read_bytes();v=json.loads(raw);r={'file':f.name,'bytes':len(raw),'sha256':sha(raw)}
    if 'prompt' in v:r.update({'actual_prompt_text_bytes':len(v['prompt'].encode('utf-8')),'actual_prompt_text_sha256':sha(v['prompt'].encode('utf-8')),'request_model':v.get('model'),'request_reasoning_effort':v.get('thinking')})
    lineage.append(r)
save('prompt_lineage/ROOT_PROMPT_BINDING_001.json',{'actual_argument_and_return_files':lineage,'readable_mirrors_have_a_final_LF_and_are_not_claimed_byte_identical_to_string':True,'web_task_copy':'NONE','model_backend_identity':'UNKNOWN'})
roles=[]
for role in ['A','B','C']:
    f=G/('results/c018_topology/T035/prompt_lineage/spawn_'+role+'_001.json')
    ret=G/('results/c018_topology/T035/prompt_lineage/spawn_'+role+'_001_RETURN.json')
    v=json.loads(f.read_bytes());rv=json.loads(ret.read_bytes())
    assert v['args']['model']=='gpt-6-astra' and v['args']['reasoning_effort']=='ultra' and v['args']['fork_context'] is False
    roles.append({'role':role,'native_agent_id':rv['agent_id'],'request_model':v['args']['model'],'request_reasoning_effort':v['args']['reasoning_effort'],'independent_context':True,'actual_request_file_sha256':sha(f.read_bytes()),'actual_dispatch_return_sha256':sha(ret.read_bytes()),'backend_model':'UNKNOWN','status_at_this_read':'STARTED_NOT_FINAL'})
save('runtime/ACTUAL_ROLE_BINDINGS_001.json',{'observed_utc':datetime.now(timezone.utc).isoformat(),'main_native':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','main_current_turn':'01a11a12-42b6-7b93-b208-784587171330','authors':roles,'roles_are_not_backend_request_counts':True})
print(json.dumps({'old_native_files_protected':len(rows),'three_actual_independent_Astra_ultra_author_requests_bound':True}))
