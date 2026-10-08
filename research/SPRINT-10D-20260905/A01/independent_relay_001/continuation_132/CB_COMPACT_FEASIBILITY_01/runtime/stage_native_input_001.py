"""Stage exact authorized mathematical sources inside the original native workspace."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json
B=Path(__file__).resolve().parents[1];R=B.parents[1]
OLD=R/'continuation_131/CB_EXACT_MECHANISM_01'
G=R/'continuation_097/native/generation'
DATA=G/'data/c018_topology/T037.md';REF=G/'data/c018_topology/T037.refs'
OUT=G/'results/c018_topology/T037'
assert not DATA.exists() and not REF.exists() and not OUT.exists()
assert json.loads((B/'runtime/start_goal_read_001/START_GOAL_READBACK.json').read_bytes())['Goal_status']=='paused'
REF.mkdir(parents=True);OUT.mkdir(parents=True)
sha=lambda x:hashlib.sha256(x).hexdigest()
bindings=[]
copies=[
 (B/'input/TASK.md','USER_TASK.md'),
 (B/'input/MANIFEST.json','USER_MANIFEST.json'),
 (B/'input/VERIFIED_INPUT_BINDING.json','VERIFIED_INPUT_BINDING.json'),
 (B/'CURRENT_GOAL_OBJECTIVE.md','CURRENT_GOAL_OBJECTIVE.md'),
 (OLD/'RESULT.md','baseline/RESULT.md'),
 (OLD/'ROOT_COLD_REVIEW_SYNTHESIS.md','baseline/ROOT_COLD_REVIEW_SYNTHESIS.md'),
 (OLD/'topology_T036/review_packet002/STATEMENT.md','baseline/review_packet002/STATEMENT.md'),
 (OLD/'topology_T036/review_packet002/PROOF.md','baseline/review_packet002/PROOF.md'),
 (OLD/'topology_T036/lead/M007_REVERSE_CALIBRATION_AND_DECISION.md','baseline/M007_REVERSE_CALIBRATION_AND_DECISION.md'),
 (OLD/'topology_T036/CLAIM_VS_PRIORS.md','baseline/CLAIM_VS_PRIORS.md'),
 (OLD/'RESUME.md','baseline/RESUME.md'),
 (OLD/'PAUSE_HANDOFF.md','baseline/PAUSE_HANDOFF.md')
]
for src,name in copies:
 raw=src.read_bytes();dest=REF/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
 assert dest.read_bytes()==raw
 bindings.append({'source':str(src),'reference_path':name,'bytes':len(raw),'sha256':sha(raw),'byte_exact':True})
task=(REF/'USER_TASK.md').read_bytes()
assert len(task)==11808 and sha(task)=='683ecf136846acb862c0332fd5d271cffc6b7a2b8e709e57537086622edde04a'
intro='''# T037 — CB-COMPACT-FEASIBILITY-01, finite continuation of the SAME native lead

RH_MODE=RETHLAS_ONLY; HISTORY_AWARE, targeted complete dependencies only.
Same actual observed native thread/Goal 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611, preceding T036.
Task commit c278c986df24c757239f2679a9c84283c96a594b; math baseline 4c91b836ce3a5308da2066da9ff28c4045c95fd3.
Do not replace or rewrite the existing Goal; the outer controller authorizes one finite native turn despite control-plane paused status. No simulated Goal resume.

NEW unified T0 2026-10-08T13:27:03Z; HARD_END 2026-10-08T16:27:03Z includes private publication and supported pause.
Plan review/closeout earlier because the unchanged whole-repository policy check actually took about27minutes last stage.
Avoid new exploration after15:07:03Z; aim mature-only cold reviews by15:07:03Z and main FINAL_READY/normal completion by15:37:03Z, leaving50minutes for ROOT curation/publication/readback.
These are safety maxima, not minimum durations or burn targets. A concrete fully researched mechanism boundary can close earlier; one local correct does not automatically close this stage.

Actual requests remain gpt-6-astra / ultra for lead, authors and reviewers. Backend/Fast/global queues UNKNOWN. No model tests, shared settings, paid/reset operations, server restart or platform deployment.
Peak four active native contexts including this SAME lead. Promptly use at most THREE independent complementary native author threads with fork_context=false; no nested authors. Archive each ACTUAL prompt, request configuration/return, revisions and exact task-result map. Join and normally close completed authors before two NEW nonauthor cold contexts, only for a mature nonstandard carrying object.
Use the complete current USER_TASK.md and MANIFEST as authority; their exact bytes follow below. Generic AGENTS C097 instructions, old deadlines, old task identities or blueprint-complete-only stopping instructions do NOT override this newer finite user authorization.
Honor native workspace boundary: only this generation directory. All staged baseline sources are exact copies inside refs; prior corpus already readable in inputs/results may be searched on demand. Do not open parent/home configs, perform Goal/Git/GitHub or account/service/permission operations. ROOT owns those supported controls and the sole private writer.

Before mathematical work, read ALL twelve direct/staged baseline sources in the binding. Do not re-audit T036 or its two finished reviews. Its reverse calibration and author followthrough do not inherit cold acceptance. Carry actual C033 only if mathematically used, with its complete source/proof and applicability; available prior native T036 packet inside this workspace.
Memory/verifier service permission rejections are historical recorded boundaries: do not reissue a known rejected request to claim initialization or mathematical rejection. Use current supported authorized services only if genuinely permitted; otherwise label NOT_INITIALIZED/NOT_SUBMITTED and save append-only current-stage evidence explicitly. No bypass of approvals, no fake fresh/Lean verdict. Follow native skills for substantive derivation and genuine counterattacks rather than pipeline imitation. No automatic next batch.

Primary actual object: fixed original unit p, both full independent own-exterior sound-soft solutions and ALL spherical output modes. At most two physically reasoned candidate geometry classes, choose and concentrate after real derivation. A/B/C all address the SAME protected family and H_N, not unrelated easy results. No new shape/palette as sole realization input, no free density, changed p, unknown uniform constants, disappearing non-diagonal witness or PDE-mode truncation. Standard compactness/projection/dimension/odd-map formulas alone are not carrying new physics.
A pursues actual finite-complex feasibility and nontriviality; B same-family full response, topology/difference witnesses and increasing-order/full-tail cost; C independently attacks same-family physical separation, diagonal escape, false quantifiers and exact closest prior scope. Lead integrates and can change methods if no new source input. If using Borsuk-Ulam, explicitly derive outputs from full actual p fields, protect difference, and test whether the same compact protected family survives increasing N; do not assume it does.
Targeted predecessors required on actual use: C088/C091/C095, T033/T035, C108 with errata. Do not search all history or inherit frozen verdicts. C095 disconnected candidate is not CB.

Persist statement/hypotheses/proof/dependencies, actual source equations/geometry and every failure, scoped correctness/novelty/state/terminal contribution, RESULT/READ_SCOPE/TASK_TO_RESULT/RESUME/PAUSE_HANDOFF, STATE_DELTA/DEPENDENCY_GRAPH/CHECKSUMS, role registry and actual close receipts under results/c018_topology/T037. Preserve rejected and first versions. Source/private full transcripts/hidden reasoning never exported.
Write FINAL_READY.json only after all current owned requests returned/normal-close or explicitly pending with real IDs; state CB/SC UNRESOLVED unless a whole terminal theorem/exact lawful pair actually achieved. Return normally without dispatching another stage. ROOT will supported-pause/readback and exact privately archive. At resource boundary stop new calls and save safely; do not force-kill unknown handles.

## Complete immutable user task (original bytes, separate UTF-8 wrapper)

'''
DATA.parent.mkdir(parents=True,exist_ok=True)
DATA.write_bytes(intro.encode('utf-8')+task)
meta={'at':datetime.now(timezone.utc).isoformat(),'problem_id':'c018_topology/T037','same_native':'01a0fb2c-a632-7ac3-bb69-45d6ec7d9611','task_commit':'c278c986df24c757239f2679a9c84283c96a594b','mathematical_baseline':'4c91b836ce3a5308da2066da9ff28c4045c95fd3','problem_bytes':len(DATA.read_bytes()),'problem_sha256':sha(DATA.read_bytes()),'refs':bindings,'goal_edited':False,'new_top_level_context':False,'old_originals_overwritten':False}
(REF/'INPUT_BINDING.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
(B/'runtime/NATIVE_INPUT_BINDING.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps({'status':'T037_EXACT_NATIVE_INPUT_READY','problem':str(DATA),'references':len(bindings),'task_bytes':len(task),'problem_sha256':meta['problem_sha256'],'native_main_started':False}))
