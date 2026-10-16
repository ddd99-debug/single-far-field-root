from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re
A=Path(__file__).resolve().parents[1]
M=A/'native/generation/results/c143'; O=M/'review_007'
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    assert not p.exists(),f'Preserve existing binding: {p}'
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
at=datetime.now(timezone.utc).isoformat()
meta=json.loads((O/'NATIVE_CALL_STARTED.json').read_bytes()); rid=meta['native_run_id']
V=Path(meta['native_workspace'])/'results'/rid
raw=(O/'REQUEST.json').read_bytes(); req=json.loads(raw)
logical=('Run_id: '+rid+'. Statement: '+req['statement']+'. Proof:\n'+req['proof']+'\n\nUse AGENTS.md to verify the above proof for the statement.').encode('utf8')
actual=(V/'prompt.md').read_bytes()
assert actual in (logical,logical.replace(b'\n',b'\r\n'))
head=[]
with (V/'log.md').open(encoding='utf8',errors='replace') as f:
    for i,line in enumerate(f):
        if i>=35:break
        if re.match(r'^(started_at_utc:|command:|model:|provider:|reasoning effort:|session id:)',line):head.append(line.rstrip())
save(O/'NATIVE_REQUEST_BINDING.json',{'at':at,'native_run_id':rid,'request_sha256':sha(raw),'native_prompt_sha256':sha(actual),'exact_logical_match':actual==logical,'windows_newline_match':actual==logical.replace(b'\n',b'\r\n'),'selected_launch_metadata':head,'full_log_exported':False,'backend_attestation':'UNKNOWN','not_HTTP_response':True})
provision=json.loads((O/'DEPENDENCY_PROVISION.json').read_bytes())
for row in provision['files']:
    b=(A/'native/generation'/row['path']).read_bytes()
    provided=(Path(provision['workspace'])/row['verification_relative_path']).read_bytes()
    assert len(b)==row['bytes'] and sha(b)==row['sha256'] and provided==b
save(O/'CARRYING_FILES_FINAL_BINDING.json',{'at':at,'files':provision['files'],'all_actual_copies_match':True,'count':len(provision['files']),'read_claim':'actually provided; exact reviewer report governs what was audited'})
response=json.loads((O/'ACTUAL_RESPONSE.json').read_bytes())
assert json.loads((V/'verification.json').read_bytes())==response
rows=[]
for row in json.loads((O/'REQUEST_BINDING.json').read_bytes())['submitted_files']:
    b=(M/row['path']).read_bytes()
    assert len(b)==row['bytes'] and sha(b)==row['sha256'] and b==(O/row['path']).read_bytes()
    rows.append({**row,'unchanged':True})
scope='T_bounded_entire_quartic_rigidity A/B only: entire Helmholtz waves bounded on real space vanish identically if zero on an open actual quartic patch; paid compact full-Green J-period application'
save(O/'FINAL_PACKET_BINDING.json',{'at':at,'request_sha256':sha(raw),'verdict':response['verdict'],'files':rows,'actual_response_sha256':sha((O/'ACTUAL_RESPONSE.json').read_bytes()),'native_response_sha256':sha((V/'verification.json').read_bytes()),'root_scope':scope})
# The prepared state is retained; a new actual-return record does not overwrite it.
save(O/'ACTUAL_FINAL_STATE.json',{'at':at,'status':'ACTUAL_RETURN_RECEIVED','native_run_id':rid,'request_sha256':sha(raw),'provider_cancellation':'NOT_REQUESTED'})
accepted=response['verdict']=='correct' and not response['verification_report']['critical_errors'] and not response['verification_report']['gaps']
record={'at':at,'status':'RETHLAS_VERIFIED' if accepted else 'ACTUAL_NATIVE_NONACCEPTANCE','packet':'007','theorems':['T_bounded_entire_quartic_rigidity'],'native_run_id':rid,'request_sha256':sha(raw),'files':rows,'response_sha256':sha((O/'ACTUAL_RESPONSE.json').read_bytes()),'verdict':response['verdict'],'accepted_scope':[
 'for the exact epsilon-one quartic, any entire Helmholtz wave bounded on real R3 and zero on an open real quartic patch is zero, all kappa including resonance',
 'explicit complete local clamped regularity, extra normal trace from the Helmholtz multiplier, and strict dilation identity as proved in the frozen packet',
 'paid fixed compact lifted FULL-Green J-periods have the stated entire bounded class and vanish if zero on a quartic patch',
 'conditional relative-wall consequence only when the actual branch difference is proved to belong to that paid class'
] if accepted else [],'excluded_scope':['T_Q1','general CB uniqueness','new equal-data competitor exclusion','automatic actual cycle membership','later target monodromy classification','hidden-start accessibility','unpaid vanishing-cycle or anti-invariant periods','new whole-source odd-return consequence','physical singularity or physical nonuniqueness','world-first novelty','Horizon Lean proof','later author followthrough'],'T_Q1':'UNRESOLVED','CB':'UNRESOLVED','HORIZON_LEAN_VERIFIED':False,'human_review':'NOT_PERFORMED','canonical_changed':False}
save(M/('ACCEPTANCE_PACKET_007.json' if accepted else 'NONACCEPTANCE_PACKET_007.json'),record)
print(json.dumps({'native_run_id':rid,'verdict':response['verdict'],'exact_request_binding':True,'accepted':accepted,'scope':scope,'selected_launch_metadata':head},ensure_ascii=False))
