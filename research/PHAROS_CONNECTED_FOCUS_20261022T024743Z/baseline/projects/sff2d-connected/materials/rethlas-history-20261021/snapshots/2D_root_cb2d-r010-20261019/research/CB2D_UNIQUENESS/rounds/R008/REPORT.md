# CB2D-R008：限定数学结果与终轮判断

2026-10-19。终轮数学状态：**CHECKPOINT；完整 M、一般 N2、X2 与原题均未证明。**
本报告采用同一原生 main 的真实后到审查裁决，详见
[MAIN005](results/frozen/MAIN_005/FINAL_MATHEMATICAL_ADJUDICATION_005.md)及其精确 claim ledger。
限定审查等级为 **AUDIT_FINDING_ONLY**，不是整题 Rethlas 或 Lean 验收。

## 绑定与本轮范围

- 数学基线：`0f0373ac5c6011950026b861ad393df52f81283c`。
- 原 problem：`cb2d/CB2D-R001-20261016`；原 native main：`01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`。
- 同一 Goal：`01a142a2-c65a-7932-8fcb-cc05c5f7674b`；activation：`CB2D-R008-20261019T012024Z-5719b519`。
- 唯一 T0：2026-10-19 01:20:24.343136Z；原六小时截止：07:20:24.343136Z（北京时间15:20:24）。误停后的恢复没有补时。
- 本轮采用的完整原文在 [NEXT_TASK](input/NEXT_TASK.md)，SHA256 `86f76aeee031a9534bd06348b5fb2a6b1bb2206afa83d6209d597fa2d1d75bac`。原文最初没有网页副本；本地固定后才发布并按提交回读。

始终保持原固定 k,d、单位平面波、原 q、两个相位、全部真实原壁、完整 E/Ec/J/log 与正则余项、实际层数、共振核和隐藏流体。仅做 UNIQUENESS_ONLY；没有辅助入射的物理散射/匹配或自由密度优化。

## 最强新增关系

在假设存在原严格嵌套同数据对的反证设定下，对其**同一实际 S 和规范 R**，
\[
\forall B\ge0,\ B<\infty\quad\exists C_B<\infty:\qquad
\max(|z(s)|,|w(s)|)\le B\Longrightarrow |R(s)|\le C_B\quad(s\in S).
\]
常数可依赖原对、k,d,B；这不是坐标投影 proper、全局有限层数或几何间的一致界。
因此，对原 good-arrival 测度和原
\(y=\operatorname{Im}R_b\)，
\[
\lim_{t\to\infty}\int_{\max(|z_b|,|w_b|)\le B}
\frac{t y^2}{t^2+y^2}\,d\mu=0.
\]
作者链是 [A004](results/frozen/A_RESUME_003/A004_FULL_DERIVATION.md)、
[MAIN003](results/frozen/MAIN_003/PERSONAL_DERIVATION_003.md)及其
[实际后到补充](results/frozen/MAIN_003/LATE_INPUT_ADJUDICATION_003.md)。
C 的新报告检查正规有限角点链；R1 的新独立重建检查整个有限基底链及原 arrival 的 B+1 传递，均只在准确范围内未发现断裂。critical 集离散性复用并重建旧前件，不登记为新定理。

在已有实际 regular mixed collar、整个开区间的完整两相零式、固定 END/实际整数及 qAvρ 非零条件下，对整个开区间 P=0，B 的新全矩阵历史系统支付了条件继续，去掉旧版本额外的整个开区间 Delta=0/相位条件；旧二阶端点恒等式本身不是本轮新发现。
R2 从完整源、两行矩阵、实际开弧匹配和正侧反射重建该链，未发现限定链断裂。一般可测奇异到达集合不因此包含开区间或获得唯一性。

## 原测度上的结果与未完成项

| 实际对象 | 本轮可用范围 | 仍未支付 |
|---|---|---|
| 有限层、Delta 非零的实际混合 collar | MAIN001 的条件正原 mu 下界经两份独立限定检查；局部继续保留原 S/R/整数 | 完整固定源是否排除此 collar；不能用继续宣称零质量 |
| 整个开区间 P=0 | B002 全状态历史、密度及两相的条件继续；R2 限定检查 | 一般奇异/非正规正质量到达；可测集到开弧转换 |
| 有限基底高层，含临界角点 | 上述规范 R 有界与有限基底加权尾趋零 | 普通角点质量为零未证明；有限层 mixed 未排除 |
| 坐标无穷与加权尾 | 已计算完整源增长与真实环域割线项 | 无穷加权尾上界未证明，更不能替代普通混合质量排除 |
| R005 C | 同源、同 S、同原 mu 的条件正 Mixed 质量，严格保留原审查范围 | 本轮不重审其十九前件，不把 C 读成全部角点质量为零 |
| M / 一般 N2 | UNPROVED | 残存实际正 Mixed 见证尚未与完整原源矛盾 |
| X2 | UNPROVED | C 的物理域尝试是作者研究；没有完整分支排除 |
| 原 CB2D 题 | UNPROVED | 无完整 blueprint，未提交整题服务或 Lean |

MAIN001 给的是对**已支付实际 collar**的正下界，
\[
\mu(K_I)\ge\frac{1-|f(u_*)|}{1+|f(u_*)|}\,\omega_V^{u_*}(I_0)>0.
\]
它不证明 collar 必然存在，也不证明 mixed 质量为零。两壁源配对保留相同复余项；相减为零不是正能量矛盾。

MAIN004 在原测度上重新分清普通质量和高层权重：在原 good-arrival 上令
\(E_m=\mathrm{Mixed}\cap\{|z_b|+|w_b|+|R_b|\le m\}\)。
若 R005 C 给出正 Mixed 质量，有限角极限的可数穷尽给出某个 E_m 的正质量；其加权积分仍不超过 \(m^2\mu(E_m)/t\)，因而趋零。这是标准同测度推论，不是新源估计。即使总加权尾被另外证明为零，也不能直接消除这个见证。

## 实际不同攻击与准确失败式

1. 原盘 Poisson/Hilbert 控制支付原 R 的到达和条件正质量，随后完整两壁源积分的共同复余项没有正号；反射配对未改成模平方。
2. 全源返回保留 `i(1+m_w)B/2`。`m_w=-1` 与原规范对数相容，物理 Jordan 闭合不推出指定 deck 闭合。
3. 原无穷源增长给出形如
   \( |\Re(\lambda b+\eta w)|\le C\sqrt{1+|w|}+C\log(2+|w|)+\log(1+|n|)\)。
   离 Stokes 方向只迫使层数下界，没有上界或所需原测度尾估计。
4. 真实内障碍环域割线计算保留完整源弧、端点、实际整数和割线两侧；局部截断的体项不消失。外壁内零支未代替环域场。
5. 一般奇异实际轨道满足 `M Y'=r+(0,dot(bar P))`、`0=R_2+(delta/s)dot(bar P)`。源历史比较含当前时刻项，`Dchi[V_P]=1`，不能短区间吸收。第一未证估计是整个实际区间的齐次控制 `|bar P(t)| <= C integral |bar P|` 或等效唯一性机制。
6. C 另行计算真实物理域谱、共振秩与应力关系。固定入射保留两个实分量与完整共振空间；嵌套压力差保留环域能量，等远场不使压力矩阵相等；X2 的隐藏流体场未合并。没有一般分支矛盾。

这些计算已实际成稿，不是待执行的第二方案。完整推导、弃用箭头和范围在 [证明目录](PROOF_INVENTORY.md)。A001 最初把临界尾全部归于无穷的结论已撤回，原件及 A002 修正保存，未作接受成果。

## 第一未证步骤与单一下一决定

一个具体而仍未完成的较小源义务是：由完整原固定平面两壁源，排除同一原 S 上有限层 Delta 非零混合 collar 及其条件正原 mu 见证。即使完成它，一般奇异类仍须另证，不能冒充完整 M。

本轮决定：在真实限定检查、原 main 后到裁决和固定归档后**有界冻结**。依据是多种实际源计算保留的具体未抵消项、有限基底结果与普通质量间的明确缺口；不是作者返回、额度使用或凑满六小时。没有证明未知源排除不可能。不自动 R009。

控制关闭与暂停是独立路径，数学 main 的最终回复不代替暂停接口。实际收尾以 `CONTROL_CLOSURE.md`、`runtime/resumption_001/DEADLINE_*`、真实 app Goal 回读和最终固定远端回读为准。

原生持久化另有一项准确未完成项：MAIN005 的 memory_init/search 成功，但向 verification_reports 追加最终裁决被自动审批拒绝，原始理由为 `Automatic approval review failed: Selected model is at capacity`。没有成功追加回执；没有换模型、换通道或直接写 memory 绕过。完整正文和真实拒绝记录仍按固定提交交付，详见 MAIN005 的 MEMORY_PERSISTENCE_LIMIT_005.md。该失败不是数学否定，也没有被写成持久化成功。
