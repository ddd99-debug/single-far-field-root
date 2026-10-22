**完整 Cauchy 数据、Maslov / Duistermaat 指标与原始固定源：定向筛选**

记录时间：2026-10-22（Asia/Shanghai）。执行者：原 sub4 home。任务：[helper_cauchy_data_maslov_screen_20261021.md](../../tasks/helper_cauchy_data_maslov_screen_20261021.md)。

**结论：本轮给出零个新的合格 worker 探针。** 这是下列实际读到的原始文献与既有项目接口之间的筛选结果，不是“全部辛几何方法不可能成功”的定理，也不关闭一条常驻路线。本轮没有提出或证明新定理，没有提交事实、分配 worker、启动其他 actor，亦没有进行数学计算。

最值得保留的正面发现有两项：共振点的完整 Cauchy 空间可以用线性关系和 Lagrangian 子空间处理，不必先删去核；2026 年 Duistermaat 文献确有只用谱区间端点表达谱移的定理，不能一概归为“必须观察整条路径”。但前者没有排除指定源的交，后者的主谱移定理有有限亏指数限制，且结论仍是完整谱计数。这些文献没有支付从“完整交空间”到“原始系数一平面波所选实二维平面受到额外限制”的那一步。

本文是辅助阅读意见。外部定理尚未作为本项目的依赖通过 verifier；既有 fact 的使用范围在末尾单列。

**1. 筛选对象与已经支付的入口**

只讨论任务指定的假想严格嵌套情形。记内障碍为 \(D\)，外障碍为 \(\Omega\)，
\[
A=\Omega\setminus\overline D,\qquad
\Sigma=\partial\Omega,\quad \Gamma=\partial D,\qquad
K_A=\ker_{\mathbb R}(-\Delta_A^D-k^2).
\]
保留完整 \(K_A\)，不设其维数为二。环域的外法向在 \(\Sigma\) 是 \(\nu_\Omega\)，在 \(\Gamma\) 是 \(-\nu_D\)。因此完整法向迹是
\[
\mathcal N_Aw=(\partial_{\nu_\Omega}w|_\Sigma,\,
                   -\partial_{\nu_D}w|_\Gamma).
\]

按指定的 [plane_annihilator_boundary_source_audit.md](plane_annihilator_boundary_source_audit.md) 基线，同数据时原始总场 \(U=u+iv\) 在环域中的两实相属于 \(K_A\)，并线性独立。待约束的是带有原始复组合的
\[
P_U=\operatorname{span}_{\mathbb R}
       \{\mathcal N_Au,\mathcal N_Av\}\subset\mathcal N_AK_A,
\]
不是任选的两条核向量，也不是两次独立入射实验。

原始源的准确入口仍然是同一个
\[
p(x)=e^{ikd\cdot x},\qquad
q_\Omega=\partial_{\nu_\Omega}p|_\Sigma
             -\Lambda_{\Sigma}^{\mathrm{out}}(p|_\Sigma),
\qquad
q_\Omega\in T_\Sigma(K_A\otimes_{\mathbb R}\mathbb C).
\]
这里外域 DtN 使用材料指向流体的法向，且 \(T_\Sigma w=\partial_{\nu_\Omega}w|_\Sigma\)。系数一、固定 \(d\)、固定 \(k\) 均保留。这个源响应公式、完整 Calderón 源线及最后的交条件已由指定审计支付；本文不把重写它们算作新进展。

在完整实边界相空间中，记 \(\mathcal C_A(k^2)\) 为全部实弱 Helmholtz 解的 Cauchy 数据，\(\mathcal D=0\oplus H^{-1/2}(\partial A)\) 为 Dirichlet 平面。对应接口是
\[
\mathcal C_A(k^2)\cap\mathcal D
=\{(0,\mathcal N_Aw):w\in K_A\}.
\]
这里的完整交空间与其中由外域选出的 \(P_U\) 是两个不同层次。仅保留无标架实平面还会忘掉指定复组合 \(q_u+iq_v\) 的归一化；任何声称“固定源敏感”的应用都须随平面保留这一信息。

**2. 候选一：完整椭圆 Cauchy 空间与 Morse–Maslov 公式**

**原件与适用条件。** Latushkin–Sukhtaiev，*The Maslov Index and the Spectra of Second Order Elliptic Operators*，实际使用 [arXiv:1610.09765v1](https://arxiv.org/abs/1610.09765v1)，Hypothesis 3.1、Theorems 3.2–3.3；另核读 §5.1 的抽象边界三元组版本。以下号码均指 v1。其平滑有界域、形式自伴一致椭圆算子、参数 \(C^1\) 与自伴实现假设，在本任务的有界光滑环域拉普拉斯情形不要求凸性或简单核；实现的定义域还须包含于 \(H^1\) 图空间。Fredholm 与 Morse 公式另有相关区间避开本质谱、统一下界以及边界平面连续性要求。

**实际定理与证明机制。** Theorem 3.2 把完整本征核与 Cauchy / 边界平面的交对应；Theorem 3.3 将端点 Morse 指数之差表示为 Maslov 指标。证明用迹映射、唯一延拓、自伴性与闭值域，再沿谱参数和算子参数围成矩形作同伦；谱方向交叉型是其约定下的负 \(L^2\) 范数平方。§5.1 保留同样的完整空间机制，而非选定源向量。[原文](https://arxiv.org/pdf/1610.09765v1)

**原始源入口与本任务判断。** 可在固定物理 \(k\) 后，对 \(L=-\Delta-k^2\) 引入辅助谱参数。这是合法数学工具，不是新增测量。把 \(u,v\) 放入交空间，交叉型在其张成空间上给出体积 Gram 型；这一确定符号允许该交存在，并给出穿越方向，不会使交消失。它没有包含 \(d\) 或外域所选 \(q_\Omega\) 的额外不等式。

直接把 \(P_U\) 替换一个完整 Lagrangian 平面也不合法：它只是完整边界相空间中的有限维各向同性子空间。若要做辛约化或补成 Lagrangian，需要交代约化、补空间、Fredholm 性，以及原始复源如何被保留；论文没有替本问题提供这些步骤。

**首个未支付箭头。** 从完整交叉型或完整 Maslov 数，得到专门针对实际 \(q_\Omega\) 的、非循环的固定源限制。只要求证明上述交为空，仍然是原目标的重述，不是更弱探针。

**反压力。** 已知 \(m=\dim K_A\ge2\) 与谱方向确定符号并不矛盾；核维数信息已属于既有基线。fact d485c004149d13c6 进一步排除“不看入射类别便用一般指数/正则性排除实际嵌套零壁”的泛化，但该 fact 只有实多波源，不能用来反驳原始两相源命题。判定：没有新增固定源限制。

**3. 候选二：双侧 Cauchy 数据的拼接与相对指标**

**原件与适用条件。** Cox–Jones–Marzuola，*Manifold decompositions and indices of Schrödinger operators*，[arXiv:1506.07431v2](https://arxiv.org/abs/1506.07431v2)，2016-01-12 版本，Theorems 1–2、§3–§4。设置是紧致可定向流形、Lipschitz 分割超曲面、实势与文中的度量假设，外边界各完整分量取 Dirichlet 或 Neumann 自伴条件；本任务只考虑其平滑欧氏特例。

**实际定理与证明机制。** 在双倍边界空间中保留两侧全部 Cauchy 数据 \(\mu(\lambda)\)，用耦合平面 \(\beta(t)\) 插值。Theorem 1 不排除共振，并给出
\[
\operatorname{Mor}(L^G)
=\operatorname{Mor}(L_1^N)+\operatorname{Mor}(L_2^D)
 +\operatorname{Mas}(\beta(t);\mu(0)).
\]
证明用拼接、完整核对应、紧性/Fredholm 估计及矩形同伦。Theorem 2 把指标化成 DtN 惯性差时另要求两侧 Dirichlet 在零点均非共振；不能删除此条件。[原文](https://arxiv.org/pdf/1506.07431v2)

**原始源入口与本任务判断。** 这是比单侧边界形式更合适的完整反馈框架，不能因“有共振”便否决 Theorem 1。但 \(\beta(t)\) 控制耦合边界条件，定理没有选择系数一平面波产生的那一对实迹。辅助耦合路径可以用于论证；从一个同数据端点推得整条路径仍同数据则不被授权，也不由定理推出。

若截断外域后加实自伴边界条件，尚需证明它精确保留辐射响应；把精确 outgoing DtN 直接称为这些定理中的自伴边界条件同样不成立。两种操作都不能默默替代原问题。

**首个未支付箭头。** 在保留完整内壁响应与真实外域辐射后，得到对实际源迹的约束，而非对全部耦合谱的计数。Theorem 2 的非共振公式不能用于绕过这一箭头。

**反压力。** 指定的 C093–C095 审计已保留同平面波有限材料照明及联合反馈闭合的正面机制；因此“两侧交必因自由输入/反馈而不可能”不是可接受推理。那些三维历史结果本身也不能作为二维事实。判定：没有新增固定源限制。

**4. 候选三：共振 DtN 作为完整自伴线性关系**

**原件与适用条件。** Behrndt–ter Elst，*Dirichlet-to-Neumann maps on bounded Lipschitz domains*，JDE 259 (2015), 5903–5926，[作者提供的正式版](https://www.math.tugraz.at/~behrndt/BehrndtterElst15.pdf)，DOI 10.1016/j.jde.2015.07.012。使用正式版 Proposition 4.1、Proposition 4.8、Theorems 5.2、5.7、5.10；域有界 Lipschitz，维数至少二，实 \(L^\infty\) 势。预印本号码不同。

**实际定理与证明机制。** 对所有实 \(\lambda\)，完整 DtN 是自伴线性关系，且
\[
\operatorname{mul}\mathcal D_A(\lambda)
=\{\partial_{n_A}h:h\in\ker(A_D-\lambda)\}.
\]
其定义域是与这些法向迹正交的 Dirichlet 数据；算子部分作用于定义域的闭包。证明通过 Green 公式、边值可解性/迹正则性及保留核的预解关系分解。Proposition 4.8 在本任务所需的实谱切片上，给出兼容 Dirichlet 数据的导数二次型与核正交解的负范数平方。全文并未假定共振不存在。[正式版](https://www.math.tugraz.at/~behrndt/BehrndtterElst15.pdf)

**原始源入口与本任务判断。** 对假想总场，完整 Dirichlet 数据为零，实际法向迹就在多值部分中。若改用核正交的单值选择，零边界数据选到零解，恰好丢掉需要筛选的本征分量；这不是原始响应被正则化或被排除。保留多值部分，则原来的完整交仍在。

把 \(p|_{\partial A}\) 代入兼容性条件，也没有自动产生新障碍：原始整个平面波已在环域内解同一方程；该兼容性涉及两壁，不能删除内壁项后宣布出现源矛盾。有限负指数界同样没有证明实际 \(q_\Omega\) 避开例外方向。

**首个未支付箭头。** 一个依赖指定外域响应、作用于完整多值部分且保留两壁的分离条件。仅把完整法向迹像称为“Weyl 关系的多值部分”，是正确表示，不是新的限制。

**反压力。** d485c004149d13c6 中“分布匹配核一维而 \(L^2\) 入射核为零”直接检验任何把完整关系的解析性误读为入射角分布光滑化的说法；两种正则性不是一回事。此反压力不否定原始单复平面波唯一性。判定：没有新增固定源限制。

**5. 候选四：边界三元组确实可容纳二维外域散射**

**原件与适用条件。** Behrndt–Malamud–Neidhardt，*Scattering matrices and Dirichlet-to-Neumann maps*，JFA 273 (2017), 1970–2025，[正式版](https://oa.tib.eu/renate/server/api/core/bitstreams/1cccc2a3-f7c5-4946-bfc8-e08bf26ab6af/content)，DOI 10.1016/j.jfa.2017.06.001。Theorem 3.1 的两自伴实现满足 \(S=A\cap B\) 稠定、简单、对称；在 B-generalized boundary triple 中，\(A,B\) 分别由边界条件 \(\Gamma_0=0,\Gamma_1=0\) 实现，Weyl 函数须 \(\mathfrak S_1\)-regular；不要求亏指数有限。Theorem 4.3 明确覆盖平滑二维外域的 Dirichlet/实 Robin 对；Theorem 5.1 处理全空间与内外 Dirichlet 解耦对，并有其额外无本征值假设。

**实际定理与证明机制。** 对几乎处处实 \(\lambda\)，在绝对连续谱纤维 \(\mathcal H_\lambda=\overline{\operatorname{ran}\operatorname{Im}M(\lambda+i0)}\) 上，
\[
S(\lambda)=I-2i\sqrt{\operatorname{Im}M(\lambda+i0)}
 M(\lambda+i0)^{-1}\sqrt{\operatorname{Im}M(\lambda+i0)}.
\]
证明以迹类预解差、驻定散射表示、边界极限及 Weyl 恒等式连接 DtN 与完整散射矩阵。[正式版](https://oa.tib.eu/renate/server/api/core/bitstreams/1cccc2a3-f7c5-4946-bfc8-e08bf26ab6af/content)

**原始源入口与本任务判断。** 不能把整个边界三元组路线误判为有限秩玩具：这篇确有无限边界自由度及二维外域。也不能因只测一列就禁止理论上使用完整散射算子。真正缺少的是从这种表示中取得约束指定 \(\delta_d\) 入射的结论。

原始角向 Dirac 入射不是论文 Hilbert 谱纤维中的一般 \(L^2\) 向量；要逐点处理该源以及任意预定 \(k\)，还需相应分布扩张和逐频率论证，不能直接把“几乎处处”改成“每个固定 \(k\)”。即使这些分析步骤全部补好，表示公式本身仍只重新表达已知源响应，不给出所需分离符号。Theorems 4.3、5.1 的算子对也不是本任务嵌套两障碍的相对散射对，适配须另付。

**首个未支付箭头。** 在完整响应、固定 \(\delta_d\)、任意预定频率上，提取排除原源交的估计或结构结论。因式分解或消去整个 Weyl 算子并不自动给出这个结论。

**反压力。** d485c004149d13c6 和指定的单列算子审计已经堵住“匹配分布核必被平滑成 \(L^2\) 核”的普遍升级。若最终只得到相对散射算子的该分布向量不动，仍停在同数据重述。判定：没有新增固定源限制。

**6. 候选五：2026 年端点 Duistermaat 公式与穿过共振的完整 Cauchy 空间**

**原件与适用条件。** Berkolaiko–Cox–Latushkin–Sukhtaiev，*The Duistermaat index and eigenvalue interlacing for self-adjoint extensions of a symmetric operator*，J. Spectral Theory 16 (2026), 1–49，DOI 10.4171/JST/590；使用 [正式版](https://ems.press/content/serial-article-files/52264?nt=1)，并对照 arXiv:2311.06701v4。必须把其有限维主谱移定理与允许无限维的 §4 分开。

**实际定理与证明机制。** Theorem 1.2 假定闭、稠定、下半有界对称算子具有有限等亏指数，两个自伴扩张对应 \(\mathcal L_1,\mathcal L_2\)。在本质谱外，
\[
N(H_1;(a,b])-N(H_2;(a,b])
=\iota(\mathcal L_1,\mathcal L_2,\mathcal M(b))
 -\iota(\mathcal L_1,\mathcal L_2,\mathcal M(a)).
\]
证明从完整核交计数的差出发，消去不可见的共同内解，再以 Maslov 差与三重指标恒等式得到端点式。独立的 §4 Theorem 4.1、Corollary 4.3 允许无限维边界空间，在所列半 Fredholm 区域构造解析 Cauchy 子空间及范数型交叉式。[正式版](https://ems.press/content/serial-article-files/52264?nt=1)

**原始源入口与本任务判断。** 这是本轮最需要纠正旧式筛选口径的一处：主公式确实只需端点数据，不需要把整个谱路径当作可测数据。不能用“本题没有变频测量”一句话否决它。

但完整二维椭圆边界问题的亏指数不是有限数；有限的共振核维数不等于有限亏指数。只截取 \(K_A\) 或 \(P_U\) 后套主定理，会先丢掉完整边界响应。若另建精确有限维约化，必须保存核、补空间耦合、外域源选择与辐射形式；正文没有给出本题所需约化。

§4 的无限维结果仍有实质价值：可以在其适用区域穿过共振而不把 Cauchy 空间误当作处处有界的单值 DtN。该节的实谱交叉型是最小解范数平方，允许不可见内解并保留完整迹；其正号与候选一的负号来自约定差异。限制到原始两相，只得到与它们存在相容的确定型，仍未区别哪个解由 \(\delta_d\) 选中。它也不能无条件用于正能量外域的 \(L^2\) 连续谱点。

**首个未支付箭头。** 一方面是主端点定理所需的无损适配，另一方面是源选择所需的额外限制；就算前者完成，后者依然独立存在。只建议“建立有限维约化”而无可检验的源敏感收益，不构成本任务要求的更弱探针。

**反压力。** 主定理计数全部扩张谱，不能凭一个交向量的来源改变其含义。§4 的解析性亦不是入射角分布的正则化，仍须经 d485c004149d13c6 的泛化反测。该 fact 不直接否定任何保留原始两相的特定三重指标命题。判定：有值得记住的准确新文献机制，没有新增固定源限制。

**7. 跨候选审计：不能遗失的三个接口**

第一，**谱或几何的辅助路径可以使用，但同数据沿路延续没有被给出。** 固定物理 \(k\) 不禁止为证明引入辅助谱参数；同样，域变形、Robin 参数、耦合参数都可作为数学方法。不能把单个端点的原始等式移到整条路径，不能把几何变化后的源迹保持为未经验证的固定向量。指定的 R013 有限实际纤维基线没有提供同数据连接路径；R017 的源更新失败亦不因换用指标语言而消失。

第二，**辐射的正性与自伴 Lagrangian 条件须按同一种配对检查。** 对材料法向和本项目远场归一化，已有 outgoing Green 形式是
\[
\operatorname{Im}\int_\Sigma \overline f\,
                    \Lambda_\Sigma^{\mathrm{out}}f
=k\int_{\mathbb S^1}|F_f|^2.
\]
因此 outgoing 图不能直接充当上述自伴理论在 Hermitian Green 配对下的 Lagrangian 边界条件。无共轭复双线性形式可以表达互易性或各向同性，但不会同时保留这个正的 Hermitian 辐射范数；切换配对不能省略说明。

原始总场的外域数据是 outgoing 齐次图被 \(p\) 平移后的仿射集合。把平移去掉后使用齐次辐射唯一性，证明的是另一件事。并且 \(u=\Re U\)、\(v=\Im U\) 在环域内是实 Helmholtz 解，外域中却各混合入射与出射成分，不能分别当作两个纯 outgoing 解。使用已经支付的平面波湮灭子虽可制造 outgoing 场，完整环域留下的仍是外壁与内壁 Gram 相等；不能把非零内壁输入删成零。

第三，**“一般源无交”已不是可信的替代目标，原始源入口也不是交的符号。** 实多波反测只否定与入射类别无关的过强推广；C093–C095 则要求任何新论证实际使用完整单 Jordan 壁等本题结构。反之，62d3bf00a06845a8 的完整原始源入口与 45afb76ace565c1e 的无奇异坐标对数损失，没有为任何 Maslov / Weyl 交提供正负号。一般非嵌套配对的隐藏流体也不能因本轮只筛嵌套情形而被省去。

综上，本轮未找到一个严格弱于目标、保留全部输入且由所读定理提供新信息的 worker 问题。输出 **0**；不把“证明源交为空”“证明恰好没有该穿越”“证明所需源分离泛函存在”换名包装成探针。

**8. 实际阅读台账**

以下“读到”均指本轮实际读取的文本或图页；不表示把文献转成项目事实。PDF 文本抽取仅用于阅读，不是数学计算。

| 材料 | 实际读取范围 | 没有声称完成的部分 |
|---|---|---|
| 固定 PROBLEM.md；当前 GUIDANCE.md；本任务文件 | 正文；OPERATOR.md 的当前称谓、语言与授权相关部分 | 不采用被新指导替代的历史 actor 配额 |
| materials 两份 START_HERE 与 launch USER_AUTHORIZATION | 入口及授权正文 | 未重读整个历史材料库 |
| plane_annihilator_boundary_source_audit.md | 全部 317 行，分段读完 | 未重新证明其结论或展开全部旧文献 |
| operator_methods_single_column.md | 全部 198 行，分段读完 | 未把其引用论文一律算作本轮读过 |
| global_source_architecture_1845.md | 全文分段补读，含路线接口与最终判断 | 未重做全局架构审计 |
| phase_current_architecture_audit.md | 相位流/绕数审计的相关结论 | 未重读其全部原始论文 |
| c093_c095_positive_interfaces.md | 局部实解析逆、同平面波有限实际照明、联合完整反馈段；补读联合闭合接口 | 未从三维历史推出二维事实 |
| fact d485c004149d13c6 | 本轮 fresh fact_get 的完整 statement | 未读其 proof；只作实多波泛化反测 |
| facts 62d3bf00a06845a8、45afb76ace565c1e | 本轮 fresh fact_get 的完整 statements | 未读 proofs；不宣称已得源交符号 |
| 1610.09765v1 | Hypothesis 3.1；Theorems 3.2–3.3 的 statement 与证明；§3.3 谱流接口；§3.4 开头；§5.1 Hypotheses 5.1、5.5，Proposition 5.3、Corollary 5.4、Theorem 5.6 及作者所给证明/说明 | 未通读全篇；Lagrangian 光滑性、UCP 等引用依赖未逐篇追溯；期刊全文请求失败，号码仅按 v1 |
| 1506.07431v2 | §2 设置与 Theorems 1–3；§3 全部拼接/Fredholm/交叉型证明；§4 设置及 Proposition 2、Theorem 2 的相关证明 | §4 中间全部辅助估计、§5 应用及外引依赖未全读；不冒称读过期刊终稿 |
| 1403.3167v1 与 BTE 2015 正式版 | 先读预印本相关段，再核正式版 §4 完整关系定义、Proposition 4.1、Proposition 4.8、Theorem 4.9 相关证明；§5 Theorems 5.2、5.7、5.10 statement 及其相关证明 | 未逐一展开外部迹正则性文献；Proposition 4.8 仅取本题所需实谱切片，不据其复数谱参数表述作新推断 |
| BTE 2015 正式版 p.5922 图页 | 本地渲染核看 Theorem 5.10 的定义域闭包符号 | 预印本 Theorems 5.6/5.9 不能当正式版号码使用 |
| BMN 2017 正式版 | §2 边界三元组/Weyl 定义与恒等式、Proposition 2.7；Theorem 3.1 全部 statement 与证明；§4.2 设置、Lemma 4.2、Theorem 4.3 全部 statement 与证明；§5.1–5.2 设置、Theorem 5.1 statement 与耦合迹证明开头 | 附录驻定散射定理及 Theorem 5.1 其余完整证明未读；不把已发现的有限秩早期论文算作读过 |
| 2311.06701v4 与 BCLS 2026 正式版 | 两版的主定理接口；正式版 §1.2、§4 全部 Cauchy 空间构造/交叉型/极限证明、§5 的核计数、Maslov 差及 Theorems 1.1–1.2 证明 | §3 的全部三重指标代数、§6 第二证明、§7 应用未全读；Zhou–Wu–Zhu 原文未另取阅 |

**版本与检索记录。** 检索围绕 elliptic Cauchy data、Maslov crossing form、full resonant DtN relation、boundary triples scattering、Duistermaat spectral shift 等公开术语；另用 theorem-search 获取候选，不把检索摘要当定理。检查了 arXiv 版本页与作者/出版者页面。1610.09765 的 arXiv 记录为 v1（2016-10-31），实际 PDF 内印有 2018-11-08 日期；本文明确只引用该下载件。1506.07431 使用 v2。BTE 先读 1403.3167v1 后以正式版校正定理号码。BMN 采用期刊正式版，另核 arXiv:1511.02376v2 元数据。BCLS 采用 2026 正式版，并对照 2025-09-11 的 arXiv v4。

另发现 2412.20825 的当前 v3（2026-05-22），题名为 *The calculus of Duistermaat's triple index*；仅查看版本元数据，没有下载或使用其证明。1411.1656 的星形域方向、1307.7501 的一般边界关系方向及早期有限秩散射论文只是检索线索，没有被当作本轮已读候选。定向勘误检索未出现改变上述筛选的条目；这不是“已证明不存在勘误”的声明。

**本轮留存原件。** 均位于 literature/papers/，没有覆盖先前笔记：

- [1610.09765v1.pdf](../papers/1610.09765v1.pdf) 与同名文本；
- [1506.07431v2.pdf](../papers/1506.07431v2.pdf) 与同名文本；
- [1403.3167v1.pdf](../papers/1403.3167v1.pdf) 及 [BTE 2015 正式版](../papers/behrndt-ter-elst-2015-dtn.pdf)，各有文本；
- [BMN 2017 正式版](../papers/behrndt-malamud-neidhardt-2017-scattering-dtn.pdf) 与同名文本；
- [2311.06701v4.pdf](../papers/2311.06701v4.pdf) 及 [BCLS 2026 正式版](../papers/berkolaiko-cox-latushkin-sukhtaiev-2026-duistermaat.pdf)，各有文本；
- [BTE Theorem 5.10 核看图页](../papers/cauchy-screen-bte-thm510.png)。

工具说明：带显式 project 参数的若干 fact/memory 查询返回通用错误，改用已绑定本项目的工具调用后读取成功；没有修改服务或配置。全局记忆关键词搜索未找到直接的 Cauchy/Maslov 复用项，未读 worker 私有记忆，也未写入全局记忆或 fact graph。外部全文访问失败处已如实记载，未将其计入实际阅读。
