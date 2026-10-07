from pathlib import Path
import hashlib,json,datetime

P=Path(__file__).resolve().parent
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def put(name,obj):
    q=P/name
    if q.exists(): raise RuntimeError('Refusing to replace existing closeout: '+name)
    q.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')

checks=[]
for n in (1,2):
    suffix='' if n==1 else '_REQ2'
    req=json.loads((P/f'req{n}.json').read_text(encoding='utf8'))
    s=(P/f'SUBMITTED_STATEMENT{suffix}.md').read_bytes()
    p=(P/f'SUBMITTED_PROOF{suffix}.md').read_bytes()
    assert req['statement'].encode('utf8')==s
    assert req['proof'].encode('utf8')==p
    resp=json.loads((P/f'resp{n}_structured.json').read_text(encoding='utf8'))
    assert resp['statement']==req['statement']
    assert (P/f'COMPLETION_REQ{n}.json').exists()
    report=resp['verification_report']
    checks.append({'request':n,'statement_sha256':sha(s),'proof_sha256':sha(p),'verdict':resp['verdict'],'critical_errors':len(report['critical_errors']),'gaps':len(report['gaps'])})
assert [(x['verdict'],x['critical_errors'],x['gaps']) for x in checks]==[('wrong',3,0),('correct',0,0)]
assert checks[1]['statement_sha256']=='b511806760955515b548cb9606ac5e9138fbc6be087dc1b79af3d60981e4bfe4'
assert checks[1]['proof_sha256']=='a271bbc99e4a89a4a7da6157c9bc7fc72197033dbbf561df180a3a142d975acc'

state={'utc':utc,'verdict':'CHECKPOINT','original_status_before':'UNRESOLVED','original_status_after':'UNRESOLVED','original_solved':False,'formalization':'NOT_RUN','stage':'terminal_stage_20260921','native_uuid':'01a09429-b8f7-78d0-977a-047ebcf47f70','problem_id':'c018_original/C018_NATIVE_LEAD_001','phase':'063/continuation_002','rh_mode':'RETHLAS_ONLY','exposure':'HISTORY_AWARE','model_configuration':'gpt-6-astra/ultra','hidden_backend':'UNVERIFIED','goal_api_status':'paused unchanged','original_general_physical_gap_closed':False,'accepted_scope':'Exact req2 repaired A-D plus E1/E2 only','rejected_scope':'Exact req1 remains wrong3critical0gaps','later_author_only':['RATIONAL_SEAM_REPAIR.md','RATIONAL_SEAM_REPAIR_FAILURE.md'],'first_open_arrow':'Actual complete Cauchy matching at finite admissible common geometry beyond the fixed-A perturbative budget and outside the proved access/parity/contact exclusions, with full actual response control.','one_next_decision':'Investigate actual-unit-plane right-hand-side continuation/matching for the complete finite physical system after leaving norm1/2, coupled to entire T and the proved geometry constraints.','stop_reason':'Researched concrete controller and finite-escape boundary after executed dependent repairs and hostile tests; not local verdict alone, resource block or all-route impossibility.','requests':checks,'continuation_counts':{'dispatched':2,'completed':2,'pending':0},'stage_counts':{'dispatched':4,'completed':4,'pending':0,'scoped_correct':3,'rejected':1},'helpers_used':0,'new_numerical_campaign':False,'automatic_redispatch':False,'control_git_service_account_mutation':False,'stage_start':'2026-09-20T17:12:01Z','no_new_model_calls_after':'2026-09-21T00:12:01Z','hard_deadline':'2026-09-21T01:12:01Z'}
put('STATE_DELTA.json',state)

progress={k:state[k] for k in ('utc','stage','phase','stage_start','no_new_model_calls_after','hard_deadline','first_open_arrow')}
progress.update({'question':'Saved actual required-trace cost and finite-aperture follow-through; researched mechanism boundary','status':'CHECKPOINT','continuation_dispatched':2,'continuation_completed':2,'stage_dispatched':4,'stage_completed':4,'pending_requests':0,'in_flight_calls':[],'original':'UNRESOLVED','backend':'UNVERIFIED','helpers':0,'current_result':'RESULT.md','current_recovery':'RESUME.md'})
oldprogress=(P/'PROGRESS.json').read_bytes()
put('PROGRESS_PRE_CLOSEOUT.json',json.loads(oldprogress.decode('utf8')))
(P/'PROGRESS.json').write_text(json.dumps(progress,indent=2)+'\n',encoding='utf8',newline='\n')
with (P/'PROGRESS_HISTORY.jsonl').open('a',encoding='utf8',newline='\n') as f:f.write(json.dumps(progress)+'\n')

# The current user explicitly permits an appended parent recovery pointer.
# Preserve its entire old byte prefix and old manifest, not a rewritten resume.
pr=P.parent/'RESUME.md'
old=pr.read_bytes()
manifest=P.parent/'CHECKSUMS.sha256'
mh=sha(manifest.read_bytes()) if manifest.exists() else None
pointer=('\n\n## Authorized dependent continuation recovery '+utc+'\n\n'
'The current user authorized phase063/continuation_002 within the SAME stage. Read continuation_002/RESULT.md, RESUME.md, ACCEPT.md and FINAL_CHECK.json for current evidence. Continuation req1 is genuinely rejected wrong3critical0gaps; complete repaired/extended req2 returned correct0critical0gaps, accepted only A-D/E1/E2. Current stage4 dispatched/4 returned/0 pending; original UNRESOLVED. Later rational seam notes remain AUTHOR_RESEARCH. No new stage or automatic redispatch. This is an additive recovery pointer: every byte above is retained, and the earlier parent checksum manifest remains unchanged as a record of its earlier snapshot.\n').encode('utf8')
assert b'Authorized dependent continuation recovery' not in old
with pr.open('ab') as f:f.write(pointer)
new=pr.read_bytes()
assert new==old+pointer
assert (sha(manifest.read_bytes()) if manifest.exists() else None)==mh
put('PARENT_RECOVERY_APPEND.json',{'utc':utc,'path':'../RESUME.md','authorized_action':'append explicit recovery pointer only','old_bytes':len(old),'old_sha256':sha(old),'appended_bytes':len(pointer),'appended_sha256':sha(pointer),'new_bytes':len(new),'new_sha256':sha(new),'entire_old_prefix_preserved':True,'parent_manifest_unchanged_sha256':mh,'note':'Old manifest still describes earlier parent snapshot, including earlier RESUME. It is not rewritten; this record binds the authorized extension.'})

put('FINAL_CHECK.json',{'utc':utc,'verdict':'CHECKPOINT','original':'UNRESOLVED','requests':checks,'binding_files':['RESPONSE_BINDING_REQ1.json','RESPONSE_BINDING_REQ2.json'],'entire_exposed_req2_report_read':True,'no_private_transcript_claim':True,'pending_requests':0,'in_flight_native_requests':[],'continuation_counts':state['continuation_counts'],'stage_counts':state['stage_counts'],'helpers_used':0,'actual_stop_reason':state['stop_reason'],'parent_recovery_prefix_preserved':True,'parent_manifest_unchanged':True,'backend':'UNVERIFIED','original_formalization':'NOT_RUN','goal_action':'none; outer Goal paused unchanged','deadline_not_reset':True,'manifest_excludes_only_itself':True})

out=P/'CHECKSUMS.sha256'
assert not out.exists()
files=sorted(q for q in P.rglob('*') if q.is_file() and q!=out)
out.write_text(''.join(sha(q.read_bytes())+'  '+q.relative_to(P).as_posix()+'\n' for q in files),encoding='utf8',newline='\n')
for line in out.read_text(encoding='utf8').splitlines():
    h,rel=line.split('  ',1)
    assert sha((P/rel).read_bytes())==h
print(json.dumps({'utc':utc,'verdict':'CHECKPOINT','manifest_entries':len(files),'total_files':len(files)+1,'manifest_sha256':sha(out.read_bytes()),'pending_requests':0,'original':'UNRESOLVED','all_manifest_checks':True,'parent_prefix_preserved':True}))
