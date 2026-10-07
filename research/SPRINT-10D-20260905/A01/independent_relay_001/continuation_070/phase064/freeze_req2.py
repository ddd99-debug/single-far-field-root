from pathlib import Path
import hashlib,json,datetime
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
s=(P/'S2.md').read_bytes(); core=(P/'P2_CORE.md').read_bytes()
ds=(P/'SUBMITTED_STATEMENT_REQ1.md').read_bytes(); dp=(P/'SUBMITTED_PROOF_REQ1.md').read_bytes()
assert sha(ds)=='cca0a92f25dc0e758905c3d4cb4d575c47050240fb28448098869131fd21e4b3'
assert sha(dp)=='6219798d834ba99e86ebed3b1db89bbe2d94e8b9ee39bf48e6860ed719541f42'
proof=core+b'\n\n# Exact complete carrying statement from request1 (dependency, not new claim)\n\n'+ds+b'\n\n# Exact complete carrying proof from request1, including its complete old dependencies\n\n'+dp
for name,b in [('SUBMITTED_STATEMENT_REQ2.md',s),('SUBMITTED_PROOF_REQ2.md',proof),('P2.md',proof)]:
    assert not (P/name).exists(),name
    (P/name).write_bytes(b)
req={'statement':s.decode('utf8'),'proof':proof.decode('utf8')}
(P/'request2_actual.json').write_bytes(json.dumps(req,ensure_ascii=False,indent=2).encode('utf8'))
binding={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage_request':2,'statement_file':'SUBMITTED_STATEMENT_REQ2.md','proof_file':'SUBMITTED_PROOF_REQ2.md','statement_bytes':len(s),'proof_bytes':len(proof),'statement_sha256':sha(s),'proof_sha256':sha(proof),'core_sha256':sha(core),'dependency_statement_sha256':sha(ds),'dependency_proof_sha256':sha(dp),'all_dependency_bytes_included':True,'native_timeout_seconds':3600,'timeout_changed':False,'scope':'new complete I-III only; original UNRESOLVED','status':'prepared, not yet dispatched'}
(P/'REQUEST_BINDING_ACTUAL_REQ2.json').write_bytes(json.dumps(binding,indent=2).encode('utf8'))
print(json.dumps(binding))
