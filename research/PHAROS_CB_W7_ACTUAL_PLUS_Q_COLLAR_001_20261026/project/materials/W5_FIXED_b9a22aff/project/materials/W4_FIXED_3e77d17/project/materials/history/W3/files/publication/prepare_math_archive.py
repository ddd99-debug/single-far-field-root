from pathlib import Path
from datetime import datetime, timezone
import json, hashlib, shutil

A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(p): return json.loads(p.read_bytes())
def save(p,obj):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def write(p,text):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(text.rstrip()+'\n',encoding='utf8')

K=load(A/'RUN_CONTRACT.json')
assert K['author_jobs_started']==2 and K['review_jobs_started']==1
roles=['author_001','author_002','review_001']
records=[]
for role in roles:
    r=A/'runtime'/role
    closed=load(r/'CLOSE.json'); ret=load(r/'RETURN.json')
    assert closed['native_return_observed'] and closed['native_exit']==0
    assert ret['turn']['status']=='completed' and ret['turn']['error'] is None
    messages=[json.loads(x) for x in (r/'PUBLIC_MESSAGES.jsonl').read_text(encoding='utf8').splitlines() if x]
    final=[x for x in messages if x.get('phase')=='final_answer']
    assert len(final)==1
    write(A/'lineage'/f'{role}_PUBLIC_FINAL_RESPONSE.txt',final[0]['text'])
    records.append({'role':role,'thread_id':closed['thread_id'],'turn_id':closed['turn_id'],
        'completed_at':ret['at'],'native_exit':0,'usage':load(r/'TOKEN_USAGE.json')['params']['tokenUsage']['total'],
        'request_model':'gpt-6-astra','request_effort':'ultra','request_service_tier':'priority',
        'backend_response_attestation':'UNKNOWN','recursive_models_disabled':True})
    if role=='review_001':
        raw=final[0]['text'].encode('utf8')
        (A/'review/PUBLIC_FINAL_RESPONSE.txt').write_bytes(raw)
        response=json.loads(raw)
        assert response['verdict']=='correct'
        assert not response['verification_report']['critical_errors'] and not response['verification_report']['gaps']
        review_at=final[0]['at']; review_raw_sha=sha(raw)

frozen=A/'math/frozen_001'
binding=load(frozen/'FREEZE_BINDING.json')
rows=binding.get('files',binding) if isinstance(binding,dict) else binding
for r in rows:
    p=frozen/r['path'];b=p.read_bytes()
    assert sha(b)==r['sha256'] and len(b)==r['bytes'],r['path']
sub=load(A/'review/SUBMISSION_BINDING.json')
assert sha((frozen/'FREEZE_BINDING.json').read_bytes())==sub['freeze_binding_sha256']
assert sha((frozen/'SUBMITTED_STATEMENT.md').read_bytes())==sub['statement_sha256']
save(A/'review/ACCEPTANCE_SCOPE.json',{
    'recorded_at':now(),'activation_id':K['activation_id'],'review_completed_at':review_at,
    'public_verdict':'correct','public_response_sha256':review_raw_sha,
    'thread_id':records[-1]['thread_id'],'turn_id':records[-1]['turn_id'],
    'freeze_binding_sha256':sub['freeze_binding_sha256'],'statement_sha256':sub['statement_sha256'],
    'prompt_sha256':sub['prompt_sha256'],'accepted_scope':'P1–P5 and expressly conditional diagnostics, relative to the exact inherited W1/W2 and carrying interfaces',
    'not_accepted':['W3 A–D closure','finite halving at actual D0','residual convergence to zero','unconditional historical source/six-root construction','general CB theorem or counterexample','completed native registration','Lean formalization'],
    'stage_status':'CHECKPOINT / W3_PARTIAL','native_registration':'BLOCKED','horizon_lean':'NOT_RUN',
    'second_review':'NOT_DISPATCHED; no substantive repair required by this review','original_frozen_files_modified':False})
save(A/'review/NATIVE_REGISTRATION_STATUS.json',{
    'at':now(),'status':'BLOCKED','inherited_from_commit':'7c793d3864012fd50b6eaceb048862e33ebc72d8',
    'inherited_path':'research/RETHLAS_CB_W2_FINITE_REALIZATION_20261024/activations/20261024T065126Z/publication/archives/mathematics_001/files/review/NATIVE_REGISTRATION_STATUS.json',
    'evidence_index':'sources/W2_BOUND_SOURCE_INDEX.json','current_gate':'runtime/PUBLIC_REVIEW_CAPABILITY.json',
    'native_registration_attempts_this_batch':0,'known_denied_memory_validation_persistence_replayed':False,
    'shared_permissions_or_configuration_changed':False,'public_independent_review':'completed; correct only in stated scope',
    'native_verification_json_created':False,'native_full_workflow_completed':False})
save(A/'runtime/QUOTA_CLOSEOUT_OBSERVATION.json',{
    'at':now(),'weekly_used_percent':96,'weekly_remaining_percent':4,'window_minutes':10080,
    'resets_at':1793382127,'source':'mcp__codex_app__get_usage_limits actual read on 2026-10-24 shortly before this record',
    'ordinary_usage_allowed':True,'account_shared_not_task_attribution':True,
    'reset_purchase_extra_backend_used':False})
totals={key:sum(x['usage'].get(key,0) for x in records) for key in records[0]['usage']}
save(A/'runtime/RESOURCE_AND_ROLE_REPORT.json',{
    'at':now(),'T0':K['T0'],'finite_author_jobs':2,'independent_review_jobs':1,'observed_peak_including_root':2,
    'maximum_allowed_including_root':3,'native_review_peak':1,'native_review_inflight':0,
    'model_response_backend_identity':'UNKNOWN','roles':records,'public_token_usage_totals':totals,
    'token_caution':'Aggregate per-role reported usage includes repeatedly cached input; it is not new text, unique tokens, money spent, or the account weekly quota delta.',
    'weekly_usage_start_percent':91,'weekly_usage_closeout_percent':96,'account_scope':'shared; not solely attributable to W3',
    'new_scattering_numerics':0,'numerical_certificates':0,'lean_jobs':0,'goal_mutations':0,
    'publication_and_readback':'non-model tools; still pending at this mathematical snapshot preparation'})
write(A/'coordinator/RESULT.md',r'''# W3：实际端点重控与有限减半的费用缺口

本轮从冻结的 W2 实际新端点 D0 出发，保持原单位平面波、固定外体 B、原有限 n 和正 h。最终为 **CHECKPOINT / W3_PARTIAL**：不是完整减半块定理，也不是 CB 反例或唯一性证明。

## 真正新增及作用

1. 在当前真实几何上分别更新完整 outgoing45 与 incoming56 逆、法向导数、物理面积、传播走廊及控制价格。正定补偿先作用于 r/e，再整体乘 e，得到真实残差齐次载波 h=sqrt(e) hbar、g=e gbar；完整普通/振荡混合项、全部补偿及高阶余项给出同一个有限非空窗口。可以在任何指定有限阶和正费用余量下走一个真实正步，但步长没有统一有用下界。完整证明：math/frozen_001/author_001/PROOF.md §§1–6。
2. 用同一固定环境中的实际 Eulerian 费用，构造一条不改旧前缀、所有固定阶尾费用可和的下降轨道；完整映射及逆、场和法向数据收敛，极限材料保持 C∞ 合法、与 B 正分离且不同。其残差只证明收敛到 e∞≥0，没有证明 e∞=0。见同一证明 §9。
3. 将原完整源与 W2 已实现选择器联动，而非只引用“强范数有限”：得到 N* 的 −14、−9、−11、−15 次抑制及更强 Y2 观察界。完整补场、三个系数、正域间距和新核价格均保留。对候选第一块中 e≥e0/2 的前缀，还有 L2(D)≤2[B2,0+Mamb,2 d/e0]。见 author_002/PROOF.md §§1–3，式 (1)–(15a)。这支付了实际源到上游强范数的联系，尚未支付新控制的几何价格。
4. 对明确预先选定的过小累计运动预算，用完整实际前向导数证明每个路径点及极限均有 e≥3e0/4，且 Στ≤(32/15)log(4/3)。这准确排除该小费用调度的减半，说明“无限严格下降＋光滑紧性”不足以到达零残差；不排除有更大合法预算的控制。见 author_002/PROOF.md §§5–6。

## 最危险的量与第一未证箭头

危险量是实际强范数/传播/q 图册带来的新实控制价格，与当前残差及实际剩余几何余量的联立比较。不能用残差下降、旧频率很大或各常数有限代替这种比较。

唯一第一未证箭头仍是：**同一实际 D0 的数据，能否支付一个有限减半更新/块（或等价的有用累计推进），并为后续保留足够控制价格与几何预算。** 在本轮明确 quarter-target 方案中，频率选择之前就仍须证明

    e0 P6_cert ≤ η6/3,
    (M2,0/2) e0 (P1_cert)^2 ≤ 1/1024,

随后还有频率整数窗口、全路径、重图及下一块资格。这两条尚未获得正确方向的实际估计；没有证明其反向不等式，也没有证明所有控制不可能。完整状态与价格表见 author_001/STATE_PRICE_TABLE.md、author_001/PARAMETER_WINDOW.md、author_002/ACTUAL_ENTRY_TABLE.md。

W3 原 A–D 对照：A 中正步进入已支付，减半块进入未支付；B 有限块终止未支付；C 下一减半块闭合未支付；D 已对一条可和小步轨道支付，但没有与无限总推进同时闭合。因此没有新增零残差状态或受控近根。

## 证据等级

独立全新非作者原生上下文已对冻结 P1–P5 及条件诊断返回公开 verdict=correct（2026-10-24T08:54:15Z），范围相对于精确列出的 W1 初始源/六根存在性、W2 有限定理与承重接口；它未重新独立认证全部历史初始构造。完整返回及绑定在 review/。原生 memory/validation/persistence 登记仍 BLOCKED，未重试绕过、未生成伪 verification.json。没有 Lean 构建或数值证书。公开 correct 不等于 RETHLAS 完整登记完成，也不等于 W3 原目标完成。

## 唯一建议

如用户另行授权后续，只研究同一 D0 上“有用有限推进—真实剩余几何预算”的实际价格比较，首先支付上列与频率无关的两行或给真正更便宜的同对象控制。停止单独延长已知的小步光滑轨道；不重选初始 n,h，不自动更换 B。本轮不启动 W4。

历史补读增加一份完整原证明（31853 bytes），总独特全文记录由35变36；全库阅读仍未完成。读取、作者、审查与归档的实际对应分别在 reading/、lineage/、runtime/。私有发布不提升数学证据。
''')
write(A/'coordinator/RESUME.md',r'''# W3 finite-batch recovery point

Status: CHECKPOINT / W3_PARTIAL. Two author jobs and one fresh nonauthor review have returned; review verdict correct only for frozen P1–P5 and stated conditional diagnostics. Native registration remains BLOCKED. No native registration retry, Goal restart, Pharos, Horizon launch or W4 is authorized by this recovery note.

The preserved object is the exact W2 endpoint D0 with fixed B, original k,d and unit plane wave, original finite n and h>0. Do not reinitialize the source or use its old expansion as the deformed solution. Frozen proofs: math/frozen_001/author_001/PROOF.md and author_002/PROOF.md. Submitted scope: math/frozen_001/SUBMITTED_STATEMENT.md. The historical source existence remains an exact inherited dependency, not independently re-certified here.

Paid: renewed real controls and residual-homogeneous finite window; one legal smooth descending trajectory without prefix reselection; full source-dependent Y2 transfer and first-block conditional prefix bound; an actual positive residual floor for the explicitly smaller travel cap.

First unpaid arrow: actual D0 prices and remaining ambient budget imply a finite halving block/useful finite progress, with continued price control. Explicit unpaid rows: e0 P6_cert<=eta6/3 and (M2,0/2)e0(P1_cert)^2<=1/1024, then frequency/path qualifications. No empty-window or general impossibility verdict is proved. No near-root, e∞=0, W3 A–D closure or CB theorem.

Do not infer failure from an upper majorant's growth; do not use compactness or pointwise strict descent for a half-block. All-order safety can coexist with e>=3e0/4. New research requires a new user authorization. This finite batch proceeds only to private mathematics readback, separate terminal receipt/readback, and ownership-limited closeout.

Reading receipts and partial cursors are preserved; inherited 35 full unique contents plus one new original give 36. This is not a percentage of all mathematics. No complete-corpus reading claim.
''')
write(A/'lineage/TASK_RESULT_MAP.md',r'''# Exact task-to-result lineage

The attached TASK.txt is the sole W3 user research contract; USER_ACTIVATION.txt is the explicit startup authorization. Both original byte identities are in input/INPUT_BINDING.json. The task had no preexisting web copy; this archive is its first publication by this activation.

| Dispatch | Actual role | Mathematical action and output | Acceptance boundary |
|---|---|---|---|
| native/author_001/input/ACTUAL_DISPATCH_STAGED_002.md | author_001 | Renew D0, homogeneous carriers, full window, actual trajectory, strong-observation alternative; math/frozen_001/author_001/ | Author output later included in one complete public review |
| native/author_002/input/ACTUAL_DISPATCH_STAGED_002.md | author_002 | Same D0 actual source/selector entry attempt, conditional control transport, explicit small-travel floor; math/frozen_001/author_002/ | Author output later included in the same complete review |
| native/review_001/input/ACTUAL_DISPATCH_STAGED_002.md | review_001, new nonauthor context | Exact combined statement, both complete proofs and carrying dependencies; review/PUBLIC_FINAL_RESPONSE.txt | Public correct P1–P5 and expressly conditional diagnostics; native registration BLOCKED |

Exact dispatched text, request/return IDs, hashes, output metadata and public messages are retained. Coordinator JOINT_WINDOW_DIAGNOSTIC_001.md is a separately labeled root calculation, not a phantom role or a hidden dispatched prompt. There was no additional model-backed search/helper/recursive role. The two research jobs are genuinely distinct continuation attacks on the same actual object; the second substituted the realized W2 selector and entire original source, then tested compactness against the actual residual floor.

The final submitted statement was frozen before review. No revision was required after the actual correct response; author frozen files were not rewritten to carry a later verdict. Pre-review labels inside them remain their original labels. ACCEPTANCE_SCOPE.json supplies the separate scoped post-review status.

The main W3 A–D success gate was not reached. Native registration permissions remain as inherited and were not retried. No unrelated easy theorem substituted for the objective; the batch ends with explicit W3_PARTIAL and one unpaid block-entry arrow.
''')
save(A/'coordinator/DECISION.json',{
    'at':now(),'task_outcome':'W3_PARTIAL','mathematical_status':'CHECKPOINT','general_CB':'UNRESOLVED',
    'full_W3_A_D':'UNRESOLVED','actual_half_block_proved':False,'exact_matching_proved':False,'controlled_near_root_proved':False,
    'public_review':'correct_relative_scoped_P1_P5','native_registration':'BLOCKED',
    'first_unpaid_arrow':'actual D0 control prices and remaining geometry budget pay a finite half-block or useful finite advance with continued price control',
    'next_decision':'Only pursue that actual price/budget bridge if separately authorized; no W4 auto-start',
    'why_close_now':'Two distinct actual-object attacks completed; new source bounds and scoped budget obstruction independently reviewed; no certified half-block entry. Finite partial exit is expressly authorized; no consumption target.'})
K['status']='MATHEMATICAL_CHECKPOINT_PUBLIC_REVIEW_CORRECT_ARCHIVING'
K['native_registration']='BLOCKED'; K['native_review_inflight']=0
K['math_model_jobs_finished_at']=records[-1]['completed_at']
save(A/'RUN_CONTRACT.json',K)

files=[]
def add(rel,logical=None):
    assert (A/rel).is_file(),rel
    files.append({'source':rel,'logical':logical or rel})
for rel in ['input/TASK.txt','input/USER_ACTIVATION.txt','input/INPUT_BINDING.json','input/EXECUTION_CONTRACT.md','input/EVIDENCE_AND_READING.md','RUN_CONTRACT.json']:
    add(rel)
for folder in ['math/frozen_001','coordinator','lineage','review','reading']:
    for p in sorted((A/folder).rglob('*')):
        if p.is_file():add(p.relative_to(A).as_posix())
for rel in ['sources/BOUND_SOURCE_INDEX.json','sources/ADDITIONAL_CORE_INDEX.json','sources/W2_BOUND_SOURCE_INDEX.json']:
    add(rel)
for role in roles:
    add(f'native/{role}/input/ACTUAL_DISPATCH_STAGED_002.md')
    for name in ['ACTUAL_DISPATCH.json','CAPABILITY_GATE.json','CLOSE.json','OBSERVED_STATE.json','PROCESS_START.json','PUBLIC_MESSAGES.jsonl','RETURN.json','THREAD_START.json','TOKEN_USAGE.json','TOOL_COMPLETION_META.jsonl','TOOL_CONSENT.jsonl','TURN_EVENTS.jsonl','TURN_START.json']:
        rel=f'runtime/{role}/{name}'
        if (A/rel).is_file():add(rel)
for name in ['AUTHOR_LAUNCH_001.json','AUTHOR_LAUNCH_002.json','REVIEW_LAUNCH_001.json','PUBLIC_REVIEW_CAPABILITY.json','REVIEW_CAPABILITY_PLAN.json','VERSION_HEALTH_BINDING.json','START_GUARD.json','PROTECTED_GOALS_READONLY.json','PROTECTED_GOALS_INITIAL.json','QUOTA_START_OBSERVATION.json','QUOTA_MID_001.json','QUOTA_CLOSEOUT_OBSERVATION.json','RESOURCE_AND_ROLE_REPORT.json','OWN_PROCESS_CLOSEOUT.json','native_role_001.py','native_public_review.py','public_review_capability_gate.py']:
    rel='runtime/'+name
    if (A/rel).is_file():add(rel)
for rel in ['publication/archive_w3_001.py','publication/prepare_math_archive.py']:
    add(rel)
assert len({x['logical']for x in files})==len(files)
save(A/'publication/PUBLISH_SELECTION.json',{'mathematical_status':'CHECKPOINT / W3_PARTIAL; scoped independent public correct; native registration BLOCKED; CB UNRESOLVED','verdict':'CHECKPOINT','files':files})
save(A/'publication/MATHEMATICAL_SELECTION_FROZEN.json',load(A/'publication/PUBLISH_SELECTION.json'))
print(json.dumps({'files':len(files),'review_raw_sha256':review_raw_sha,'frozen_bytes_verified':len(rows),'status':K['status'],'reported_tokens':totals}))
