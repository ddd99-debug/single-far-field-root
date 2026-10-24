from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def get(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
P=A/'publication';M=P/'snapshots/mathematics_001';pub=get(M/'PUBLISHED.json');rb=get(M/'REMOTE_READBACK.json');last=get(P/'LAST_PUBLICATION.json')
assert rb['all_new_paths_raw_equal'] and rb['commit']==pub['commit']==last['commit']
assert len(rb['files'])==pub['new_paths'] and all(x['raw_equal']for x in rb['files'])
registry=get(A/'runtime/ROLE_REGISTRY.json');assert registry['owned_native_model_roles_inflight']==registry['owned_native_reviews_inflight']==0
goals=get(A/'runtime/PROTECTED_GOALS_CLOSEOUT_READONLY.json');assert goals['goal_mutations']==goals['model_calls']==0
for x in goals['observations'][:2]:assert x['goal_status']=='paused'
sel=get(P/'PUBLISH_SELECTION.json');files={x['logical']:x for x in sel['files']}
prefix=A.relative_to(Path('G:/RH_A01_20260908_001/publication')).as_posix()+'/publication/archives/mathematics_001/'
def url(logical):return'https://github.com/ddd99-debug/single-far-field-root/blob/'+pub['commit']+'/'+prefix+'files/'+logical
data={'at':now(),'activation_id':get(A/'RUN_CONTRACT.json')['activation_id'],'stage_status':'W2_FINITE_STEP_COMPLETE; NO_AUTOMATIC_CONTINUATION','mathematical_scope':'Conditional on explicitly frozen W1 and historical forward/finite-test interfaces; one finite actual inner update with full costs','math_commit':pub['commit'],'branch':pub['branch'],'mathematical_paths_raw_readback':len(rb['files']),'math_raw_readback_sha256':sha(M/'REMOTE_READBACK.json'),'proof_sha256':'18183d6d3930aaee81978f1e74f94d636f3ef72270e04b6e1d4be54c6b678327','statement_sha256':'5261ae4f3ef4e5a313c0d385901fc2df8ecaf882a3af977ce96f49939371330c','public_independent_verdict':'correct','native_registration':'BLOCKED','native_full_workflow':'INCOMPLETE','formalization':'NOT_RUN','numerical_certificate':False,'owned_model_roles_inflight':0,'owned_native_reviews_inflight':0,'owned_process_observation_sha256':sha(A/'runtime/OWN_PROCESS_OBSERVATION.json'),'goal_mutations':0,'new_goal_created':False,'old_protected_goals_readonly':goals,'CB':'UNRESOLVED','W3':'OPEN','Xi_T_QN':'NO_NEW_REACH_OR_EXCLUSION','main_pr91_local_before_after':pub,'proof_url':url('native/author_001/results/W2/PROOF.md'),'dependency_url':url('native/author_001/results/W2/DEPENDENCIES.json'),'review_binding_url':url('review/PUBLIC_REVIEW_BINDING.json'),'result_url':url('coordinator/RESULT.md'),'object_index_url':'https://github.com/ddd99-debug/single-far-field-root/blob/'+pub['commit']+'/'+prefix+'INDEX.md','no_automatic_next_round':True,'terminal_receipt_own_commit_readback':'performed after publication; cannot self-embed its own commit hash'}
save(A/'coordinator/TERMINAL_RECEIPT.json',data)
(A/'coordinator/TERMINAL_RECEIPT.md').write_text('''# W2 terminal receipt

The complete finite W2 unit has been frozen, independently reviewed in a fresh native public mathematical context, privately published, and raw-read back path by path. Exact mathematical scope is in RESULT and EVIDENCE_SCOPE. Public verdict is correct; native registration remains BLOCKED and full native workflow INCOMPLETE. No formal or numerical certification is claimed.

All four owned native roles have completed and exited. No own model or review remains in flight; only non-model private publication/readback is pending for this independent receipt. Protected old Goals were read-only checked and remain paused. No next stage or Goal is started. Original main, PR91, local branch/HEAD/index and old immutable evidence were not changed.

The first open arrow remains renewed endpoint controls with cross-step progress and complete geometry costs compatible; W3 and general CB remain unresolved. The source witness remains existential and explicitly inherited, not independently reconstructed historical source design.

The mathematical commit, proof/source hashes, full index, exact reviewer binding and all raw-readback paths are in TERMINAL_RECEIPT.json and the attached REMOTE_READBACK.json. This second receipt is independently committed and itself raw-read back after publication; it does not claim to contain its own future commit hash.
''',encoding='utf8')
c=get(A/'RUN_CONTRACT.json');c.update(status='RESEARCH_CLOSED_TERMINAL_ARCHIVE_IN_PROGRESS',owned_model_roles_inflight=0,owned_native_reviews_inflight=0,automatic_next_stage=False);save(A/'RUN_CONTRACT.json',c)
for p in [A/'coordinator/TERMINAL_RECEIPT.json',A/'coordinator/TERMINAL_RECEIPT.md',A/'runtime/PROTECTED_GOALS_CLOSEOUT_READONLY.json',A/'runtime/read_protected_goals_closeout.py',A/'runtime/prepare_terminal_receipt.py',M/'PUBLISHED.json',M/'REMOTE_READBACK.json',M/'SNAPSHOT.json']:
 s=p.relative_to(A).as_posix();files[s]={'source':s,'logical':s}
save(P/'PUBLISH_SELECTION.json',{'mathematical_status':'W2_TERMINAL_COMPLETE_RELATIVE_TO_EXPLICIT_INPUTS; PUBLIC_CORRECT; NATIVE_REGISTRATION_BLOCKED; W3_OPEN; CB_UNRESOLVED','verdict':'W2_FINITE_STEP_PROVED_WITH_EXPLICIT_DEPENDENCY_SCOPE','files':list(files.values())})
print(json.dumps({'math_commit':pub['commit'],'math_new_paths_verified':len(rb['files']),'terminal_ready':True,'old_goals_paused':True,'owned_model_inflight':0}))
