# 非空参考障碍附近的容量缺陷：原始文献与转接边界

2026-10-21 UTC（北京时间 2026-10-22）；既有 sub55；**ADVICE_ONLY / PRIMARY_LITERATURE / UNIQUENESS_ONLY**。

这是 stage11n13 的独立文献输入，不是其平行证明、候选 statement 或 verifier gate。固定原题、同一实频率 \(k>0\)、方向 \(d\)、系数为一的 \(p(x)=e^{ikd\cdot x}\) 和完整复 FF4。C043 phase031 的旧 S/P/真实 review 阅读与结论全部保留；本次不重做该证明。stage11a 的有符号伴随缺陷与 sub56 的 C137 基础/review 不在本次范围。

**文献判定。** 对任务给定的光滑体障碍、固定非空光滑参考、共同有界支撑，所读原始结果支持“闭对称差容量趋零 → Dirichlet 空间 Mosco → 完整 outgoing 逆的一致有界性 → 固定原 \(p\) 的 \(H^1\)/FF4 定性连续性”这条应用路线。CHHMB 2021 Lemma 2.5 **已经明确允许任意闭参考子空间，不限于空障碍对应的全空间**；不能把“把该抽象逆引理从空障碍推广至非空障碍”作为新颖性。本文没有找到一条逐字同时写出本项目容量、自由外球迹、DtN、FF4 的现成定理；体障碍空间的具体转接仍须由 stage11n13 写清并接受其工作流程检查。

另一方面，实际场连续性没有自动支付 C137 的**整个壳本征空间**源测试。这里也不能笼统说“只能控制场，不能控制任何分开的源”：各自实际总场的强 \(H^1\) 收敛给出各自弱分布源的 \(H^{-1}\) 收敛；未付的是参考测试的合法表示、可能奇异的测试核，以及全核/方程残差的一致源估计。下面严格区分原文结论、应用判断和仍缺接口。

## 1. 对象与必须保留的假设

记任务的固定参考为 \(A_-^0\Subset A_+^0\)，变化障碍为合法的 \(D_-\Subset D_+\)。各闭障碍都在同一 \(B_R\Subset B_L\subset\mathbb R^3\) 内。使用 C043 的齐次 Newtonian 容量

\[
\operatorname{cap}_{N}(K)=\inf\left\{\int_{\mathbb R^3}|\nabla\eta|^2:
\eta\in C_c^\infty(\mathbb R^3;\mathbb R),\quad
\eta\geq1\text{ on a neighbourhood of }K\right\},
\quad K_\pm=\overline{D_\pm\triangle A_\pm^0}.
\]

下文“容量小”始终是这些 **闭对称差** 的容量小。没有把它换成体积、Hausdorff 距离、边界面积，或一般拓扑条件。

固定球上的正确空间是

\[
H=H^1(B_L),\qquad
V_D=\{v\in H:\widetilde v=0\ \text{q.e. on }\overline D\},
\]

其中波浪号指准连续代表。对本题每个光滑体障碍，它也可用“在 \(D\) 中 a.e. 为零的 \(H^1(B_L)\) 函数”表述，零迹由体障碍的正规性保证。**不能把后一表述无条件搬到任意闭集、裂纹或屏上。** 容量正、体积零的集合仍可携带 Dirichlet 条件；这与 C043 phase032 的既有边界一致。

外球迹不取零。\(H_0^1(B_L\setminus\overline D)\) 会同时在外球施加 Dirichlet 条件，因而不是本题的 \(V_D\)。总场在障碍内延拓为零；散射场是该总场减去固定 \(p\)，在障碍内并不为零。

| 假设/对象 | 本次判定 |
|---|---|
| 维数 | Newtonian 容量转接在本题 \(\mathbb R^3\) 中使用；不混入二维对数容量。CHHMB 抽象 Lemma 2.5 本身无维数限制。 |
| 开障碍与闭障碍 | 物体 \(D\) 是合法光滑开集，物理排除集是 \(\overline D\)；不把二者的任意粗糙版本等同。 |
| 每个边界光滑，但无统一曲率界 | 与所需固定空间/Mosco 方法相容；不是统一 Lipschitz 图册或全局 \(C^4\) 微分同胚假设。 |
| 完整外部连通 | 用于参考完整 outgoing 问题的唯一性；一般闭障碍若留下有界补集分支，必须另查其中的 Dirichlet 本征频率。合法类已排除该外部断连问题。 |
| 内部/壳本征值 | 不要求 \(k^2\) 避开障碍内部或两壁之间壳的 Dirichlet 谱；完整外散射逆不能换成删核的壳逆。 |
| 共同外球 collar | 由统一包围球后再选更大 \(B_L\) 获得，方便固定 DtN 与远场读取。它不是两物体之间的共同分离 collar。 |
| 固定内核、两壁之间的共同分离 collar | 不是场/FF 连续性这条路线的前提；是否需要用于某个 C137 源测试，必须在那个测试的定义域处单独说明。 |

## 2. 首要原文：CHHMB 2021

S. N. Chandler-Wilde, D. P. Hewett, A. Moiola, J. Besson, **Boundary element methods for acoustic scattering by fractal screens**, *Numerische Mathematik* **147** (2021), 785–837，DOI [10.1007/s00211-021-01182-y](https://link.springer.com/article/10.1007/s00211-021-01182-y)。本次使用出版社正式版；卷号是 **147**。arXiv 记录为 [1909.05547v2](https://arxiv.org/abs/1909.05547v2)。

本地：[PDF](../papers/ChandlerWilde_Hewett_Moiola_Besson_2021.pdf)、[提取文本](../papers/ChandlerWilde_Hewett_Moiola_Besson_2021.txt)。

**已完整读过的承重结果：Definition 2.2，p.792；Lemma 2.5 及全证明，pp.793–794。** 在固定复 Hilbert 空间 \(H\) 中，闭子空间 \(W_j\to W\) Mosco，固定有界 sesquilinear form \(a\) 是 coercive form 的紧扰动，且 \(a|_W\) 可逆。则充分大的 \(j\) 上 \(a|_{W_j}\) 一致可逆；对固定 ambient antidual 载荷，其解在 \(H\) 中强收敛到参考解。该陈述没有 \(W=H\)、空参考、屏、平坦性或几何拓扑限制。

这里两个结论要分开：**逆范数对所有载荷一致有界**；**解的强收敛针对固定载荷**。不能把它改写为从 \(H^*\) 到 \(H\) 的逆算子范数收敛。Remark 2.6（p.794）中的更强误差控制另有条件，尤其其子空间包含情形不能直接用于任意双向对称差扰动。一般 Lemma 2.5 没有容量模量或幂次率。

该文后面的具体应用确实是屏问题，须与上述抽象引理区分：

- §§3.1–3.2，pp.797–800，处理 \(n=2,3\) 超平面上的屏，区分相对开屏与紧屏，以及 \(\widetilde H^{-1/2}(\Gamma)\) 和 \(H^{-1/2}_{\overline\Gamma}\)。Theorem 3.2（p.798）的经典开屏表述有相应空间相等条件；Theorem 3.10（p.800）使用紧屏的投影迹表述。不能据此把任意粗糙屏的不同 Dirichlet 定义合并。
- §3.3，p.802，屏单层形式的 coercivity 使用**平坦性**。不能把这一正定性当作体障碍实频 Helmholtz 形式的正定性。
- **Theorem 4.1，pp.802–803**：在固定屏源空间的 Mosco 假设下，单层密度强收敛于 \(H^{-1/2}\)，层势强收敛于 \(W^{1,\mathrm{loc}}(\mathbb R^n)\)。它控制屏的跳跃密度，不是 C137 两壁各自 conormal 或任意壳本征场的源映射。
- Proposition 4.3（p.803）给出递增开屏、递减紧屏和夹逼情形；它不是“体障碍闭对称差 Newtonian 容量小”的逐字定理。

因此本任务应直接消费 **Lemma 2.5 + C043 已有完整 outgoing 形式**，而不是把屏的 Theorem 4.1 改名为体障碍定理。

## 3. 容量与 Dirichlet 空间：Daners 2003

D. Daners, **Dirichlet problems on varying domains**, *Journal of Differential Equations* **188** (2003), 591–624，DOI [10.1016/S0022-0396(02)00105-5](https://doi.org/10.1016/S0022-0396(02)00105-5)；[作者文献页](https://www.maths.usyd.edu.au/u/daners/publ/abstracts/dpert/dpert.html)。本次下载的是大学网站提供的发表版原文，不是综述转述。

本地：[PDF](../papers/Daners_2003_Dirichlet_varying_domains.pdf)、[提取文本](../papers/Daners_2003_Dirichlet_varying_domains.txt)。

| 精确位置 | 原文内容与可用范围 |
|---|---|
| Definition 1.1，p.592，(1.3)/(1.4) | 任意开域的 \(H_0^1\) 零延拓空间的弱闭性与强 recovery，即所用 Mosco 两半。没有连通或统一曲率前提。 |
| **Proposition 6.3，pp.606–607，含证明** | 强 recovery 条件等价于：每个紧 \(K\subset\Omega\) 满足 \(\operatorname{cap}_{1,2}(K\setminus\Omega_n)\to0\)。它只刻画 recovery，不能单独引用成完整 Mosco 定理。 |
| (7.1)，p.608 | Dirichlet 空间用准连续代表在补集上 q.e. 消失刻画；不能用屏的 a.e. 条件取代。 |
| Theorem 3.3，p.598 | 一般固定谱参数处，Mosco 还伴随一致 resolvent 界，才得到相应强解收敛；逐个可逆不是一致界。 |
| **Corollary 4.7，p.602，含证明** | 所有开域在固定有界集合内时，Mosco 与参考 resolvent 条件给出最终可逆及 \(L^2\to L^2\) 范数 resolvent 收敛。此处是 Dirichlet 域问题，不是球面 outgoing DtN 问题。 |
| **Note added in proof，p.622** | 作者明确撤回 Proposition 7.3(2)：Wiener regularity 并不足以推出所述 stability。本笔记不使用该子项。 |

另有一个不能逐字抄用的排印疑点：p.607 的 recovery 证明把 cutoff \(\psi_n\) 印成属于 \(C_c^\infty(\Omega_n)\)，同时要求它在 \(\operatorname{supp}\varphi\cap\complement\Omega_n\) 附近等于一。本次已用 [p.607 页面图像](../papers/Daners_2003_p607.png) 核实这不是文本提取误差。按容量定义，此处应使用 ambient cutoff 再与 \(\varphi\) 相乘；这是本次阅读的局部解释，不是查到的作者勘误，也不等同于作者已撤回的 Proposition 7.3(2)。消费者需写清自己的 cutoff 所在空间，不能照抄这一行。

Daners 的容量是**非齐次 \((1,2)\)-容量**，其定义在 p.606。不能把其数值常数当作 C043 的齐次 Newtonian 常数。在 \(\mathbb R^3\) 的共同有界支撑内，两种容量的趋零可经固定截断/Sobolev 局部化衔接；这里复用 C043 的已有 cutoff 机制，具体写入由 stage11n13 负责。

对于本题的光滑体障碍，闭对称差容量控制提供上述 recovery 所需的小缺失集；另一半还须检查弱极限仍在参考障碍上为零。固定光滑参考使这个检查不需要变化边界的统一曲率。**这是对文献的应用判断，本文不另证该几何引理。** 特别要把 Daners 的 \(H_0^1\) 结果局部化到“只在内障碍取零、外球迹自由”的 \(V_D\subset H^1(B_L)\)。本次未找到把这一步和完整 DtN 问题一次性逐字打包的原始定理。

Corollary 4.7 的 \(L^2\) 范数结论也不能偷换为全 \(H^{-1}\to H^1\) 范数结论。更不能为了套它在外球加零边界，随后要求 \(k^2\) 避开这个人工有界域的谱。

## 4. 其余原始文献：实际读到什么

**Chandler-Wilde–Hewett 2018，屏的弱表述。** *Well-posed PDE and integral equation formulations for scattering by fractal screens*, *SIAM J. Math. Anal.* 50 (2018), 677–717，DOI [10.1137/17M1131933](https://doi.org/10.1137/17M1131933)。已取作者 [arXiv:1611.09539v3](https://arxiv.org/abs/1611.09539v3)，本地 [PDF](../papers/1611.09539v3.pdf)、[文本](../papers/1611.09539v3.txt)。本次读该版 §3.1 的 Definitions 3.1–3.2、Remarks 3.3–3.4、Theorem 3.5（该版 pp.13–14）：弱 Dirichlet 表述与紧支撑载荷的联系，以及其屏域的唯一解。Theorem 3.5 的 Dirichlet 存在性引用 Neittaanmäki–Roach 1987；本次没有继续读该被引论文。**此处编号是 arXiv v3 编号，不冒充发表版编号。** 不拿屏外部天然连通的情形替代任意体障碍外部的检查。

**Demuth–McGillivray 1999，最贴近“对称差容量”的散射文献，但本次只有摘要。** *Capacitary Estimates for the Scattering Phase*, *J. Math. Anal. Appl.* 237(1), 253–271，DOI [10.1006/jmaa.1999.6478](https://www.sciencedirect.com/science/article/pii/S0022247X99964788)，另核对 [Bristol 官方记录](https://research-information.bris.ac.uk/en/publications/capacitary-estimates-for-the-scattering-phase)。出版社摘要明确讨论 \(n\ge3\) 的紧 Dirichlet 障碍，散射相位变化由障碍对称差容量控制，并有相位整数歧义。**散射相位不是固定 \(p\) 的完整复远场。** 全文公开下载未成功；未读定理编号、证明、精确异常频率/连通性假设，因此不把摘要升级为本任务定理。它足以提醒：不能宣称“容量对称差用于非空障碍散射”本身从未出现。

**Rauch–Taylor 1975。** *Potential and scattering theory on wildly perturbed domains*, *J. Funct. Anal.* 18, 27–59，DOI [10.1016/0022-1236(75)90028-2](https://doi.org/10.1016/0022-1236(75)90028-2)。读到出版社摘要/官方书目信息；Michigan 仓储公开访问未成功，未取得可读全文。不以此处二手引述补全某条固定正频率或容量对称差定理。

另作范围筛选而不承重：Fornoni–Rondi [arXiv:2203.04004](https://arxiv.org/abs/2203.04004) 的粗糙域 \(W^{1,p}\)/Neumann 型结果及统一正则类；Rondi 2003/2008 的非光滑/多面体逆散射论文；Baroncini–Fernández Bonder–Spedaletti 的分数阶 \(p\)-Laplacian 域连续性论文。没有把这些文献的 Neumann 正则类、二维拓扑条件、分数阶结论或额外入射数据移入本题。Šverák 1993 与 Buttazzo–Dal Maso 1993 的经典形状文献仅定位到引文/官方元数据，未取得并读其承重原文；不署给它们未经核对的定理。Buttazzo–Dal Maso 的 [SISSA 记录](https://iris.sissa.it/handle/20.500.11767/13238) 标示全文不可公开取得，本次没有请求副本或联系作者。

## 5. 对完整实频 outgoing 问题的应用判定

沿用 C043 F 的固定外球精确 outgoing DtN \(T_k\)、形式与载荷：

\[
a(v,w)=\int_{B_L}(\nabla v\cdot\nabla\overline w-k^2v\overline w)
-\langle T_k\gamma v,\gamma w\rangle,
\qquad
f_p(w)=\langle(\partial_r-T_k)p,\gamma w\rangle.
\]

本次不重新推导 C043 的“固定 \(H\) 上 coercive + compact”分解、全实频 outgoing 唯一性或正确的实际总场方程。具体转接应核清以下三项，而不是另造 reduced inverse：

1. 上述容量假设确给出 \(V_{D_j}\to V_{A^0}\) 的**两半** Mosco，且保留自由外球迹。
2. 固定形式的分解作用在同一 ambient \(H\)，参考 \(a|_{V_{A^0}}\) 可逆。参考的完整外部连通性在这里使用；不是要求壳非共振。
3. 实际原 \(p\) 的载荷恰为同一个 \(f_p\in H^*\)。不先把入射乘/除一个趋零参数，也不丢掉载荷的隐藏 entire 分量。

核清后，Lemma 2.5 的结论就直接适用。若要把“对每个容量趋零序列”写成“对所有足够小容量缺陷的合法几何统一”，需明确作序列化/反证这一步。这样得到的逆界和**固定 \(p\)** 的定性误差模量只依赖固定参考、频率、包围球与固定载荷；不需要统一曲率或固定属。它不等于对整个合法障碍类全局一致的逆界。

固定外球/外 collar 上的观察映射可把实际场的 \(H^1(B_L)\) 收敛转成同一 FF4 规范下的远场收敛。这里可以选择固定的 \(L^2(\mathbb S^2)\) 远场范数；需要更强远场范数时另写出固定外部映射的有界性。它不增加一次测量，也不改用散射相位、模长或不同入射。

对两个参考分别应用，再消费 C136/C137 **独立建立**的参考非匹配，可得到一个定性非匹配邻域。这只说明邻域存在；若要一个可计算阈值或严格的源误差预算，还需相应有效估计。不能从上述引用写出 \(O(\sqrt{\operatorname{cap}K})\) 或任何别的幂次。C043 空参考处对光滑自由场 \(p\) 的具体 cutoff 误差，不是非空参考解在任意变化集合上的同率定理。

这一应用可以容许**抽象的**小容量拓扑改变，只要仍属合法类且满足空间收敛；文献的抽象引理没有固定拓扑要求。它没有制造任何这样的几何，也没有证明一般 CB 对接近某个共焦参考。闭对称差容量小与 \(C^4\) 小不能作单向的普遍强弱排序：薄层的容量未必随 \(C^4\) 距离趋零而趋零。本任务的潜在用途是局部容量缺陷，不是覆盖所有平滑小变形，更不是把局部邻域拼成未经证明的全局路径。

## 6. 场、分别有符号源与全核测试：精确边界

| 所要控制的量 | 所读结果实际支持的判断 |
|---|---|
| 固定原 \(p\) 的两个实际总场/FF4 | 上述 Mosco + 完整 outgoing 路线支持；无需内部分离 collar。 |
| 每个实际物体的弱分布源 | 若实际零延拓总场已强 \(H^1\) 收敛，则 \(\sigma_D=(\Delta+k^2)u_D^{\rm z}\) 可在固定球的 \(H^{-1}\) 中比较；\(u_D^{\rm z}\) 表示总场的零延拓。这是固定连续微分算子的应用后果，不是 CHHMB 的屏密度定理。 |
| 各自实际源对固定 \(H_0^1(B_L)\) 测试的配对 | 随上述分布源收敛；可分别记入两壁及其正确符号。需要先确认所用 conormal 与该分布定义的一致性。无需仅为这类固定测试额外假设分离 collar。 |
| 只知道一个合并源，却要求规范地拆出两部分 | 合并源收敛本身不给拆分。此处能谈两个实际源，是因为分别拥有两个实际场；不能把这点推广到任意壳源序列。 |
| 移动边界上的强 trace/conormal 范数、点值或奇异核测试 | ambient \(H^{-1}\) 收敛不自动控制；需合法的统一测试表示/额外正则性或局部场域保证。 |
| 对全部 \(e\in E_D\) 的 C137 源映射及全部参考方程残差 | 固定载荷的场连续性没有给出这条算子级一致估计，也没有给出 \(E_D=E_0\)、同维或可删核。 |

**最小未付 source-transfer 接口（交给 stage11n13 判断，不在本笔记证明）：** 首先在没有全局拉回 \(F\) 时，合法定义它要消费的 C137 完整有符号源残差，并证明该表达确实保留两壁、全核及参考方程残差。其次，把所需参考测试表示为固定 ambient \(H^1\) 的有界配对，或给出具有统一界且真正收敛的测试/lift 识别。若要保留 C137 的全核证书，还需对整个 \(E_D\) 证明一个趋零源误差乘以其物理场范数的估计，并与**独立取得的原 \(p\) 响应预算**相乘。

对“分别的实际弱源”这一较小接口，可具体检查：所需两壁测试是否可表示为固定 \(H_0^1(B_L)\) 函数；若测试 \(\psi_{D,\pm}\) 随几何变化，则检查该空间中的统一界与 \(\langle\sigma_{0,\pm},\psi_{D,\pm}-\psi_{0,\pm}\rangle\to0\)，并保留原源公式要求的符号。例如测试在 \(H_0^1\) 中弱收敛已是一个充分条件，不必强求其范数收敛。只有统一有界而没有适当配对收敛还不够。此条件说的是现成的实际源强 \(H^{-1}\) 连续性可被哪种测试消费；它没有提供对任意 \(e\in E_D\) 的 C137 源残差估计。

已有实际场的 \(H^{-1}\) 源收敛可以支付固定有界测试这一层，不能替代后一全核残差估计。若测试通过参考内球的层势值/导数实现，其核在源靠近评价区域时可能不再是统一可用的 \(H^1\) 测试。一个共同内核或安全分离 collar 是保证这种表示的**充分接口候选**；不能把它暗藏在容量假设里，也不能未经分析就说所有源表述逻辑上都必须有 collar。最小要求是测试表示与配对的统一合法性，不是先指定某种几何 repair。

如果 stage11n13 只要“两个实际 FF 在独立已知非匹配参考附近仍不相等”，这一全核 source-transfer 引理并非必要。若它报告 C137 源证书也被迁移，则必须额外支付上述接口。本文没有推导 stage11a 的 adjoint 缺陷，也没有替 sub56 补 C137 的基础证明。

## 7. 独立输入与禁止的循环

- **C043 的复用内容**是容量 cutoff/Mosco 机制、完整 outgoing 逆及实际未归一场预算，不是只复用一个“容量到空集”口号。旧卡里的容量无关下障碍、实际上响应、任意竞争者约束和 re-anchoring 均保留；本任务未重证或削弱它们。
- **C137 的复用内容**是参考几何/全核给出的固定测试、原 \(p\) 的真实响应上界，以及“完整源误差 × 该响应上界”的独立性。参考非匹配可以作为输入，因为它已由独立参考机制提供；不得用未知当前 FF 差反定义待付常数。
- **R019 countertest**原样保留：辅助 entire 入射含 \(t\delta_d+h_t\)，除以 \(t\) 并不变成只有单位原子 \(\delta_d\)，完整载荷仍含会放大的余项。实际原 \(p\) 的固定载荷连续性不能被用来界这个变化载荷族。也不能因其存在就否定原 \(p\) 的局部独立预算。
- 从所读文献没有得到一般 CB 对所需的独立小容量输入、全局原源排除或额外覆盖；不存在本次新的 fact 或一般 N 突破声明。

## 8. 实际读取、版本与取得记录

以下行号指本次本地 `pdftotext -layout` 文本，不是 PDF 查看器行号。下载了整篇 PDF 不表示读完了整篇。旧历史 review 的既有覆盖不记作本次新覆盖。

| 材料 | 本次实际范围 |
|---|---|
| 固定任务与授权 | `PROBLEM.md` 1–63；`expert_guidance/GUIDANCE.md` 1–74；`materials/n-priority-c043-c137-20261021/USER_REQUEST.txt` 全一行；`tasks/launch-20261021/N_CAPACITY_REFERENCE_TRANSFER_PROBE.md` 1–42；`OPERATOR.md` 1–68 的当前偏好/授权段。未声称读完 OPERATOR 旧长历史。 |
| C043 当前完整范围卡 | `control/launch-20261021/C043_PLANE_DISTANCE_SOURCE_BUDGET.md` 1–215 全文；其中历史 phase031 S/P180 行及实际 review 的既有完整覆盖原样继承，不重复认领。 |
| C043 原始文献指向 | 固定 `5afeef3da02a27edf671e3b35f90083fd504ec03` 的 `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase031/native_phase_031/LIT.md` 全文；只读该子树条目确认历史曾提及 L.pdf/L.txt，但该归档子树未见这两个文件。对原 P 的另一次截断显示不算新增全文阅读。未重放代码/证书。 |
| C137/R019 既有架构卡 | `literature/notes/N_affine_remainder_architecture_20261021.md` 1–53 全文。消费其中已标明的 C137 proof137–370/Lemmas3–6 与旧 review 范围；本次不声称重新读过原 C137/R019 证明或 review。 |
| CHHMB 2021 正式版 | 文本 **1–45、252–645、647–854、892–1052、2703–2714**；核心 §§2.1–2.4、§§3.1–3.3、Theorem4.1/Prop4.3 相关段。Lemma2.5 及全证明 **429–489**；410–495、935–1002 后又核读。没有读后半数值实验/全部 fractal 构造。 |
| Daners 2003 正式版 | 文本 **1–155、305–414、490–605、805–989、1490–1545、1550–1655**。Prop6.3 及证明、Cor4.7 及证明、p.622 更正均读到；805–910、360–405、560–605、1560–1602 又核读。另完整目读 PDF 第17页/印刷 p.607 图像，核实 cutoff 支撑记号。Theorem3.3 本次读 statement/相邻解释，未读 §9 的完整证明。1490–1545 是所见 Appendix A/B 相邻内容，不作承重引用。 |
| CH–H 1611.09539v3 | 本地文本 **700–770、2368–2383**；arXiv HTML 导论 33–86、§3.1 的 274–349 行。核心为该版 pp.13–14 的弱表述；未读全篇，未核发表版的对应 theorem 编号。 |
| 摘要/元数据级 | Demuth–McGillivray 1999、Rauch–Taylor 1975；Rondi 2003/2008 官方条目；Buttazzo–Dal Maso 官方条目。没有取得这些论文的可读全文，不纳入已读定理列表。 |
| 仅范围筛选 | Fornoni–Rondi 的官方/arXiv 页面中定义与主结果片段；分数阶域连续性作者 PDF 的导论/定义与参考条目；Šverák 仅引文。既有 `2409.06988v2.txt` 1–45 与 `2112.05955v2.txt` 1–35 仅标题范围排除，没有使用其内容。 |

**成功取得的原文：**

1. CHHMB 2021 出版社 [PDF 端点](https://link.springer.com/content/pdf/10.1007/s00211-021-01182-y.pdf) → `literature/papers/ChandlerWilde_Hewett_Moiola_Besson_2021.pdf`；同名 `.txt`。此前先查本项目已有文献文本及 C043 精确归档，没有找到可读的既有副本。
2. Daners 2003 [CMU 大学网站提供的发表版](https://www.math.cmu.edu/~rcristof/pdf/WGSpring17/Daners%20-%20Dirichlet%20problems%20on%20varying%20domains.pdf) → `literature/papers/Daners_2003_Dirichlet_varying_domains.pdf`；同名 `.txt`。
3. CH–H [arXiv v3 PDF](https://arxiv.org/pdf/1611.09539v3) → `literature/papers/1611.09539v3.pdf`；同名 `.txt`。版本日期 2017-09-27；使用其自身页码。

**失败/有限检查：** CHHMB 的 Pavia 端点返回403，随后用出版社成功取得；CH–H 的作者旧域名证书不匹配、UCL 返回503、Reading 下载中断，均未当作已读全文，最后改用 arXiv 完整文件，清除了自己的中断下载残片。Demuth–McGillivray 的出版端点、Rauch–Taylor 的 Michigan 仓储访问未成功；Rondi 全文端点也未取得。没有绕过认证、关闭证书检查或向作者发信。对 CHHMB 标题/DOI 作了定向 correction/erratum 检索，本次未找到对应更正，未把同作者其他论文更正混入；这不是穷尽性保证。Daners 的正文自带 p.622 更正已明确记录。

外部检索只提交公开数学词、作者、题名/DOI；未提交私有任务、几何或历史文本。检索出的非原始转载站没有被用作数学来源。两次定向 theorem-search 未给出可直接消费的精确 outgoing/容量对称差条目，不把未命中说成文献不存在。一次 `gm_search` 返回工具错误，没有得到或消费其结果。

本次没有启动角色/Goal，没有数学计算、几何构造、代码/证书重放、fact_submit、GM/fact/coverage/ROUTES 修改、worker 私有记忆访问或对外发布。写入限于上述公开文献文件与本笔记；所有数学判断仍是交给 main 与 stage11n13 的文献建议。
