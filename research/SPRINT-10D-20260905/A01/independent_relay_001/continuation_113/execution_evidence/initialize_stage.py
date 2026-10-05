"""Freeze C113 bytes/time/local boundary; no Goal/config/index mutation."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import hashlib, json, subprocess
A=Path(__file__).resolve().parents[1]; R=A.parent; REPO=R.parents[3]
G=R/'continuation_097/native/generation'
def sha(b):return hashlib.sha256(b).hexdigest()
def save(p,v):
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def git(*args):return subprocess.run(['git','-c','core.longpaths=true','-c','core.fsmonitor=false',*args],cwd=REPO,capture_output=True,check=True).stdout
t0=datetime.fromisoformat('2026-10-05T04:33:00+00:00')
raw=Path('C:/Users/dell/Downloads/C113_JOINT_ZERO_CONTROL_TUBE_CERTIFICATION_TASK.md').read_bytes()
assert not (A/'USER_TASK.md').exists()
(A/'USER_TASK.md').write_bytes(raw)
assert not (G/'data/c018_topology/T018.md').exists() and not (G/'results/c018_topology/T018').exists()
bound={'T0':t0.isoformat(),'T0_basis':'First observed current-task UTC after complete attachment read; fixed across C113',
 'formula_checkpoint_utc':(t0+timedelta(minutes=90)).isoformat(),
 'discovery_checkpoint_utc':(t0+timedelta(hours=4)).isoformat(),
 'stop_new_exploration_utc':(t0+timedelta(hours=9)).isoformat(),
 'hard_deadline_utc':(t0+timedelta(hours=12)).isoformat(),
 'review_closeout_reserved_hours':3,'baseline':'eac923c9d14d15485c5b3537ae128502d3cd7ca2',
 'prior_baseline':'857275ddc587476f7c5d1e0b0cca7c0084ee7902',
 'same_goal_native':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611',
 'old_goal':'01a080e3-282a-72b1-9b37-66bc1ef76205','native_workspace':str(G),
 'native_problem':'c018_topology/T018','native_results':str(G/'results/c018_topology/T018'),
 'new_goal_or_lead':False,'max_authors':3,'max_independent_reviewers':2,
 'max_new_child_contexts':5,'native_peak':4,'requested_math_model':'gpt-6-astra',
 'requested_math_effort':'ultra','upstream_execution_identity':'UNKNOWN',
 'new_float_scattering':0,'new_optimization_scan':0,'new_numeric_continuation':0,
 'new_large_interval_sweep':0,'automatic_C114':False,'RH_MODE':'RETHLAS_ONLY',
 'history_visibility':'HISTORY_AWARE, reuse C107 scoped corpus; C095 and C105 exact anchors'}
save(A/'BOUNDARY.json',bound)
head=git('rev-parse','HEAD').decode().strip();branch=git('branch','--show-current').decode().strip()
assert head=='006686eddaa0575e1fe113c3b28612000d0020ee' and branch=='author/sprint10d-a01-independent-control'
status=git('status','--porcelain=v1','-z');(A/'runtime/INITIAL_LOCAL_STATUS.z').write_bytes(status)
index=(REPO/'.git/index').read_bytes()
save(A/'runtime/T0_INPUT_RECEIPT.json',{'T0':bound['T0'],'observed_save_utc':datetime.now(timezone.utc).isoformat(),'task_bytes':len(raw),'task_sha256':sha(raw),'local_head':head,'branch':branch,'index_sha256':sha(index),'status_sha256':sha(status),'new_problem_preexists':False,'config_changes':0,'model_tests':0,'history_reset':False})
configs=json.loads((R/'continuation_107/runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json').read_bytes())
for row in configs:
    b=Path(row['path']).read_bytes();assert len(b)==row['bytes'] and sha(b)==row['sha256'],row['path']
save(A/'runtime/UNCHANGED_NATIVE_CONFIG_SOURCES.json',configs)
old=[]
for top in ('data','memory','results'):
    for f in sorted((G/top).rglob('*')):
        if f.is_file():
            b=f.read_bytes();old.append({'path':f.relative_to(G).as_posix(),'bytes':len(b),'sha256':sha(b)})
save(A/'runtime/OLD_NATIVE_BOUNDARY_HASHES.json',{'observed_utc':datetime.now(timezone.utc).isoformat(),'files':old,'scope':'All prior native data/memory/results. Exclude new T018 only after registration.'})
(A/'CURRENT_GOAL_OBJECTIVE.md').write_bytes((R/'continuation_107/CURRENT_GOAL_OBJECTIVE.md').read_bytes())
(A/'CURRENT_STAGE_REGISTRATION.md').write_text('C113 / topology T018, SAME Goal/native. Joint full augmented wall and c/t=0 on one actual candidate tube; compare full finite feedback and old anchor inverse plus independently paid new-region perturbation. Preserve full off-zero physics and cumulative analytic/geometry costs. No forbidden fresh or memory retry. No automatic C114.\n',encoding='utf-8')
(A/'RESUME.md').write_text('C113 input/time/local boundary frozen. Native NOT_STARTED until supported readback and finite-entry receipts. CB/SC UNRESOLVED; old Goal unchanged. Reuse the frozen C107 index; no corpus rebuild.\n',encoding='utf-8')
print(json.dumps({'T0':bound['T0'],'hard_deadline':bound['hard_deadline_utc'],'task_bytes':len(raw),'old_native_files_pinned':len(old),'head':head,'configuration_changes':0,'model_tests':0}))

