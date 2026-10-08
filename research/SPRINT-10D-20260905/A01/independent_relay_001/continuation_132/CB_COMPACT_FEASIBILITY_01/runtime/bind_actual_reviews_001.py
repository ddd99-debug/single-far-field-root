"""Read and bind actual immutable packet, initial cold reports and normal-close receipts.
No mathematical/model/network/Goal/Git operation. Hashes do not establish truth.
"""
from pathlib import Path
from datetime import datetime, timezone
import json,hashlib
B=Path(__file__).resolve().parents[1]
R=B.parents[1]
P=R/'continuation_097/native/generation/results/c018_topology/T037'
load=lambda f:json.loads(f.read_bytes())
sha=lambda b:hashlib.sha256(b).hexdigest()
def row(f):
 b=f.read_bytes();return {'path':f.relative_to(P).as_posix(),'bytes':len(b),'sha256':sha(b)}
packet=P/'review_packet001'
for line in (packet/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
 digest,name=line.split(maxsplit=1)
 assert sha((packet/name.strip()).read_bytes())==digest,name
r1=load(P/'reviews/R1/BINDING.json')
assert r1['first_unsupported_carrying_implication']=='NONE_FOUND' and r1['reading_status']=='FULL'
assert r1['peer_exposure'] is False and r1['service_called'] is False
for r in r1['inputs']:
 b=(packet/r['file']).read_bytes();assert len(b)==r['bytes'] and sha(b)==r['sha256']
for r in r1['frozen_outputs']:
 b=(P/'reviews/R1'/r['file']).read_bytes();assert len(b)==r['bytes'] and sha(b)==r['sha256']
r2=load(P/'reviews/R2/REVIEW_FREEZE.json')
assert r2['first_gap']=='NONE' and r2['initial_report_frozen'] and r2['read_scope']=='FULL'
assert sha((P/'reviews/R2/INITIAL_REPORT.md').read_bytes())==r2['initial_report_sha256']
for r in r2['packet_recheck']:
 assert sha((packet/r['name']).read_bytes())==r['sha256'] and r['match']
for lane in ('R1','R2'):
 e=load(P/f'reviews/{lane}/EXPOSURE.json')
 assert e['requested_model']=='gpt-6-astra' and e['requested_reasoning_effort']=='ultra'
 assert not e.get('other_reviewer_reports_read',False)
 assert not e.get('peer_reports_read',[])
 for line in (P/f'reviews/{lane}/CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
  digest,name=line.split(maxsplit=1)
  assert sha((P/f'reviews/{lane}'/name.strip()).read_bytes())==digest,name
closings=['A_019_CLOSE_RETURN.json','B_015_CLOSE_RETURN.json','C_017_CLOSE_RETURN.json','R1_008_CLOSE_RETURN.json','R2_008_CLOSE_RETURN.json']
close_rows=[]
for name in closings:
 f=P/'prompt_lineage'/name;o=load(f);body=o.get('return',o)
 assert isinstance(body['previous_status'],dict) and 'completed' in body['previous_status'],name
 close_rows.append(row(f))
input_rows=[row(f) for f in sorted(packet.iterdir()) if f.is_file()]
report_rows=[]
for lane in ('R1','R2'):
 for f in sorted((P/f'reviews/{lane}').iterdir()):
  if f.is_file():report_rows.append(row(f))
receipt={'observed_utc':datetime.now(timezone.utc).isoformat(),'same_native':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','full_packet_inputs':input_rows,'actual_cold_artifacts':report_rows,'actual_normal_close_receipts':close_rows,'first_carrying_gap_R1':'NONE_FOUND','first_carrying_gap_R2':'NONE','current_owned_roles_completed_then_normally_closed':5,'hashes_not_semantic_proof':True,'service_verdict':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED','global_requests':'UNKNOWN_UNTOUCHED'}
dest=B/'runtime/ROOT_ACTUAL_COLD_BINDINGS_001.json'
assert not dest.exists();dest.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({k:v for k,v in receipt.items() if k not in {'full_packet_inputs','actual_cold_artifacts','actual_normal_close_receipts'}}))
