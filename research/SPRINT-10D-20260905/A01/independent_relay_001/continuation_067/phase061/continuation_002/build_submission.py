from pathlib import Path
import json, hashlib, datetime

B=Path(__file__).resolve().parent
root=B.parents[3]
old=B.parent.parent/'phase_033'/'P.md'
text=old.read_bytes().decode('utf-8')
contact=text[text.index('# Exposed component rigidity for the original physical pair'):text.index('# New topology, whole-field construction and source proof')]
topo=text[text.index('## 2. Elementary separation facts in the stated smooth class'):text.index('## 3. Exposed components exhaust the union when T is empty')]
appendix='# Appendix F: exact carrying old contact proof and separation argument\n\nThe following source excerpts are copied verbatim at the decoded-text level, including historical E notation and historical scope. Only newline representation is normalized to LF in this new submission. Their application to O is proved in the new core. Source: phase_033/P.md. No verifier verdict is a dependency.\n\n'+contact+'\n'+topo
appendix=appendix.replace('\r\n','\n')
(B/'F.md').write_bytes(appendix.encode('utf-8'))
s=(B/'S.md').read_bytes().decode('utf-8').replace('\r\n','\n')
core=(B/'P_CORE.md').read_bytes().decode('utf-8').replace('\r\n','\n')
p=core+'\n\n'+appendix+'\n\n# Main scoped statement\n\n'+s
for name,val in [('P.md',p),('SUBMITTED_STATEMENT.md',s),('SUBMITTED_PROOF.md',p)]:
    (B/name).write_bytes(val.encode('utf-8'))
req={'statement':s,'proof':p}
(B/'req1.json').write_bytes(json.dumps(req,ensure_ascii=False,indent=2).encode('utf-8'))
def rec(path):
    v=path.read_bytes();return {'path':path.name,'bytes':len(v),'sha256':hashlib.sha256(v).hexdigest(),'CRLF':v.count(b'\r\n')}
binding={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'source033':{'path':'results/c018_original/C018_NATIVE_LEAD_001/phase_033/P.md',**{k:v for k,v in rec(old).items() if k!='path'}},'submitted':[rec(B/'SUBMITTED_STATEMENT.md'),rec(B/'SUBMITTED_PROOF.md')],'dependency_policy':'exact selected proof text, LF representation; historical theorem not broadened; adaptation in core','tool_args_exact':True,'timeout_seconds_existing':3600}
(B/'INPUT_BINDING.json').write_bytes(json.dumps(binding,ensure_ascii=False,indent=2).encode('utf-8'))
print(json.dumps(binding,ensure_ascii=False))
