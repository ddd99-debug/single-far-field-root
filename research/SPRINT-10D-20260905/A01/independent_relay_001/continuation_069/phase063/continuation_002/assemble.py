from pathlib import Path
import hashlib,json,datetime,urllib.request
P=Path(__file__).resolve().parent
phase=P.parent
old=phase.parent/'phase_062'/'continuation_003'/'SUBMITTED_PROOF.md'
old_b=old.read_bytes()
assert hashlib.sha256(old_b).hexdigest()=='8648f2b092f1805954a479e24a0ebd4bb771f8d59d70ab537bfa4d5524faa2b1'
f=old_b[old_b.index(b'# F. Complete outgoing and variational foundation'):]
p0=(phase/'P_CORE.md').read_bytes()
a=p0.index(b'## 0. Physical scope and the retained old matching interface')
b=p0.index(b'## 1. Fixed-background potentials and the actual several-ball family')
match=p0[a:b]
proof=(P/'P_CORE.md').read_bytes();records=[]
for title,data,source,full in [('Complete old outgoing foundation',f,str(old.relative_to(P.parents[4])),old_b),('Exact accepted old matching and signed TRACE_BRIDGE',match,'../P_CORE.md',p0)]:
    proof+=('\n\n# EXACT COMPLETE DEPENDENCY: '+title+'\n\nAntecedent proof, supplied in full; no old verdict is a premise. Its notation is interpreted by the fully specified current fixed physical shell.\n\n').encode()+data
    records.append({'title':title,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),'source':source,'source_sha256':hashlib.sha256(full).hexdigest(),'newline_policy':'exact contiguous bytes'})
(P/'P.md').write_bytes(proof)
for name,data in [('SUBMITTED_STATEMENT.md',(P/'S.md').read_bytes()),('SUBMITTED_PROOF.md',proof)]:
    q=P/name
    if q.exists():raise RuntimeError('Frozen submission exists; no overwrite '+name)
    q.write_bytes(data)
req={'statement':(P/'SUBMITTED_STATEMENT.md').read_bytes().decode('utf8'),'proof':proof.decode('utf8')}
(P/'req1.json').write_text(json.dumps(req,ensure_ascii=False,indent=2),encoding='utf8')
(P/'DEPENDENCY_BINDING.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
bind={key:{'file':name,'bytes':len((P/name).read_bytes()),'sha256':hashlib.sha256((P/name).read_bytes()).hexdigest()} for key,name in [('statement','SUBMITTED_STATEMENT.md'),('proof','SUBMITTED_PROOF.md')]}
bind.update(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='prepared_not_dispatched',continuation_request=1,stage_prior_dispatched=2,timeout_seconds=3600,timeout_policy='existing native configuration unchanged; tool schema statement/proof only')
(P/'REQUEST_BINDING.json').write_text(json.dumps(bind,indent=2),encoding='utf8')
try:
    with urllib.request.urlopen('http://127.0.0.1:8092/health',timeout=10) as r:h=r.read()
    (P/'HEALTH.exact.json').write_bytes(h);print('health',h.decode('utf8'))
except Exception as e:
    (P/'HEALTH_ERROR.txt').write_text(repr(e),encoding='utf8');print('health_error',repr(e))
print(json.dumps(bind))
