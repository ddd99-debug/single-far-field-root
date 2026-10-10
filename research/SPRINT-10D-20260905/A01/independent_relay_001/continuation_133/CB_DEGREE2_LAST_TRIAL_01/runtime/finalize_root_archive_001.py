"""ROOT-only exact scope adjudication after observed completion and supported pause.

No model request, Git mutation, remote write, configuration change, or math test.
The old originals and both packets remain byte-exact.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, importlib.util, json, sys

B=Path(__file__).resolve().parents[1]
H=B/'runtime/publication'
REPO=Path('G:/RH_A01_20260908_001/publication')
R=REPO/'research/SPRINT-10D-20260905/A01/independent_relay_001'
G=R/'continuation_097/native/generation'
P=G/'results/c018_topology/T038'
REF=G/'data/c018_topology/T038.refs'
N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
BASE='9d314eaa2a617f41d75278fb2b4f30fbf5445e2f'
STAGE='continuation_133/CB_DEGREE2_LAST_TRIAL_01'
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
load=lambda f:json.loads(f.read_bytes())
def save(f,obj):
    assert not f.exists(),str(f)
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def textfile(f,s):
    assert not f.exists(),str(f)
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(s.rstrip()+'\n',encoding='utf-8',newline='\n')
def row(f,base):
    raw=f.read_bytes()
    return {'path':f.relative_to(base).as_posix(),'bytes':len(raw),'sha256':sha(raw)}

actual=load(B/'runtime/app_native_execution_001/MATH_COMPLETED_READBACK.json')
assert actual['thread']['id']==N and actual['latestTurn']['status']=='completed'
assert actual['latestTurn'].get('error') is None
pause=load(B/'runtime/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json')
assert pause['same_goal_native']==N and pause['Goal_status']=='paused' and pause['old_Goal_unchanged_paused']
ready=load(P/'FINAL_READY.json')
assert ready['same_native_goal_reference']==N and ready['safe_to_pause']
assert ready['owned_pending_requests']==0 and {r['role'] for r in ready['owned_roles']}=={'A','B','C','R1','R2'}
for r in ready['owned_roles']:
    assert sha((P/r['close_return']).read_bytes())==r['sha256']
for name,digest in ready['hashes'].items():assert sha((P/name).read_bytes())==digest,name
decision=load(P/'DECISION.json')
assert decision['math_status']=='INFEASIBLE' and decision['decision']=='SWITCH_TO_UNIQUENESS'
assert decision['review1_complete_and_supports'] and decision['review2_complete_and_supports']
assert not decision['pi2_exact_proved'] and decision['all_Z1_covered_if_exclusion']
assert decision['cb_status']=='UNRESOLVED' and decision['sc_status']=='UNRESOLVED' and not decision['auto_dispatch']

pins={
 'review_packet002/CHECKSUMS.sha256':'3acf32deeded4e531084e61ef256c47343a0078fe1cdcc9b3f7e9caa103442b1',
 'review_packet002/STATEMENT.md':'ed80084818cde5ce0ae68874a3c72cf4f8d8a60196d4a3c4d8891ab20bc26e6b',
 'review_packet002/PROOF.md':'68fa453773d7a9af0af20bfcbeee56f91ef87d78a99f8012fa4b7aa315549bdc',
 'review_packet002/OLD_FAMILY_IDENTIFICATION.json':'fa41eef7ca212abae055f0dc35e3eceeb670cf90c7bdb31c6302bd10e1eb1acd',
 'FAMILY_FREEZE.json':'500d276383560727d92a3054051081084eddebe8529a1b254d09fee9a47c4009',
 'reviewers/R1/scope_repair001/REPORT.md':'6603b989bec1e139267656fa7f7bf2e428a20f13e107e9c0e31e9e4e55288453',
 'reviewers/R2/scope_repair001/REPORT.md':'10c920406ca356b99112903ab17a1e690057eb000a0cfb1a23cf141cbe2e3a2a',
}
for name,digest in pins.items():assert sha((P/name).read_bytes())==digest,name
assert sha((B/'input/TASK_EXACT.md').read_bytes())=='8bea5cc7a6136832bd3df92e969ae74081da4610f131c86c96b685e1f7204613'
for name in ('A','B','C','R1_SCOPE','R2_SCOPE'):
    close=load(P/f'runtime/CLOSE_{name}_RETURN.json')
    response=close.get('result',close.get('return'))
    assert 'completed' in response['previous_status'],name
observed_reviewers=load(B/'runtime/FINAL_OWNED_REVIEWER_READBACK.json')['reviewers']
assert {r['role'] for r in observed_reviewers}=={'R1','R2'}
for r in observed_reviewers:
    assert r['latestTurn']['status']=='completed' and r['latestTurn'].get('error') is None
protected=load(B/'runtime/PROTECTED_NATIVE_T037_001.json')
oldroot=Path(protected['native_original_root'])
oldrows=protected['all_files_byte_bindings']
assert {r['path'] for r in oldrows}=={f.relative_to(oldroot).as_posix() for f in oldroot.rglob('*') if f.is_file()}
for r in oldrows:
    raw=(oldroot/r['path']).read_bytes()
    assert len(raw)==r['bytes'] and sha(raw)==r['sha256'],r['path']

sys.path.insert(0,str(H))
from cb_degree2_last_trial_01_contract import privacy_guard
spec=importlib.util.spec_from_file_location('old_private_guard',R/'.runtime/c064_publication_001/publish_c064.py')
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
selected=[];local=[]
for f in sorted(P.rglob('*')):
    if not f.is_file():continue
    r=row(f,P)
    if f.suffix.lower()=='.jsonl':
        assert r['path'] in {'reviewers/R1/READ_LOG.jsonl','reviewers/R1/scope_repair001/READ_LOG.jsonl'}
        raw=f.read_bytes(); records=[json.loads(line) for line in raw.decode('utf-8').splitlines() if line.strip()]
        projected=B/'runtime/read_scope_projections'/('R1_scope_repair001.json' if 'scope_repair001' in r['path'] else 'R1_initial.json')
        save(projected,{'projection_kind':'decoded mathematical read metadata; not an exact-byte copy','source':r,'records':records})
        r['reason']='Original JSONL read metadata preserved locally under existing extension privacy rule; full read scope and a source-bound decoded projection are archived.'
        local.append(r)
    else:
        raw=f.read_bytes();raw.decode('utf-8');assert len(raw)<=1000000 and b'\0' not in raw
        privacy_guard(p,f,raw);selected.append(r)

for name in ('TASK_EXACT.md','FAMILY_FREEZE.json','DECISION.json'):
    dest=B/name;assert not dest.exists();dest.write_bytes((P/name).read_bytes())

textfile(B/'RESULT.md',r'''# CB-DEGREE2-LAST-TRIAL-01: fixed-family exclusion, not a CB theorem

Mathematical result: **INFEASIBLE** for the original old fixed K_four(a). The exact first-output zero set Z1 is nonempty. At every z in Z1,

\[
\operatorname{Re}H_2(z)\le-50/a^3,\qquad |H_2(z)|\ge50/a^3,
\]

so Z2 is empty. Here H_l=k(F_l(D_z)-F_l(B_{b/k}))/(4pi) in FF4 convention, and a=pi*(ceil(A0/pi)+1) is the OLD specified radius, not the initially misbound new radius. All four old degrees, signs, the real l1 budget 4/a, outer ball b=a+pi, original unit plane, full PDE, connected ball-like materials/walls/exteriors, support, positive reach, separation and exclusive-ball differentness are retained. See topology_T038/review_packet002/STATEMENT.md and OLD_FAMILY_IDENTIFICATION.json for exact constants and quantifiers.

The new step is a strict signed degree-two separation on ALL exact low-output roots. The source-correlated combination K=H2+5H1+10H0, the exact old low-root equation, and a complete nonlinear/output tail payment yield a^3 Re H2 < -415/8 < -50. The four nonlinear bounds are 1/800, 10^-8, 15/28 and 3/8, whose sum is below 1. This is not parameter counting, a finite scattering solve, a residual upper bound, or exclusion of only one selected Brouwer root. T037's first-output existence theorem remains intact.

## Input failure and correction

The initial minimum packet omitted the old author A proof's explicit radius choice. The lead incorrectly treated that old theorem as uninstantiated and froze a different radius. This genuine input-binding error is preserved in FAMILY_FREEZE.json, packet001, its original reviews and the correction records. ROOT recovered the exact old source at the fixed baseline. Packet002 proves the same mechanism uniformly at that already specified radius with weaker, explicitly repaid constants. No old bytes were overwritten and no radius was retuned to an H2 observation. The initial two reviews alone did not certify the old family; their separate repaired-scope reports do.

## Evidence level and limits

The two new nonauthor native contexts independently read the complete proof and practical dependencies; each then independently audited the separately frozen scope repair. Both final reports returned PROVED for packet002, first gap NONE, and completed normally before being closed. ROOT read both full final reports and checked their exact bindings. This is informal independent whole-chain mathematical review, not proof-service acceptance or Lean formalization. Fresh service: NOT_SUBMITTED; Lean: NOT_FORMALIZED. Requested Astra/ultra is recorded role by role; actual backend/Fast UNKNOWN. World-wide novelty is not asserted.

No degree-two root, full same-farfield pair, controlled near-root, general CB uniqueness theorem, or SC theorem was obtained. General CB and SC remain UNRESOLVED. This result only excludes this fixed protected four-mode family.

## Decision and execution

**SWITCH_TO_UNIQUENESS.** The user's sole construction-continuation gate was not met. Future research is UNIQUENESS_ONLY, with no radius/mode/budget change or another construction trial recommended. UNIQUENESS_HANDOFF.md states the first nonautomatic obligation; it does not start that work.

The same native mathematical turn and all five owned authors/reviewers completed normally. The same topology Goal was explicitly set to paused through the supported interface and read back; the old Goal remains unchanged and paused. No Goal resume was claimed, no counters reset, and no next batch dispatched. The fixed T0 and 180-minute HARD_END are preserved. Root publication is a separate private additive sibling commit from the declared baseline; original branch/index/fork, C064, canonical and PR91 are protected. Actual remote commit/readback receipts are reported only after publication.
''')
textfile(B/'UNIQUENESS_HANDOFF.md',r'''# UNIQUENESS_ONLY — written handoff, no automatic dispatch

The final construction trial did not meet its sole success gate. T038 now excludes the original fixed K_four(a): every exact Pi1 root has Re H2 <= -50/a^3. This does not revoke the old Pi1 existence theorem, nor prove uniqueness for all CB obstacles. SC remains a separate unresolved target.

Retain the complete original-plane source and outgoing conventions, source-correlated signed estimates, exact low-root equations, whole-wall Taylor/collar and true-exterior remainder control. Their role is limited: a nonempty finite-output matching set need not contain the next-output root. No global sign, arbitrary-wall inverse or reduction to this family follows.

The sole recommended next decision is research of uniqueness for the entire lawful CB class under the same fixed k,d and coefficient-one plane wave. The first nonautomatic proof obligation is to obtain a source-specific contradiction from a hypothetical DISTINCT same-complete-farfield CB pair, using both actual full Cauchy data and every true-fluid component. Strict nesting, nonnesting/intersection, contact and inaccessible/hidden comparison fluid must all retain their quantifiers. All old walls, actual source densities, possible interior resonance and outgoing response remain. Connected-boundary/material topology cannot be silently lost by component regrouping.

The fixed-family bound does not provide that global implication. No unproved universal sign or arbitrary test-density approximation may fill it; nonzero-residual stationary-point exclusion is not a zero-residual uniqueness proof. Do not return automatically to a new radius, extra modes, changed outer wall, donor, torus, auxiliary incident field or further construction repair. Await a separately authorized uniqueness task; no next batch is started here.
''')
textfile(B/'RESUME.md',f'''# Saved end of this finite trial

Same topology Goal/native lead: {N}. Problem: c018_topology/T038. Baseline: {BASE}.
T0 2026-10-10T12:52:22Z; HARD_END 2026-10-10T15:52:22Z; neither reset.
Actual mathematical completion and supported pause are bound in runtime/app_native_execution_001/MATH_COMPLETED_READBACK.json and runtime/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json. The old Goal is unchanged. Own pending mathematics: zero. Global queues remain UNKNOWN/untouched.

Read RESULT.md, DECISION.json, topology_T038/review_packet002/STATEMENT.md, PROOF.md, OLD_FAMILY_IDENTIFICATION.json and INPUT_SCOPE_CORRECTION.md. The full included packet001 modules and old P2/P3/P4 are practical dependencies, not obsolete verdict shortcuts. Read both reviewers/*/scope_repair001/REPORT.md and BINDING.json. The initial FAMILY_FREEZE is preserved as erroneous input binding, not the current target; do not silently reuse it.

Outcome INFEASIBLE only for the original fixed family; strategy SWITCH_TO_UNIQUENESS; general CB/SC UNRESOLVED. No automatic continuation or construction retry. See UNIQUENESS_HANDOFF.md for the single future direction. No Git reset, old author ref update, C064 push, canonical promotion or PR merge is authorized by this resume note.

Archival publication and final independent remote readback are performed by ROOT after this mathematical checkpoint. Do not infer a remote commit from a local saved file; use the actual publication receipts and chat completion report.
''')
save(B/'ROOT_ADJUDICATION.json',{
 'schema':'cb-degree2-last-trial-01-root-adjudication-v1','at':now(),'reviewed_by':'root_adjudicator',
 'baseline':BASE,'canonical_write':False,'source_privacy_reviewed':True,
 'complete_evidence_and_failure_history_reviewed':True,'minimal_historical_dependencies_reviewed':True,
 'scope_and_prior_contribution_corrections_read':True,'all_current_stage_owned_roles_closed':True,
 'math_status':'INFEASIBLE','decision':'SWITCH_TO_UNIQUENESS','cb_status':'UNRESOLVED','sc_status':'UNRESOLVED',
 'evidence_level':'TWO_INDEPENDENT_NATIVE_WHOLE_CHAIN_REVIEWS_WITH_SEPARATE_SCOPE_REPAIR',
 'fresh_service':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED','worldwide_novelty':'UNKNOWN',
 'initial_input_binding_failure':True,'initial_family_freeze_rewritten':False,'old_actual_family_restored_and_independently_reviewed':True,
 'reviewed_exact_pins':pins,'old_native_files_byte_unchanged':len(oldrows),
 'source_family':'old authors/A/PROOF.md Lemma 4: n=ceil(A0/pi)+1, a=pi*n',
 'bound':'For ALL z in original Z1: Re H2 <= -50/a^3; Z1 nonempty; Z2 empty',
 'full_CB_SC_terminal_reached':False,'actual_new_matched_state_count':0,'automatic_next_batch':False,
 'actual_math_completion':actual['latestTurn'],'supported_same_goal_pause_at':pause['at'],
 'review_documents_fully_read':True,'hashes_not_used_as_substitute_for_semantic_reading':True})
textfile(B/'ERROR_AND_SCOPE_LEDGER.md',r'''# Preserved failures and scope corrections

1. The original family-identification failure was substantive. Initial packet001 used another radius; its valid supplied-family proof and original reviews cannot identify the requested old family. Packet002 restores the already fixed old instance and independently repays the weaker radius inequalities. Both versions and all initial reports remain immutable.
2. Angular L notation differed by factor two between B and C; MODULE_DICTIONARY_001 and the final proof explicitly preserve L_B=-Delta/2, L_C=-Delta. This is not a discarded term.
3. Existing permission refusals were not retried or bypassed. Fresh service and formalization were not performed. Native reviews are reported distinctly.
4. Actual temporary wrapper, path, display and unavailable-command errors remain in author/reviewer/runtime records; they are not mathematical rejections or successful executions. Source-derived exact checks only are recorded as performed.
5. Private API snapshots, complete account data, global client diagnostics and hidden transcripts are excluded. The two mathematical read-metadata JSONL originals remain local under the unchanged extension guard; source-bound decoded JSON projections and complete read scopes are archived. This projection is not advertised as an exact-byte original.
6. T037 prior mathematical records were checked byte-exact again at closure. No old verdict, canonical state or original source is changed by new summaries.
''')

mapping={'schema':'current-visible-task-and-result-map-v1','task':{'path':'input/TASK_EXACT.md','commit':'8d8bfb162212fdf6d407bfe59ca0eaaa224c92c8','sha256':sha((B/'input/TASK_EXACT.md').read_bytes())},'lead_prompt':'prompt_lineage/MAIN_DISPATCH_001.md','lead_updates':['prompt_lineage/MAIN_FOLLOWUP_002.md','prompt_lineage/MAIN_FOLLOWUP_003.md','prompt_lineage/MAIN_FOLLOWUP_004.md'],'roles':[],'hidden_instructions_or_private_transcripts_included':False}
for role in ('A','B','C'):
    mapping['roles'].append({'role':role,'request':f'topology_T038/prompt_lineage/{role}_001_ARGS.json','updates_directory':'topology_T038/prompt_lineage/','result':f'topology_T038/authors/{role}/RESULT.md','scope':'author derivation; final scope only through packet002 review'})
for role in ('R1','R2'):
    mapping['roles'].append({'role':role,'request':f'topology_T038/prompt_lineage/{role}_001_ARGS.json','repair_request':f'topology_T038/prompt_lineage/{role}_002_ARGS.json','initial_report':f'topology_T038/reviewers/{role}/INITIAL_REPORT.md','final_report':f'topology_T038/reviewers/{role}/scope_repair001/REPORT.md','final_binding':f'topology_T038/reviewers/{role}/scope_repair001/BINDING.json','scope':'independent nonauthor full-chain review; supplied packet001 and separately audited original-old-family packet002'})
save(B/'TASK_RESULT_MAP.json',mapping)

extra=[]
for f in [G/'data/c018_topology/T038.md',*sorted(REF.rglob('*'))]:
    if not f.is_file():continue
    raw=f.read_bytes();privacy_guard(p,f,raw)
    rel='input_binding/PROBLEM_ACTUAL.md' if f.name=='T038.md' else 'input_binding/refs/'+f.relative_to(REF).as_posix()
    extra.append({'source':str(f),'archive':rel,'bytes':len(raw),'sha256':sha(raw)})

roots=[f.name for f in sorted(B.iterdir()) if f.is_file()]
extras=[]
for sub in ('input','prompt_lineage'):
    extras.extend(f.relative_to(B).as_posix() for f in sorted((B/sub).rglob('*')) if f.is_file())
for f in sorted((B/'runtime').iterdir()):
    if f.is_file():extras.append(f.relative_to(B).as_posix())
for sub in ('app_native_execution_001','start_goal_read_001','same_goal_close_001','read_scope_projections'):
    extras.extend(f.relative_to(B).as_posix() for f in sorted((B/'runtime'/sub).rglob('*')) if f.is_file())
for f in sorted(H.iterdir()):
    if f.is_file() and (f.suffix=='.py' or f.name=='SNAPSHOT_RECEIPT.json'):
        extras.append(f.relative_to(B).as_posix())
for rel in roots+extras:
    raw=(B/rel).read_bytes();privacy_guard(p,B/rel,raw)
textfile(H/'ISSUE_COMMENT_TEMPLATE.md',r'''<!-- A01-CB-DEGREE2-LAST-TRIAL-01 -->
CB-DEGREE2-LAST-TRIAL-01 privately archived at `{{HEAD}}` (sole parent `9d314eaa2a617f41d75278fb2b4f30fbf5445e2f`).

**Fixed-family INFEASIBLE; SWITCH_TO_UNIQUENESS.** In the original old K_four(a), Z1 remains nonempty and every exact first-output root satisfies Re H2 <= -50/a^3. Hence Z2 is empty. Complete original-plane/exterior/tail and geometry conditions are retained. This excludes only this fixed family; CB/SC remain UNRESOLVED.

The initial omitted old-radius binding and different-family freeze are preserved, not concealed. The separately frozen packet002 proves and repays the bound at the already specified old radius. Both new nonauthor contexts completed full-chain review and separately audited this scope repair, returning PROVED with first gap NONE. This is native informal review, not verifier-service/Lean acceptance; no new matched physical state was constructed.

[Result](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/RESULT.md) · [Corrected proof](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/topology_T038/review_packet002/PROOF.md) · [Decision](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/DECISION.json) · [Uniqueness handoff](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_133/CB_DEGREE2_LAST_TRIAL_01/UNIQUENESS_HANDOFF.md).

Same native turn and owned roles completed normally; supported same topology Goal pause was read back, old Goal unchanged. No next batch. Original author branch/index/fork, C064, canonical and PR91 remain untouched/unmerged. Publication is not mathematical promotion. Remote byte readback is performed separately by ROOT after this post.
''')
save(H/'ROOT_FINAL_MANIFEST.json',{'baseline':BASE,'stage':STAGE,'native_results':str(P),'native_id':N,'native_final_stage':'CB-DEGREE2-LAST-TRIAL-01','final_ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),'selected_native_files':selected,'local_only_native_files':local,'extra_exact_copies':extra,'root_documents':roots,'extra_stage_files':sorted(set(extras))})
print(json.dumps({'at':now(),'selected_native':len(selected),'local_only_native':len(local),'extra_exact_dependencies':len(extra),'root_documents':len(roots),'root_stage_files':len(set(extras)),'old_native_bytes_verified':len(oldrows),'remote_writes':0}))
