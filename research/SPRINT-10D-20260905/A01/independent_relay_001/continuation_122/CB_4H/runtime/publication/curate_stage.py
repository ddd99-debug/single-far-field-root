"""Exact C122-only archive using the unchanged private publisher guards.
Requires the completed same-session stage, real Goal pause and root adjudication.
Raw private transcripts, API snapshots, configuration and caches remain local.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json
from c122_contract import privacy_guard

H=Path(__file__).resolve().parent; A=H.parents[1]; R=A.parents[1]
REPO=R.parents[3]; BASE='6fb3c50b15db17f0e252ed65f77445ef2d1565a9'
G=Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
P=G/'results/c018_topology/T027'; E=A/'runtime/native_execution_001'
spec=importlib.util.spec_from_file_location('existing_private_guard',R/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec); spec.loader.exec_module(p)
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(f): return json.loads(f.read_bytes())
def save(f,v):
    assert not f.exists(),str(f)
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def check(f,b):
    b.decode('utf-8'); assert b'\0' not in b and len(b)<=1000000,str(f)
    privacy_guard(p,f,b)
def copy(src,dest):
    b=src.read_bytes();check(dest,b);assert not dest.exists(),str(dest)
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
    assert dest.read_bytes()==b
    return {'source':str(src),'archive':dest.relative_to(A).as_posix(),'bytes':len(b),'sha256':sha(b)}

assert not (H/'ALLOWLIST.json').exists()
assert load(E/'PROCESS_EXIT.json')['exit_code']==0
assert load(E/'OLD_GOAL_FINAL_READBACK.json')==load(E/'OLD_GOAL_BEFORE.json')
assert load(E/'TOPOLOGY_GOAL_FINAL_READBACK.json')['goal']['status']=='paused'
completion=load(A/'ROOT_NATIVE_STAGE_COMPLETION.json')
assert completion['native_thread_id']=='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
assert completion['latest_mathematical_turn_status']=='completed' and completion['all_C122_owned_roles_closed'] is True
root=load(A/'ROOT_ADJUDICATION.json')
assert root['reviewed_by']=='root_adjudicator' and root['canonical_write'] is False
for key in ('source_privacy_reviewed','complete_evidence_and_failure_history_reviewed','minimal_historical_dependencies_reviewed','scope_and_prior_contribution_corrections_read'):
    assert root[key] is True,key
manifest=load(H/'ROOT_FINAL_MANIFEST.json'); assert manifest['baseline']==BASE
included=[]; local=[]
ext={'.md','.mmd','.json','.txt','.py','.ps1','.js','.mjs','.cjs','.tex','.sha256','.diff','.csv'}
for src in sorted(P.rglob('*')):
    if not src.is_file():continue
    rel=src.relative_to(P);b=src.read_bytes();why=None
    if rel.as_posix() in {'authors/A/exact_arithmetic.log','authors/A/BINDING_BUILD_002.log'}:
        assert len(b)<10000,'Reviewed small mathematical/read-binding output exceeded frozen scope'
        included.append(copy(src,A/'topology_T027'/Path(rel.as_posix()+'.txt')))
        continue
    if src.name=='READ_EVENTS.jsonl':
        for line in b.splitlines():
            event=json.loads(line)
            assert set(event)<={'utc','path','start','end','total','sha256','lines','read_start','read_end','command','status'},str(src)
            if 'command' in event: assert event['command'] == 'read_source.ps1',str(src)
        included.append(copy(src,A/'topology_T027'/Path(rel.as_posix()+'.txt')))
        continue
    if src.name in {'RAW_SOURCE_READ_LOG.txt','READ_OUTPUTS.txt','RAW_READ_OUTPUT.txt'}:why='Raw source-read corpus explicitly designated LOCAL_ONLY; exact hashes and scoped source registries retained.'
    elif rel.as_posix() in {'authors/A1/003_PUBLIC_QUERY_RESPONSE.json','authors/A2/003_PUBLIC_QUERY_RESPONSE.json','authors/C1/003_PUBLIC_QUERY_001.json','authors/C2/005_PUBLIC_QUERY_001.json'}:why='Raw retrieved public source excerpts remain LOCAL_ONLY; exact query values, source/response hashes and URLs are retained in PUBLIC_QUERY_RECEIPTS.json. No mathematical derivation or original visible query is discarded.'
    elif src.name.startswith('PUBLIC_RETRIEVAL_') and src.suffix.lower()=='.json':why='Raw public retrieval payload designated LOCAL_ONLY by the native computation account; original captured query fields, hashes and URLs are retained in PUBLIC_RETRIEVAL_RECEIPTS_EXTRA.json. No stage-authored mathematical proof is excluded.'
    elif any(x.lower() in {'logs','downloads','__pycache__','rendered'} for x in rel.parts):why='Raw stream, cache or retrieved corpus remains LOCAL_ONLY.'
    elif src.suffix.lower() not in ext:why='Configuration, binary or uncurated stream remains LOCAL_ONLY.'
    else:
        try:check(src,b)
        except (AssertionError,ValueError,UnicodeDecodeError) as ex:why='Unchanged UTF-8/private-field guard: '+str(ex)
    if why:local.append({'native_relative':rel.as_posix(),'bytes':len(b),'sha256':sha(b),'reason':why})
    else:
        dest=A/'topology_T027'/rel
        if src.suffix.lower()=='.json':
            try:json.loads(b)
            except (ValueError,UnicodeDecodeError):
                assert len(b)==0 or src.name.lower().endswith(('stdout.json','stderr.json')),str(src)
                dest=dest.with_name(dest.name+'.txt')
        included.append(copy(src,dest))

names=('STARTING.json','NATIVE_TURN_STARTED.json','NATIVE_TURN_COMPLETED.json','OLD_GOAL_BEFORE.json','TOPOLOGY_GOAL_BEFORE.json','TOPOLOGY_GOAL_ACTIVE.json','ACTIVE_READBACK.json','FINAL_READY_GOAL_PAUSE.json','TOPOLOGY_GOAL_END_PAUSE.json','TOPOLOGY_GOAL_FINAL_READBACK.json','OLD_GOAL_FINAL_READBACK.json','SAFE_NATIVE_CLOSEOUT.json','PROCESS_EXIT.json')
for name in names:
    if (E/name).exists():included.append(copy(E/name,A/'execution_evidence/native_execution_001'/name))
for req in sorted(E.glob('REQUEST_*.json')):
    if load(req)['method'] not in {'thread/goal/get','thread/goal/set'}:continue
    included.append(copy(req,A/'execution_evidence/native_execution_001'/req.name))
    ret=E/req.name.replace('REQUEST_','RESPONSE_')
    if ret.exists():included.append(copy(ret,A/'execution_evidence/native_execution_001'/ret.name))
for name in manifest['runtime_receipts']:
    src=A/'runtime'/name;assert src.resolve().is_relative_to((A/'runtime').resolve())
    included.append(copy(src,A/'execution_evidence'/name))
deps=[]
plan=load(H/'DEPENDENCY_COPY_PLAN.json'); assert plan['baseline']==BASE
for row in plan['files']:
    src=Path(row['source']);b=src.read_bytes()
    assert len(b)==row['bytes'] and sha(b)==row['sha256']
    dest=A/row['archive'];assert dest.resolve().is_relative_to((A/'dependencies').resolve())
    included.append(copy(src,dest));deps.append({k:v for k,v in row.items() if k!='source'})
save(A/'dependencies/DEPENDENCY_ARCHIVE.json',{'schema':'c122-selected-old-dependencies-v1','baseline':BASE,'files':deps,'copies_byte_exact':True,'old_sources_changed':False,'old_verdicts_promoted':False,'corpus_reenumerated':False})
save(A/'ARCHIVE_CURATION.json',{'schema':'c122-exact-curation-v1','baseline':BASE,'created_utc':datetime.now(timezone.utc).isoformat(),'copies_byte_exact':included,'native_local_only':local,'private_transcripts_or_configuration_archived':False,'read_scope':'ROOT_READ_SCOPE.md and individual bound read-scope records; a hash or copy is not semantic reading.'})
roots=set(manifest['root_documents'])|{'ARCHIVE_CURATION.json'}
root_hashes={n:sha((A/n).read_bytes()) for n in sorted(roots)}
save(H/'FINAL_SCOPE_READY.json',{'schema':'c122-final-scope-ready-v1','baseline':BASE,'stage':'continuation_122/CB_4H','root_documents':root_hashes,'old_goal_unchanged_paused':True,'same_topology_goal_actually_paused':True,'all_C122_owned_roles_closed':True,'canonical_write':False,'formalization':'NOT_FORMALIZED'})
save(H/'ROOT_APPROVAL_PIN.json',{'schema':'c122-root-approval-pin-v1','status':'APPROVED_FOR_EXACT_ARCHIVE','reviewed_by':'root_adjudicator','baseline':BASE,'stage':'continuation_122/CB_4H','final_scope_ready_sha256':sha((H/'FINAL_SCOPE_READY.json').read_bytes()),'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,'minimal_historical_dependencies_reviewed':True,'canonical_promotion':False})
paths=[A/n for n in roots]
for folder in ('topology_T027','execution_evidence','dependencies','necessary_dependencies','PROMPT_LINEAGE','dispatch'):paths.extend((A/folder).rglob('*'))
for name in manifest['publication_sources']:
    source=A/name
    assert source.is_file() and source.resolve().is_relative_to(A.resolve()),name
    paths.append(source)
for name in ('ROOT_FINAL_MANIFEST.json','DEPENDENCY_COPY_PLAN.json','FINAL_SCOPE_READY.json','ROOT_APPROVAL_PIN.json','ISSUE_COMMENT_TEMPLATE.md','PR_ADDITION_TEMPLATE.md'):
    paths.append(H/name)
rows=[]
for f in sorted({x for x in paths if x.is_file()}):
    b=f.read_bytes();check(f,b)
    rows.append({'path':f.relative_to(REPO).as_posix(),'bytes':len(b),'sha256':sha(b)})
prefix=A.relative_to(REPO).as_posix()+'/'
assert rows and all(x['path'].startswith(prefix) for x in rows)
save(H/'ALLOWLIST.json',{'schema':'c122-exact-additive-allowlist-v1','baseline':BASE,'prefix':prefix,'files':rows,'final_scope_ready_sha256':sha((H/'FINAL_SCOPE_READY.json').read_bytes()),'root_approval_pin_sha256':sha((H/'ROOT_APPROVAL_PIN.json').read_bytes())})
print(json.dumps({'archive_files':len(rows),'native_copies':len(included),'native_local_only':len(local),'old_goal':'paused unchanged','same_topology_goal':'actually paused','new_Git_or_remote_mutations':False}))
