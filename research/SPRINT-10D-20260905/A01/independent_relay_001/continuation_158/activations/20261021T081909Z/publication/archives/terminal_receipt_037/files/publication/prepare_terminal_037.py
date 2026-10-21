"""Independent terminal receipt, created only after complete math raw readback."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,importlib.util
def lp(p):
 s=str(Path(p).absolute());return Path(s if s.startswith('\\\\?\\') else '\\\\?\\'+s)
A=lp(Path(__file__).resolve().parents[1]);P=A/'publication';C=A/'coordinator';R=A/'runtime'
D=C/'terminal_receipt_001';assert not D.exists() and not (P/'WRITER.lock').exists()
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
rb=P/'snapshots/mathematics_036/REMOTE_READBACK.json';r=json.loads(rb.read_bytes())
assert r['all_new_paths_raw_equal'] and all(x['raw_equal'] for x in r['files'])
last=json.loads((P/'LAST_PUBLICATION.json').read_bytes());assert last['commit']==r['commit'] and last['label']=='mathematics_036'
pub=json.loads((rb.parent/'PUBLISHED.json').read_bytes())
assert pub['protected_write_requests']==0 and pub['main_before']==pub['main_after'] and pub['pr91_before']==pub['pr91_after']
assert pub['local_before']==pub['local_after']
reg=json.loads((R/'ROLE_REGISTRY.json').read_bytes());assert reg['native_verifications_inflight']==0
spec=importlib.util.spec_from_file_location('id037',R/'process_identity_016.py')
g=importlib.util.module_from_spec(spec);spec.loader.exec_module(g)
checks=[]
for role in reg['roles']:
 assert role['state'] in ('stopped','completed','not_started')
 for p in role['owned_processes']:
  current=g.process_time(p['pid']);assert current!=p['creation_time_100ns']
  checks.append(dict(role=role['role'],registered=p,observed_creation=current,original_identity_absent=True))
hist=json.loads((A/'native/generation/results/c158/OWNED_COMPUTATIONS.json').read_bytes())['history']
ended={(x['process']['pid'],x['process']['creation_time_100ns']) for x in hist if x['event']=='finished'}
num=0
for x in hist:
 if x['event']=='started':
  num+=1;p=x['process'];assert (p['pid'],p['creation_time_100ns']) in ended
  assert g.process_time(p['pid'])!=p['creation_time_100ns']
acc=json.loads((C/'accepted_math_001/ACCEPTANCE.json').read_bytes());assert acc['A158_full_scope_accepted']
D.mkdir();(D/'MATHEMATICS_REMOTE_READBACK.json').write_bytes(rb.read_bytes())
(D/'MATHEMATICS_PUBLISHED.json').write_bytes((rb.parent/'PUBLISHED.json').read_bytes())
oldgoal=json.loads((R/'controller002/BEFORE_CLOSE_GOAL.json').read_bytes())
record=dict(at=now(),activation_id=reg['activation_id'],mathematics_commit=r['commit'],mathematics_all_new_paths_raw_equal=True,
 mathematics_new_paths=len(r['files']),mathematics_readback_sha256=sha(rb.read_bytes()),A158='COMPLETE_ACCEPTED_CERTIFIED_NUMERIC',
 native_run_id=acc['native_run_id'],native_inflight=0,owned_role_process_observations=checks,
 registered_numerical_commands=num,all_have_actual_terminal_records=True,original_numerical_identities_absent=True,
 native_cli_exit_observed=0,owned_job_cleanup='owner-exit kill-on-close job; only own registered identities',
 goal_id=reg['roles'][0]['thread_id'],goal_last_observed_status=oldgoal['return']['goal']['status'],
 goal_last_observation_utc=oldgoal['at'],goal_completion='PENDING_THIS_RECEIPT_RAW_READBACK_AND_SUPPORTED_API',
 protected_local_branch_head_index=pub['local_after'],main=pub['main_after'],PR91=pub['pr91_after'],protected_write_requests=0,
 private_full_cli_transcript_exported=False,full_external_paper_republished=False,
 active_model_roles_besides_current_root=0,C159_started=False,old_goals_mutated=False,automatic_next_phase=False)
(D/'TERMINAL_RECEIPT.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
(D/'TERMINAL_RECEIPT.md').write_text(
 '# C158 terminal receipt before scoped-Goal completion\n\n'
 'Full A158 has actual independent correct acceptance under its explicit numerical premises. The mathematics commit is '+r['commit']+
 '; every one of its '+str(len(r['files']))+' new paths has been read back as exact original bytes.\n\n'
 'The author and native verifier have ended, the native request count is zero, and all registered original process identities are absent. The67 author numerical commands retain terminal records. This receipt does not invent backend cancellation attestation or reinterpret a connector denial as success.\n\n'
 'Only after this separate receipt is published and read back will the supported API be asked to complete the C158 scoped Goal. Its last actual observed status is active; completion is not claimed here. Any resulting Goal acknowledgement will be a later additive archive.\n\n'
 'The original local branch, HEAD/index, main, PR91, C064/control and old frozen evidence are preserved. General CB, T_QN, arbitrary incidence and all positive frequency remain unresolved. Xi is unchanged. No C159 or old Goal is resumed.\n',encoding='utf8')
items={x['logical']:x for x in json.loads((P/'PUBLISH_SELECTION.json').read_bytes())['files']}
def add(p,n):items[n]=dict(source=p.relative_to(A).as_posix(),logical=n)
for p in D.iterdir():add(p,p.relative_to(A).as_posix())
add(P/'prepare_terminal_037.py','publication/prepare_terminal_037.py')
sel=dict(at=now(),mathematical_status='COMPLETE A158 accepted mathematics and raw readback; all owned research settled/native0; separate terminal receipt, scoped Goal completion still pending',verdict='COMPLETED_CERTIFIED_NUMERIC_MATHEMATICS',files=list(items.values()))
(P/'PUBLISH_SELECTION.json').write_text(json.dumps(sel,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(dict(mathematics_commit=r['commit'],native_inflight=0,goal_completed=False,logical_files=len(items))))
