"""C120 authentic static inputs and labels-only reuse of existing finite entry."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib, json, subprocess
A=Path(__file__).resolve().parents[1];R=A.parent;OLD=R/'continuation_119';REPO=R.parents[3]
G=R/'continuation_097/native/generation';P=G/'results/c018_topology/T025'
BASE='841dce2218deab3d83c0e605de682776b49066a4';T0=datetime.fromisoformat('2026-10-06T11:35:32+00:00')
sha=lambda b:hashlib.sha256(b).hexdigest()
def new(p,b):
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def js(p,v):new(p,(json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode('utf-8'))
def git(*a):return subprocess.run(['git','-c','core.longpaths=true','-c','core.fsmonitor=false',*a],cwd=REPO,capture_output=True,check=True).stdout
raw=Path('C:/Users/dell/Downloads/C120_FIXED_PLANE_STATIC_MATCHING_AND_MECHANISM_RESET_TASK.md').read_bytes()
assert not P.exists() and not (G/'data/c018_topology/T025.md').exists()
new(A/'USER_TASK.md',raw);new(A/'CURRENT_GOAL_OBJECTIVE.md',(OLD/'CURRENT_GOAL_OBJECTIVE.md').read_bytes())
bound={'T0':T0.isoformat(),'T0_basis':'Unified current observation after attachment read before research; never reset','checkpoint_utc':(T0+timedelta(hours=3)).isoformat(),'stop_new_discovery_utc':(T0+timedelta(hours=9)).isoformat(),'hard_deadline_utc':(T0+timedelta(hours=12)).isoformat(),'review_closeout_reserved_hours':3,'baseline':BASE,'same_goal_native':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','old_goal':'01a080e3-282a-72b1-9b37-66bc1ef76205','native_workspace':str(G),'native_problem':'c018_topology/T025','native_results':str(P),'new_goal_or_lead':False,'max_authors':3,'max_independent_reviewers':2,'native_peak_cap':4,'requested_math_model':'gpt-6-astra','requested_math_effort':'ultra','upstream_execution_identity':'UNKNOWN','automatic_C121':False,'RH_MODE':'RETHLAS_ONLY','history_visibility':'HISTORY_AWARE targeted full statements and proofs; C107 index reused','control_plane':'Supported same-thread finite execution; no Goal resume capability claimed','new_floating_scattering':0,'new_optimization_scan':0,'new_numerical_continuation':0,'new_large_interval_sweep':0,'frozen_automatic_routes':['C117-C119 endpoint-F','second-order predictors','generic preconditioning','scalar flux strengthening','recovery exponent strengthening'],'static_original_source':'fixed unit p, not old auxiliary homotopy','legacy_read_handle34478':'UNKNOWN_UNTOUCHED'}
js(A/'BOUNDARY.json',bound)
head=git('rev-parse','HEAD').decode().strip();branch=git('branch','--show-current').decode().strip()
assert head=='006686eddaa0575e1fe113c3b28612000d0020ee' and branch=='author/sprint10d-a01-independent-control'
remote=git('ls-remote','origin','refs/heads/'+branch).decode().split()[0];assert remote==BASE,'Actual increment: stop and read before launch'
status=git('status','--porcelain=v1','-z');new(A/'runtime/INITIAL_LOCAL_STATUS.z',status)
js(A/'runtime/T0_INPUT_RECEIPT.json',{'T0':bound['T0'],'at':datetime.now(timezone.utc).isoformat(),'task_bytes':len(raw),'task_sha256':sha(raw),'local_head':head,'branch':branch,'remote_author_head':remote,'index_sha256':sha((REPO/'.git/index').read_bytes()),'status_sha256':sha(status),'model_test_requests':0,'goal_mutations':0,'history_reset':False})
configs=json.loads((OLD/'runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json').read_bytes())
for row in configs:
    b=Path(row['path']).read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256']
js(A/'runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json',configs)
old=[]
for top in ('data','memory','results'):
    for f in sorted((G/top).rglob('*')):
        if f.is_file():
            b=f.read_bytes();old.append({'path':f.relative_to(G).as_posix(),'bytes':len(b),'sha256':sha(b)})
js(A/'runtime/OLD_NATIVE_BOUNDARY_HASHES.json',{'at':datetime.now(timezone.utc).isoformat(),'files':old,'scope':'Prior data/memory/results before T025; byte preservation, not semantic audit'})
entries=json.loads((OLD/'INPUT_MANIFEST.json').read_bytes())['entries']
for row in entries:
    b=(G/row['staged_path']).read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256']
    row['reuse_status']='EXACT_EXISTING_ALIAS on demand; original mathematical scope only, no verdict inheritance'
for rel in ('RESULT.md','ROUTE_SELF_REVIEW.md','PAUSE_HANDOFF.md','RESUME.md','ROOT_MATHEMATICAL_ADJUDICATION.md','ROOT_READ_SCOPE.md','VERIFICATION_DISPOSITION.md','RESUME_POST_ARCHIVE004.md','FINAL_STAGE_READBACK.json'):
    f=OLD/rel;b=f.read_bytes();local=rel in ('RESUME_POST_ARCHIVE004.md','FINAL_STAGE_READBACK.json');rp=f.relative_to(REPO).as_posix()
    if not local:assert git('show',BASE+':'+rp)==b,rp
    dst='inputs/c120/C119/'+rel;new(G/dst,b)
    entries.append({'source_commit':None if local else BASE,'source_repo_path':None if local else rp,'source_local_path':str(f) if local else None,'staged_path':dst,'bytes':len(b),'sha256':sha(b),'reuse_status':'Recovery/strategy boundary only; AUTHOR_RESEARCH; not carrying mathematical premise'})
manifest={'schema':'c120-exact-inputs-v1','baseline':BASE,'entries':entries,'corpus_rebuilt':False,'acceptance_inherited':False,'authority':'Actual visible human C120 authorization plus byte-frozen attachment','privacy':'No hidden/private full transcript or credential export'}
js(A/'INPUT_MANIFEST.json',manifest);new(G/'INPUT_MANIFEST_C120.json',(A/'INPUT_MANIFEST.json').read_bytes())
new(G/'BOUNDARY_C120.json',(A/'BOUNDARY.json').read_bytes());new(G/'CURRENT_GOAL_OBJECTIVE_C120.md',(A/'CURRENT_GOAL_OBJECTIVE.md').read_bytes())
prompt=(A/'NATIVE_STAGE_PROMPT.md').read_bytes()
new(G/'data/c018_topology/T025.md',prompt);new(G/'data/c018_topology/T025/refs/USER_TASK.md',raw);new(G/'data/c018_topology/T025/refs/USER_AUTHORIZATION.md',(A/'USER_AUTHORIZATION.md').read_bytes())
new(G/'inputs/c120/CURRENT_DISPATCH/lead_001.md',prompt);js(P/'INPUT_BOUNDARY.json',bound)
records=[]
for src,rel,kind in ((A/'USER_TASK.md','WEB_TASK_ORIGINAL.md','ORIGINAL_ATTACHMENT_BYTES'),(A/'USER_AUTHORIZATION.md','USER_AUTHORIZATION.md','ACTUAL_VISIBLE_USER_UTF8_SERIALIZATION'),(A/'NATIVE_STAGE_PROMPT.md','MAIN_DISPATCH.md','ACTUAL_PREBOUND_VISIBLE_PROMPT')):
    b=src.read_bytes();new(A/'prompt_lineage'/rel,b);records.append({'kind':kind,'archive':rel,'bytes':len(b),'sha256':sha(b),'reconstructed':False})
js(A/'prompt_lineage/SOURCE_MANIFEST_INITIAL.json',{'records':records,'baseline':BASE,'dispatch_pending':True,'old_prompts':'Existing original sources only, never reconstructed','hidden_private_transcript_exported':False})
sources=[]
for name in ('read_native_state.py','launch_native.py','snapshot_remote.py','check_preservation.py'):
    f=OLD/'runtime'/name;s=f.read_text(encoding='utf-8').replace('C119','C120').replace('c119','c120').replace('T024','T025').replace('52d0461bb7dff49fc4d004d37ed95f0467fb75ca',BASE)
    s=s.replace('automatic_C120','automatic_C121')
    new(A/'runtime'/name,s.encode('utf-8'));sources.append({'source':str(f),'source_sha256':sha(f.read_bytes()),'destination':name,'change':'Stage and baseline labels only; same existing APIs,60s RPC, requested configuration, permissions, safeguards'})
js(A/'runtime/ENTRY_ADAPTATION.json',{'at':datetime.now(timezone.utc).isoformat(),'sources':sources,'original_native_uuid_from_actual_C119_binding':json.loads((OLD/'GOAL_BINDING.json').read_bytes())['same_goal_native'],'task_sha256':sha(raw)})
new(A/'CURRENT_STAGE_REGISTRATION.md',b'C120 T025 same Goal/native; fixed original unit-plane static complete matching, max3 complementary authors, no C121.\n')
new(A/'RESUME.md',b'C120 authentic input frozen; native NOT_STARTED pending supported actual binding/increment checks. CB/SC UNRESOLVED. No Goal resume claim.\n')
js(A/'runtime/INPUT_SETUP_RECEIPT.json',{'at':datetime.now(timezone.utc).isoformat(),'task_bytes':len(raw),'task_sha256':sha(raw),'old_files_pinned':len(old),'entries':len(entries),'source_commit':BASE,'old_files_modified':False})
print(json.dumps({'T0':bound['T0'],'hard_deadline':bound['hard_deadline_utc'],'task_bytes':len(raw),'task_sha256':sha(raw),'old_files_pinned':len(old),'entries':len(entries),'new_model_requests':0}))
