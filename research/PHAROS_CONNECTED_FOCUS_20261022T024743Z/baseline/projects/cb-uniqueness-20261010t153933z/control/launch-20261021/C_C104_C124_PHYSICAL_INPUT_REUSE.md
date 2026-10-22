# C3：C104–C124 实际历史结论及物理输入复用

2026-10-22（香港）· sub57 · execution_backend: PHAROS · **ADVICE_ONLY；本次有界阅读自然完成**。
任务：`tasks/launch-20261021/helper_c_unread_history_physical_input.md`。

**21 个编号的指定最终 RESULT 已全部找到并全文读完；未知始终不等于“没有成果”。** 其中 C105 的真实辅助入射零控弧与有限保护步、C109 的非小几何完整复传递逆、C111 的实际简单核心根及限定全壁残差修正，都是须保留的正面成果。C120 的真实壳构造与后续物理符号筛选也不是空白。它们没有报告已经消去辅助入射、实现原题完整第二零壁，或闭合 C3 新增远壁相位/响应条件。

本轮只深读 **C109 packet02 前向定理** 与 **C120 packet005 的 D 模块** 两份原证明，并读其实际原审。没有重证全部历史，没有重做 R019 section、neck、反射、移植、C1 multiplet 或 C2 n28。本次既未构造原题反例，也未得到一般 CB 不可能性。**现有读取不足以提出一个有独立新物理输入的构造 probe；不把未付逆/相位条件改名再派工。**

**来源选择理由与固定版本。**

深读前已写 `subagents/sub57/review_binding/c104_c124/SELECTION.md`：C109 提供非小几何上的真实全模正问题工具，值得核清是否能支付整壁响应；C120-D 针对一个真实完整壳的物理实现失败，值得核清它比“一阶正矩阵”多检查了什么。C105/C111 只读最终结论而不再深读局部 section；C108 的小连接结果与前卡机制重叠；C121/C124 无原独立接受，未为了凑两份证明而提升它们。

以下记

`G = research/SPRINT-10D-20260905/A01/independent_relay_001/`，

`H = 5afeef3da02a27edf671e3b35f90083fd504ec03`。

本次逐 C 查询 `materials/history-coverage-c001-c151-20261021/INDEXED_SOURCE_PATHS.json`，确认下表 **每个指定 RESULT** 在 H 有精确路径，再从本项目保全的 `materials/rethlas-history-20261021/repository.git` 读取。H 是这次实际取字节的固定版本，不是推定每轮原提交都相同。后段另查启动时分支清单，作了下面的原归档绑定：

| 编号 | 原归档固定提交 | RESULT 在该提交与 H 的相同 Git blob |
|---|---|---|
| C122 | `1bc1f1b5c3f710a6e8e904b095733426ce0031ef` | `4156ab39187307fd65ee2ccf802c26857f3b5fa1` |
| C123 | `5efdebc2ad91c9ddda75912f0191c081dcde437f` | `3994146f048d19a73148b1ae6c2ab37c1139c83c` |
| C124 | `1e7a67d9cca2abd19621d2a1ce2d02bed1f4ee36` | `932398a42fc77a36cf3492c4541b638f085b0d75` |

没有跨到 C158 正文、其他项目或任意档案。源/提及索引的命中本身不计阅读。起始根账本的这 21 行全部是未确认具体模块阅读；快照保存在 `ROOT_COVERAGE_BEFORE.json`。已查当前公开卡与后继 C140 阅读回执，没有将后继 prolate/紧切口证明阅读转授为 C120-D 原稿阅读；C140 已有更强参考 prolate 结论也不在这里重新发明。

**逐 ID 的实际结论、原证据等级与本轮读限。**

下表路径均相对 G，版本均为 H；`S` 表示只亲读最终 RESULT 全文，原证明及实际原审未在本轮读取，原状态仅由 RESULT 报告；`P/R` 表示下文精确指定的原 proof/review 确实亲读。没有一行据此成为“整 C 全部理解”。

| C / 最终 RESULT 路径、读行 | 该最终版本的准确数学结论与首缺口 | 原证据状态；本轮读限 |
|---|---|---|
| C104 / `continuation_104/RESULT.md`，1–47 | 指定实际轴对称、小 `O(t)` C3、双球状零壁状态上，固定 `v=1/10`、`u∈[.08,.09]`，单位 t 速度下任意实 u/χ 速率有统一正的完整壁＋双核心代价；含无界缩放速率、真实中心与全角尾。双核心为零时壁代价有下界。**不是**核心不可行、累积不可达或非线性上预算；未给新状态。 | RESULT 报两独立 submission02 重建及一次 fresh `correct/0/0`；S。 |
| C105 / `continuation_105/RESULT.md`，1–58 | 同一完整增广 section 在固定正宽度对有限参数实解析；真实 `c_sec/t` 的解析零集给出不预设简单根的分歧参数零控弧。已得正状态、完整双零壁、可积源/场变化及 **OLD SECTION 内真实有限保护步 G1**。严格嵌套解析球状 CB/SC；入射仍为 `(1-t)q_z+t p`。G2/G3、t=1/2、t=1 未得。 | packet03 两独立重建、一次 fresh `correct/0/0`，有单独元数据勘误但不改接受字节；S。 |
| C106 / `continuation_106/RESULT.md`，1–50 | 对两种固定参数、正厚度 Gaussian 径向鼓包对，完整正问题经双侧零迹极限得到充分小正 δ 上完整远场差的正下界；阈值仅存在。大 R 固定管半径环面对的响应分离是旧薄壳覆盖/校准。C105 振幅归一化没扩展状态。不能排除一般有限正厚度装置。 | packet02 的 A/B/C 指定测试，两独立重建＋一次 fresh `correct/0/0`；H 应用未审；S。 |
| C107 / `continuation_107/RESULT.md`，1–53 | 给出合法有限 genus-two CB、非 SC 测试对与完整 Newton 源接口；**该对实际远场差是零、非零或小均未定**。正则化外相位规则的下界是旧源 annihilator 推论；两坐标场化简被特定 PDE 检验否定。完整实修正及正间隙成本未得。 | AUTHOR_RESEARCH；独立审查0、fresh0；S。 |
| C108 / `continuation_108/RESULT.md`，1–45 | 正厚度星形连接保全全部旧节点、侧壁与帽，得到 CB、通常非 SC 几何。指定有限根/网络、先固定远壁开片再作 C2 小环境形变时，作者给真实 H1 误差 `C·abs(log ε)^(-1/2)+Cη` 及根外 collar C1 收敛，排除该小锚定族同数据；**005 addendum 限定是必要的**，不含任意薄 collar 振荡编辑。H 支线保有序乘子、全尾/完整低核，但没扩大旧状态。 | 作者＋lead/root 检查；无独立原审/fresh。所述 collar 范围只沿最终 RESULT，不算本轮原证明阅读；S。 |
| C109 / `continuation_109/RESULT.md`，1–48 | 较远真实流体叶层＋长复 meridian 域＋A/B **各自**普通外域界，支付临界解析宽度完整复传递、一次多项式平滑余项及显式 Volterra 逆。允许非小几何；实两相/低核修正及新零控区域未得。 | packet02 两原审修订全读及一次 fresh `correct/0/0` 实际数学返回；S＋下述 P/R。 |
| C110 / `continuation_110/RESULT.md`，1–36 | C109 条件已在 C105 更早旧正状态 S_base 实现；不等于原 S0 或新域。裸有限诊断矩阵虽可逆，完整 `LT^-1V` 反馈不能删；有符号源配对下界和真正二次低余核仍未知。两独立审查发现并修复 centered 重心行，应为 `V^-1∫x3 h`；C109 前向定理不受该作者侧错误影响。 | 修订 packet002＋ERRATA＋repair007 两独立 CHECKPOINT；fresh未提交；S。 |
| C111 / `continuation_111/RESULT.md`，1–47 | 完整实际 signed pairing 证明 `N>108` 及 `(det C)'<-4800000`，结合端点得唯一简单根、两兼容实相位；实际规范化核心 Jacobian 局部受控。**SECTION 自身产生的完整物理残差** `R_phys=-Γ c_sec` 可作真实有限非线性修正，成本含 `E/t`，保全全壁/中心/尾。不是任意残差逆；仅旧域、仍辅助入射。不能再说“种子简单根未得”。 | 两实际独立首报 PROVED；一次服务请求被自动审批拒绝，**没有数学服务 verdict**，不是 RETHLAS_VERIFIED。S；本次未重试。 |
| C112 / `continuation_112/RESULT.md`，1–37 | 旧真实 S0 的完整有序实增广算子有输出紧尾率 `C_aug/(N+1)`，并保全部源列/两低行；不是输入列尾界或新逆。一个合法一阶预测的完整误差到两真实 Γ 列张成空间有二阶正距离，故两个源幅度不能自动修复它；不排除实形状修正。有限 Schur 有用独立下界未得。 | 两独立重建支持14项限定断言，CHECKPOINT；无fresh；S。 |
| C113 / `continuation_113/RESULT.md`，1–51 | 候选 U002 上得到基于旧真实逆的法向差条件上界、含全部离零运输的 DF、同源五响应与合法输入/输出识别。`∥D_t^-1∥≤2` 仅是特定输入识别，非完整逆界。未支付整域联合有符号反馈/新零状态。首稿“实际 V_P 非零”撤回，不能记作已证为假。 | 首次 R2 AUDIT_FAILED、R1 漏检；修订 packet002 两独立支持限定结论；fresh0；S。 |
| C114 / `continuation_114/RESULT.md`，1–49 | 同一实际原 p 响应的直接二次平面项精确抵消，余下散射/法向/运输完整项；特定中心剪切与输入恢复费用有界，但完整源核心、逆及几何成本未付。两次首稿缺陷分别是方向假设缺失及低相容公式未定义，修订保留旧域前件；未判整个 pencil 奇异。 | packet002 实际独立复核仅支持限定条件计算；fresh0；S。 |
| C115 / `continuation_115/RESULT.md`，1–48 | 完整有限预测管处在旧前向邻域，残差全尾端点解析及三阶余项可控，但有用 signed 返回/修正代价未得。另一源路径须保移动壁返回及同一宽度域；一般形式终点仍留辅助 h 波，例外参数未排除。没有新零/保护域。 | packet001 缺输入附带断言引出拒绝，packet002 撤回并改为准确条件对象；两原 addendum PROVED，fresh0；S。 |
| C116 / `continuation_116/RESULT.md`，1–30 | 指定源代数阻尼律在旧正状态/既定解析规范内不能平滑启动，完整实逆要求 `abs(c_s)>355/72`，指定律却给0；不是所有反馈不可能。合法 d 映射可在旧 section 实现阻尼，但不扩域且未除辅助波。 | 两非作者 CHECKPOINT；限定离开实区间不等于离开旧解析域的勘误须保留；fresh0；S。 |
| C117 / `continuation_117/RESULT.md`，1–28 | 实际分解 `R_*=Lw+R_red` 的几何回复为 `-w+X(R_red)`，控制提取器消掉 Lw 不等于省下壁运动。指定前向扰动管内完整源常数通量有正下界，非匹配族到达 t=1/2、完整逆或双低行结论。 | AUTHOR_RESEARCH，独立审查/fresh均0；S。 |
| C118 / `continuation_118/RESULT.md`，1–47 | 旧种子高逆＋当前双源/低行的全响应 trial 精确保回返；对纯 Γ 载荷精确不代表对实际 shape-Γ 源多一个小量。完整相关高缺陷与强壁成本没有有用改进。反检验只反驳普适自动增益，**没有否定该实际 S_b 的有利抵消**。 | AUTHOR_RESEARCH，独立审查/fresh均0；S。 |
| C119 / `continuation_119/RESULT.md`，1–36 | 同源 joint transport 的全二阶导数、真实 stress/有符号通量保辐射项和全源；辅助 Laurent 恢复损失改为 `δ^-49/4`，未证明实际常数优于旧源特定预算。未实现新步/完整强响应改善；缺估计不是不可逆或不可达定理。 | AUTHOR_RESEARCH，独立审查/fresh均0；S。 |
| C120 / `continuation_120/RESULT.md`，1–26 | A：同固定轴严格 prolate 的真实原 p 响应实现为完整焦段 L2 源密度，完整支持确定中心/焦距，再定大小。B：真实非球壳本征场可通过完整一阶正矩阵测试，非自由载荷。C：该选定线被高阶原 p 通量排除。D：同实际壳的**整个物理轴对称空间**被两精确异号形式排除，不抹掉 B，不升为一般空间/CB 排除。 | packet005 A–D 两真实独立报告无所见承重缺口，CHECKPOINT；fresh未提交。S＋仅 D 的 P，原 packet005 两报告 R 全读；A/B/C 原proof未读。 |
| C121 / `continuation_121/RESULT.md`，1–37 | 完整紧体源双实势只是任意复源重写；全模最小 L2 费用有精确表达，有限矩不足以支付真实源尾。原 A 壁修好后场唯一成为 `U_A[p]`，不剩自由复载荷供 B。已写实际**有限实双壁**恒等式，但同一 α/β 未同时实现源费用和完整 Cauchy 收缩。两开流体相位筛选均作者级，不用于壁上自动零值。 | AUTHOR_RESEARCH；无独立原审/fresh；S。 |
| C122 / `continuation_122/CB_4H/RESULT.md`，1–27 | 冻结特定反演抛物面暴露弧高阶相容排除候选及有限形变范围，未作一般CB化归；纹理实体环面构造未得完整残差收缩/端点。用户当时停研使计划冷审没有执行，**不是数学拒绝**。 | AUTHOR_RESEARCH；INDEPENDENT_REVIEW_NOT_RUN_USER_STOP；fresh0；S。旧暂停命令只属当时记录。 |
| C123 / `continuation_123/CB_NEXT_01/RESULT.md`，1–28 | 两个横向平移球实际全场的复加权和保同一系数一 p。一个固定邻球环域内，完整合法零壁迫使所有复权重 c 为0或1，包括趋近端点的任何速率；不是全部端点障碍分类或远处第二壁排除。完整双壁 half-step 另仍缺相干缺陷及强非线性费用。 | packet002 两独立全链及单句澄清复核；fresh0；构造 follow-through 仍作者级；S，不重做平移生成器。 |
| C124 / `continuation_124/CB_NEXT_02/RESULT.md`，1–29 | 固定横向实体环面 `R=3/k,r=1/k` 的实际原 p 响应，完整非对称壳/外域相关系统保全 eigenspace，具有普通固定几何控制；代回原源恰返回 `Tr_Σ U_A`，没造出壁。弱辐射不能自动否认一切强控制；条件反射/相位图不支付未解的偶非旋转相位。 | AUTHOR_RESEARCH，无独立原审/fresh；S。原完整第二零壁/有利几何仍未知，不记失败为普适排除。 |

所有 21 份选定 RESULT 均未报告原题已解。这个核对是**最终报告内容的恢复**，不是对全部21轮每篇证明的再次验收。未选19项的承重原证明、详细原审及未涵盖分支仍未读；缺少本轮阅读不改变原证据等级。

**深读一：C109 的独立真实响应输入，能搬哪一步。**

原件：`H:G/continuation_109/topology_T014/packet02/{STATEMENT.md,PROOF.md,DEPENDENCIES.md}`。本轮完整读 S、P 与依赖说明。P 为44936字节、554个逻辑行（末行无 LF，`wc -l` 为553）；SHA256 `f8affe01c2b8f5f60bc57fa7d1e05f8be7f88f07059f4407eb408003e6f8ed60`。

设 `a=log Q=-D`、`H_an=σ+D`，这里 `H_an` 避免与固定提交 H 混淆。正面机制要求完整闭合 meridian 叶层从 a 到 **较远真实流体层** `b>H_an+2δ`，长复环域 `exp(-H_an-η)≤|w|≤exp(b+η)`，两极、非零 M/J 分支和真实嵌入/定向均有预算。A、B 的普通完整外域正问题界 `F_A,F_B` 是分别保留的独立输入。

实际 outgoing 解先有普通物理范数。对完整参考 Green 表示施加有界截帽权重，低输出用物理范数、高输出用一个有限吸收阈值，最后取单调极限；由此得到临界指数宽度不损失，**不是先假定未知解析解存在**。实际远流体迹全保留，规范化传递满足

\[
K^+=\sqrt Q I+R^+,\qquad R^+:\mathcal A_\sigma^{1/4}\to\mathcal A_\sigma^{5/4}.
\]

另从 B 自身的外域解得到实际 gauged DtN 的 `B(0)+N+1/2` 同宽有界余项 `c_B`。逆向 Volterra 在递减宽度空间构造新壳场，再与 B 外域场匹配**值和实际法向迹**，才成为 A 的完整外域解，得到

\[
\|(K^+)^{-1}\|\le(1+c_B)\exp[D(1/2+M_-)].
\]

全部 l 都在；普通外球 DtN 还保留所有 l,m；没有删壳共振核。`r^-1` 面积/法向因子、整远迹及两个独立外逆不可省。Joukowski 内长短轴比3说明它不是小球微扰定理。C037 已有另一组复旋转假设下非小传递逆；不将“非小复逆”本身说成 C109 首创。

这对 C3 的真实增益是：**某些有限非小双壁几何可以独立支付复前向/回传算子，不必无条件困在旧小 SECTION。** 但其附加几何不是一般 CB；远材料/连接网络可能挡住整流体叶层，完整 genus 非零边界也不是该球型 meridian 叶层。它不提供实际原 p 的第二零壁，不给反射实差算子、全实相位像/余核、低核与真实源列的控制，也不保证常数有利。不能把复迹的全可逆性当作 `q h`（h实）的可逆性。它因此**没有代付 R019 两份远壁分开后的完整相位行**。

原审已实读：`reviews/R1/PACKET02_ADDENDUM.md` 全94行、R2同名全82行；两者实际重新通读全部修订对象，均 PROVED，但透明披露这是持续审查、曾经由 change record 看到另一原审结果摘要，不能改称两份全新盲审。唯一声明改动是给 c 显式加 `in [a,b]`；原proof未改。`verification01/ACTUAL_RETURN.json` 的实际 verdict/完整数学 verification_report/errors/gaps/repair 均读，`correct`、空错误/缺口；原 SHA256 `d52c6b1159b95d8eef9e93ab742792abc276e9f7a9b1df633999300dc6da799c`，本次哈希相符。`FINAL_BINDING_READBACK.json` 也已读，记原请求/返回与 S/P 的绑定。本轮未再获取/重验当时完整请求、未读 C037 原proof，也未将原审的全部阅读转作本人阅读。

**深读二：C120-D 的物理实现检验，准确约束什么。**

原件：`H:G/continuation_120/topology_T025/review_packet005/STATEMENT_D.md`、`PROOF_D.md`（全文81行，10089字节，SHA256 `86083d546660b19d6a63b400292a73a18af2c27fa3268d9a4bf9c9a7eeef80be`）、`DEPENDENCIES_D.md`，并读完整 `STATEMENT.md`、`DEFINITIONS_AND_INTERFACES_B.md`。**B/C/EXACT_SEED 的原proof未在本次展开；它们的历史正确范围沿真实原审，不能称 sub57 重建了整个 A–D 依赖链。**

旧 B 确已构造真实解析严格嵌套球状壳、完整实际本征场和正定一阶矩阵，不能因后续 D 把 B 说成假。D 在同一个真实壳上用 real basis `u_ε,z_ε`，保留实际源/几何对称性后证明它们张成**整个轴对称**频率1空间；圆种子的全三维重数为8，不被偷换成2。谱投影和公共尺度支付整个轴对称补空间。

关键不是再检查有限正矩阵，而是从实际一阶有符号强度的偶部分选定**一个全局偶、实、有限阶多项式 R，先于 ε 固定**。`D_R=R(-i∇)-R(e3)` 有实微分系数并消去同一原 p。对于任何复 A、B，两个完整实际形式精确因式分解为

\[
M_{xx}(\partial_\nu(Au_\varepsilon+Bz_\varepsilon))
=\Im(\overline A B)S(\varepsilon),\quad S<0,
\]
\[
G_R(Au_\varepsilon+Bz_\varepsilon)
=\Im(\overline A B)L_R(\varepsilon),\quad L_R>0.
\]

原 p 的物理法向数据必须同时满足 `M_xx>0` 与 `G_R≥0`，故该空间没有可实现方向。系数可任意依赖 ε、相位积可任意趋零；公式对系数精确，没有除以相位积。高阶通量依赖完整 Cauchy jets，真实外域等同或值/法向 gluing 才支付这些 jets，单独指定正常量不够。归一化文献为 `s=e^(ir)f/r+O(r^-2)`，本项目 `F=4πf`；这里只用相等与符号，未搬未换算的数值通量常数。

该结果排除的是**同一小轴对称壳族、沿轴同 p、无共同远材料**的物理配对。它不排除 C1 任意 multiplet 合成、非轴对称全空间、R019 的共同远照明、n27/n28 的作者级端口源，也不给一般 CB 否定。原圆极限本已不匹配，普通连续性已排除某个小邻域；D 的新增是物理有符号机制，**不是新的几何排除覆盖**。对 C3 的用途仅是准确否定“真实壳＋一阶正矩阵/几个相容测试已经足够”这个推断，不能冒充远壁相位修补。

实际原审：`reviews/R1/REPORT_PACKET005.md` 全264行和 R2全202行均已读，两人当时逐项重建 A–D，均 CHECKPOINT、无所见承重缺口；CHECKPOINT 是原工作边界，不是数学未通过，且**服务 NOT_SUBMITTED**。两报告 SHA256 分别为 `df513c92951fc63dec16193a85c55eac086e70a65e65c150f73b9c7817fef21c`、`e93d323c46deff2141b6913eae198cd4639880200270d5645339a35d01dc4cf2`，本次相符。

原 `ERRATA_AND_FINAL_QUALIFICATIONS.md` 全31行已读。P第28行末句过宽：**任意 R 经减 R(e3) 都消去 p，偶性另外保证实微分系数**；两个原审均已指出同一非承重措辞问题，不改声明/承重证明，也不是新发现或新修补。原 packet BINDING（SHA256 `3e3247b3a9731deef8e2eec43ee03a1d09a36443db21f9a2992819c516660d5c`）与所读 S/P/报告均绑定；未把读取 hash 当作数学验证。

**对当前 C3、C1/C2 的去重与真正未付接口。**

1. R019 的局部实 section、有限同原平面照明、完整 joint degree 已解决；本次21份结果未推翻这些。C105/C111 进一步支付旧辅助 section 的实际零控分支/简单核心根/限定完整残差修正，后续任务不能把这些重列为未知。
2. C108 最终记录已针对指定正厚度小锚定连接族给出实际远壁 C1 机制。此前 `C_RETHLAS_GLOBAL_SURGERY_INTERFACE.md` 的条件 collar 诊断现在应注明这个更早作者级关联；不宣称本次新发现该机制，亦不把 C108 的有限适用域扩成任意奇异或有限幅度重构。前卡实 paired 分块及其 ADVICE 身份保持，本次没有再推导。
3. C121 已保存实际有限双壁恒等式 `F'=F+βB_β-Tr_(B')P_(A')[αA_α]`；缺的是同一实 α/β 对完整源费用、全 Cauchy 收缩和几何成本的同时实现。该“有限整壁关系”不能被说成历史没有，但它不是已支付的修正机制。C124 还要求保留完整相关 shell/exterior 的普通控制，不得由弱辐射泛推所有强估计不可能。
4. C1 的任意阶 full multiplet/reactance 与 C2 的 n28 独立审读仍各自负责。本次没有找到 RESULT 已报告完成这两项或实际全零壁构造的旧模块，不平行推导它们。C120-D 是指定壳的更强物理筛选供准确范围复用，不是它们的替代结论。
5. 真正缺口仍是：**一个固定正几何、保全部原材料/连接、原系数一 p 的实际完整响应，能实现第二张不同完整零壁，并支付新增整壁实相位条件、全部源/余核和非线性正几何余量。** 或者给完全不同、实际非微扰的原 CB 对。C109 只给某类几何的复前向输入；C120-D 只筛掉一类虚假的物理实现推断；均没有上述独立新存在输入。

因此这次**不提出新构造架构/probe**。这不是将 C3 或原反例方向判死，而是完成任务要求的来源筛选后，停止在“没有值得据以发起的新输入”处；不重演21份证明、不将未知历史判为假。main 可据精确历史成果再选择新的独立机制。

**可供 main 直接采用的 reader ledger。**

| 对象 | 本轮实际阅读 | 未取得的阅读信用 |
|---|---|---|
| C104–C124 | 上表21个最终 RESULT 全文，源身份/长度/行数/SHA256/Git blob 已保全；读者均 sub57 | 不算 main 原件阅读；不算21份原proof；不算整C理解。未选模块的原review正文仍未查。 |
| C109 指定 packet02 | S全53行；P全554逻辑行；DEPENDENCIES全27行；两实际 packet02 addendum全94/82行；实际 fresh 数学 report/verdict/errors/gaps/repair及原最终绑定 | 下载的两个 FIRST_REPORT 未读；C037 comparator原proof未读；重复 statement echo 未计另一次全文；没有本次新gate。 |
| C120 指定 D | 总声明24逻辑行、D声明15行、D证明81行、D依赖说明10行、B接口定义45行；两实际原审264/202行；原勘误31行；BINDING及相关哈希 | A/B/C/seed原证明未读。读了审查者对这些依赖的重建说明，不等于本人亲读依赖proof。两个原审对A–D的准确信用保留。 |
| topology 子目录 RESULT 副本 | 同时取回的18份副本仅作保全 | **未亲读、不计覆盖**；其 `SUMMARY_MANIFEST.tsv` 明标 `downloaded_not_read`。 |
| 根阅读账本 | 起始21行及相关公开回执核对，快照与输入hash保存 | 根MD/JSON未改；main尚未采用本卡，不预记 main 读完本卡。 |

所有本轮保全路径位于 `subagents/sub57/review_binding/c104_c124/`：

- `SUMMARY_SOURCE_PATHS.tsv`：精确固定 commit/path；`SUMMARY_MANIFEST.tsv`：列顺序为 C、commit、原路径、Git blob、SHA256、bytes、逻辑行、实际read状态、本地副本。
- `LATER_REF_RESULT_BINDINGS.tsv`：C122–124各自原固定 ref 与读取 ref 的 blob 相同证据。
- `SELECTED_SOURCE_SHA256SUMS` 与 `SELECTED_SOURCE_MANIFEST.tsv`：两模块原件/审查身份；完整原路径由 manifest 明列。
- `ROOT_COVERAGE_BEFORE.json`、`INPUT_SHA256SUMS`、`SELECTION.md`、`READING_DELTA.json`：仅供 main 采用的本次范围；不改根 truth/GM/Goal。

本次没有新 actor、worker 派工、fact_submit、原审重放、数学计算、外发或发布，没有读/改工人私有记忆，没有编辑事实图、GM、ROUTES、GUIDANCE、Goal、模型或账户。唯一对项目根新增的研究交付是本卡；配套来源与ledger保存在本helper目录。旧完整且有原审的历史仍按其精确范围保持高可信。
