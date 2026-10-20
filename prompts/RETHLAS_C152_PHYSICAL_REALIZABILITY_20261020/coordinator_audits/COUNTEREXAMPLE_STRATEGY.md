# C151 后反例策略独立评估与 C152 单一主探针

日期：2026-10-20。角色：总控的独立数学策略复核；未启动用户本地工作流、未写远端仓库。

本文件中重新推导的数学及 C152 设计均为 **COORDINATOR_RESEARCH**，没有新的原生 `correct` 或 Lean 接受。旧结论按其原冻结范围使用，不能由本报告扩大。

## 1. 结论

**不应因 C145–C151 的非局部继续停滞而预设 CB 为假，全面改做反例；应立即改变下一轮研究入口，做一次有边界的真实反例实现判决。** 具体建议是：固定原 quartic 外障碍物 K、原 κ、原 δ，以合法同心缩放族 Dρ=ρK（0<ρ<1）作为唯一探针，决定原物理外场的完整外壁 Cauchy 数据能否在某个真实共振壳域中实现。接受“排除整个候选族”或“构成真正同数据对”两个实质出口。

该任务不把原所有 D 缩成对称 D，也不改变 T_QN。它选择原合法类中的一个明确子族进行一次结果可判断的压力测试；成功排除只报告这一子族，成功构造才是原固定参数反例。历史如果已有对本族、全部重数、原固定参数的实质排除，必须停止重复，冻结一次有明确差异的有限维合法族后再做；不能在运行中无限换族。

为什么值得换入口：C150/C151 新增的都是实际物理源/初始周期的正确工具，但完整 Xi 的区间仍是 [b,b+s_tr]，没有新中部和新实际全场域。已证明某种表示或局部变形失败，逻辑上只能削弱该方法，不能支持“存在不同障碍物同数据”。真实反例必须一次满足 Helmholtz、两条真实零壁、固定 coefficient-one 入射、整个外域的辐射条件和完整复远场相等。当前归档没有提供这样的对象。

## 2. 已读范围与历史去重

本次读过 C151 result.md、C150_SOURCE_LOCK、C151 前轮 TASK 的原对象与量词、C150_ASSESSMENT，及原 charter/handoff。C151 正式 proof 由另一独立轨复核，本报告不替代其逐式数学审查。

一个必须写进 C152 的去重事实：**壳域谱必要性、实虚部独立、重数至少二，以及正确物理迹的 membership 判别，已是旧项目基础，绝不能作为 C152 主要新增。**

实际读取的旧源：

- `collaboration/CHATBOX_HANDOFF.md` 第 4 节，缓存于 `c150_assessment/rules_sources.json`：登记 G-002–G-004 已合并独审；MATH-004 修正了正确 outer physical trace 与 artificial-wall trace 的来源混淆。
- [G003_G004_MULTIPLICITY_CHAIN.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/rounds/R000/p0_g002_g004/account_B_candidate/G003_G004_MULTIPLICITY_CHAIN.md)，已逐式读其远处两个相位序列论证；本地 `history_G003_G004_MULTIPLICITY_CHAIN.md`。
- [MATH-004 PREN2_MEMBERSHIP_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/PREN2_MEMBERSHIP_AUDIT.md)：A.2 明载 q_plus∈T_+E ⇔ 同数据，q_plus 是外障碍物自身物理全场的法向迹。A.3 的 q_tilde 来源不同，其错误替换留下混合 DN 余项。本地同名 history 文件。
- 同目录 `CONSTRUCTION_OR_COUNTERMODEL.md`：精确球壳混合 DN 模型明确只是路线反机制；不能叫真实散射反例。
- [MATH-005 RESULT.md](https://github.com/ddd99-debug/single-far-field-root/blob/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/RESULT.md)：旧固定候选头已陈述固定 k,d 的实解析环面对、恰好二重谱、破除共同对称、正物理迹距离局部族。本次只读该头结果，不重新认证其最终接受链。它不覆盖固定本轮 quartic K 的全部 homothetic 壳族及全部重数。
- [R000 hostile audit](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/rounds/R000/audit/R000_TAKEOVER_HOSTILE_AUDIT_REPORT.md)：旧球壳 m=1 benchmark、特定对称 doublet 排除、PRE-N2 及未经支付的谱/迹链接均有明确范围。不能把这些升成任意高重数 quartic 壳族排除。

默认分支的关键词搜索没有返回结果，这**不**证明所有历史分支都不存在相关定理；上述内容来自实际已知路径的精确读取。C152 首步应只做针对本族/全部重数的必要去重，不再广泛重读所有技术史。

## 3. 原参数和真实反例的精确接口

原对象保持

\[
P(x)=\sum_{j=1}^3(x_j^4+x_j^2)-1,\qquad K=\{P<0\},
\]

以及已固定的 κ>0、δ∈S²，入射 p(x)=exp(iκδ·x)。令 U_K=p+U_K^s 为 K 的实际声软散射总场，定义

\[
g_K=\partial_{\nu_K}U_K\big|_{\partial K}.
\]

此 g_K 是旧 MATH-004 所要求的 **q_plus**，绝不能换成某个未知内障碍物场在人工外墙的法向迹。

对任一原合法 D 且 Dbar 紧包含于 K，令 A=K\Dbar，

\[
E_\kappa(A)=\{w\in H_0^1(A;\mathbb C):(-\Delta-\kappa^2)w=0\},
\qquad T_Aw=\partial_{\nu_K}w|_{\partial K}.
\]

真实严格嵌套反例的精确条件是

\[
\boxed{\quad A_D^\infty(\cdot;\kappa,\delta)=A_K^\infty(\cdot;\kappa,\delta)
\iff g_K\in T_AE_\kappa(A).\quad} \tag{3.1}
\]

必要性由 Rellich 和外域 UCP 将两物理场识别，取 w=U_D|_A；两条真实边界零迹给 w∈H0¹，外壁导数恰为 g_K。充分性要求真实 w：在 A 用 w，在 K 外用 U_K。两侧外壁 Dirichlet 迹都为零、按同一 ν_K 的法向迹相同，故分布 Laplacian 无外壁面源；胶合场在整个 D 外求解 Helmholtz、在 ∂D 为零，并在无穷远保持 p 加原 outgoing scattered field。外 Dirichlet 唯一性使它就是 U_D。内壁法向 ν_D 和壳域外法向相差负号，不能在 Green 计算中丢失。

对当前 homothetic 族，壳域明确连通且光滑，不需要非规则差异域的额外拓扑猜测。一般 D 的版本须保留原连通外域并付清壳域各分量的接触/胶合；这不是本主探针的新增负担。

仅有 κ²∈spec(-Δ_A^D) 远不够；恰好二重或高重也不够。需要固定 g_K 的完整函数 membership。不能在共振处偷用不存在的普通 Dirichlet-to-Neumann 逆；采用整个 eigenspace 与 Cauchy trace relation 即可。

### 已知二相必要性及其限制

真实反例的 Re w、Im w 实线性独立。若 a Re w+b Im w=0，则在原连通 D 外用 UCP 得到 a Re U_D+b Im U_D=0，沿 x=tδ 以 κt 分别为 0 和 π/2 模 2π 取无穷序列，系数一平面波加 O(t^-1) 强迫 a=b=0。因此 dim_R E_R=dim_C E_C≥2。这是旧 G-003/G-004，不是新增。

同理，g_K 的实虚部在任何非空开外壁片上都不可能常实比例：该比例加零 Dirichlet 数据给边界 Cauchy 唯一性，再回到同一远处相位矛盾。这个局部表述仍不能证明 g_K 不属于更大的实迹空间。

不能把 U_-(z)=overline(U_+(bar z)) 当成第二个 outgoing 入射实验。它是同一物理数据的共轭相位历史；辐射方向也随共轭改变。

## 4. 选定候选族 Dρ=ρK 的具体价值

设 0<ρ<1，

\[
D_\rho=\rho K,\qquad A_\rho=K\setminus\overline{\rho K}.
\]

K 的 Hessian 为 diag(12x_j²+2)>0，故该族是严格嵌套、光滑实解析、材料连通、边界连通、外域连通的原合法障碍物族。这里的凸性和对称性是**被试对象自身**的事实，不是给原任意 D 偷加假设。对一般 D 的最终目标没有改变。

这个族也位于旧输运尚未处理的真实几何分支：在自然坐标支持点

\[
A=(\rho r_{\rm ax},0,0),\qquad
r_{\rm ax}=\sqrt{(\sqrt5-1)/2},\qquad \nu=e_1,
\]

原支持坐标 α=β=0，所以对原 t=(0,t2,t3) 有 C0=αt2³+βt3³=0。C150 完整源种子可以覆盖这一退化，但 C149–C151 的 C0≠0 全 Xi 短程运输不能直接传给它。本探针不宣称闭合旧内盘箭头。

### 4.1 只作准备的严格有限共振约化

记 λ_n(ρ) 为 Aρ 的有序 Dirichlet 谱，按重数排列；记 λ_n(K) 为 K 的谱。对每个固定 n：

\[
\lambda_n(\rho)\ \text{在 }(0,1)\text{ 连续且严格递增},\quad
\lim_{\rho\downarrow0}\lambda_n(\rho)=\lambda_n(K),\quad
\lim_{\rho\uparrow1}\lambda_n(\rho)=+\infty. \tag{4.1}
\]

这不要求有序谱穿越重数点时解析。

**严格递增的证明。** 若 ρ1<ρ2，则 Aρ2⊊Aρ1，零延拓 H0¹(Aρ2)⊂H0¹(Aρ1)。假设第 n 个本征值相等为 λ，取 Aρ2 前 n 个本征函数张成空间 V；它在 Aρ1 的 Rayleigh quotient≤λ。Aρ1 的严格低于 λ 谱空间维数小于 n，故存在非零 v∈V 与该低谱空间正交。谱展开给其 Rayleigh quotient≥λ，故必须恰为 λ 且 v 是 Aρ1 的 λ-本征函数。但 v 在新增开环带为零，连通 Aρ1 上 UCP 矛盾。

**连续性的证明。** 写 K 的径向边界 r=R(ω)，Aρ 的 r∈(ρR(ω),R(ω))。将一个固定 ρ0 的径向参数线性送至 ρ 所对应区间，得到光滑微分同胚；其拉回能量和质量二次型在每个紧 ρ 区间上一致连续。对固定有限维试探空间及 min–max 双向比较即得 λ_n 连续。

**ρ↓0 的证明。** 域单调性给 λ_n(ρ)≥λ_n(K)。取 K 前 n 个本征函数，用在半径 cρ 内为零、2cρ 外为一的光滑截断相乘，使其在 ρK 上为零。三维中截断的梯度平方积分为 O(ρ)，体积误差 O(ρ³)；本征函数在原点邻域光滑有界，因此截断使有限维子空间的 H¹ 能量和 L² Gram 矩阵收敛。min–max 给 limsup≤λ_n(K)。这明确支付三维点容量零，不把二维或正容量孔洞极限混入。

**ρ↑1 的定量证明。** 令 Rmax=max R(ω)=sqrt((sqrt21−3)/2)。对每条射线令 v(r)=r u(rω)，双端零迹给

\[
\int_{\rho R}^{R}r^2|\partial_ru|^2\,dr
=\int_{\rho R}^{R}|v'|^2\,dr
\ge {\pi^2\over(1-\rho)^2R(\omega)^2}
\int_{\rho R}^{R}|v|^2\,dr.
\]

积分并保留非负角向能量，得到

\[
\lambda_1(A_\rho)\ge {\pi^2\over(1-\rho)^2R_{\max}^2}. \tag{4.2}
\]

故所有 λ_n→∞。该低/薄壳排除只是边界准备，不可充当 C152 主成果。

于是若

\[
N_<\ =\#\{n:\lambda_n(K)<\kappa^2\},
\quad\mathcal R=\{\rho\in(0,1):\kappa^2\in\operatorname{spec}(-\Delta_{A_\rho}^D)\},
\]

则 R 有限，且有更精确的重数预算

\[
\boxed{\quad \sum_{\rho\in\mathcal R}\dim_\mathbb C E_\kappa(A_\rho)=N_<,\quad
\#\mathcal R\le N_<.\quad} \tag{4.3}
\]

每个满足 λ_n(K)<κ² 的有序谱支恰穿过 κ² 一次，等于或高于 κ² 的起始谱支从不在正 ρ 处相交。注意不同 n 的根可能重合，那正是不能删除的重数块。

### 4.2 有限对称轨道的真实物理门槛

令 H=O_h 为 48 个带符号置换矩阵，作用于空间函数为 (R_hf)(x)=f(h^-1x)。K 与 Dρ 均 H-不变。由实际外 Dirichlet 唯一性：

\[
U_{K,h\delta}(x)=U_{K,\delta}(h^{-1}x),\qquad
U_{D_\rho,h\delta}(x)=U_{D_\rho,\delta}(h^{-1}x).
\]

若原 δ 下有同数据，则坐标变换已推出每个 e∈H·δ 的同数据，无须新增测量或另选输入。相应壳域 w_e=U_{Dρ,e}|Aρ 属于 Eκ(Aρ)。

**线性独立性。** 若 Σ_e c_e w_e=0，UCP 使 Σ_e c_e U_{Dρ,e}=0 于整个 Dρ 外。于是 Σ_e c_e exp(iκe·x)=O(|x|^-1)。选方向 v 使有限个 e·v 两两不同，沿 x=tv 取长区间均方平均；交叉项平均趋零，误差也趋零，得到 Σ|c_e|²=0。因此这些场复线性独立。

映射

\[
\mathbb C[H\cdot\delta]\longrightarrow E_\kappa(A_\rho),\qquad
\mathbf e_e\longmapsto w_e
\]

既单射又 H-等变，因为 R_h w_e=w_{he}。真实反例必须使 **整个轨道置换表示**嵌入本征空间，强于仅重数下界：

\[
\dim E_\kappa(A_\rho)\ge q:=|H\cdot\delta|.
\]

原 δ 的三个绝对坐标均非零且互异时 q=48；坐标轴方向 q=6；其他稳定子类型按真实 δ 计算，不能把原 δ 换成“generic”。若 δ 为坐标轴，六点置换模按常用 O_h 记号为 A1g⊕Eg⊕T1u，需分别支付 1、2、3 维分量同在 κ² 的谱块。generic δ 时置换模为 H 的正则表示，每个复不可约表示须至少出现其自身维数次。

这是一种从单一假设经真实几何对称推出的多场后果；**它不同于把共轭 U_- 认作第二个 outgoing 入射场**。也不能倒过来只凭表示重数就断言原物理迹 membership。

结合 (4.3)，具有足够总维数的候选半径至多 floor(N_</q) 个；表示类型不足者还可剔除。但 q、有限根数和谱预算仍只是准备，不能算主要反例进展。

### 4.3 独立反检：缩放的准确三维远场恒等式

由 x=ρy 缩放实际外问题，有

\[
U_{\rho K}(x;\kappa,\delta)
=U_K(x/\rho;\rho\kappa,\delta),
\]

从三维 scattered asymptotic 的 1/|x| 系数得到

\[
\boxed{A_{\rho K}^\infty(\widehat x;\kappa,\delta)
=\rho A_K^\infty(\widehat x;\rho\kappa,\delta).} \tag{4.4}
\]

因此原固定 κ 的候选 condition 等价于 A_K(κ)=ρA_K(ρκ)，逐个观察方向准确相等。右侧的缩放频率是同一候选的数学恒等，不是允许更换原 κ、增加测量或利用随机频率。单个 ρ 的一次相等不能在 ρκ 处迭代，不能凭解析频率依赖从一点推出一段相等。

## 5. C152 非平凡主命题及明确验收

### 主命题 Hρ

对原符号固定 κ,δ 和整个 0<ρ<1，判定

\[
\boxed{\quad g_K\notin T_\rho E_\kappa(A_\rho)\quad\text{是否对所有 }\rho\text{ 成立}.\quad} \tag{5.1}
\]

原问题对所有合法 D 的无限维量词在这里没有被同义改写：本轮只处理已冻结的一参数物理候选族，且 (4.3) 将需真正检查的共振事件数严格有限化。此结果只能排除本族；不能升级 T_QN。

对每个仍存活的真实共振半径 ρ*，取 E 的任一实正交基 φ1,…,φm，ψ_j=Tρ*φ_j，定义

\[
G_{ij}=\langle\psi_i,\psi_j\rangle_{L^2(\partial K)},\qquad
b_i=\langle\psi_i,g_K\rangle,
\quad \mathcal D(\rho_*)=\|g_K\|^2-b^*G^{-1}b.
\tag{5.2}
\]

外壁 Cauchy UCP 保证 Tρ* 单射，故 G 正定；它是有限维完整空间的 Gram 矩阵，不是随意截断子空间。D=0 当且仅当完整 membership。若基非正交，只要线性无关，式 (5.2) 同样是准确投影距离。

**准备工作不等于主要验收。** 重新证明 (3.1)、(4.1)–(4.4)、G 正定、重数≥2 或≥q、笼统说“D≥0”，都不能作为本轮数学推进完成。特别不能用“取 ℓ=(I−Π)g_K”自造 separator 后，把未证明的 ℓ≠0 当结论，这正是历史已有防火墙。

### 出口 A：真正的族排除

对 R 中每个共振块，给出独立、完整且有正余量的证书，证明至少一项：完整轨道表示不嵌入，或 D(ρ*)>0。后者可以由明确构造的连续线性泛函 ℓ 来完成：证明 ℓ(Tρ*E)=0 且 |ℓ(g_K)|≥η>0；或直接给完整投影距离的严格下界。ℓ 的选择与非零性必须从实际 PDE/谱/物理数据导出，不能依赖待证结论。

最终必须覆盖所有共振块，而非最容易的一重谱、非共振点、低频算例或初始正 collar。若使用计算，完整谱隔离、全重数、尾项、误差和实际物理 trace 必须严格认证；有限模式、有限观测角、浮点近零不够。κ,δ 未给数值时按原符号参数处理，不得自行挑有利数值。

### 出口 B：真正反例

给出某个原 ρ*∈(0,1) 与完整精确 w∈Eκ(Aρ*)，证明 Tρ*w=g_K（函数级准确相等），再完整执行 (3.1) 的胶合与外域唯一性。必须明确合法障碍物 Dρ*≠K、同一固定 κ,δ、系数一入射、原 outgoing 条件、所有观察方向的复远场一致。若成功，这就是原 T_QN/CB 的真实反例；这时才有充分理由把后续主力转入反例机制解释和独立复审。

### 最强可审的非终局出口

如果全族判决不能完成，仍允许 `CHECKPOINT`，但最多接受如下有明确数学含量的局部推进：

1. 在一个实际仍可能承载完整轨道表示的共振块上，严格证明 D(ρ*)≥η>0，排除一个此前未排的**真实共振候选/明确参数子族**，同时列出尚存块。只报“附近有正余量”不够，必须先支付该块实际正下界；
2. 精确反驳一个本轮明确使用的谱/全迹 shortcut，并给出仍属原 K、原 κ,δ、原 Dρ 族的对象，清楚指出只排除了该 shortcut，未构成同数据对。

如果连这些也没有，不应制造进展标签：冻结一个首个未决共振块，记录其已付谱隔离/表示结构、真实 g_K、准确剩余全迹非零或匹配命题。若共振块定位/谱隔离尚未完成，第一箭头就停在这里，不能虚构“有限列表已经求得”。这种失败对战略有价值，因为它显示转向反例并未绕过实际物理数据门。

禁止以一般辅助 H0、任意 Helmholtz 局部解、驻波、共振存在本身、两个实特征函数、有限模式拟合或旧复表示失败作为上述出口 B。也不为了让本轮必有“成果”而把准备定理改称主结果。

## 6. 相位/通量方面哪些直觉不能用

令 J=Im(overline(U)∇U)，真实 Helmholtz 解满足 div J=0。Dirichlet 墙上 U=0，故 J 的边界迹为零。这不会与外部的真实平面波加散射场矛盾：无穷远通量包括 incident–scattered 交叉项，完整守恒正会抵消 outgoing 的正项。只保留散射通量并声称能量严格正，等于丢掉原平面波补偿。

真实内壁是同一个实际继续场的 Re U=Im U=0 共同闭曲面。一般两实方程的“余维二”只是 generic 几何启发，不能排除异常共同零因子产生二维面。已存在的外壁 ∂K 本身就是例子。反过来，一个任意 Helmholtz 场有两张零墙也不能支付它的系数一平面入射与 outgoing 外延。

因而最值得寻找的是完整 g_K 与壳域 eigentrace 空间之间的可证不相容，或一份完整匹配证书；不是更多初始法向、一般源族或任意局部零面的改良。

## 7. Hongyu Liu 2024 在此决策中的准确作用

原始论文：[arXiv 全文](https://arxiv.org/html/2408.10132v1)，出版社 [DOI 10.3934/cac.2024014](https://www.aimsciences.org/article/doi/10.3934/cac.2024014)。本次实际打开全文；网页检索 ref 为 `turn119view1`，根如需外部引用须自行打开。

Theorem 2.1 先固定不同障碍物对，再对随机频率或方向表述可区分概率为一；其依据是固定差异域的离散谱和有限维本征空间。它不许可把“对每一对，坏参数零测”换成“存在一个参数同时排除全部不可数多对”。本轮 (4.3) 也依赖先固定具体几何族；它不能把一般 D 的谱例外自动清空。

这篇文章支持严守谱与量词的工作方式，不支持猜想为假的结论，也没有给当前原固定 κ,δ 的真实反例或 C151 内盘新继续域。

## 8. 给总控的最后建议

下一轮停止为尚未增长的完整 Xi 继续追加外围初始工具；保留其已审内容和首个缺口，作为封存的继续路线。C152 做上述一次真实候选族判决，并在输入里明确旧二重谱、membership、局部非碰撞族都不是新成果。

全面转向反例应有更强触发证据：一个原合法物理候选通过全迹门且只剩有限可审胶合步骤，或真正精确反例。C151 没有这类证据。当前合理行动是**改变研究机制并允许正反两种结论**，继续对结论本身保持中立。
