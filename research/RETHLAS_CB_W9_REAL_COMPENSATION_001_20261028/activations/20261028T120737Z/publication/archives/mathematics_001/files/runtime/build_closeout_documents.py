from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil
A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
def write(p,t):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t,encoding="utf8")
for role in ["author_001","author_002","review_001"]:
    assert load(A/"runtime"/role/"RETURN.json")["turn"]["status"]=="completed"
    c=load(A/"runtime"/role/"CLOSE.json")
    assert c["native_return_observed"] and c["native_exit"]==0
src=A/"native/review_001/results/W9_PUBLIC_REVIEW"
v=load(src/"PUBLIC_REVIEW.json")
review_state=load(src/"REVIEW_STATE.json")
assert review_state["review_status"]=="COMPLETE" and review_state["review_count"]==1
assert v["verdict"] in ["correct","wrong"] and v["native_accepted"] is False and v["fact_id"] is None
assert (src/"REPORT.md").stat().st_size>0
R=A/"review/frozen/review001";assert not R.exists();shutil.copytree(src,R)
fm=load(A/"math/frozen/packet001/FREEZE_MANIFEST.json")
assert v["statement_sha256"]==fm["statement_sha256"] and v["proof_sha256"]==fm["proof_sha256"]
for r in fm["files"]:
    b=(A/"math/frozen/packet001"/r["path"]).read_bytes()
    assert len(b)==r["bytes"] and sha(b)==r["sha256"],r["path"]
binding={"at":now(),"packet":"W9_PACKET001","statement_sha256":fm["statement_sha256"],
 "proof_sha256":fm["proof_sha256"],"actual_review_sha256":sha((R/"PUBLIC_REVIEW.json").read_bytes()),
 "report_sha256":sha((R/"REPORT.md").read_bytes()),"freeze_manifest_sha256":sha((A/"math/frozen/packet001/FREEZE_MANIFEST.json").read_bytes()),
 "thread_id":load(A/"runtime/review_001/THREAD_START.json")["thread_id"],
 "turn_id":load(A/"runtime/review_001/RETURN.json")["turn"]["id"],"verdict":v["verdict"],
 "review_type":"INDEPENDENT_NONAUTHOR_PUBLIC_ASSESSMENT_IN_FRESH_NATIVE_VERIFICATION_AGENT",
 "native_registration":"BLOCKED_INHERITED_NOT_RETRIED","native_accepted":False,"fact_id":None,
 "requests":1,"authors_participated":False,"resubmissions":0,"post_review_proof_repairs":0}
save(R/"SUBMISSION_BINDING.json",binding)
errors=v.get("critical_errors",[]);gaps=v.get("gaps",[])
status={"at":now(),"activation_id":load(A/"RUN_CONTRACT.json")["activation_id"],
 "terminal_verdict":"CHECKPOINT","classification":"D — NO_NEW_CARRYING_ESTIMATE",
 "public_independent_verdict":v["verdict"],"critical_errors":len(errors),"additional_review_gaps":len(gaps),
 "native_registration":"BLOCKED_INHERITED_NOT_RETRIED","native_accepted":False,
 "new_registered_facts":0,"response_budget_paid":False,"second_half_established":False,
 "new_physical_endpoint":False,"new_endpoint_reentry":False,"physical_path_obstruction_proved":False,
 "CB":"UNRESOLVED","Pharos_started":False,"Horizon_started":False,"Lean_proof":False,
 "automatic_W10":False,"research_dispatch_closed":True,"mathematics_frozen":True,
 "post_review_proof_repairs":0,"publication_pending":True}
save(A/"coordinator/STATUS.json",status)
review_summary="唯一非作者 public 审查返回 **"+v["verdict"]+"**。完整批评和逐项范围以 REPORT.md、PUBLIC_REVIEW.json 为准。"
if v["verdict"]=="wrong":
    review_summary+=" 整包未接受；其他肯定性检查意见不登记为部分接受。"
    review_summary+="\n实际返回记录 0 项 critical error、1 项 gap（G1）：冻结 PROOF.md 第464行、author_002 原稿第173行声称根支撑中的体源／矩修正项在本实例非零。代入原源只能得到这些修正项的完整表达，不能从非零 lift 源或缺乏支撑消去理由推导积分修正必非零。作者一的明确限定不能替另一份当前稿删去该断言。这里未证明实际修正值为零，也不是这条物理路径的反例。主控预审未消除这项过强断言。\n"
else:
    review_summary+=" 此 correct 仅指冻结包所声明的支持性推导，不指未证明的完整收益、有限减半或一般 CB。"
result=r"""# W9 — 原六实控制补偿检验

**CHECKPOINT / D — NO_NEW_CARRYING_ESTIMATE。没有以已支付的费用证明完整响应改善；
入口的有利全 Y 价格尚未认证，有限第二减半也未完成。没有证明该实际控制路径不可能。**

## 实际对象与推导
保留 E_*=D_src(1)、原 u1、k,d、单位平面波、n,h,delta,a,f、全部完整壁、
出射角模、隐藏流体、源根、rows/feedback 和前缀费用。原 D_in=D_src(3/5)
没有被换成此入口。唯一补偿是常数 Re Z_* 目标下的六实速度 xi=-M^-1 g；
唯一有限路径是 Xi_lambda T_(u1+lambda xi)T_u1^-1(E_*)。

1. 重建物理矩密度和右逆的区别、实际六实 Jacobian 与完整拉回。
   在原已披露的 source/root 范围内，|xi|<=||M^-1|| c_W E_W^2，
   完整腔体差场给出保留物理常数的 O(h^3) 控制价格，R^3 q0^2=2k^2。
   每个固定阶 C^m 价格保留全部 cutoff、k、逆映射与通道尺度。
2. 仅在原 fixed-housing complex-u 系数球内，得到补偿列变化 C|xi|/d_u，
   并将它同时接入同一平面波载荷和 Gram 导数。完整响应仍含直接 collar、
   背景、全部 lifts、源加载和 -V0，不能用便宜调谐代替它们。
3. 对同一实际列的辐射关联作有符号重组：
   (I+ik F K F*) 在普通远场 L2 中满足精确收缩恒等式。
   没有把此结论扩为含环域 H2 与球面 H2 的 Y 收缩。
   独立的完整物理伴随攻击保留全部原壁和 root 支撑内的矩/体源修正；
   两条攻击均未给所需相关差的 S/48 预算。
4. 记录同一仿射路径的精确速度、二阶材料/欧拉加速度、正的充分合法窗口、
   完整弱算子二阶余项及 source-prefix+compensation 全阶费用。
   正局部窗口、有限价格和 O(h^3) 均不冒充有效有限幅度或新端点。

以上是支持性推导和具体失败定位。等价公式、原根逆、标准 Cauchy/Schur
代数本身不登记为新的承重机制，也没有全球首次性主张。

## 费用账本
- xi 为同一实际场定义的 -M^-1 g；没有虚构数值六向量。
- ||X||_Cm <= |xi|(sum_alpha||X_alpha||_Cm^2)^(1/2)，与分区求导的另一
  上界分别成立。送审前另存勘误，修正了作者原稿把两上界错误排列的链。
- 完整 A1 有显式的源相关、全逆/伴随上界。a A1/S<1/48 **未证明**；
  没有认证该预算的任何正份额或正的余项储备。
- 作者一 lambda_* 是几何窗口；作者二 lambda_* 再加全弱算子价格限制。
  两种定义按各自正文作用域读取，不把它们混同。完整区间的一个充分比率为
  min(1,d_safe/(2a|xi|),1/(2a kappa_0 b1))；覆盖 a **未证明**。
- K2=L_resp+C_O||L_p||[16 kappa_0^3 b1^2+4 kappa_0^2 b2]
  仅在作者二所证充分区间适用；a^2 K2/(2S) **未支付**。
- lambda<a 时保留真实 R_phys=F^c-Q_tail；只在 a 消去 Q_tail。
  source 从3/5到1的费用和完整 pushed velocity 积分均保留。
  条件性 5S/96 与 S/1280 算术没有成为新半水平。

## 真实审查和历史范围
"""+review_summary+r"""
Native registration 保持 BLOCKED_INHERITED_NOT_RETRIED，native_accepted=false，
fact_id=null，本轮新增原生登记事实为零。没有 Horizon/Lean 构建或公理审计。
首次完整独立报告后不修补、不二次送审。原稿、自检勘误、拒绝与报告完整保留。
W7/W8原wrong、W4原限定fact、W6 public R1-R4/native BLOCKED保持原范围。
旧冻结对象没有追溯改写。

## 唯一第一未证承重箭头
对原实际 U_*、唯一 V_*=W+X 和完整观察伴随 z_zeta，仍未从相关场关系得到
    sup_(||zeta||_(Y*)<=1)
      |B'_[V_*](U_*,z_zeta)-zeta(V0)| < S/(48a)
并给出可用于后续有限余项的正储备（或另一个已列明的实际有符号消费者）。
此处所有壁、体源/矩变化、负 V0、出射相位与完整观察均保留。
不是证明该不等式为假。之后的有限覆盖、K2、端点再入仍须分别支付。

## 唯一推荐决定
停放本次六实补偿候选。没有新的完整响应/实际源预算输入前，
不自动加控制、换参数、重跑后端或启动 W10/Pharos。
这是任务约定下的策略决定，不是物理不可能性结论。

## 对象位置
完整声明、证明、两份响应/费用伴随、原件与勘误、准确依赖、字节绑定在
math/frozen/packet001/；实际独立返回及提交绑定在 review/frozen/review001/。
原任务、实际派发、角色对应与阅读增量随两阶段私有归档保存。
全部新增远端路径按固定提交原字节回读；上传不提升数学证据。
"""
write(A/"coordinator/RESULT.md",result)
write(A/"coordinator/RESUME.md","""# W9 safe closed recovery point

The finite author work and ONE independent public review have returned.
Classification D / CHECKPOINT. No full response budget, second half-level,
new physical endpoint or actual control impossibility was proved.
Do not resume an author, repair/resubmit the frozen packet, start W10,
restore old Goals, or launch Pharos/Horizon/watch.

Only authorized nonmathematical publication, raw readback and owned-process
receipts remain until completed. The first unpaid arrow is the signed full
Y consumer on the same actual U_*,V_*; finite coverage/remainder are later.
Preserve original author bytes, pre-review corrections and actual verdict.
""")
rows=[]
for role,purpose,out in [
 ("author_001","Actual six-real Jacobian, correlated source control, physical geometry and costs","math/frozen/packet001/authors/author_001"),
 ("author_002","Complete same-direction response, signed attack and finite remainder","math/frozen/packet001/authors/author_002"),
 ("review_001","One fresh nonauthor full-packet public review; no native registration","review/frozen/review001")]:
    th=load(A/"runtime"/role/"THREAD_START.json");di=load(A/"runtime"/role/"ACTUAL_DISPATCH.json")
    rows.append({"role":role,"purpose":purpose,"output":out,"thread_id":th["thread_id"],
      "model_requested":th["model"],"reasoning_effort_requested":th["reasoningEffort"],
      "service_tier_returned":th["serviceTier"],"backend_response_attestation":th["backend_response_attestation"],
      "prompt_sha256":di["prompt_sha256"],"actual_dispatch_path":"runtime/"+role+"/ACTUAL_DISPATCH.json",
      "final_turn_status":load(A/"runtime"/role/"RETURN.json")["turn"]["status"]})
save(A/"coordinator/TASK_RESULT_MAP.json",{"at":now(),"task_bytes":load(A/"RUN_CONTRACT.json")["task_bytes"],
 "task_sha256":load(A/"RUN_CONTRACT.json")["task_sha256"],"roles":rows,"native_registered_requests":0,
 "public_review_requests":1,"peak_active_model_roles_including_coordinator":3,
 "distinct_model_roles_including_coordinator":4,"no_prompt_revision_after_dispatch":True,
 "pre_review_erratum":"math/frozen/packet001/PRE_REVIEW_ERRATUM_001.md","no_new_backend":True})
write(A/"coordinator/PROMPT_LINEAGE.md","""# Actual prompt lineage
input/TASK.txt is the exact local E:/W9_RETHLAS_REAL_COMPENSATION_FEASIBILITY_20261028.txt
attachment, not a claimed pre-existing web task. USER_AUTHORIZATION.txt preserves
the actual authorization. Each author/reviewer dispatch and prompt hash is saved.
Coordinator pre-review erratum is separate, not a rewritten historical prompt.
No private transcript, hidden instructions or secret is published.
""")
contract=load(A/"RUN_CONTRACT.json")
contract.update(status="REVIEW_RETURNED_RESEARCH_CLOSED_PUBLICATION_PENDING",
 research_dispatch_closed=True,public_review_verdict=v["verdict"],native_accepted=False,post_review_repairs=0)
save(A/"RUN_CONTRACT.json",contract)
print(json.dumps({"status":"RESEARCH_CLOSED_REVIEW_FROZEN","verdict":v["verdict"],
 "errors":len(errors),"gaps":len(gaps),"classification":"D","review_sha256":binding["actual_review_sha256"]}))

