"""Append only this bridge's reviewed visible records and exact proofs.

Uses the existing private publisher/privacy guards. Running requires the real
same-session completion and supported pause/readback, not future promises.
Raw source-read corpora and event streams stay local with byte bindings.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json
from c122_contract import privacy_guard

H=Path(__file__).resolve().parent
B=H.parents[1]
R=B.parents[2]
REPO=R.parents[3]
BASE='609bc2a1521f1570cff4396a03b8b1db42061381'
bound=json.loads((B/'BOUNDARY.json').read_bytes())
G=Path(bound['native_workspace'])
N=Path(bound['native_results'])
E=B/'runtime/native_execution_001'
spec=importlib.util.spec_from_file_location('existing_private_guard',R/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda f:json.loads(f.read_bytes())

def save(f,v):
    assert not f.exists(),str(f)
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')

def check(f,b):
    b.decode('utf-8')
    assert b'\0' not in b and len(b)<=1000000,str(f)
    privacy_guard(p,f,b)

def copy(src,dest):
    b=src.read_bytes();check(dest,b)
    if dest.exists():
        assert dest.read_bytes()==b,'Existing partial archive differs: '+str(dest)
        return {'source':str(src),'archive':dest.relative_to(B).as_posix(),'bytes':len(b),'sha256':sha(b)}
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
    assert dest.read_bytes()==b
    return {'source':str(src),'archive':dest.relative_to(B).as_posix(),'bytes':len(b),'sha256':sha(b)}

assert not (H/'ALLOWLIST.json').exists()
assert (E/'PROCESS_EXIT.json').exists()
assert load(E/'PROCESS_EXIT.json')['exit_code']==0
completion=load(B/'ROOT_NATIVE_STAGE_COMPLETION.json')
assert completion['native_thread_id']==bound['same_goal_native']
assert completion['latest_mathematical_turn_status']=='completed'
assert completion['all_bridge_owned_roles_closed'] is True
assert completion['supported_same_topology_Goal_status']=='paused'
assert completion['old_Goal_unchanged_paused'] is True
root=load(B/'ROOT_ADJUDICATION.json')
assert root['reviewed_by']=='root_adjudicator' and root['canonical_write'] is False
for key in ('source_privacy_reviewed','complete_evidence_and_failure_history_reviewed','minimal_historical_dependencies_reviewed','scope_and_prior_contribution_corrections_read'):
    assert root[key] is True,key
manifest=load(H/'ROOT_FINAL_MANIFEST.json')
assert manifest['baseline']==BASE
included=[];local=[]
ext={'.md','.mmd','.json','.txt','.py','.ps1','.js','.mjs','.cjs','.tex','.sha256','.diff','.csv'}
for src in sorted(N.rglob('*')):
    if not src.is_file():continue
    rel=src.relative_to(N);b=src.read_bytes();why=None
    dest=B/'topology_T027/resume_bridge001'/rel
    if src.name == 'IMMEDIATE_CONCLUSIONS.jsonl':
        for line in b.splitlines():
            if not line.strip():continue  # validate records; preserve every original byte
            event=json.loads(line)
            assert isinstance(event,dict),str(src)
        dest=dest.with_name(dest.name+'.txt')
        check(dest,b)
        included.append(copy(src,dest));continue
    if src.suffix.lower()=='.log':
        assert len(b)<20000,str(src)
        dest=dest.with_name(dest.name+'.txt')
        check(dest,b)
        included.append(copy(src,dest));continue
    if src.name in {'READ_LOG.jsonl','READ_EVENTS.jsonl'}:
        why='Raw read-event stream remains LOCAL_ONLY as declared in native PACKAGING_SCOPE; semantic source ranges and exact digests remain in independent READ_SCOPE/bindings.'
    elif 'records' in rel.parts and src.name not in manifest['approved_native_record_names']:
        why='Raw source/tool read capture remains LOCAL_ONLY; actual source hashes/ranges and mathematical results are separately retained.'
    elif any(x.lower() in {'logs','downloads','__pycache__','rendered'} for x in rel.parts):
        why='Raw stream/cache/retrieved corpus remains LOCAL_ONLY.'
    elif src.suffix.lower() not in ext:
        why='Private uncurated stream or unsupported binary/configuration remains LOCAL_ONLY.'
    else:
        try:check(src,b)
        except (AssertionError,ValueError,UnicodeDecodeError) as ex:
            why='Unchanged private-field/UTF-8 guard: '+str(ex)
    if why:
        local.append({'native_relative':rel.as_posix(),'bytes':len(b),'sha256':sha(b),'reason':why})
    else:
        if src.suffix.lower()=='.json':
            try:json.loads(b)
            except (ValueError,UnicodeDecodeError):
                assert len(b)==0 or src.name.lower().endswith(('stdout.json','stderr.json')),str(src)
                dest=dest.with_name(dest.name+'.txt')
        included.append(copy(src,dest))

for name in manifest['owner_receipts']:
    src=E/name
    assert src.is_file() and src.resolve().is_relative_to(E.resolve()),name
    included.append(copy(src,B/'execution_evidence/native_execution_001'/name))
for req in sorted(E.glob('REQUEST_*.json')):
    if load(req)['method'] not in {'thread/goal/get','thread/goal/set'}:continue
    included.append(copy(req,B/'execution_evidence/native_execution_001'/req.name))
    ret=E/req.name.replace('REQUEST_','RESPONSE_')
    if ret.exists():included.append(copy(ret,B/'execution_evidence/native_execution_001'/ret.name))
for name in manifest['runtime_receipts']:
    src=B/'runtime'/name
    assert src.is_file() and src.resolve().is_relative_to((B/'runtime').resolve()),name
    included.append(copy(src,B/'execution_evidence'/name))

roots=set(manifest['root_documents'])|{'ARCHIVE_CURATION.json'}
save(B/'ARCHIVE_CURATION.json',{'schema':'c122-bridge-exact-curation-v1','baseline':BASE,'created_utc':datetime.now(timezone.utc).isoformat(),'copies_byte_exact':included,'native_local_only':local,'private_transcripts_or_configuration_archived':False,'old_sources_changed':False,'old_verdicts_promoted':False,'hashes_are_not_semantic_reading':True})
for name in roots:assert (B/name).is_file(),name
root_hashes={name:sha((B/name).read_bytes()) for name in sorted(roots)}
save(H/'FINAL_SCOPE_READY.json',{'schema':'c122-final-scope-ready-v1','baseline':BASE,'stage':'continuation_122/CB_4H/resume_bridge001','root_documents':root_hashes,'old_goal_unchanged_paused':True,'same_topology_goal_actually_paused':True,'all_bridge_owned_roles_closed':True,'canonical_write':False,'formalization':'NOT_FORMALIZED','archive_separate_private_ref':True,'PR91_untouched':True})
save(H/'ROOT_APPROVAL_PIN.json',{'schema':'c122-root-approval-pin-v1','status':'APPROVED_FOR_EXACT_ARCHIVE','reviewed_by':'root_adjudicator','baseline':BASE,'stage':'continuation_122/CB_4H/resume_bridge001','final_scope_ready_sha256':sha((H/'FINAL_SCOPE_READY.json').read_bytes()),'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,'minimal_historical_dependencies_reviewed':True,'canonical_promotion':False})

paths=[B/name for name in roots]
for folder in ('topology_T027','execution_evidence','INPUTS','PROMPT_LINEAGE','dependencies'):
    paths.extend((B/folder).rglob('*'))
for name in manifest['publication_sources']:
    src=B/name
    assert src.is_file() and src.resolve().is_relative_to(B.resolve()),name
    paths.append(src)
for name in ('ROOT_FINAL_MANIFEST.json','FINAL_SCOPE_READY.json','ROOT_APPROVAL_PIN.json','ISSUE_COMMENT_TEMPLATE.md'):
    paths.append(H/name)
rows=[]
for f in sorted({x for x in paths if x.is_file()}):
    raw=f.read_bytes();check(f,raw)
    rows.append({'path':f.relative_to(REPO).as_posix(),'bytes':len(raw),'sha256':sha(raw)})
prefix=B.relative_to(REPO).as_posix()+'/'
assert rows and all(row['path'].startswith(prefix) for row in rows)
save(H/'ALLOWLIST.json',{'schema':'c122-exact-additive-allowlist-v1','baseline':BASE,'prefix':prefix,'files':rows,'final_scope_ready_sha256':sha((H/'FINAL_SCOPE_READY.json').read_bytes()),'root_approval_pin_sha256':sha((H/'ROOT_APPROVAL_PIN.json').read_bytes())})
print(json.dumps({'archive_files':len(rows),'native_copies':len(included),'native_local_only':len(local),'old_goal':'paused unchanged','same_topology_goal':'actually paused','new_Git_or_remote_mutations':False}))
