from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,shutil
A=Path(__file__).resolve().parents[1]
now=lambda:datetime.now(timezone.utc).isoformat()
sha=lambda b:hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
def save(p,v):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def write(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf8')
for role in ['author_001','author_002','review_001']:
    assert load(A/'runtime'/role/'RETURN.json')['turn']['status']=='completed'
    c=load(A/'runtime'/role/'CLOSE.json');assert c['native_return_observed'] and c['native_exit']==0
src=A/'native/review_001/results/W8_PUBLIC_REVIEW';R=A/'review/frozen/review001'
assert not R.exists();shutil.copytree(src,R)
v=load(R/'PUBLIC_REVIEW.json');fm=load(A/'math/frozen/packet001/FREEZE_MANIFEST.json')
assert v['review_complete'] and v['verdict']=='wrong' and not v['native_accepted'] and v['fact_id'] is None
assert v['statement_sha256']==fm['statement_sha256'] and v['proof_sha256']==fm['proof_sha256']
assert len(v['critical_errors'])==1 and not v['gaps']
binding={'at':now(),'packet':'W8_PACKET001','statement_sha256':fm['statement_sha256'],'proof_sha256':fm['proof_sha256'],'actual_review_sha256':sha((R/'PUBLIC_REVIEW.json').read_bytes()),'report_sha256':sha((R/'REPORT.md').read_bytes()),'thread_id':load(A/'runtime/review_001/THREAD_START.json')['thread_id'],'turn_id':load(A/'runtime/review_001/RETURN.json')['turn']['id'],'verdict':v['verdict'],'review_type':'INDEPENDENT_NONAUTHOR_PUBLIC_ASSESSMENT_IN_FRESH_NATIVE_VERIFICATION_AGENT','native_registration':'BLOCKED_INHERITED_NOT_RETRIED','native_accepted':False,'fact_id':None,'requests':1,'authors_participated':False,'resubmissions':0,'post_review_proof_repairs':0}
save(R/'SUBMISSION_BINDING.json',binding)
status={'at':now(),'activation_id':load(A/'RUN_CONTRACT.json')['activation_id'],'terminal_verdict':'CHECKPOINT','classification':'D — NO_NEW_CARRYING_ESTIMATE','public_independent_verdict':'wrong','critical_errors':1,'additional_review_gaps':0,'native_registration':'BLOCKED_INHERITED_NOT_RETRIED','native_accepted':False,'new_registered_facts':0,'response_budget_paid':False,'second_half_established':False,'new_physical_endpoint':False,'new_endpoint_reentry':False,'physical_path_obstruction_proved':False,'CB':'UNRESOLVED','Pharos_started':False,'Horizon_started':False,'Lean_proof':False,'automatic_W9':False,'research_dispatch_closed':True,'mathematics_frozen':True,'post_review_proof_repairs':0,'publication_pending':True}
save(A/'coordinator/STATUS.json',status)
write(A/'coordinator/RESULT.md',r'''# W8 结果：CHECKPOINT / D — NO_NEW_CARRYING_ESTIMATE

**没有证明第二减半、受控新端点或一般 CB 结论，也没有证明这条实际路径失败。**
唯一一次完整非作者公开审查返回 **wrong**：一项支持恒等式错误，无其他新增 gap。
原生登记保持 **BLOCKED**，native_accepted=false，fact_id=null；本轮零项新登记事实。
没有 Lean 构建或形式化结果。

## 真正完成的推导与范围

保留原冻结 k,d,p,n,h,delta,a,f、全部 source/root、真实未补偿 +Q collar，
完整角模、全部壁、虚拟帽面、隐藏流体和同一外部接收域。未重新选择参数。

1. 将实际强迫 dot(r)-B'(s,·) 展开为完整梯度/质量/帽面泛函，保留材料法向导数、
   表面积、虚拟帽面跳跃、局部化与所有切口反应。物理输入归一化为 1/(A_p rho_p)，
   输出恢复同一 A_p 及完整面积因子。实际有限单元对偶上界明确保留
   rho_p^(-1/2)||C' grad s||/|A_p| 等未定量支付的实际场项。
2. 实际尝试两种不同的比较场。主构造用正定小单元完整解及全局相容迹拼接，
   外部取原实际外参考/壳体响应的完整差场；它精确取消比较项的外部变化，
   但留下所有局部源反应及法向跳跃（含 sphere44 完整接收算子）。
   另一构造保留旧精确内场、重求移动壳体完整外部解，留下同一旧场的体内系数差
   与实际帽面 conormal/DtN 差。二者均没有把未知当前精确校正场改名为比较场。
3. 对虚拟帽面作同源 Wronskian 检验，保留实际法向应力；核对旧场 majorant 和
   原 fixed-housing 参数盒的作用域。普通极限 cell 逆不能直接支付当前强迫，
   旧 C0 误差没有被求导，完整共振价格没有用背景小孔增益替代。

这些属于具体构造与诊断推导。局部能量公式、矩定义修复、标准换元和精确外部取消
不是新的承重估计。没有定量认证 S/48 预算的任何正份额，也没有全局首次性主张。

## 审查发现与准确证据等级

冻结的 ACTUAL_FORCING_AND_MATCHING.md 第274–280行把实加权能量等同于未取实部
的复切口配对。独立报告指出其遗漏 Re；出射辐射的虚部不能删除。完整错误、
物理 FF4 因子和修复提示保存在 review/frozen/review001/REPORT.md。
报告也明确没有证明该冻结实际校正场非零，因而这不是实际路径的反例。

本轮遵守一次审核后收尾：没有修改冻结稿、没有再次送审。其余逐项检查意见
不构成部分原生登记接受。W4 的原有限范围、W6 公共 R1–R4/native BLOCKED、
W5/W7 的 wrong 均保持原状态；没有追溯升级。

## 唯一第一未证承重箭头

对主比较场的同一实际全体切口跳跃 J_(a,c)，含局部源反应与 sphere44 接收项，
以及由 B_a(t,z_(a,zeta))=zeta(Ot) 确定的完整 transpose 场，仍需证明

    sup_(||zeta||_(Y*)<=1) |sum_c <J_(a,c),Tr_c z_(a,zeta)>| <= S/48.

求和是全局相容 skeleton 迹上的完整泛函，不是独立面数据或有限模式。现有输入
尚未把它在原冻结幅度 a 的实际价格付清。主文 Part I (4.14) 给出其与完整响应
增量的关系，未将其定义成一个自动有界的“新范数”。提前实际半水平也未认证。
若日后付清，该条件的下游 S/1280 半水平余量只是已核对的条件性算术；
实际新端点的 q、incoming56/outgoing45、Y2 分母与再入控制仍须另证。

## 唯一推荐决定

停放当前未补偿 collar 的这套证明架构。重新开启须有新的可校准实际源/切口/接收
估计、明确可实现的补偿机制或其他具体新输入；不把同一缺口转交另一个后端自动重跑。
这是策略决定，不是数学不可能。未启动 W9、Pharos、旧 Goal 或 watch。

## 固定对象索引

- math/frozen/packet001/MATHEMATICAL_STATEMENT.md：完整声明及范围。
- math/frozen/packet001/PROOF.md：双作者完整推导与失败尝试。
- math/frozen/packet001/ACTUAL_FORCING_AND_MATCHING.md：完整源、切口、缩放与接收账本。
- math/frozen/packet001/RANGE_AND_BUDGET.md：原参数覆盖、未付预算、条件性下游费用。
- math/frozen/packet001/DEPENDENCIES.md 与 SOURCE_BINDINGS.json：准确不可变前件。
- review/frozen/review001/：唯一完整实际返回、逐项范围、阅读账本及输入字节绑定。
- prompts/、input/：原附件、启动授权、实际派发；没有事后伪造历史提示词。

本结果随后按数学包与独立终场回执两阶段私有发布。上传不是数学晋升。
''')
write(A/'coordinator/RESUME.md',r'''# W8 safe recovery point

Finite research and the one review are finished. Do not resume authors,
repair/resubmit the frozen proof, create W9, restore an old Goal or launch
Pharos. Classification D, public verdict wrong, native registration BLOCKED.
The only remaining work at this recovery point is authorized nonmathematical
publication/readback/owned-process receipt. Once those finish, remain closed.

Mathematical restart would require a new explicit task with concrete input,
not a new name for the same S/48 gap. The local missing Re and the unpaid
physical bound are separate. Keep every original byte and refusal intact.
''')
rows=[]
for role,purpose,output in [
 ('author_001','Actual complete forcing; full local-solve comparison and common receiver','math/frozen/packet001/authors/author_001'),
 ('author_002','Actual energy-dual scaling and independent old-interior/moved-exterior comparison','math/frozen/packet001/authors/author_002'),
 ('review_001','One fresh nonauthor full-chain public review; no native registration','review/frozen/review001')]:
    th=load(A/'runtime'/role/'THREAD_START.json');dispatch=load(A/'runtime'/role/'ACTUAL_DISPATCH.json')
    rows.append({'role':role,'purpose':purpose,'output':output,'thread_id':th['thread_id'],'model_requested':th['model'],'reasoning_effort_requested':th['reasoningEffort'],'service_tier_returned':th['serviceTier'],'backend_response_attestation':th['backend_response_attestation'],'prompt_sha256':dispatch['prompt_sha256'],'actual_dispatch_path':'runtime/'+role+'/ACTUAL_DISPATCH.json','final_turn_status':load(A/'runtime'/role/'RETURN.json')['turn']['status']})
save(A/'coordinator/TASK_RESULT_MAP.json',{'at':now(),'task_bytes':load(A/'RUN_CONTRACT.json')['task_bytes'],'task_sha256':load(A/'RUN_CONTRACT.json')['task_sha256'],'roles':rows,'native_registered_requests':0,'public_review_requests':1,'peak_active_model_roles_including_coordinator':3,'distinct_model_roles_including_coordinator':4,'no_prompt_revision_after_dispatch':True,'no_new_backend':True})
write(A/'coordinator/PROMPT_LINEAGE.md','''# Actual prompt lineage

input/TASK.txt is the exact local E:/W8_RETHLAS_ACTUAL_FORCED_COLLAR_TEST_20261027.txt
attachment, not a claimed pre-existing web task. Its original bytes and SHA-256
were checked. USER_AUTHORIZATION.txt stores the actual “执行W8” instruction.
The author and reviewer prompts are each preserved under prompts/role and in
the exact turn/start request with its prompt hash. No post-dispatch prompt
revision occurred. This archive does not export hidden system/developer
instructions, native private analysis or complete private transcripts.
''')
contract=load(A/'RUN_CONTRACT.json');contract.update(status='REVIEW_RETURNED_RESEARCH_CLOSED_PUBLICATION_PENDING',research_dispatch_closed=True,public_review_verdict=v['verdict'],native_accepted=False,post_review_repairs=0)
save(A/'RUN_CONTRACT.json',contract)
print(json.dumps({'status':'RESEARCH_CLOSED_REVIEW_FROZEN','verdict':v['verdict'],'errors':len(v['critical_errors']),'gaps':len(v['gaps']),'new_native_facts':0,'classification':'D','review_sha256':binding['actual_review_sha256']}))
