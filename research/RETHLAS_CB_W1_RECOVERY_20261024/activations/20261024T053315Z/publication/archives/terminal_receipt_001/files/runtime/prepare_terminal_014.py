from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1];P=A/'publication';R=A/'runtime';T=A/'terminal';T.mkdir(exist_ok=True)
now=lambda:datetime.now(timezone.utc).isoformat();sha=lambda b:hashlib.sha256(b).hexdigest()
def sv(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
pub=json.loads((P/'snapshots/mathematics_001/PUBLISHED.json').read_bytes());rb=json.loads((P/'snapshots/mathematics_001/REMOTE_READBACK.json').read_bytes());last=json.loads((P/'LAST_PUBLICATION.json').read_bytes())
assert rb['all_new_paths_raw_equal'] and pub['commit']==rb['commit']==last['commit']
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes());assert reg['native_verifications_inflight']==0 and reg['active_native_models']==0
gs=json.loads((R/'PROTECTED_GOALS_READONLY.json').read_bytes())
assert all(x['goal_status']=='paused' for x in gs['observations'][:2])
K=json.loads((A/'RUN_CONTRACT.json').read_bytes());K.update(status='CLOSED_CHECKPOINT_NATIVE_REGISTRATION_BLOCKED',native_inflight=0,active_native_models=0,automatic_next_stage=False,closed_at=now());sv(A/'RUN_CONTRACT.json',K)
mp=json.loads((A/'lineage/TASK_RESULT_MAP.json').read_bytes())
mp['items'][-1].update(status='MATHEMATICS_COMMIT_AND_ALL_NEW_PATHS_RAW_READBACK_DONE; TERMINAL_RECEIPT_PUBLICATION_NEXT',mathematics_commit=pub['commit'],mathematics_new_paths=len(rb['files']))
sv(A/'lineage/TASK_RESULT_MAP.json',mp)
def url(logical):
 x=last['logical_mapping'][logical];return 'https://github.com/ddd99-debug/single-far-field-root/blob/'+x['commit']+'/'+x['path']
links={n:url(n) for n in ['math/RESULT.md','math/ACCEPTANCE.json','math/REVIEW_SCOPE.md','native/author_001/results/W1/PROOF.md','native/author_001/results/W1/STATEMENT.md','native/author_001/results/W1/PARAMETER_WINDOW.md','coordinator/IMMUTABLE_DEPENDENCY_INDEX.json','coordinator/review_packet_001/PUBLIC_FINAL_MESSAGE.md','coordinator/review_packet_001/PUBLIC_RESPONSE_BINDING.json','reading/READING_STATUS.json','RESUME.md']}
sv(T/'FIXED_LINKS.json',links)
idx='https://github.com/ddd99-debug/single-far-field-root/blob/'+pub['commit']+'/'+rb['files'][0]['path'].rsplit('/',1)[0]+'/INDEX.md'
# Snapshot root is obtained from the explicit manifest path, not an arbitrary file.
root=next(x['path'].rsplit('/',1)[0] for x in rb['files'] if x['payload_path']=='MANIFEST.json')
idx='https://github.com/ddd99-debug/single-far-field-root/blob/'+pub['commit']+'/'+root+'/INDEX.md'
status=json.loads((A/'reading/READING_STATUS.json').read_bytes())
receipt='''# W1 recovery terminal receipt

Overall CHECKPOINT. The exact finite A/B/C proof has an independent native public `correct` response. Native registration remains BLOCKED_BY_APPROVAL_POLICY; no native verification.json was written or manually manufactured. No new NATIVE_VERIFIED_NONFORMAL or Lean status is claimed.

The new result concerns exactly one AC6_NEW_JOINT_W1_FIRST_OUTPUT: actual occupancy <=1/2, same-state Y+ optical correction <=e/128 and an effective linear profile error <=3e/128 with rebuilt actual prices. Old AC6_FROZEN_FIRST_OUTPUT P stays unproved and unrefuted. No useful physical update or general CB result follows.

First unproved mathematical arrow: these priced effective controls yield a useful finite actual update after paying complete nonlinear/mixed and geometric/inverse budgets. No W2/W3 or new n,h selection was started.

Mathematics commit: COMMIT_VALUE.
All MATH_PATHS new mathematics paths were remotely read as original bytes and matched their frozen SHA256. Readback evidence SHA256: READBACK_HASH.

LINK_ROWS

All owned author, reader and reviewer turns completed. Native verification in flight: 0. Both protected old Goals were read back paused with zero mutations. No new Goal, Pharos, scheduler or next round was launched. The first setup failure sent zero model requests; the one model review completed but its native persistence tools were denied. No permission override or same-proof retry followed that denial.

Historical coverage: inherited23 + new10 =33 unique full-read content identities; 22306 remain unread/partial/unclassified. These are not mathematical-proof counts. The exact old base and delta cursor preserve every remaining item. History stays IN_PROGRESS.

This independently committed terminal receipt follows the mathematics commit and its byte readback. Its own subsequent remote readback is recorded by the publisher after this commit; it is not falsely self-certified in advance. Private publication does not change mathematical acceptance.
'''.replace('COMMIT_VALUE',pub['commit']).replace('MATH_PATHS',str(len(rb['files']))).replace('READBACK_HASH',sha((P/'snapshots/mathematics_001/REMOTE_READBACK.json').read_bytes())).replace('LINK_ROWS','\n'.join('- ['+n+']('+u+')' for n,u in links.items())+'\n- [Full immutable object index]('+idx+')')
(T/'FINAL_RECEIPT.md').write_text(receipt,encoding='utf8')
sv(T/'TERMINAL_STATE.json',{'at':now(),'activation_id':K['activation_id'],'status':K['status'],'mathematics_commit':pub['commit'],'mathematics_raw_equal_paths':len(rb['files']),'proof_public_audit':'correct','native_registration':'blocked','old_goals_mutated':False,'owned_native_inflight':0,'next_stage_started':False,'full_history_read_complete':False,'protected_main_before':pub['main_before'],'protected_main_after':pub['main_after'],'protected_pr91_before':pub['pr91_before'],'protected_pr91_after':pub['pr91_after'],'local_original_branch_and_index_equal':pub['local_before']==pub['local_after']})
sel=[]
def add(rel,logical=None):sel.append({'source':rel,'logical':logical or rel})
for p in sorted(T.glob('*')):
 if p.is_file():add(p.relative_to(A).as_posix())
for rel in ['RUN_CONTRACT.json','lineage/TASK_RESULT_MAP.json','runtime/PROTECTED_GOALS_READONLY.json','runtime/ROLE_REGISTRY.json','runtime/OWNED_CLOSEOUT_OBSERVATION.json','runtime/USAGE_REPORT.json','runtime/prepare_terminal_014.py','publication/snapshots/mathematics_001/PUBLISHED.json','publication/snapshots/mathematics_001/REMOTE_READBACK.json']:add(rel)
for rel in ['math/RESULT.md','math/ACCEPTANCE.json','math/REVIEW_SCOPE.md','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md']:add(rel)
sv(P/'PUBLISH_SELECTION.json',{'mathematical_status':'CLOSED_CHECKPOINT; independent public correct, native registration blocked; no next stage','files':sel})
print(json.dumps({'mathematics_commit':pub['commit'],'mathematics_paths_read_back':len(rb['files']),'terminal_objects':len(sel),'index':idx}))
