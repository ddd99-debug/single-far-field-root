from pathlib import Path
import hashlib,json
P=Path(__file__).resolve().parent
root=P.parents[3]
foundation=(P.parent/'phase_038/F.md').read_bytes()
core=(P/'P_CORE.md').read_text(encoding='utf-8')
statement=(P/'S.md').read_text(encoding='utf-8')
proof=core+'\n\n'+foundation.decode('utf-8')
for name,content in [('SUBMITTED_STATEMENT.md',statement),('P.md',proof),('SUBMITTED_PROOF.md',proof)]:
    dest=P/name
    data=content.encode('utf-8')
    if dest.exists() and dest.read_bytes()!=data: raise RuntimeError('Refusing to overwrite changed exact input: '+name)
    dest.write_bytes(data)
req={'statement':statement,'proof':proof}
dest=P/'req1.json'; data=json.dumps(req,ensure_ascii=False,indent=2).encode('utf-8')
if dest.exists() and dest.read_bytes()!=data: raise RuntimeError('Refusing to change req1')
dest.write_bytes(data)
(P/'F.md').write_bytes(foundation)
binding={n:{'bytes':len((P/n).read_bytes()),'sha256':hashlib.sha256((P/n).read_bytes()).hexdigest()} for n in ['S.md','P_CORE.md','P.md','SUBMITTED_STATEMENT.md','SUBMITTED_PROOF.md','F.md','req1.json']}
binding['foundation_source']='phase_038/F.md; read completely; byte-exact copied'
binding['requested_model']='gpt-6-astra'; binding['requested_reasoning_effort']='ultra'
binding['hidden_backend']='UNVERIFIED'; binding['native_timeout_contract_seconds']=3600
(P/'EXACT_INPUT_BINDING.json').write_text(json.dumps(binding,indent=2),encoding='utf-8')
print(json.dumps(binding,indent=2))
