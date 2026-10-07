"""One-time UTF-8 closeout; preserves all submitted and predecessor bytes."""
from pathlib import Path
import hashlib,json,datetime

P=Path(__file__).resolve().parent
ROOT=P.parents[4]
def sha(b): return hashlib.sha256(b).hexdigest()
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def write_new(name,obj):
    p=P/name
    if p.exists(): raise RuntimeError('Refusing overwrite: '+str(p))
    p.write_bytes((json.dumps(obj,ensure_ascii=False,indent=2)+'\n').encode('utf8'))

expected={
'SUBMITTED_STATEMENT.md':'9768a4e3655cd1e1ab037ee34743e872b5a5286e0691b318f4794561578ef9ff',
'SUBMITTED_PROOF.md':'15bb32469337fb1b03224bf9bf5e0e2aead2bd73fcfb62dd5edc1338ad5d7297',
'resp1_text.exact_utf8.txt':'440548a77264ced2a5082203912b522334494909549cd29477854d8649d57d6d'}
for name,h in expected.items(): assert sha((P/name).read_bytes())==h,name
req=json.loads((P/'req1.json').read_text(encoding='utf8'))
assert req['statement'].encode('utf8')==(P/'SUBMITTED_STATEMENT.md').read_bytes()
assert req['proof'].encode('utf8')==(P/'SUBMITTED_PROOF.md').read_bytes()
assert (P/'P.md').read_bytes()==(P/'SUBMITTED_PROOF.md').read_bytes()
bind=json.loads((P/'RESPONSE_BINDING_REQ1.json').read_text(encoding='utf8'))
assert bind['verdict']=='correct' and bind['critical_errors']==0 and bind['gaps']==0
assert bind['exact_request_and_return_statement'] and bind['wrapper_text_structured_equal']
for name in ['RESULT.md','RESUME.md','ACCEPT.md','REJECTION.md','POST_ACCEPTANCE_DECISION.md','FAIL.md','REPRO.md','DEPENDENCY_GRAPH.mmd']:
    assert (P/name).is_file() and (P/name).stat().st_size>0,name

old=P.parent/'continuation_002'
old_manifest=old/'CHECKSUMS.sha256'
assert sha(old_manifest.read_bytes())=='c971422ccc3397d2b0a0961e16f42c413032fd0c0f7b31621bb683f0ee4c53ed'
checked=0
for line in old_manifest.read_text(encoding='utf8').splitlines():
    if not line.strip(): continue
    h,rel=line.split(None,1); rel=rel.lstrip('* ').replace('\\','/')
    candidate=old/rel
    if not candidate.is_file(): candidate=ROOT/rel
    assert candidate.is_file(),rel
    assert sha(candidate.read_bytes())==h,rel
    checked+=1

stamp=now()
state={
'utc':stamp,'terminal_verdict':'CHECKPOINT','original_solved':False,
'original_status':'UNRESOLVED','problem_id':'c018_original/C018_NATIVE_LEAD_001',
'native_uuid':'01a09429-b8f7-78d0-977a-047ebcf47f70',
'stage':'terminal_stage_20260921','phase':'063/continuation_003',
'stage_start':'2026-09-20T17:12:01Z','no_new_model_calls_after':'2026-09-21T00:12:01Z',
'hard_deadline':'2026-09-21T01:12:01Z','role_configuration':'gpt-6-astra/ultra',
'hidden_backend':'UNVERIFIED','outer_goal_observed':'paused; no operation by this lead',
'accepted_scope':'exact SUBMITTED_STATEMENT A-D only',
'new_results':['planar actual derivative excludes all finite separated common-ball endpoints for the stated shell','complete graded eigenfield continuation to radius sqrt(rho/(2epsilon))','all common shapes in the guaranteed support excluded','every rigid copy of each fixed template excluded for sufficiently small epsilon depending on template'],
'not_established':['full original uniqueness or counterpair','a uniform small-J to small-T estimate','preserved mass iteration or cumulative correction','template-independent epsilon threshold','all changing geometry beyond support excluded'],
'continuation_requests':{'dispatched':1,'returned':1,'pending':0,'correct':1,'rejected':0},
'stage_requests':{'dispatched':5,'returned':5,'pending':0,'correct':4,'rejected':1},
'historical_rejection':'continuation_002 req1 wrong3critical0gaps, preserved',
'first_open_arrow':'full actual Cauchy matching with genuinely changing common geometry beyond the support and fixed-template restrictions',
'recommended_next_decision':'move to a nonperturbative shell whose complete spectral interface does not impose the planar-parity obstruction before further whole-wall correction',
'stop_reason':'researched boundary of finite-ball, bounded-support and fixed-template relocation implementations after actual dependent follow-through; not a resource or deadline blockage',
'pending_requests':0,'helpers_started':0,'formalization':'NOT_RUN','automatic_redispatch':False,
'canonical_or_goal_mutation':False,'publication_operation':False}
write_new('STATE_DELTA.json',state)

parent_resume=P.parent/'RESUME.md'
before=parent_resume.read_bytes()
marker='## Authorized dependent continuation003 recovery '
assert marker.encode() not in before
addition=('\n\n'+marker+stamp+'\n\n'
'Same terminal_stage_20260921; read continuation_003/RESULT.md, RESUME.md, ACCEPT.md and FINAL_CHECK.json. '
'One new complete A-D request actually returned correct0critical0gaps at2026-09-20T19:38:52Z. '
'Current stage5 dispatched/5 returned/0 pending; four scoped correct, one preserved rejected request. '
'The new finite-ball, full-series support and fixed-template relocation exclusions are exact scoped results, not original completion. '
'Original UNRESOLVED, terminal CHECKPOINT; no automatic redispatch. '
'Every byte above and the earlier parent checksum manifest are preserved as historical evidence.\n').encode('utf8')
with parent_resume.open('ab') as f:f.write(addition)
after=parent_resume.read_bytes()
assert after[:len(before)]==before
write_new('PARENT_RECOVERY_APPEND.json',{'utc':stamp,'path':str(parent_resume.relative_to(ROOT)).replace('\\','/'),'before_bytes':len(before),'before_sha256':sha(before),'appended_bytes':len(addition),'appended_sha256':sha(addition),'after_bytes':len(after),'after_sha256':sha(after),'prefix_preserved':True,'parent_manifest_unchanged':True})

progress=json.loads((P/'PROGRESS.json').read_text(encoding='utf8'))
progress.update({'utc':now(),'question':'Completed scoped A-D proof, independent review and endpoint follow-through; safely saved researched checkpoint','status':'CHECKPOINT_SAVED','in_flight':[],'pending_requests':0,'accepted_scope':'A-D only','first_open_arrow':state['first_open_arrow'],'stop_reason':state['stop_reason'],'original':'UNRESOLVED'})
(P/'PROGRESS.json').write_bytes((json.dumps(progress,indent=2)+'\n').encode('utf8'))
with (P/'PROGRESS_HISTORY.jsonl').open('ab') as f:f.write((json.dumps(progress)+'\n').encode('utf8'))
write_new('FINAL_CHECK.json',{'utc':now(),'submitted_hashes':expected,'exact_request_strings_match':True,'full_proof_alias_matches':True,'actual_return_bound':True,'entire_exposed_return_read':True,'private_transcript_access_claimed':False,'predecessor_manifest_entries_rechecked':checked,'predecessor_manifest_sha256':sha(old_manifest.read_bytes()),'parent_resume_append_only':True,'pending_requests':0,'continuation_requests':state['continuation_requests'],'stage_requests':state['stage_requests'],'terminal_verdict':'CHECKPOINT','original_status':'UNRESOLVED','runtime_boundary_reached':False,'research_stop_reason':state['stop_reason']})
print(json.dumps({'utc':now(),'status':'closeout_written','predecessor_checks':checked,'pending_requests':0}))
