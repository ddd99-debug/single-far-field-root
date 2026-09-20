from pathlib import Path
import json,hashlib,datetime
P=Path(__file__).resolve().parent
source=(P.parent/'phase_062'/'continuation_003'/'SUBMITTED_PROOF.md').read_bytes()
def take(start,end=None):
    a=source.index(start.encode());b=source.index(end.encode(),a) if end else len(source);return source[a:b]
sections=[('Full fixed outgoing form',take('# F. Complete outgoing and variational foundation')),
 ('Complete physical exterior and rough-data argument',take('## 1. Direct exterior facts and rough dual fields','## 2. Local Dirichlet-to-Neumann kernel')),
 ('Old complete physical shape responses',take('## 3. Smooth physical normal graphs and complete first/second response','## 4. Exact real adjoint and the fixed-plane phase facts'))]
proof=(P/'P2_CORE.md').read_bytes();bindings=[]
for name,b in sections:
    proof+=('\n\n# EXACT DEPENDENCY APPENDIX: '+name+'\n\nAntecedent proof, not a new result or verdict premise. Old labels retain their original context; the new Banach-space and moving-target argument is supplied in full above.\n\n').encode()+b
    bindings.append({'name':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'source':'../phase_062/continuation_003/SUBMITTED_PROOF.md','source_sha256':hashlib.sha256(source).hexdigest(),'newline_policy':'exact contiguous source bytes'})
(P/'P2.md').write_bytes(proof)
for name,b in [('SUBMITTED_STATEMENT_REQ2.md',(P/'S2.md').read_bytes()),('SUBMITTED_PROOF_REQ2.md',proof)]:
    p=P/name
    if p.exists():raise RuntimeError('frozen input exists '+name)
    p.write_bytes(b)
req={'statement':(P/'SUBMITTED_STATEMENT_REQ2.md').read_bytes().decode('utf8'),'proof':proof.decode('utf8')}
(P/'req2.json').write_text(json.dumps(req,ensure_ascii=False,indent=2),encoding='utf8')
(P/'DEPENDENCY_BINDING_REQ2.json').write_text(json.dumps(bindings,indent=2),encoding='utf8')
b={k:{'file':f,'bytes':len((P/f).read_bytes()),'sha256':hashlib.sha256((P/f).read_bytes()).hexdigest()} for k,f in [('statement','SUBMITTED_STATEMENT_REQ2.md'),('proof','SUBMITTED_PROOF_REQ2.md')]}
b.update(prepared_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='prepared_not_dispatched',timeout_seconds=3600)
(P/'REQUEST_BINDING_REQ2.json').write_text(json.dumps(b,indent=2),encoding='utf8')
print(json.dumps(b))
