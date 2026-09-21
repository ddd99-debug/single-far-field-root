from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, shutil
p=Path(__file__).resolve().parent
root=Path.cwd().resolve()
assert p.is_relative_to(root)
utc=datetime.now(timezone.utc).isoformat()
q=json.loads((p/'req1.json').read_text(encoding='utf-8'))
r=json.loads((p/'resp1_wrapper.json').read_text(encoding='utf-8'))
s=r['structuredContent']
assert q['statement'].encode('utf-8')==(p/'SUBMITTED_STATEMENT.md').read_bytes()
assert q['proof'].encode('utf-8')==(p/'SUBMITTED_PROOF.md').read_bytes()
assert s['statement']==q['statement']
assert json.loads((p/'resp1_text.txt').read_text(encoding='utf-8'))==s
assert s['verdict']=='correct' and not s['verification_report']['critical_errors'] and not s['verification_report']['gaps']
parents={}
for local,source in [('phase040_complete_P.md',p.parent/'phase_040'/'P.md'),('phase033_complete_C.md',p.parent/'phase_033'/'C.md')]:
 assert source.resolve().is_relative_to(root)
 a=(p/local).read_bytes(); b=source.read_bytes(); assert a==b
 parents[local]={'byte_equal_to_frozen_source':True,'sha256':hashlib.sha256(a).hexdigest(),'bytes':len(a)}
if not (p/'RESUME_PRE_RETURN.md').exists(): shutil.copyfile(p/'RESUME.md',p/'RESUME_PRE_RETURN.md')
resume=f'''# C073 safe checkpoint

Actual saved UTC: {utc}. SAME native UUID01a09429-b8f7-78d0-977a-047ebcf47f70; SAME problem c018_original/C018_NATIVE_LEAD_001. HISTORY_AWARE; original UNRESOLVED, formalization NOT_COVERED. No Goal/Git/publication operation, no actual Goal transition; outer Goal remains paused. Backend UNVERIFIED, configured mathematical roles Astra/ultra.

Read RESULT.md, ACCEPT.md, exact SUBMITTED_STATEMENT.md and SUBMITTED_PROOF.md, resp1_text.txt/resp1_structured.json and RETURN_BINDING.json. Exact req1 A-D returned correct0critical0gaps; no mathematical rejection or resubmission. Phase counts1 dispatched/1 completed/0 pending, helpers0. No in-flight native verification remains. All historical counts and frozen phases preserved.

Actual new physical content: complete nonaffine nearby target trace/clearance and actual two-phase Gram bound for the reused physical triple; full outgoing tunneling makes its absolute target trace diverge; actual target correction goes to the old wall with relative-flow cost; any fixed smooth shell has the stated all-multiplicity common-wall exclusion collar. No original general reduction.

AUTHOR_RESEARCH follow-through, outside unqualified fresh acceptance: FINITE_TWO_PHASE_RETRACTION.md derives an explicit finite real fixed-C motion and actual nonlinear/band/Gram cost; DETACHED_COMMON_WALL_TEST.md checks a finite positive-offset apertured common geometry against D. ATTACK.md, FAIL.md and POST_LOCAL_DECISION.md give exact hostile tests and the larger-offset boundary. Historical pending wording in those contemporaneous notes is superseded operationally by this actual completion record, without rewriting their bytes.

FIRST OPEN ORIGINAL ARROW: actual full complex whole-wall matching outside the proved common-wall collars, with affordable accumulated control and a distinct legal C-infinity endpoint.

ONE NEXT DECISION: choose a specified finite common geometry avoiding the proved covering patch, and derive its actual complete response before committing to modal tuning or continuation. Do not repeat the near-wall gap retractions or assume global impossibility from the collar bound.

Stop at the researched mechanism boundary after both finite follow-through tests; no time/service/resource failure claimed and no automatic phase068. Current stage clock remains start11:39:44Z, no-new-model18:39:44Z, hard-save19:39:44Z on2026-09-21; no reset. See FINAL_CHECK.json and CHECKSUMS.sha256 for final local integrity. Root alone handles selective archival and actual pause receipt.
'''
(p/'RESUME.md').write_text(resume,encoding='utf-8',newline='\n')
progress=json.loads((p/'PROGRESS.json').read_text(encoding='utf-8'))
progress.update(utc=utc,status='safe_checkpoint',question='Completed actual multiphase correction/collar follow-through; no new dispatch',requests={'dispatched':1,'completed':1,'pending':0},in_flight=[],stop_reason='Researched concrete mechanism boundary; no all-route exhaustion',next_decision='Specify finite common geometry avoiding proved covering patch and derive actual full response before tuning',original='UNRESOLVED')
(p/'PROGRESS.json').write_text(json.dumps(progress,indent=2)+'\n',encoding='utf-8',newline='\n')
check={'utc':utc,'terminal_verdict':'CHECKPOINT','request_strings_exact':True,'returned_statement_exact':True,'exposed_text_structured_equal':True,'actual_verdict':'correct','critical_errors':0,'gaps':0,'requests':{'dispatched':1,'completed':1,'pending':0},'helpers':0,'original':'UNRESOLVED','parent_files':parents,'no_new_mathematical_numerics':True,'formalization':'NOT_COVERED','manifest_scope':'All files recursively in phase067 except CHECKSUMS.sha256 itself; includes raw sources, prepared versions, final report and this check; finalizer performs full hash readback after writing manifest'}
(p/'FINAL_CHECK.json').write_text(json.dumps(check,indent=2)+'\n',encoding='utf-8',newline='\n')
files=sorted(x for x in p.rglob('*') if x.is_file() and x.name!='CHECKSUMS.sha256')
rows=[(hashlib.sha256(x.read_bytes()).hexdigest(),x.relative_to(p).as_posix()) for x in files]
(p/'CHECKSUMS.sha256').write_text(''.join(h+'  '+n+'\n' for h,n in rows),encoding='utf-8',newline='\n')
for h,n in rows: assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h,n
print(json.dumps({'utc':utc,'checked_files':len(rows),'phase_files':len(files)+1,'bytes':sum(x.stat().st_size for x in files),'manifest_sha256':hashlib.sha256((p/'CHECKSUMS.sha256').read_bytes()).hexdigest(),'requests':progress['requests'],'parents_match':True,'result':'CHECKPOINT'},indent=2))
