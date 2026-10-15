from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c138';R=M/'review_002'
sha=lambda b:hashlib.sha256(b).hexdigest()
response=json.loads((R/'ACTUAL_RESPONSE.json').read_bytes())
assert response['verdict']=='correct'
assert response['verification_report']['critical_errors']==[] and response['verification_report']['gaps']==[]
final=json.loads((R/'FINAL_PACKET_BINDING.json').read_bytes())
assert all(x['unchanged'] and sha((M/x['file']).read_bytes())==x['original_sha256'] for x in final['files'])
native=json.loads((R/'NATIVE_RETURN_BINDING.json').read_bytes());assert native['semantic_match'] is True
bindings=[]
for name in ('STATEMENT_PACKET_002.md','PROOF_PACKET_002.md','DEPENDENCIES_PACKET_002.md','review_002/REQUEST.json','review_002/ACTUAL_RESPONSE.json','review_002/NATIVE_REQUEST_BINDING.json','review_002/NATIVE_RETURN_BINDING.json','review_002/NATIVE_VERIFICATION.json','review_002/FINAL_PACKET_BINDING.json'):
    raw=(M/name).read_bytes();bindings.append({'path':name,'bytes':len(raw),'sha256':sha(raw)})
value={'at':datetime.now(timezone.utc).isoformat(),'verdict':'correct','evidence_level':'RETHLAS_VERIFIED','scope':'Exactly the full T_sph in immutable STATEMENT_PACKET_002.md; sphere versus any admissible smooth CB strict-inner obstacle containing the center, same original coefficient-one plane.',
    'T_sph':'PROVED_WITH_ACTUAL_INDEPENDENT_NATIVE_CORRECT_VERDICT','general_N':'UNRESOLVED','general_CB':'UNRESOLVED',
    'no_Lean_or_Horizon_proof':True,'canonical_changed':False,'all_frozen_files_unchanged':True,
    'native_run_id':native['native_run_id'],'actual_return_time':json.loads((R/'RESPONSE_BINDING.json').read_bytes())['at'],
    'independent_review002_dependency_provenance_limit':'The verifier reported named historical C059 files unavailable in its workspace and did not authenticate historical hashes or acceptance metadata. It directly checked the displayed mathematical content, including radiation and physical identification; no prior acceptance label carries its verdict.',
    'separate_dependency_provenance':'This run SOURCE_BINDINGS_001/002 bind actual remote C059 bytes. Actual review001 expressly authenticated its C059 S/P source hashes. Do not attribute that source authentication to review002.',
    'post_freeze_author_notes':'AUTHOR_RESEARCH; no automatic acceptance inheritance','world_first_claim':False,'bindings':bindings}
p=M/'COORDINATOR_ACCEPTANCE_PACKET_002.json';assert not p.exists();p.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'scope':'T_sph only','verdict':'correct','bindings':len(bindings),'dependency_provenance_limit_preserved':True}))
