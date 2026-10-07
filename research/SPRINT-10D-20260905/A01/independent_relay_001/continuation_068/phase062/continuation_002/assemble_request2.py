from pathlib import Path
import hashlib,json,datetime
b=Path('results/c018_original/C018_NATIVE_LEAD_001/phase_062/continuation_002')
sha=lambda x:hashlib.sha256(x).hexdigest()
s=(b/'S2.md').read_bytes()
core=(b/'P2_CORE.md').read_bytes()
dep_s=(b/'SUBMITTED_STATEMENT.md').read_bytes()
dep_p=(b/'SUBMITTED_PROOF.md').read_bytes()
p=core+b'\n\n# Complete carrying dependency: exact preceding A-E statement and proof\n\nThe complete proof, including its exact older dependency appendices, is supplied below. Its verification status is not a premise. The new candidate is F1-F3 only.\n\n'+dep_s+b'\n\n'+dep_p
for name,data in [('P2.md',p),('SUBMITTED_STATEMENT_REQ2.md',s),('SUBMITTED_PROOF_REQ2.md',p)]:
    q=b/name
    if q.exists(): raise RuntimeError('refuse overwrite '+name)
    q.write_bytes(data)
r={'statement':s.decode('utf-8'),'proof':p.decode('utf-8')}
(b/'req2.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf-8',newline='\n')
record={'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'prepared_not_dispatched','native_tool':'verify_proof_service','timeout_seconds_unchanged':3600,'new_scope':'F1-F3 only','statement':{'bytes':len(s),'sha256':sha(s)},'proof':{'bytes':len(p),'sha256':sha(p)},'dependencies':[{'path':'SUBMITTED_STATEMENT.md','bytes':len(dep_s),'sha256':sha(dep_s),'operation':'exact complete bytes included'},{'path':'SUBMITTED_PROOF.md','bytes':len(dep_p),'sha256':sha(dep_p),'operation':'exact complete bytes included'}],'request_utf8_strings_exact':True,'no_private_transcript_or_raw_http_claim':True}
(b/'INPUT_BINDING_REQ2.json').write_text(json.dumps(record,indent=2),encoding='utf-8',newline='\n')
print(json.dumps(record,indent=2))
