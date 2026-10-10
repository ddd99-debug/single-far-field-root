"""Exact private additive curation of this bounded stage.
Uses the same old credential/policy/privacy guards; executes only after actual
completion, same-Goal pause and ROOT approval of a manifest of exact sources.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json
from cb_degree2_last_trial_01_contract import privacy_guard

H=Path(__file__).resolve().parent
B=H.parents[1]
REPO=Path('G:/RH_A01_20260908_001/publication')
R=REPO/'research/SPRINT-10D-20260905/A01/independent_relay_001'
BASE='9d314eaa2a617f41d75278fb2b4f30fbf5445e2f'
STAGE='continuation_133/CB_DEGREE2_LAST_TRIAL_01'
spec=importlib.util.spec_from_file_location('existing_private_guard',R/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
load=lambda f:json.loads(f.read_bytes())
sha=lambda raw:hashlib.sha256(raw).hexdigest()
def save(f,obj):
    assert not f.exists(),str(f)
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def safe(f,raw):
    raw.decode('utf-8');assert b'\0' not in raw and len(raw)<=1000000,str(f)
    privacy_guard(p,f,raw)
def copy(src,dest,expected):
    raw=src.read_bytes();assert len(raw)==expected['bytes'] and sha(raw)==expected['sha256'],str(src)
    safe(dest,raw)
    if dest.exists():assert dest.read_bytes()==raw,'Existing copy differs: '+str(dest)
    else:dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
    return {'source':str(src),'archive':dest.relative_to(B).as_posix(),'bytes':len(raw),'sha256':sha(raw)}

assert not (H/'ALLOWLIST.json').exists()
manifest=load(H/'ROOT_FINAL_MANIFEST.json')
assert manifest['baseline']==BASE and manifest['stage']==STAGE
N=Path(manifest['native_results']).resolve()
assert N==Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T038').resolve()
actual=load(B/'runtime/app_native_execution_001/MATH_COMPLETED_READBACK.json')
assert actual['thread']['id']==manifest['native_id'] and actual['latestTurn']['status']=='completed' and actual['latestTurn'].get('error') is None
close=load(B/'runtime/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json')
assert close['same_goal_native']==manifest['native_id'] and close['Goal_status']=='paused' and close['old_Goal_unchanged_paused']
root=load(B/'ROOT_ADJUDICATION.json')
assert root['reviewed_by']=='root_adjudicator' and root['canonical_write'] is False
for key in ('source_privacy_reviewed','complete_evidence_and_failure_history_reviewed','minimal_historical_dependencies_reviewed','scope_and_prior_contribution_corrections_read','all_current_stage_owned_roles_closed'):
    assert root[key] is True,key
ready=load(N/'FINAL_READY.json')
assert manifest['native_final_stage']=='CB-DEGREE2-LAST-TRIAL-01' and ready['problem_id']=='c018_topology/T038' and ready['same_native_goal_reference']==manifest['native_id'] and ready['safe_to_pause'] and ready['owned_pending_requests']==0
assert {r['role'] for r in ready['owned_roles']}=={'A','B','C','R1','R2'}
for role in ready['owned_roles']:
    close_raw=(N/role['close_return']).read_bytes()
    assert sha(close_raw)==role['sha256']
    close=json.loads(close_raw)
    response=close.get('result',close.get('return'))
    assert 'completed' in response['previous_status'],role['role']
for name,digest in ready['hashes'].items():assert sha((N/name).read_bytes())==digest,name
assert sha((N/'FINAL_READY.json').read_bytes())==manifest['final_ready_sha256']
all_native={f.relative_to(N).as_posix():f for f in N.rglob('*') if f.is_file()}
selected={r['path']:r for r in manifest['selected_native_files']}
local={r['path']:r for r in manifest['local_only_native_files']}
assert set(selected).isdisjoint(local) and set(selected)|set(local)==set(all_native),'Every native file must be classified'
included=[]
for name,r in sorted(selected.items()):
    rel=Path(name);assert not rel.is_absolute() and '..' not in rel.parts
    assert not any(x.lower() in {'logs','sources','downloads','local_only','public_local_only','__pycache__'} for x in rel.parts)
    if rel.suffix.lower()=='.log':
        approved_math_logs={'authors/A/gaunt_moments_exact.log': 'a27cc4d88a2bfde9fa6b4a284582b4ab2252dace5a3883028d5e6b34e4bcbb6e', 'authors/A/hankel_recurrence_exact.log': '07348a631e85f0943a3d1c10d47b488699353e5299bb8d9fdb16ab48332e979b', 'review_packet001/exact_checks/A/gaunt_moments_exact.log': 'a27cc4d88a2bfde9fa6b4a284582b4ab2252dace5a3883028d5e6b34e4bcbb6e', 'review_packet001/exact_checks/A/hankel_recurrence_exact.log': '07348a631e85f0943a3d1c10d47b488699353e5299bb8d9fdb16ab48332e979b', 'review_packet002/packet001/exact_checks/A/gaunt_moments_exact.log': 'a27cc4d88a2bfde9fa6b4a284582b4ab2252dace5a3883028d5e6b34e4bcbb6e', 'review_packet002/packet001/exact_checks/A/hankel_recurrence_exact.log': '07348a631e85f0943a3d1c10d47b488699353e5299bb8d9fdb16ab48332e979b', 'reviewers/R1/FREEZE_RAW.log': '19679a7b1fcb0e9aecdfc22daa1be3560034968ef048fc78fe87da8fe1a1c9cc', 'reviewers/R1/INDEPENDENT_EXACT_RAW.log': '1a0143eb1f56cf37ae3ec03d2496d89bd92acf9d05e3ec27bb60cbb8d3e844f9', 'reviewers/R1/scope_repair001/EXACT_RAW.log': '185c7fe69133344c71123999f64e66a5852bdbf79cff3bded255b2f94ce3378a', 'reviewers/R1/scope_repair001/FREEZE_RAW.log': 'c03ca0122eb712a93bd7eb590f46117d53c62687e6bf9573fc368172134e6daf', 'reviewers/R1/SUPPLEMENTARY_EXACT_RAW.log': '55a957d2e9732401300d155835d598ed648a2ec7917ffb7a3973e8107f7a6036', 'reviewers/R2/independent_exact_checks.log': 'f68d0828954b4adffd67d7df2a9cbbd9a6fa716cb4a295f22f4223caad514a35', 'reviewers/R2/scope_repair001/exact_old_radius_checks.log': 'a0cde665ec7a37769bff3e0b859437db2801e20ae044887fafd2cdaa27296da4'}
        assert name in approved_math_logs and sha(all_native[name].read_bytes())==approved_math_logs[name], 'Only exact reviewed short mathematical outputs are allowed'
    else:
        assert rel.suffix.lower() in {'.md','.json','.txt','.mmd','.py','.ps1','.js','.mjs','.cjs','.tex','.sha256','.diff','.csv'}
    included.append(copy(all_native[name],B/'topology_T038'/rel,r))
for name,r in sorted(local.items()):
    raw=all_native[name].read_bytes()
    assert len(raw)==r['bytes'] and sha(raw)==r['sha256'] and r['reason']
for r in manifest['extra_exact_copies']:
    dest=B/r['archive'];assert dest.resolve().is_relative_to(B.resolve())
    included.append(copy(Path(r['source']),dest,r))
save(B/'ARCHIVE_CURATION.json',{'schema':'cb-degree2-last-trial-01-exact-curation-v1','baseline':BASE,'created_utc':datetime.now(timezone.utc).isoformat(),'copies_byte_exact':included,'native_local_only':list(local.values()),'private_transcripts_or_configuration_archived':False,'old_sources_changed':False,'old_verdicts_promoted':False,'hashes_are_not_semantic_reading':True})
roots=manifest['root_documents']+['ARCHIVE_CURATION.json']
root_hashes={}
for name in roots:
    f=B/name;assert f.resolve().is_relative_to(B.resolve()) and f.is_file()
    safe(f,f.read_bytes());root_hashes[name]=sha(f.read_bytes())
save(H/'FINAL_SCOPE_READY.json',{'schema':'cb-degree2-last-trial-01-final-scope-ready-v1','baseline':BASE,'stage':STAGE,'root_documents':root_hashes,'old_goal_unchanged_paused':True,'same_topology_goal_actually_paused':True,'all_current_stage_owned_roles_closed':True,'canonical_write':False,'formalization':'NOT_FORMALIZED','archive_separate_private_ref':True,'PR91_untouched':True})
save(H/'ROOT_APPROVAL_PIN.json',{'schema':'cb-degree2-last-trial-01-root-approval-pin-v1','status':'APPROVED_FOR_EXACT_ARCHIVE','reviewed_by':'root_adjudicator','baseline':BASE,'stage':STAGE,'final_scope_ready_sha256':sha((H/'FINAL_SCOPE_READY.json').read_bytes()),'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,'minimal_historical_dependencies_reviewed':True,'canonical_promotion':False})
paths=[B/n for n in roots]+[B/r['archive'] for r in included]
for name in manifest['extra_stage_files']:
    f=B/name;assert f.resolve().is_relative_to(B.resolve()) and f.is_file();paths.append(f)
for name in ('ROOT_FINAL_MANIFEST.json','FINAL_SCOPE_READY.json','ROOT_APPROVAL_PIN.json','ISSUE_COMMENT_TEMPLATE.md'):
    paths.append(H/name)
rows=[]
for f in sorted(set(paths)):
    raw=f.read_bytes();safe(f,raw)
    rows.append({'path':f.relative_to(REPO).as_posix(),'bytes':len(raw),'sha256':sha(raw)})
prefix=B.relative_to(REPO).as_posix()+'/'
assert rows and all(r['path'].startswith(prefix) for r in rows)
save(H/'ALLOWLIST.json',{'schema':'cb-degree2-last-trial-01-exact-additive-allowlist-v1','baseline':BASE,'prefix':prefix,'files':rows,'final_scope_ready_sha256':sha((H/'FINAL_SCOPE_READY.json').read_bytes()),'root_approval_pin_sha256':sha((H/'ROOT_APPROVAL_PIN.json').read_bytes())})
print(json.dumps({'archive_files':len(rows),'native_copies':len(included),'native_local_only':len(local),'new_remote_writes':0}))

