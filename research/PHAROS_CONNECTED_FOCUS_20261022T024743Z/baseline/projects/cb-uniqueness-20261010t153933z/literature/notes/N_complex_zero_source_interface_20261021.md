**N：复零点、整函数增长与完整两壁源的接口**

2026-10-21 · 原生 sub57 · ADVICE_ONLY／UNIQUENESS_ONLY。

**结论：零自由分类适用，但本次没有找到从完整两壁源独立逼出复零点的箭头。** 复指标和核的特征锥也未提供可消费的下界。建议结束这个具体消费者；不把分类换名为 N，不恢复角秩一或增加调制阶数。

固定原 \(k,d\)、同一严格嵌套 CB 对及完整壳核 \(E\)。沿 `80586ba8c9e84cbe`，仅对 \(e\in E_{\rm ent}\) 记
\[
f_e=H_k\alpha_e,\qquad f_e|_{D_+}=g_e=(S_+r_e)|_{D_+},
\quad q_e=\partial_{\nu_-}e,\quad r_e=\partial_{\nu_+}e.
\]
entire 对象是内部 germ 的延拓；不把壳场 \(e\) 或实际总场 \(U\) 假定为全空间整函数。所有法向、内核和两壁源均保留。

精确分类是：若 \(f\not\equiv0\) 在 \(\mathbb C^3\) 无零且有全局界 \(|f(z)|\le Ce^{A|z|}\)，则 \(f=ce^{a\cdot z}\)。多项式增长因子可吸收到略大的 A。Hadamard 原文 §§12–14 用对数实部的单侧增长界消去高阶系数；逐复直线应用，再由原点导数识别同一线性式，即得多变量版本。Helmholtz 方程只给 \(a\cdot a=-k^2\)；还需实空间 tempered 才能得到 \(a=ik\omega\)、\(\omega\in S^2\)，不能直接把复波向量称为原实方向。[原文，pp.186–188](https://www.numdam.org/item/JMPA_1893_4_9__171_0.pdf)

本项目的分布表示确实给
\[
 |H_k\alpha(z)|\le C(1+|z|)^N e^{k|\operatorname{Im}z|}.
\]
这是有限阶球面分布作用于指数核的 PW 型上界，无需补原墙估计。只有“整个 Helmholtz 解”则不够：例如 \(\exp((z_1+iz_2)^2+ikz_3)\) 无零而非指数型；它只是理论范围诊断，不是物理 pair。

因此，对固定几何要求每个非零兼容 \(f_e\) 都有复零，等价于排除该 \(K\) 中**所有方向**的纯点质量，强于仅排除原 \(\delta_d\)。放回任意 CB 几何的全称量词，旋转协变使它回到一般 N。R019 K10 的高可信辅助存在性完整保留；其中 \(t\delta_d+h_t\) 的平滑项仍在。分类可以识别它与纯平面的区别，却不给同一变形几何上的 \(h_t/t\notin K_0\)。后者仍恰等价于 \(\delta_d\notin K\)。

层势复化也没有补上这步。其核写作
\[
 \Phi_k(z-y)=\frac{e^{ik\sqrt{Q_y(z)}}}{4\pi\sqrt{Q_y(z)}},
 \qquad Q_y(z)=(z-y)\cdot(z-y).
\]
点积为复双线性、不取共轭。\(Q_y=0\) 是核的候选分支奇集，不是积分后必存的奇集，更不是 \(f_e\) 的零集。必须证明同一个实际密度的某个奇性系数不消去，或取得合法延拓路径上的独立增长下界。一般光滑壁不自带全局复化参数，不能默认可变形整个源积分。单个障碍的真实散射源本已能在内部再现 \(p\)；新限制只能来自同 \(e\) 的第二整壁相关性。

在实际共同场前件下，`80586ba8c9e84cbe` 给的是 \(S_+r_e=f_e\) 于内部、\(S_+r_e=-s\) 于外部。两实际分支的边界值连续，不等于跨壁解析延拓相同。外侧出射衰减不能赋给 \(f_e\)。Epstein 等的复化方法先选避开平方根切口的轮廓，再用规定的出射渐近控制密度；其适用域是半空间的紧扰动，未给任意闭两壁的内部整延拓零点定理。[arXiv v2，§§3–6、7](https://arxiv.org/abs/2409.06988v2)

PW 的另一接口也须分清变量。\(H_k\alpha_e(z)\) 的最优支持函数涉及角分布的凸包；非单点凸包可排除纯平面，但单点支持还允许导数分布，故指标不等于零点分类，更不等于原子秩。壁源的 Fourier–Laplace 变换则是另一个函数。令 \(\widetilde e=\mathbf1_\Omega e\)，完整壳公式的分布重写为
\[
 (k^2-\zeta\cdot\zeta)\widehat{\widetilde e}(\zeta)
 =\widehat{q_e\delta_{\Gamma_-}}(\zeta)
  -\widehat{r_e\delta_{\Gamma_+}}(\zeta). \tag{*}
\]
故整个复频面 \(\zeta\cdot\zeta=k^2\) 上的消去已自动成立。源支持给上界，不给该限制上的下界，也不把壁源凸包变成角分布凸包。已接受 `d3f5f9ce49d040a2` 的实际 cap 计算更明确保留了此消去及完整 bottom/rim 余项；不能借源间距重新推出其已失去的指数衰减。式 (*) 在此仅作既有公式的 advice 接口重写。

若转向复杂零集除法，\(G/F\) 在整个共同复域全纯，需要每个零因子的重数满足 \(\operatorname{div}_0F\le\operatorname{div}_0G\)；仅有两张实零壁远远不够。即使规则解析壁提供局部共同因子，也未覆盖其余复零分支。全纯商的 PW 增长还要另付，不能由除法自动继承。

本次未取得这样的不消去系数、增长下界或完整零因子包含。**不推荐新增 worker 问题。** 只有出现直接来自同一 \(q_e,r_e\) 的上述独立输入，才值得重开；把“兼容整函数必有复零”本身交给 worker，仍是在重交 pureδ 排除目标。C142 的实际延拓域及 quadrature 源支持分别留给 sub55、sub59。

---

**引用、版本与真读范围（不计正文）**

- **新增原始来源 1：** J. Hadamard, *Étude sur les propriétés des fonctions entières et en particulier d’une fonction considérée par Riemann*, Journal de Mathématiques Pures et Appliquées, série 4, **9** (1893), 171–215。[出版记录](https://www.numdam.org/item/JMPA_1893_4_9__171_0/)。实际读 §§12–14，pp.186–188，重点式 (16)–(18) 及系数消失证明；并核图 pp.187–188，纠正 OCR 的节号／指数。原文是一变量结论；逐直线应用是本笔记明确标出的范围转换，不冒称原文已有 Helmholtz 两壁定理。PDF、一次提取文本及核图存于 `literature/papers/Hadamard_1893_Entire_functions*`。
- **新增原始来源 2：** C. L. Epstein, L. Greengard, J. Hoskins, S. Jiang, M. Rachh, *Coordinate complexification for the Helmholtz equation with Dirichlet boundary conditions in a perturbed half-space*, arXiv:2409.06988v2，提交修订日 2025-01-06（稿首标 2025-01-07）。实际读 §§2–5 的域／数据定义及 Theorems 1–3、§6.1 的引用前件、§6.2 至 Lemma 1 证明开段（含 Lemmas 3–4 与 Proposition 2 的机制）、§7 全文，印刷 pp.2–14 的这些选段；没有读完其 Fredholm 证明或数值部分。v2 §7 明说三维 outgoing-density 的一项证明另待后文，不能把该版本算作全部三维技术证明已读。当前发表版改题为 *Complex Scaling…*, SIAM J. Numer. Anal. **64** (2026), 510–536，[DOI](https://doi.org/10.1137/24M1707523)；已核书目、摘要和作者网页，发表版 PDF 返回 403，未取得其完整正文，故不把 v2 的技术留白断言为发表版仍有留白。保存 `literature/papers/2409.06988v2.pdf/.txt`；页面当前仅列 v1/v2。窄查未见独立勘误命中，不据此声称不存在。
- **既有 PW/增长记录：** 全文读 `N_critical_angular_growth_20261021.md`，并重读已存 `2004.01508v1.txt` 的 pp.2–3 分布 extension 定义与 p.7 Corollary 1.11；没有重读全证明。正文上界直接使用固定 \(H_k\alpha\) 的有限分布阶数，未声称取得新的原墙到全空间增长估计，也未声称新读 Paley–Wiener／Schwartz 的历史原篇。
- **项目记录：** 先读 PROBLEM、当前 GUIDANCE 全文及 OPERATOR 当前授权／偏好；读任务包 RESEARCH_REVIEW 开头至105行、SOURCE_MAP 开头60行。全文读 `N_zero_free_incident_screen_20261021.md`、`N_modulation_gap_source_transfer_20261021.md`、`N_C135_affine_source_interface_20261021.md`、`N_affine_remainder_architecture_20261021.md`；SURVEY、N_literature_report 仅定向检索相关行。R019 直接读1534–1589行 K8–K10／scoped theorem，并检索相关 entire 段；没有重审其全证书，未降级历史存在性。
- **图与共享检索：** native `fact_get` 读 `80586ba8c9e84cbe` 完整 statement，未读 proof；`d3f5f9ce49d040a2` 读原物理前件及特征面／rim／指标相关条款，未重读 proof。GM 先检索再读 `9bff0fd3f4e98603` 已返回的相关段，长输出有截断，不冒称全文；它只是定位线索，最终以该已接受 fact 的范围为准。显式项目短名初次查询报错，默认绑定随后成功。两轮 arXiv theorem 检索分别查 zero-free exponential Helmholtz、PW support indicator；返回未提供直接两壁箭头，未将不相关命中作为来源。外部网页只发公共数学查询。
- **边界：** 只新增本札记与两篇来源的 PDF／文本／核图；无 actor、fact_submit、数学计算、私有记忆读取、GM／事实图／ROUTES／共享控制写入或外部发布。未读取兄弟任务私有材料。本文是有界来源筛查及依赖审查，不是新物理 pair、参数根、模式或一般 N 证明。
