from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def get(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
R=A/'runtime/review_001';ret=get(R/'RETURN.json');assert ret['turn']['status']=='completed' and ret['turn']['error']is None
close=get(R/'CLOSE.json');assert close['native_return_observed'] and close['native_exit']==0
msgs=[json.loads(l)for l in(R/'PUBLIC_MESSAGES.jsonl').read_text(encoding='utf8').splitlines()if l.strip()]
final=[m for m in msgs if m['phase']=='final_answer'];assert len(final)==1
raw=final[0]['text'];plain=raw.strip()
if plain.startswith('```'):plain=plain.split('\n',1)[1].rsplit('```',1)[0].strip()
obj=json.loads(plain);assert obj['verdict']=='correct' and not obj['verification_report']['critical_errors'] and not obj['verification_report']['gaps'],'Do not finalize as proved; preserve rejection and repair separately'
E=A/'review';E.mkdir(exist_ok=True)
(E/'PUBLIC_FINAL_RESPONSE.txt').write_text(raw,encoding='utf8',newline='\n')
save(E/'PUBLIC_RESPONSE_PARSED.json',obj)
req=get(A/'coordinator/REVIEW_REQUEST_BINDING_001.json');dispatch=get(R/'ACTUAL_DISPATCH.json')
F=A/'coordinator/review_packet_001'
assert req['proof_sha256']==sha((F/'PROOF.md').read_bytes())
assert req['statement_sha256']==sha((F/'STATEMENT.md').read_bytes())
assert req['prompt_sha256']==dispatch['prompt_sha256']
assert dispatch['params']['model']=='gpt-6-astra' and dispatch['params']['effort']=='ultra'
request_text=dispatch['params']['input'][0]['text']
assert (F/'PROOF.md').read_text(encoding='utf8')in request_text
assert (F/'STATEMENT.md').read_text(encoding='utf8')in request_text
save(E/'PUBLIC_REVIEW_BINDING.json',{'at':now(),'scope':'INDEPENDENT_NATIVE_PUBLIC_MATHEMATICAL_CORRECT_ONLY','native_full_workflow':'INCOMPLETE_REGISTRATION_BLOCKED','run_id':'W2_PUBLIC_REVIEW_001','thread_id':get(R/'THREAD_START.json')['thread_id'],'turn_id':ret['turn']['id'],'actual_turn_status':ret['turn']['status'],'statement_sha256':req['statement_sha256'],'proof_sha256':req['proof_sha256'],'object_manifest_sha256':req['object_manifest_sha256'],'submitted_prompt_sha256':req['prompt_sha256'],'actual_dispatch_record_sha256':sha((R/'ACTUAL_DISPATCH.json').read_bytes()),'public_final_utf8_sha256':sha(raw.encode()),'public_messages_record_sha256':sha((R/'PUBLIC_MESSAGES.jsonl').read_bytes()),'public_verdict':obj['verdict'],'public_response_is_not_native_verification_file':True,'native_verification_json_created':False,'known_denied_registration_replayed':False,'actual_role_configuration':get(R/'THREAD_START.json'),'backend_identity_attestation':'UNKNOWN','formalization':'NOT_RUN','author_separation':True})
save(E/'NATIVE_REGISTRATION_STATUS.json',{'at':now(),'W1':'INDEPENDENT_NATIVE_PUBLIC_CORRECT_WITH_NATIVE_REGISTRATION_BLOCKED','W2':'INDEPENDENT_NATIVE_PUBLIC_CORRECT_WITH_NATIVE_REGISTRATION_BLOCKED','reason':'Previously denied memory/validation/persistence; read-only present capability did not establish a newly authorized formal registration route. Task expressly permits separate public independent mathematical review.','denied_operations_replayed':0,'policy_modified':False,'native_output_fabricated':False,'current_public_review_did_not_attempt_registration':True,'native_workflow_completed':False,'horizon':'NOT_RUN; local launch capability tasks/runs false, maxparallel 0','lean_build':False,'axiom_audit':False})
status={'at':now(),'task_id':'RETHLAS_CB_W2_FINITE_REALIZATION_20261024','activation_id':get(A/'RUN_CONTRACT.json')['activation_id'],'mathematical_result':'W2_FINITE_STEP_PROVED_RELATIVE_TO_EXPLICIT_FROZEN_INPUTS','evidence_grade':'AUTHOR_PROOF_PLUS_INDEPENDENT_NATIVE_PUBLIC_CORRECT','native_registration':'BLOCKED','full_native_workflow':'INCOMPLETE','numerical_certificate':False,'formalization':'NOT_RUN','same_frozen_state':'AC6_NEW_JOINT_W1_FIRST_OUTPUT','same_phi_r':True,'old_state_P':'NOT_PROVED_OR_REFUTED','new_physical_state':'ONE_EXISTENTIAL_FINITE_REAL_INNER_GRAPH_ENDPOINT; no numerical geometry supplied','W3':'OPEN','CB':'UNRESOLVED','Xi_T_QN':'NO_NEW_REACH_OR_EXCLUSION','next_stage_started':False}
save(A/'coordinator/EVIDENCE_SCOPE.json',status)
(A/'coordinator/RESULT.md').write_text('''# W2：同一冻结实例上的有限真实更新

在明确列出的 W1 数学输入和历史前向／有限测试接口下，已完成完整 W2 链条：原始 X/Y+ 范数桥接、全图球统一混合响应、有限参数窗口、真实全路径资格及费用、端点双边残差界。独立原生模型的公开审查返回 correct；原生 memory/validation/persistence 登记仍受阻，完整 native 工作流未完成。没有数值认证或 Lean 证明。

## 准确新增

不重选 W1 的 n、h、源或同一实控制对 (φ,r)。外壁 B 固定。r≠0 时，固定 α=1/2，从该实例预先定义的完整前向常数选有限 N_*，令 t=αN_*^-7、τ=α²N_*^-15。同一实际图包含全部载波、总实补偿和 τφ；新的总场由新完整外域、原单位平面波和出射条件重新定义。完整 Y+ 误差不超过 τe/128，限制到原 X 后得到

    (1−49τ/32)e ≤ ||R_new||_X ≤ (1−15τ/32)e,   0<τ≤1/4.

因此取得严格正的单步下降并保留正残差。r=0 有明确有限 min 选择的普通分支。全部壁、隐藏流体、完整 FF4 及同一 k,d 均保留。

有限 N_* 是由已付常数给出的符号存在公式，不是扫描成功后的选择器，也不是已计算的数值几何。全路径的 C6、弱逆、强 conormal、真实面积／法向、reach、通道、零图册、支撑与原五项资格都有预算。路径只保证绝对变化可控，不声称残差沿途单调。作者发现并保存的 u²τ 归一化失败已改用绝对误差界。

## 终端作用与第一缺口

W1 的理想方向现在有一个保持资格的有限实际物理端点。它没有给出精确匹配、受控近根、一般 CB 唯一性或旧 Xi/T_QN 的新到达。

第一未证箭头：在这个新端点重新取得可定量使用的控制，并使跨步残差推进与全部几何费用相容。新 q、DtN、物理面积、核、传播和控制价格都必须更新；不能复制旧 K。尚无总推进量、费用可求和或 C∞ 极限证书。每个有限 N 的光滑性不解决无限极限。

唯一下一决定：若继续此路线，只研究上述“新端点重建控制价格与累计几何预算”的联合问题，先判断能否闭合，再决定迭代；本轮不自动执行 W3。

## 证据与阅读

完整冻结证明在 native/author_001/results/W2/PROOF.md；参数、费用、依赖、失败与纠正在同目录。review/PUBLIC_REVIEW_BINDING.json 将精确声明、完整证明、提交提示词与真实公开返回绑定。review/NATIVE_REGISTRATION_STATUS.json 保留登记阻塞。公开 correct 不改写为原生完整验收或形式化完成。

独立历史阅读新增两份全文原件：9c6765dbbdd8695f、edce6d1507222d53；全局唯一原字节已读数由33增至35，其余22304项仍为未读、部分或未分类。阅读完成不等于新定理接受或世界范围新颖性。
''',encoding='utf8')
(A/'coordinator/RESUME.md').write_text('''# W2 recovery point

Finite W2 unit complete at its exact dependency-conditional scope; W3 OPEN. Do not automatically dispatch another round, restore any old Goal, or resume Pharos. Frozen proof bytes and all rejected/provenance records remain unchanged.

Read RESULT.md, EVIDENCE_SCOPE.json, the exact frozen proof/parameter/cost files, and review/PUBLIC_REVIEW_BINDING.json first. Do not turn public correct into completed native registration. The complete native workflow is still BLOCKED at registration; no denied tool was replayed and no native verification.json was hand-written.

State: AC6_NEW_JOINT_W1_FIRST_OUTPUT plus its one budgeted real inner-wall path and existential endpoint. B fixed, original unit plane unchanged. A future controller must rebuild the actual endpoint q, outgoing solver, physical density, kernel/propagation constants and control prices. Copying old mean-zero r without the density ratio is invalid. No cross-step summability or C∞ limit was proved.

Historical queue: inherit the immutable W1 ledger, apply reading/REMAINING_CURSOR_DELTA.json and preserve the remaining partial cursors. Two new full receipts are reader-specific; do not attribute them to another role. Do not reread all history before using a fully read carrying dependency.
''',encoding='utf8')
(A/'coordinator/TASK_RESULT_MAP.md').write_text('''# Task-to-result map

| Obligation | Exact new object | Scope |
|---|---|---|
| Same frozen instance | STATE_ID_MAP; proof §0 | No joint initialization reselection |
| X/Y+ bridge | proof §2 | Full volume annulus and entire FF4, source C8/C9 tests |
| Mixed actual response | proof §§1,3,4 | Whole-ball M2/M3, total compensated real graph |
| Finite window | proof §6; PARAMETER_WINDOW | Pre-N forward constants and finite max, no numerical evaluation |
| Full path and costs | proof §§5,6,8 | Complete inverse, C6 conormal, geometry, topology and five predicates |
| Actual endpoint | proof §7 | Strict finite decrease, strictly positive residual; both r branches |
| Repeatability | proof §9; COSTS_AND_REPEATABILITY | W3 OPEN, no cumulative or C∞ endpoint conclusion |
| Independent review | review/PUBLIC_REVIEW_BINDING | Actual nonauthor public correct; native registration blocked |
| Original failure | failures/F001_PATH_NORMALIZATION | Incorrect u² normalization retained and repaired before review |
| Historical reading | reading/NEW_UNIQUE_FULL_READ_RECEIPTS | Two additional full sources; original ledger not reset |
''',encoding='utf8')
c=get(A/'RUN_CONTRACT.json');c.update(status='MATHEMATICS_COMPLETE_AWAITING_PRIVATE_ARCHIVE',review_jobs_completed=1,author_jobs_completed=1,history_batches_completed=2);save(A/'RUN_CONTRACT.json',c)
print(json.dumps({'public_verdict':obj['verdict'],'native_registration':'BLOCKED','proof_sha256':req['proof_sha256'],'result':'W2_FINITE_STEP_PROVED_RELATIVE_TO_EXPLICIT_FROZEN_INPUTS'}))
