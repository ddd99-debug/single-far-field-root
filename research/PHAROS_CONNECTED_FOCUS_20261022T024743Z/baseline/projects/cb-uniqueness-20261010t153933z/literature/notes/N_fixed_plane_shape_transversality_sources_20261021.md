**固定单位平面波、实形状参数与外零点横截性：有界原始来源核查**

2026-10-21 UTC · 既有 sub57 · SOURCE / ADVICE_ONLY · UNIQUENESS_ONLY。

**结论：NO_NEW_SOURCE；本次取得的独立实际场输入数为零。** 在下述有限检索及两篇原文的实际阅读范围内，没有找到一个定理，对先定的同一 \(k,d\) 和系数为一的 \(p(x)=e^{ikd\cdot x}\)，证明真实声软障碍的实形状参数在每个实际外零点具有二维实控制秩，并据此给出指定 \(C^\infty\) 障碍族中的残余横截性。Kirsch 付款的是已有的形状微分接口；Smale 付款的是满足前提之后的抽象工具。把二者相接的实际秩条件仍未付款。这是本次检索结果，不是文献不存在此定理的断言，也不是该秩条件的反证。

本次不重复先前针对给定总场的确定性 R2 搜索，不把泛型结论代入任意给定障碍。任务所述 a16 的 W 消费者、b8 的 C142 延拓机制均仅作接口背景，本次未重审其证明或改变验收状态；原一般 CB 目标与 N 优先级不变。

**准确的首个未证输入。** 对同一实际障碍 \(D\)，令 \(q_D[p]=\partial_\nu U_D[p]\)，\(\nu\) 从材料指向外域，\(P_D\) 为完整连通外域的出射 Dirichlet 解算子。这里 \(P_D\) 是数学解算子，不是新增的物理入射数据。真实形状方向 \(h\) 是实函数，已有公式为

\[
 v_h=U'_D[h]=-P_D\bigl(hq_D[p]\bigr).
\]

所查找而未找到来源的条件是：在所指定合法参数邻域中的每个 \(D\)，对每个 \(x\in G_D\) 满足 \(U_D[p](x)=0\)，均有

\[
 S_{D,x}:C^\infty(\Gamma_D;\mathbb R)\longrightarrow\mathbb C_{\mathbb R},
 \qquad h\longmapsto v_h(x),
 \qquad \operatorname{rank}_{\mathbb R}S_{D,x}=2. \tag{S}
\]

等价地，须在该真实形状切空间内找到两个实方向，使其两个复取值实线性无关。一个障碍处、一个零点处的秩核验不等于整个参数邻域的 (S)。\(q_D[p]\) 必须保留为同一原单位平面的真实完整壁源，不能换成自由复密度，不能把 \(h\) 复化为物理形状自由度，也不能只在 \(q\ne0\) 的部分壁上宣称已覆盖整个控制问题。空间中开稠密点的秩二不保证实际零集落在那里。

共享记忆检索已遇到旧 \(\texttt{ccec61f8b1a236b2}\) 的一般流体秩与明确范围限制；这里只作为去重线索，没有新读其证明或使用它支付 (S)。C054 的实 Green/Poisson 核与真实 \(q\) 乘法问题仍留给既有 sub55；本次没有读取该历史原稿或预报其结论。

**原文一：Kirsch 的确切支付范围。** A. Kirsch, *The domain derivative and two applications in inverse scattering theory*, Inverse Problems **9** (1993), 81–96，期刊版。Theorem 2.1，p.83，在 \(N=2,3\)、固定 \(k,d\)、\(C^2\) 障碍壁及实 \(C^2\) 向量形变 \(a\) 下，给出全观察方向远场导数；它来自出射场 \(v\)，满足 \((\Delta+k^2)v=0\)、整壁迹 \(v=-(a\cdot\nu)\partial_\nu U\)。正文证明三维情形：固定外截断边界的 DtN，拉回移动外域，求 material 导数后减去 \(a\cdot\nabla U\)。p.88 Remark (a) 还给出 Eulerian 差商在每个外域紧子集上一致收敛。[原始期刊 PDF](https://www.sam.math.ethz.ch/~hiptmair/Seminars/SHAPECALC/Papers/KIR93.pdf)

同页 Lemma 2.2 讨论的是形状导数到**全远场**的单射；其印刷形变类附有 \(a\cdot\nu\) 只有有限个零点的限制，不能将该限制挪给 \(q\)，也不能将结论扩大成任意向量形变的单射。证明关键是先由零远场经 Rellich 得 \(v\equiv0\)，再用整壁乘积。单点的 \(v(x)=0\) 没有这一步。因此该 lemma 不给 \(S_{D,x}\) 的满射性；Theorem 2.1 及其紧集收敛也不自行给所需联合参数映射的全部高阶正则性。

**原文二：Smale 给的是条件工具。** S. Smale, *An Infinite Dimensional Version of Sard's Theorem*, American Journal of Mathematics **87**(4) (1965), 861–866，出版扫描版，DOI 10.2307/2373250。§1 的总体约定是连通、可数基的 Banach 流形。Theorem (1.3)，p.862：若 \(f:M\to V\) 为 \(C^r\) Fredholm 映射且 \(r>\max\{\operatorname{ind}f,0\}\)，其临界值集为第一纲；Corollary (1.5) 给正则纤维的维数。这里的“几乎所有”是 Baire 范畴意义，不是概率或测度结论。证明 pp.862–863 利用有限维核／余核的局部化、隐函数定理、局部 proper 性和有限维 Sard，再作可数拼接；主定理不另要求全局 proper。本文没有声软散射、原平面波或实形状控制秩定理。[出版扫描原文](https://people.math.harvard.edu/~dafr/M392C-2018-MorseTheory/Readings/Smale.pdf)

以下是**适用性核对，不是本次已经建立的泛型性定理**。取参考外域 \(G_0\)，以实环境微分同胚 \(\Phi_\eta\) 表示 \(D_\eta=\Phi_\eta(D_0)\)，并考虑

\[
 \mathcal E(\eta,y)=
 \bigl(\Re U_{D_\eta}[p](\Phi_\eta(y)),
       \Im U_{D_\eta}[p](\Phi_\eta(y))\bigr),\qquad y\in G_0.
\]

正确的总映射前提是 \(D\mathcal E\) 在 \(\mathcal E^{-1}(0)\) 满射。若将 (S) 作为充分输入，仍须解释它与这个前提的接口：在基准参数处，拉回的参数导数包含
\(v_h(y)+\nabla U(y)\cdot V_h(y)\)，而非仅 \(v_h(y)\)；空间方向必须同时保留，或为所审紧区域选择合适的外域坐标。不能将 Eulerian 与 material 导数混用。

若在合法 Banach 图册中补齐上述满射及联合 \(C^r\) 正则性，则标准的拟用对象是零集到参数空间的投影
\(\pi:\mathcal E^{-1}(0)\to\mathcal A\)，而不是直接把无限维到 \(\mathbb R^2\) 的 \(\mathcal E\) 称为 Fredholm。此投影拟有指标 \(3-2=1\)，所以 Smale (1.3) 的调用要求 \(r>1\)。这些是拟用框架的假设核对；本次没有替实际散射映射证明全部前提。

| 必须落实的接口 | 本次可确认的边界 |
|---|---|
| 固定照明与实参数 | 所有参数处仍是同一个严格单位 \(e^{ikd\cdot x}\)。改变方向、频率、复边值或随机 Helmholtz 对的横截性不能代入 (S)。 |
| Banach 参数与正则性 | 可考虑足够高的有限整数阶 \(C^m\) 法向图册，明确其可数基与联合 \(C^r\) 散射映射；本次没有给出可调用的最小 \(m\) 或现成正则性定理。不要把一次形状可微直接写成 \(r>1\)。 |
| \(C^\infty\) 的拓扑 | Smale 原篇的 Banach 定理不能直接套到 Fréchet 形状空间。在某个 \(C^m\) 空间残余，也不能直接推出与光滑形状的交在 \(C^\infty\) 拓扑残余。可行的消费证明须另做保光滑的有限维扰动与每个紧集上的开稠密论证，或给出准确适用的 Fréchet 定理。 |
| 整个移动外域 | 在固定 \(G_0\) 选可数紧穷竭，例如同时限制 \(|y|\le j\)、\(\operatorname{dist}(y,\Gamma_0)\ge1/j\)，在各紧集的开邻域证明所需结论，再取可数交。只证明一个紧区、一个观测点或一个有限采样集均不够。若改用统一远场无零半径，也须在形状邻域内另证统一性。 |
| 原边界的排除 | 图册始终取开外域；不把原 Dirichlet 壁放入 R2 的零集条件。壁上切向导数为零，两实梯度均沿法向，空间秩至多一；拉回场在固定参考壁上恒为零。不能靠泛型扰动消掉这张必有的零壁。 |
| CB 与拓扑 | 同一局部环境微分同胚图册保留材料、整边界及自身外域的连通性，并固定原嵌入类型；这只说明参数选择可以保持 CB，不给 (S)。不得只在球、星形或 handlebody 图册完成后覆盖所有 CB；也不得默许不同拓扑由一条光滑路径连接。 |
| 量词与消费者 | 即使以后证得某指定族的残余 R2，所得仍是该族中的泛型参考条件。转成 a16 的 W 输入及完整条件唯一性，须按其全部其他前件消费；不能据此给定任意 \(D\)，不能凭连续性传到全部 \(D\)，也不能从泛型障碍对可区分推出一个固定障碍对所有竞争体可区分。 |

上表不新增一串 worker 子任务；它记录一个候选独立输入 (S) 及其若要成为泛型参考定理时不可省略的消费条件。现有来源没有支付 (S)，因此本次不建议仅凭导数公式或 Sard–Smale 名称将该方向升级为已可用的参考族。也不把完整实场的有限返回问题重新命名为横截性成果。

**检索、版本与真实阅读账本。**

- 先查共享记忆。显式项目短名调用一次报错，随后默认项目绑定查询成功；查询包括 `fixed plane shape transversality real shape derivative total field zero Kirsch`、`shape transversality fixed plane total field zero`、`transversality Kirsch generic rank`。结果用于确认已有导数／范围限制与去重，没有读取 worker-local memory 或改写 GM。
- 完整复用任务指定三笔记：[实际总场零集输入](N_actual_total_field_zero_input_20261021.md)、[实际形状源演化](N_actual_shape_source_evolution_20261021.md)、[Kirsch 接口](Kirsch_1993_shape_interface_20261021.md)。本次不是第二次确定性 R2 结果。另读当前 PROBLEM、GUIDANCE、OPERATOR 当前授权与偏好；任务包 RESEARCH_REVIEW 前55行、SOURCE_MAP 前45行只作固定输入范围核对。旧自己的 complex-zero 笔记仅作去重，不作本次新来源。
- 三轮公开 theorem 查询分别针对“固定单平面、泛型形状的横截外零点”“实壁变化使实际零点取值满射”“固定频率域扰动的复总场正则零值”。服务有返回，但结果主要是角点、透射场、谱分裂、调和临界集等，未提供所需定理；不把无关命中当作证据。
- 公共网页窄查组合了 `total field / transverse zeros / shape derivative / nodal sets / obstacle scattering / generic / parametric transversality`，并跟进 Banach 参数定理原文。最接近的障碍泛型题名为 Haoren Xiong, [arXiv:2105.07494v3](https://arxiv.org/abs/2105.07494v3)，页面最后修订 2022-09-09；仅核摘要／版本，其对象是散射共振的泛型简单性，不是固定实频实际总场的空间零点。未下载或声称读过其证明。Henry 的章节及相关综述仅检索定位，未作为定理依据；未展开第三篇原文。
- **Kirsch 实读：** 已有文本 §2，印刷 pp.82–88，Theorem 2.1 的完整证明及 p.88 remarks／Lemma 2.2；复用页图直接核 p.83 和 p.88。§3–4 未重读。已有 [PDF](../papers/Kirsch_1993_domain_derivative.pdf)／[文本](../papers/Kirsch_1993_domain_derivative.txt)，PDF SHA256 `626e3d69b0ce94f6a7f8d0584d29c048a16994e642444cfb721ea7303cd48e34`；没有重复下载／提取。DOI 网页本次不可达，原文仍可从已存期刊扫描与 ETH 地址核对。
- **Smale 实读：** §1 pp.861–863，含总体假设、(1.3)、(1.5)、(1.6) 及主证明；p.862–863 页图核对 OCR 遗漏。§2–3 非本次承重阅读，不依赖其非线性 PDE 或 degree 应用。新增 [PDF](../papers/Smale_1965_Sard.pdf)／[一次提取文本](../papers/Smale_1965_Sard.txt)及两张核图；PDF SHA256 `a92ccd113a3243c788e5beb33f2560f489f6148cb7db840fa6e392f075350dbb`。版本为 1965 出版扫描，封面标明 JSTOR 2018-10-17 获取时间，不是 2018 新版。
- 两个原题名加 `erratum / correction` 作了窄查，没有见到直接相关更正条目；这不声称勘误穷尽。已核 GUIDANCE 的 do-not-cite 段；没有使用其中禁用或失效的旧状态替代数学证据。
- 仅新增本札记和 Smale 阅读资料；没有 actor、Goal、fact_submit、数学计算／证书、形状构造／优化、私有记忆访问、根记录／GM／事实图编辑、账户模型更改或对外通信。PDF 下载、文字提取和页图渲染仅用于原文阅读。

本有界调查结束。缺口仍是同一原 \(p\) 与真实 \(q_D[p]\) 下的实际零点实控制秩及其合法参数空间实现；没有新参考族、W 输入或一般 CB 唯一性结论。
