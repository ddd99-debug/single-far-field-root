"""Create the separate operational receipt only after mathematics readback."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util
A=Path(__file__).resolve().parents[2];P=A/'publication';C=A/'coordinator';D=C/'terminal_receipt_001'
assert not D.exists()
rbpath=P/'snapshots/mathematics_002/REMOTE_READBACK.json';raw=rbpath.read_bytes();rb=json.loads(raw)
assert rb['remote_all_bytes_equal'] and all(x['exact'] for x in rb['files'])
assert rb['C064_absent'] and rb['PR91_preserved'] and rb['local_head_index_branch_policy_preserved']
last=json.loads((P/'LAST_PUBLICATION.json').read_bytes());assert last['head']==rb['head']
acc=json.loads((C/'accepted_math_001/ACCEPTANCE.json').read_bytes())
assert acc['evidence_grade']=='CERTIFIED_NUMERIC' and acc['native_verdict']=='correct'
reg=json.loads((A/'runtime/ROLE_REGISTRY.json').read_bytes());assert reg['native_verifications_inflight']==0
spec=importlib.util.spec_from_file_location('guard027',A/'runtime/goal_resource_guard_003.py')
guard=importlib.util.module_from_spec(spec);spec.loader.exec_module(guard)
checks=[]
for role in reg['roles']:
 for p in role['owned_processes']:
  actual=guard.process_time(p['pid']);assert actual!=p['creation_time_100ns'];checks.append(dict(p,actual_creation_time_100ns=actual,original_live=False))
g=json.loads((A/'runtime/resource_guard003/READY.json').read_bytes())
assert guard.process_time(g['pid'])!=g['creation_time_100ns']
assert (A/'runtime/resource_guard003/CLOSED.json').exists()
D.mkdir()
(D/'MATHEMATICS_REMOTE_READBACK.json').write_bytes(raw)
(D/'RESOURCE_GUARD_CLOSED.json').write_bytes((A/'runtime/resource_guard003/CLOSED.json').read_bytes())
(D/'ROLE_REGISTRY.json').write_bytes((A/'runtime/ROLE_REGISTRY.json').read_bytes())
record={'at':datetime.now(timezone.utc).isoformat(),'activation_id':'C157_20261021T031027Z','goal_id':'01a15c73-b2bc-7573-8dbe-d658bcae0b6c',
 'T0_utc':'2026-10-21T03:10:27.046261+00:00','fixed_research_deadline':None,'fixed_research_duration_hours':None,
 'amendment_commit':'bacb482f252ff18eca4e468414f1781671df81d4','mathematics_commit':rb['head'],'mathematics_all_new_raw_bytes_equal':True,
 'mathematics_readback_sha256':hashlib.sha256(raw).hexdigest(),'mathematics_new_paths':len(rb['files']),
 'mathematical_status':'CERTIFIED_NUMERIC_A157_FULL_ORIGINAL_BOX','native_verdict':'correct','native_inflight':0,'owned_processes':checks,
 'resource_guard_closed':True,'idle_legacy_archiver':'Awaiting actual completion of this separate receipt; it has no active time trigger.',
 'goal_completion':'NOT_YET_SET; requires this separate receipt publication/readback, idle archiver settlement and then supported native completion/get.',
 'protected_old_goals':'UNCHANGED; last actual necessary read reported paused. Final readback will use read-only APIs.',
 'C064_absent':rb['C064_absent'],'PR91_preserved':rb['PR91_preserved'],'local_head_index_branch_policy_preserved':rb['local_head_index_branch_policy_preserved'],
 'general_homothetic_family':'UNRESOLVED','T_QN':'UNRESOLVED','general_CB':'UNRESOLVED','new_stage_dispatched':False,
 'native_connector_exception':'Preserved in actual report/ACCEPTANCE: memory-init connector refused; reviewer persisted via activation-local upstream implementation. No claim of successful MCP initialization.'}
(D/'FINAL_OPERATIONAL_RECEIPT.json').write_bytes((json.dumps(record,indent=2)+'\n').encode())
text='''# Independent operational receipt

The mathematics commit and complete raw-byte readback are fixed in
FINAL_OPERATIONAL_RECEIPT.json and MATHEMATICS_REMOTE_READBACK.json.
This is a separate successor receipt, not a mutation of the frozen author
or independent reviewer files.

A157 is mathematically accepted as CERTIFIED_NUMERIC on its original closed
box, with explicit arithmetic premises and exact native review scope.
The general homothetic family, T_QN and general CB remain unresolved.

All registered author/verifier identities are absent, native in-flight is zero,
and the resource guard exited gracefully. The old deadline archiver is idle
and will be closed after this receipt's actual readback. No old Goal is resumed.

The own C157 Goal is not yet marked complete in this receipt. After this
receipt's fixed commit and raw readback, the existing supported native
thread/goal/set and thread/goal/get will record completion; a final
acknowledgement will bind that actual result. No C158 is started.
'''
(D/'RESULT.md').write_text(text,encoding='utf8')
links={}
for key in ('coordinator/accepted_math_001/RESULT.md','coordinator/accepted_math_001/ACCEPTANCE.json','math/PROOF.md','math/DEPENDENCIES.md','coordinator/review_packet_001/ACTUAL_VERIFICATION.json','coordinator/accepted_math_001/native_actual/results/SEQUENTIAL_REVIEW.md'):
 row=last['files'][key];links[key]={k:row[k] for k in ('sha256','bytes','remote_commit','remote_path')}
 links[key]['url']='https://github.com/ddd99-debug/single-far-field-root/blob/'+row['remote_commit']+'/'+row['remote_path']
(D/'FIXED_OBJECT_INDEX.json').write_bytes((json.dumps(links,indent=2)+'\n').encode())
print(json.dumps({'mathematics_commit':rb['head'],'readback_paths':len(rb['files']),'receipt_prepared':True,'goal_complete_set':False}))

