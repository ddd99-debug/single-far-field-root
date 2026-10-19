from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
assert (R/'dispatches/MAIN_003/COMPLETION.json').is_file(),'Final actual main adjudication still required'
rows=[]
for p in sorted((R/'dispatches').glob('*/DISPATCH.json')):
 stage=p.parent.name;d=load(p);o=load(p.parent/'PUBLIC_OBSERVATION.json');pm=load(p.parent/'PROMPT_MANIFEST.json')
 prompt=(ROOT/'input/prompts'/f'{stage}.md').read_bytes();visible=(p.parent/'ACTUAL_VISIBLE_PROMPT.md').read_bytes()
 assert prompt==visible and hashlib.sha256(prompt).hexdigest()==d['prompt_sha256']==pm['sha256']
 assert datetime.datetime.fromisoformat(pm['saved_before_dispatch_at_utc'])<=datetime.datetime.fromisoformat(d['at_utc'])
 cp=p.parent/'COMPLETION.json';ip=p.parent/'INTERRUPTION.json'
 if cp.exists():
  end=load(cp);assert end['exit_code']==0 and end['final_exists']
  assert any(x['type']=='turn.completed' for x in o['lifecycle']);status='COMPLETED'
 else:
  assert ip.exists() and stage in {'B_001','C_001'}
  end=load(ip);assert end['status']=='INTERRUPTED_NOT_COMPLETED' and not end['turn_completed_claimed'];status='LOCALLY_INTERRUPTED_NOT_COMPLETED'
 own=load(R/'owned'/f'{stage}.json')
 guard_scope=str(ROOT).replace('\\','/').lower() in own['command'].replace('\\','/').lower() and 'run_native.py' in own['command']
 assert guard_scope,'Registered runner lacks the absolute R012 scope required by the watchdog'
 rows.append({'stage':stage,'role':d['role'],'status':status,'dispatch_at_utc':d['at_utc'],'end_at_utc':end['at_utc'],'requested_model':d['model'],'requested_effort':d['effort'],'actual_thread_ids':o['thread_ids'],'actual_contexts':o['actual_model_contexts'],'backend_weights':'UNKNOWN','visible_prompt_sha256':hashlib.sha256(prompt).hexdigest(),'visible_prompt_exact':True,'prompt_saved_before_dispatch':True,'resume_thread':d['resume_thread'],'registered_own_runner_pid':own['pid'],'registered_creation_time':own['created'],'absolute_round_guard_verified':guard_scope,'end_receipt':str((cp if cp.exists() else ip).relative_to(ROOT)),'provider_cancellation':'UNKNOWN; no provider acknowledgement is inferred from local stop or natural completion'})
events=[]
for e in rows:
 events.append((e['dispatch_at_utc'],1));events.append((e['end_at_utc'],-1))
live=0;peak=0
for _,delta in sorted(events):live+=delta;peak=max(peak,live)
assert peak<=4
report={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'activation_id':load(R/'RUN_CLOCK.json')['activation_id'],'stages':rows,'all_ended':True,'all_completed':all(x['status']=='COMPLETED' for x in rows),'dispatch_interval_peak':peak,'peak_scope':'Overlapping registered dispatch-to-end intervals; the native wrapper also enforced a four-role live process limit under a lock. This is not a claim about hidden provider execution.','same_main_preserved':all(e['actual_thread_ids']==['01a142a8-a0ec-7a13-bc4a-d08725f2f8cf'] for e in rows if e['role']=='main'),'fresh_full_branch_reviewers_dispatched':0,'whole_problem_verifier_submitted':False,'missing_old_plaintext_not_reconstructed':True,'memory_search_retry_or_success_claimed':False}
assert report['same_main_preserved']
with (ROOT/'DISPATCH_LEDGER.json').open('x',encoding='utf-8') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'stages':len(rows),'completed':sum(x['status']=='COMPLETED' for x in rows),'interrupted':sum(x['status']!='COMPLETED' for x in rows),'peak':peak,'all_ended':True}))
