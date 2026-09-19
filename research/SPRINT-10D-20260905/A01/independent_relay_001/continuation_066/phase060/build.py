from pathlib import Path
import hashlib, json, datetime

OUT=Path(__file__).resolve().parent
ROOT=Path.cwd().resolve()
REF=ROOT/'staged_continuation/phase060_finite_20260920/reference059'
assert OUT == ROOT/'results/c018_original/C018_NATIVE_LEAD_001/phase_060'

def sha(b): return hashlib.sha256(b).hexdigest()
statement=(OUT/'S.md').read_bytes()
core=(OUT/'P_CORE.md').read_bytes()
old_s=(REF/'SUBMITTED_STATEMENT.md').read_bytes()
old_p=(REF/'SUBMITTED_PROOF.md').read_bytes()
sep1=b'\n\n# APPENDIX: EXACT PHASE059 SUBMITTED STATEMENT (historical dependency)\n\n'
sep2=b'\n\n# APPENDIX: EXACT PHASE059 SUBMITTED PROOF (complete carrying text)\n\n'
proof=core+sep1+old_s+sep2+old_p
(OUT/'P.md').write_bytes(proof)
(OUT/'SUBMITTED_STATEMENT.md').write_bytes(statement)
(OUT/'SUBMITTED_PROOF.md').write_bytes(proof)
request={'statement':statement.decode('utf-8'),'proof':proof.decode('utf-8')}
(OUT/'req1.json').write_bytes((json.dumps(request,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
bindings={
 'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'fixed_reference_commit':'300c05cab76134b847b0c228190a816cc3d50f32',
 'encoding':'UTF-8; read_bytes/decode preserves existing newline bytes; JSON semantic strings round-trip byte-exactly',
 'statement':{'file':'SUBMITTED_STATEMENT.md','bytes':len(statement),'sha256':sha(statement)},
 'proof':{'file':'SUBMITTED_PROOF.md','bytes':len(proof),'sha256':sha(proof)},
 'new_core':{'file':'P_CORE.md','bytes':len(core),'sha256':sha(core)},
 'dependency_statement':{'path':str((REF/'SUBMITTED_STATEMENT.md').relative_to(ROOT)),'bytes':len(old_s),'sha256':sha(old_s),'offset_in_proof':len(core)+len(sep1)},
 'dependency_proof':{'path':str((REF/'SUBMITTED_PROOF.md').relative_to(ROOT)),'bytes':len(old_p),'sha256':sha(old_p),'offset_in_proof':len(core)+len(sep1)+len(old_s)+len(sep2)},
 'native_tool':'mcp__reasoning_agent__verify_proof_service',
 'requested_existing_service_timeout_seconds':3600,
 'tool_schema_timeout_argument':False,
 'service_endpoint':'http://127.0.0.1:8092/verify',
 'role':{'model':'gpt-6-astra','reasoning_effort':'ultra','backend_identity':'UNVERIFIED'},
}
assert request['statement'].encode('utf-8') == statement
assert request['proof'].encode('utf-8') == proof
for key, b in [('dependency_statement',old_s),('dependency_proof',old_p)]:
    offset=bindings[key]['offset_in_proof']
    assert proof[offset:offset+len(b)] == b
(OUT/'EXACT_INPUT_BINDING.json').write_bytes((json.dumps(bindings,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
(OUT/'REQUEST_STATUS.json').write_text(json.dumps({'request':'req1','status':'PREPARED_NOT_CALLED','fresh_requests_executed':0,'pending':False,'mature_scope':'phase060 S only; original unresolved','timeout_seconds_requested':3600},indent=2),encoding='utf-8')
print(json.dumps(bindings,ensure_ascii=True,indent=2))
