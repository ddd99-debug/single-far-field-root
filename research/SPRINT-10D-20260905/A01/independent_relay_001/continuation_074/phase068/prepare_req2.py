from pathlib import Path
import json,hashlib,datetime
b=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_068')
def sha(v): return hashlib.sha256(v).hexdigest()
core=(b/'P_CORE_REQ2.md').read_bytes().decode('utf-8')
old='This proves new B and finishes the two proposed statements.'
assert core.count(old)==1
core=core.replace(old,'This proves new B; section 7 proves the further joint-neighborhood statement C.')
(b/'P_CORE_REQ2.md').write_bytes(core.encode('utf-8'))
deps=[];parts=[core]
for label,name in [('COMPLETE FIRST STATEMENT','SUBMITTED_STATEMENT.md'),('COMPLETE FIRST PROOF INCLUDING C033 AND F040','SUBMITTED_PROOF.md')]:
    raw=(b/name).read_bytes();deps.append({'source':name,'bytes':len(raw),'sha256':sha(raw)})
    parts.append('\n\n# '+label+' — EXACT CARRYING TEXT\n\n'+raw.decode('utf-8'))
proof=''.join(parts)
statement=(b/'S_REQ2.md').read_bytes().decode('utf-8')
for name,value in [('P_REQ2.md',proof),('SUBMITTED_STATEMENT_REQ2.md',statement),('SUBMITTED_PROOF_REQ2.md',proof)]:
    p=b/name
    assert not p.exists()
    p.write_bytes(value.encode('utf-8'))
req={'statement':statement,'proof':proof}
(b/'req2.json').write_bytes(json.dumps(req,ensure_ascii=False,indent=2).encode('utf-8'))
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'prepared_not_dispatched','scope':'new exact A-C general contact/balanced torus/joint full-response neighborhood','timeout_seconds':3600,'inputs':{k:{'bytes':len(v.encode()),'sha256':sha(v.encode()),'CRLF_count':v.count('\r\n')} for k,v in req.items()},'dependencies':deps,'representation':'Exact UTF-8 strings and complete exact earlier submitted statement/proof. No historical verdict is used as a premise.'}
(b/'REQUEST_BINDING_REQ2_PREPARED.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
with (b/'REQ2_PREPARATION_NOTES.md').open('a',encoding='utf-8') as f:
    f.write('\nBefore freezing, the old two-proposed-statements phrase was replaced explicitly by a reference to section7 proving C. The PRE_EXTENSION version preserves the old wording; no postsubmission change was made.\n')
print(json.dumps(out,indent=2))
