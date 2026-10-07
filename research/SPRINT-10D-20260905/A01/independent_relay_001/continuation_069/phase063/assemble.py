from pathlib import Path
import json, hashlib, datetime, urllib.request
P=Path(__file__).resolve().parent
root=P.parents[3]
old=P.parent/'phase_062'/'continuation_003'
source=(old/'SUBMITTED_PROOF.md').read_bytes()
def take(start,end=None):
    a=source.index(start.encode('utf8'))
    b=source.index(end.encode('utf8'),a) if end else len(source)
    return source[a:b]
sections=[
 ('Old full Green/multi-ball derivation',take('## 1. Domains, actual mass, and the two adjoints','## 3. Nonproportional complete far fields')),
 ('Old exact several-ball mass IFT and topology',take('## 5. Exact positive-radius mass correction and admissibility','## 6. Local finite-component control')),
 ('Old full remote small-ball remainder',take('## 2. Complete small-ball solve and uniform remote remainder','## 4. Optimization topology')),
 ('Old complete fixed outgoing foundation',take('# F. Complete outgoing and variational foundation'))]
parts=[(P/'P_CORE.md').read_bytes()]
records=[]
for title,b in sections:
    records.append({'title':title,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'source':'../phase_062/continuation_003/SUBMITTED_PROOF.md','source_sha256':hashlib.sha256(source).hexdigest(),'extraction':'exact contiguous bytes; no newline normalization'})
    parts += [('\n\n# DEPENDENCY APPENDIX: '+title+'\n\nThe following is a complete needed antecedent argument, reproduced with its original bytes. Its older labels and objective J remain contextual; no old verdict is a premise.\n\n').encode(),b]
proof=b''.join(parts)
(P/'P.md').write_bytes(proof)
(P/'DEPENDENCY_BINDING.json').write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding='utf8')
for name,data in [('SUBMITTED_STATEMENT.md',(P/'S.md').read_bytes()),('SUBMITTED_PROOF.md',proof)]:
    dest=P/name
    if dest.exists():raise RuntimeError('refusing to replace frozen submission '+name)
    dest.write_bytes(data)
request={'statement':(P/'SUBMITTED_STATEMENT.md').read_bytes().decode('utf8'),'proof':proof.decode('utf8')}
(P/'req1.json').write_text(json.dumps(request,ensure_ascii=False,indent=2),encoding='utf8')
binding={k:{'file':v,'bytes':len((P/v).read_bytes()),'sha256':hashlib.sha256((P/v).read_bytes()).hexdigest()} for k,v in [('statement','SUBMITTED_STATEMENT.md'),('proof','SUBMITTED_PROOF.md')]}
binding.update(prepared_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='prepared_not_dispatched',timeout_seconds=3600,timeout_policy='existing native service unchanged; schema exposes statement/proof only')
(P/'REQUEST_BINDING_REQ1.json').write_text(json.dumps(binding,indent=2),encoding='utf8')
try:
    with urllib.request.urlopen('http://127.0.0.1:8092/health',timeout=10) as q:b=q.read()
    (P/'HEALTH.exact.json').write_bytes(b)
    print('health',b.decode('utf8'))
except Exception as e:
    (P/'HEALTH_ERROR.txt').write_text(repr(e),encoding='utf8');print('health error',repr(e))
print(json.dumps(binding,ensure_ascii=False))
