**Artificial Test Domain 对原曲壁 CB 的转移探针**

2026-10-21 · sub57 · ADVICE_ONLY · UNIQUENESS_ONLY。这是原文阅读和适用性判断，不是 fact，也不是对预印本全部断言的验证。

**结论：没有从该文取得不依赖平面壁的新全局测试域或解析延拓机制，因而没有交付能独立约束当前 N/X 完整原源的成熟 worker 命题。** 这只否定本次直接转移，不否定未来曲壁版本。

对象和数据须分清：[论文 v1](https://arxiv.org/abs/2604.12835v1) 研究二维多边形、三维多面体，可非凸、可有有限多个实体分量，外域连通；引言还要求各实体简单连通。Definition 3.1 固定边长、角度、面厚度、Lipschitz 和外锥参数。唯一入射确为预固定的单位平面波，固定方向、固定频率，测量完整复远场；不是每对配置另选 datum。三维归一化为本项目 $F=4\pi u_\infty$。一般带柄 $C^\infty$ CB 不属于该几何类。

Theorem 2.1 的核心陈述是

\[
 |C_A|\,d_H(D,D')^{p_*}
 \le C[\log|\log(1/\varepsilon)|]^{-\kappa_0}.
\]

这里 $C_A$ 是实际场与测试几何的局部系数，不能预设非零。Theorem 2.3 还调用 Theorem 2.2、§7 的分情形超平面排除；本题相关的是声软支。

其实际使用顺序如下。

1. 在无界共同流体可达的几何差异处，选真实**平面壁片** $S_1\subset\partial D$，并取不碰 $D'$ 的球；比较场 $u'$ 在整球解析。§4 把远场误差传到壁片；同数据时是既有 Rellich／唯一延续。
2. 三维取局部截锥 $P_h$，一面贴 $S_1$，另两面及球面盖是人工积分边界；二维对应扇形。它不是新物理障碍，也不令人工侧面满足零边界条件。
3. 对 $u'$ 和 $e^{\rho\cdot x}$、$\rho\cdot\rho=-k^2$，写完整 Green 恒等式，利用锥内指数衰减及局部展开提取系数。CGO 是数学测试函数，不是追加照明。
4. 若每一递归阶都退化，Proposition 7.2 将其识别为平面零片，再借旧声软排除机制关闭。**一个首项为零不等于所有阶都为零。**

故“无需可见角点”并非“无需平面性”：角锥可以人工选，真实锚定面仍须平。直接引用 [Liu–Zou 2006](https://www.math.cuhk.edu.hk/~zou/publication/inverseliu06.pdf) 的 §§2–3 表明，局部零片先沿同一平面在外域的连通部分延拓，再用欧氏反射 $R$ 与 $u+u\circ R$ 的零 Cauchy 数据传播。反射域边界仍由原平面胞腔及其镜像组成，才可沿固定逃逸路径迭代；这不是一般曲面零片到无穷远的定理。

对曲壁可合法保留 Green 恒等式，但不能保留上述反射。若 $x=\Phi(y)$ 拉直壁面，$v=u\circ\Phi$ 满足

\[
 \nabla_y\!\cdot(A\nabla_yv)+k^2Jv=0,
 \qquad A=J(D\Phi)^{-1}(D\Phi)^{-T},\quad J=|\det D\Phi|,
\]

一般已是变系数方程。奇反射时连系数也反射，不能冒称原常系数 Helmholtz 场。合法替代须先证明：同一原场、完整 Cauchy 数据在原算子下的延拓／传输律，以及跨域重叠相容、无新增源并能全局逃逸的机制。解析壁上的局部 Cauchy 延拓即使适用，也不支付后一条件；一般 $C^\infty$ 壁没有自动的解析 Cauchy 前件。

在 N，比较场在外墙邻域解析、在墙上为零，本就是假设同数据后的信息；曲壁 ATD 只重新编码它，未排除 $q_+[p]\in\mathcal N_+E$。在 X，锚点须先离开另一障碍取得整球解析性，不能把这个单壁片结论提升为交圈上全起源、全强迫的相容排除。附录 B 的声软式 (B.2) 仍显式保留 $\int_{S_1}u_0\partial_\nu u'$，不能因 Dirichlet 误差为零而删去实际法向源。

历史反检验也限定了任何修复的量词：R019 的 K10 已有严格嵌套解析 CB 双壁及 entire 辅助入射 $(1-t)q_0+tp$，故局部解析性、双零壁和 CB 拓扑本身不能排除相容；最终 C093 则以完整同平面 CFIE 返回及联合度数闭合有限共同远环面。后者整体非 CB，但阻止把“固定平面＋局部曲壁”当普适排除。不能删共同材料源，也不能把辅助族称为纯 $p$。本次未取得同时利用**原单位平面、完整 CB 连通性及全部相关源**的新约束。

**版本、页码与可复用范围**

| 原始来源 | 核实结果与精确位置 |
|---|---|
| Huaian Diao、Hongyu Liu、Longyue Tao，*Stably Determining a generalised Impedance Obstacle from a Single Far-Field Pattern* | arXiv:2604.12835v1，2026-04-14 14:53:48 UTC，61 页。2026-10-21 查官方版本史仍仅 v1；按题名／编号搜索未找到匹配勘误或后续版，不据此断言不存在。官方 [记录](https://arxiv.org/abs/2604.12835)、[PDF](https://arxiv.org/pdf/2604.12835v1)、[HTML](https://arxiv.org/html/2604.12835v1)。 |
| 数据、对象、核心定理 | pp.2–4，(1.1)–(1.7)；pp.9–13，Theorems 2.1–2.3；pp.14–15，Assumptions 1–3、Definition 3.1。除声软／声硬，2.3 另列 nowhere-analytic impedance、混合声软／有限阻抗、二维常正阻抗；一般有界可变阻抗并未宣称唯一性已解决（Remark 2.3）。这些额外阻抗条件不能移作本题 Dirichlet 输入。 |
| ATD 和实际证明覆盖 | pp.19–27，外部可见距离、CGO、误差传播；pp.27–36，完整二维积分与系数提取；pp.37–48，完整三维构造。特别是 pp.38–39 明说**详细三维推导取 $u'(y_0)\ne0$**；一般消失阶称可修改得到，但未展开。不能拿这一非零条件覆盖同数据声软零片，更不能覆盖 X 的退化交线。声软补充在 pp.57–59，未给独立的完整三维高阶计算。 |
| 定性承重 | pp.49–54，Propositions 7.1–7.2、Theorem 7.1、Lemma 7.2。声软排除引自 [31]；nowhere-analytic 阻抗利用 $-\partial_\nu u'/u'$ 的解析性，依然锚在平面上，且不是本题边界条件。Definition 2.1（p.10）写整仿射超平面，§7 实际先得到局部片；不能直接把局部片视作已延到无穷远。 |
| 唯一新增的直接原始引用 | Hongyu Liu、Jun Zou，*Uniqueness in an inverse acoustic obstacle scattering problem for both sound-hard and sound-soft polyhedral scatterers*，*Inverse Problems* **22** (2006), 515–524，DOI [10.1088/0266-5611/22/2/008](https://doi.org/10.1088/0266-5611/22/2/008)。作者站保存的发表 PDF，共10页；收到2005-09-23、定稿2006-01-23、在线2006-03-15。 |
| 引文范围核对 | 该文 Theorem 2（p.523）是任意维 $n\ge2$、固定 $k,d$ 的声软**单平面波**；允许有限实体及平面屏。Definition 2、Lemmas 4–5（p.522）中的“Dirichlet hyperplane”是平面去掉障碍后的一个连通部分，可能有界；pp.520–523 的反射路径才承担排除。Theorem 1（p.519）声硬则需 **$n$ 个线性独立入射方向**，所以 ATD 文把 [31] 用作单平面声硬排除的引用，不能按该原文照收。本次不扩展为声硬项目。 |

**实际阅读与文件证据**

- 主文 PDF 与一次提取的 txt 已存 `literature/papers/2604.12835v1.pdf`、`.txt`；官方记录存 `2604.12835v1.abs.html`。已读 §§1–7、附录 A/B 和参考文献全部文字；首轮长输出截断的导言段另读补齐。核心 §§2–7、A/B 为连续分段全文，不以摘要代替。第58页另渲染并目视核对，存 `2604.12835v1-p58.png`。没有声称逐图审查全文排版或完成数学验证。
- 直接引用已存 `literature/papers/Liu_Zou_2006_Inverse_Problems_22_515.pdf`、`.txt`；完整读 pp.515–524，包括声硬证明中被声软证明复用的反射域、路径步长和极限论证。作者站正常 TLS 下载报证书链错误，公开无认证 PDF 以 `curl -k` 取得；内容与作者站搜索回读的题名、DOI、页码核对。没有新增第二篇沿引文调查。
- 约束与状态：`PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md`、`ROUTES.md`、`HISTORY_REUSE_ACK_20261021.md`、历史包 `README.zh-CN.md`，以及 `control/launch-20261021/C093_C095_POSITIVE_REUSE.md` 已读；`OPERATOR.md` 读取当前授权／偏好及可见历史段，不计全文。`prior-work/SKILL.md` 只用于窄文献核验和笔记规范。
- 定向原证明：`materials/history-preservation-20261021/by-id/R019.md` 第1448–1596行（J终点、K完整控制消除及 K10）、1600–1658行（Module II）、1958–2035行（Module IV实际反馈、联合根及物理识别）完整读；另读开头机制／归一化。`R020.md` 全文，保持完整 Leibniz 输入导数及实际 $r=0,4$ 使用范围。未因初始整文件输出被截断而声称全读2044行；未重放计算或重审整库。
- 去重：已看 `N_critical_angular_growth_20261021.md`、`N_free_boundary_transfer_20261021.md` 的结论及源接口，不重做两项失败转移。任务包 `RESEARCH_REVIEW.md` 第1–125行及 `SOURCE_MAP.json` 定向索引用于识别完整原源。e069ec44db95bf21、97a3c2ad3e87809a 的范围沿用本次用户指令／路线板，不声称此次另作 fact_get 或验证。
- 所有公开查询仅含公开题名、作者、编号和 correction／version 等词；没有上传历史稿。此次仅写本笔记和上述 `papers/` 来源文件；未增 actor、未作数学计算、未读工人私有记忆、未写共享控制／GM／事实图，也未碰 C158。自然返回 main。
