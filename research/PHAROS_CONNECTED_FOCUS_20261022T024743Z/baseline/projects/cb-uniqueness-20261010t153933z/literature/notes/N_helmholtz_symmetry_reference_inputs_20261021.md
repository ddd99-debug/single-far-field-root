**固定正频 Helmholtz 的微分对称：C137 之外的参考输入核查**

2026-10-21 UTC｜既有 sub57｜PRIMARY_SOURCE_READING / ADVICE_ONLY / UNIQUENESS_ONLY。

本次深读两篇原始研究论文。结论是：**这两篇没有供应一个新的、已经支付完整双壁不变性及物理源交织的有界参考类。** 常规正交分离表中可直接识别的紧闭光滑坐标叶仍是球、回转椭球、共焦椭球；常规表外确有固定正频 Helmholtz 的非正则 R 分离，但所读实例附加了两个微分条件，没有覆盖整个双壁 Dirichlet 核。本结论只评价这两个来源的供应能力，不是对所有二阶或高阶算子、所有参考域的不存在定理。

C136 三轴共焦机制本来就不是旋转对称；C066 在其规定的共同离轴球几何内已支付完整旋转输运。两项历史正面结果均按用户给定基线和已读接口卡保留。本次不重读 a12、不涉及 a13/n14/r2b20 的在途证明，也不消费 sub55 正在读的 C137 Lemma 7。

**必须接上的接口。** 采用 C137 的同一固定参考对与同一场：
\[
L_k=\Delta+k^2,\qquad
E_0=\ker(-\Delta_{D,\Omega_0}-k^2),\qquad
G_0e=S_{\Gamma_+^0}(\partial_{\nu_+^0}e)
\quad\text{于内侧测试区 }B.
\]
其中 \(k>0,d\) 在几何之前固定，\(p=e^{ikd\cdot x}\) 系数为一；两壁密度必须来自同一个 \(e\)。所谓完整域保持，在这里至少是对**整个**光滑本征空间 \(E_0\) 保持 PDE 和两整壁零迹，不是只在坐标片或部分分离模态上成立；也不另声称一个二阶微分算子把任意 \(H^2\cap H^1_0\) 函数映回该 Sobolev 算子域。

| 独立义务 | 文献中的什么内容不能代付 |
|---|---|
| 在所需实际场域定义同一个空间微分算子，保持固定 \(L_k\) 方程 | Laplace 的共形对称、换势后的 Schrödinger 对称、仅在附加 PDE 约束下的交换 |
| \(K E_0\subset E_0\)，包括所有重数和两整壁 | 形式交换、形式自伴、一个乘积解的分离方程、\(\Pi_0K\Pi_0\) |
| \(K G_0e=G_0(Ke)\) 对全部 \(e\in E_0\) 成立 | 任意角谱密度的表示交织、自由重选壁密度、仅对一个未知匹配向量成立 |
| 分布接触项、完整法向/面积、相关双壁源以及所用出射/gluing 步骤合法 | 仅在无源开片成立的算子商关系或局部解析延拓 |
| 对事先固定的 \(p\) 有效的归一分离 | 有限维性、一个同时也消去 \(p\) 的算子、以 \(p\notin G_0E_0\) 为前提选择测试 |

上述前三项落实后，C137 的完整特征多项式路线才有物理意义。令 \(P(z)=\det(zI-K|_{E_0})\)，其全部代数重数必须保留；是否需要再取横向导数、以及所得算子对原 \(p\) 是否非零，仍由所选真实 \(K\) 决定。高阶的 \(P(K)\) 本身不代表找到了新的保持壁面的机制。

**来源 A：Boyer–Kalnins–Miller 的正频算子表和表示交织。**

C. P. Boyer, E. G. Kalnins, W. Miller, Jr., *Symmetry and separation of variables for the Helmholtz and Laplace equations*, Nagoya Math. J. **60** (1976), 35–80。[出版原文](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1623E1FABB6D168ADEE3FE12DA0262A4/S0027763000017165a.pdf/symmetry_and_separation_of_variables_for_the_helmholtz_and_laplace_equations.pdf)，[DOI](https://doi.org/10.1017/S0027763000017165)。以下使用印刷页码，不把后来上线日期当论文年份。

原 (0.1) 就是 \((\Delta_3+\omega^2)\psi=0,\ \omega>0\)，可直接令 \(\omega=k\)，无需改变频率。§1 的对称先定义在某开域的解析解上；(1.2) 的平移 \(P_j\) 与旋转 \(J_j\) 是真实微分生成元。表 1、(1.15) 给常规正交分离的交换二阶算子对及共同本征方程。这里没有编号为“Theorem”的分类定理；十一类的分类证明在文中明确归给参考文献 [4]，即 Makarov–Smorodinsky–Valiev–Winternitz (1967)，本次没有另读该原证明。因此本卡使用的是**原表及其明确适用范围**，不冒称重新核清了分类证明。

表 1 的相关项可写为下列原算子（\(J\cdot J=\sum_jJ_j^2\)）：
\[
\begin{array}{c|c}
\text{球坐标}&J\cdot J,\ J_3^2\\
\text{长回转椭球坐标}&J\cdot J-a^2(P_1^2+P_2^2),\ J_3^2\\
\text{扁回转椭球坐标}&J\cdot J+a^2(P_1^2+P_2^2),\ J_3^2\\
\text{椭球坐标}&\begin{gathered}J\cdot J+P_1^2+aP_2^2+(a+1)P_3^2,\\
J_2^2+a(J_1^2+P_3^2),\quad a>1\end{gathered}\\
\text{锥坐标}&J\cdot J,\ J_1^2+bJ_2^2,\quad0<b<1.
\end{array}
\]
§2 的 (2.11)–(2.18)、(2.26)–(2.32) 同时列出相应径向/角向方程及单值条件。正面可迁移内容是：这些是预先由坐标几何确定的空间算子，适用于正频方程，完全不以未知源像与 \(p\) 的分离为输入。它们说明非旋转的二阶动力学对称确实存在，并给出 C136 型算子的经典背景。

对“从此表直接取两张完整坐标叶”的有限筛查如下；这是对表内显式公式的适用性判断，不是新的域分类。

| 表 1 编号/系统 | 本次双壁参考问题的读法 |
|---|---|
| 1–4：Cartesian、cylindrical、parabolic cylindrical、elliptic cylindrical | 整叶为平面或无界柱面等；原表没有给出两张紧闭光滑壁。截断后添加端盖会引入新的壁面条件，表内交换关系未支付它们。 |
| 5–7：spherical、prolate/oblate spheroidal | 紧闭径向叶为同心球或同族共焦回转椭球；落在 C136/C137 已有范围。 |
| 8–9：parabolic、paraboloidal | 表中非退化整叶是无界二次曲面等，没有直接提供所需紧闭壁。 |
| 10：ellipsoidal | 紧闭的椭球叶是原共焦机制。 |
| 11：conical | 紧闭径向叶仍为同心球；角向叶不新增紧闭参考壁。 |

这张表**不分类单个** \(K\) 保持的所有域，更不分类只在某固定 \(E_0\) 上发生的保持性。一个域可能只保留部分对称而不完全分离；特殊谱空间也可能出现额外保持。共同旋转壁的机制已在项目中识别，不因它未列为新的完整分离壳而被否定。原表不能把这些可能性一并排除。

§3 提供另一项准确的正面结果：
\[
I(h)(x)=\int_{\mathbb S^2}e^{ikx\cdot\omega}h(\omega)\,d\Omega,
\qquad h\in L^2(\mathbb S^2),
\]
把欧氏群作用和相应算子谱分解从角谱空间输送到 \(\mathcal H=I(L^2(\mathbb S^2))\)，见 (3.1)、(3.4)–(3.11)。**本项目缺的不是这项表示交织。** 它的 \(h\) 是积分表示的角谱密度，既非 \(\partial_{\nu_+}e\)，也不带同一 \(e\) 的内壁密度。谱基完备的空间是上述 \(\mathcal H\)，没有自动变成任意双壁壳层的完整 \(E_0\)。原单位平面对应的角点质量也不是该 \(L^2\) 密度。§5 开头（p.64）还明确处理不能用该 \(L^2\) 表示的分离解；其复积分模型另要求收敛、可微分及积分分部边界项消失。这不能被改写成真实层势 \(G_0\) 的源交织定理。

这里还须保留两个限定。第一，§1 使用模 \(\phi L_k\) 的平凡对称商；这种等价在无源解上成立，不能不经分布核算便拿来识别壁源作用。第二，pp.41–43 的 dilation、special conformal transformation 和 §6 的额外 R 分离属于 \(\Delta\psi=0\)。它们没有作为固定 \(k>0\) 欧氏 Helmholtz 的同方程对称给出。p.40 关于没有非平凡 R 分离的表述也必须读在前述**常规**分离范围内；来源 B 的非正则例子不能被这句话排除。

不使用 p.39 的商空间维数作为证据：原扫描确实印作 41/34，已目视核对而非 OCR 猜测；它与紧接着的六生成元对称积计数存在表述不协调，本次不修订该数、不建立替代分类，也不让该数承重。实际消费的是可直接检查的算子表、交换结构和表示空间。

**来源 B：非正则分离确实超出常规表，但依赖附加条件。**

P. Broadbridge, C. M. Chanu, W. Miller Jr., *Solutions of Helmholtz and Schrödinger Equations with Side Condition and Nonregular Separation of Variables*, SIGMA **8** (2012), 089, 31 pp。[出版原文](https://sigma-journal.com/2012/089/sigma12-089.pdf)，[出版记录](https://sigma-journal.com/2012/089/)，[arXiv:1209.2019v2](https://arxiv.org/abs/1209.2019v2)。本次读期刊最终版；arXiv 当前记录最后修订为 2012-11-26 的 v2。以下不把 Hamilton–Jacobi 定理当成已经无条件量子化的 Helmholtz 定理。

其 §1 定义的条件对称允许
\[
[H,S]=AS,\qquad [H,K]=BS,
\]
并**另要求** \(S\Psi=0\)。§§4–5 的新输入是可逆广义 Stäckel 矩阵：前 \(N-1\) 列逐行只依赖对应坐标，最后一列可依赖所有坐标。取其逆矩阵 \(T\)，构成
\[
L^j=\sum_iT^{ji}(\partial_i^2+f_i(x^i)\partial_i+v_i(x^i)).
\]
§5 支付的是 \([L^\alpha,L^j]=F_{\alpha j}L^N\)（\(F_{\alpha j}\) 一阶）和 \(L^N\Psi=0\) 下的分离。证明的关键是微分 \(TS=I\)，将不具逐行依赖的那一列产生的余项归到 \(L^N\)，不是让余项在所有解上消失。

原编号结论的边界如下。Theorem 1（pp.14–16）假设自然 Hamiltonian、\(N\) 个点态独立的二次函数、共同对角坐标及模 \(L^N\) 的运动常数，导出广义 Stäckel 结构。Theorem 2（p.16）假设 \(N\) 个点态独立函数在 \(L^N=0\) 上对合，且原文规定的相关二次形式具有 \(N\) 个共同本征方向，结论是这些方向为法向方向并可用正交坐标同时对角化。Theorem 3（p.17）给自然 Hamiltonian 在 \(L^N=0\) 上最大非正则分离到广义 Stäckel 矩阵的反向结论。紧随其后的段落明确：转到纯 Laplace–Beltrami/Helmholtz 算子仍有 generalized Robertson 条件；加向量势来实现的方程不是本项目固定无势的 \(L_k\)。Theorem 4（p.20）排除的是该框架下二维流形的真正非正则 Helmholtz 分离，不能当作三维结论。

最相关的正频实例是 **Example 5，p.27**，不是 Laplace 的 \(k=0\) 情形。它在局部正交 Dupin-cyclidic 坐标中取
\[
b^2=a^2-c^2,\quad a,b,c>0,\ c<a,\quad
c\cos u<w<a\cosh v,\quad u\in[0,2\pi),
\]
以及
\[
\mathcal R=\big[(w-c\cos u)(a\cosh v-w)\big]^{-1/2},
\quad
H_1=\frac{b(a\cosh v-w)}{a\cosh v-c\cos u},\quad
H_2=\frac{b(w-c\cos u)}{a\cosh v-c\cos u}.
\]
原文用 \(\Delta_3\Theta=\mathsf E\Theta\)；取 \(\mathsf E=-k^2\) 正好对应当前正频。其精确恒等式为
\[
\mathcal R^{-1}(\Delta_3+k^2)\mathcal R
=H_1^{-2}(\partial_u^2+\tfrac14)
 +H_2^{-2}(\partial_v^2-\tfrac14)
 +(\partial_w^2+k^2).
\]
令 \(\Psi=\Psi_1(u)\Psi_2(v)\Psi_3(w)\)。所得 \(\Theta=\mathcal R\Psi\) 来自对 \(\Psi\) **同时施加**
\[
(\partial_u^2+\tfrac14)\Psi=0,\qquad
(\partial_v^2-\tfrac14)\Psi=0,\qquad
(\partial_w^2+k^2)\Psi=0.
\]
前两项是两个 side conditions。其算子只满足模这两项的交换式，见该例末三式。该例的历史来源在文章内归给 Sym 等工作（含 Prus–Sym 2005）；本次读的是作者们给出的算子重述和推演，没有把未读的 2005 原文算入阅读覆盖，也不另扩到第三篇深读。

此例的真正价值是阻止一个错误推断：“十一类常规分离之外没有任何正频分离。”但它没有支付本项目需要的反向箭头：由两整壁 Dirichlet 条件，推出**每个** \(e\in E_0\) 都落入上述两个 side conditions 的共同核。§1 本身即区分非正则分离族与完整解基。即便某个分离乘积解满足两张零迹，也不能由此删除其余本征向量或全部重数。

另有三个独立欠账：坐标片及 \(\mathcal R\) 必须能跨所需整个壳层的坐标退化/接缝给出单值光滑场；共轭后的条件算子必须保持所需实际壁面作用；其作用于真实层势时必须识别成同一个 \(Ke\) 的法向源。Example 5 没有作这些完整边值和源映射断言。本次不选参数、不选壁、不构造其物理域。相邻 Examples 6–8 还有势项、速度依赖势或变曲率等范围，不能凭“也是欧氏坐标”就把所有这些例子读成新的无势双壁参考定理。

**高阶出口与不循环性。** 两篇中可以复用的正面机制，是先从几何固定的真实微分作用取得有限表示，或明确写出条件微分系统；不能从有限源族反向制造所需物理作用。已知真实保持算子的多项式、有限乘积可以产生更高阶场对称，但要迭代到 \(E_0\) 和 \(G_0\)，各步仍须有相应保持/交织。反过来，本次也没有证明“所有高阶保持都来自已知低阶保持”；独立高阶算子、低阶不保持但组合保持等可能性不被两个来源排除。

尤其不能先假定 \(p\notin G_0E_0\)，再选择 Wronskian、jet 行或局部微分算子消去 \(G_0E_0\) 而保留 \(p\)。那正是 `N_affine_remainder_architecture_20261021.md` 所标出的分离欠账。也不能把来源 B 的 side conditions 选成“恰好只保留希望的源”来支付该欠账。C143–151 的条件四次体输运及实际域证书没有因本次文献阅读而升级为全局二阶对称。

**本轮消费者判断。** 不建议据此新增 worker 问题或 gate：未出现一个有独立来源保证、且尚未被共焦/共同旋转机制支付的新完整参考输入。最明确的缺项是全 \(E_0\) 的附加条件/双壁保持以及真实 \(G_0\) 交织，但所读论文没有给出迫使这些性质成立的几何或谱输入；把“证明它们对全部核成立”单独派发仍只是重述原缺口。今后若已有独立的完整壁面定理保证某个具体 \(K\) 或条件系统，这两篇才可作为其空间算子与局部分离的上游文献。本卡没有为等待该输入暂停或改派任何在途工作。

**实际阅读、保存和检索账本。**

- 项目接口：`control/launch-20261021/C137_SOURCE_BUDGET_FOUNDATIONS.md` 的测试、全核不变性/交织、实际密度与消费边界；`C066_FULL_FIELD_TRANSPORT_INTERFACE.md` 的完整机制及 C136 比较段；`C136_ACTUAL_TRACE_SYMMETRY_INTERFACE.md` 全文；`literature/notes/N_affine_remainder_architecture_20261021.md` 全文。旧接口卡的自由推演仍是 advice，未转记为原接受结论。本次没有重读其历史 git 证明/审查原件，亦未把旧助手的原件覆盖算作本次覆盖。
- 固定约束：`PROBLEM.md` 全文，`OPERATOR.md` 当前偏好/授权（旧历史输出截断，不计全文），`expert_guidance/GUIDANCE.md` 的当前优先级及 do-not-cite 段。本次使用 prior-work 的定向原文核查方法，按本任务限定只写本卡及来源文件。
- 来源 A：pp.35–50 的引言、§1、表 1、§2；pp.51–53 的 §3 到 (3.11) 及相邻开头；p.64 的 §5 开头到 (5.3) 的条件；pp.78–79 的参考文献 [1]–[8]。表 1 和 p.39 原扫描另目视核对。未读完整 §§3–7，也未读取 [4] 原分类证明。PDF 和一次提取文本保存为 `literature/papers/Boyer_Kalnins_Miller_1976_Helmholtz_Laplace.pdf/.txt`；原页图为 `Boyer_Kalnins_Miller_1976_read-05.png` 至 `-07.png`。PDF SHA256：`037e0c3d82f5edad0ae28b7a088e2784d2e1020644bf079eb927ed4759d16918`。
- 来源 B：§1 pp.1–3；§3 pp.4–6；§4 的 (4.1)–(4.5)、pp.6–7；§5 pp.9–10 全部；§7 开头和 Theorems 1–3 的陈述/证明及 Helmholtz 限定段 pp.14–17；§8.2 Theorem 4 和证明 p.20；Example 5 p.27 全部，Examples 6–8 pp.28–29 及 §9 结语；定向核对文末引用。未把 §§2、6、7.1 全部或全部 §8 计为已读。保存为 `literature/papers/Broadbridge_Chanu_Miller_2012_nonregular.pdf/.txt`。PDF SHA256：`1d48286070b8b67cb92fb124d94a9e39323b38665e0ef91808df37696bf5478b`。
- GM 的定向查询实际返回工具错误，故不据它声明“此前无人做过”；arXiv theorem 查询返回不相关条目，没有据此作缺席结论。公共 web 查询围绕 Helmholtz / Euclidean / second-order symmetry / orthogonal separation / nonregular R-separation / side condition，并定向核对两篇版本及 corrigendum；未发现更正记录不等于证明没有更正。只使用上述两篇原文支撑实质文献判断。Prus–Sym、其他检索命中只作定位线索，没有另读第三篇论文正文。

未提交事实、启动 helper/Goal、读取私有记忆、进行数学计算、构造物理几何/供体/根/反例、增添物理数据、修改 main 所有的控制/记忆/事实记录、改变模型账户或向外发布。PDF 下载、文本提取和原页查看只用于来源阅读。自然返回；本卡不是新的定理或事实图节点。
