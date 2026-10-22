**固定解析已知壁的内环域延拓：三份原始来源的范围核查**

2026-10-21 UTC；existing sub58；execution_backend: PHAROS；ADVICE_ONLY / SOURCE_SCOPE。任务：`tasks/launch-20261021/helper_fixed_analytic_inner_extension_sources.md`。本文没有证明或反证 FC，没有读取 stage11a21 的活跃证明，也没有新定理、事实提交或审核。

**结论是 MISSING，而不是 NO。** 本次读到的三份来源没有直接支付 FC：在全部形状之前固定有限 \(Q_\sigma\)、完整径向范围 \(\rho\leq |x-c|\leq L\) 和复管 \(T_\tau\)，由已知壁的 \(\|f\|_\sigma\) 小独立取得实际同一单位平面波响应的单值齐次延拓，并在整个管上趋于指定球延拓。它们也没有否定这个技术断言。不能据此次有限检索声称文献中不存在该定理或宣称新颖性。

本次最有用的更正是：**Bruno–Reitich 的理论不能一概称为“只有形状参数解析性”**。作者明确讨论了空间和形状参数的联合解析性，以及足够小解析扰动下的边界 Rayleigh 收敛。但是，所读表述没有把这些局部／逐族性质量化成 FC 的预定深度、统一解析宽度和所有形状上的范数。Fang–Nicholls–Shen 2007 的具体 Theorem 1 则确实只给拉回外环域的 Sobolev 级数界。

| 来源 | 确实提供什么 | 与 FC 的比较 |
|---|---|---|
| Fang–Nicholls–Shen 2007，§§2–3，Theorem 1 | 三维声软原单位平面波的物理模型；外球透明边界；全模 FE 表示；TFE 的形状 Taylor 系数 Sobolev 界 | 物理模型 YES；固定内环域 NO（该定理没有此结论）；解析宽度／向内指数损失 MISSING |
| Bruno–Reitich 2001，§§3.2.2–3.4 | 作者对其联合解析性理论的准确说明；原载荷下的全阶递推；小解析扰动时边界 Rayleigh 收敛；形状参数平面的续算方法 | 不能降格为纯参数解析；但无 FC 所需的 \(Q_\sigma\to T_\tau\) 定量定理或完整证明 |
| Martin 2012，§§II–IV | 二维声软问题中，实际系数、内奇点与 Rayleigh 收敛域的关系；具体严格几何限制；有限拟合与原无限级数的区别 | 支付误用排查；维数、域和范数均不足以成为三维 FC 定理 |

下文中的 NO 仅表示“该来源的所读命题不是这项结论”，不表示 FC 为假。三份 PDF、各自一次提取的 TXT，以及三张公式核对页图已存入本项目 `literature/papers/`。

**1．Fang–Nicholls–Shen：可直接引用的定理究竟在哪个域。**

Q. Fang, D. P. Nicholls, J. Shen, *A stable, high-order method for three-dimensional, bounded-obstacle, acoustic scattering*, J. Comput. Phys. **224** (2007), 1145–1169，出版版，DOI [10.1016/j.jcp.2006.11.018](https://doi.org/10.1016/j.jcp.2006.11.018)。[作者原 PDF](https://homepages.math.uic.edu/~nicholls/papers/Final/bo3d.jcp.pdf)。本地：`literature/papers/Fang_Nicholls_Shen_2007_bo3d_published.{pdf,txt}`。

原文的场 \(v\) 是散射场；§2 的入射为系数一的平面波，声软数据是移动壁上的 \(-v^i\)。取外球 \(b>a+\|g\|_\infty\)，真实计算域为 \(\Omega_{a+g,b}\)。式 (13) 把它拉回 \(\Omega_{a,b}\)：

\[
 r'=\frac{(b-a)r-bg(\omega)}{b-a-g(\omega)}.
\]

§3.3 Theorem 1（p.1155）对固定整数 \(s\geq0\)、\(g=\epsilon\phi\)、\(\phi\in C^{s+2}\)、固定 Dirichlet 数据 \(\xi\in H^{s+3/2}\)，给出拉回场

\[
 u(\epsilon)=\sum_{n\geq0}u_n\epsilon^n,
 \qquad
 \|u_n\|_{s+2}\leq K\|\xi\|_{s+3/2}B^n,
 \qquad B>C|\phi|_{C^{s+2}}.
\]

空间范数在固定**外**壳 \(a<r'<b\) 上；原文式 (18) 为拉回方程。式 (20) 通过前四阶项及外边界项递推。该页给出定理并指向 Nicholls–Reitich／Nicholls–Nigam 的证明方法，没有在本文给出联合空间解析宽度的证明。§3.1 式 (10)–(12) 的原坐标 FE 用归一化球 Hankel 函数；其递推具有重要抵消，不能用逐项粗绝对值估计直接断言收敛。§5.1 的 Padé 变量仍是形状参数。上述范围均由原文读取，并以 p.1155 页图核对。[原 PDF](https://homepages.math.uic.edu/~nicholls/papers/Final/bo3d.jcp.pdf)

对 FC 的具体影响（本报告的比较）：

- \(u_n\) 是 TFE 系数，通常满足带前阶强迫项的方程；不能把它们当作原物理坐标中的齐次散射场系数向材料内延伸。
- 把 \(r'\) 外推到 \(r'<a\) 不属于该定理的空间域。外域上的“强收敛”不包含 \(\rho<a/2\) 的固定内环带。
- 每个固定 \(s\) 的估计没有给随 \(s\) 增长的统一阶乘常数。即便对每个 \(s\) 分别使用定理，也不能据此宣称同一复管上的解析界。
- FE 的有限精度抵消问题不等于数学级数发散。反过来，TFE 的数值稳定也不证明其原坐标场在内环带上收敛。

**原 \(p\) 载荷不能冻结。** Theorem 1 的固定 \(\xi\) 是线性解算子表述；把它用到同一个物理平面波时，实际数据是

\[
 \xi_\epsilon(\omega)
 =-\exp\!\big(ikd\cdot[c+(a+\epsilon\phi(\omega))\omega]\big),
\]
\[
 \xi_n(\omega)
 =-e^{ikd\cdot(c+a\omega)}
       \frac{(ik(d\cdot\omega)\phi(\omega))^n}{n!}.
\]

这是原数据的直接展开，不是新的照射。由于 \(\omega\cdot\omega=1\)、

\[
 |\omega|^2=1+2|\operatorname{Im}\omega|^2,
\]

可以直接作输入侧记账：

\[
 \|\xi_n\|_\sigma
 \leq e^{ka\sigma}
 \frac{\big(k\sqrt{1+2\sigma^2}\,\|\phi\|_\sigma\big)^n}{n!}.
 \tag{input only}
\]

这里 \(c,d\) 为固定实数据，故 \(e^{ikd\cdot c}\) 的模为一。这个初等界只支付载荷；它没有给实际解的内延拓。应用固定数据解算子系列时须保留其与 \(\xi_n\) 的卷积；若需 \(H^{s+3/2}\) 输入，须在 \(Q_\sigma\) 内留出固定 Cauchy 余量再控制实球导数。不能把固定球壁的 \(-p(c+a\omega)\) 当作全部扰动壁的实际数据。

**2．Bruno–Reitich：联合解析性有实质内容，但所读来源未给 FC 的定量范围。**

O. P. Bruno, F. Reitich, *High-Order Boundary Perturbation Methods*, in *Mathematical Modeling in Optical Science*, Frontiers in Applied Mathematics **22** (2001), 71–109，出版版。[出版社与 DOI](https://doi.org/10.1137/1.9780898717594.ch3)；[Caltech 作者库原 PDF](https://authors.library.caltech.edu/records/196pb-vvv90/files/1.9780898717594.ch3.pdf?download=1)。本地：`literature/papers/Bruno_Reitich_2001_High_Order_Boundary_Perturbation.{pdf,txt}`。PDF 的 2018 下载水印不是数学版本年份。

§3.3.1（pp.78–79，式 (3.12)–(3.13)）以边界参数化 \(H(s,\delta)\) 在空间参数和形状参数上联合解析为前提，说明远离界面的场值在 \((x,\delta)\) 上联合解析，解析移动边界点的场值对 \(\delta\) 解析；允许实参数变化到边界不自交的范围。pp.73、76–77 进一步说明其联合解析／延拓理论和足够小解析扰动的边界 Rayleigh 收敛。§3.3.2 保留实际平面波载荷，给全阶递推；§3.4 的 Padé／保角续算作用于复 \(\delta\) 平面。[作者原 PDF](https://authors.library.caltech.edu/records/196pb-vvv90/files/1.9780898717594.ch3.pdf?download=1)

准确证据层次：这是方法作者的一手论述和递推推导；所读章节**没有**给出一个带 Banach 解析范数、输入／输出宽度及常数依赖的 FC 型定理，更没有在此完整证明那样的估计。其理论归因到文献 [7]（Bruno–Reitich 1992，二维周期界面）和 [6]（Bruno–Laurence 1996，三维 MHD 论文）；三维有界散射递推指向 [13]（Bruno–Reitich 1998）。这三个被引原证明本轮均未读，不能转授阅读信用，也不能把引用链当作已经核准的三维 FC 应用。

这里最需要区分的三个量是：

| 量 | 来源实际讨论 | FC 还要求 |
|---|---|---|
| 形状参数的解析圆盘／沿实轴续算 | 固定解析族的参数邻域 | 对所有 \(\|f\|_\sigma<\epsilon_0\) 统一，不能逐方向另选不受控圆盘 |
| 空间解析／跨壁延拓 | 联合解析理论及足够小扰动的边界展开合法性 | 预定深度 \(\rho\)、全角覆盖和单一固定 \(T_\tau\) |
| Taylor／模态系数 | 全阶递推、实际数值续算 | 输出系数带足够指数权的统一范数及其趋零模量 |

不应删除作者已经证明的联合解析机制；也不能由“足够小”四字擅自填入 \(\epsilon_0=\epsilon_0(\sigma,\rho,k,a,L)\)，或把形状参数解析圆盘半径当成空间延拓深度。需要核实的正是这段定量接口，而不是再取得外域参数解析性。

**3．Martin：Rayleigh 假设的准确限制。**

P. A. Martin, *Two-dimensional acoustic scattering, conformal mapping, and the Rayleigh hypothesis*, J. Acoust. Soc. Am. **132** (2012), 2184–2188，作者提供的出版版，DOI [10.1121/1.4747004](https://doi.org/10.1121/1.4747004)。[原 PDF](https://inside.mines.edu/~pamartin/ref-paps/R120_JASAw.pdf)。本地：`literature/papers/Martin_2012_acoustic_conformal_Rayleigh.{pdf,txt}`。

全文五页已读。§II.A 在半径 \(a\) 的圆上给

\[
 c_n=\frac{\widehat g_n}{H_n^{(1)}(ka)},\qquad
 H_n^{(1)}(\kappa)\sim-\frac{i}{\pi}(2/\kappa)^n(n-1)!.
\]

式 (7) 的半径条件使用实际系数比值的极限；使用该式须保留极限存在的条件。§II.B 的中心平移圆需 \(r>|x_0|\)，全外域严格包含条件为 \(|x_0|<a/2\)；中心椭圆的展开域为 \(r>\sqrt{a^2-b^2}\)，严格全外域条件为 \(a/b<\sqrt2\)。这些都是**二维**例子，不是三维球面扰动阈值。§III 指出无限原展开的收敛由内延拓奇点限制；截断后重新拟合的 \(c_n^{(N)}\) 不等于原系数 \(c_n\) 的截断。§IV 的坐标映射不自动消除这个限制。[原 PDF](https://inside.mines.edu/~pamartin/ref-paps/R120_JASAw.pdf)

用于本任务时还要保留两条限制：其 Schwarz 函数方法谈到可能／通常出现的场奇点，不能无条件把每个几何复奇点认作每个实际照射的场奇点；二维椭圆的公式也不能直接推到三维 spheroid 或一般 \(Q_\sigma\)。本文只借它核准 Rayleigh 条件和有限拟合的区别，不把这些既有例子扩展成新的物理构造。

特别地，边界 Rayleigh 收敛只要求实际无限展开到达整张壁；FC 要求到达预先选好的更深半径 \(\rho<a/2\)，并保留复宽度和统一范数。两者不是同一个条件。公开检索中常见的周期正弦壁数值阈值也没有在这里被当作三维定理引用。

**第一项尚未支付的估计：实际系数的指数权，而不是输入载荷的解析性。**

以下仅把来源与 FC 的差距写成可检查的范数要求；不是另一个架构或已证明的引理。选固定外球 \(b>L\)，采用标准正交归一球谐基，并令

\[
 q_{\ell m}(f)
 =\big[(s_f-s_0)(c+b\,\cdot)\big]_{\ell m}.
\]

这是实际同一原 \(p\) 的散射响应差在固定外球的完整球谐系数，不是自由密度。外球之外有原出射展开

\[
 s_f-s_0
 =\sum_{\ell=0}^{\infty}\sum_{m=-\ell}^{\ell}
 q_{\ell m}(f)
 \frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kb)}Y_{\ell m}(\omega).
\]

固定正实 \(r,b,k\) 时，球 Hankel 的高阶首项给出熟知的向内因子

\[
 \frac{h_\ell^{(1)}(kr)}{h_\ell^{(1)}(kb)}
 \sim (b/r)^{\ell+1}\qquad(\ell\to\infty).
\]

因此单靠外球迹的任意一个有限 Sobolev 范数，或每个 \(q_{\ell m}\to0\)，无法保证在 \(r=\rho\) 的可和性。即使给出逐体“某个指数衰减”，若速率没有超过向内损失并留下复角增长的余量，也不够。这个模态比较解释了缺口，不构造坏形状，也不反证 FC。

在 FC 预先选定的分支上写

\[
 r(z)=\sqrt{(z-c)\cdot(z-c)},\qquad \omega(z)=(z-c)/r(z),
\]

并定义由固定几何决定的权

\[
 M_{\ell m}(T_\tau;b)
 =\sup_{z\in T_\tau}
 \left|\frac{h_\ell^{(1)}(kr(z))}{h_\ell^{(1)}(kb)}
             Y_{\ell m}(\omega(z))\right|.
\]

一项足以支持该展开途径的来源估计必须控制

\[
 \sum_{\ell,m}|q_{\ell m}(f)|M_{\ell m}(T_\tau;b)
 \leq \omega_*(\|f\|_\sigma),\qquad \omega_*(t)\longrightarrow0,
 \tag{unpaid output norm}
\]

并合法识别延拓与实际外场。更强的指数加权球谐估计可以支付这项求和，但须说明：所有 \(m\)、所有 \(\ell\)、径向放大、复角增长、分支域和模量的统一依赖。上式只是充分的范数接口，并非声称 FC 必须通过绝对求和证明。

所读来源尚未给出从输入 \(\|f\|_\sigma\) 到这个输出的界。具体来说：

1. **宽度起点有了。** FC 主动给定有限 \(Q_\sigma\) 的强解析范数，原平面波载荷也可在这个域上直接控制。这比仅给每张墙实解析强得多。
2. **宽度损失仍需量化。** Cauchy 导数估计要消耗宽度；把任意阶形状递推逐项估计，不能让每阶都吃掉固定宽度后仍宣称有同一非零余量。FNS 的有限 \(s\) 定理没有支付这项全阶记账；BR 的所读联合解析表述没有给该记账的常数。
3. **向内传播损失与阶数相关。** 在实内球上已经出现 \((b/\rho)^\ell\)；复管还增加角方向损失。只控制前若干阶、前若干角模或数值残差不会替代它。
4. **先后量词不能交换。** 允许为指定 \(\rho\) 先选较强的有限 \(\sigma\)，但所读定理尚未给出足以完成这一选择的定量条件。不能先对每个 \(f\) 找延拓域，再把它们写成一个统一 \(T_\tau\)。

这些是文献应用的未付项。它们不要求未知竞争体 \(B\)，也没有把未知延拓范数放进前提；仍然严格停在本任务的 known-side FC。

**历史范围和下游边界。** 本轮按已读 `control/launch-20261021/N_ANALYTIC_REFERENCE_FRONTIER.md` 保留 C139 的精确球全模延拓、C142 对全径向切口乘全 \(Q\) 域的阻碍、C137 的实际原载荷／完整单体外逆范围。没有新审读这些历史证明，也没有改变其既有可信度或事实状态。固定有限复管的 FC 不等于 C142 被否定的全乘积域；反过来，C139 的精确球结果不自行给近球开放性。即使未来 FC 得证，共同壁因子的稳定排除及真实内壁消费者仍非本文结论；sub56 的下游来源问题未触碰。

**实际阅读账本与访问限制。**

| 对象 | 本轮实际读取范围／版本证据 |
|---|---|
| 指定任务和 FC | 两份任务文件全文；frontier card 的数学正文及末尾账本已读。起始 helper 目录无对应副本，按明确文件名读取同一 cb-uniqueness 项目根，没有搜索其他项目。 |
| 项目约束 | `PROBLEM.md` 全文；`OPERATOR.md` 当前指令及偏好（历史长输出被截断，未称全文）；`GUIDANCE.md` 当前约束、禁引／superseded 段及相关运行摘要。曾请求 `RESEARCH_REVIEW.md` 1–140 行及 `SOURCE_MAP.json`，合并输出截断，只读可见背景，不计全文或完整区间。 |
| 技能／共享线索 | `prior-work/SKILL.md` 全文；一次 GM 关键词检索，仅摘要，没有取任何活跃证明。没有改 GM。 |
| FNS 2007 | 原 PDF 的设置、外球表示、透明边界、FE（网页行0–154及本地相关段）；本地 TXT 194–300、318–435、612–665、925–1008；引言35–95。Theorem 1 所在 p.1155 页图实际核对。没有通读数值 §4–5 或被引原证明；不称全文。 |
| BR 2001 | 本地 TXT 110–160、300–720、780–1030、1914–1968；即联合解析性说明、§3.2.2、§3.3.1–3.3.2、§3.4 相关部分及 [6]/[7]/[13] 身份；p.79 页图实际核对。未读完整后续数值／特征值章节，未读三份被引原证明。 |
| Martin 2012 | 本地 TXT 1–378 全文，全部五页；p.2185 页图实际核对，包括式 (7) 的极限记号、严格条件及二维范围。 |
| 文献版本 | 三份均为所列出版版，无 arXiv 版本被用作承重来源。定向题名／erratum 检索没有返回这三份的相关勘误；这仅是此次版本检查结果，不保证勘误绝不存在。 |
| 未获得的原文 | BR 1992 的 Cambridge 下载链接实际返回 HTML／访问页，已正确命名为 `.html`；Caltech 记录 `9j29f-k9s09` 为 metadata-only。BR 1998 DOI 与 Crossref 所列 AIP PDF 均 403，Caltech 精确题名／DOI 查询为零。二者不能计原证明已读。 |
| 只筛查的其他线索 | Millar 1969/1973/1986 的出版社摘要、Bruno–Reitich 1998 的书目信息、Nicholls–Shen 2006/2009、相关联合解析性题名；Lin–Hu 的 sound-soft circles/ellipses 原网页只看入口设置。没有把这些摘要／入口当作额外已读承重来源。 |

公共查询只包含一般数学问题、公开题名、作者和 DOI。共进行了两次 arXiv theorem 检索，分别针对“解析近球散射场统一向内延拓”和“足够小解析球面扰动的 Rayleigh 收敛”；服务有返回，但未返回可直接回答 FC 的定理。网页检索采用不同表述，覆盖 Rayleigh／multipole convergence、analytic boundary perturbation、inward continuation、joint analyticity、convergent high-order perturbation。最接近的三份来源按上表读取；没有上传私有证明、FC 任务原文或项目材料到外部服务。

原文件的 SHA256（用于绑定读取版本，不是数学认证）：

```text
7116036765b128ae2c09e6f505a8675c162bb91a130923f54c28e643aa3539c0  Fang_Nicholls_Shen_2007_bo3d_published.pdf
478d33bf0386e85cf084d96ccd8d2508f4e8cf0095038ef7a5c26ac4e8c31f61  Bruno_Reitich_2001_High_Order_Boundary_Perturbation.pdf
ed0afbde5895609d66924ef671d56a9ef9720627518158b1f6bff2b8572c4d83  Martin_2012_acoustic_conformal_Rayleigh.pdf
```

新增文件限于此指定 note 和 `literature/papers/` 中的公共文献、访问元数据、一次 TXT 提取及核对页图。未提交 fact／gate、创建或修改 Goal、启动演员、改变原生角色／模型／账户、运行数学计算、读取工人私有记忆、读取 a21 活跃证明、编辑根策略／指导／阅读账本或向外发布。文献建议不构成 fact，也没有给 FC 或主目标登记完成状态。
