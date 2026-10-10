from pathlib import Path
import json,hashlib,datetime
B=Path(__file__).resolve().parents[1]
N=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T038')
sha=lambda raw:hashlib.sha256(raw).hexdigest()
tool=json.loads((B/'runtime/COLD_STATUS_001.json').read_bytes())
polls=[]
for c in tool['content']:
    if c.get('type')=='text':
        polls.extend(json.loads(c['text']).get('polls',[]))
byid={r['thread']['id']:r for r in polls}
rows=[]
for role in ('R1','R2'):
    args_path=N/'prompt_lineage'/f'{role}_001_ARGS.json'
    return_path=N/'prompt_lineage'/f'{role}_001_RETURN.json'
    args=json.loads(args_path.read_bytes())
    ret=json.loads(return_path.read_bytes())
    native=ret['return']['agent_id']
    assert native in byid
    assert args['model']=='gpt-6-astra' and args['reasoning_effort']=='ultra' and args['fork_context'] is False
    obs=byid[native]
    rows.append({'role':role,'native_id':native,'request_model':args['model'],'request_reasoning_effort':args['reasoning_effort'],'fork_context':args['fork_context'],'request_sha256':sha(args_path.read_bytes()),'spawn_return_sha256':sha(return_path.read_bytes()),'actual_thread':obs['thread'],'actual_turn':obs['latestTurn'],'complete_chain_requested':True,'review_support_not_yet_adjudicated':True,'server_backend':'UNKNOWN','fast':'UNKNOWN'})
assert rows[0]['native_id']!=rows[1]['native_id']
rec={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'packet_binding':json.loads((N/'PACKET001_FREEZE_RECEIPT.json').read_bytes()),'actual_new_nonauthor_roles':rows,'author_final_checks_count_as_cold_reviews':False,'no_semantic_verdict':True}
f=B/'runtime/ROOT_ACTUAL_COLD_BINDINGS_001.json'
assert not f.exists()
f.write_text(json.dumps(rec,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'roles':[{k:v for k,v in row.items() if k in ('role','native_id','request_model','request_reasoning_effort','fork_context','server_backend','fast')} for row in rows],'packet':rec['packet_binding']['manifest_sha256']}))
