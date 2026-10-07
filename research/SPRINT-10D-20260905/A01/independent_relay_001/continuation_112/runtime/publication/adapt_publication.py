"""Stage literals only in the corrected existing private additive publication flow."""
from pathlib import Path
import hashlib,json
H=Path(__file__).resolve().parent;OLD=H.parents[2]/'continuation_111/runtime/publication';rows=[]
for name in ('c111_contract.py','publish_stage.py','inspect_and_bind_current_whitespace.py','curate_stage.py'):
    src=OLD/name;raw=src.read_bytes();s=raw.decode('utf-8')
    if name=='publish_stage.py':
        s=s.replace("old_tail='<!-- A01-C110-T -->\\nC110: #89; CB/SC UNRESOLVED.'","old_tail='__PREVIOUS_PR_TAIL__'")
    s=s.replace('cbaa32ae53820cfde99cb9facde4fa1bc324070b','857275ddc587476f7c5d1e0b0cca7c0084ee7902')
    s=s.replace('C111','C112').replace('c111','c112').replace('continuation_111','continuation_112').replace('T016','T017').replace('stage111.index','stage112.index')
    if name=='publish_stage.py':
        s=s.replace("old_tail='__PREVIOUS_PR_TAIL__'","old_tail='<!-- A01-C111-T -->\\nC111: #89; CB/SC UNRESOLVED.'")
        s=s.replace('Archive C112 actual signed feedback and transverse control research','Archive C112 actual chart renewal and protected continuation research')
    dst=H/name.replace('c111','c112');assert not dst.exists();dst.write_bytes(s.encode())
    rows.append({'source':str(src),'source_sha256':hashlib.sha256(raw).hexdigest(),'destination':dst.name,'destination_sha256':hashlib.sha256(dst.read_bytes()).hexdigest()})
(H/'HELPER_ADAPTATION.json').write_text(json.dumps({'schema':'c112-stage-only-publication-adaptation-v1','baseline':'857275ddc587476f7c5d1e0b0cca7c0084ee7902','adapted':rows,'old_sources_changed':False,'platform_or_policy_changed':False,'Git_or_API_mutations':False,'current_adjudication_required':True},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'stage':'C112','adapted':len(rows),'Git_or_API_mutations':False}))
