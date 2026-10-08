from pathlib import Path
import json, hashlib
from datetime import datetime, timezone

B=Path(__file__).resolve().parent.parent
P=B.parents[1]/'continuation_097/native/generation/results/c018_topology/T033'
O=B/'runtime/ROOT_COLD_BINDING_CHECK_002.json'
assert not O.exists()
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(root,row):
    b=(root/row['path']).read_bytes()
    return {'path':row['path'],'bytes':len(b),'sha256':sha(b),'matches':len(b)==row['bytes'] and sha(b)==row['sha256']}
r=P/'final_reviews/R4'
binding=json.loads((r/'INITIAL_BINDING.json').read_bytes())
ii=[check(P/'final_candidate002',v) for v in binding['inputs']]
aa=[check(r,v) for v in binding['evidence']]
rr=check(r,binding['initial_report'])
scope=json.loads((r/'READ_SCOPE.json').read_bytes())
out={'observed_utc':datetime.now(timezone.utc).isoformat(),'operation':'read-only exact binding comparison; semantic proof reading and process status are separate','role':'R4','freeze':binding['freeze_utc'],'inputs':ii,'evidence':aa,'report':rr,'read_scope':[{'path':v['path'],'status':v['status'],'read_ranges':v['read_ranges'],'unread_ranges':v['unread_ranges'],'semantic_read':v['semantic_read']} for v in scope['files']]}
assert all(v['matches'] for v in ii+aa+[rr])
assert len(ii)==17
assert all(v['status']=='FULL' and not v['unread_ranges'] and v['semantic_read'] for v in scope['files'])
O.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'observed_utc':out['observed_utc'],'role':'R4','input_count':len(ii),'evidence_count':len(aa),'all_bytes_match':True,'report':rr},ensure_ascii=False))
