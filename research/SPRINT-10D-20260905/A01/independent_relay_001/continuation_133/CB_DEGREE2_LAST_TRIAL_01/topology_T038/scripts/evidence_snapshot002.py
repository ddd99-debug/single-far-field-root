from pathlib import Path
import json,hashlib,datetime
root=Path.cwd().resolve();out=root/'results/c018_topology/T038'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
roles=[]
for role in ['A','B','C','R1','R2']:
    arg_record=json.loads((out/'prompt_lineage'/f'{role}_001_ARGS.json').read_text(encoding='utf-8'))
    args=arg_record.get('args',arg_record)
    ret=json.loads((out/'prompt_lineage'/f'{role}_001_RETURN.json').read_text(encoding='utf-8'))
    close=out/'runtime'/f'CLOSE_{role}_RETURN.json'
    cr=json.loads(close.read_text(encoding='utf-8')) if close.exists() else None
    roles.append({'role':role,'kind':'NONAUTHOR' if role.startswith('R') else 'AUTHOR','agent_id':ret['return']['agent_id'],'nickname':ret['return']['nickname'],'model_requested':args['model'],'effort_requested':args['reasoning_effort'],'fork_context':args['fork_context'],'backend':'UNKNOWN','spawn_return':f'prompt_lineage/{role}_001_RETURN.json','state':'COMPLETED_AND_NORMALLY_CLOSED' if cr and isinstance(cr['return']['previous_status'],dict) and 'completed' in cr['return']['previous_status'] else 'ISSUED_NOT_YET_OBSERVED_COMPLETE','close_return':f'runtime/CLOSE_{role}_RETURN.json' if cr else None})
v={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'problem_id':'c018_topology/T038','same_native':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','roles':roles,'new_children_total':5,'maximum_observed_owned_peak_including_lead':4,'service_submissions':0,'service_status':'NOT_SUBMITTED','memory_status':'NOT_INITIALIZED_DENIAL_BOUNDARY','formalization':'NOT_FORMALIZED','global_backend_queue':'UNKNOWN','legacy34478':'UNKNOWN_UNTOUCHED','goal_operations':0,'git_operations':0}
(out/'ROLE_REGISTRY_001.json').write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
packet=out/'review_packet001';fail=[]
for line in (packet/'CHECKSUMS.sha256').read_text().splitlines():
    sha,rel=line.split('  ',1)
    if h(packet/rel)!=sha:fail.append(rel)
fsha=h(out/'FAMILY_FREEZE.json');assert fsha=='500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009'
assert not fail
r={'at':v['at'],'packet_manifest_sha256':h(packet/'CHECKSUMS.sha256'),'packet_mismatches':fail,'family_sha256':fsha,'proof_read_or_correctness_claim':False}
(out/'INTEGRITY_READBACK_001.json').write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'roles':[(x['role'],x['state']) for x in roles],'integrity':r}))
