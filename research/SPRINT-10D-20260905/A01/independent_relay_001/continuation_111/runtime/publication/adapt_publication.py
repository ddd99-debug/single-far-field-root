"""C111 literals only, retaining the existing private additive publisher gates."""
from pathlib import Path
import hashlib,json
H=Path(__file__).resolve().parent;OLD=H.parents[2]/'continuation_110/runtime/publication';rows=[]
for name in ('c110_contract.py','publish_stage.py','inspect_and_bind_current_whitespace.py','curate_stage.py'):
    src=OLD/name;raw=src.read_bytes();s=raw.decode('utf-8')
    s=s.replace('215e54d7d8a09a54c02757001b024d0c7838bde9','cbaa32ae53820cfde99cb9facde4fa1bc324070b')
    s=s.replace('C111','__NEXT_C__').replace('c111','__next_c__')
    s=s.replace('C110','C111').replace('c110','c111').replace('T015','T016').replace('stage110.index','stage111.index')
    s=s.replace('__NEXT_C__','C112').replace('__next_c__','c112')
    s=s.replace('A01-C109-T','A01-C110-T').replace('C109: #89; CB/SC UNRESOLVED.','C110: #89; CB/SC UNRESOLVED.')
    s=s.replace('native_execution_002','native_execution_001')
    if name=='publish_stage.py':
        s=s.replace('Archive C111 actual real compatibility and source-specific research boundary','Archive C111 actual signed feedback and transverse control research')
    dst=H/name.replace('c110','c111');assert not dst.exists();dst.write_bytes(s.encode())
    rows.append({'source':str(src),'source_sha256':hashlib.sha256(raw).hexdigest(),'destination':dst.name,'destination_sha256':hashlib.sha256(dst.read_bytes()).hexdigest()})
(H/'HELPER_ADAPTATION.json').write_text(json.dumps({'schema':'c111-stage-only-publication-adaptation-v1','baseline':'cbaa32ae53820cfde99cb9facde4fa1bc324070b','adapted':rows,'old_sources_changed':False,'platform_or_policy_changed':False,'Git_or_API_mutations':False,'current_adjudication_required':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'stage':'C111','adapted':len(rows),'Git_or_API_mutations':False}))
