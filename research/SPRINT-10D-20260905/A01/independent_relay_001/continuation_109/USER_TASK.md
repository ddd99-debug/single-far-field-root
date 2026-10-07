# C109：真实出射 DtN、临界解析领圈与实际零控推进

版本：2026-10-04 / 网页研究提案。本文不是已完成的 C109 数学结果或运行收据。

## 0. 精确状态、目标和授权界限

冻结 C108：c10bb40d20fb2b72b48fe07bce5ef1169f13f5e4。
此前 C107：775d031945188554f909ac1c3d1db8028b8598ca。
C105 精确局部分支：277867aac075f0a6a9f4a4e3110963e00f26f08a。
C095 局部基础：d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5。

仓库：ddd99-debug/single-far-field-root。
研究根 R=research/SPRINT-10D-20260905/A01/independent_relay_001/。
同一 topology Goal/native reference：01a0fb2c-a632-7ac3-bb69-45d6ec7d9611。
旧多组件 Goal：01a080e3-282a-72b1-9b37-66bc1ef76205，保持 paused。

通过既有支持接口核验最新增量、RESUME、实际绑定和自有在途状态；若已存在本轮增量，先读后决定，不能重跑覆盖。网页没有启动本地进程或写入 GitHub。

CB、SC 两个完整目标不变：三维、固定 k>0,d、同一个系数一 p=exp(ik d·x)、全部声软壁与实际出射响应、各自外域连通。CB 要整个材料与边界连通；SC 另有材料单连通。优先研究的轴对称严格嵌套球状子类不是全类归约。辅助 g=(1-t)q_z+tp 的零控状态不是原 p 端点。

## 1. C108 的结果怎样继承

P：指定有限星形连接族的响应收敛和排除是旧方法的应用，AUTHOR_RESEARCH。P2 REMOTE_NODE_FOLLOWTHROUGH_004 必须连同 REMOTE_NODE_ADDENDUM_005 阅读。固定远端壁片在受控 ambient C2 形变之前必须 EXACTLY 不变；小振幅或薄 collar 支撑不代替此条件。不能泛化为所有连接失败。

H：在 C105 已到达正 t 状态 S0（弧参数 s*/4）上，候选推导出同一解析宽度的一阶多项式增益、正确有序主部和紧余项。其领圈前提仍用旧小形变前向 Neumann 估计证明。完整相位乘子不得与 Q^{-N} 交换后丢为紧项。只得到指数零或紧扰动，不能推出高行或零控有限核心可逆。

上述 H 内容尚无独立非作者审查或 fresh。它是待核验研究输入，不是已接受的新定理。seed 上界错误及修订 H005、失败脚本记录、重构 attempts 文本的 BYTE_ACCOUNT 均保留；重构文本不能记为原始字节恢复。

本轮停止自动扩写：小星形连接、近共同壁排除、固定双柄残差求逆、固定正则化下界、一般 Toeplitz 指数定理、旧 C105 内局部步、任意新薄几何排除。

## 2. 本轮的数学优先级

首选研究目标是移除 H 领圈论证中“对旧球足够小”的唯一使用点，得到由实际、可检查的几何和正问题数据支撑的新估计；随后尝试把它用于真实零控集合。

注意两项禁止的循环：
1. 不要求作者在开始研究前已经提供旧 SECTION 外精确状态。可以先对一个真实几何类证明先验估计，再由已有状态构造新的状态。
2. 不能把所要证明的临界领圈有界性、归一化传播可逆性、符号非零性、核心可解性藏入同一“几何包络”的假设，然后称为解决。

可列为明确独立输入的例子：实际解析嵌入及其逆的界、复 meridian 域、M/J 的合法分支和非零性、实流体领圈、Q 的紧区间、固定外球上真实 outgoing 正问题逆界。若普通正问题逆界也不能建立，明确记录为前置缺口。目标要求的临界指数权估计不能以“正问题可解”替代。

非小几何仅表示不必接近原球，不表示允许失去嵌入、源遮蔽、边界正则或解析域。

## 3. 必须读取的精确证明和定向查重

C108/RESULT、PRIOR_COMPARISON、RESUME。
C108/topology_T013/authors/H/：
- ACTUAL_STATE_AND_OPERATOR_001.md
- H_OPERATOR_DERIVATION.md（含完整主部、两低行、实际常数行）
- FLUID_COLLAR_GAIN_002.md
- ACTUAL_MULTIPLIER_COUNTERTEST_003.md
- SCOPE_AND_GAUGE_ADDENDUM_004.md
- SEED_BOUND_REPAIR_005.md 及原失败版本
- SOURCE_CORE_FOLLOWTHROUGH_006.md

C095/phase089/manuscript/appendices/analytic_foundations.tex：gauge、outer-condition、Green kernels、exact-width transfer、corrected r=0,4 Leibniz；以及实际 infinite_inverse。
C105/PROOF 的完整相关共同参数域、实际弧、物理恢复与固定空间预算。
C102 实际 tail/core 与 multiplier 原件；由 C107 索引定位，不猜路径。

复用 C107 corpus/claim 索引，围绕 DtN principal symbol、Riccati、critical width、collar、compact transfer、ordered multiplier、Toeplitz、head-tail 等准确命题作定向查重。不重新枚举整个仓库，也不宣称已完成全部未读语义范围。标准 Riccati 恒等式、紧算子例子、标量因子分解不计新颖性。

公开阅读线索（不是未读即可导入的定理）：
- Galkowski–Toth, Pointwise Bounds for Steklov Eigenfunctions, arXiv:1611.05363v3。研究紧实解析流形的 harmonic/Steklov 延拓；不能直接代替此处 fixed-k 外域 Helmholtz 的全输入临界权估计。
- Hu–Nicholls, Analyticity of Dirichlet–Neumann Operators on Hölder and Lipschitz Domains, DOI 10.1137/S0036141004444810。已核实摘要强调 sufficiently small deformation，不能当作现成非小变形定理。
网页本次仅核对公开摘要/出版页，没有阅读上述完整证明。需要正式调用必须本地读取准确全文与假设。

## 4. 把“临界宽度”写成一个具体待证式

在每个真实 admissible meridian 构形中，沿用 C108：
- r=exp(s), s_- = log Q, D=log(1/Q)>0；
- y=exp(s/2)sqrt(M_r) w，其中 w 是同一真实 outgoing 解；
- A_sigma^p 是全部轴对称球谐系数的指数权空间，p=1/4；
- H=sigma+D；选 delta>0 满足 H+2delta<H_ret；
- X_r（1<=r<=exp(delta)）在 A 的真正流体中，不是新材料壁。

目标是证明一个非循环的实际界

 sup_(s_-<=s<=delta) ||y(s)||_(A_(sigma+s-s_-)^p)
      <= C_col ||y(s_-)||_(A_sigma^p).                       (C1)

常数应写明怎样依赖几何、delta、Q、固定物理逆和可用解析域；不要求数值值，但不能只说“由连续性有限”。若只能证明较小权的 subcritical 版本，准确写其指数损失，不能称为 C1。

C108 已在旧图内证明：给定 C1 及实际 conormal r=0 的一阶损失，完整归一化 transfer 满足

 K^± = sqrt(Q)I + R^±,
 R^±: A_sigma^p -> A_sigma^(p+1).

这是一阶多项式正则增益，不是两阶、不是角模截断，也不是 trace class。对角嵌入的 singular values 是 (n+1)^(-1)。任何后续 bounded multiplier 组合只按已证明的空间和次序使用；不得自动宣称仍有同样简单的输出投影尾界。

边界因子必须保留。C108 碰到的项为

 (ell+1) exp(-(2ell+1/2)delta).

基础上界为

 sup_(ell>=0) (ell+1)exp(-(2ell+1/2)delta)
     <= exp(3delta/2)/(2e delta), delta>0.                 (C2)

它来自对 x exp(-2delta x) 求上界，是标准代数。它仅说明这套估计的界会随 delta->0 恶化，不证明真实逆必按 1/delta 发散。不能由 delta=0 的失败删除领圈边界项，亦不能用普通物理 H1 有界代替 C1。

## 5. 新的具体攻击入口：真实 gauged DtN 的主部，而非抽象 Fredholm 重述

旧精确 gauge 的局部恒等式是

 y_ss - A^2 y + W_Phi(s)y = 0,
 A=N+1/2,
 W_Phi=k^2 exp(2s)J + (J/M^2-1)/(4(1-mu^2)).              (R1)

两极的除法可去性、实际法向和面积乘子必须依原式保留。代数式可在满足相应映射条件时直接重验；旧近球证明中的可逆性不能同时无条件搬出旧图。

令 B_Phi(s) 是 X_exp(s) 外部真实 outgoing 解的 GAUGED Dirichlet-to-radial derivative 算子，使用同一 transported angular coordinate。不要混同物理 T、含面积 Lambda 和 gauge 后 B。

在足够光滑的稠密输入上，若 moving-s 求导已被实际正问题证明，则由 (R1) 应有

 partial_s B + B^2 = A^2 - W_Phi.                         (R2)

写 C=B+A，则等价为

 partial_s C - A C - C A + C^2 = -W_Phi.                 (R3)

(R2)-(R3) 在本任务中是待严谨实现的研究接口，不是已证明的非小几何估计。
必须从真实 exterior family/right-side field restriction 得到它，不能任取算子 Riccati 方程的某个解并称 outgoing DtN。外域辐射选择、所有低模与真实作用域不可丢失。

建议检验：在正确的复角域/解析权上，B 的 order-one principal part 是否能准确与 -(N+1/2) 抵消，从而将剩余项降为真正低阶；或者证明所需同宽结论受到哪一种实际复几何/非局部项阻碍。

重要：
- C108 可用的一阶 conormal 损失仍是有效现状；不得无证明改成零阶差。
- 普通 Sobolev ΨDO 的 order 降低不自动给 EXACT analytic width boundedness。
- 微分形式 Riccati 不自动给解、不自动排除 poles 或给可控常数。
- 需要实际外域分支；不以双 Dirichlet 壳 inverse 替代 outgoing 边界问题。
- 必须处理 meridian 两极，不能只在远离轴的局部高频区证明后宣称全局。

一个实际测试是球面：B_l(s)=1/2+x H_l'(x)/H_l(x), x=kb exp(s)，其真实正半径分母不为零，逐模满足
 partial_s B_l+B_l^2=(l+1/2)^2-x^2。
附带脚本只检查这条代数及 (R3)，不是新数学或临界宽度证明。

允许采用其他精确 outgoing parametrix / layer-potential 方法；不强迫 Riccati 路线成功。选择应由实际推导，而非术语新颖程度决定。

## 6. 领圈之后不能省略的主符号、有限核心与实际源

若新的 C1 真正成立，保留 C108 的有序项

 C_Q(f)=Q^(-N) M_f Q^N.

在 weighted harmonic representation 中其 symbol 在 outer width H 取值，而非 inner sigma。ACTUAL_MULTIPLIER_COUNTERTEST_003 已说明两者之差一般不紧。真实 source/phase/gauge 因子的顺序不能更换。

完整高行候选形式

 W_sigma B_S W_sigma^(-1)=T_lambda(S)+K_S

需要独立重建。lambda 非零且 winding=0 至多提供 principal inverse 和 Fredholm index；K_S 可以制造有限核。例 I-P（P rank one）与 I 只有紧差，仍不可逆：这只是标准逻辑检查。

实际有限核心必须包含：全尾 Schur 反馈、两项 low compatibility、weighted constant、true barycenter、Qdot 的均值重建及原源变化。不能用 Q1/Q2 的增广 inverse 给 u/chi 的 zero-control core 冒名。新的核出现时保留全核与对应实际强迫，不预设始终只剩两维。

零控路径的源为

 f_true=t_dot(p-q_z)+(1-t)(q_z,u u_dot+i q_z chi_dot+z_dot Dq_z),
 D=partial3-i,
 L(X_A,X_B)+M f_true=0.

两源控制 c_sec 以及 dot c_sec 必须确为零；source center 项只计一次。只解高行而留下低行不算真实修正。遇到核心奇异，允许 source-relative range、分歧参数化或非线性度数，不以未证的简单根作为前提。

## 7. 从先验估计到真实状态：不要把两者的等级混合

探索可以先在普通合法几何类上证明 forward theorem，不要求每个几何都是双零壁。
随后需要与 C105 真正的精确状态相接，产生以下证据之一：

A. 新的非小几何临界估计及其适用范围，确实改变旧小扰动限制；若尚不能产生新零控状态，标为工具进展，不称 terminal bridge。
B. 在真实已达正 t 状态上取得新的完整 source/core/tail 上界，执行一个由新估计保护的合法非线性步或状态区域。严格区分新依据与重用旧 SECTION 小步。
C. 原 p 有限合法 CB/SC 精确端点，或相应全类唯一性候选。
D. 实际几何/实际源上的新阻断，精确说明只阻断哪项推论，不升级为全类失败。

不要求必须用单调 t 作全局坐标。累计控制至少分别跟踪：正解析域、delta 领圈、完整 inverse/actual source core、物理分离与不同性、嵌入/通道、源位置及辅助源消失。

算出源尾很小，或在普通 Sobolev 意义下 smoothing，不足以推出 A/B。
只写 (R2)、Fredholm alternative、条件性“若估计存在则继续”，不算 A。
所有 C105 已有局部解析性、实际弧和 finite step 均明确记为旧 G1。

## 8. 角色、预算与审查

继续同一主控。最多三位研究作者：
H-forward：实际外域 gauged DtN、临界 collar、非小几何常数；
H-full：有序相位主部、实际有限核心、精确源及非线性恢复；
Attack/prior：独立试验 critical-vs-subcritical、极点/逆序、真实作用域、旧证据查重。

Attack 是研究作者，不因其反攻击角色就自动成为独立非作者审查。
当前 H 结构要成为新定理承重，必须由后续两个未参与作者推导的上下文完整核查；不由旧 fresh 标签背书。

有限上限为新统一 T0 起 12 小时，不要求用满。约 90 分钟检查具体公式和旧依赖；约 3 小时按实际结果选择 Riccati/精确 parametrix 或另一真实方法。不要把短检查点当作“此前必须先有可达性”的入场门槛。

预留至少 3 小时给成熟结果的独立审查和安全收尾。没有成熟承重结论时，不为仪式感启动 fresh；可交作者推导和准确失败。禁止以新特殊族排除或标准代数临时替换目标以获得通过。

数学角色维持既有显式 Astra/ultra 请求配置；外层保持当前选择，真实上游模型/队列 UNKNOWN 照实。无模型测试、无安装、无正常服务重启、无新平台/额外收费、无数据库修改。

新增浮点散射、MFS、配点、扫描、阻尼优化、数值继续、大型区间穷尽均为零。允许必要精确符号/有理检查和旧证书定向核对。公开文献全文可定向读，未读假设不导入。

## 9. 交付与最终状态

交付：
- READ_SCOPE_AND_PREDECESSORS.md（准确全文/部分/未读范围）
- GAUGED_DTN_AND_CRITICAL_COLLAR.md
- ACTUAL_CORE_SOURCE_AND_STEP.md
- CLAIM_DIFFERENCE.md（正确性、语料内增量、终端作用分开）
- ATTEMPTS_AND_REPAIRS.md（包括失败假设，原件不改）
- STATEMENT/PROOF/完整依赖（只有成熟时）
- REVIEW_COVERAGE/实际 fresh 绑定（只有实际发生时）
- RESULT/RESUME/受支持 Goal 与原生进程的独立收据、实际回读/哈希记录。

RESULT 第一段用普通中文写四件事：
1. 原 p 下是否有新的合法不同对/近根；
2. 是否扩大了实际零控状态范围；
3. 本轮新增工具究竟在哪些假设下成立；
4. 下一条未证步骤。
“NO_NEW_TERMINAL_BRIDGE”可以保留机器标签，但不能替代这四句。

保持 C064、原工作树/index、本地分叉、C093—C108冻结原件、旧拒绝/接受、canonical 和 PR91。仅本轮新目录可按既有授权私有追加归档。执行完通过支持接口暂停同一 Goal 并回读；旧 Goal 不变。主控、子角色、验证请求分别记实际状态。
不自动启动 C110，不公开、不合并、不顺手推送未授权历史。
