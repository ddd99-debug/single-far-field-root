from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

base=Path(__file__).resolve().parents[1]
assert base.name=='T038'
root=base.parents[2]
def sha(p):return sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def write_new(name,obj):
    with (base/name).open('x',encoding='utf-8',newline='\n') as f:
        json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')

assert not (base/'FINAL_READY.json').exists(),'FINAL_READY may be written once only'
decision=read(base/'DECISION.json')
assert decision['decision']=='SWITCH_TO_UNIQUENESS'
assert decision['auto_dispatch'] is False
assert decision['cb_status']==decision['sc_status']=='UNRESOLVED'
registry=read(base/'ROLE_REGISTRY.json')
assert registry['new_children_total']==5
assert registry['owned_pending_requests']==0
assert len(registry['roles'])==5
closures=[]
for role in registry['roles']:
    assert role['state']=='COMPLETED_AND_NORMALLY_CLOSED'
    ret=read(base/role['final_close_return'])
    previous=ret.get('result',ret.get('return',ret)).get('previous_status')
    assert isinstance(previous,dict) and 'completed' in previous,(role['role'],previous)
    closures.append({'role':role['role'],'agent_id':role['agent_id'],'close_return':role['final_close_return'],'sha256':sha(base/role['final_close_return'])})
checks=[]
for pname,expected in [('review_packet001','3ff93f2136c9726e34cdfe98425619204014f3b1627ec23940df0e68527d32f3'),('review_packet002','3acf32deeded4e531084e61ef256c47343a0078fe1cdcc9b3f7e9caa103442b1')]:
    p=base/pname
    assert sha(p/'CHECKSUMS.sha256')==expected
    n=0
    for line in (p/'CHECKSUMS.sha256').read_text().splitlines():
        digest,rel=line.split('  ',1)
        assert sha(p/rel)==digest,(pname,rel)
        n+=1
    checks.append({'packet':pname,'entries':n,'manifest_sha256':expected})
assert sha(base/'FAMILY_FREEZE.json')=='500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009'
bindings=read(base/'REVIEW_BINDING.json')
for r in bindings['reviews']:
    for f in r['bound_files']:
        assert sha(base/f['path'])==f['sha256'],f['path']
    assert r['completed_observed'] and r['scope_repair_supports_declared_theorem']
assert len(bindings['reviews'])==2
required=['RESULT.md','FINAL_ADJUDICATION_002.md','DECISION.json','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','REVIEW_BINDING.json','REVIEW_COVERAGE_FINAL.md','ROLE_REGISTRY.json','REQUEST_RECORD.json','TASK_TO_RESULT.json','COMPUTATION_ACCOUNT.md','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','UNIQUENESS_HANDOFF_FINAL.md','ARCHIVE_SCOPE.md','LOCAL_ONLY_INVENTORY_001.json']
for f in required:assert (base/f).is_file(),f
validation={'at':datetime.now(timezone.utc).isoformat(),'packets':checks,'owned_completed_closures':closures,'all_review_bindings_match':True,'old_family_binding_correction_preserved':True,'earlier_packets_and_reports_unchanged':True,'services_issued':0,'services_returned':0,'services_pending':0,'hashes_are_not_mathematical_verdicts':True}
write_new('FINAL_INTEGRITY_READBACK.json',validation)
inventory=[]
for p in sorted(base.rglob('*')):
    if p.is_file() and p!=base/'FINAL_READY.json' and p!=base/'CHECKSUMS.sha256':
        inventory.append({'path':p.relative_to(base).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p)})
write_new('FINAL_FILE_INVENTORY.json',{'at':datetime.now(timezone.utc).isoformat(),'files':inventory,'excludes':['this inventory itself','top-level CHECKSUMS.sha256','FINAL_READY.json'],'local_only_inventory':'LOCAL_ONLY_INVENTORY_001.json'})
lines=[]
for p in sorted(base.rglob('*')):
    if p.is_file() and p!=base/'CHECKSUMS.sha256' and p!=base/'FINAL_READY.json':
        lines.append(sha(p)+'  '+p.relative_to(base).as_posix())
with (base/'CHECKSUMS.sha256').open('x',encoding='utf-8',newline='\n') as f:f.write('\n'.join(lines)+'\n')
for line in lines:
    digest,rel=line.split('  ',1);assert sha(base/rel)==digest
ready={'at':datetime.now(timezone.utc).isoformat(),'problem_id':'c018_topology/T038','logical_stage':decision['logical_stage'],'same_native_goal_reference':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','safe_to_pause':True,'main_turn':'safe normal return; post-return completion to be observed by ROOT','goal_control':'ROOT-reported paused; not queried or changed by this lead','goal_operations':0,'git_publication_operations':0,'owned_roles':closures,'owned_pending_requests':0,'verifier':{'status':'NOT_SUBMITTED','issued':0,'returned':0,'pending':0},'formalization':'NOT_FORMALIZED','backend_global_queue':'UNKNOWN','legacy34478':'UNKNOWN_UNTOUCHED','decision':decision['decision'],'math_status':decision['math_status'],'cb_status':'UNRESOLVED','sc_status':'UNRESOLVED','auto_dispatch':False,'task_binding_correction':decision['task_binding_correction'],'packet001_preserved':True,'packet002_reviewed_scope':True,'checksums_sha256':sha(base/'CHECKSUMS.sha256'),'integrity_readback_sha256':sha(base/'FINAL_INTEGRITY_READBACK.json'),'hashes':{f:sha(base/f) for f in required},'root_actions_remaining':['supported same-Goal pause/readback','private additive archive and exact readback'],'no_next_batch':True}
write_new('FINAL_READY.json',ready)
print(json.dumps({'safe_to_pause':True,'final_ready_sha256':sha(base/'FINAL_READY.json'),'checksums_sha256':sha(base/'CHECKSUMS.sha256'),'file_entries':len(lines),'owned_pending_requests':0,'decision':decision['decision'],'math_status':decision['math_status']},indent=2))
