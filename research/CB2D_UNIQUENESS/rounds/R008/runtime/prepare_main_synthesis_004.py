from pathlib import Path
import hashlib, json, datetime, shutil
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';N=ROOT/'native/generation';stage='MAIN_004'
for s in ['MAIN_003','C_CORNER_REVIEW_002','B_SINGULAR_002']:
    c=json.loads((R/'dispatches'/s/'COMPLETION.json').read_text(encoding='utf-8'));assert c['exit_code']==0 and c['final_exists']
for s in ['C_CORNER_REVIEW_002','B_SINGULAR_002']:
    assert (N/'input/inbox'/s/'FROZEN_MANIFEST.json').is_file()
dst=N/'input/COORDINATOR_SCOPE_003';assert not dst.exists();dst.mkdir()
copied=[]
for name in ['P_ZERO_OPEN_ARC_HISTORY_CANDIDATE_001.md','P_ZERO_CANDIDATE_SCOPE_ADDENDUM_002.md','READ_LEDGER_003.json']:
    p=ROOT/'results/coordinator'/name;q=dst/name;q.write_bytes(p.read_bytes());copied.append({'path':q.relative_to(N).as_posix(),'sha256':hashlib.sha256(q.read_bytes()).hexdigest(),'bytes':q.stat().st_size})
prompt='''继续同一二维 R008 原生 main，RH_MODE=RETHLAS_ONLY。原 problem_id=cb2d/CB2D-R001-20261016、原 session=01a142a8-a0ec-7a13-bc4a-d08725f2f8cf、Goal 均不变。先核对绑定和用户纠正误停的授权，不重开控制复核；activation=CB2D-R008-20261019T012024Z-5719b519，原 T0=2026-10-19T01:20:24.343136Z，硬截止=2026-10-19T07:20:24.343136Z。只在本 cwd 写新编号结果/原生 memory，外层负责控制、Git、停止与Goal；不新建模型、子 agent、服务、验证、账户或权限。gpt-6-astra/ultra，后端身份 UNKNOWN。

你 MAIN003 已完整做了两项全源攻击，也给出有限基底作者链。它们的失败式不是“没有新公式”的行政理由，而是需在数学上与本轮主目标精确区分的实质计算。当前要亲自合流新冻结对象和审查，并确定单一下一决定。不能因为作者返回或一个审查完成就默认本轮结束；同样不要求为凑六小时制造小题、额外新空间或换一种写法。

已到 input/inbox/C_CORNER_REVIEW_002 的 CORNER_AUDIT_002：全文读 FIRST_REPORT_002、42847-byte INDEPENDENT_RECONSTRUCTION_002、scope、binding 和必要依赖/档案补记。它只检查 A004-R 正规有限角点作者链和限定的 phase/PDE，不覆盖你的有限 critical 首退出、无穷尾或 M。它指出进入固定解析源点邻域的是沿同 S、同 n 传播的 s_j*，不是原 s_j 自己换聚点；核对自己的裁决量词。新增 reviewer 证明不能自动算已独立审查。

已到 input/inbox/B_SINGULAR_002：全文读 OPEN_P_ZERO_THEOREM_002、SINGULAR_REACH_RESIDUAL_002、RESULT、AUTHOR_QA、旧新前件及 ANTECEDENTS_SUPPLEMENT_003，并核验冻结字节。外层自己的候选和后续旧范围纠正在 input/COORDINATOR_SCOPE_003，只是未审作者输入，不是独立接受。R007 A004 已有 open P=0 二阶公式，本次可能的新范围仅为全两行矩阵去掉额外 whole open Delta=0/h' 假设。B 保留任意邻域 M dot Y=r+(0,dot bar P)，完整第二相的 delta/s 投影和系数一残余；认真判断其能否帮到真实奇异到达，不能将 open interval 的前提改写为正测度零集。

外层已派两个非作者限定检查：R1_FINITE_REVIEW_005 审查 A004+你的 MAIN003/后到补记完整有限基底链；R2_PZERO_REVIEW_004 审查 B 新开弧定理及其一般奇异失败式。这些是新局部对象的范围检查，不是完整 M/N2 的两份全链验收。你在本次推导阶段结束及返回之前重新检查 input/R008_INBOX_STATUS.json：如果冻结包已到，全文读取并亲自裁决；若仍在途，明确写 PENDING，不编造首报，不长时间空等，不把旧审查代替新审查。外层会在真实到件后再续原 main 合流。

继续优先对实际原 mu 作数学判断：目前有 MAIN001 的条件 collar 正原 mu 下界，A004/MAIN003 的有限基底高层限制候选，以及 B 的奇异开弧扩大。请按原 S、同 source、同 mu 明确列出有限层正规混合、有限层奇异混合、finite-base 高层、坐标无穷加权尾四类；判断已支付事实之间是否真有新的连接能排除本轮指定正原 mu 类。若有具体可计算机制，直接做，不等网页公式；若没有，要准确说明哪一条实际 implication 卡住，不把对 log lift/Poisson/矩阵/Green 的重命名当攻击，也不仅写“还需要一个定理”。你的 MAIN003 两次全源攻击和前两子回合须完整保留去留理由。无需再制造一个没有实质输入的路线。

可重点审视以下界限而不预设结果：有限基底内 R 有界只把 renormalized f_t(y) 支持推向无穷，并不能排除有限层的正 mu；无穷增长给 n 的下界不能用作尾上界；Re A 的一般 defect 可能为零，不能把 corner-only 的 D=2g(z0)>0 用到已有 mixed 情形。任何合流必须同时保存原 q、固定单位平面、两相、完整 J/E/Ec/log/源余项、实际整数、全共振及隐藏流体。ph 体强迫不删，外壁内部零支不替代内环域场，不做辅助照明或物理匹配。

在 results/R008_MAIN/ 新增 PERSONAL_SYNTHESIS_004.md、CURRENT_MATHEMATICAL_DECISION_004.md、RESULT_004.md、READ_LEDGER_004、DEPENDENCIES_004、STATE_DELTA_004、图和校验；不要修改或回填旧正文/首报。分别报告准确已证或作者候选/审查范围、M/N2/X2/原题、最强新增式、第一未证步骤、单一下一决定。若建议准确冻结本轮，须基于已做的实质攻击和仍无可执行连接，而不是角色结束、额度或时长；若有成熟完整 M/N2 候选，先交外层安排两份新非作者全链重建。没有完整原题 blueprint 不提交整题服务。

如建议冻结且新限定检查尚在途，当前仍只是 CHECKPOINT；实际收尾由外层在回读和所有自有任务处置后执行，不允许在本子回合操作Goal或延长时钟。原 R005 C 保留原范围；不自动启动下一轮。
'''
p=ROOT/'input/prompts'/f'{stage}.md';assert not p.exists();p.write_text(prompt,encoding='utf-8')
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stage':stage,'role':'main','main_session':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','prompt_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'prompt_bytes':p.stat().st_size,'coordinator_inputs':copied,'not_dispatched_by_this_script':True,'same_clock':True}
(R/'MAIN_SYNTHESIS_PREPARATION_004.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(record,ensure_ascii=False))
