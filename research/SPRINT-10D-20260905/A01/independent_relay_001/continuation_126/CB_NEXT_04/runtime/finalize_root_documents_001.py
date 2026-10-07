"""Root's exact final scope after full mathematical reading and actual pause.
No historical verdict is copied; no remote write or mathematical approval.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json
B = Path(__file__).resolve().parents[1]
H = B/'runtime/publication'
P = Path('G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_097/native/generation/results/c018_topology/T031')
E = B/'runtime/native_execution_001'
BASE = 'f24a8c3ba546d59fd463e491d702b34c654845f9'
N = '01a0fb2c-a632-7ac3-bb69-45d6ec7d9611'
load = lambda f: json.loads(f.read_bytes())
sha = lambda b: hashlib.sha256(b).hexdigest()
now = lambda: datetime.now(timezone.utc).isoformat()
def write(name, text):
    f = B/name
    assert not f.exists(), str(f)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding='utf-8', newline='\n')
def save(name, obj):
    write(name, json.dumps(obj, ensure_ascii=False, indent=2)+'\n')

end = load(B/'runtime/app_native_continuation_001/MATH_COMPLETED_READBACK.json')
pause = load(B/'runtime/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json')
ready = load(P/'FINAL_READY.json')
roles = load(P/'ROLE_REGISTRY.json')
assert end['thread']['id'] == N and end['latestTurn']['status'] == 'completed' and end['latestTurn']['error'] is None
assert pause['same_goal_native'] == N and pause['Goal_status'] == 'paused' and pause['old_Goal_unchanged_paused']
assert ready['safe_to_pause'] is True and ready['evidence_grade'] == 'AUTHOR_RESEARCH'
assert ready['authors']['normally_closed'] == 3 and ready['reviewers']['spawned'] == 0
assert sha((P/'CHECKSUMS.sha256').read_bytes()) == ready['checksum_manifest_sha256']
for a in roles['authors']:
    r = load(P/a['close_receipt'])
    assert 'completed' in r['result']['previous_status']
    assert a['current_owned_status'] == 'NORMALLY_CLOSED_AFTER_COMPLETION'
for line in (P/'CHECKSUMS.sha256').read_text(encoding='utf-8').splitlines():
    digest, rel = line.split('  ',1)
    f = (P/rel).resolve()
    assert f.is_relative_to(P.resolve()) and f.is_file() and sha(f.read_bytes()) == digest

completion = {
    'observed_utc':now(),'native_thread_id':N,
    'latest_mathematical_turn_id':end['latestTurn']['id'],
    'latest_mathematical_turn_status':'completed','latest_mathematical_turn_error':None,
    'all_current_stage_owned_roles_closed':True,'actual_completed_then_closed_authors':3,
    'new_non_author_reviewers':0,'fresh':'NOT_SUBMITTED','Lean':'NOT_FORMALIZED',
    'supported_same_topology_Goal_status':'paused','supported_pause_readback_utc':pause['at'],
    'old_Goal_unchanged_paused':True,'CB':'UNRESOLVED','SC':'UNRESOLVED',
    'original_interrupted_turn':'01a11728-e81f-79a1-9d93-366eba15c8b3',
    'original_driver_exit':'WRAPPER_EXIT_1_NATIVE_CLIENT_EXIT_0; math turns actually interrupted',
    'recovery':'Supported same-thread application continuation; same-id authors resumed, then completed and closed',
    'original_T0':'2026-10-07T16:12:29Z','hard_deadline_unchanged':'2026-10-07T19:12:29Z',
    'Goal_resume_performed':False,'new_Goal_or_main':False,'historical_counters_reset':False,
    'backend_identity':'UNKNOWN','global_queues_and_legacy34478':'UNKNOWN_UNTOUCHED',
    'mathematical_acceptance':False,'automatic_next_batch':False}
save('ROOT_NATIVE_STAGE_COMPLETION.json', completion)
write('README.md', '# CB-NEXT-04 — private finite research checkpoint\n\nRead RESULT.md first, then topology_T031/lead/M003-M006 and authors/A/006_FULL_RESONANCE_SELECTION_BOUNDARY.md. All new mathematics is AUTHOR_RESEARCH; CB and SC remain UNRESOLVED. This archive preserves a tested mechanism and its explicit failure boundary, not a uniqueness proof or a counterexample.\n\nTask original bytes and manifest are in web_task/. Visible dispatch and revisions are in PROMPT_LINEAGE/ and topology_T031/prompt_lineage/. Actual interruption/recovery and supported same-Goal pause are in execution_evidence/. No private transcript, credential, hidden instruction, old acceptance promotion or canonical edit is an archive item.\n')
write('RESULT.md', '''# CB-NEXT-04 root result

CB/SC remain UNRESOLVED. No new lawful matched pair, controlled near-root, protected physical range, complete second zero wall or original-plane endpoint was obtained.

Actual discovery tested a joint nonmultiplicative free-boundary action with the fixed coefficient-one p, complete outgoing DtN and entire real walls. The unforced template omitted the actual inner-source work and was rejected in that form. Adding the SAME p-driven inner-obstacle response repairs this omission. In the strict separated nested construction subclass, FULL complex stationarity would identify the physical pair using one nonzero actual inner-normal patch and the whole shell PDE. This is an equivalent criterion, not existence and not an all-CB reduction.

The substantive selection tests are in M004-M006, A005-A006, B006-B008 and C005-C006. The field-critical value is only (f1(-d)-f2(-d))/2, and is flat over the ENTIRE resonant shell fiber. At a hypothetical physical pair v -> c v preserves its zero value but changes both complete source residuals unless c=+1 or -1. Genuine full-space field variations have opposite second signs, so direct minimization of a real projection is unavailable; indefinite saddle methods are not excluded. The proposed spectral-multiplier repair still needs full boundary-product agreement with ONE complex field and the actual source squares. No factorization, critical geometry or useful inverse/cost estimate was obtained. The thin diagonal sequence is explicitly OLD calibration, not a near-root.

Four axes: correctness evidence = scoped author proofs and lead reconstruction, with no independent acceptance; targeted novelty = old/standard interfaces plus mechanism diagnostics, worldwide/corpus-firstness UNKNOWN; physical state/range increment = NONE; CB/SC terminal contribution = NONE. The old T030 four clauses and exact acceptance scope are preserved without extension. The stronger old M8 phase proof was fully read by M and ROOT and used only to reclassify the duplicated phase screen as REUSE; it is not a carrying dependency of the current action.

FIRST UNPAID ARROW: attain a NONZERO complete shell field and a lawful positively separated off-diagonal geometry satisfying the full actual original-p squared-normal/Cauchy equations. None of the action values, resonance coefficients or conservation identities establishes or disproves this.

ONE DECISION: freeze automatic expansion of the tested scalar-action/resonance-selection route at this researched boundary. This does not impose a prevalidated inverse/near-root prerequisite on future discovery. No next batch is started.

Evidence grade CHECKPOINT / AUTHOR_RESEARCH. New cold reviews NOT_DISPATCHED because no mature new carrying physical object emerged; fresh NOT_SUBMITTED, known denials NOT_RETRIED; Lean NOT_FORMALIZED. No claim of a mathematical verifier PASS, world-first result or solved Goal.

ROOT's unsupported child read caused the first outer client to exit and the mathematical turns to be interrupted. Exact originals/error are retained. Supported same-thread application continuation restored the SAME M/A/B/C contexts; no Goal, history, T0 or model reset occurred. All three authors subsequently completed and were normally closed; the latest main turn completed. Supported same-Goal pause/get readback is actual, not a simulated resume. Hidden/global queues and legacy34478 remain UNKNOWN. No normal service restart, install, account purchase, permission/database change, C064 push, fork reset, canonical edit or PR91 merge.
''')
write('RESUME.md', '# Actual safe resume boundary\n\nDo not automatically start CB-NEXT-05. The same topology Goal is actually paused; old Goal unchanged paused; latest same-main turn completed and all three owned authors completed/closed. See ROOT_NATIVE_STAGE_COMPLETION.json and execution_evidence/same_goal_close_001/SAFE_GOAL_CLOSEOUT.json.\n\nFirst read RESULT.md, topology_T031/RESUME.md, M003-M006, A006 and the exact failures. All remain author research. Freeze scalar-action/resonance-selection automatic expansion; no new matched state/range or CB/SC resolution. Keep original interrupted driver/turn and same-id recovery records. No model precheck, whole-history restart, old verdict inheritance or permission-denial retry. Original mathematical baseline f24a8c3ba546d59fd463e491d702b34c654845f9. No later task or main has been dispatched.\n')
write('STATEMENT_SCOPE.md', '# Exact current claim scope\n\nThe current conditional action is tested ONLY on smooth lawful strict separated nested CB materials, with a connected complete shell, original fixed k,d, coefficient-one p and all outgoing angular modes. It is not a reduction of arbitrary contact/nonnested/hidden-fluid CB. Field and BOTH complex shape stationarity are required; a scalar value, one real component, arbitrary shell coefficients or free density does not suffice.\n\nAuthor countertests reject the unforced artificial action, its tested single-phase geometric-work rescue, scalar-value/amplitude selection and direct extremization. They do not reject the corrected full stationary system, indefinite saddles, all nonlinear corrections or general CB/SC. No new carrying physical theorem or accepted statement is asserted.\n')
write('PROOF_MAP.md', '# Displayed proofs and limitations\n\n- A004: missing inner work and rejection of the unforced artificial template.\n- M003 / A005 / B006 / C005: actual-source correction and conditional full Cauchy identification; no existence.\n- M004 / B007-B008 / C006: exact backward scalar, complete resonance fiber, true-source symmetry and selection countertests.\n- A006 / M006: full-kernel constrained-selection attempt, retaining boundary-product kernel and ONE-field factorization; first missing condition is explicit.\n- M005 / C closeout: actual forward thin-shell calibration, labeled OLD; no protected non-diagonal step.\n\nEvery referenced original is copied byte-exact to topology_T031/. No reviewer verdict replaces a proof. Full public-paper theorems, C033/C084/C088/C097 or old acceptance are not carrying dependencies of this action. Numerical scattering/optimization/continuation and new formalization = 0.\n')
write('ROOT_READ_SCOPE_002.md', '# Root actual read and evidence scope\n\nMandatory task bytes/manifest were verified at the fixed GitHub commit and read FULL. Required T030 statement/proof/scope/results and pause/route sources were read as recorded in ROOT_READ_SCOPE_001; copying/hashing is not semantic reading. Current M001-M006, A001-A006, B001-B008, C001-C006, final C source/cost test, final results/resume/route/prior/read qualifications and exact role-close returns were read FULL through filesystem outputs. Full source proof reads after recovery include f0ce74/95a22e/98c180, d890a1/f6283e/cdacaf/726886/ec092a, 9b3bf0/2fa0fa/ea24a0. Final scope reads include 2881c7/1c42b2/546373/0a929a/bb1094, 252ac8 and b54809/056371/1f1a9e/de0502.\n\nExact old M8 full read/hash verified (197de0/a717c7); old N16 full blueprint read (247051) only as directed navigation, not a force theorem or new dependency. Search no-hit/default-branch/file-first/fresh labels prove no novelty. Full C033/C084/C088/C097 original proofs were not re-audited by ROOT for this action and are not carried. Source-specific author exposure is limited by SOURCE_SCOPE_004. Current-thread raw application item stream is LOCAL_ONLY, never in this archive.\n\nRoot manually inspected source scope, proof applicability, current/failure/prior qualifications, normal role-close returns and actual pause. This is not two independent cold reviews or fresh service acceptance. Exact byte/JSON/code inventory validation is administrative, not mathematical proof verification.\n')
write('DEPENDENCY_GRAPH.mmd', '''flowchart TD
  W[Fixed TASK bytes and manifest] --> J[Full joint original-p object J031]
  T[T030 exact four clauses preserved] --> Scope[Scope screening only]
  L[Complete layers and forward response: reuse] --> A[Corrected source-complete action]
  J --> A
  A --> C[Conditional complete Cauchy criterion]
  A --> X[Scalar fiber and saddle countertests]
  X --> O[Critical geometry and actual-source selection UNPAID]
  C --> O
  O --> U[CB and SC UNRESOLVED]
  E[Actual interruption and same-id recovery] --> P[Normal completion and supported Goal pause]
  P --> R[Private archive: not mathematical acceptance]
''')
save('STATE_DELTA.json', {'stage':'CB-NEXT-04','baseline':BASE,'correctness':'AUTHOR_RESEARCH',
    'targeted_novelty':'REUSE_AND_SCOPED_METHOD_DIAGNOSTICS; FIRSTNESS_UNKNOWN',
    'physical_state_increment':'NONE','protected_range_increment':'NONE','original_p_endpoint':'NONE',
    'CB':'UNRESOLVED','SC':'UNRESOLVED','fresh':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED',
    'new_non_author_reviews':'NOT_DISPATCHED_NO_MATURE_CARRYING_OBJECT',
    'same_Goal_actual_status':'paused','new_Goal_or_main':False,'automatic_next_batch':False,
    'original_interruption_preserved':True,'actual_same_context_recovery':True,'canonical_write':False})
save('ROOT_ADJUDICATION.json', {'reviewed_by':'root_adjudicator','observed_utc':now(),
    'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,
    'minimal_historical_dependencies_reviewed':True,'scope_and_prior_contribution_corrections_read':True,
    'mathematical_acceptance':'NONE_NEW_AUTHOR_CHECKPOINT','fresh':'NOT_SUBMITTED',
    'non_author_cold_reviews':0,'new_physical_state_or_range':False,'CB':'UNRESOLVED','SC':'UNRESOLVED',
    'canonical_write':False,'archive_only_not_promotion':True,
    'review_scope':'Full displayed current mathematical chain and exact limitations; raw streams/config/credentials/old corpora excluded; no claim all historical proofs audited.'})
save('PRESERVATION_BASELINE.json', load(B/'runtime/PRIOR_FREEZE_END.json'))

root_documents = ['README.md','RESULT.md','RESUME.md','STATEMENT_SCOPE.md','PROOF_MAP.md','ROOT_READ_SCOPE_001.md','ROOT_READ_SCOPE_002.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd','BOUNDARY.json','ARCHIVE_BOUNDARY_LINK.json','CURRENT_GOAL_OBJECTIVE.md','GOAL_BINDING.json','GOAL_BINDING_CORRECTION.json','DEPENDENCY_INPUTS.json','NATIVE_STAGE_PROMPT.md','ROOT_NATIVE_STAGE_COMPLETION.json','ROOT_ADJUDICATION.json','PRESERVATION_BASELINE.json']
owner = [f.name for f in sorted(E.glob('*.json'))]
owner += [f.relative_to(E).as_posix() for f in sorted((E/'control').glob('*.json'))]
runtime_receipts = ['ADAPTER_PROVENANCE.json','RH_READ_ONLY_VERSION_OBSERVATION.json','OBSERVATION_001.json','ROOT_SETUP_READ_ERRORS.json','USAGE_START_SAFE.json','USAGE_MID_SAFE_001.json','PRIOR_FREEZE_START.json','PRIOR_FREEZE_END.json','DIRECTED_PHASE_PRIOR_SCREEN_001.json','ROOT_DRIVER_INTERRUPTION_001.json','ROOT_OBSERVATION_CORRECTION_001.json','publication/SNAPSHOT_RECEIPT.json','publication/PUBLICATION_ADAPTATION.json','publication/CURATOR_INVENTORY_ADAPTATION_002.json']
runtime_receipts += [f.relative_to(B/'runtime').as_posix() for sub in ('app_native_continuation_001','same_goal_close_001') for f in sorted((B/'runtime'/sub).glob('*.json'))]
for name in runtime_receipts:
    assert (B/'runtime'/name).is_file(), name
publication_sources = [f.relative_to(B).as_posix() for f in sorted((B/'web_task').glob('*')) if f.is_file()]
publication_sources += [f'runtime/{name}' for name in ('launch_native.py','setup_cb_next04.py','read_versions.py','adapt_existing_publication.py','pause_same_goal_001.py','verify_frozen_sources_001.py','finalize_root_documents_001.py')]
publication_sources += [f'runtime/publication/{name}' for name in ('cb_next_04_contract.py','publish_private_ref.py','curate_cb_next_04.py','curate_cb_next_04_002.py','adapt_curator_inventory_002.py','review_exact_whitespace.py','read_snapshot.py')]
for name in publication_sources:
    assert (B/name).is_file(), name
save('runtime/publication/ROOT_FINAL_MANIFEST.json', {'baseline':BASE,'root_documents':root_documents,
    'owner_receipts':owner,'runtime_receipts':runtime_receipts,'publication_sources':publication_sources,
    'approved_native_record_names':[],'private_raw_streams_included':False,
    'original_driver_error_preserved':True,'known_denials_retried':False})
write('runtime/publication/ISSUE_COMMENT_TEMPLATE.md', '''<!-- A01-CB-NEXT-04 -->
CB-NEXT-04 私有有限续研已结束：**CHECKPOINT / AUTHOR_RESEARCH；CB、SC 均 UNRESOLVED**。

本次实际检验同一单位平面波下的完整几何—源变分实现。原模板漏掉真实内壁源功；补入内障碍的实际原p响应后，完整复驻点条件在严格分离嵌套子类中与真实 Cauchy 匹配等价。等价性不是存在。作用量数值只取反向散射标量，在完整壳特征空间上不选择系数；真实上升/下降方向、共振缩放和有向源检查排除了标量选根/常规极小化的捷径，并未排除完整驻点或一般CB。

没有新合法等数据对、受控近根、保护区间、完整第二零壁、实逆或原p端点。正确性证据为作者完整推导与主控重建；新颖性为旧/标准接口及限定机制诊断，全球/全库首次性UNKNOWN；状态和终端增量均NONE。T030四项原限定结论、旧接受与拒绝保持原状。未成熟新承重对象，因此两位新非作者冷审 NOT_DISPATCHED，fresh NOT_SUBMITTED，Lean NOT_FORMALIZED；不以归档或CI晋升数学。

第一条未证箭头：取得非零完整壳场及正分离、合法、非重合几何，使两侧完整真实原p法向/Cauchy条件同时成立。唯一决定：冻结当前标量作用量/共振选择的自动扩写；不把缺证据写成不可能，不要求未来探索先有被验证逆或近根，不自动下一批。

ROOT客户端误用受限子线程读取造成一次真实中断，错误与原字节完整保留。经受支持入口恢复同一主控和三位原作者，未重置T0/Goal/历史；随后三作者正常完成关闭、主控正常完成，支持接口确认同一Goal paused，旧Goal未变。原作者分支/HEAD/index/分叉、C064、canonical和PR91保持，PR未合并；隐藏队列及34478 UNKNOWN。

单次追加归档：`{{HEAD}}`，父提交 f24a8c3ba546d59fd463e491d702b34c654845f9。
[结果](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_126/CB_NEXT_04/RESULT.md) · [完整推导与真实派发](https://github.com/ddd99-debug/single-far-field-root/tree/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_126/CB_NEXT_04/topology_T031) · [恢复点](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_126/CB_NEXT_04/RESUME.md)。所有新归档字节将由原私有流程从此不可变远端提交独立回读；准确结果随后在当前聊天报告。
''')
print(json.dumps({'root_documents':len(root_documents),'same_Goal_actually_paused':True,
    'native_main_completed':True,'authors_normally_closed':3,'reviews':0,'archive_remote_writes':0}))
