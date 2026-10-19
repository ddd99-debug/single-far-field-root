from pathlib import Path
from datetime import datetime, timezone
import json,hashlib

root=Path('\\\\?\\'+str(Path(__file__).resolve().parents[1]))
d=root/'native/generation/results/c149/review_002'
sha=lambda b:hashlib.sha256(b).hexdigest()
get=lambda p:json.loads(p.read_bytes())
req=get(d/'REQUEST.json')
assert req['statement'].encode('utf-8')==(d/'STATEMENT.md').read_bytes()
assert req['proof'].encode('utf-8')==(d/'PROOF.md').read_bytes()
checked=[]
for line in (d/'CHECKSUMS.sha256').read_text(encoding='utf-8-sig').splitlines():
    if not line.strip():continue
    h,n=line.split(maxsplit=1);n=n.lstrip('* ')
    assert sha((d/n).read_bytes())==h.lower(),n
    checked.append(n)
actual=get(d/'ACTUAL_RESPONSE.json');native=get(d/'NATIVE_VERIFICATION.json')
assert actual==native and actual['verdict']=='correct'
binding=get(d/'NATIVE_RETURN_BINDING.json')
assert binding['native_run_id']=='20261019T063700Z_a2ad27e6d41d'
assert binding['request_sha256']==sha((d/'REQUEST.json').read_bytes())
assert binding['native_verification_sha256']==sha((d/'NATIVE_VERIFICATION.json').read_bytes())
assert get(d/'OWNED_PROCESS_FINISHED.json')['native_run_id']==binding['native_run_id']
pub=get(root/'publication/LAST_PUBLICATION.json')
frozen=pub['files']['math/review_002/PROOF.md']
assert frozen['sha256']==sha((d/'PROOF.md').read_bytes())
record={
  'at':datetime.now(timezone.utc).isoformat(),
  'evidence_level':'RETHLAS_VERIFIED_SCOPED',
  'native_run_id':binding['native_run_id'],
  'verdict':'correct',
  'actual_native_return_at':binding['at'],
  'statement_sha256':sha((d/'STATEMENT.md').read_bytes()),
  'proof_sha256':sha((d/'PROOF.md').read_bytes()),
  'request_sha256':sha((d/'REQUEST.json').read_bytes()),
  'native_response_sha256':sha((d/'NATIVE_VERIFICATION.json').read_bytes()),
  'actual_response_sha256':sha((d/'ACTUAL_RESPONSE.json').read_bytes()),
  'raw_UTF8_inline_file_equality':True,
  'checksum_files_verified':checked,
  'fixed_proof_commit':frozen['remote_commit'],
  'fixed_proof_path':frozen['remote_path'],
  'accepted_scope':'Exactly frozen STATEMENT A-D: q-preserving seam/wall attachments; complete finite bank boundary -partial K_e and its zero TOTAL period; actual closed Xi_mu compensation I_sigma(Xi_mu)=-U_sigma^G and nonzero ambient germ; positive short translated whole-graph same-Q history passing the witnessed frozen-graph incidences. Complete inline dependencies reconstructed, no inherited verdict premise.',
  'excluded':['DERIVATION_003 full-gamma proposed bank sweep','DERIVATION_004 full-atlas/rim follow-on','hard/null graph continuation now exploring','whole-interval source cover through B_dagger','new useful middle outside complete old zero atlas','new original-pair exclusion','T_QN','general CB','Horizon/Lean'],
  'requested_model':'gpt-6-astra','requested_effort':'ultra',
  'verifier_service_tier':'UNKNOWN; no separate tier arg in installed native implementation',
  'backend_attestation':'UNKNOWN','canonical_changed':False,
  'new_middle_arrival':False,'new_original_pair_exclusion':False,
  'T_QN_closed':False,'general_CB_closed':False}
dest=d/'COORDINATOR_ACCEPTANCE.json'
assert not dest.exists(),'Append-only binding exists'
dest.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'bound':True,'verdict':record['verdict'],'native_run_id':record['native_run_id'],'proof_commit':record['fixed_proof_commit'],'raw_bytes_match':True,'checked_files':len(checked)}))
