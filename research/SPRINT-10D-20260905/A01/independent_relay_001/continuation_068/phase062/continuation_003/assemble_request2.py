from pathlib import Path
import json,hashlib,datetime
here=Path(__file__).resolve().parent
old=here.parents[1]/'phase_039'/'F.md'
def sha(b): return hashlib.sha256(b).hexdigest()
def put(name,b):
    p=here/name; assert not p.exists(),str(p); p.write_bytes(b)
def js(x): return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
s=(here/'S2.md').read_bytes(); core=(here/'P2_CORE.md').read_bytes(); dep=old.read_bytes()
p=core+b'\n\n---\n# EXACT OLD OUTGOING FOUNDATION: phase039/F.md\n\n'+dep
put('P2.md',p); put('SUBMITTED_STATEMENT_REQ2.md',s); put('SUBMITTED_PROOF_REQ2.md',p)
put('req2.json',js({'statement':s.decode('utf-8'),'proof':p.decode('utf-8')}))
binding={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'statement_bytes':len(s),'statement_sha256':sha(s),'proof_bytes':len(p),'proof_sha256':sha(p),'dependency':{'path':'results/c018_original/C018_NATIVE_LEAD_001/phase_039/F.md','bytes':len(dep),'sha256':sha(dep)},'old_phase039_A_read_in_full':'method antecedent; changed argument supplied completely in new P2_CORE; no verdict premise','encoding':'exact UTF8 bytes; no newline normalization','status':'PREPARED_NOT_DISPATCHED','request_ordinal_this_continuation':2,'stage_completed_baseline_before_this_request':5,'timeout_seconds':3600,'model':'gpt-6-astra','reasoning_effort':'ultra','backend':'UNVERIFIED'}
put('INPUT_BINDING_REQ2.json',js(binding)); print(json.dumps(binding,ensure_ascii=False))
