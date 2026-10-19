from pathlib import Path
import json,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
clock=json.loads((R/'RUN_CLOCK.json').read_text(encoding='utf-8'))
rows=[];events=[]
def dt(s):return datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
for p in sorted((R/'dispatches').glob('*/DISPATCH.json')):
 d=json.loads(p.read_text(encoding='utf-8'));folder=p.parent
 c=json.loads((folder/'COMPLETION.json').read_text(encoding='utf-8'))
 o=json.loads((folder/'PUBLIC_OBSERVATION.json').read_text(encoding='utf-8'))
 assert c['exit_code']==0 and c['final_exists'],folder.name
 assert any(x['type']=='turn.completed' for x in o['lifecycle']),folder.name
 assert not any(x['type'] in {'turn.failed','error'} for x in o['lifecycle']),folder.name
 contexts=o['actual_model_contexts'];assert contexts and all(x['model']=='gpt-6-astra' and x['effort']=='ultra' for x in contexts)
 assert o['thread_ids'] and len(set(o['thread_ids']))==1
 if d['role']=='main':assert o['thread_ids']==['01a142a8-a0ec-7a13-bc4a-d08725f2f8cf']
 start=dt(d['at_utc']);end=dt(c['at_utc']);assert start<end<dt(clock['hard_end_utc'])
 rows.append({'stage':folder.name,'role':d['role'],'start_utc':d['at_utc'],'completion_utc':c['at_utc'],'thread_id':o['thread_ids'][0],'native_turn_completed':True,'exit_code':c['exit_code'],'requested_and_observed_model':'gpt-6-astra','requested_and_observed_effort':'ultra','backend_weights':'UNKNOWN'})
 events.extend([(start,1,folder.name),(end,-1,folder.name)])
active=set();maximum=0
for at,change,name in sorted(events):
 if change==1:active.add(name)
 else:active.remove(name)
 maximum=max(maximum,len(active))
assert maximum<=4 and not active
report={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation_id':clock['activation_id'],'native_stages':rows,'all_completed':True,'max_concurrent_registered_native_wrappers':maximum,'concurrency_basis':'Dispatch-to-wrapper-completion intervals are a conservative bound on native turns, not a backend scheduling attestation. Outer coordinator is not counted as a native worker.','last_native_completion_utc':max(x['completion_utc'] for x in rows),'unobserved_backend_weights':'UNKNOWN','whole_problem_verifier_run':False,'new_round_dispatched':False}
with (ROOT/'delivery/FINAL_NATIVE_LIFECYCLE_AUDIT.json').open('x',encoding='utf-8') as f:json.dump(report,f,indent=2);f.write('\n')
print(json.dumps({'native_stages':len(rows),'all_completed':True,'max_native_wrapper_concurrency':maximum,'last_completion':report['last_native_completion_utc']}))
