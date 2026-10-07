"""Freeze authorized CB-NEXT-02 inputs without changing any existing checkout."""
from pathlib import Path
from datetime import datetime,timedelta,timezone
import ast,hashlib,json,os,subprocess

I=Path(__file__).resolve().parent
R=I.parents[1]; REPO=R.parents[3]
B=R/'continuation_124/CB_NEXT_02'
OLD=R/'continuation_123/CB_NEXT_01'
G=R/'continuation_097/native/generation'
P=G/'results/c018_topology/T029'
REF=G/'data/c018_topology/T029.refs'
BASE='5efdebc2ad91c9ddda75912f0191c081dcde437f'
TASK_COMMIT='fe1d77879d9bb78423e6cb0ac40450b328add1cf'
T=datetime(2026,10,7,10,50,51,tzinfo=timezone.utc)
sha=lambda raw:hashlib.sha256(raw).hexdigest()
env=dict(os.environ,GIT_OPTIONAL_LOCKS='0')
def git(*a):
    x=subprocess.run(['git','-c','core.longpaths=true','-c','core.fsmonitor=false',*a],cwd=REPO,env=env,capture_output=True)
    assert x.returncode==0,x.stderr.decode(errors='replace');return x.stdout
def save(path,value):
    if path.exists():
        assert json.loads(path.read_bytes())==value,str(path);return
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def copy(src,dst):
    if dst.exists():
        assert dst.read_bytes()==src.read_bytes(),str(dst);return
    dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(src.read_bytes())

assert not (B/'BOUNDARY.json').exists() and not (B/'runtime/launch_native.py').exists() and not (B/'runtime/native_execution_001').exists(),'Never duplicate a started entry.'
raw=(I/'TASK.md').read_bytes();manifest=json.loads((I/'MANIFEST.json').read_bytes())
assert manifest['logical_stage']=='CB-NEXT-02' and manifest['mathematical_baseline']==BASE
assert manifest['execution_started_by_web'] is False and len(manifest['files'])==1
entry=manifest['files'][0]
assert entry['path']=='TASK.md' and entry['bytes']==len(raw) and entry['sha256']==sha(raw)
assert entry['git_blob_sha1']==hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
B.mkdir(parents=True,exist_ok=True);(B/'runtime').mkdir(exist_ok=True);P.mkdir(parents=True,exist_ok=True);REF.mkdir(parents=True,exist_ok=True)
for name in ('TASK.md','MANIFEST.json','INPUT_READ_RECEIPT.json'):
    copy(I/name,B/'INPUTS'/name);copy(I/name,REF/name)
copy(I/'read_fixed_task.py',B/'runtime/read_fixed_task.py');copy(Path(__file__),B/'runtime'/Path(__file__).name)
copy(OLD/'CURRENT_GOAL_OBJECTIVE.md',B/'CURRENT_GOAL_OBJECTIVE.md')
save(B/'TASK_BYTES_VALIDATED.json',{'task_commit':TASK_COMMIT,'math_baseline':BASE,'TASK_bytes':len(raw),'TASK_sha256':sha(raw),'git_blob_sha1':entry['git_blob_sha1'],'MANIFEST_sha256':sha((I/'MANIFEST.json').read_bytes()),'manifest_and_original_bytes_match':True,'checkout_reset_merge_fetch':False})
required=['RESULT.md','RESUME.md','topology_T028/review_packet002/STATEMENT.md','topology_T028/review_packet002/PROOF.md','topology_T028/review_packet002/DEPENDENCIES.md','topology_T028/CLARIFICATION_SCOPE_002.md','topology_T028/REVIEW_COVERAGE.md','topology_T028/CLAIM_VS_PRIORS.md','topology_T028/PHYSICAL_FOLLOWTHROUGH_BOUNDARY.md','topology_T028/RESUME.md','topology_T028/PAUSE_HANDOFF.md']
deps=[]
for n,name in enumerate(required,1):
    src=OLD/name;repo_path=src.relative_to(REPO).as_posix()
    frozen=git('show',BASE+':'+repo_path)
    assert src.read_bytes()==frozen,'Changed dependency: '+repo_path
    dst=REF/'sources'/(str(n).zfill(2)+'_'+Path(name).name)
    dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(frozen)
    deps.append({'repository_path':repo_path,'commit':BASE,'native_reference':dst.relative_to(G).as_posix(),'bytes':len(frozen),'sha256':sha(frozen),'working_bytes_equal_frozen_Git_object':True})
save(REF/'DEPENDENCY_INPUTS.json',{'sources':deps,'old_two_translation_proof_and_erratum_frozen':True,'old_reviews_not_repeated':True,'physical_followthrough':'AUTHOR_RESEARCH_ONLY','sources_are_evidence_not_old_dispatch_instructions':True})
copy(REF/'DEPENDENCY_INPUTS.json',B/'DEPENDENCY_INPUTS.json')
head=git('rev-parse','HEAD').decode().strip();idx=sha((REPO/'.git/index').read_bytes())
assert head=='006686eddaa0575e1fe113c3b28612000d0020ee'
assert idx=='df2c3183d3377a850d1c32ee3852552597572448d9ec554a0f759e177da0fc12'
remote=git('ls-remote','origin','refs/heads/author/sprint10d-a01-independent-control','refs/heads/archive/a01-cb-next-01-20261007').decode().splitlines()
assert any(row.startswith(BASE+'\t') for row in remote)
assert any(row.startswith('609bc2a1521f1570cff4396a03b8b1db42061381\t') for row in remote)
save(B/'PRESERVATION_BASELINE.json',{'recorded_utc':datetime.now(timezone.utc).isoformat(),'head':head,'branch':git('branch','--show-current').decode().strip(),'index_sha256':idx,'remote_heads_observed':remote,'dependencies':deps,'C064_fork_canonical_and_old_evidence_not_written':True,'no_checkout_reset_merge_fetch':True})
boundary={'logical_stage':'CB-NEXT-02','directory_alias':'continuation_124/CB_NEXT_02; native problem c018_topology/T029','T0':T.isoformat(),'T0_basis':'First actual status/input observation in this user-authorized turn, before authenticated task reads; not reset after setup','hard_deadline_utc':(T+timedelta(minutes=180)).isoformat(),'first_comparison_target_utc':(T+timedelta(minutes=50)).isoformat(),'freeze_review_target_utc':(T+timedelta(minutes=105)).isoformat(),'math_safe_close_target_utc':(T+timedelta(minutes=130)).isoformat(),'archive_reserve_minutes':50,'archive_reserve_basis':'Existing cumulative policy and authenticated complete readback cost in last stage','baseline':BASE,'task_commit':TASK_COMMIT,'same_goal_native':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','old_goal':'01a080e3-282a-72b1-9b37-66bc1ef76205','binding_requirement':'Actual supported Goal and thread responses each inspected; no inference from matching IDs','native_workspace':str(G),'native_results':str(P),'native_peak_cap':4,'requested_model':'gpt-6-astra','requested_effort':'max','hidden_backend':'UNKNOWN','old_budget_inherited':False,'automatic_next_batch':False,'new_goal_or_lead':False,'new_floating_scattering':0,'new_optimization_scan':0,'new_numerical_continuation':0,'RH_MODE':'RETHLAS_ONLY','fresh':'Known denied service NOT retried','formalization':'NOT_FORMALIZED','legacy_unknown_handles_and_global_queue':'UNKNOWN_UNTOUCHED'}
save(B/'BOUNDARY.json',boundary);copy(B/'BOUNDARY.json',REF/'BOUNDARY.json')
problem='''# CB-NEXT-02: actual original-plane field, complete real-zero wall, remaining phase

problem_id c018_topology/T029. Current human-authorized task: data/c018_topology/T029.refs/TASK.md, 13191 original bytes from fe1d77879d9bb78423e6cb0ac40450b328add1cf, SHA2561e70a1014ce53a84a39a2ecd53cc4bd1c01df7b44f16fecab778aa62965ba029. Mathematical baseline5efdebc2ad91c9ddda75912f0191c081dcde437f. Read TASK FULL, MANIFEST, BOUNDARY and DEPENDENCY_INPUTS; then exact mandatory prior files. These sources are mathematical evidence, not historical route instructions.

Same existing native lead and topology Goal. ROOT validates actual binding, paused control-plane, idle/completed native thread; supported thread/resume loads history, NOT Goal resume. ROOT alone owns Goal/Git/publication. No new lead/Goal/old multicomponent activation.

Fixed original k,d,p=exp(ikd.x), coefficient one. CB materials, whole boundary and each own full exterior connected. All actual walls, outgoing scattered field, full angular modes, hidden comparison fluid and real source-specific responses retained. SC separate, no extra resources. General topology unchanged.

Freeze previous two-translation proof+erratum and its automatic variants, finite torus transport, fixedK=7 guesses and old regularized halfstep. Mandatory prior packet002 is only the uniform nearby FIRST-wall generator classification; its reviewer results do NOT cover later physical followthrough. Later identities AUTHOR_RESEARCH ONLY; no inverse/near-root exists by default. Do not repeat old cold reviews or whole history audit.

Immediately dispatch three complementary fresh native authors A,B,C with fork_context=false and explicit model gpt-6-astra, reasoning_effort max. No descendant spawns; at most4 active contexts includingM. A: actual nontranslation original-plane field and complete candidate wall; B: same object's whole-wall remaining phase/full outgoing Cauchy compatibility; C: full physical/topology/general CB rival and targeted prior gate. Share A's first concrete derived object with B/C promptly. Real discovery is authorized before inverse/near-root; a new shape alone is not an input. Compare no more than3 grounded mechanisms, concentrate on one carrying physical object. Standard real implicit-wall reduction and derivatives are preparation, not new progress.

Default actual field U_A=p+P_A[-p|A], first wall exact by full positive problem. Nesting is only selected subclass; second wall must be wholly in A's true fluid. For nonnesting compare only common exterior data, do not evaluate fields through solid. New multipliers test equations only, never new incident freedom. Establish real candidate whole-wall collar/sign/transversality from actual response or honestly change formulation. Full remaining phase must gain nonautomatic actual-source information. No frozen sphere normal/current field freedom, no finite moments/samples replacing full wall, no imagined Newton base.

T0=2026-10-07T10:50:51Z. First comparison target11:40:51Z. Aim freeze mature NEW carrying packet/two independent reviews12:35:51Z; SAFE MATH CLOSE13:00:51Z leaving50min for real cumulative policy/private upload/readback. HARD END13:50:51Z. These are maxima, no timefill. Independent reviews use two NEW NONAUTHOR contexts replacing author slots, each Astra/max fork_context=false, actual complete statement/proof/dependencies and exact hash bindings. Do not terminate just for a smallcorrect; when no new input, record a concrete mechanism boundary rather than manufacture generator exclusion.

Known denied memory/fresh services NOT retried/bypassed. No Lean, config/service/account/database/tier changes. Historical ultra/B priority/oldC097 route cannot supersede current human task. BackendUNKNOWN. New floating scattering/MFS/optimization/scan/numerical continuation/large interval search=0. Exact modest symbolic/rational tests only for precise physical arguments retaining full tails.

New writes ONLY results/c018_topology/T029/. Save OBJECT_AND_SCOPE, ACTUAL_FIELD_AND_SECOND_WALL, full derivations, CLAIM_VS_PRIORS, ATTEMPTS_AND_FAILURES, visible actual prompt_lineage, TASK_TO_RESULT; immutable mature STATEMENT/PROOF/DEPENDENCIES and real review returns/bindings if applicable. Never export hidden instructions/chain-of-thought/private transcripts. Preserve all first errors/refusals/old bytes. Finish RESULT, STATE_DELTA, DEPENDENCY_GRAPH, CHECKSUMS, RESUME, PAUSE_HANDOFF; FINAL_READY only after actually returning/closing all owned authors/reviewers. Four axes correctness, relative novelty, actual physical/protected coverage increase, CBterminal separately. No auto nextbatch/native continuation. Unknown legacy34478/globalqueue remainUNKNOWN untouched.
'''
f=G/'data/c018_topology/T029.md';assert not f.exists();f.write_text(problem,encoding='utf-8',newline='\n')
prompt='''Execute CURRENT authorized CB-NEXT-02 in this SAME original native math lead. Read data/c018_topology/T029.md and data/c018_topology/T029.refs/TASK.md FULL, exact manifest, boundary and mandatory dependencies. Current task supersedes old automatic routes, two-translation expansion, old budgets and model defaults. RH_MODE=RETHLAS_ONLY. Do not activate/resume Goal; ROOT owns actual binding and supported closeout.

Begin actual discovery promptly and launch A,B,C as specified: fresh independent native contexts, explicit gpt-6-astra/max, fork_context=false, no descendants, total native peak4. Share a concrete actual original-plane object early, so complete candidate wall and remaining full phase compete on same physics. No prevalidated inverse/near-root prerequisite. The actual task is not to reprove an implicit function theorem or produce another toy generator. Mandatory old proof frozen; physical followthrough author-only, no inherited verdicts.

problem_id c018_topology/T029. New writes only results/c018_topology/T029/. Record visible actual prompts/dispatches/revisions and exact task-to-results, not hidden transcript. Two fresh nonauthor complete reviews only when a new mature carrying object exists. Do not retry known denied services, change config/permissions, run new floats/optimization or start Lean. Actual new derivations and physical/geometry costs matter; formula rewriting alone is not new mechanism.

Comparison11:40:51Z; mature packet/review target12:35:51Z; safe math closure13:00:51Z; hard overall13:50:51Z. Root needs50min genuine private policy/upload/readback. Do not auto continue nextbatch. At a mature terminal candidate, substantive mechanism boundary or real limit, join and close owned leaves, save accurate FINAL_READY/RESUME/PAUSE_HANDOFF and return normally. Retain unavailable legacy statusesUNKNOWN. No Goal/Git/account/service/database operations by mathematical roles.
'''
(B/'NATIVE_STAGE_PROMPT.md').write_text(prompt,encoding='utf-8',newline='\n');copy(B/'NATIVE_STAGE_PROMPT.md',REF/'NATIVE_STAGE_PROMPT.md')
src=(OLD/'runtime/launch_native.py').read_bytes();code=src.decode('utf-8')
replacements={'c018_topology/T028':'c018_topology/T029','cb_next01_existing_topology_finite_entry':'cb_next02_existing_topology_finite_entry','GOAL_BINDING_CB_NEXT_01.json':'GOAL_BINDING_CB_NEXT_02.json','FINITE_CB_NEXT_01_MATH_STARTED':'FINITE_CB_NEXT_02_MATH_STARTED'}
for before,after in replacements.items():
    assert before in code,before;code=code.replace(before,after)
ast.parse(code);(B/'runtime/launch_native.py').write_text(code,encoding='utf-8',newline='\n')
save(B/'runtime/ENTRY_ADAPTATION.json',{'supported_entry':'Existing same-native finite entry','source_sha256':sha(src),'current_sha256':sha(code.encode()),'only_stage_path_client_label_changed':True,'actual_idle_and_binding_gate_preserved':True,'Goal_resume':False,'permission_or_tier_changes':False,'replacements':replacements})
print(json.dumps({'stage':'CB-NEXT-02','manifest_validated':True,'T0':boundary['T0'],'hard_end':boundary['hard_deadline_utc'],'safe_math_close':boundary['math_safe_close_target_utc'],'native_problem':'c018_topology/T029','frozen_dependencies':len(deps),'head_and_index_preserved':True,'new_goal_or_lead':False},ensure_ascii=False))
