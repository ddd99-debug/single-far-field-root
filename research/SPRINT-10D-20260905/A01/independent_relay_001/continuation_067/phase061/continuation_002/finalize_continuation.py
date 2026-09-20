from pathlib import Path
import json,hashlib,datetime,subprocess,sys

B=Path(__file__).resolve().parent; P=B.parent
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
assert (B/'POST_LOCAL_DECISION.md').exists(), 'Actual post-return decision must precede finalization'
def sha(v):return hashlib.sha256(v).hexdigest()
reviews=[]
for n in [1,2]:
    suf='' if n==1 else '_2'
    q=json.loads((B/f'req{n}.json').read_bytes())
    assert q['statement'].encode('utf-8')==(B/f'SUBMITTED_STATEMENT{suf}.md').read_bytes()
    assert q['proof'].encode('utf-8')==(B/f'SUBMITTED_PROOF{suf}.md').read_bytes()
    w=json.loads((B/f'resp{n}_exposed_wrapper.json').read_bytes())
    tx=[x['text'] for x in w['content'] if x.get('type')=='text']
    assert len(tx)==1 and tx[0].encode('utf-8')==(B/f'resp{n}_exposed_text.txt').read_bytes()
    r=json.loads(tx[0]); assert r==json.loads((B/f'resp{n}_structured.json').read_bytes())
    if 'structuredContent' in w: assert r==w['structuredContent']
    assert r['statement']==q['statement']
    reviews.append({'request':f'req{n}','verdict':r['verdict'],'critical_errors':len(r['verification_report']['critical_errors']),'gaps':len(r['verification_report']['gaps'])})
support=B/'topology_support'; support_checked=0
for line in (support/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    if not line.strip():continue
    digest,rel=line.split(maxsplit=1); rel=rel.lstrip('* ')
    assert sha((support/rel).read_bytes())==digest,(rel,'support static mismatch')
    support_checked+=1
progress={'utc':now,'stage':'terminal_stage_20260920','substep':'phase_061/continuation_002','stage_start_utc':'2026-09-20T06:59:11Z','no_new_dispatch_after_utc':'2026-09-20T14:59:11Z','status':'CHECKPOINT_SAVED','original':'UNRESOLVED','outer_goal_actual':'paused','mechanisms_total':2,'helper_instances_total':1,'helper_in_flight':False,'fresh_requests_stage_total':3,'fresh_requests_continuation_total':2,'fresh_pending':False,'reviews':reviews,'no_new_dispatch_queued':True,'formalization':'NOT_COVERED','first_open_original_arrow':'Actual fixed-unit-plane response to an exact second complete admissible zero wall, or a valid full-class comparison obstruction.','backend_identity':'UNVERIFIED'}
(B/'PROGRESS.json').write_bytes((json.dumps(progress,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
status=dict(progress);status['historical_phase061_req1']='correct0/0 exact old A-C, unchanged';status['support_static_checks_verified']=support_checked
(B/'REQUEST_STATUS.json').write_bytes((json.dumps(status,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
for name in ['RESULT.md','RESUME.md']:
    with (B/name).open('ab') as f:f.write(('\n\nFinal actual save UTC: '+now+'. No pending verification or helper; no further dispatch queued.\n').encode('utf-8'))
parent=json.loads((P/'PROGRESS.json').read_bytes())
parent['continuation_002']={'utc':now,'status':'CHECKPOINT_SAVED','current_progress':'continuation_002/PROGRESS.json','current_result':'continuation_002/RESULT.md','historical_stop_reconsidered':True,'outer_goal':'paused','original':'UNRESOLVED','fresh_pending':False,'no_more_dispatch_queued':True}
(P/'PROGRESS.json').write_bytes((json.dumps(parent,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
with (P/'RESUME.md').open('ab') as f:f.write(('\n\nContinuation002 final pointer at '+now+': complete results, exact new scopes, accepted/rejected status and post-local decision are in continuation_002/RESULT.md and RESUME.md. No verifier/helper pending. Same stage and original deadline retained; original UNRESOLVED, outer Goal actually paused. Earlier historical text and POST_LOCAL_DECISION remain unchanged.\n').encode('utf-8'))
parent_check=subprocess.run([sys.executable,str(B/'check_frozen_parent.py')],capture_output=True,text=True,encoding='utf-8',check=True)
(B/'parent_preservation_final.log').write_bytes(parent_check.stdout.encode('utf-8'))
files=[]
for path in sorted(B.rglob('*')):
    if not path.is_file() or path.name in ['CHECKSUMS.sha256','FILE_INVENTORY.json'] and path.parent==B:continue
    v=path.read_bytes();files.append({'path':path.relative_to(B).as_posix(),'bytes':len(v),'sha256':sha(v)})
inv={'utc':now,'phase':'061/continuation_002','payload_count':len(files),'support_static_checks_verified':support_checked,'reviews':reviews,'files':files}
(B/'FILE_INVENTORY.json').write_bytes((json.dumps(inv,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
checks=files+[{'path':'FILE_INVENTORY.json','sha256':sha((B/'FILE_INVENTORY.json').read_bytes())}]
(B/'CHECKSUMS.sha256').write_bytes((''.join(f"{x['sha256']}  {x['path']}\n" for x in sorted(checks,key=lambda a:a['path']))).encode('utf-8'))
print(json.dumps({'utc':now,'manifest_entries':len(checks),'files_with_manifest':len(checks)+1,'support_checks':support_checked,'reviews':reviews,'pending':0,'original':'UNRESOLVED','outer_goal_actual':'paused','manifest_sha256':sha((B/'CHECKSUMS.sha256').read_bytes())},ensure_ascii=False))
