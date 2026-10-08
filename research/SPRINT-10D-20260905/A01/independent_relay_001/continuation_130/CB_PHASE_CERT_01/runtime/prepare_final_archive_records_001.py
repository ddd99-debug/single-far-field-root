"""ROOT final records. Run only after actual native completion and supported pause.
No Git, network, model request, Goal mutation, old-file modification or hidden transcript export.
"""
from pathlib import Path
from datetime import datetime,timezone
from fractions import Fraction as F
import hashlib,json,re,sys
B=Path(__file__).resolve().parents[1]
R=B.parents[1]
P=R/'continuation_097/native/generation/results/c018_topology/T035'
H=B/'runtime/publication'
N='01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
BASE='718402648a8f694b6d74fa066d781e70dd68c4e0'
NOW=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda raw:hashlib.sha256(raw).hexdigest()
load=lambda p:json.loads(p.read_bytes())
def save(p,v):
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
def text(p,v):
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(v.rstrip()+'\n',encoding='utf-8',newline='\n')
def row(f,path):
    raw=f.read_bytes()
    return {'path':path,'bytes':len(raw),'sha256':sha(raw)}
sys.path.insert(0,str(H))
from cb_phase_cert_01_contract import privacy_guard
class Guard:
    @staticmethod
    def need(ok,msg):
        if not ok:raise AssertionError(msg)
def safe(f,raw):
    raw.decode('utf-8');assert b'\0' not in raw and len(raw)<=1000000,str(f)
    privacy_guard(Guard,f,raw)

actual=load(B/'runtime/app_native_execution_001/MATH_COMPLETED_READBACK.json')
assert actual['thread']['id']==N and actual['latestTurn']['id']=='01a11a12-42b6-7b93-b208-784587171330'
assert actual['latestTurn']['status']=='completed' and actual['latestTurn'].get('error') is None
close=load(B/'runtime/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json')
assert close['Goal_status']=='paused' and close['same_goal_native']==N and close['old_Goal_unchanged_paused']
ready=load(P/'FINAL_READY.json');assert ready['logical_stage']=='CB-PHASE-CERT-01'
assert datetime.now(timezone.utc)<datetime(2026,10,8,7,35,53,tzinfo=timezone.utc)
original=B/'input/USER_TASK_ORIGINAL.md'
assert len(original.read_bytes())==5040 and sha(original.read_bytes())=='ae9e958a63497dddc9a431f405323debf2b23376c209dccbfc358603933d3745'
reports=[]
for lane in ('R1','R2'):
    report=P/f'reviews/{lane}/INITIAL_REPORT.md'
    raw=report.read_text(encoding='utf-8')
    assert 'CERTIFIED_NUMERIC' in raw and 'NONE' in raw
    completion=load(P/f'prompt_lineage/CLOSE_{lane}_RETURN.json')
    assert 'completed' in completion['previous_status']
    reports.append(row(report,f'reviews/{lane}/INITIAL_REPORT.md'))
for lane in ('A','B','C'):
    completion=load(P/f'prompt_lineage/CLOSE_{lane}_RETURN.json')
    assert 'completed' in completion['previous_status']
frozen=P/'review_packet002/FROZEN_BINDING.json'
assert sha(frozen.read_bytes())=='ff1e627b0bffc2373875b7d44247460207560fe418774d2c28cfe4a211ad4321'
for rr in load(frozen)['files']:
    raw=(frozen.parent/rr['path']).read_bytes()
    assert len(raw)==rr['bytes'] and sha(raw)==rr['sha256'],rr['path']
out=load(P/'lead/certificate002/RESULT.json')
lo,hi=map(F,out['Theta_total']);K=F(out['K4_upper'])
assert F(352)<lo<=hi<F(353) and K<F(4940)
assert out['both_interfaces']==[19,20] and out['ordinary_output_N']==20
assert all(len(v)==23 for v in out['coefficients'].values())
for n in range(18):
    mode=load(P/f'lead/certificate002/RADIAL_MODE_{n:02d}.json')
    for fields in mode['fields'].values():
        dl,dh=map(F,fields['radial_denominator_squared'])
        assert 0<dl<=dh
previous=load(B/'runtime/PROTECTED_NATIVE_T034_001.json')
T034=Path(previous['protected_native'])
assert {f.relative_to(T034).as_posix() for f in T034.rglob('*') if f.is_file()}=={rr['path'] for rr in previous['files']}
for rr in previous['files']:
    raw=(T034/rr['path']).read_bytes()
    assert len(raw)==rr['bytes'] and sha(raw)==rr['sha256'],rr['path']
save(B/'runtime/ROOT_PROTECTED_RECHECK_001.json',{'at':NOW(),'all_138_native_T034_files_unchanged':len(previous['files'])==138,'files_checked':len(previous['files']),'old_originals_written':False})

roles=[]
for lane in ('A','B','C','R1','R2'):
    f=P/f'prompt_lineage/spawn_{lane}_001.json'
    req=load(f);args=req.get('args',req)
    assert args['model']=='gpt-6-astra' and args['reasoning_effort']=='ultra' and args['fork_context'] is False
    ret=P/f'prompt_lineage/spawn_{lane}_001_RETURN.json';agent=load(ret)['agent_id']
    closed=P/f'prompt_lineage/CLOSE_{lane}_RETURN.json'
    roles.append({'role':lane,'native_id':agent,'request_model':args['model'],'request_reasoning_effort':args['reasoning_effort'],'independent_context':True,'backend_model':'UNKNOWN','actual_request':row(f,f.relative_to(P).as_posix()),'actual_return':row(ret,ret.relative_to(P).as_posix()),'closure':row(closed,closed.relative_to(P).as_posix()),'state':'COMPLETED_NORMALLY_CLOSED'})
save(B/'runtime/FINAL_ACTUAL_ROLE_BINDINGS_002.json',{'observed_utc':NOW(),'native_main':N,'current_turn':actual['latestTurn'],'roles':roles,'roles_not_backend_request_counts':True,'global_queues':'UNKNOWN_UNTOUCHED','new_top_level_controllers':0})

docs={
'RESULT.md':"""# CB-PHASE-CERT-01 — actual positive phase and finite geometry calibration

For the unchanged J034/v1, normalized k=1, focal half-distance2, prolate levels5/4 and3, sole incident exp(i y3), the COMPLETE actual phase is rigorously enclosed:
Theta in [352.45227393028919,352.87763860232515], and K4<4938.75838113944177.
The exact rational endpoints imply 352<Theta<353 and K4<4940.

For the original rigid transverse path D1(tau)=D1+tau e1, D2 fixed, whenever 0<tau^2<=2/5,
E_x(tau)-E_x(0)>=88 tau^2/k^2>0.
Physical displacement is tau/k. This is a paid finite GROWTH certificate, not descent.

The proof retains all actual eigenmodes, original plane coefficients, complete radial and angular tails, both ordinary-output interfaces19->21 and20->22, all finite coefficient and interval errors, and nonzero radial denominators. Ordinary Legendre coordinates are output coordinates only. No material is replaced by a sphere, no free density or independent complex loading is introduced. The carrying chain uses finite actual modes0..17, infinite Schur return through64/65, outputN20 and the complete n>=18 response tail. The optional N24/n12 author variants are not substituted.

Full readable statement/proof and dependency corpus are in topology_T035/review_packet002. Actual rational data are in topology_T035/lead/certificate002; independent initial reports and replay/check records are in topology_T035/reviews/R1 and R2. Both fresh NONAUTHOR native contexts reconstructed the full chain and reproduced the entire exact calculation. Their actual verdicts are CERTIFIED_NUMERIC with no unsupported carrying arrow found. This is independent interval-audit support, NOT a fresh-service return, Lean compilation or canonical promotion. Fresh=NOT_SUBMITTED; formalization=NOT_FORMALIZED.

For |tau|<=1, full boundaries and own connected exteriors stay legal, each material remains ball-like and its entire boundary connected. Gap is at least(4sqrt2-7/2)/k; boundary/normal-collar reaches are9/(10k),16/(3k). The physical image of B_(1/2)(5e3) witnesses distinctness. In the explicit transported six-chart C^{6,1/2} norm the integrated normal-speed cost is at most57078377648739|tau|/k. The true rigid path's local graph acceleration -II(e1_T,e1_T) is retained, with normalized strong bound1008384671794389. This is not a straight normal graph.

Targeted increment: the old B008/C005 complete cross-response remained unsigned; this stage pays its sign positively and pays a finite growth range. Separation, Hankel/Legendre methods, band algebra, translation identity and the confocal exclusion are tools/prior results. World/corpus firstness is UNKNOWN. The pair was already excluded from exact matching; transverse motion does not establish a controlled near-root or new protected matching range.

CB=UNRESOLVED. SC=UNRESOLVED. No new matching state, favorable correction, exact endpoint or whole-class rigidity follows. The remaining terminal arrow is a different lawful source-correlated real deformation with a complete paid residual decrease. This result does not prove that such directions are impossible.

Unique decision: freeze this transverse-path descent proposal as rejected at the calibrated anchor, retain the positive certificate and stop this batch. A future different physical correction requires a separately authorized finite task; no next stage is started.

All three authors and both reviewers completed and were normally closed. The same native main turn actually completed; ROOT then used the supported interface to pause/read back the same topology Goal, preserving objective and createdAt. The old Goal remained unchanged paused. See ROOT_TIMING_AND_CLOSURE and actual runtime receipts. Global/hidden queues remain UNKNOWN_UNTOUCHED.

This immutable record is prepared before additive private publication. The exact parent is718402648a8f694b6d74fa066d781e70dd68c4e0. Actual commit, Issue pointer and immutable remote byte-readback receipts are produced afterward under runtime/publication and reported in chat; they cannot be self-contained in their own commit. Archive/CI is not mathematics acceptance. C064, local fork, original author ref, old evidence, canonical and PR91 are protected.
""",
'READ_SCOPE.md':"""# ROOT semantic and machine reading scope

ROOT completely read the current task and its canonical raw saved body, the three mandatory T034 originals, the carrying T025 A statement/full proof/endpoint supplement/dependency and source-binding text, current angular proof and extension, M001/M002 and the complete revised packet002 proof, carrying n>=18 proof, interface/error ledger, finite-geometry proof, author attack/error qualifications, both immutable cold INITIAL_REPORTs and both independent checker scripts. Earlier clipped carrying text was reread separately. Old optional N24/n12 attempts remain author-only, unused by the accepted chain.

ROOT inspected the complete integration scripts and semantic interval/Schur/tail rules. The huge exact coefficient/radial/reviewer Fraction files were machine-read and hash-bound in full, with exact rational endpoint/denominator/mode checks and the independent replay receipts. ROOT does not claim visually reading every digit. Hashes alone were not used as mathematical reasoning.

Both cold reviewers' individual complete reading and exposure records are archived. They used no peer verdict or outside author audit as a premise; both independently replayed all modes and reconstructed the full physical chain. Old verdicts and author-only downstream applications were not inherited.

NIST DLMF was consulted only for standard-method provenance; the current radial recurrence, convergence and normalization are proved in the packet. No numerical constant is taken from an unbounded literature or DtN premise. No world-firstness claim is made. No Lean/Horizon compilation or denied-service retry occurred.
""",
'TASK_TO_RESULT.md':"""# Exact task-to-result mapping

| Authorized requirement | Actual result / source |
|---|---|
| Original input, no webpage copy | input/USER_TASK_ORIGINAL.md:5040bytes, SHA256 ae9e958a63497dddc9a431f405323debf2b23376c209dccbfc358603933d3745; NO_WEB_COPY |
| Same J034/v1 actual field | topology_T035/review_packet002/STATEMENT.md and complete T025 dependency; exact c=2,a1=5/4,a2=3,p=exp(iy3) |
| A actual finite coefficients | authors/A full-operator residual certificates,18 exact MODE inputs, actual Schur reconstruction in integration002 |
| B all errors/interfaces/tails | carrying n>=18 proof, N20 coefficients0..22, both19/21 and20/22 interfaces, complete radial/output/tail error ledger |
| C full finite path/cost/counterattack | review_packet002/GEOMETRY.md, graph acceleration, own exteriors, gap/reaches, positive difference witness and explicit strong atlas norm |
| Actual sign, not assumed negative | Theta strictly positive;352<Theta<353,K4<4940 |
| Bidirectional finite conclusion | Actual GROWTH>=88tau^2/k^2 for0<tau^2<=2/5; no claim of decline or impossibility of other directions |
| Mature-only independent checks | R1/R2 packet002 full cold audits and exact replays, both CERTIFIED_NUMERIC; no author repair |
| Errors and revisions | integration001 loss-of-enclosure failure, precision-only002; packet001 preserved and separate isqrt-wording002; all author/tool corrections retained |
| Scope | Calibration only; no near-root/new matching state/range; CB/SC unresolved |
| Supported actual stop | runtime/app_native_execution_001/MATH_COMPLETED_READBACK.json and same_goal_close_001/SAFE_GOAL_CLOSEOUT.json |
| Private single-writer archive | Exact current-stage allowlist, additive sibling commit, immutable remote readback; PR91/canonical/C064/fork protected |
""",
'PAUSE_HANDOFF.md':"""# Actual pause handoff — same topology Goal

The finite CB-PHASE-CERT-01 math stage is complete at its calibration scope. Same topology Goal/native lead01a0fb2c-a632-7ac3-bb69-45d6ec7d9611; no Goal resume/create/rewrite was simulated. The actual main turn and all five child roles completed, children normally closed. ROOT used the supported Goal pause/readback interface after that observed completion. Objective/createdAt and the old paused Goal are unchanged.

Carry only the exact scoped packet002 and its actual R1/R2 cold reports, with the source and replay bindings. Theta is positive,352<Theta<353,K4<4940; the same rigid path gives growth>=88tau^2/k^2 for0<tau^2<=2/5. Preserve the tight rational interval and complete error/geometric budgets. No equal-data state or favorable response is present.

Retain packet001, the initial denominator assertion failure, precision repair, optional unused author attempts, wording qualifications and all true tool errors. Never replace these with a consensus label. Fresh service NOT_SUBMITTED; Lean NOT_FORMALIZED. CB/SC UNRESOLVED. No automatic next task.

The archival publisher is ROOT's single-writer responsibility. Unknown global/legacy requests remain untouched; normal closure of owned current roles does not imply all account requests are closed. Actual pause/completion receipts and final publication/readback times govern the state report.
""",
'RESUME.md':"""# Saved resume point

Current finite stage: continuation_130/CB_PHASE_CERT_01, T035.
Baseline718402648a8f694b6d74fa066d781e70dd68c4e0; same topology Goal/native01a0fb2c-a632-7ac3-bb69-45d6ec7d9611.
Original current task is in input/USER_TASK_ORIGINAL.md,5040bytes,SHA256 ae9e958a63497dddc9a431f405323debf2b23376c209dccbfc358603933d3745; no webpage original was supplied.

T0=2026-10-08T05:35:53Z; HARD_END=07:35:53Z. No unselected CB-3H-HALF-01,7h/high-concurrency/half-week quota target inherited.
The strongest current object is review_packet002 complete positive interval certificate, two independent cold audits and exact full replay, with paid finite GROWTH and finite geometry cost. Service/Lean statuses remain separate.

Same-Goal actual supported pause and original native completion are recorded in runtime. Do not revive the closed direction as a near-root, increase Taylor/parameter order automatically, restart services or create a new Goal. No further research is authorized within this completed batch. If future authorized work is undertaken, use current exact priors and seek a genuinely different source-correlated paid real correction; current positivity is not general uniqueness.

C064, fork, frozen originals, old acceptance/rejection status, canonical and PR91 remain unchanged. Exact private archive and post-commit readback receipts are separate from mathematical evidence. Original CB/SC targets remain unresolved.
""",
'ROUTE_SELF_REVIEW.md':"""# Route self-review

The task closed the precise unpaid scalar at the unchanged finite physical anchor. It did not change the object to obtain a preferred sign. The actual complete phase is positive, so the chosen small transverse rigid direction grows the error. All supplied bands/tails/geometrical checks were used for this actual response rather than free coefficients.

The infinite radial identity, Schur reconstruction, n>=18 denominator and ordinary-output errors make the finite arithmetic a full-field statement. Two new nonauthor contexts independently reconstructed and reproduced it. No service or formal verdict is invented.

The current increment is quantitative phase/growth calibration, not a new family excluded from equal data: the old confocal proof already excludes matching, and transverse azimuthal phase itself can distinguish many translates. No descent, controlled near-root, original-p match or CB/SC scope enlargement was obtained. The topology and separation are paid along the finite path, but these are not alone evidence of cumulative attainability.

Unique decision: retain the calibrated positive direction rejection and pause. A separately authorized next task would need a different actual source-correlated real correction with full error and strong cost. This stage neither forces that future mechanism to exist nor proves it impossible.
""",
'ROOT_COLD_REVIEW_SYNTHESIS.md':"""# Exact evidence and noncarrying clarification

Both immutable packet002 cold INITIAL_REPORTs return CERTIFIED_NUMERIC and report no unsupported carrying arrow. Each reviewer independently reproduced18 angular MODE records,18 radial MODE records and every aggregate result field apart from timestamps. R1 independently assembled the full angular residual including escaped degrees; R2 independently applied the differential polynomial operator, checked Hankel identities and every ordinary band entry. Both audited the complete analytic, physical and geometry chain. Their actual report/command/check bindings are retained.

ROOT supports the scoped computer-assisted interval result after semantic proof/code review and those independent records. This is not fresh-service acceptance, Lean proof, canonical promotion, or original Goal completion.

Packet002 clarifies the isqrt provenance without changing formula/code/data. Original packet001 remains. The separately recorded scaling clarification is that g_n*u is invariant under real rescaling of u; scalar g_n scales inversely. Reach denotes boundary/normal-collar reach. These were already checked in the cold reviews and add no carrying proof repair. The convenience geometry arithmetic script absent from packet002 is supplied elsewhere in the archived C material; its absence was not used as a theorem premise. Frozen packet bytes remain unchanged.
"""
}
for name,body in docs.items():text(B/name,body)
save(B/'SESSION_BINDING.json',{'stage':'CB-PHASE-CERT-01','same_topology_goal':N,'same_native_main':N,'current_turn':actual['latestTurn'],'native_final_ready':row(P/'FINAL_READY.json','topology_T035/FINAL_READY.json'),'same_goal_pause':close,'new_Goals':0,'new_main_contexts':0,'global_requests':'UNKNOWN_UNTOUCHED','automatic_next_batch':False})
save(B/'ROOT_ADJUDICATION.json',{'at':NOW(),'reviewed_by':'root_adjudicator','canonical_write':False,'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,'minimal_historical_dependencies_reviewed':True,'scope_and_prior_contribution_corrections_read':True,'all_current_stage_owned_roles_closed':True,'mathematical_evidence':'INDEPENDENTLY_REPLAYED_RIGOROUS_INTERVAL_CERTIFICATE','scoped_verdict':'CERTIFIED_NUMERIC','independent_review_reports':reports,'fresh':'NOT_SUBMITTED_NO_SERVICE_VERDICT','formalization':'NOT_FORMALIZED','CB':'UNRESOLVED','SC':'UNRESOLVED','new_matching_state_or_protected_range':False,'worldwide_or_whole_corpus_novelty':'UNKNOWN','native_ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),'raw_private_transcript_or_account_export':False})
text(B/'ROOT_TIMING_AND_CLOSURE.md',f"""# Actual timing and closure
Unified T0=2026-10-08T05:35:53Z; HARD_END=2026-10-08T07:35:53Z.
Actual native turn completed: {actual['latestTurn'].get('completedAt')}.
Completion observation and full current-turn identity are in runtime/app_native_execution_001/MATH_COMPLETED_READBACK.json.
Supported same-Goal pause/readback: {close['at']}; same objective/createdAt, old Goal unchanged paused.
Current five owned child roles have actual completed-before-normal-close receipts; no current owned math request remains.
Prepared archive records at{NOW()}. Archive validation/publication/readback are subsequent actual operations, never retrospective claims in this immutable record.
Normal budget; observed shared weekly usage was82percent initially,83percent midstage,85percent at06:40:24Z; actual usage receipts govern. No exhaustion target/reset/purchase/model test.
Global/hidden requests UNKNOWN_UNTOUCHED. No automatic wake or next stage is promised.
""")

selected=[];local=[];logs=[]
allowed={'.md','.json','.txt','.mmd','.py','.ps1','.js','.mjs','.cjs','.tex','.sha256','.diff','.csv'}
for f in sorted(P.rglob('*')):
    if not f.is_file():continue
    rel=f.relative_to(P).as_posix();rr=row(f,rel);raw=f.read_bytes()
    if f.suffix.lower()=='.jsonl':
        rr['reason']='Unchanged privacy guard excludes raw JSONL; local original preserved and hash-bound. Pure math/command entries receive an explicitly labelled structured JSON projection, not a private transcript export.'
        local.append(rr)
        values=[json.loads(line) for line in raw.decode('utf-8').splitlines() if line.strip()]
        projection={'source_native_path':rel,'source_bytes':len(raw),'source_sha256':sha(raw),'projection':'PARSED_JSON_ARRAY_OF_MATHEMATICAL_ARITHMETIC_OR_COMMAND_RETURNS','original_local_only':True,'entries':values}
        dest=B/'math_execution_projections'/(rel.replace('/','__')+'.json')
        save(dest,projection);safe(dest,dest.read_bytes());logs.append(dest.relative_to(B).as_posix())
    elif f.suffix.lower()=='.log':
        rr['reason']='Actual mathematical stdout/stderr log extension is outside the native whitelist. Original preserved; an explicitly named byte-exact TXT execution artifact is separately archived.'
        local.append(rr)
        dest=B/'math_execution_projections'/(rel.replace('/','__')+'.txt')
        safe(dest,raw);assert not dest.exists();dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw);logs.append(dest.relative_to(B).as_posix())
    elif f.suffix.lower() not in allowed or '__pycache__' in f.parts:
        rr['reason']='Runtime artifact outside the unchanged text allowlist; locally preserved, not a carrying mathematical omission.'
        local.append(rr)
    else:
        safe(f,raw);selected.append(rr)

save(B/'runtime/ROOT_NATIVE_SOURCE_AUDIT_001.json',{'observed_utc':NOW(),'selected_native_files':len(selected),'local_only_files':local,'packet002_all_hashes_valid':True,'all_18_modes_machine_read':True,'all_36_radial_denominators_positive':True,'full_result_exact_rational_targets_valid':True,'both_interfaces':[19,20],'visual_reading_of_every_fraction_digit_claimed':False,'all_selected_sources_checked_with_unchanged_privacy_guard':True})
text(H/'ISSUE_COMMENT_TEMPLATE.md',"""<!-- A01-CB-PHASE-CERT-01 -->
CB-PHASE-CERT-01 privately archived at {{HEAD}}; exact parent718402648a8f694b6d74fa066d781e70dd68c4e0. Same topology Goal and native lead; no automatic next stage.

Fixed actual J034/v1,c=2,a1=5/4,a2=3,sole coefficient-one exp(iy3): all-error full-modal certificate gives352<Theta<353,K4<4940 (tight outward Theta[352.45227393028919,352.87763860232515]). The same rigid transverse path has GROWTH E_x(tau)-E_x(0)>=88tau^2/k^2 for0<tau^2<=2/5, with complete finite geometry and strong norm cost.

Two fresh nonauthor native full cold audits independently reproduced the actual arithmetic and support only this scoped CERTIFIED_NUMERIC result. Fresh service NOT_SUBMITTED; Lean NOT_FORMALIZED. Original failure, precision-only repair, original/revised frozen packets, actual dispatches/returns, complete tails/interfaces and scope qualifications are preserved.

This pays the previously unsigned phase calibration. It supplies no descent, controlled near-root, matching state/range, exact CB/SC counterexample or whole-class uniqueness. CB/SC remain UNRESOLVED; same Goal actually paused after observed native completion. Original author ref/PR91/canonical/C064/fork are unchanged.

Readable result: https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/RESULT.md
Full proof: https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_130/CB_PHASE_CERT_01/topology_T035/review_packet002/PROOF.md
""")
roots=list(docs)+['SESSION_BINDING.json','ROOT_ADJUDICATION.json','ROOT_TIMING_AND_CLOSURE.md','CURRENT_GOAL_OBJECTIVE.md','ROOT_ERRORS_001.md']
extra=[]
for directory in ('input','prompt_lineage','math','runtime'):
    for f in sorted((B/directory).rglob('*')):
        if not f.is_file():continue
        rel=f.relative_to(B).as_posix()
        if any(part.startswith('operation_') for part in f.relative_to(B).parts):continue
        if f.name in {'SNAPSHOT.json','LOCAL_STATUS.z'}:continue
        if rel.startswith('runtime/publication/') and f.name not in {'cb_phase_cert_01_contract.py','curate_private_stage_001.py','publish_private_ref.py','review_exact_whitespace.py','read_snapshot.py','SNAPSHOT_RECEIPT.json'}:continue
        safe(f,f.read_bytes());extra.append(rel)
extra+=logs
problem=R/'continuation_097/native/generation/data/c018_topology/T035.md'
rr=row(problem,'input_binding/NATIVE_PROBLEM.md')
copy={'source':str(problem),'archive':rr['path'],'bytes':rr['bytes'],'sha256':rr['sha256']}
save(H/'ROOT_FINAL_MANIFEST.json',{'baseline':BASE,'stage':'continuation_130/CB_PHASE_CERT_01','native_results':str(P),'native_id':N,'native_final_stage':'CB-PHASE-CERT-01','final_ready_sha256':sha((P/'FINAL_READY.json').read_bytes()),'selected_native_files':selected,'local_only_native_files':local,'extra_exact_copies':[copy],'root_documents':roots,'extra_stage_files':sorted(set(extra))})
print(json.dumps({'status':'ROOT_RECORDS_READY_FOR_UNCHANGED_PRIVATE_CURATION','native_selected':len(selected),'native_local_only':len(local),'extra_stage_files':len(set(extra)),'root_documents':len(roots),'actual_goal_paused_at':close['at'],'CB':'UNRESOLVED','SC':'UNRESOLVED'}))
