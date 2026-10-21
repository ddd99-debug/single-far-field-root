"""Compact read-only status; never reads private CLI transcript text."""
from pathlib import Path
from datetime import datetime,timezone
import json,importlib.util
A=Path(__file__).resolve().parents[1];R=A/'runtime';V=A/'native/verification';P=A/'publication'
spec=importlib.util.spec_from_file_location('id036',R/'process_identity_016.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes());roles=[]
for x in reg['roles']:
 roles.append(dict(role=x['role'],state=x['state'],identities_live=[g.process_time(p['pid'])==p['creation_time_100ns'] for p in x['owned_processes']]))
rid=json.loads((R/'native_review002/ACTUAL_REQUEST.json').read_bytes())['run_id']
review=dict(run_id=rid,actual_return_exists=(R/'native_review002/ACTUAL_RETURN.json').exists(),
 tool_failure_exists=(R/'native_review002/TOOL_FAILURE.json').exists())
f=V/'results'/rid/'verification.json'
if f.exists():
 d=json.loads(f.read_bytes());review.update(verdict=d.get('verdict'),errors=len(d.get('verification_report',{}).get('critical_errors',[])),gaps=len(d.get('verification_report',{}).get('gaps',[])))
review['artifacts']=[dict(name=p.name,bytes=p.stat().st_size,mtime_utc=datetime.fromtimestamp(p.stat().st_mtime,timezone.utc).isoformat()) for p in (V/'results'/rid).iterdir() if p.is_file()]
review['memory_counts']={p.name:sum(1 for _ in p.open(encoding='utf8')) for p in (V/'memory'/rid).glob('*.jsonl')}
pub=dict(writer_lock_exists=(P/'WRITER.lock').exists(),last_readback_commit=json.loads((P/'LAST_PUBLICATION.json').read_bytes())['commit'])
q=P/'snapshots/complete_candidate_035/PUBLISHED.json'
if q.exists():pub['candidate_commit']=json.loads(q.read_bytes())['commit']
print(json.dumps(dict(at=datetime.now(timezone.utc).isoformat(),native_inflight=reg['native_verifications_inflight'],roles=roles,review=review,publication=pub),indent=2))
