from pathlib import Path
import json,hashlib,datetime
b=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_062/continuation_002')
sha=lambda x:hashlib.sha256(x).hexdigest()
s=(b/'S2.md').read_bytes()
old='Let P₁,'.encode(); assert s.count(old)==1
s=s.replace(old,'Let N be a positive integer (N>=1), and let P₁,'.encode(),1)
core=(b/'P2_CORE.md').read_bytes()
core=core.replace(b'## 1. A finite embedded tree',b'Throughout F1 the finite ball collection is nonempty: N>=1.\n\n## 1. A finite embedded tree',1)
ds=(b/'SUBMITTED_STATEMENT.md').read_bytes(); dp=(b/'SUBMITTED_PROOF.md').read_bytes()
p=core+b'\n\n# Complete carrying dependency: exact preceding A-E statement and proof\n\nThe complete proof, including its exact older dependency appendices, is supplied below. Its verification status is not a premise. The new candidate is F1-F3 only.\n\n'+ds+b'\n\n'+dp
for name,raw in [('S2b.md',s),('P2b_CORE.md',core),('P2b.md',p),('SUBMITTED_STATEMENT_REQ2b.md',s),('SUBMITTED_PROOF_REQ2b.md',p)]:
    q=b/name
    if q.exists(): raise RuntimeError('refuse overwrite '+name)
    q.write_bytes(raw)
r={'statement':s.decode(),'proof':p.decode()}
(b/'req2b.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
rec={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'prepared_not_dispatched','actual_request_ordinal_when_dispatched':2,'old_req2_json_status':'prepared only; never dispatched; preserved','preflight_change':'explicit N>=1 in F1 and corresponding proof convention; no mathematical rejection','statement':{'bytes':len(s),'sha256':sha(s)},'proof':{'bytes':len(p),'sha256':sha(p)},'dependencies':[{'path':'SUBMITTED_STATEMENT.md','sha256':sha(ds),'bytes':len(ds)},{'path':'SUBMITTED_PROOF.md','sha256':sha(dp),'bytes':len(dp)}],'timeout_seconds_unchanged':3600}
(b/'INPUT_BINDING_REQ2b.json').write_text(json.dumps(rec,indent=2),encoding='utf-8',newline='\n')
script=(b/'bind_return.py').read_text(encoding='utf-8')
script=script.replace("req=json.loads((b/('req'+str(n)+'.json')).read_text(encoding='utf-8'))", "reqfile='req1.json' if n==1 else 'req2b.json'\nreq=json.loads((b/reqfile).read_text(encoding='utf-8'))")
script=script.replace("else 'SUBMITTED_STATEMENT_REQ2.md'", "else 'SUBMITTED_STATEMENT_REQ2b.md'")
script=script.replace("else 'SUBMITTED_PROOF_REQ2.md'", "else 'SUBMITTED_PROOF_REQ2b.md'")
(b/'bind_return_v2.py').write_text(script,encoding='utf-8',newline='\n')
print(json.dumps(rec,indent=2))
