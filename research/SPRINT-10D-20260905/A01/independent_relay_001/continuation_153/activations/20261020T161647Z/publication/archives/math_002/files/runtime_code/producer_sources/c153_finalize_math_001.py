from pathlib import Path
from datetime import datetime, timezone
import hashlib,json,re,shutil
A=Path("G:/RH_A01_20260908_001/publication/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_153/activations/20261020T161647Z")
R=A/"runtime";O=A/"native/generation/results/c153";P=O/"review_001";F=O/"final"
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def put(p,v):
    assert not p.exists(),str(p)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(v if isinstance(v,str) else json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8")

ret=json.loads((P/"ACTUAL_RESPONSE.json").read_bytes())
binding=json.loads((P/"NATIVE_RETURN_BINDING.json").read_bytes())
assert ret["verdict"]=="correct"
assert not ret["verification_report"].get("critical_errors")
assert not ret["verification_report"].get("gaps")
assert binding["request_sha256"]==sha((P/"NATIVE_REQUEST.json").read_bytes())
assert binding["actual_native_return"] is True
assert json.loads((P/"NATIVE_VERIFICATION.json").read_bytes())==ret
assert (P/"OWNED_PROCESS_FINISHED.json").exists()
reg=json.loads((R/"ROLE_REGISTRY.json").read_bytes())
assert reg["native_verifications_inflight"]==0
assert all(x["state"] in ["completed","stopped","not_started"] for x in reg["roles"])
for row in json.loads((P/"FROZEN_MANIFEST.json").read_bytes())["files"]:
    raw=(P/row["path"]).read_bytes()
    assert len(raw)==row["bytes"] and sha(raw)==row["sha256"]
rid=binding["native_run_id"]
accepted=[
 "Actual unfiltered fixed-angle high-frequency complex asymptotic for the fixed quartic K, with the original unit plane wave and exact convention map; Majda PNAS Theorem 1 is the explicit classical external dependency.",
 "For each fixed original direction delta there exists finite H(delta) such that every k >= H(delta) and every 0 < rho < 1 has unequal complete complex far fields and g_K outside the entire T_rho E_{rho,k}.",
 "On that high-frequency region, the actual inner-obstacle trace annihilates the complete shell eigentrace image and has strictly negative imaginary pairing with g_K; the stated per-pair positive trace-distance bound holds with all multiplicities.",
 "For each fixed delta the set of actual collision pairs (rho,k) over all positive frequencies is finite, possibly empty."
]
excluded=[
 "No computed numerical H(delta), GO-L2 estimate, angular-uniform remainder, uniform resonant gap, or direction-uniform threshold.",
 "No proof that the finite collision set is empty, no located or realized intermediate-frequency pair, no joint finiteness with varying delta.",
 "No classification of an arbitrary original kappa as high frequency without comparison with H(delta).",
 "No new Xi interval, no new middle arrival, no change to C0 != 0, no full T_QN, N, X or general CB theorem.",
 "No Horizon/Lean build or formalization; no worldwide novelty certification; old conditional phase argument is reused."
]
acceptance={"at":now(),"activation_id":"C153_20261020T161647Z","native_run_id":rid,"native_verdict":"correct","evidence_level":"RETHLAS_VERIFIED (non-formal native review; classical theorem explicitly cited)","native_channel":"unchanged installed native API implementation in activation-owned process; not the unavailable shared HTTP service","request_sha256":binding["request_sha256"],"statement_sha256":sha((P/"STATEMENT.md").read_bytes()),"proof_sha256":sha((P/"PROOF.md").read_bytes()),"native_return_sha256":sha((P/"NATIVE_VERIFICATION.json").read_bytes()),"accepted":accepted,"excluded":excluded,"round_terminal_verdict":"CHECKPOINT","C153_authorized_qualitative_exit":"ACHIEVED","general_CB":"UNRESOLVED","Horizon_Lean":"NONE","acceptance_is_not_global_goal_completion":True,"execution_correction":"See EXECUTION_SCOPE_CORRECTION.json: both recursive-dispatch feature switches remained disabled; agents.enabled override and local MCP routing were not effective under the native subcommand config. Actual native run uses its own new default memory namespace."}
put(P/"ACCEPTANCE.json",acceptance)
F.mkdir(exist_ok=False)
result=r"""# C153 — 已付实际高频输入，完整共振块严格分离

本轮授权的逐角 \(o(1)\) 定性出口已完成，并由独立原生 Rethlas 核验返回
**correct**。本轮终态仍为 **CHECKPOINT**；一般 CB 与 \(T_{QN}\) 未解决。
这是非形式数学核验，未运行或完成 Horizon/Lean。

## 准确新增

固定
\[
K=\{x:\sum_{j=1}^3(x_j^4+x_j^2)<1\},\qquad D_\rho=\rho K,
\]
以及原固定 \(\delta\in S^2\)。每个比较使用同一正频率 \(k\)、同一个系数一
平面波 \(e^{ik\delta\cdot x}\)、全部声软壁和完整出射远场。

实际读取并核对 Majda 原始 PNAS Theorem 1 的定义、假设和结论，得到本物理规范下
未滤波复远场的逐角渐近。原文使用共轭约定：
\[
A_K(\theta;k,\delta)=\overline{s(-\theta,-\delta,k)}
=a_\delta(\theta)e^{ik\phi_\delta(\theta)}+o_{\theta,\delta}(1),
\quad a_\delta(\theta)\ne0\quad(\theta\ne\delta).
\]
\(\phi_\delta=(\delta-\theta)\cdot y(\theta)\)；反射系数保留原文的准确符号对象，
不依赖未必要的数值前因子简化。完整规范映射通过平移协变校准。

因此，对每个固定 \(\delta\)，存在有限 \(H(\delta)\)，使所有 \(k\ge H(\delta)\)
和全部 \(0<\rho<1\) 均满足
\[
A_{\rho K}\ne A_K,\qquad g_K\notin T_\rho E_{\rho,k}.
\]
对整个本征空间（保留全部重数），以实际
\(f_\rho=U_{\rho K}|_{\partial K}\) 定义配对，得到
\[
\ell_\rho(T_\rho E_{\rho,k})=0,\qquad
\operatorname{Im}\ell_\rho(g_K)
=-k\|A_{\rho K}-A_K\|_{L^2(S^2)}^2<0.
\]
同时有证明中所述逐对正迹距离界；没有统一数值 gap 的声明。

结合 C152 已完整提供的低频排除和每个紧正频段联合有限性，固定 \(\delta\) 时
\[
\{(\rho,k):0<\rho<1,\ k>0,\ A_{\rho K}=A_K\}
\]
是有限集合，可能为空。其点未被本轮定位或实现。

## 闭合的证明箭头与贡献边界

新的承重输入是“原始未滤波复远场定理 → 当前实际单位平面波场”的规范和假设闭合。
经典几何光学定理、C152 的条件相位反证和逐角弱出口均属复用；不申报全球首创。
精确缩放首先强迫碰撞序列的 \(\rho_j\to1\)；完整壳谱给
\(k_j(1-\rho_j)\ge\pi/R_{\max}>0\)。实际支持相位在一个开片变化，排除有界与
无界相位尺度两种可能。支配收敛仅用于模长为一的显式相位，不用于未受控余项。

因此高频结论已不再依赖一个尚未支付的 GO 假设。原始 PNAS 定理作为明确的
经典外部依赖被使用；没有声称本轮重证其全部 CPAM 祖先证明。

## 证据与限制

实际新验收仅覆盖 `review_001/STATEMENT.md` 四项声明及其冻结完整证明。
`review_001/NATIVE_REQUEST.json` 是实际接口消费的 statement/proof；
实际返回、请求—返回哈希绑定和 `ACCEPTANCE.json` 单独保存。
作者和总控均有数学贡献，未被称为独立审查者。

没有计算 \(H(\delta)\)，没有取得 GO-L2、角向一致误差或统一数值 gap。
没有固定方向全正频碰撞为空的证明，也没有改变方向来筛选原实验。
原固定 \(\kappa\) 如未被证明高于 \(H(\delta)\)，其存活共振块仍未决定。
完整 Xi 的已证区间完全沿用旧范围；没有新中部，\(C_0\ne0\) 限制未变。

**唯一第一未证箭头：** 排除可能残留在紧中频区间的孤立实际碰撞，
即对这些完整共振块证明真实 \(g_K\) 不属于其全部外法向迹像。
有限性未支付此非零性，亦未给出一个可直接计算的有限候选清单。

**唯一下一建议：** 保持原 \(K\)、原方向和完整物理迹，针对紧中频区域建立
能够排除孤立碰撞的实际源非零判据；不重跑高频相位机制。本轮不启动下一阶段。

## 历史与执行审计

根目录早期 `RESULT.md` 与 `SOURCE_INPUT_GATE.md` 是第一次客户端拒绝后的冻结记录；
它们保留原字节，已由本文件和 `author003` 的实际数学材料取代当前状态。
初始 MCP“user rejected”来自当时客户端不支持所需协议的错误响应；该事实已另存纠正，
没有把它冒称为用户后来授予了新许可。默认路径初始化偏差也保留了真实记录。

本轮研究与核验顺序执行。原生 CLI 的后置配置覆盖了部分预检设置，实际核验内存
在安装环境下的本轮唯一运行目录；递归派发的两个功能开关仍为 disabled。
此偏差单列于 `EXECUTION_SCOPE_CORRECTION.json`；请求档位与后端身份分开，
未见后端证明的项记 UNKNOWN。没有改共享配置、权限或旧证据。

Horizon doctor 被本机现有 PowerShell 执行策略拒绝；独立 HTTP 健康读取也显示服务
未监听。本轮没有绕过该拒绝或启动形式化，核验使用已安装 native API 的独立受控调用。
正式归档后另行提交本轮自有进程终态和远端原字节回读；旧 Goal 只读保持 paused。
"""
put(F/"RESULT.md",result)
put(O/"FINAL_RESULT.md",result)
put(F/"ACCEPTED_SCOPE_MAP.md","# C153 frozen acceptance map\n\n"+'\n'.join(f"- Claim {i+1}: {x}" for i,x in enumerate(accepted))+"\n\nExcluded:\n\n"+'\n'.join("- "+x for x in excluded)+"\n\nExact acceptance: ../review_001/ACCEPTANCE.json. This does not upgrade earlier author notes or C152 postfreeze work.\n")
put(F/"STATE_DELTA.json",{"at":now(),"prior":"C152 physical high-frequency input unpaid; compact positive band finite","now":"actual fixed-angle physical input paid, all-rho high-frequency exclusion and fixed-delta all-positive-frequency finiteness","new_input":"Majda original PNAS Theorem 1, exact convention and fixed K instantiation","method_reused":"C152 phase-sequence contradiction and complete spectral/physical dependencies","qualitative_exit":"ACHIEVED","GO_L2":"NOT_ESTABLISHED","threshold":"NON_EFFECTIVE_EXISTENCE","collision_set_empty":"UNKNOWN","collision_points_located":False,"new_middle":False,"Xi_interval":"UNCHANGED; no new endpoints claimed","C0_constraint":"UNCHANGED C0 != 0","T_QN":"UNRESOLVED","general_CB":"UNRESOLVED","Horizon_Lean":"NONE","native_run_id":rid})
put(O/"DECISION.json",{"at":now(),"status":"CHECKPOINT","mathematical_status":"C153_SCOPED_QUALITATIVE_GOAL_ACHIEVED","result_level":"RETHLAS_VERIFIED","CB_status":"UNRESOLVED","T_QN_status":"UNRESOLVED","current_result":"final/RESULT.md","acceptance":"review_001/ACCEPTANCE.json","no_auto_C154":True,"first_unproved_arrow":"Actual noncollision at the possible isolated compact-middle-frequency events","next_decision":"Only a new user-authorized stage may study a source-specific exclusion of those isolated collisions."})
put(F/"DEPENDENCY_GRAPH.mmd",(O/"author003/DEPENDENCY_GRAPH.mmd").read_text(encoding="utf8"))
put(F/"PROMPT_RESULT_MAP.md",f"""# Actual prompt to result lineage

All entries refer to this activation; no hidden/system instructions or full private transcripts are exported.

| Input actually consumed | Actual outcome | Evidence grade |
|---|---|---|
| Fixed TASK and bound companions at b24ad4cbc8eace0f27997877c4fcfc739235b3db | restored bytes/checksum ledger | input/provenance |
| ACTUAL_MAIN_PROMPT and initial author thread | first native initialization failure; original root RESULT retained | operational failure, no theorem |
| AUTHOR_RESTART_PROMPT_002 | supported client form handling; default-memory routing mismatch | operational correction, no new theorem |
| AUTHOR_ROUTE_RESUME_003 and command 006_author_freeze | author003 complete candidate | AUTHOR_RESEARCH |
| review_001/NATIVE_REQUEST.json, actual native prompt equality checked | native {rid}, exact actual return correct | only four frozen claims RETHLAS_VERIFIED |

The coordinator's preliminary numerical coefficient note was explicitly corrected;
the accepted packet uses the original coefficient symbolically. No old correct
was substituted for source reading or proof bodies. Runtime corrections and
initial failures remain immutable evidence, not silent rewrites.
""")
put(F/"RESUME.md",f"""# C153 recovery point — no automatic continuation

Activation C153_20261020T161647Z. T0 2026-10-20T16:16:47Z;
absolute hard stop 2026-10-21T02:16:47Z, never reset.

Current mathematical result: RESULT.md; exact acceptance:
../review_001/ACCEPTANCE.json, native run {rid}. Scoped qualitative
high-frequency goal complete; terminal round verdict CHECKPOINT.
No new Xi interval or middle arrival; general CB and T_QN unresolved.

Do not restart either author or verifier, old Goal, Pharos or old timers.
The only next research recommendation is in RESULT.md and needs a later user
authorization. Final operational receipt and private immutable GitHub readback
are submitted after the mathematical commit; publication is not mathematics.
""")
put(F/"CHECKSUMS.sha256","".join(sha(p.read_bytes())+"  "+p.name+"\n" for p in sorted(F.iterdir()) if p.is_file()))
(R/"producer_sources/c153_finalize_math_001.py").write_bytes(Path(__file__).read_bytes())
print(json.dumps({"native_run_id":rid,"native_verdict":"correct","accepted_claims":[1,2,3,4],"qualitative_exit":"ACHIEVED","general_CB":"UNRESOLVED","mathematical_result":str(F/"RESULT.md")}))
