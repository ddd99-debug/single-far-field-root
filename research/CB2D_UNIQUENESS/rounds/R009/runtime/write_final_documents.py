from pathlib import Path
import json, hashlib, datetime

ROOT=Path(__file__).resolve().parents[1]
assert (ROOT/'results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md').is_file()
texts={
'REPORT.md': r'''# CB2D-R009 — 最终数学报告

2026-10-19。结果为 **CHECKPOINT / D**：本轮得到并检查了限定的完整源运输关系、单源矩测试极限及失败机制；没有排除新的实际到达类，没有取得 T/S/I 级结论。**M、一般 N2、X2 和原二维完整复远场唯一性均未证明。** 这不是完整分支验收，也不宣称原题为物理反例或世界未解问题。

固定任务提交 `73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0`，数学恢复基线 `a1d964c5e2ee721773036874f0d5c653997bcc5d`。原任务三文件及 manifest、用户原文、原 problem、原 native main 和 Goal 已按真实字节/接口绑定。唯一 activation 为 `CB2D-R009-20261019T044601Z-54288054`；T0 为 `2026-10-19T04:46:01.745453Z`，原六小时 HARD_END 为 `2026-10-19T10:46:01.745453Z`（香港时间 18:46:01）。没有恢复 R008 时窗或设置额度消耗目标。身份、原返回和时钟在 `runtime/`；实际控制完成情况另见 [CONTROL_CLOSEOUT.md](CONTROL_CLOSEOUT.md)，不能由本报告的数学结论代替暂停凭据。

## 1. 最强新增关系及实际对象

工作对象始终是原嵌套反证设定下，由真实外壁零芽确定的同一正规化 S；所有密度来自原固定单位平面波及真实两壁。对所选有限合法路径 alpha，从物理外壁基点到 S 上的指定根 s，交换共轭为 sigma，取实际路径

\[
\delta=(\sigma\alpha)^{-1}*\alpha.
\]

完整对数提升与两个实际端点截面给出目标物理对数，而非任选参考层。对两个相位分别有

\[
H_{\alpha,\epsilon}(X)
=\int_\delta J_X(u_\epsilon)_z\,dz
=u_\epsilon^{\mathrm{phys}}(X).
\]

这个等式是指定物理芽及其合法有限继续的等式。R007 已支付的正规 Delta 非零实际 collar 允许在一个固定紧子弧、固定横截路径族上取源面极限；没有扩张到任意到达路径、全部根、全环域单值 H2 或全部原 mu。完整源核的正则余项、两端半跳跃和实际整数全部保留。

MAIN004 将 A 的完整核加权式 W 与 B 的完整核导数式 D 在同一对象上比较，得到

\[
D_\epsilon-W_\epsilon=2u_\epsilon^{\mathrm{phys}},\qquad
h_\epsilon=P_\epsilon+u_\epsilon^{\mathrm{phys}}+W_\epsilon
=P_\epsilon-u_\epsilon^{\mathrm{phys}}+D_\epsilon.
\]

这里 W、D 是对原实际密度积分之后的源量，不是对任意自由密度成立的逐核等式。在物理零壁上 W=D；不能把这条边界相等无条件推广到邻域。单独物理外壁圈仍有导数式减加权式为 `i B_+`，只在匹配的反射差中相消。

因此在所选原内壁子弧上虽有 H=0，校正后的真实迹仍是

\[
g_\epsilon=P_\epsilon+W_\epsilon
             =P_\epsilon+D_\epsilon.
\]

**没有证明 g=0。** 两种源表示相等没有把残余删去。相位、两端原 p 的不同值、移动端点、源切口和根返回条件都在完整正文中。

第二个成熟 D 对象是原物理外壁的单源矩测试。固定原 k 与原 q，仅以数学试验函数 `g_N=chi exp(iNs)` 作用于完整 Hankel 核；没有求解新入射的物理散射。对原两壁形成的单源矩核 K_epsilon，有

\[
N^2\iint g_N(x)\overline{g_N(y)}K_\epsilon(x,y)\,ds_x\,ds_y
\longrightarrow-\frac14\int_{\Gamma_+}f_{\epsilon,+}|\chi|^2\,ds.
\]

可在原非零外壁密度附近选定实 cutoff 使右侧非零。完整 Hankel 正则余项、二阶弱导数及全壁误差由新 R1 定向重建。该命题诊断了“原等数据自动迫此单源矩为零”的缺口；它没有证明 N2 实例存在，也不构成物理反例。现有 Green/源配对保留两个独立源变量，尚无合法桥将它们收缩成这个单源矩。

## 2. 已实际完成的不同攻击与去留

第一阶段直接代入原单位平面、原两壁和完整共振源：限定混合端点与切口、齐次迹的全部共振核、固定源 resolvent 的完整 Gram、真实比较域的谱与能量，以及实际圆场对候选增长下界的检验。结果分别保留了非零体强迫、共同辐射量或未定号交叉项；没有源矛盾。圆场使用原单位平面，只反检验候选下界，不是等数据障碍对。

第二阶段进行了实质不同的非局部 Cauchy 修正、曲率/薄管强迫计算、完整乘积体项和共端点源预算。主控另推导上述实际单源矩极限；抽象单列配置只否定候选算子引理，没有被当作原物理实例。两壁全核计算中的相消被明确保存，没有将相同共同量改名为新约束。

第三阶段把同一 S 的实际反射路径接回物理芽，继而以三份完整源表达、同根周期、不同根移动开路径和分片 Green 作交叉合流。若界面法向为 L 到 R，跳取 L−R，必须保留

\[
\int_{\Gamma_-}f_b g_\epsilon\,ds
=C_{b\epsilon}
+\sum_{\mathcal C}\int_{\mathcal C}
 (j\partial_n u_b-u_b\partial_n j)\,ds
+\mathcal E_{\rm artificial}
+\sum_r\int_{\Omega_r}u_b(\Delta+k^2)h_r.
\]

该式以实际合法分片及壁覆盖为前提；自交路径管不能自动当作单值域。MAIN004 明确了 MAIN003 原来未指定的跳向，旧稿保留。对同根圈，完整源配对回到已有齐次迹 annihilator；对不同根，壁迹变化由界面、移动端点和人工边界补回。即使额外赠予全环域单值继续，也只得到原源与校正量 I 的配对为零；完整迹 g 的配对仍等于原光学量 C，不是零。这仍不推出 g 点态为零。这是实际再攻击后的失败式，不是单纯宣布“需要新定理”。

主控亲自完成上述跨稿计算，随后全文读取真实后到首报，裁决见 [MAIN005](results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md)。唯一去留决定是将这条反射运输排除路线冻结为 D 级 CHECKPOINT；没有用作者返回、审查结束、文件数、memory 失败或时长作为独立数学停止理由，也没有证明其他方法不可能。

## 3. 检查覆盖与剩余义务

三次定向检查作用于不同对象：C 检查 A001 的限定端点关系；新 R1 重建单源矩极限；新 R2 重建指定根/横截路径族的运输关系。均为 **AUDIT_FINDING_ONLY**。新增补证明、不同根补充及非横截路径反检验不自动获得第二次独立验收。完整版本、首报哈希、作者与检查者新增边界见 [REVIEW_SCOPE.md](REVIEW_SCOPE.md) 和 [PROOF_INVENTORY.md](PROOF_INVENTORY.md)。没有把两份不同局部报告拼成完整分支的双重审查。

第一未证步骤仍是：原固定单位平面、两完整实际源及同 S 全历史，对已明确的校正迹与路径差给出**超出自动两壁预算**的限制，并由此与实际有限层 collar 不相容。现有计算没有给出该限制，也没有排除该类正原 mu 质量。

| 项目 | 准确状态 |
|---|---|
| 新排除的实际到达类 | 0 |
| 有限层正规 Delta 非零 collar | 未排除；若存在，R008 的原 mu 条件正下界保留 |
| 奇异、非正规、非孤立混合到达 | 无一般新排除 |
| R005 C | 仅保留原同源、同 S、同原 mu 的正 Mixed 结论及审查范围；不说全部 corner 质量为零 |
| R008 两项限定结论 | 有界基底 R 界、whole-open P_hist=0 继续均保持原范围；不升级 proper、全局有限根或零混合质量 |
| M / 一般 N2 | UNPROVED |
| X2 / 原题 | UNPROVED；本轮比较域机制未闭合，隐藏流体两场未识别 |

逐类状态见 [CASE_COVERAGE.md](CASE_COVERAGE.md)，任务落实见 [TASK_RESULT_MAP.md](TASK_RESULT_MAP.md)。没有完整原题 blueprint，未调用整题 Rethlas/Lean 验证，也没有形式化通过声明。

## 4. 交付、运行与持久化

所有新增仅位于 R009；独立分支 `root/cb2d-r009-20261019`、单写者固定提交与逐文件远端原字节回读见 `delivery/`。输入、可见原提示词、传输比对、生命周期、失败和依赖保留；hash 与远端回读不等于数学验收。保护范围以实际 R009 入口快照核查，旧轮、recovery 和他项未作修复或改写。

原 main、problem、Goal 没有替换。请求及观察到的模型上下文是既有 Astra/ultra；后端权重 UNKNOWN。原生环境版本差异、verifier 连接失败及 memory 边界见 [EXECUTION_ENVIRONMENT.md](EXECUTION_ENVIRONMENT.md)。R008 最终 native memory 追加仍缺失；本轮 MAIN/A/B 初次持久化和 MAIN 原生检索的自动审批拒绝均保留，没有换模型或通道绕过。文件交付不代表这些持久化成功。

本轮收束后不自动 R010，不补时研究。控制的真实暂停/读回与自有进程状态以独立收尾凭据和最终控制文件为准。

本报告配对措辞的增量更正见 [REPORT_SCOPE_NOTE_001.md](REPORT_SCOPE_NOTE_001.md)；冻结主控正文和首报均未改。
''',
'RESUME.md': r'''# R009 准确断点与唯一决定

本轮数学为 CHECKPOINT / D；新排除实际到达类数为零。M、一般 N2、X2、原题均未证明。不要把本文件作为自动续研指令，不自动 R010。

先读 REPORT、PROOF_INVENTORY、REVIEW_SCOPE、CASE_COVERAGE 和原 main 的冻结 MAIN005 最终裁决。当前采用原 fixed task `73ead2a2bb2603e27903e5c0a59ccc0a4a8166c0` 与数学基线 `a1d964c5e2ee721773036874f0d5c653997bcc5d`。旧 R008 native memory 仍滞后，以固定正文及准确裁决恢复；不重试被拒操作、不换通道或补造记录。

## 唯一下一决定

冻结本轮反射运输源排除路线，不继续把同一预算重写成新约束。此决定基于完整源差、实际圈、不同根移动路径和分片预算的已完成再计算：它们都与原两壁条件相容。没有把局部成熟对象或审查返回当作整轮数学终点的独立理由，也没有证明其他完整 M/N2 机制不存在。

## 可直接定位的最强关系

- MAIN004：完整加权源 W 和导数源 D 之差为 `2 u_phys`，故 `h=P+u_phys+W=P-u_phys+D`；物理内壁迹为 `g=P+W=P+D`，未证零。单外壁圈差为 `i B_+`，不是任意周期为零。
- B003 / 新 R2：原 S 的指定有限路径与实际对数提升给 `H_delta=u_phys`，固定正规横截族可取完整源面极限。不是任意路径、全部根或全环域单值继续。
- MAIN002 / 新 R1：完整 Hankel 单源矩的实际外壁高频数学测试极限非零。现有源配对仍是双源变量，未有合法收缩桥使该单源矩被迫为零。
- MAIN004：分片 Green 的值跳、正常跳、人工边界和体强迫全部保留。若跳 L−R，界面项为 `j ∂n u − u ∂n j`。同根周期给已有 annihilator；不同根变化由完整预算补偿。

第一开放箭头：从原固定单位平面、原两壁完整源和同 S 全历史获得超出上述自动预算的实际约束，再与该 collar 不相容。现有推导尚无此箭头，不把“需要新源排除”本身登记为已证结果。

## 读取与审查边界

需要继续数学时，按任务实际需要完整读取相应冻结正文及准确首报；不要让所有角色重新遍读九轮。R1 只覆盖单源矩对象；R2 只覆盖固定分支/横截族运输。检查者新增重建细节、不同根补充和非横截路径测试未另获独立审查。MAIN004、MAIN005 的新合流不是第三份非作者审查。

R005 C 仍是同 q/S/原 mu 的正 Mixed 条件结论。R008 有界基底 R 不是 proper 或全局有限根；whole-open P_hist=0 不能改成正测零集；条件正 mu 下界不能由扩张 S、Poisson 运输或换退出域消掉。全部共振核、完整两相、实际层、源余项与隐藏流体继续保留。

## 控制断点

原 main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`、problem `cb2d/CB2D-R001-20261016`、Goal `01a142a2-c65a-7932-8fcb-cc05c5f7674b`。本轮 activation `CB2D-R009-20261019T044601Z-54288054` 的 T0/HARD_END 不可重置或续用为新时窗。真实最终状态见 CONTROL_CLOSEOUT 及其原始回执，不从本说明假定已暂停。

无自动新 Goal/main、无自动 R010、无三维/Pharos 恢复。若未来得到新用户授权，须先核实真实绑定与状态；本轮已经结束的时间不补回。
'''
}
for name,body in texts.items():
    p=ROOT/name
    with p.open('x',encoding='utf-8',newline='\n') as f:f.write(body)
print(json.dumps({'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'documents':[{'path':n,'sha256':hashlib.sha256((ROOT/n).read_bytes()).hexdigest(),'bytes':(ROOT/n).stat().st_size} for n in texts]}))
