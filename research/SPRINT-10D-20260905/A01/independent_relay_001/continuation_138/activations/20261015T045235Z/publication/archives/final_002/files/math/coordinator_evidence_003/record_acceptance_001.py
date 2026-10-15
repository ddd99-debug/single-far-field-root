from pathlib import Path
from datetime import datetime, timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];M=A/'native/generation/results/c138';R=M/'review_001'
result=json.loads((R/'ACTUAL_RESPONSE.json').read_bytes())
assert result['verdict']=='correct'
final=json.loads((R/'FINAL_PACKET_BINDING.json').read_bytes())
assert all(x['unchanged'] for x in final['files'])
files=[]
for name in ('STATEMENT_PACKET_001.md','PROOF_PACKET_001.md','DEPENDENCIES_PACKET_001.md','review_001/REQUEST.json','review_001/ACTUAL_RESPONSE.json','review_001/NATIVE_REQUEST_BINDING.json','review_001/NATIVE_RETURN_BINDING.json'):
    raw=(M/name).read_bytes();files.append({'path':name,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
out=M/'ACCEPTANCE_PACKET_001.json';assert not out.exists()
out.write_text(json.dumps({'at':datetime.now(timezone.utc).isoformat(),'evidence_level':'RETHLAS_VERIFIED','verdict':result['verdict'],
    'scope':'Only the exact restricted algebraic-meridian/open-algebraic-wall-patch theorem and its stated physical consequence in STATEMENT_PACKET_001.md.',
    'unrestricted_T_sph':'NOT_COVERED_BY_THIS_VERDICT','general_N':'UNRESOLVED','general_CB':'UNRESOLVED',
    'newer_common_curve_notes':'AUTHOR_RESEARCH; do not inherit packet001 acceptance','formalized':False,'canonical_modified':False,
    'actual_independent_native_return':True,'bindings':files},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'recorded':out.name,'scope':'restricted packet001 only'}))
