from pathlib import Path
import json, os, subprocess
from datetime import datetime, timezone
root=Path.cwd()
now=datetime.now(timezone.utc).isoformat()
def prepend(path,text):
 p=Path(path);p.write_text(text+"\n---\n\n"+p.read_text())
def append(path,text):
 with Path(path).open("a") as f:f.write("\n\n"+text+"\n")
roles=[
("stage11a","worker",1675817,42,"A42_ACTUAL_EXPOSED_WALL_RESPONSE.md","同一seed的普通暴露实壁响应、全Schur反馈与实际目标费用","2026-10-22T07:04:08Z"),
("stage11n","worker",1680133,43,"N43_WHOLE_ACTUAL_COST_GATE.md","N41完整实际尾部必要费用的唯一原生gate","2026-10-22T07:10:32Z"),
("stage11r2a","worker",1668281,16,"R2A16_ACTUAL_UNIFORM_LOCAL_GEVREY_INPUT.md","Murthy局部Dirichlet来源到真实moving Gevrey完整输入","2026-10-22T06:50:15Z"),
("stage11r2b","worker",1683420,34,"R2B34_SAME_BODY_EXPOSED_ZERO_PROBE.md","仅重调一已有行的同体小残差与暴露q横截零点","2026-10-22T07:13:00Z"),
("sub62","native_helper",1685876,None,"HELPER_WALL_SPECIFIC_SAFETY_BUDGET.md","分清外壁/局部内壁几何安全半径与真实共振逆费用","2026-10-22T07:16:12Z"),
("sub63","native_helper",1680147,None,"HELPER_JOINT_DESIGN_QUADRATURE_COST.md","联合有限设计/孔径的精确cubature来源与费用可行性","2026-10-22T07:10:32Z")]
active=[]
for name,typ,pid,rnd,task,q,started in roles:
 ch=subprocess.run(["pgrep","-P",str(pid)],capture_output=True,text=True).stdout.split()
 model=[]
 for c in ch:
  s=subprocess.run(["ps","-p",c,"-o","args="],capture_output=True,text=True).stdout
  if "codex" in s:model.append(int(c))
 if model:
  active.append(dict(role=name,type=typ,pid=pid,model_child_pids=model,alive=True,round=rnd,task="tasks/focus-review-1200-20261022/"+task,question=q,started_utc=started,native_assign_cmp_confirmed=typ=="worker"))
statepath=Path("control/replenish6-20261022/STATE.json")
state=json.loads(statepath.read_text())
state.update(observed_at_utc=now,actual_running_research_count=len(active),active_roles=active,latest_accepted_fact="be009316fe50f7a8",variation_reason="a41/r2b33/n42/sub61/sub62/sub63 complete returns consumed; useful successors actually dispatched individually. New tasks, not old-report recovery.",active_verifier_count=None,active_verifier_pids=[],verifier_status="A41 whole seed accepted and released. N43 owns sole N41 whole gate; separate actual verifier liveness not inferred from service status.",next_control_utc="2026-10-22T07:45:31Z",next_focused_review_utc="2026-10-22T07:45:31Z or earlier decisive return",next_macro_utc="2026-10-22T10:15:31Z")
state["completed_since_initial_dispatch"] += [
dict(role="a41",report="worker_report/stage11a/20261022T065555Z.md",status="whole accepted be009316fe50f7a8; main complete S/terminal/report read and exact S/P binding"),
dict(role="r2b33",report="worker_report/stage11r2b/20261022T064505Z.md",status="AUTHOR d6fff0c4df14375b; complete independent no substantive gap, not native"),
dict(role="n42",report="worker_report/stage11n/20261022T070023Z.md",status="bounded failure a9949c56111e73c0: actual phase Gram value undecided"),
dict(role="sub61",status="complete exposed-zero source-transfer card, mainfullyread; new proof probe r2b34"),
dict(role="sub63",status="complete N41 whole no-gap advice mainfullyread; now joint-design source screen"),
dict(role="sub62",status="complete scalar whole no-gap advice mainfullyread; now wall-specific assumption audit")]
statepath.write_text(json.dumps(state,ensure_ascii=False,indent=2)+"\n")
append("expert_guidance/INSTRUCTIONS.md","## 2026-10-22 07:08 UTC · main-session dialogue / ops转达状态问答\n\n用户逐字：\n> 看看高强度攻坚后的最新进展，同体环面种子的审核结果出来了吗？整张零边界闭合有没有实质突破？\n\n解释：状态问答，非策略变化。按当前已授权研究继续，不为回答另开proof/gate/upload；报告 human_report/HIGH_INTENSITY_PROGRESS_20261022_1508.md。")
top="""# 当前07:15控制：同体seed已接受，失败组合止损，改核暴露控制的实际输入

be009316fe50f7a8整个同体环面seed已correct/0/0，main完整S/terminal/065555自然报告读及fresh全S/P绑定（仅各末LF差）完成。新增的是原单位p、同一正h合法CB、固定完整复collar/FF4任意小残差和同体埋藏cap实际q横截零点；不是第二零壁。固定设计后Q_m+E_m(h)、reach>=c_mh²/k，没有共同误差/费用/几何预算。main未声称亲读整个新P。第34关键定理纳入新事件checkpoint，旧AUTHOR页眉不撤销native事实。

N41作者8a60d5bf823868e5全对象获独立no-gap意见，main全卡读：固定m埋藏cap-only实际tail与t_h²费用机制仍仅AUTHOR，n43拥有唯一完整gate；不能扩大到外壁或普通内壁。N42自然070023完整报告已读，a9949c56111e73c0只得真实phase Gram等价判据、passivity积分抵消，实际非零/零仍未判；该具体probe停止，重开须actual finite-source minor/可解证书，而非同一公式。N41 d_m不沿用到外壁校正后。

r2b33作者d6fff0c4df14375b完整报告和sub62 whole no-gap意见全main读：给定实际强collar e，小外移t约e使scalar价格和强target均O(e)，但无收缩；canonical留O(t)，constant修正大体撤销位移。暂不gate，不把O(e)常数假成<1。Murthy primary到actual movingGevrey完整输入仍r2a16在途，非已有定理。旧弱误差/三球链/代数高CS组合保持parked。

**全路线配置与理由。** 严格原题反例按人类优先继续；modest but real已验seed与固定profile响应输入，原题精确闭合仍lack of progress。原N/X证明、强解析known-side、C043/C137容量源预算等按focus停放，数学信用不变；R019双壁inverse/同plane远照射/jointdegree保留准确原审范围。不能把局部正面变成CB终点。
- a42：普通暴露housing实壁的全实际响应/Schur反馈和actualtarget费用；这是N41未测试的通道。
- r2b34：sub61新源卡给具体一已有row双实反馈，检验sameD小残差+EXPOSED横截qzero，不添腔/模态/端口；与a42非重复。需支付真实背景phase、曲环面完整核、同根q收敛与全误差。
- r2a16：独立moving localGevrey PDE有新primary，保留有价值在途，不把局部regularity当逆。
- n43：新完整N41必要费用保护停止判断的唯一gate；非状态问答引发，不再重审seed/N37/A36。
- sub63：仅源依据筛查联合m,h cubature/packing/conditioning费用是否有新可用输入，不授权加ports或数值scan。
- sub62：逐壁安全预算审计。outerB自身fixedgap/半径不自动受inner h²限制；局部支撑可能不同，但actualresonantinverse/retuning代价不得抹去。仅核既有充分条件和真正必要条件，不预设成功。

原12:00、14:15、N41/N42具体止损已落实；这是有新物理入口的有界probe，不延长旧cap-only消费者。r2b34若只剩假设SC、a42只得形导等价式、Gevrey只重命名PDE假设、jointdesign没有实际rates，就停具体probe，不无限附加条件模块。07:15控制已做，下一07:45:31UTC、macro10:15:31UTC不变；自然返回先判。当前真实liveness见STATE，不以派工数量计数学进展。
"""
prepend("ROUTES.md",top)
prepend("expert_guidance/GUIDANCE.md","""# 当前状态与07:08人类问答（不改方向）

用户逐字：“看看高强度攻坚后的最新进展，同体环面种子的审核结果出来了吗？整张零边界闭合有没有实质突破？”已append-only登记，是状态问答；不为问答另开proof/gate/upload。当前已授权高强度原题反例、动态约六、原模型账号/单gate/2D停止继续。

07:15控制以新seed accepted be009316fe50f7a8为准，旧AUTHOR状态只作冻结历史。N41完整独立读后n43唯一gate，N42实际phase未判已结束；r2b33相对scalar作者whole no-gap不当接受/收缩。a42普通暴露壁响应、r2b34一已有行同体暴露zero、r2a16 movingGevrey与sub62逐壁安全预算/sub63联合design源筛查实际接续，完整任务边界见ROUTES顶及STATE。已有6角色中的自然返回及时替换，不凑同义任务。

原组合止损已触发并执行，不等于放弃原题：小残差+方向响应+closure不能自动得到exactpair。下一原control07:45:31UTC、macro10:15:31UTC；有实质返回提前比较。状态报告human_report/HIGH_INTENSITY_PROGRESS_20261022_1508.md。""")
progress="""# 高强度攻坚后的三维进展
更新：2026-10-22 香港15:18；原题严格反例仍未得到。

**同体环面种子已整包通过审核；整张零边界尚未闭合。** 新事实为 be009316fe50f7a8，实际run20261022T063830Z_9024d680f972，correct／0 critical／0 gaps，香港14:51:58返回。main已读完整陈述、实际终态、完整自然报告，并新鲜绑定全部S/P；没有把助手意见当接受。

新增的已证输入是：预先固定原k,d及系数一平面波，在同一个实际有限、合法CB体D_h上，同时取得固定环面B的完整复场逼近和真实法导q的横截零点／正相位环带。B的主半径32/k、次半径8/k，内housing位于U_B的完整延拓薄层；它不属于本项目已排除的球／椭球已知侧类，但这不表示它不受任何唯一性定理约束。实际零点在保护的腔内壁片，不能称为暴露外壁零点。

量词是“每个精度ε，先选有限设计m，再选同一个充分小的正h”。固定完整复collar与全复FF4误差≤Q_m+E_m(h)，Q_m可先做小、每固定m有E_m(h)→0；外间距≥固定δ，管径≥c_mh/k、完整法向管状半径≥c_mh²/k。归一化t_hq在两个固定保护图中C¹趋a_m(s₁+is₂)，t_h=h³e^(−μ/h)，给实际横截余量及非零环带。设计常数会随精度改变；没有误差对几何安全域、内体逆费用的联合速率。h=0的封闭腔极限不是合法CB终点。因此它支付了过去“近似体与q零点体不同”的缺口，未支付精确第二零壁。

现有三个闭合缺口的状态如下：

| 缺口 | 真正新增及状态 | 仍未支付 |
|---|---|---|
| 实际残差可修正 | 已验A36给唯一实通量余核／像闭包；已验修订N37给固定体、固定profile的完整双向物理响应；新seed使它们可在同一体上讨论 | exact range及对实际残差的有费用控制。像闭包不等于精确逆 |
| 同设计控制代价 | N41作者整包给固定m、仅埋藏cap-r时，全三共振列外的实际目标距离d_m>0，而该通道余项≤C_mt_h²||r||H½，故要求至少c_mh⁻⁶e^(2μ/h)的profile代价。完整独立读未发现实质缺口，n43在做唯一whole gate，当前不报接受 | 不能推广到实外壁／普通全内壁，更不等于原题不可能。N42加入外壁后，实际phase Gram是否正仍未判；旧d_m不能沿用 |
| 精确非线性终点 | 相对标量稿d6fff0c4df14375b及whole独立意见支持：给定强collar误差e，以t约e外移可使标量价格和完整强目标O(e)。仍是作者候选 | O(e)系数未小于1；canonical修正可留O(t)，常数修正大体撤销准备外移。无可累计迭代、全局度数／不塌缩存在证书或第二整壁 |

正则性方面，新的Murthy局部Dirichlet原文支持一个不同于旧形式参数法的真实moving Gevrey输入探针，r2a16尚在研究。已有L²伴随选择改善了控制选择，但没有克服同一弱误差的传播费用；辅助孔口域扰动估计也没有给实际同根cell误差率。不能把来源找到或任务启动写成定理。

**止损已执行。** 旧弱误差＋传播链＋高阶自映射组合，以及冻结m后仅缩h、仅用埋藏cap修正的直接方案已停；N42停在具体未决相位量，没有用等价重述续轮。保留原题反例主攻，当前新问题改变真实输入通道：a42核普通暴露实壁响应，r2b34用一个已有行的完整反馈检验同体暴露q零点；它们尚未有新证明交付。Rethlas C093—C095的完整双壁逆、同一原平面波有限远照射和联合度数成功继续保留，其特殊逆与断连拓扑不能自动移用；C127、C043/C137的原响应／原源预算也保持准确信用。

最新实际分工由下面实态表给出。sub61来源卡和sub62相对标量整读均已完成且被main全读；不再计live。六个当前任务并不是六项数学突破。
"""
table="\n| 当前实际角色 | 问题 | round |\n|---|---|---|\n"+"".join("| "+x["role"]+" | "+x["question"]+" | "+str(x["round"] or "native sub")+" |\n" for x in active)
progress += table+"\n实态核对UTC "+now+"："+str(len(active))+" 个实际研究父进程及模型子进程。n43唯一审核授权不等于其结论已接受。外壁自身安全半径与内体细管h²不能混为一个必要条件，sub62正在逐项核对；内体共振逆费用仍须独立支付。下一既有控制香港15:45:31，宏审18:15:31，关键返回提前处理。二维保持暂停；本答复未新增证明、重复gate或上传。\n\n证据：[seed完整自然报告](../worker_report/stage11a/20261022T065555Z.md)、[main原生绑定](../control/focus-review-1200-20261022/SAME_BODY_SEED_ACCEPTED_MAIN_BINDING.json)、[N41完整报告](../worker_report/stage11n/20261022T063449Z.md)、[N42完整失败报告](../worker_report/stage11n/20261022T070023Z.md)、[相对标量报告](../worker_report/stage11r2b/20261022T064505Z.md)、[标量整篇独立阅读](../control/focus-review-1200-20261022/RELATIVE_SCALAR_WHOLE_INDEPENDENT_READ.md)、[当前实际状态](../control/replenish6-20261022/STATE.json)。\n"
Path("human_report/HIGH_INTENSITY_PROGRESS_20261022_1508.md").write_text(progress)
ack="""# 高强度攻坚执行回执
用户逐字：“我建议现在进入高强度攻坚。”START_HERE/POLICY/USER_REQUEST已全文读，INSTRUCTIONS原话保留，GUIDANCE/ROUTES已更新。当前约六实际研究的动态授权、严格原题反例、模型账号和单gate不变；二维停止。
\n最新观测UTC """+now+"：**"+str(len(active))+"个实际研究角色**，逐个父进程/模型子进程核对见STATE。\n"+table+"""
n41完整报告门禁已经正常收束，main全读后n42新任务实际生效；n42再自然交完整失败报告，未重复旧攻坚，现n43仅对全N41必要费用候选进行唯一gate。a41整包seed accepted be009、main新鲜绑定后，a42新普通暴露响应已assign/cmp/start。r2b33完整报告及sub62 whole意见被消费，sub61具体新来源卡进入r2b34新TASK，07:13实际开始；不是恢复报告或跑满旧超时。r2a16原有价值工作保留。helper由native pharos sub分别启动，结束者不计live。
\n新实际seed是已验输入，N41/scalar意见非接受、所有新probe非成果。固定m埋藏cap-only消费者、N42只等价phase的当前probe及旧弱传播组合已经止损，不扩端口掩盖失败。具体历史复用、独立缺口与兄弟边界在各完整TASK；Rethlas历史不整库重证。
\n07:15控制已完成；下一07:45:31UTC／香港15:45:31，macro10:15:31UTC／18:15:31；原12:00、14:15及自然失败锚不顺延。最新可对外数学说明：[高强度进展](HIGH_INTENSITY_PROGRESS_20261022_1508.md)。Goal active，未上传、未改另一项目。N43 gate是完整新承重数学结果的必要正确性环节，不为本回执或状态问答追加。
"""
Path("human_report/HIGH_INTENSITY_ACK_20261022.md").write_text(ack)
append("human_report/REPLENISH_SIX_ACK_20261022.md","## 07:15控制与自然接续\n\n"+ack)
prepend("human_report/A36_AND_THREE_GAPS_20261022_1329.md","更新至香港15:18：same-body seed已whole accepted be009316fe50f7a8（correct0/0），旧文seed pending仅历史。N42完整返回未决phase，N41/scalar whole独立no-gap仍非接受。最新全状态见[高强度进展](HIGH_INTENSITY_PROGRESS_20261022_1508.md)。")
beat="""# 07:15:31 UTC control（实际完成时间见CLOCK_STATE）
读取固定原题/currentGUIDANCE、当前路线全组合、fresh seed事实/完整terminal与自然report、GM新返回、实际worker/模型子进程及verify服务。main全读N42/r2b33完整报告、N41 whole意见、scalar whole意见、sub61 exposed source卡。旧N/X/强解析/容量原源、R019jointdegree与全部停放条件保留，未因当前C焦点遗忘。
\n判断与动作：同体seed已验为modest but real输入，精确pair仍缺actualresidual exactrange/可支付费用/非线性终点。N42只判据未付actualGram按约止；N41在完整独立读后作唯一wholegate，尚非fact。相对scalar只O(e)不收缩。普通exposedchannel和一已有row sourceprobe有新的物理入口而非缩h重试，分别a42/r2b34。r2a16新primary输入保留；sub63 jointdesign source、sub62 wall-specific安全预算真实新问题。每工人旧完整报告先读，新TASK单assign/cmp/start；开始新round后graceful只限自然报告边界，未force。六actual见STATE。
\n全局决定：没有改变人类反例主线；具体失败组合已止损，新probe不当成果。不额外恢复一般证明/二维，不增加模型预算、上传或Goal。下一control07:45:31UTC、macro10:15:31UTC不重置。新seed接受是事件checkpoint触发，完整继承34关键项。
"""
Path("control/launch-20261021/CONTROL_BEAT_0715.md").write_text(beat)
clockp=Path("control/launch-20261021/CLOCK_STATE.json");c=json.loads(clockp.read_text());c.update(last_control_boundary_utc="2026-10-22T07:15:31Z",next_control_utc="2026-10-22T07:45:31Z",last_control_completed_utc=now,last_control_record="control/launch-20261021/CONTROL_BEAT_0715.md",next_focus_review_utc="2026-10-22T07:45:31Z");clockp.write_text(json.dumps(c,ensure_ascii=False,indent=2)+"\n")
print(json.dumps({"observed":now,"actual_research":len(active),"roles":[x["role"] for x in active],"report_written":"human_report/HIGH_INTENSITY_PROGRESS_20261022_1508.md"},ensure_ascii=False))

