from pathlib import Path
import json,hashlib,datetime
W=Path.cwd().resolve(); P=Path(__file__).resolve().parent
rows=json.loads((W/'staged_continuation/terminal_stage_20260921b/BASELINE_INPUT_BINDING.json').read_text(encoding='utf8'))
out=[]
for x in rows:
    p=(P.parent/'phase_063'/x['relative']).resolve()
    assert p.is_relative_to(W),'outside workspace path rejected'
    b=p.read_bytes(); actual=hashlib.sha256(b).hexdigest()
    out.append({'relative':x['relative'],'bytes':len(b),'sha256':actual,'matches':len(b)==x['bytes'] and actual==x['sha256']})
d={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline':'bc487dea0bd96ac98af8a765e09fbb7315dbdce5','scope':'17 supplied byte bindings only; no historical proof reaudit or Git query','all_match':all(x['matches'] for x in out),'entries':out}
assert not (P/'BASELINE_PRESERVATION_CHECK.json').exists()
(P/'BASELINE_PRESERVATION_CHECK.json').write_bytes(json.dumps(d,indent=2).encode('utf8'))
print(json.dumps({'utc':d['utc'],'count':len(out),'all_match':d['all_match']}))
assert d['all_match']
