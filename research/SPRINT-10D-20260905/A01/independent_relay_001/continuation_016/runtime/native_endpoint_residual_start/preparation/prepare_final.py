from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,copy,difflib
R=Path(r'G:\RH_A01_20260908_001\publication\research\SPRINT-10D-20260905\A01\independent_relay_001');W=R/'.runtime/generation';D=R/'.runtime/c016_residual_prep_002';P=D/'payload'
old='relay001/continuation_016_mellin_borel';pid='relay001/continuation_016_endpoint_residual';refrel='data/'+pid+'.refs';ref=P/refrel;ref.mkdir(parents=True,exist_ok=False)
sha=lambda b:hashlib.sha256(b).hexdigest()
def wb(p,b):p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists(),p;p.write_bytes(b)
def jbytes(x):return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
oldref=W/('data/'+old+'.refs');oldbind=json.loads((oldref/'REFS_BINDINGS.json').read_bytes());sources=[]
for row in oldbind['selected_complete_original_references']:
 s=oldref/row['staged_relative_path'];raw=s.read_bytes();assert sha(raw)==row['sha256'] and len(raw)==row['bytes'];r=copy.deepcopy(row);r.update(source_path=str(s),staged_workspace_path=refrel+'/'+row['staged_relative_path']);sources.append(r);wb(ref/row['staged_relative_path'],raw)
new=[]
S=W/'results'/old;L=W/'logs'/old
for n in ['PROOF_NEW.md','blueprint.md','AUDIT.md','METHOD.md','RESULT.md','STATE_DELTA.json','certify_blocks.py','local_mellin_exact.py','endpoint_exact_checks.py','local_mellin_exact_output.json','prepare_sources.py','run_checks.py','clarify_scope.py']:
 new.append((S/n,'native/'+n,'Complete final new native source or real code; not a verifier verdict.'))
for p in (S/'archive').rglob('*'):
 if p.is_file():new.append((p,'native/ar/'+p.relative_to(S/'archive').as_posix().replace('scope_clarification_v1/','scope/'),'Complete unchanged archived source or actual scope clarification/diff.'))
for n in ['block_02_certificate.json','endpoint_exact_checks.json','endpoint_exact_checks.stdout.txt','endpoint_exact_checks.stderr.txt','endpoint_execution.json','execution.json','m02.stdout.txt','m02.stderr.txt','local_mellin.stdout.txt','local_mellin.stderr.txt','source_binding_and_adaptation.json','scope_clarification.json']:
 new.append((L/n,'native/logs/'+n,'Complete actual finite execution/report/error evidence, not an infinite proof.'))
for base,prefix in [(R/'.runtime/c016_spectral_endpoint_attack_001','spectral'),(R/'.runtime/c016_mellin_interface_attack_001','interface')]:
 for p in base.rglob('*'):
  if p.is_file():new.append((p,prefix+'/'+p.relative_to(base).as_posix(),'Complete new author endpoint/interface package; all dependencies and limitations retained.'))
for p in (R/'.runtime/c016_actual_endpoint_attack_001').rglob('*'):
 if p.is_file():new.append((p,'amplitude/'+p.relative_to(R/'.runtime/c016_actual_endpoint_attack_001').as_posix(),'Complete independent amplitude and negative-axis countertest, preserved before/after comparison with all actual source bindings.'))
for s,n,role in new:
 raw=s.read_bytes();wb(ref/n,raw);sources.append({'source_path':str(s),'staged_relative_path':n,'staged_workspace_path':refrel+'/'+n,'bytes':len(raw),'sha256':sha(raw),'complete_original_byte_copy':True,'role':role,'source_origin_paths_provenance_only':True})
oldinput=(W/('data/'+old+'.md')).read_bytes();inp=oldinput.replace(old.encode(),pid.encode());inp=inp.replace(b'the complete matching mathematical proofs and dependencies. Follow the\nactual native primary-source workflow after complete matching-reference\nreading.',b'the complete NEW statements and necessary proof arguments. Start new\nmathematics promptly and consult remaining complete historical sources ON\nDEMAND; do not re-review every staged file before exploring a hypothesis.\nAny accepted conclusion still requires the complete dependency chain.\nUse the actual native public primary-source workflow as needed.');canonical=(R/'continuation_016/inputs/ORIGINAL_PROBLEM.md').read_bytes();assert inp.split(b'## New matching native task: independent continuation research')[0]==canonical+b'\n\n';wb(P/('data/'+pid+'.md'),inp)
task=[]
for n in ['LANE_OBJECTIVE.md','REFERENCE_SCOPE.md']:
 raw=(D/n).read_bytes();wb(ref/n,raw);task.append({'path':n,'bytes':len(raw),'sha256':sha(raw)})
bind={'problem_id':pid,'state':'PREPARED_NOT_LAUNCHED','input_path':'data/'+pid+'.md','input_bytes':len(inp),'input_sha256':sha(inp),'reference_dir':refrel,'original_problem':oldbind['original_problem'],'actual_generation_contract':oldbind['actual_generation_contract'],'selected_complete_original_references':sources,'new_task_files':task,'boundary':'Full source copies only; old status is never a premise. Single fresh lead; original-first saves required before any matching reference. No verifier calls authorized.'}
wb(ref/'REFS_BINDINGS.json',jbytes(bind));checks=''.join(sha(p.read_bytes())+'  '+p.relative_to(ref).as_posix()+'\n' for p in sorted(ref.rglob('*')) if p.is_file());wb(ref/'CHECKSUMS.sha256',checks.encode())
oldlaunch=(L/'preparation/launch.ps1').read_text(encoding='utf-8-sig');launch=oldlaunch.replace('continuation_016_mellin_borel','continuation_016_endpoint_residual').replace('mBorel','eResidual').replace('MBorel','EResidual')
oldprompt='After the saved original-first gate, independently audit the complete new good-radius, translation, endpoint and local Mellin proofs and their full dependencies, then make a substantive attempt on the actual forced full C_b-Q C_a Borel singularity or signed exponential-type lower.'
newprompt='After the saved original-first gate, independently audit the new complete forced-amplitude/exact-residual proof and the new complete spectral endpoint/interface theorem with their full load-bearing sources. Make a substantive attempt to control the COMPLETE actual residual and establish signed-source noncancellation, or obtain an exact contrary result and change method toward the original physical alternatives. Do not repeat the predecessor checkpoint. Complete relative estimates or full angular/Mellin closure are concrete options, not mandatory routes. The leading model alone is not the source.'
assert launch.count(oldprompt)==1;launch=launch.replace(oldprompt,newprompt);prep=P/('logs/'+pid+'/preparation');wb(prep/'launch.ps1',launch.encode())
config=json.loads((L/'preparation/LAUNCH_CONFIG.json').read_bytes());config.update(problem_id=pid,input_path=bind['input_path'],reference_dir=refrel,input_sha256=sha(inp),refs_bindings_sha256=sha((ref/'REFS_BINDINGS.json').read_bytes()),refs_checksums_sha256=sha((ref/'CHECKSUMS.sha256').read_bytes()),launcher_path=str(W/'logs'/pid/'preparation/launch.ps1'),launcher_sha256=sha((prep/'launch.ps1').read_bytes()),prepared_at_utc=datetime.now(timezone.utc).isoformat());config['launch_command']="& '"+config['launcher_path']+"' -Start";wb(prep/'LAUNCH_CONFIG.json',jbytes(config))
assert sha((W/'AGENTS.md').read_bytes())==config['generation_AGENTS_sha256']
stager=(R/'.runtime/c016_mellin_borel_prepare_001/stage_once.py').read_bytes().replace(old.encode(),pid.encode());wb(D/'stage_once.py',stager)
files=[{'path':p.relative_to(P).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(P.rglob('*')) if p.is_file()]
plan={'problem_id':pid,'workspace':str(W),'created_at_utc':datetime.now(timezone.utc).isoformat(),'files':files,'source_checks':sources,'state':'PREPARED_NOT_LAUNCHED','native_model_started':False,'original_goal_completed':False};wb(D/'FROZEN_PLAN.json',jbytes(plan));wb(D/'launch.diff',''.join(difflib.unified_diff(oldlaunch.splitlines(True),launch.splitlines(True),fromfile='previous launcher',tofile='new endpoint residual launcher')).encode())
for row in sources:assert Path(row['source_path']).read_bytes()==(P/row['staged_workspace_path']).read_bytes()
print(json.dumps({'status':'PRIVATE_NEW_PAYLOAD_FROZEN','files':len(files),'complete_sources':len(sources),'source_bytes':sum(x['bytes'] for x in sources),'input_bytes':len(inp),'input_sha256':sha(inp),'refs_bindings_sha256':config['refs_bindings_sha256'],'launcher_sha256':config['launcher_sha256'],'plan_sha256':sha((D/'FROZEN_PLAN.json').read_bytes()),'native_started':False},indent=2))



