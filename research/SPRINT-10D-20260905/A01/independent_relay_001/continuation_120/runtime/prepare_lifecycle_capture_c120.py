from pathlib import Path
import json,hashlib
from datetime import datetime,timezone
A=Path(r"G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120")
old=A.parent/'continuation_119/runtime/capture_completed_native_receipts.py'
src=old.read_text(encoding='utf-8')
src=src.replace('C119','C120').replace('c119','c120').replace('T024','T025').replace('01a110a4-502f-78a1-8008-cd9b1c70ad71','01a11102-a7a3-7be0-b693-480aeefbc748')
start=src.index("roles = load(P/'ROLE_REGISTRY.json')")
end=src.index("\ngets = {N:",start)
roleblock="""roles = load(P/'ROLE_REGISTRY.json')
closes = []
expected_roles = {
 'A':'01a11106-5639-7a82-9419-d07fae66d36a',
 'B':'01a11106-5c91-7193-a99c-1e574ffe1c92',
 'C':'01a11106-62bf-7d71-be4d-3160814c04a7',
 'R1':'01a11133-a1eb-73e1-963a-9450ee31b94e',
 'R2':'01a11133-a780-7361-b8e4-9d2515c7bbff'}
def lineage_file(stem):
 matches = [f for f in (P/'prompt_lineage').iterdir()
            if f.name.lower().replace('.', '_') == stem.lower().replace('.', '_')]
 assert len(matches)==1,(stem,[f.name for f in matches])
 return matches[0]
for tag, aid in expected_roles.items():
 spawn_q = lineage_file('spawn_'+tag+'_args.json')
 spawn_r = lineage_file('spawn_'+tag+'_return.json')
 request=load(spawn_q); returned=load(spawn_r)['result']
 assert request['model']=='gpt-6-astra'
 assert request['reasoning_effort']=='ultra' and request['fork_context'] is False
 assert returned['agent_id']==aid
 close_q=lineage_file('close_'+tag+'_args.json')
 close_r=lineage_file('close_'+tag+'_return.json')
 assert load(close_q)['target']==aid
 ret=load(close_r)
 assert set(ret['previous_status'])=={'completed'}
 closes.append({'role':('AUTHOR_' if tag in ('A','B','C') else 'NONAUTHOR_')+tag,
                'agent_id':aid,'receipt':close_r.relative_to(P).as_posix(),
                'sha256':sha(close_r.read_bytes()),'previous_status':'completed',
                'close_request_sha256':sha(close_q.read_bytes()),
                'spawn_request_sha256':sha(spawn_q.read_bytes()),
                'spawn_return_sha256':sha(spawn_r.read_bytes()),
                'requested_model':'gpt-6-astra','requested_effort':'ultra',
                'execution_backend':'UNKNOWN'})
for r in ('R1','R2'):
 assert (P/'reviews'/r/'FIRST_REPORT_FREEZE.json').is_file()
 assert (P/'reviews'/r/'REPORT_PACKET005_FREEZE.json').is_file()
assert len(closes)==5
"""
src=src[:start]+roleblock+src[end:]
src=src.replace("'owned_reviewers': 0","'owned_reviewers': 2").replace("'T0': '2026-10-06T09:49:19Z'","'T0': '2026-10-06T11:35:32Z'").replace("'automatic_C120': False","'automatic_C121': False").replace("'reviews': 0","'reviews': 2")
src=src.replace("'authors_closed': 3,","'authors_closed': 3, 'reviewers_closed': 2,")
assert "nonauthor_reviewers'] == 0" not in src
assert "'owned_reviewers': 2" in src
dest=A/'runtime/capture_completed_native_receipts.py'
assert not dest.exists()
dest.write_text(src,encoding='utf-8',newline='\n')
receipt={'schema':'c120-supported-existing-entry-adaptation-v1','at':datetime.now(timezone.utc).isoformat(),
         'source':str(old),'source_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),
         'destination':str(dest),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),
         'adaptation':'C120/T025 actual turn and T0; actual 3-author/2-nonauthor spawn and normal-close RPC checks. All existing same-goal/objective/counter/pause and visible-source-only guards retained.',
         'executed':False,'new_model_service_Goal_database_or_remote_actions':False}
out=A/'runtime/LIFECYCLE_CAPTURE_ENTRY_ADAPTATION.json'
assert not out.exists();out.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'adapted_source_sha256':receipt['sha256'],'executed':False}))
