"""Current visible task staging, using existing finite-entry and GET adapters.
No Goal/config/permission/service changes, no historical prompt reconstruction.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess

R=Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001')
REPO=R.parents[3]
I=Path(__file__).resolve().parent
OLD=R/'continuation_125/CB_NEXT_03'
B=R/'continuation_126/CB_NEXT_04'
G=R/'continuation_097/native/generation'
REF=G/'data/c018_topology/T031.refs'
P=G/'results/c018_topology/T031'
BASE='f24a8c3ba546d59fd463e491d702b34c654845f9'
TASK_COMMIT='2d0fa6678aaab9dfb59d36388e03b4a7d8470682'
sha=lambda x:hashlib.sha256(x).hexdigest()
save=lambda p,o:p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def frozen_copy(src,dst):
    assert not dst.exists(),str(dst)
    dst.parent.mkdir(parents=True,exist_ok=True); dst.write_bytes(src.read_bytes())
    assert dst.read_bytes()==src.read_bytes()
def base_read(rel):
    path='research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_125/CB_NEXT_03/'+rel
    out=subprocess.run(['git','-C',str(REPO),'show',BASE+':'+path],capture_output=True,timeout=60)
    assert out.returncode==0,(path,out.stderr.decode('utf-8',errors='replace'))
    assert out.stdout==(OLD/rel).read_bytes(),path
    return {'source_commit':BASE,'repository_path':path,'bytes':len(out.stdout),'sha256':sha(out.stdout),'exact_local_frozen_bytes_match':True}

task=(I/'TASK.md').read_bytes(); manifest=json.loads((I/'MANIFEST.json').read_bytes())
assert manifest['logical_stage']=='CB-NEXT-04' and manifest['mathematical_baseline']==BASE
for row in manifest['files']:
    assert row['path']=='TASK.md' and len(task)==row['bytes'] and sha(task)==row['sha256']
    assert hashlib.sha1(b'blob '+str(len(task)).encode()+b'\0'+task).hexdigest()==row['git_blob_sha1']
assert sha(task)=='418b04c4fa737cb899a11cbc7acf473a5cc6f8233dd7a4a0b7d3a782e548ff52'
assert not B.exists() and not REF.exists() and not P.exists()
B.mkdir(parents=True); (B/'runtime/publication').mkdir(parents=True)
REF.mkdir(parents=True); P.mkdir(parents=True)
for leaf in ('TASK.md','MANIFEST.json','INPUT_READ_RECEIPT.json','SOURCE_ADAPTATION.json','read_fixed_task.py'):
    frozen_copy(I/leaf,B/'web_task'/leaf)
for leaf in ('TASK.md','MANIFEST.json','INPUT_READ_RECEIPT.json'):
    frozen_copy(I/leaf,REF/leaf)
frozen_copy(Path(__file__),B/'runtime/setup_cb_next04.py')
frozen_copy(OLD/'CURRENT_GOAL_OBJECTIVE.md',B/'CURRENT_GOAL_OBJECTIVE.md')
boundary={'stage':'CB-NEXT-04','problem_id':'c018_topology/T031','T0':'2026-10-07T16:12:29+00:00','hard_deadline_utc':'2026-10-07T19:12:29+00:00','stop_new_discovery_utc':'2026-10-07T18:07:29+00:00','safe_math_close_utc':'2026-10-07T18:27:29+00:00','reserve_minutes_after_safe_math_close':45,'maximum_window_minutes':180,'not_minimum_duration':True,'model_request':'gpt-6-astra','reasoning_effort_request':'max','backend_identity':'UNKNOWN','max_native_concurrency':4,'authors':3,'fresh_nonauthors_after_author_closure':2,'RH_MODE':'RETHLAS_ONLY','history_mode':'HISTORY_AWARE','same_topology_Goal':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','native_uuid_requires_actual_binding':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','old_Goal':'01a080e3-282a-72b1-9b37-66bc1ef76205','Goal_resume_interface':'UNSUPPORTED; finite same-native entry is authorized; do not simulate activation','new_Goal_or_main':False,'no_automatic_next_batch':True,'new_float_scattering_optimization_scan_continuation':False,'known_denied_services':'NOT_RETRIED_OR_BYPASSED','archive':'single additive private archive only; C064/branch/index/fork/canonical/PR91 unchanged'}
save(B/'BOUNDARY.json',boundary); frozen_copy(B/'BOUNDARY.json',REF/'BOUNDARY.json')
rows=[]
required=['RESULT.md','RESUME.md','ROOT_NATIVE_STAGE_COMPLETION.json','topology_T030/CLAIM_VS_PRIORS.md','topology_T030/REVIEW_COVERAGE.md','topology_T030/ACTUAL_GLOBAL_CONSTRAINT.md','topology_T030/RESUME.md','topology_T030/PAUSE_HANDOFF.md','topology_T030/ROUTE_SELF_REVIEW.md']
for rel in required:
    row=base_read(rel); dst=REF/'baseline'/rel
    frozen_copy(OLD/rel,dst); row['native_alias']=str(dst.relative_to(G)).replace('\\','/'); rows.append(row)
for src in sorted((OLD/'topology_T030/candidate002').rglob('*')):
    if not src.is_file():continue
    rel=src.relative_to(OLD).as_posix(); row=base_read(rel)
    dst=REF/'baseline'/rel; frozen_copy(src,dst)
    row['native_alias']=str(dst.relative_to(G)).replace('\\','/'); rows.append(row)
di={'mathematical_baseline':BASE,'scope':'Exact requested T030 baseline and complete frozen candidate002; old verdicts are not premises. Required theorem/dependency reads must be actual and scope-accurate.','files':rows,'no_full_history_replay':True}
save(B/'DEPENDENCY_INPUTS.json',di); frozen_copy(B/'DEPENDENCY_INPUTS.json',REF/'DEPENDENCY_INPUTS.json')

prompt='''Execute CB-NEXT-04 as one finite stage in the SAME original topology native main 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. This current explicit human task supersedes archived C097 routes/stops/ultra fields. Requested model gpt-6-astra, reasoning effort max, no fallback; actual provider/backend UNKNOWN. No new Goal or lead, no Goal/Git/GitHub/config/DB/account/service/permission actions by mathematical roles.

FIRST fully read data/c018_topology/T031.md and data/c018_topology/T031.refs/{TASK.md,MANIFEST.json,BOUNDARY.json,DEPENDENCY_INPUTS.json}. Read the exact required baseline aliases in the declared order: prior RESULT, candidate002 exact statement/full proof, CLAIM_VS_PRIORS, REVIEW_COVERAGE, ACTUAL_GLOBAL_CONSTRAINT and actual RESUME/closeout. Reuse complete C033/C084/C088/C097 only when carrying, with full actual originals; do not inherit a verdict as a premise. No repeat whole T030 cold review. Repair truncated necessary reads. No physical reasoning before authoritative current task/context reads.

This is NEW mechanism discovery on fixed k,d and coefficient-one p=exp(ik d.x). For CB both materials, ENTIRE boundaries and own exteriors are connected; all allowed topology, contacts, nesting/non-nesting and hidden common fluid remain. Stop support/norm/scalar-cutoff, torus/source-only/mirror-cost automatic expansion. T030's four clauses are scoped necessary restrictions, not existence/near-root evidence. Constants-source reweighting and multiply-plus-Green repair are OLD calibration, not a new route.

The shared complete physical object is UNKNOWN lawful whole geometries and layer densities that must jointly satisfy H_j=p in the ENTIRE mathematical own material and H1=H2 on the WHOLE exterior of an enclosing sphere, with L Phi=-delta. Densities are mathematical unknowns, not free physical loads. Their actual q_j identity is only obtained after full internal value/normal/jump closure. Interior resonance kernels, full hidden Cauchy data, every original/new wall and all angular/outgoing modes stay. Total-field outer condition is (partial_r-Lambda_out)U=(partial_r-Lambda_out)p. Never evaluate another physical field inside material. The layer formula/full forward wellposedness is preparation only.

PROMPTLY dispatch three genuinely new complementary native authors A/B/C with model=gpt-6-astra, reasoning_effort=max, fork_context=false, no descendants; include exact current task/refs/BOUNDARY in every prompt and archive actual args and returns before/after requests. Peak native4 incl M; no concurrent reuse of main UUID. All write only new results/c018_topology/T031/assigned author directories; old/current peer evidence immutable. A jointly varies full geometry and same-p actual sources for nonmultiplicative complete realization; B independently uses the same full internal-p/exterior-equality system for static incompatibility; C attacks actual-source identification, full topology/hidden/resonance/outer-data and targeted C107 predecessors, and does discovery too. Do not give C author work to a final reviewer. Establish and save the SAME precise contested physical arrow early, then compare real derivations and converge, rather than maintaining three unrelated models.

Explore without requiring an inverse/near-root in advance, and do not assume either. No arbitrary new geometry merely for bookkeeping. No finite matrices/moments, source count, symmetry loss or old exclusions-not-triggered as realization. Standard identities must be marked REUSE/IDENTITY and followed by a new actual problem. Any analytic correction pays complete high/low modes, actual real wall controls/source/field norms, nonlinear remainders, reach/separation/fluid access/topology/differentness, strong high-order regularity and cumulative analytic width. No floating scattering, MFS, collocation optimization, scans, numerical continuation, large interval sweeps or new formalization. A truly useful tiny exact symbolic diagnostic needs a declared mathematical question and actual trace; do not manufacture computations.

Known verifier/memory/search service permission denials are NOT retried, bypassed or changed. Native AGENTS generic persistence/search requirements do not authorize retries. Preserve permission evidence and use truthful append-only mathematical files, not fake MCP initialization/verification. Public primary literature retrieval may use the existing legal web channel with generic nonprivate questions; public bodies LOCAL_ONLY. No private proof/candidate sent as a public query. Do not read outside this generation workspace. The outer executor alone owns Goal/control/archive.

Unified T0=2026-10-07T16:12:29Z; hard end19:12:29Z incl review/archive. First route comparison aim17:07:29Z, stop new discovery18:07:29Z, normal math safe-close18:27:29Z leaves45min archive. These are maxima, not minimum time. One intermediate correct is a checkpoint, not automatic end. At a genuinely researched mechanism boundary or resource deadline preserve actual attempts and stop; no substitute easy lemma. Queue/reassign useful work within same roles and preserve actual queued/completed status.

For a mature genuinely carrying new result, freeze complete exact statement/proof/all useful dependencies and binding; normally complete and close AUTHORS before dispatching TWO genuinely new NONAUTHOR cold contexts (Astra/max, forkfalse), each reconstructing the WHOLE chain independently without author/peer/verifier/root opinions before initial binding. Retain initial report/read/exposure/hash and actual completion/normal-close returns. No mature result: no fabricated small-theorem review gate. Denied fresh service remains NOT_SUBMITTED; native cold review is not a service acceptance. No Lean claim.

Persist all visible prompts, actual dispatches, revisions, precise statements/proofs/failed attempts, source/argument-to-result table, request model settings and every actual tool error vs math rejection separately. No hidden system/developer instructions, private reasoning/transcripts or credentials. Write T031 RESULT, STATE_DELTA, DEPENDENCY_GRAPH, CHECKSUMS, actual RESUME/PAUSE_HANDOFF/ROUTE_SELF_REVIEW, ROLE_REGISTRY and evidence. Four axes: correctness, targeted novelty, actual physical state/range, CB terminal contribution. Address: what went beyond T030/standard layers, which SAME real q/geometry joint condition closed, any new legal state/range/original-p endpoint; none means none. Exactly one first remaining arrow and one evidence-based recommended decision. Later applications/edits inherit no acceptance.

At safe end observe all owned roles' actual complete/pending status, normally close completed roles, preserve unknown handles and do not force kill any unrelated process. Write FINAL_READY only when the SAME main can return normally and outer root can perform supported Goal pause/get. No automatic next batch or disconnected-session monitor promise. Start actual mathematical discovery after the required reads, not another launch tutorial.\n'''
input_text='# CB-NEXT-04 / c018_topology/T031\n\nAuthoritative human task: data/c018_topology/T031.refs/TASK.md. Exact byte receipt and manifest staged. Same native main and old history retained; no second lead/Goal.\n\n'+prompt+'\nThe exact entire user task is the TASK.md original, not a summary of the above operational prompt.\n'
(G/'data/c018_topology/T031.md').write_text(input_text,encoding='utf-8')
(B/'NATIVE_STAGE_PROMPT.md').write_text(prompt,encoding='utf-8')
(REF/'NATIVE_STAGE_PROMPT.md').write_bytes((B/'NATIVE_STAGE_PROMPT.md').read_bytes())

src=OLD/'runtime/launch_native.py'; raw=src.read_bytes(); s=raw.decode('utf-8-sig')
for a,c in [("P=G/'results/c018_topology/T030'","P=G/'results/c018_topology/T031'"),('CB_NEXT_03','CB_NEXT_04'),('cb_next03_existing_topology_finite_entry','cb_next04_existing_topology_finite_entry')]:
    assert a in s,a; s=s.replace(a,c)
(B/'runtime/launch_native.py').write_text(s,encoding='utf-8')
snap=(OLD/'runtime/publication/read_snapshot.py').read_text(encoding='utf-8-sig')
for a,c in [('continuation_125/CB_NEXT_03','continuation_126/CB_NEXT_04'),('CB-NEXT-03','CB-NEXT-04'),("base='1e7a67d9cca2abd19621d2a1ce2d02bed1f4ee36'","base='f24a8c3ba546d59fd463e491d702b34c654845f9'"),('refs/heads/archive/a01-cb-next-02-20261007','refs/heads/archive/a01-cb-next-03-20261007'),("archive='archive/a01-cb-next-03-20261007'","archive='archive/a01-cb-next-04-20261008'")]:
    assert a in snap,a; snap=snap.replace(a,c)
(B/'runtime/publication/read_snapshot.py').write_text(snap,encoding='utf-8')
versions=(OLD/'runtime/read_versions.py').read_text(encoding='utf-8-sig').replace('continuation_125/CB_NEXT_03','continuation_126/CB_NEXT_04')
(B/'runtime/read_versions.py').write_text(versions,encoding='utf-8')
save(B/'runtime/ADAPTER_PROVENANCE.json',{'prepared_utc':datetime.now(timezone.utc).isoformat(),'prior_launcher':str(src),'prior_sha256':sha(raw),'changes':['T031 problem/result identity','CB_NEXT_04 receipt names','client display name only'],'authentication_permissions_timeouts_fallback_and_Goal_behavior_changes':0,'snapshot_changes':'current stage/base/archive-ref identifiers only','no_shared_configuration_or_platform_change':True})
save(B/'web_task/MANIFEST_VERIFIED.json',{'task_commit':TASK_COMMIT,'math_baseline':BASE,'task_bytes':len(task),'task_sha256':sha(task),'manifest_checks_all_match':True,'source_blob_verified':True,'fixed_baseline_objects_and_copied_bytes_verified':len(rows),'checkout_reset_merge_index_changes':False})
print(json.dumps({'stage':str(B),'problem':'c018_topology/T031','task_manifest_verified':True,'baseline_exact_files':len(rows),'same_native_lead':True,'new_Goal_or_math_request':False,'hard_deadline_utc':boundary['hard_deadline_utc']},indent=2))
