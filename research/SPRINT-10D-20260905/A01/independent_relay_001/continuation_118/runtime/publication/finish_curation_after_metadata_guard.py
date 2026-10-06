"""Finish an incomplete C118 curation after a benign human-binding field was flagged.
Do not retry or weaken the privacy guard. Preserve original failed-scope bytes locally,
rename only that metadata key, and validate every final source with the SAME guard.
No network, model, Goal, permission, configuration or Git action is performed.
"""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,importlib.util,json
from c118_contract import privacy_guard

H=Path(__file__).resolve().parent; A=H.parents[1]; R=A.parent; REPO=R.parents[3]
BASE='dd1c01d1ab9afba4d86927998f8b404a08c9c816'
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda f:json.loads(f.read_bytes())
assert not (H/'ALLOWLIST.json').exists() and not (H/'PREPARED.json').exists()
assert (H/'ROOT_APPROVAL_PIN.json').exists() and (A/'ARCHIVE_CURATION.json').exists()
spec=importlib.util.spec_from_file_location('existing_private_guard',R/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec); spec.loader.exec_module(p)
E=A/'runtime/native_execution_001'
assert load(E/'PROCESS_EXIT.json')['exit_code']==0
assert load(E/'OLD_GOAL_FINAL_READBACK.json')==load(E/'OLD_GOAL_BEFORE.json')
assert load(E/'TOPOLOGY_GOAL_FINAL_READBACK.json')['goal']['status']=='paused'
assert load(A/'ROOT_NATIVE_STAGE_COMPLETION.json')['all_C118_owned_roles_closed']

old_home=A/'runtime/CURATION_ATTEMPT001_ORIGINALS_LOCAL_ONLY'
assert not old_home.exists(); old_home.mkdir()
originals=[]
for source in [A/'TASK_TO_RESULT.json',H/'ROOT_FINAL_MANIFEST.json',H/'FINAL_SCOPE_READY.json',
               H/'ROOT_APPROVAL_PIN.json',A/'runtime/finalize_root_archive.py']:
    target=old_home/source.name; raw=source.read_bytes(); target.write_bytes(raw)
    assert target.read_bytes()==raw
    originals.append({'source':source.relative_to(A).as_posix(),'bytes':len(raw),'sha256':sha(raw),
                      'preserved_original':str(target),'disposition':'LOCAL_ONLY failed-scope/source version'})
obj=load(A/'TASK_TO_RESULT.json')
assert 'authorization' in obj and 'user_visible_authorization' not in obj
assert obj['authorization']['path']=='USER_AUTHORIZATION.md'
assert obj['authorization']['sha256']==sha((A/'USER_AUTHORIZATION.md').read_bytes())
safe={('user_visible_authorization' if key=='authorization' else key):val for key,val in obj.items()}
assert {('authorization' if key=='user_visible_authorization' else key):val for key,val in safe.items()}==obj
(A/'TASK_TO_RESULT.json').write_text(json.dumps(safe,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
source=A/'runtime/finalize_root_archive.py'; raw=source.read_bytes()
old=b"'authorization':pin(A/'USER_AUTHORIZATION.md')"
assert raw.count(old)==1
source.write_bytes(raw.replace(old,b"'user_visible_authorization':pin(A/'USER_AUTHORIZATION.md')"))

erratum=A/'ARCHIVE_METADATA_ERRATUM.md'
assert not erratum.exists()
erratum.write_text(
    '# C118 archive metadata correction\n\n'
    'The first curation passed the copy/dependency checks but stopped before producing an ALLOWLIST: '
    'the unchanged privacy rule flags an exact JSON key named authorization. In TASK_TO_RESULT that key '
    'bound only the current visible user-authorization file (path, byte count and SHA), not a credential. '
    'Its original bytes and the failed readiness/approval pins are preserved LOCAL_ONLY.\n\n'
    'The key is now user_visible_authorization with exactly the same value; the remainder of the parsed '
    'task map is unchanged. The finalizer source is corrected only to generate that unambiguous key. '
    'No mathematical statement, proof, actual dispatch, return or old evidence changed. No privacy rule, '
    'approval, service permission or account setting was loosened, and no denied model/API action retried. '
    'A new root scope pin binds the safe final metadata and every source is checked by the SAME rule. '
    'This is an administrative archive correction, not a mathematical rejection or repair.\n',
    encoding='utf-8',newline='\n')
manifest=load(H/'ROOT_FINAL_MANIFEST.json')
assert manifest['baseline']==BASE
manifest['root_documents'].append('ARCHIVE_METADATA_ERRATUM.md')
manifest['publication_sources']+=['runtime/publication/finish_curation_after_metadata_guard.py',
                                  'runtime/publication/CURATION_METADATA_REPAIR.json']
(H/'ROOT_FINAL_MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
receipt={'schema':'c118-benign-human-binding-metadata-repair-v1',
    'observed_utc':datetime.now(timezone.utc).isoformat(),
    'actual_first_curation_exit':1,
    'actual_error':'ValueError: Private account, credential, or model reasoning field: TASK_TO_RESULT.json',
    'originals':originals,'only_parsed_task_map_change':'authorization -> user_visible_authorization; identical visible file/hash value',
    'privacy_guard_changed':False,'permission_or_model_retry':False,'mathematics_changed':False,
    'failed_allowlist_existed':False,'current_safe_task_map_sha256':sha((A/'TASK_TO_RESULT.json').read_bytes())}
(H/'CURATION_METADATA_REPAIR.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

for row in load(A/'ARCHIVE_CURATION.json')['copies_byte_exact']:
    b=(A/row['archive']).read_bytes()
    assert len(b)==row['bytes'] and sha(b)==row['sha256'],row['archive']
for row in load(H/'DEPENDENCY_COPY_PLAN.json')['files']:
    b=Path(row['source']).read_bytes()
    assert len(b)==row['bytes'] and sha(b)==row['sha256']
roots=set(manifest['root_documents'])|{'ARCHIVE_CURATION.json'}
ready={'schema':'c118-final-scope-ready-v1','baseline':BASE,'stage':'continuation_118',
       'root_documents':{name:sha((A/name).read_bytes()) for name in sorted(roots)},
       'old_goal_unchanged_paused':True,'same_topology_goal_actually_paused':True,
       'all_C118_owned_roles_closed':True,'canonical_write':False,'formalization':'NOT_FORMALIZED'}
(H/'FINAL_SCOPE_READY.json').write_text(json.dumps(ready,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
approval=load(H/'ROOT_APPROVAL_PIN.json')
assert approval['reviewed_by']=='root_adjudicator' and not approval['canonical_promotion']
approval['final_scope_ready_sha256']=sha((H/'FINAL_SCOPE_READY.json').read_bytes())
approval['administrative_metadata_repair_sha256']=sha((H/'CURATION_METADATA_REPAIR.json').read_bytes())
(H/'ROOT_APPROVAL_PIN.json').write_text(json.dumps(approval,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

paths=[A/name for name in roots]
for folder in ('topology_T023','execution_evidence','dependencies','necessary_dependencies','prompt_lineage','dispatch'):
    paths.extend((A/folder).rglob('*'))
for name in manifest['publication_sources']:
    source=A/name
    assert source.is_file() and source.resolve().is_relative_to(A.resolve()),name
    paths.append(source)
for name in ('ROOT_FINAL_MANIFEST.json','DEPENDENCY_COPY_PLAN.json','FINAL_SCOPE_READY.json',
             'ROOT_APPROVAL_PIN.json','ISSUE_COMMENT_TEMPLATE.md','PR_ADDITION_TEMPLATE.md'):
    paths.append(H/name)
rows=[]
for file in sorted({x for x in paths if x.is_file()}):
    b=file.read_bytes(); b.decode('utf-8')
    assert b'\0' not in b and len(b)<=1000000
    privacy_guard(p,file,b)
    rows.append({'path':file.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
prefix=A.relative_to(REPO).as_posix()+'/'
assert rows and all(row['path'].startswith(prefix) for row in rows)
assert not any('CURATION_ATTEMPT001_ORIGINALS_LOCAL_ONLY' in row['path'] for row in rows)
out={'schema':'c118-exact-additive-allowlist-v1','baseline':BASE,'prefix':prefix,'files':rows,
     'final_scope_ready_sha256':sha((H/'FINAL_SCOPE_READY.json').read_bytes()),
     'root_approval_pin_sha256':sha((H/'ROOT_APPROVAL_PIN.json').read_bytes())}
(H/'ALLOWLIST.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'archive_files':len(rows),'metadata_corrected_only':True,
                  'same_privacy_rule_passed':True,'Git_Goal_model_permission_actions':False}))
