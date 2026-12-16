# 三维 CB 一般轴向严格嵌套 N 研究导读

**INCOMPLETE — OPEN · 已按操作者要求暂停 · 2026 年 12 月 16 日**

**一般轴向严格嵌套唯一性尚未判定。** 没有覆盖全部合法几何的证明，没有合法精确反例。没有可送交独立全链审核的完整候选。本目录的数学推导按研究原稿保存，未获独立全链核验。旧长期目标继续暂停，未启动 X 或下一阶段。

[原题](problem.md) · [阶段状态](STATE_DELTA.json) · [逐轮记录](state.md) · [按文件检索](manuscripts.tsv) · [按编号检索](../../map-index.tsv) · [下载完整阶段包](CB-nested-N-20261216.zip)

## 问题与最短阅读路径

固定任意 $k>0$、单位方向 $d$ 和唯一入射 $p(x)=e^{ikd\cdot x}$，系数恰为一。两声软材料非空、有界、开且连通，完整边界紧致、光滑、连通、嵌入且单侧，各自外域连通。$\overline A\subset B$，A 绕平行于 $d$ 的直线旋转不变，可碰轴或离轴。比较三维 Helmholtz 方程与 Sommerfeld 出射条件下的完整复远场。

若相同，Rellich 引理和唯一延拓给出外侧共同总场。绕 A 的轴作无穷小旋转，生成元消去入射和共同外场。在 B 的整壁上，非零法向导数点稠密，所以生成元处处切于壁，B 同轴。设 $\Omega=B\setminus\overline A$，$E_k$ 为其完整轴对称 Dirichlet 本征空间，$q_B$ 为实际纯入射总场在外壁上的外法向导数。限制及反向拼接给出已知条件

$$
F_A=F_B\quad\Longleftrightarrow\quad q_B\in\partial_{\nu_B}E_k .
$$

有限维只保证该像闭。**仍缺的一步**是从全部本征模态同时满足的关系，推出真实纯入射压力到该像的距离严格为正，或者精确实现零距离。前一阶段的非扁平估计不能排除正常厚度的多重共振壳。

时间有限时，按顺序读 [两壁配对](NPJ57-exact-pair.md)、[严格代价差](NPJ57-strict.md)、[光滑修正为何消失](NPJ57-all-orders.md)、[能读出修正的交叉配对](NPJ57-mixed.md) 和 [真实扰动反检验](NVP56-actual-corrugation.md)。这五篇说明最接近原题的进展及其限度。

## 一　同一对压力的两种检验

取 $D=A,B$。用 $P_D$ 把出射检验解在完整壁上的 Dirichlet 数据送到 $e^{ikr}/r$ 的角振幅，故实际散射振幅为 $f=F/(4\pi)$。用三维表面积，轴对称约化保留 $2\pi\rho\,ds$ 和轴上正则条件。令 $K_D=P_D^*P_D$，对壳层模态 $u$ 及其材料外法向迹 $q_D^u$ 定义

$$
H_D^\lambda=(K_D+\lambda I)^{-1}q_D^u,\qquad
Z_D^\lambda=P_DH_D^\lambda,\qquad
G_D^\lambda=\langle q_D^u,H_D^\lambda\rangle .
$$

- [NPJ57-1](NPJ57-exact-pair.md) 给出全空间恒等式。假设真实匹配，取 $u_*$ 为共同总场的壳层限制。$\overline{u_*}$ 对应的角泛函为 $4\pi z(-d)$，$u_*$ 对应 $4\pi z(d)-2ik\langle f,z\rangle$。这里 $z$ 为检验振幅，内积第一槽取共轭。两者不可随意交换。
- [跨壳传播](NPJ57-clearance.md) 和 [角阶截断误差](NPJ57-transition.md) 进入 [NPJ57-4](NPJ57-strict.md)。令 $2n\log n=\log(1/\lambda)$，$\lambda\downarrow0$。对 $u=\alpha u_*+\beta\overline{u_*}$ 且 $|\alpha|^2+|\beta|^2=1$，原稿导出 $G_B^\lambda-G_A^\lambda\asymp n^2/\log n$。常数依赖固定几何。这一差值不等于 $q_B$ 到壳层法迹像的距离。其他模态另见 [NPJ57-7](NPJ57-inertia.md)。
- [NPJ57-8](NPJ57-all-orders.md) 说明两壁角泛函若同时加上同一光滑密度，差值的改变量对每个固定 $N$ 都为 $O_N(n^{-N})$。只靠严格正号或任意多阶幂次渐近不能识别系数一纯平面波。独立给两壁指定同一方向取值泛函也会出现差值。
- [NPJ57-5](NPJ57-mixed.md) 保留内外最优检验场的交叉项。取共轭模态、$\mu=\omega\cdot d$ 和 $Q=1-\mu^2$，若入射允许附加光滑 Herglotz 项，记由此产生的入向球面振幅为 $a_-$，在真实共同压力前提下有

$$
\lim_{\lambda\downarrow0}\langle Z_B^\lambda,Q Z_A^\lambda\rangle
=4k^2\int_{\mathbb S^2}(1-\mu^2)|a_-|^2\,d\omega .
$$

纯入射时右侧为零，非零光滑修正时严格为正。尚无从双壁本征条件迫使右侧为正的推导。[NPJ57-6](NPJ57-oscillation.md) 给出交叉密度在纯方向检验下不断增加的变号数。不能以物理压力零点有限限制这些随参数变化的检验场。

## 二　其他物理路线与反检验

| 原稿 | 提供的信息 | 推论的界限 |
|---|---|---|
| [N73 整壁径向导数](N-oblique.md) | 单壁一阶角模的实边界系统恢复两支轴向平面波，壳层非齐次系统保留全部模态 | 必须选定唯一的正向波，并同时满足两壁零迹 |
| [N92 全谱恒等式](N-background.md) · [N97](N-delay.md) · [N99](N-uniform-order.md) | 保留内障碍物，辅助频带上出现非平行响应。允许模态重选时有局部频带积分下界 | 频带积分为正仍允许预定频率恰好为零 |
| [N458 绝对压力](N-phase-pressure.md) · [六项检验](NVP56-six.md) | 真实额外壁给出严格的压力贡献。另一个系数能在相应前提下检出附加入射 | 两个贡献位于不同系数，不能由一个的正号推出另一个非零 |
| [真实外扩扰动](NVP56-actual-corrugation.md) · [低阶版本](NVP56-absolute.md) | 保持每个真实单体的纯入射，边界与全远场收敛时，所考察的压力项仍可改变 | 远场收敛不等于完全相同，没有得到等数据形变 |
| [NHC56-7 有限点精确插值](NHC56-finite.md) | 同一紧源、完整方程及指定纯入射仍允许任意有限组相容的局部零壁检验 | 在各候选壁上另有指定非零点，不能充当反例 |

## 三　复子午面延拓的条件与剩余情形

这条路线涉及不同的解析延拓情形。下列估计需要各稿的前件，不把单叶、有限扩张、路径长度或锥管估计加到原题上。

1. 从 [N287](N-continuum-start.md)、[NLG49-4](NLG49-first.md)、[NHI50-1](NHI50-instant.md) 核对单叶有限扩张情形及其标记。由 [N442](N-first-moment.md)、[N460 两支指数](N-two-planes.md)、[N462](N-three-children.md) 至 [N464](N-exponential.md)，短迹对数最大值的尾概率有 $Ce^{-cn}$ 型上界，也得到普通标记上相应的平方根指数矩。这里只得到某个正指数，不能直接覆盖任意所需增长率。
2. [N466](N-frozen-record.md)、[N468](N-radial-price.md)、[N470](N-discount-record.md) 处理沿真实零点路径的高变量增长。N470 在其余假设下把低变量弧长条件放宽到任意速度的 $o(1)$。物理直径小仍可能有长距离绕行，见 [螺旋反检验](NDX57-spiral.md)。
3. [频率展开](NDX57-grid.md)、[相消](NDX57-cancellation.md)、[定量估计](NDX57-projective.md) 给出缩径横越的限制。归一化分母是系数绝对幅之和，缺少由真实场反控该和的估计。[振荡次数](NHR57-bands.md) 与 [角测度界](NHR57-angular.md) 依赖早期控制及整条锥管内的短迹界。[局部例子](NHR57-sector.md) 和 [加入真实正弦分量的检验](NHR57-seed.md) 未让余弦分量来自同一真实出射源，也没有两张完整合法壁。

这些结果仍留下长路径、管内大增长、谱相消和未归入上述延拓情形的几何。不能由一个延拓分支的估计推出一般 N。

## 四　原件、失败记录与核验状态

- [冻结基线 c7ec798](https://github.com/ddd99-debug/single-far-field-root/blob/c7ec7988e694b1bf815cdbe741c1c68911bab80c/map.md) · [21 份源文件及摘要](baseline/sources.tsv) · [上阶段已核验结果](../cb3d-axial-20261215/README.md)。关于同轴性、完整本征空间、几何排除和纯入射分别查 [R2467](baseline/R2467.md)、[R1240](baseline/R1240.md)、[R2470](baseline/R2470.md)、[R2506](baseline/R2506.md)。[R998](baseline/R998.md) 用于真实混合入射双壁反检验，[R1697](baseline/R1697.md) 用于涡旋反检验。历史核验只适用于原稿的量词。
- [研究时序](state.md) 中的运行状态按时间保留，以末条暂停记录为准。[原生目录](native-memory) 有 1,381 条推导或尝试、731 条失败记录、31 条中间命题反检验。计数不表示定理数量。[逐轮失败汇总](rounds.md) 可按 NR 编号定位。[原生核验记录](native-memory/verification_reports.jsonl) 为空。
- [文件目录](manuscripts.tsv) 列出 901 份 Markdown 研究稿、5 个计算脚本和 3 份文本输出。按编号查根目录合并索引时筛选路径前缀 `research/cb3d-nested-20261216/`，原生 JSONL 行号从 1 起。原稿与原生记录若有多版，先核对 [修正记录](native-memory/immediate_conclusions.jsonl) 和相应失败条目。体积较大的文件可从阶段包离线检索。
- [文件摘要](SHA256SUMS.txt) 覆盖包内文件，校验表自身与 ZIP 除外。解压后在本目录运行 `python verify-package.py` 可核对摘要、原生记录数量和暂停状态。文件一致性检查不承担数学证明核验。

最后一组 N-DX57、N-PJ57 在最终消息返回前因网络权限中断，按已保存原稿分别收录到 NDX57-05、NPJ57-8。N-HR57 收录到 NHR57-6。此处按操作者指令收束，未安排自动续跑。
