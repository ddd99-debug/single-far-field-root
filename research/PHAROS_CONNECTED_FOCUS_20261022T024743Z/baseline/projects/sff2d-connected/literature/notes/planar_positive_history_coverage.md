# 平面 R001–R017 正面机制的来源覆盖核对

2026-10-21；sub1 的有界历史接续报告。对象是本项目所供平面原件，不是三维 preservation `by-id/R005` 等编号。对照本次读取的 [ROUTES](../../ROUTES.md)（末次读到 12:55 UTC 更新）、[SURVEY](../SURVEY.md) 与 [L1–L12 接口表](history_r017_interfaces.md)。没有改动历史材料、路线或工人任务，没有提交事实、运行计算、启动角色或寻找物理反例。

## 覆盖结论

**主地图保留了主要架构，但尚未完整保留有实质内容的已审正面输出。** 最直接影响当前 M 问题表述的是 R008：原覆盖的规范对数在每个有限坐标基底上有统一界，故指定的加权缺陷在有限基底部分消失。R010 的正交交点五阶必要条件、R011 的完整胞腔精确计数和严格谱装填、R012 的单色全核归一化点极测试，也不能仅由“完整几何／完整源补偿已保留”视作已经记入地图。R014 有一个已完成复核与实际重放的固定种子线性余核证书；失败的非线性路线没有抹去这个正面结果。

这些遗漏**没有补成一般唯一性证明**。它们分别支付局部继续、有限基底尾部、受限几何类、单色测试或固定线性算子的明确步骤；正测度 Mixed 到开弧、联合逃逸处的实际源控制、两色同时匹配、一般高谱几何及非线性余项仍未支付。下文只提出两项直接补录用途，不要求重派现有六个角色，也不提出全库验收。

“已审”在此指原件上确有相应非作者审查及原主控的限定采用，通常等级为 `AUDIT_FINDING_ONLY`，**不是本项目原生 fact**。一位审查者的先报、重建和补报不算多位独立审查。索引级确认与本次展开阅读分列在账本；本报告不是对每份证明的重新正确性审计。

既有审读中标为 AUTHOR 的 M001、C005、C009、C010 均保持其原对象和范围；本报告不凭同号、相邻 H2 或后轮引用提升它们。

## 精确正面内容、实际审查与当前覆盖

记 \(G_j\) 为各自物理外域，\(E\) 为共同无界外域，Ω 为其外包络内域，\(Q_j=G_j\cap\Omega\) 为**完整**比较域；X0 指 \(G_1\cap G_2=E\)。下列所有散射陈述保持原固定 \(k>0,d\) 及系数一入射。旧稿远场为旧归一化，涉及数值常数时须使用本项目的 \(F_{new}=c_kF_{old}\) 转换。来源 E01–E16 的精确路径见后表；已代表项目直接沿用现有接口表的绑定。

| 原轮次／正面命题或机制 | 精确范围与实际审查 | 当前覆盖、可复用处与尚缺步骤 |
|---|---|---|
| **R001：完整比较几何、满法向像、两实相、隐藏流体与涡旋** | 原限定证明已有两份完整非作者重建；本次沿用 L1–L3 及已读相位报告，不重读这条长链。 | **已保留**于 T/P。没有把包络当实际障碍，也没有删去隐藏流体。本项不是新发现。 |
| **R001：实际单障碍的两个导数辐射场严格独立** | 对每个实中心 \(o\)，\(D_ds=(ik-d\cdot\nabla)s\) 与 \(K_os=J(x-o)\cdot\nabla s\) 的完整远场 Gram 正定。以旧远场写 \(A=ik(1-d\cdot\theta)F_o,\ H=\partial_tF_o\)，有 \(E_D,E_K>0,\ E_DE_K-\lvert Z\rvert^2>0\)。E01 的 PDE／physics 两份第二报告均覆盖。 | **未单独保留**；与 L12 的“有限指数压力 Gram 条件正定”不是同一命题。应收入 SURVEY 源工具项／P。等号通过实际 Killing 流、出射性与整条物理壁排除；但不提供障碍族的一致下界，也不杀掉两源联合变分的共同核。 |
| **R002：非圆椭圆外壁的焦点限制** | 严格嵌套等数据对中，若外壁为非圆椭圆，内障碍可为任意合法光滑 Jordan 障碍，则**两个焦点均在内障碍闭包内**。E02 的 L 椭圆独立报告与根裁决接受此限定命题。 | **未单独保留**于 M/A。它是原物理连通分支上成功的单值对数／支点绕数矛盾，不能只记为 L10 的径向反射失败。不是焦点线段包含、不是全椭圆唯一性；焦点在内壁上允许。 |
| **R002：中心／相容分支不变的非零 Hardy 入射类** | 令 \(\mathcal H\) 为具有原文阶乘衰减 Fourier 系数的周期整角密度所表示的整 Helmholtz 波类。每个实际内侧特征分支 \(A_q^{in}=P_+^o+H_q^o\)，其中 \(H_q^o\in\mathcal H\)；\([P_+^o]\ne0\) 与实中心及相容源对数选择无关。有限和 \(\sum t_jP_+^{o_j}\in\mathcal H\) 当且仅当 \(\sum t_j=0\)，负半部同理。完整源分裂与 M011 由 E02H 的一位新非作者逐份全链重建。 | **精确源类命题未单列**；可补入 M 源工具库存。原等数据给出的两分支差恰好相消；首个未付步骤是合法的、不相消的内／外分支关系。不能默认内外分支相同，不引入新入射，也不把它当成本轮 d485 已完成全部历史接口。无需改变现有源平衡任务。 |
| **R003–R005：原覆盖与正 Mixed 祖先链** | R003 修订后的 \(C^2\) 原覆盖／到达版本、R005 正 Mixed 结论保留各自实际审查范围。 | L9–L10、M 及现有 M 边界审读**保留核心用途**，R008 另加强有限基底部分。此次只由结果摘要／裁决核对祖先链，不声称重审其原证明。不恢复 R003 被替代的早期正则性版本。 |
| **R004：实际源的有符号模态常数与仿射线排除** | \(K=T_0-\sum_{m\ne0}\operatorname{sign}(m)\lvert F_m\rvert^2\)，其中 \(T_0\) 是原完整源流的归一化整原函数；实际 \(H,H^\#\) 无共同仿射复直线。E04 的 R1、R2 各自重建两份完整 v2 主链，非分半审。 | **精确命题未保留**于现有源工具表；可补入 M 的历史可用输入。常数有符号，不能改成正光学能量。仿射排除不排弯曲分量；不据此重做本轮已终止的等价因子分解练习。 |
| **R006：六份技术草稿** | 源、比值 jet、继续、周期、辐射矩阵、相位能量草稿均在原索引中保持作者级；M001 为已有结果的组合。没有找到该轮新的完整独立审查绑定。 | **没有漏掉可称为已审新定理的对象**。不能把后轮相邻结果的审查倒灌给这些稿件。 |
| **R007：实际接触与完整历史的局部继续** | A001 实际正规接触与双相运输等价；B002 在实际 collar 且 Δ≠0 时继续壁、图、密度和两相场；A004 的 good-sector 二／三次有限根及指定开弧继续。分别由 E07 的 R1_CONTACT、R1_B、C_SINGULAR 定向重建。A002 **最终版**坐标整延拓／双壁整转移由 C_REFERENCE 另审。 | M 的“源继续仍需支付”概括**没有记全已付局部范围**。应保留为现有 M 源奇异任务的边界条件，不重派任务。不能由正测度集合得到开区间，不能把源组件坐标整延拓改成物理壁／物理场自动延拓。 |
| **R007：实际单侧迹上的约束相容性** | B003＋MAIN004 的完整源归一化、反射和单侧分子消去由 **R007 C_SOURCE_CLASS_005** 审查；只在正确隐式图、实际非零源迹上成立，含秩退化的精确迹关系。 | 可列为 M 的**已付迹级输入**；没有邻域全纯状态提升或奇异唯一性估计。它与 **R005 C005 AUTHOR** 是不同对象，不借同号提升后者。此处仅登记，不展开新的分解计算。 |
| **R008：原 S 上全有限基底的对数有界性** | 假设原嵌套等数据对存在，对每个有限 B，存在依赖该对与 B 的 \(C_B<\infty\)，使 \(s\in S,\ \max(\lvert z(s)\rvert,\lvert w(s)\rvert)\le B\Rightarrow \lvert R(s)\rvert\le C_B\)。因此原 good arrivals 的有限基底部分上 \(\int ty^2/(t^2+y^2)\,d\mu\to0\)。A004＋MAIN003＋后到密度补记经 E08 的 R1 **整条有限基底链**重建。 | **实质遗漏；建议补录用途一。** 它已去掉有限基底的临界角点高层残余，强于“有限到达／每点有限整数”。不含投影 proper、全局有限层、普通 Mixed／corner 质量为零、全尾矩可积或半坐标逃逸排除。 |
| **R008：整个开 P=0 区间的全矩阵继续；条件 collar 正质量** | 固定原 END／整数，实际正规 mixed collar 的完整双相零方程在开区间成立、\(P\equiv0\)，且原文指定 \(q,A,v,\rho\) 在基点均非零，则缩小区间后壁、原图、历史、源迹及实际物理场解析继续。B002 经 E08P R2 重建。另 MAIN001_v2 在**已付存在的实际 collar**上给原 μ 正下界，R1/R2 各审。 | 开 P=0 定理**未明确保留**，比只列 Δ≠0 有额外范围；可收入 M 现有任务的背景，不重做。没有从正测度到开弧，也未证明移动全历史的奇异唯一性：系数一的反馈残余仍在。条件正质量不证明 collar 存在或质量消失。 |
| **R009：实际单源高频矩探针；固定根运输** | 固定 \(k\)、实际外壁、实局部 cutoff χ 与 \(g_N=\chi e^{iNs}\) 时，原双相矩满足 \(N^2B_{\epsilon,N}\to-\tfrac14\int f_{\epsilon,+}\lvert\chi\rvert^2ds\)，可选两相均非零。完整 Hankel 余项已保留；R1 后续 RESULT 确认定向重建完成。B003 的原 S、固定横截路径族、固定根与同根返回圈经 R2 审查。 | **精确正面工具未列出**；应在 SURVEY 的源相关性／M 运输工具中登记。不能从线性的两源张量恒等式推成单源核恒零；也不能推广到任意根／非横截到达。它给检测方式，未给等数据强迫检测量为零的箭头。 |
| **R010：真实正交暴露交点的五阶几何必要条件** | 正欧氏坐标轴取两条暴露射线，壁写作 \((t,at^2+bt^3+et^4+ft^5+O(t^6))\) 与 \((ct^2+d_3t^3+gt^4+ht^5+O(t^6),t)\)。原等数据对必有 \(d_3=b=2ac\)，且 \(f+h=2(ec+ag)+4ac(a^2+c^2)\)。A001 §9及承重前件由新 R1 完整限定重建，MAIN003明确采用。 | **未保留**；应收入 T 的已排除子类及 SURVEY 几何工具。允许隐藏流体，不需 X0、不需壁解析／非共振。系数不是弧长 Taylor 系数；只排不满足条件的正交顶点，未排一般角、满足条件的壁或所有 X2。 |
| **R011：完整胞腔计数；X0 下严格谱装填／面积下界** | 一般非嵌套等数据对若暴露交点数 \(\lvert X\rvert=2m\)，则每色 \(Q_j\) **恰有 m 个完整 Lipschitz Jordan 胞腔**。加 X0 后，每胞腔在 \(k^2\) 的实核维数至少 2；\(N_{<}(D_j;k^2)\ge3m,\ N_{<}(\Omega;k^2)\ge6m\)，且 \(k^2\lvert D_j\rvert>6\pi m,\ k^2\lvert\Omega\rvert>12\pi m\)。A001 §§5–7 经新 R1 全限定链重建及 MAIN003 裁决。 | **实质遗漏；建议补录用途二。** 比一般双相核或 R013 下降环域的粗面积门槛强。计数无需 X0；两色同时装填与上述界需要 X0。完整胞腔／全谱及未覆盖开球使严格号成立；高谱存活类仍开放。 |
| **R012：单色全核、单位源矩的有限点极测试 P1** | X0、有限完整 Lipschitz 胞腔，并取材料交集内球 \(B_0\)。对**任选一个颜色 j**，存在有限 \(y_\ell\in B_0,c_\ell\in\mathbb C\)，\(h_j=\sum c_\ell\Phi_k(\cdot,y_\ell)\)：消掉全部顶点值、与该色各胞腔的**全核**暴露弧法向迹正交，同时 \(\sum c_\ell p(y_\ell)=1\)，完整 Σ、Γ₁、Γ₂ 三源配对均归一为 1。MAIN001 由 C003 在明确有限几何前件下重建；其未重建 R001 边界次序。 | **遗漏于“补偿导致失败”的概括**；应收入 T/H 的源测试库存。是真正成功的构造／非成员性证明，但只消一个颜色，另一色完整迹配对保留为 1；不能令 \(h_1=h_2\)。两色支持闭合外包络后，原出射延拓排除法不再可用。 |
| **R012：完整控制／体项代价连接** | MAIN002 与根 J1/J2 经 C004 定向重建；L²与弱迹、接口源、原导数体强迫及全部外圈项俱在。C003/C004 是同一 C 的连续检查。 | L11、既有源补偿审读**基本保留**。正面控制身份与代价可用；MAIN003 新 (5.3) 仍 AUTHOR，不能借 C004 推升。 |
| **R013：有限实际等场纤维与极小结构** | 两份非作者重建的实际有限纤维；原场芽、局部隔离及极小而非最小等准确边界。 | L8、I **已保留**，不重读完整原稿。不得由纤维有限变成唯一，或把极小者当共同最小者。 |
| **R014：固定圆种子的实际线性范围分离与精确余核** | 标准化 \(k=1,d=e_1\)、半径 2 与 6 的原实际系数；在原解平滑加权的实偶函数空间，实形状 Newton 匹配不在范围内。C003/C004 完整低块、解析尾及实际余核证书，由 P005 重建、P006 **实际重放完成**；同一非作者连续审查。物理半径为 \(2/k,6/k\)。 | **遗漏的成功证明机制**；应在 H/F 保留，而非只写“Newton 失败”。固定线性非根问题已被排除；不是一般障碍、非线性距离或普通远场范数的正下界。最强闲置接口及重访条件见下文；不重开人类关闭的物理构造。 |
| **R015：固定径向带的全类排除；条件全核缺陷** | 同中心、任意两条不同光滑径向 Jordan 壁，全部半径落在 \([2.45/k,4.55/k]\)，不能原等数据。完整差瓣零延拓进环带，谱下界 \(100\pi^2k^2/819>k^2\)，任意接触与分支保留。协调者原稿由 R003 定向重建。另 P002 的有限全核 Gram 距离／见证有 R004 限定审查，没有普适严格正性。 | 径向带**未单列**，应补入 S 的已排子类。MAIN002 更强带宽／紧图表正下界是 AUTHOR，不能继承。条件距离判据可列源库存，但不算已获一般源分离。 |
| **R016：任意开内弧控制实对称 2×2 矩阵** | 已有**完整孤立实二重核**的环域，在任意开内弧 I，\(h\mapsto(\int_Ih\,\partial_\nu\phi_i\partial_\nu\phi_j)_{i,j=1}^2\) 从实 \(C_c^\infty(I)\) 满射到 \(\mathrm{Sym}_2(\mathbb R)\)。三项内控、完整补空间 Schur 与 IFT 可条件地锁定小外变形下的双重核。协调者 007 经 R003 审查。 | **未单列**；可放 H 的条件工具库存。满法向像 L3 不等于此乘积张成定理。无统一控制半径、无从圆到事件的有限继续、无一般重数结论。L5–L7 的对称／角色／绕数排除已保留。 |
| **R017：对称、绕数、全源代价与条件压力尾** | 现有 L4–L7、L11–L12 已准确分开已审部分与 MAIN／reviewer 作者增补。 | **未发现该轮新的遗漏承重正面机制**。rank-two GL2 全推广仍 AUTHOR；条件压力尾不能冒充实际源非零指数多项式已证。 |

## 两项直接补录用途

### 1. M 中补上 R008 已支付的有限基底部分

建议在 ROUTES **M 的“已知／待付”分界**以及 SURVEY 的 M 历史工具中加入如下准确条目：

> 历史 R008 已在原 \(S,\mu\) 上证明每个有界闭坐标基底内规范对数 \(R\) 有界。对 \(y=\operatorname{Im}(R_b-2\log\rho)\)，有限基底上的 \(\int ty^2/(t^2+y^2)\,d\mu\) 随 \(t\to\infty\) 为零。任何该权重的非零缺陷必须随坐标离开每个紧基底；这不消灭普通 Mixed，也不提供尾部一致可积性。

实际机制是：正规角点高层排除＋包括重复因子的完整临界集合局部离散性＋**同一原 S** 上整数保持的首次出球。不是把局部延拓后的另一个曲面替换原覆盖。原 MAIN003 标题中的“pending”随后被 R1 对 A004、MAIN003及后到源密度补记的完整范围审查覆盖；反过来，A001 的旧全无穷推断确实撤回，不能恢复它的原理由。

**第一个未付箭头：** 从“缺陷支撑可逃离每个有限双坐标基底”，到原源在这种逃逸上的足够增长上界／尾部一致可积性。仅一个坐标有界而另一个逃逸仍属未付范围；不能把本结论简写为“两坐标都必须趋无穷”。也不能互换 \(B\to\infty\) 与 \(t\to\infty\) 两个极限。

**任务影响：** max2 的指数上界／逃逸候选可把有限基底排除作为精确历史边界，避免重复证明有限临界角点；max3 的一般奇异源平衡义务继续。不要借此替代 C005 OPEN、JP2004 的实际接口或本轮候选的验收。若某个原生提交实际依赖这个排除，只导入并 gate **E08 这一个命题及其明确依赖**；目前这份地图补录本身不触发全库重验。

### 2. T/S 中补上 R011 的完整计数和严格谱界

建议在 ROUTES **T 的完成子类**及 **S 的可用谱条件**、SURVEY 的谱机制后补入：

> 原等数据非嵌套对有 \(2m\) 个暴露交点时，每色完整比较域恰有 \(m\) 个胞腔。X0 下，各胞腔完整 \(\le k^2\) 谱空间可零延拓并同色／双色装填；未覆盖的材料内开球把环境计数提升为严格 \(<k^2\) 计数。因此必须满足 \(N_{<}(D_j;k^2)\ge3m,\ N_{<}(\Omega;k^2)\ge6m\) 及上述严格面积界。

关键并非只把两个实相各算一次：每胞腔的第一特征值简单且更低，故完整 \(\le k^2\) 计数至少为 3；若环境严格低谱空间维数不够，会产生在未覆盖开球为零的环境特征函数，违反唯一继续。精确胞腔数来自完整 crosscut 分解，不能用只取可见瓣的图代替。

**第一个未付箭头：** 对一般 X0 的高谱存活几何，尚无环境谱计数上界或固定入射导致的额外限制；X2 有隐藏共同流体时，不能直接沿用双色不交装填。R010 五阶条件可以作为 T 的另一个已完成子类登记，但不能通过“泛型扰动”覆盖原同数据对。

**任务影响：** 只修正“已经排除了哪些类”的路线认知，不改变 W/M 的现分工。不建议再派一个工人重做域单调性。只有后续真正拿某个完整比较域的谱界排除剩余配置时，才需对该次使用导入 E11 的精确范围。

## 其余正面机制的保留边界

最值得保留而暂不另立任务的是 **R014 的实际源余核修正**。它不是抽象紧算子反例。原 \(P_n=3^{-\lvert n\rvert}\)、实际圆源 \(q_R\) 给出

\[
Lh=P^{-1}\operatorname{Im}\bigl(\overline{q_6}\,E(q_2h)\bigr),\qquad
f=P^{-1}\operatorname{Im}(\overline{q_6}T).
\]

在原实偶函数空间，原稿构造近左逆 S 后取 \(G=(SL)^{-1}S\)，再由实际近余核 w 得到 **精确** \(v=w-G^*L^*w\)。已审数字给 \(L^*v=0,\ \langle v,f\rangle<-24.5,\ \|v\|<1693/1600\)，从而

\[
\inf_{h\ \mathrm{real,even}}\|f-Lh\|\ge39200/1693>23.15.
\]

原对称分解说明这已排除该种子的任意实 \(L^2\) Newton 形状对；这里的范数是原**解平滑后的相位范数**，不是普通边界或远场范数。P006 已支付 P005 当时尚缺的实际重放，不能继续写“计算待复核”。反之，MAIN005 的非线性实际 v 配对和高频范数论证仍属作者增补。

**重访条件仅是：** 已有另一条合法工作需要固定源范围分离，并能支付相同加权空间的完整非线性余项，或能单独控制原实际标量 v 配对。没有这一输入，不把 \(P^{-1}\) 作用于一般光滑非线性余项，不启动新的形状构造，也不把线性证书提升为原题解答。

R012 是另一种应保留的“路线负结论中的正面构造”：单色全核非成员性用的是该色支撑留下的通向无穷的开口，有限评价给出归一化点极；**两色合并封口时，该证明机制恰好失去适用域**。这能防止下一轮再次把“单色测试已构造”与“双色情形已矛盾”混为一谈。它现阶段只是准确库存，不额外分配任务。

R002 的椭圆支点矛盾、R001 的严格导数辐射、R015 的固定径向带、R016 的局部二重核控制分别保留表中限制。没有证据把它们推广为一般光滑几何的强制源机制。三维 C093–C095 的正面基线继续保留其维数边界，本报告没有把它改写为平面事实。

## 精确原件与实际审查绑定

以下均为同一个供应镜像 `materials/rethlas-history-20261021/repository.git` 的固定树 **`a3331d9111f12cbdccee1ec8171929016b26866d`**。表中路径统一省略 `research/CB2D_UNIQUENESS/rounds/`。因此 `R008/...` 就是平面 R008，不是 preservation 编号。`frozen/` 只说明存档；数学等级由实际审查内容决定。

| 来源键 | 原证明／最终适用版本 | 实际审查、采用或完成回执 |
|---|---|---|
| E01 | `R001/results/math/ROOT_FULL_SOURCE_RADIATION_001.md` | `R001/results/reviews/pde_review/SECOND_REPORT.md`；`R001/results/reviews/physics_review/SECOND_REPORT.md`，两者的 S8 范围。 |
| E02 | `R002/results/math/M_ELLIPSE_FOCAL_RESTRICTION_005.md`，SHA256 `ef2c9d004dbfc2c79cf6b03dcce7fe2b817eb8a96a1cf9ec9dfbd0dcfd2bb96f` | `R002/results/lanes/L/ELLIPSE_REPORT.md`；`R002/results/reviews/ROOT_ADJUDICATION.md`。后者同时区分其余 source-split 已审范围与 M010/M012 等作者扩展。 |
| E02H | `R002/results/lanes/X2/ACTUAL_SOURCE_HARDY_SPLIT_001.md`（SHA256 `2c1ae9bf56d93253f48d44aa23352c8823aeac695448fbdae15043008412d6f5`）；`R002/results/math/M_INTRINSIC_HARDY_SOURCE_CLASS_011.md`（`a3da0a1871925ba18258d82f0f021c180235483ab5e531e75ccf94bbe90b5be4`） | `R002/results/reviews/source_scope/FIRST_REPORT.md`，明确两份完整对象的独立重建；根裁决限定采用。不是椭圆审查的附带推升。 |
| E04 | `R004/results/math/M_ACTUAL_MODAL_OFFSET_001_v2.md`（SHA256 `4bb70ee55deab79e8f23997a95b041a39539c7d79bc62f0c7ddb3987c0841d09`）；`R004/results/math/M_NO_AFFINE_COMMON_COMPONENT_002_v2.md`（SHA256 `19487082ce1f2364af64c017d9eb024483bade5b527fa5a9a8f15c5e8b465b27`） | `R004/results/reviews/source_affine/R1/FIRST_REPORT.md`；`.../R2/FIRST_REPORT.md`；`R004/results/reviews/ROOT_ADJUDICATION.md`。 |
| E06 | `R006/results/PROOF_INVENTORY.json`；`R006/results/RESULT.md` | 索引没有给六份新草稿独立验收。 |
| E07 | `R007/results/frozen/A_001/A001_FULL_SOURCES_AND_CONTINUATION.md`；`A_002/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md`；`B_002/B002_SOURCE_REGULARITY_ATTACK.md`；`A_DEGENERATE_004/A004_SINGULAR_HISTORY_ATTACK.md`；`B_SOURCE_CLASS_003/B003_ACTUAL_SOURCE_CLASS_TEST.md`；`MAIN_004/PERSONAL_DERIVATION_004.md`（后三类目录同在该 `results/frozen/`） | 同一 `results/frozen/` 下 `R1_CONTACT_001/FIRST_REPORT.md`；`C_REFERENCE_003/SOURCE_THEOREM_FIRST_REPORT_003.md`；`R1_B_CONTINUATION_003/FIRST_REPORT_003.md`；`C_SINGULAR_004/FIRST_REPORT_004.md`；`C_SOURCE_CLASS_005/FIRST_REPORT_005.md`。前一版 A002 的早期 R1 报告不覆盖最终版新增内容。 |
| E08 | `R008/results/frozen/A_RESUME_003/A004_FULL_DERIVATION.md`（`13d0096c735419e5056e6ef96465af4d8b8251b462ba6220c7e33a6ee70d1347`）；`MAIN_003/PERSONAL_DERIVATION_003.md`（`48fd80fc1579eb8d9bc6e144b213954cf36d9c231667a763196eb48046bb454a`）；同目录 `LATE_INPUT_ADJUDICATION_003.md`（`49b842a6fafbaa8c90e3c7d8508f5d4590f8e20976ce0f9eb9d0ec643e79c8f0`） | `R008/results/frozen/R1_FINITE_REVIEW_005/FINITE_BASE_AUDIT_002/FIRST_REPORT_002.md`。审查对象包括后到补记，限于有限基底承重链，不覆盖 MAIN003 的无穷攻击。 |
| E08P | `R008/results/frozen/B_SINGULAR_002/OPEN_P_ZERO_THEOREM_002.md`；同目录 `SINGULAR_REACH_RESIDUAL_002.md` | `R008/results/frozen/R2_PZERO_REVIEW_004/PZERO_AUDIT_002/FIRST_REPORT_002.md`。MAIN001_v2 的两位 collar 审查另由该轮 `REVIEW_SCOPE.md` 精确分开，不与此 R2 新对象混计。 |
| E09 | `R009/results/frozen/MAIN_002/ACTUAL_OVAL_COVARIANCE_002.md`；`B_003/PERSONAL_DERIVATION_003.md` | `R009/results/frozen/R1_COVARIANCE_REVIEW_004/FIRST_REPORT_004.md`、`RESULT_004.md`、`PERSONAL_RECONSTRUCTION_004.md`；另 `R2_TRANSPORT_REVIEW_004/FIRST_REPORT_004.md`。前者首报曾保留后续重建事项，须同时读实际 RESULT 完成状态。 |
| E10 | `R010/results/frozen/A_001/PERSONAL_DERIVATION_001.md` §9及前件，SHA256 `d3620966c590d2e79200d120eec66fb444724232fe1cfe4003a6e96dddaeb1e1` | `R010/results/frozen/R1_002/FIRST_REPORT_002.md`（`fd2eb334c20c0b8210ff364e3a886181f97e73db23b3fa63077efe933f917e75`）、`RECONSTRUCTION_002.md`；`MAIN_003/SCOPED_ADJUDICATION_003.md`。 |
| E11 | `R011/results/frozen/A_001/PERSONAL_DERIVATION_001.md` §§5–7及前件，SHA256 `f995fb4e282e81262a6b88f55e41558d67a7f1c70dba50eee1adf3000960f131` | `R011/results/frozen/R1_002/FIRST_REPORT_002.md`（`de51cf82a7b7b3e317ebd51a2bd4f85a6b4c54b6cf390ac70b9159285f60191d`）、`RECONSTRUCTION_002.md`；`MAIN_003/ROOT_ADJUDICATION_003.md`。其余 A001 章节不自动继承。 |
| E12 | `R012/results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md` P1；`MAIN_002/PERSONAL_CONFLUENCE_002.md`；`R012/results/COORDINATOR_JOINT_CONTROL_IDENTITY_002.md` | `R012/results/frozen/C_003/FIRST_REPORT_003.md`、`RECONSTRUCTION_003.md`、`LATE_INPUT_ADDENDUM_003.md`；`C_004/FIRST_REPORT_004.md`、`RECONSTRUCTION_004.md`。参与者 C 的两阶段检查，不是两位新审查者。 |
| E14 | `R014/results/frozen/C_003/PERSONAL_CONSTRUCTION_003.md`；`R014/results/frozen/C_004/PERSONAL_RANGE_ATTACK_004.md`（SHA256 `e5267c87585907aa04d14b435c9843525537be979c9e0876f677801264899cec`） | `R014/results/frozen/P_005/FIRST_REPORT_005.md`；`P_005/C003_C004_RECONSTRUCTION_005.md`；`P_006/REPLAY_COMPLETION_006.md`（`ce93cf0db8a3aef130bda1c533e88d5bbd8c99db889971070941f7a6d54ba4d2`）。未重放本次计算，采用原实际回执；MAIN005 不在此审查范围内。 |
| E15 | `R015/results/COORDINATOR_RADIAL_LOBE_BARRIER_004.md`；`R015/results/frozen/P_002/PERSONAL_DERIVATION_002.md` | `R015/results/frozen/R_003/TARGETED_REVIEW_003.md`；`R_004/TARGETED_REVIEW_004.md`，分别对应径向带、条件全核缺陷，不能交叉扩大。 |
| E16 | `R016/results/COORDINATOR_EVENT_LOCK_CONNECTION_007.md` | `R016/results/frozen/R_003/R003/TARGETED_REVIEW_003.md` 的 §7及明确 rank-two 限制。精确 C4 家族及其他数值源事件另有自己的审查边界。 |

表内长哈希均按原索引／实际审查绑定抄录；固定 Git 树本身同时固定正文。没有通过文件数量、存在 hash、freeze 字样或后轮引用来推断数学验收。

## 本次实际阅读账本

这是一份**阅读范围账本**，不是把本报告作者变成另一位全链审查者。若写“报告全文”，只是读了该实际报告；没有默认为其所链接的几十页重建也已读。

| 对象 | 本次实际读取范围／用途 |
|---|---|
| 本项目与当前地图 | 读固定 PROBLEM；START_HERE；当前 GUIDANCE；L1–L12 全表及相关后文；SURVEY 全文；ROUTES 首次长输出有截断，随后定向读 M、P/I 及最新头部。OPERATOR 长历史输出部分截断，不以未显示内容作证。读现有 M 边界审读的相关前段，并检索 notes 中缺失术语；没有重读 2044 行三维证明或既有 common-factor 长推导。 |
| 固定树入口 | `git ls-tree/show` 只针对指定平面根和具体轮次；读轮次目录与 README、索引／短摘要。两次较宽目录输出发生截断，仅用作定位，不算内容阅读；没有巡查 174 分支。 |
| R001–R005 的短入口 | 各 `results/RESULT.md` 的前 65 行；R002、R004 `ROOT_ADJUDICATION.md` 全文。R003/R005 原证明不重读，由现有基线与索引核对版本范围。 |
| R001 新疑问 | `ROOT_FULL_SOURCE_RADIATION_001.md` 全文（96 行）；PDE 第二报告 1–96、physics 第二报告 1–97，覆盖 S8 的实际证明／范围判断。 |
| R002 新疑问 | 椭圆焦点原证明全文（88 行）；L 的 ELLIPSE_REPORT 实际输出主体与结论，输出中段约 180 tokens 截断；根裁决全文补足实际采用范围。为明确遗漏源类的准确含义，另读 M011 全文（89 行）及 source_scope FIRST_REPORT 的 1–92；完整 Hardy split 原稿未展开，其确切审查对象由该实际报告绑定。 |
| R004 新疑问 | M001_v2 1–55；R1 FIRST_REPORT 1–85；R2 FIRST_REPORT 1–75；根裁决全文。没有重读 M002 完整仿射排除证明，也不作等价因子练习。 |
| R006 | `results/PROOF_INVENTORY.json`、`results/RESULT.md` 全文；据真实审查缺位区分作者稿，不逐份展开。 |
| R007–R012 入口 | 六轮 `PROOF_INVENTORY.md`、`REVIEW_SCOPE.md` 全文；R007、R008、R009 `REPORT.md` 全文。以此决定需展开的少数具体对象。 |
| R007 范围疑问 | C_SOURCE_CLASS_005/FIRST_REPORT_005 的 1–125、200–430；读实际迹级结论、域、修正与禁止外推。其余已审局部工具由精确索引／review scope 绑定，不宣称逐一重读原证明。 |
| R008 有限基底 | MAIN003/PERSONAL_DERIVATION_003 的 110–185，覆盖 §2完整命题、证明及权重推论；R1 FINITE_BASE_AUDIT_002/FIRST_REPORT_002 全文。A004 和后到源密度补记通过实际 R1 对象绑定及细致重建报告核对，**未逐页重读两份原稿**。 |
| R008 开 P=0 | R2 PZERO_AUDIT_002/FIRST_REPORT_002 的 1–130，覆盖主要数学判断与残余；条件 collar 双审仅按 scope／索引确认。 |
| R009 | R1_COVARIANCE 的 FIRST_REPORT 与 RESULT 全文；索引／scope／report 核对完整 Hankel 余项及最终完成状态。未逐页读其七引理完整 reconstruction，也未展开 B003 及 R2 全运输证明。 |
| R010 | A001 的 1–83、211–320（至末尾）：假设、原变量、§§9–11；R1 FIRST_REPORT 全文（分 1–100、100–230 读）；MAIN003 SCOPED_ADJUDICATION 全文。未重读 A001 无关 §§4–8 或 R1 完整 reconstruction。 |
| R011 | A001 的 1–131、235–445（至末尾）：前件与全部承重 §§5–7；R1 FIRST_REPORT、MAIN003 ROOT_ADJUDICATION 全文。未展开非承重相位 §4 或 R1 完整 reconstruction。 |
| R012 | MAIN001 的 1–211：P1 构造及完整源归一化；C003、C004 FIRST_REPORT 全文。MAIN002/J1J2 由 C004 的精确对象与范围核对，没有重读全部补偿原稿。 |
| R013–R017 入口 | 五轮 PROOF_INVENTORY 全文；R014、R015 REVIEW_SCOPE 与 REPORT 全文。R013、R017 已映射核心不重读全文。 |
| R014 | C004 的 47–194、523–末尾：精确算子／空间、近左逆、精确余核装配、算术证书说明及局限；P005 FIRST_REPORT 与 P006 REPLAY_COMPLETION 全文。没有重读低块／尾部全部证明，也没有执行原脚本；只引用既有完整重建与完成回执。 |
| R015 | 协调者径向带证明全文；R003 TARGETED_REVIEW 的目录及对应结论／范围段。P002 与 R004 仅按索引和范围确认，不额外称作亲读证明。 |
| R016 | 协调者 007 全文；R003 TARGETED_REVIEW 的 7–40、192–228（相关 §7全文及审查范围）。其他核锁定／事件版本按索引区分，未运行或重审数值证书。 |

除上表外，不把各文件链接出的原件计入本次已读。没有 native fact_get/fact_submit：f654、20f9、0535、d485 在这里仅按用户给定的当前状态作背景，不作为新历史命题的证明或衔接。需要主控做的是准确补录历史接口及第一未付步骤；不把来源覆盖工作误计为原题的新数学闭合。
