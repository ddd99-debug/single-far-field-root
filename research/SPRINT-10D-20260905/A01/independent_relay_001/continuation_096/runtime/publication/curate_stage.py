"""Curate final C096 sources only after real native closeout and root review.

No remote/Git writes. Raw events/configuration, binaries and public full papers
stay local. The existing alternate-index publisher consumes the exact allowlist.
"""
from pathlib import Path
from datetime import datetime, timezone
import importlib.util, json, hashlib, re
from c096_contract import privacy_guard

H=Path(__file__).resolve().parent
A=H.parents[1]
R=A.parent
REPO=R.parents[3]
P=A/'native/generation/results/c018_topology/T001'
E=A/'runtime/native_execution_002'
BASE='d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5'
PREFIX=A.relative_to(REPO).as_posix()+'/'
spec=importlib.util.spec_from_file_location('prior_guard',R/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)

def sha(raw): return hashlib.sha256(raw).hexdigest()
def load(file): return json.loads(file.read_bytes())
def save(file,obj):
    assert not file.exists(),str(file)
    file.parent.mkdir(parents=True,exist_ok=True)
    file.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def copy(src,dst):
    raw=src.read_bytes()
    assert not dst.exists(),str(dst)
    dst.parent.mkdir(parents=True,exist_ok=True)
    dst.write_bytes(raw)
    assert dst.read_bytes()==raw
    return {'source':str(src),'archive':dst.relative_to(A).as_posix(),
            'bytes':len(raw),'sha256':sha(raw)}

assert not (H/'ALLOWLIST.json').exists(),'Already curated; no accidental second archive.'
end=load(E/'PROCESS_EXIT.json')
assert end['exit_code']==0,'Native process must have exited normally.'
new=load(E/'NEW_GOAL_FINAL_READBACK.json')['goal']
old=load(E/'OLD_GOAL_FINAL_READBACK.json')
assert new['threadId']=='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611' and new['status']=='paused'
assert old==load(E/'OLD_GOAL_BEFORE.json') and old['goal']['status']=='paused'
root=load(A/'ROOT_ADJUDICATION.json')
assert root['reviewed_by']=='root_adjudicator' and root['original_targets']=={'CB':'UNRESOLVED','SC':'UNRESOLVED'}
assert root['source_privacy_reviewed'] and root['complete_evidence_and_failure_history_reviewed']
assert root['minimal_historical_dependencies_reviewed'] and not root['canonical_write']
assert root['fresh_actual_returns_reviewed'] and root['independent_reports_reviewed']

included=[];local_only=[]
allowed_ext={'.md','.json','.py','.mjs','.js','.txt','.sha256','.diff','.bib'}
for src in sorted(P.rglob('*')):
    if not src.is_file(): continue
    rel=src.relative_to(P)
    raw=src.read_bytes()
    reason=None
    if any(part.lower() in {'downloads','logs','rendered','renders','source_pages','__pycache__'} for part in rel.parts):
        reason='local tool-reading corpus/full paper/rendering; identifier and exact hashes retained'
    elif src.suffix.lower() not in allowed_ext or b'\0' in raw or len(raw)>1000000:
        reason='binary/private transcript/oversized local evidence'
    elif src.name.lower().startswith(('web_','search_')) and 'evidence' in rel.parts:
        reason='public search response; local-only with source hashes'
    else:
        try:
            raw.decode('utf-8')
            privacy_guard(p,src,raw)
        except (UnicodeDecodeError,ValueError) as error:
            reason='privacy or UTF-8 guard: '+str(error)
    if reason:
        local_only.append({'source':str(src),'native_relative':rel.as_posix(),
                           'bytes':len(raw),'sha256':sha(raw),'reason':reason})
    else:
        included.append(copy(src,A/'topology_T001'/rel))

# Exact supported Goal calls/readbacks and errors, without full native event,
# model-reasoning/account stream, or broad app-server configuration/response.
receipt_names=(
    'STARTING.json','OLD_GOAL_BEFORE.json','NEW_GOAL_CREATE_AND_BINDING.json',
    'NEW_GOAL_ACTIVE.json','NATIVE_TURN_STARTED.json',
    'NEW_GOAL_FINAL_READBACK.json','OLD_GOAL_FINAL_READBACK.json',
    'FINAL_READY_GOAL_PAUSE.json','NEW_GOAL_END_PAUSE.json',
    'PROCESS_EXIT.json',
    'ACTUAL_NATIVE_INTERFACE_OR_EXECUTION_ERROR.json','ERROR_NEW_GOAL_PAUSE.json',
    'ERROR_PAUSE_FAILURE.json','PROCESS_REMAINS_AFTER_CLIENT_EOF.json')
for run in ('native_execution_001','native_execution_002'):
    directory=A/'runtime'/run
    for name in receipt_names:
        src=directory/name
        if src.exists(): included.append(copy(src,A/'execution_evidence'/run/name))
    # Goal-only RPCs are concise exact responses. No thread dump or initialization
    # account/capability stream is copied. Requests/responses remain bound in JSON.
    for request in sorted(directory.glob('REQUEST_*.json')):
        obj=load(request)
        if obj['method'] not in ('thread/goal/get','thread/goal/set'):continue
        included.append(copy(request,A/'execution_evidence'/run/request.name))
        response=directory/request.name.replace('REQUEST_','RESPONSE_')
        if response.exists():included.append(copy(response,A/'execution_evidence'/run/response.name))

transition=A/'execution_evidence/NATIVE_CONTEXT_IDENTITY.json'
first=A/'runtime/native_execution_001'
raw_thread=(first/'RESPONSE_003.json').read_bytes()
obj=json.loads(raw_thread);thread=obj['result']['thread']
turn_raw=(E/'NATIVE_TURN_COMPLETED.json').read_bytes()
completed=json.loads(turn_raw)
save(transition,{'old_native_resumed':False,'new_native_uuid':thread['id'],
    'forkedFromId':thread.get('forkedFromId'),'initial_turns':thread.get('turns'),
    'model':obj['result'].get('model',thread.get('model')),
    'requested_reasoning_effort':'ultra',
    'actual_native_completion':{'threadId':completed['threadId'],
        'turnId':completed['turn']['id'],'status':completed['turn']['status'],
        'error':completed['turn'].get('error'),'source_sha256':sha(turn_raw)},
    'actual_thread_start_request_sha256':sha((first/'REQUEST_003.json').read_bytes()),
    'actual_thread_start_response_sha256':sha(raw_thread),
    'exact_goal_calls_and_readbacks':'native_execution_001 and native_execution_002 subdirectories',
    'initial_attempt_error':'same objective except API final-LF normalization; no mathematics started; same UUID recovered',
    'raw_native_events':'LOCAL_ONLY; account/model-reasoning stream is not an archive input'})

curation={'schema':'c096-source-curation-v1','baseline':BASE,
          'created_utc':datetime.now(timezone.utc).isoformat(),
          'copies_byte_exact':included,'native_local_only':local_only,
          'old_dependencies':'INPUT_MANIFEST pins exact immutable baseline paths; old proofs not duplicated/promoted',
          'binary_policy_unchanged':True,'private_configuration_or_raw_events_archived':False}
save(A/'ARCHIVE_CURATION.json',curation)

root_names=('USER_TASK.md','TARGET_CONTRACT.md','GOAL_TRANSITION.md','INPUT_MANIFEST.json',
 'BOUNDARY.json','RESULT.md','RESUME.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md',
 'DEPENDENCY_SCOPE.md','TOPOLOGY_CERTIFICATE.md','PHYSICAL_MATCHING.md',
 'STATEMENT.md','PROOF.md','ATTACKS_AND_FAILURES.md','ROOT_ADJUDICATION.json',
 'FINAL_CONTROL_STATE.json','ARCHIVE_GUIDE.md','ARCHIVE_CURATION.json')
roots={name:sha((A/name).read_bytes()) for name in root_names}
save(H/'FINAL_SCOPE_READY.json',{'schema':'c096-final-scope-ready-v1','baseline':BASE,
 'stage':'continuation_096','root_documents':roots,'native_exit':0,
 'old_goal_unchanged_paused':True,'new_goal_actually_paused':True,
 'root_adjudication_sha256':sha((A/'ROOT_ADJUDICATION.json').read_bytes()),
 'canonical_write':False,'formalization':'NOT_FORMALIZED'})
save(H/'ROOT_APPROVAL_PIN.json',{'schema':'c096-root-approval-pin-v1',
 'status':'APPROVED_FOR_EXACT_ARCHIVE','reviewed_by':'root_adjudicator',
 'baseline':BASE,'stage':'continuation_096',
 'final_scope_ready_sha256':sha((H/'FINAL_SCOPE_READY.json').read_bytes()),
 'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,
 'minimal_historical_dependencies_reviewed':True,'canonical_promotion':False})

# The exact allowlist is a source readiness object. Later publication-operation
# receipts cannot be self-referentially included in their own commit.
paths=[]
for name in root_names: paths.append(A/name)
paths.extend((A/'topology_T001').rglob('*'))
paths.extend((A/'execution_evidence').rglob('*'))
paths.extend(H/name for name in ('publish_stage.py','curate_stage.py','c096_contract.py',
 'finalize_root.py','FINAL_SCOPE_READY.json','ROOT_APPROVAL_PIN.json',
 'ISSUE_COMMENT_TEMPLATE.md','PR_ADDITION_TEMPLATE.md'))
rows=[]
for file in sorted(set(x for x in paths if x.is_file())):
    raw=file.read_bytes(); raw.decode('utf-8')
    assert b'\0' not in raw and len(raw)<=1000000,str(file)
    privacy_guard(p,file,raw)
    rows.append({'path':file.relative_to(REPO).as_posix(),'bytes':len(raw),'sha256':sha(raw)})
assert all(row['path'].startswith(PREFIX) for row in rows)
save(H/'ALLOWLIST.json',{'schema':'c096-exact-additive-allowlist-v1','baseline':BASE,
 'prefix':PREFIX,'files':rows,
 'final_scope_ready_sha256':sha((H/'FINAL_SCOPE_READY.json').read_bytes()),
 'root_approval_pin_sha256':sha((H/'ROOT_APPROVAL_PIN.json').read_bytes())})
print(json.dumps({'archive_files':len(rows),'native_copies':len(included),
 'native_local_only':len(local_only),'old_goal':'paused unchanged',
 'new_goal':'actually paused','native_exit':0,'Git_or_remote_mutations':False}))
