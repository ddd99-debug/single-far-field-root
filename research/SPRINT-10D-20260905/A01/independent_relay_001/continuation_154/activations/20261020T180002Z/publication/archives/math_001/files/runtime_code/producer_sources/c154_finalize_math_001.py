from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, shutil

A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_154/activations/20261020T180002Z")
O=A/"native/generation/results/c154";R=A/"runtime";P=O/"review_001"
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def save(p,v):
    assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8",newline="\n")
def write(p,s):
    assert not p.exists(),str(p)
    p.write_text(s,encoding="utf8",newline="\n")

accept=json.loads((P/"ACCEPTANCE.json").read_bytes())
assert accept["verdict"]=="correct","Do not finalize accepted mathematics from a rejection or tool error"
assert json.loads((R/"ROLE_REGISTRY.json").read_bytes())["native_verifications_inflight"]==0
write(O/"FINAL_RESULT.md",r"""# C154 — 限定物理排除已核验；总目标 CHECKPOINT

原对象为
\(K=\{\sum_j(x_j^4+x_j^2)<1\}\)、\(D_\rho=\rho K\)，同一原
\(k>0,d\in S^2\) 与系数一平面波 \(e^{ikd\cdot x}\)。
本轮没有解出一般 A154，也没有排空整个剩余中频碰撞集合。

## 最强真实新增

完整实际源在一条真正位于外四次壁复化上的路径满足 \(O(b^{-1})\)，
而同一个原平面波沿适当的有符号坐标路径指数增长。路径的全局最小
源间距由一个唯一代数根精确确定；全部真实密度、根、出射项和角模均保留。
这给出每个正频率、每个方向下
\[
 0<\rho<\rho_* \quad\Longrightarrow\quad F_{\rho K}\ne F_K .
\]
这里
\[
 q=\sqrt{(\sqrt3-1)/2},\quad
 2s_*^3-15s_*^2+24s_*+1=0,\quad 5<s_*<129/25,
\]
\[
 c_*=[\sqrt{s_*}(s_*-3)]^{-1/2},\quad
 \rho_*=c_*/q,\quad R_{\max}=\sqrt{(\sqrt{21}-3)/2}.
\]
\(\rho_*\) 约为 \(0.747887\)，小数仅用于说明；旧明确小比例源证书
为 \(\sqrt2/(5r_*)\approx0.359782\)，\(r_*=\sqrt{(\sqrt5-1)/2}\)。
新增的是更大范围内可实际实例化的完整源证书，并非声称这些参数
全部避开了每一个旧谱筛选，也不需要猜测 C153 的未知高频阈值。

原碰撞必然激发一个非零、无零阶和一阶球谐分量的实际壳场。
完整径向能量与保留的角能量给出严格必要条件
\[
 k^2>R_{\max}^{-2}\{\pi^2/(1-\rho)^2+6\}.
\]
因此，对所有 \(0<\rho<1\)，本轮还排除了
\[
 0<k\le k_\dagger
 :=R_{\max}^{-1}\sqrt{\pi^2/(1-\rho_*)^2+6},
\]
包含频率端点。该推论使用原碰撞的对称分量，不增加入射测量。

在这些准确范围内，实际 \(f_\rho=U_{\rho K}|_{\partial K}\ne0\)，
且对完整本征空间 \(E_{\rho,k}\)，
\[
 \int_{\partial K}\overline f_\rho\,T_\rho w=0,\qquad
 \Im\int_{\partial K}\overline f_\rho\,g_K
 =-k\|F_{\rho K}-F_K\|_2^2<0.
\]
随之得到文中的逐对正距离界。严格负号由新非碰撞证明支付，
不是单纯将未知残差命名为正数。全部重数和低阶通道均保留。

## 准确证据等级

`review_001/ACCEPTANCE.json` 绑定完整送审声明、证明、原生请求、
实际返回和接受范围。原生非作者核验返回 **correct**：
**RETHLAS_VERIFIED，非形式数学审查**。
完整实际消费正文在 `review_001/PROOF.md`，
原始返回在 `review_001/NATIVE_VERIFICATION.json`。
没有 Lean 构建或公理审计，HORIZON_LEAN_VERIFIED = false。
原生核验开始前的一次 Python 缺包失败是工具错误，不是数学拒绝；
已保留原日志，随后使用既有原生环境，无安装或升级。

`candidate_001`、`candidate_002` 和它们的冻结原件全部保留。
作者 `RESULT.md` 记录作者回合结束当时“待核验”的真实状态，
并未被事后覆写；当前验收以本文件和绑定的实际返回为准。
后续 `ACTUAL_MULTIPOLE_ATTACK.md`、`POST_CONTACT_ATTACK.md`、
`DIAGNOSTICS_AND_OTHER_ATTACKS.md` 仍为 **AUTHOR_RESEARCH**，
不继承本次 correct。它们不是无条件物理定理的前提。

## 剩余研究与唯一首个未证箭头

两条实质尝试均已保存：原密度的正、负径向权完整矩系统，以及
第一源接触后的有限轮廓变形。前者有真实无限高低块方程，但普通
高块逆界不能穿过指数加权矩算子；后者仍缺实际密度的足够继续域
和保留全部周期的有限历史。核接触未被当作实际场奇性。

对剩余 \(\rho\ge\rho_*,\,k>k_\dagger\)，本次选定路径的唯一首个
未证估计是 `ACTUAL_MULTIPOLE_ATTACK.md` 式 **W**：
\[
 \|(\mathcal F_{\ell L}-\mathcal F_{\ell H}\mathcal A_{HH}^{-1}
       \mathcal A_{HL})\varphi_L
       -\mathcal F_{\ell H}\mathcal A_{HH}^{-1}p_H\|
 \le C(1+\ell)^M r_0^\ell,\qquad r_0<\sqrt2c_* .
\]
这些量全部属于同一个实际完整响应；\(\varphi_L\) 由真实 Schur
方程决定，不是自由加载。W 是选定充分机制，不能把它的未证或
潜在失败解释为存在反例，也不能把它升级为所有可能证明的必要条件。
原始矩算子的普通范数仅给出根增长率 \(\rho R_{\max}\)；
需要实际相关抵消，而不是加强那个不相关上界。

**唯一下一建议：** 只在假定剩余实际碰撞时，联合使用完整内域
Hankel 权矩与外零壁相关条件，直接攻击 W 中的有符号组合或同一
原 \(\delta_d\) 的足够弱尾界；不再扩写原始矩范数或优化旧比例常数。
该建议没有被自动派发，本轮不启动 C155。

完整位似族全频排除、一般 \(T_{QN}\) 与一般 CB 仍未解决；
旧 Xi 已证区间未延长，没有新中部到达。
终场进程状态和远端逐路径原字节回读将在独立后继回执中给出。
""")
save(O/"FINAL_SCOPE.json",{
 "at":now(),"task_status":"CHECKPOINT",
 "accepted_scope":"candidate_002 claims 1–3, plus complete candidate_001 dependencies as actually supplied in review_001/PROOF.md",
 "evidence_level":"RETHLAS_VERIFIED_NONFORMAL","native_run_id":accept["native_run_id"],
 "A154":"UNPROVED","all_homothetic_positive_frequencies":"UNRESOLVED",
 "general_T_QN":"UNRESOLVED","general_CB":"UNRESOLVED",
 "Xi_state_delta":"NONE; no new middle arrival",
 "post_candidate_author_notes":"AUTHOR_RESEARCH_ONLY",
 "old_goal_action":"READ_ONLY","automatic_next_round":False,
 "first_unproved_selected_arrow":"Actual correlated weighted outgoing moment estimate W; r0<sqrt(2)c_star.",
 "next_decision":"Use original-plane interior weighted moments and outer zero-wall compatibility on hypothetical remaining collisions; no automatic dispatch."
})
write(O/"ROOT_DEPENDENCY_GRAPH.mmd","""flowchart TD
  F["Explicit fixed-obstacle physical foundation"] --> R["Complete quartic source path, exact threshold, O(1/b) bound"]
  R --> X["Original-plane exclusion: rho < rho_star, all k,d"]
  F --> G["Collision-forced symmetry component"]
  G --> E["Strict radial plus angular energy"]
  X --> C["All ratios for k <= k_dagger"]
  E --> C
  X --> P["Strict pairing on entire E"]
  C --> P
  F -.-> M["AUTHOR_RESEARCH: exact full moment / high-low equations"]
  M -.-> W["UNPROVED: actual correlated weighted estimate W"]
  W -.-> T["Remaining homothetic target; NOT accepted"]
""")
write(O/"RESUME.md","""# C154 recovery point — no automatic continuation

The author turn is complete. Independent native scope is in
`review_001/ACCEPTANCE.json`; the main target remains CHECKPOINT.
Read `FINAL_RESULT.md`, `FINAL_SCOPE.json`, and the exact accepted proof
before reusing any claim. The two post-candidate attacks remain AUTHOR_RESEARCH.

Do not restart this activation or reset its T0. Do not resume the old Goal,
Pharos, other projects, or any old timer. No C155 dispatch is authorized.
After the independent terminal receipt, only the recorded fixed archive and
per-path readback identify the final published state.
""")
lineage=[]
for p in sorted((R/"commands").glob("*.json")):
    data=json.loads(p.read_bytes())
    lineage.append({"path":str(p.relative_to(A)),"action":data["action"],"bytes":len(p.read_bytes()),"sha256":sha(p.read_bytes()),
                    "actual_return_file":str((R/"controller"/("STEER_"+p.stem+".json")).relative_to(A)) if data["action"]=="steer" else None})
save(O/"PROMPT_RESULT_MAP.json",{
 "at":now(),"original_task_commit":"06af0dcbfe05d9e0a6b48e58abb71d6720087401",
 "actual_author_prompt":{"path":"ACTUAL_MAIN_PROMPT.txt","sha256":sha((A/"ACTUAL_MAIN_PROMPT.txt").read_bytes())},
 "actual_author_thread":"01a15a7f-8b22-7d22-a256-4f1f5fdd4a25",
 "actual_author_turn":"01a15a7f-8c40-7db2-b3bf-0ff55dd27521",
 "dispatches":lineage,
 "result_mapping":[
  {"input":"main prompt and actual path steers 001,002","result":"candidate_001"},
  {"input":"remaining-regime steers 003,004,005","result":"ACTUAL_MULTIPOLE_ATTACK.md; POST_CONTACT_ATTACK.md; DIAGNOSTICS_AND_OTHER_ATTACKS.md"},
  {"input":"approval scope correction 006","result":"EXECUTION_RECORD.json and append-only native memory correction"},
  {"input":"checkpoint steer 007","result":"candidate_002 and frozen research notes; completed author turn"},
  {"input":"review_001/NATIVE_REQUEST.json plus native builder","result":"review_001/NATIVE_VERIFICATION.json"}
 ],
 "private_system_or_developer_transcripts_exported":False
})

sources=R/"producer_sources";sources.mkdir(exist_ok=True)
source_rows=[]
for p in sorted(Path("G:/").glob("c154*.py")):
    target=sources/p.name
    assert not target.exists()
    shutil.copyfile(p,target)
    source_rows.append({"name":p.name,"bytes":len(p.read_bytes()),"sha256":sha(p.read_bytes()),"byte_equal":p.read_bytes()==target.read_bytes()})
save(R/"PRODUCER_SOURCES_BINDING.json",{"at":now(),"files":source_rows,"includes_failed_and_successful_launch_sources":True})
save(R/"FINAL_ROLE_AUDIT.json",{
 "at":now(),"owned_native_roles":[
   {"role":"author","thread":"01a15a7f-8b22-7d22-a256-4f1f5fdd4a25","turn_state":"completed","controller_state":"stopped"},
   {"role":"independent verifier","run_id":accept["native_run_id"],"state":"completed"}
 ],
 "concurrent_model_roles_including_outer_coordinator":2,
 "author_and_verifier_overlap":False,"native_verifications_inflight":0,
 "final_native_command_capability_gate_passed":True,
 "recursive_native_delegation_disabled":True,
 "provider_internal_hidden_request_peak":"UNKNOWN",
 "requested_native_model":"gpt-6-astra","requested_native_effort":"ultra","effective_native_service_tier":"priority",
 "provider_attestation":"UNKNOWN","outer_runtime_model_attestation":"UNKNOWN",
 "Horizon_Lean":"NONE","shared_configuration_changed":False
})
contract=json.loads((A/"RUN_CONTRACT.json").read_bytes())
save(R/"RUN_CONTRACT_BEFORE_MATH_FREEZE.json",contract)
contract.update(status="MATH_FROZEN_CLOSEOUT_PENDING",mathematical_status="CHECKPOINT",native_verdict="correct",native_run_id=accept["native_run_id"])
(A/"RUN_CONTRACT.json").write_text(json.dumps(contract,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
save(O/"FINAL_ARTIFACT_BINDINGS.json",{
 "at":now(),"native_run_id":accept["native_run_id"],
 "core":[{"path":str(p.relative_to(O)),"bytes":len(p.read_bytes()),"sha256":sha(p.read_bytes())}
         for p in [O/"FINAL_RESULT.md",O/"FINAL_SCOPE.json",O/"ROOT_DEPENDENCY_GRAPH.mmd",P/"STATEMENT.md",P/"PROOF.md",P/"ACCEPTANCE.json",P/"NATIVE_VERIFICATION.json"]],
 "publication_index_is_additional_full_byte_inventory":True
})
print(json.dumps({"math_finalized":True,"status":"CHECKPOINT","native_verdict":"correct","source_scripts":len(source_rows),"remote_mutations":0}))
