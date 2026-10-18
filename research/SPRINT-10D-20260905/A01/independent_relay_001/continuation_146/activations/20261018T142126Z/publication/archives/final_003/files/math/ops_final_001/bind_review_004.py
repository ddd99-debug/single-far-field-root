"""Bind an already returned native review to its exact submitted and provisioned bytes."""
from pathlib import Path
from datetime import datetime, timezone
import json,hashlib
A=Path(__file__).resolve().parents[1]; P=A/'native/generation/results/c146/review_004'
def load(p): return json.loads(p.read_bytes().decode('utf-8-sig'))
def sha(b): return hashlib.sha256(b).hexdigest()
def save_once(p,v):
    with p.open('xb') as f:f.write((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode())
b=load(P/'REQUEST_BINDING.json'); r=load(P/'NATIVE_RETURN_BINDING.json')
assert sha((P/'REQUEST.json').read_bytes())==b['request_sha256']==r['request_sha256']
actual=load(P/'ACTUAL_RESPONSE.json'); native=load(P/'NATIVE_VERIFICATION.json')
assert actual==native and actual['verdict']=='correct' and r['verdict']=='correct'
assert not actual['verification_report']['critical_errors'] and not actual['verification_report']['gaps']
assert sha((P/'NATIVE_VERIFICATION.json').read_bytes())==r['native_verification_sha256']
request=load(P/'REQUEST.json')
assert request['statement']==(P/'STATEMENT_PACKET_004.md').read_text(encoding='utf-8')
for key, filename in [('statement_sha256','STATEMENT_PACKET_004.md'),('proof_sha256','PROOF_PACKET_004.md'),('dependencies_sha256','DEPENDENCIES_PACKET_004.md')]:
    assert sha((P/filename).read_bytes())==b[key]
provision=load(P/'NATIVE_DEPENDENCY_PROVISION.json'); checked=[]
for row in provision['files']:
    x=(P/row['packet_path']).read_bytes()
    y=(Path(provision['native_workspace'])/row['verification_relative_path']).read_bytes()
    assert x==y and len(x)==row['actual_bytes'] and sha(x)==row['actual_sha256']
    checked.append({'path':row['packet_path'],'bytes':len(x),'sha256':sha(x),'native_provision_equal':True})
for row in provision['complete_packet_files']:
    x=(P/row['name']).read_bytes();y=(Path(provision['provided_root'])/row['name']).read_bytes()
    assert x==y and len(x)==row['bytes'] and sha(x)==row['sha256']
    checked.append({'path':row['name'],'bytes':len(x),'sha256':sha(x),'native_provision_equal':True})
at=datetime.now(timezone.utc).isoformat()
save_once(P/'POST_RETURN_BYTE_AUDIT.json',{'at':at,'checks':checked,'request_equal':True,
  'response_equals_saved_native_return':True,'actual_report_read_in_full':True,'verdict':'correct',
  'not_a_new_verifier_call':True})
acceptance={'recorded_at':at,'status':'NATIVE_CORRECT_LIMITED_SCOPE','native_run_id':r['native_run_id'],
  'actual_verdict':'correct',**{k:b[k] for k in ['request_sha256','statement_sha256','proof_sha256','dependencies_sha256']},
  'native_verification_sha256':r['native_verification_sha256'],
  'accepted_scope':'Frozen coordinator review_004 A-D only: actual paid divisor arcs; complete root-cover contraction on the stated ambient target wedge; global two-term Green primitive and zero periods for genuinely closed compact lifted tube cycles; actual relative tube-cap full-germ incompatibility with exact lifted boundary. Not a theorem about all possible source histories.',
  'new_middle_arrival':False,'far_arriving_correction_estimate':False,'T_QN_closed':False,
  'general_CB_closed':False,'new_original_pair_exclusion':False,'later_author_files_accepted':False,
  'author_packet_004_is_separate':True,'canonical_modified':False,'Lean_formalized':False,
  'backend_model_attestation':'UNKNOWN'}
save_once(P/'ACCEPTANCE.json',acceptance)
save_once(P/'POST_RETURN_STATUS.json',{'at':at,'status':'COMPLETED_NATIVE_CORRECT_LIMITED_SCOPE',
  'prepared_inflight_file_is_historical':True,'native_run_id':r['native_run_id'],
  'returned_at':r['at'],'no_inflight_native_request':True})
print(json.dumps({'accepted_scope':'review_004 A-D only','native_run_id':r['native_run_id'],
  'native_return_sha256':r['native_verification_sha256'],'provided_bytes_checked':len(checked),
  'T_QN_closed':False,'general_CB_closed':False,'new_original_pair_exclusion':False}))
