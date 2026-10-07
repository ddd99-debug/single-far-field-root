from pathlib import Path
import json,datetime,hashlib
here=Path(__file__).resolve().parent
utc=datetime.datetime.now(datetime.timezone.utc).isoformat()
def sha(b):return hashlib.sha256(b).hexdigest()
def putjson(p,x):p.write_bytes((json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
def append(p,text):
 with p.open('ab') as f:f.write(text.encode('utf-8'))
checks=[]
for n,suffix in [(1,''),(2,'_REQ2')]:
 req=json.loads((here/f'req{n}.json').read_bytes())
 s=(here/f'SUBMITTED_STATEMENT{suffix}.md').read_bytes()
 p=(here/f'SUBMITTED_PROOF{suffix}.md').read_bytes()
 assert req['statement'].encode('utf-8')==s
 assert req['proof'].encode('utf-8')==p
 response=json.loads((here/f'resp{n}_structured.json').read_bytes())
 assert response['statement'].encode('utf-8')==s
 assert response['verdict']=='correct'
 assert not response['verification_report']['critical_errors']
 assert not response['verification_report']['gaps']
 wrapper=json.loads((here/f'resp{n}_wrapper.json').read_bytes())
 exposed=[x['text'] for x in wrapper['content'] if x['type']=='text']
 assert len(exposed)==1 and json.loads(exposed[0])==response
 assert wrapper['structuredContent']==response
 assert (here/f'resp{n}_text.exact.txt').read_bytes()==exposed[0].encode('utf-8')
 checks.append({'request':n,'statement_sha256':sha(s),'proof_sha256':sha(p),'response_statement_exact':True,'wrapper_text_structured_equal':True,'verdict':'correct','critical_errors':0,'gaps':0})
assert (here/'S.md').read_bytes()==(here/'SUBMITTED_STATEMENT.md').read_bytes()
assert (here/'P.md').read_bytes()==(here/'SUBMITTED_PROOF.md').read_bytes()
assert (here/'S2.md').read_bytes()==(here/'SUBMITTED_STATEMENT_REQ2.md').read_bytes()
assert (here/'P2.md').read_bytes()==(here/'SUBMITTED_PROOF_REQ2.md').read_bytes()
old_sources=[(here.parent/'continuation_002'/'SUBMITTED_STATEMENT.md','3a8eae824b4395963d2bedf915b4685da6bf003aec91f357cffcc2a6653bc765'),(here.parent/'continuation_002'/'SUBMITTED_PROOF.md','5513d62d27f148cdf82befde8aee50e7ffc9a5e26c5dad2e552b433c8ce0293c'),(here.parents[1]/'phase_039'/'F.md','f6b2274a16b1019dedb4100bc9aedb0650d4d1077bc36922017776cc9346af95')]
for p,h in old_sources:assert sha(p.read_bytes())==h,str(p)
oldresume=(here/'PARENT_RESUME_md_BEFORE.bin').read_bytes()
assert (here.parent/'RESUME.md').read_bytes().startswith(oldresume)
oldprogress=json.loads((here/'PARENT_PROGRESS_json_BEFORE.bin').read_bytes())
newprogress=json.loads((here.parent/'PROGRESS.json').read_bytes())
assert {k:newprogress[k] for k in oldprogress}==oldprogress

progress=json.loads((here/'PROGRESS.json').read_bytes())
progress.update({'utc':utc,'current_question':'Saved researched exact-M control and endpoint boundary','first_open_original_arrow':'Extend the actual mass-level control to an attained complete zero wall at finite admissible geometry with full-response and geometry control.','request_state':{'req1':'COMPLETED correct0/0; scoped A-E accepted','req2':'COMPLETED correct0/0; scoped F1-F3 accepted'},'continuation_requests_dispatched':2,'continuation_requests_completed':2,'stage_total_dispatched':6,'stage_total_completed':6,'in_flight_verification':None,'pending_requests':0,'accepted_scope':'req1 A-E; req2 F1-F3 only','stage_status':'safe_researched_checkpoint_no_automatic_dispatch','final_verdict':'CHECKPOINT','mathematical_rejections_this_continuation':0,'service_errors_this_continuation':0,'stop_reason':'Executed exact-M local solve and continuation, physical stalling, and actual noncollapsing resonant endpoint countertest; legal global endpoint control remains unproved. No service/resource/deadline obstruction.','one_next_decision':'Require a finite-geometry continuation with preserved admissibility and a uniform COMPLETE A-side boundary-response bound before further descent is treated as an endpoint strategy.'})
putjson(here/'PROGRESS.json',progress)
state={'terminal_verdict':'CHECKPOINT','utc':utc,'same_uuid':'01a09429-b8f7-78d0-977a-047ebcf47f70','problem_id':'c018_original/C018_NATIVE_LEAD_001','stage':'terminal_stage_20260920b','stage_start':'2026-09-20T12:12:19Z','no_new_dispatch_deadline':'2026-09-20T20:12:19Z','original_solved':False,'original_status':'UNRESOLVED','outer_goal_actual':'paused; no Goal action taken','original_general_physical_gap_closed':'NONE','local_physical_change':'Exact positive actual shell mass can be preserved while a finite common-component step decreases J, with actual local two-radius continuation.','endpoint_change':'Mass preservation does not prevent physical stalling or fixed-M zero infimum with nonzero whole second-wall trace and inadmissible resonant limit.','accepted_scopes':['req1 S(A-E)','req2 S2(F1-F3)'],'author_only':['TRACE_BRIDGE.md','working records except claims explicitly contained in exact accepted inputs'],'first_open_arrow':progress['first_open_original_arrow'],'one_next_decision':progress['one_next_decision'],'requests':{'this_continuation_dispatched':2,'this_continuation_completed':2,'stage_completed_baseline':4,'stage_total_dispatched':6,'stage_total_completed':6,'pending':0,'rejected_this_continuation':0,'tool_errors_this_continuation':0},'new_helpers':0,'in_flight_helpers':[],'model_configuration':'gpt-6-astra/ultra','effective_backend':'UNVERIFIED','formalization':'NOT_COVERED','canonical_mutations':False,'auto_redispatch':False,'checks':checks}
putjson(here/'STATE_DELTA.json',state)
append(here/'RESUME.md','\n\n## FINAL SAFE CHECKPOINT '+utc+'\nBoth actual requests completed correct0critical0gaps: req1 at14:57:51Z, req2 at15:08:48Z. Accepted ONLY A-E and F1-F3 respectively. Current continuation2/2, stage6/6; pending0/helpers0; no automatic dispatch. RESULT/ACCEPT/POST_LOCAL_DECISION contain the final exact scope. The new endpoint test proves, in its one fixed design, J->0 at EXACT M0 with whole A trace on B squared tending4kM0/pi, retained cavity sources and disconnected limit. Original UNRESOLVED. First open arrow: '+progress['first_open_original_arrow']+' Next decision: '+progress['one_next_decision']+'\n')
append(here.parent/'RESUME.md','\n\n### continuation003 final pointer '+utc+'\nSee continuation_003/RESULT.md, ACCEPT.md, PROGRESS.json and FINAL_CHECK.json. Both scoped actual requests completed correct0/0, no pending calls; stage completed6. Original UNRESOLVED, outer Goal paused; no automatic later-stage dispatch. Previous recovery entries remain historical.\n')
append(here/'CONTRIBUTION_MAP.md','\n\n## Actual final status '+utc+'\nReq2 returned correct0critical0gaps at15:08:48Z and received ONLY F1-F3 acceptance after the complete exposed report and proof were inspected. The earlier PENDING heading records its preparation state. Both requests now complete. No general fixed-M zero-infimum theorem, legal exact zero or original solution follows.\n')
graph=here/'DEPENDENCY_GRAPH.mmd'
pending=here/'DEPENDENCY_GRAPH_PENDING.mmd'
assert not pending.exists(); pending.write_bytes(graph.read_bytes())
g=graph.read_bytes().decode('utf-8')
g=g.replace('R2[Actual req2 PENDING: F1-F3 not yet accepted]','R2[Actual req2 correct0/0; accepted ONLY F1-F3]')
graph.write_bytes(g.encode('utf-8'))

assert (here.parent/'RESUME.md').read_bytes().startswith(oldresume)
final={'utc':utc,'all_actual_input_return_bindings_checked':checks,'exact_carrying_predecessor_hashes_unchanged':[{'path':str(p),'sha256':h} for p,h in old_sources],'parent_resume_preexisting_prefix_preserved':True,'parent_progress_preexisting_fields_preserved':True,'parent_changes':'explicit recovery pointers only','pending_requests':0,'in_flight_helpers':[],'original':'UNRESOLVED','terminal_verdict':'CHECKPOINT','no_auto_redispatch':True}
putjson(here/'FINAL_CHECK.json',final)
files=sorted(p for p in here.rglob('*') if p.is_file() and p.name!='CHECKSUMS.sha256')
manifest=''.join(sha(p.read_bytes())+'  '+p.relative_to(here).as_posix()+'\n' for p in files)
(here/'CHECKSUMS.sha256').write_bytes(manifest.encode('utf-8'))
for line in manifest.splitlines():
 h,n=line.split('  ',1);assert sha((here/n).read_bytes())==h,n
print(json.dumps({'utc':utc,'manifest_entries':len(files),'author_files_including_manifest':len(files)+1,'manifest_sha256':sha(manifest.encode('utf-8')),'pending_requests':0,'original':'UNRESOLVED','terminal_verdict':'CHECKPOINT'},ensure_ascii=False))
