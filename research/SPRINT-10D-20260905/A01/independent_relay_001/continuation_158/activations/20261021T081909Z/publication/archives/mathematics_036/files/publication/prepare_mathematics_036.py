"""Append actual independent acceptance and all public audit evidence."""
from pathlib import Path
from datetime import datetime,timezone
import json
def lp(p):
 s=str(Path(p).absolute());return Path(s if s.startswith('\\\\?\\') else '\\\\?\\'+s)
A=lp(Path(__file__).resolve().parents[1]);P=A/'publication'
acc=json.loads((A/'coordinator/accepted_math_001/ACCEPTANCE.json').read_bytes())
assert acc['A158_full_scope_accepted'] and acc['native_verdict']=='correct'
assert json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes())['native_verifications_inflight']==0
items={x['logical']:x for x in json.loads((P/'PUBLISH_SELECTION.json').read_bytes())['files']}
def add(p,n):
 assert p.is_file();items[n]=dict(source=p.relative_to(A).as_posix(),logical=n)
for p in (A/'coordinator/accepted_math_001').rglob('*'):
 if p.is_file():add(p,p.relative_to(A).as_posix())
for p in (A/'coordinator/review_packet_001').iterdir():
 if p.is_file():add(p,p.relative_to(A).as_posix())
for n in ('read_live_status_036.py','complete_scoped_goal_039.py','build_dependency_links_040.py',
          'DEPENDENCY_LINKS_040.md','DEPENDENCY_LINKS_040.json','accept_complete_math_041.py'):
 add(A/'coordinator'/n,'coordinator/'+n)
for p in (A/'runtime/native_review002').iterdir():
 if p.is_file():add(p,p.relative_to(A).as_posix())
add(A/'runtime/ROLE_REGISTRY.json','runtime/ROLE_REGISTRY.json')
for n in ('PUBLISHED.json','REMOTE_READBACK.json'):
 add(P/'snapshots/complete_candidate_035'/n,'publication/prior_complete_candidate_035/'+n)
add(P/'prepare_mathematics_036.py','publication/prepare_mathematics_036.py')
sel=dict(at=datetime.now(timezone.utc).isoformat(),
 mathematical_status='COMPLETE A158 independently accepted: CERTIFIED_NUMERIC under explicit arithmetic premises; native correct20261021T103704Z_99a561aecdbb; full0<rho<1,0<k<=20,six axes; final archive/Goal closeout pending',
 verdict='COMPLETED_CERTIFIED_NUMERIC_MATHEMATICS',files=list(items.values()))
(P/'PUBLISH_SELECTION.json').write_text(json.dumps(sel,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(logical_files=len(items),A158_full_scope_accepted=True,native_inflight=0)))
