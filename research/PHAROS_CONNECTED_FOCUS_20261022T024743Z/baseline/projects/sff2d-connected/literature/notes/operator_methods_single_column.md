# 散射算子方法能否提供固定单列的新约束？

**main续记12:44UTC：下文§6有限原子建议已由本项目事实d485c004149d13c6完成并接受。** 对任意k和任意有限组J0零点，真实有限成对原子入射给出严格嵌套解析凸零壁；相邻径向零点对应的完整H^-s匹配核正好为原子张成的一维空间，L2核为零。因此普适R_s已被反驳，不再是待证候选。完整新证明/接受范围见fact_graph/facts/d485c004149d13c6.md与worker_report/max3/20261021T124250Z.md。它是多平面波辅助检验，未改变原单位复平面波目标；下文原始文献审计及其固定单列缺口仍保留。不要重复构造或送审。

2026-10-21。独立文献审计；**仅为建议，不是本项目事实或验证结论**。已读项目根目录 `PROBLEM.md`、当前 `expert_guidance/GUIDANCE.md` 及两个材料入口。未新增角色、数学计算、事实提交或共享记忆写入；未进行物理反例构造。

**结论：所审原文没有支付从一个固定平面波列到新排除条件的桥梁。** Albicker–Griesmaier 的纯声软结论确实不要求避开内共振，但保留有限维例外空间；Eckmann–Pillet 的二维对偶确实处理共振，但核心是频率趋近时的谱流，不是指定入射在共振点的正则性。两者都不能直接给出“两障碍远场差的分布零向量必为光滑函数”。这不否定单列目标；它准确定位了尚须另证的输入。

## 1. 版本、原文与读取范围

开始时检查了根目录 `literature/papers/`，以下四项均无已有副本。PDF 与一次提取的同名 TXT 已存入该目录。

| 代号 | 核对的原始来源与版本 | 本次实际读取 |
|---|---|---|
| AG | Annalena Albicker–Roland Griesmaier, *Monotonicity in inverse obstacle scattering on unbounded domains*, Inverse Problems **36** (2020), 085014, DOI [10.1088/1361-6420/ab98a3](https://doi.org/10.1088/1361-6420/ab98a3)。读作者网站当前托管的正式排版稿，27 页。 | §§2、3.1、Herglotz 定义、4.1、5.1，尤其 Thms 3.2、4.1、5.3 及证明；§5 的有限余维定义。 |
| LP | **Armin Lechleiter–Stefan Peters**，不是种子中的 Kirsch–Lechleiter。*Analytical Characterization and Numerical Approximation of Interior Eigenvalues for Impenetrable Scatterers from Far Fields*, Inverse Problems **30** (2014), 045006, DOI [10.1088/0266-5611/30/4/045006](https://doi.org/10.1088/0266-5611/30/4/045006)。读[指定作者稿 v5](https://www.math.uni-bremen.de/zetem/cms/media.php/276/insideOutsideObstacle-v5.pdf)，首页日期 2014-02-04；书目以作者出版列表交叉核对。 | §§1–2，包括 Lemmas 1、6、7，Thms 3、8，Remarks 5、9 及 Dirichlet 证明；未把 Robin 部分当目标输入。 |
| EP | Jean-Pierre Eckmann–Claude-Alain Pillet, *Spectral Duality for Planar Billiards*, Commun. Math. Phys. **170** (1995), 283–313, DOI [10.1007/BF02108330](https://doi.org/10.1007/BF02108330)。读[UNIGE 托管的正式发表版](https://archive-ouverte.unige.ch/unige:92358)，不是仅凭摘要；arXiv [chao-dyn/9405001](https://arxiv.org/abs/chao-dyn/9405001) 当前只列 v1（1994-05-02）。 | §§1–2、Thm 4.1/Cor. 4.3 的陈述、§5 的能量壳空间和散射表示、§6 的 Thm 2.2 证明及主定理机制。未逐行复核 §4 的所有角点算子估计。 |
| GH | Roland Griesmaier–Bastian Harrach, *Monotonicity in inverse medium scattering on unbounded domains*, SIAM J. Appl. Math. **78** (2018), 2533–2557；[arXiv:1802.06264v2](https://arxiv.org/abs/1802.06264v2)，2021-02-26，PDF 已附勘误。 | 定义、Thm 3.2/Cor. 3.4、Lemma 3.9 及例外空间构造；附录勘误的错误定位及修正范围。仅作穿透介质技术类比。 |

AG 的 KIT 图书馆种子 URL 可经网页工具读取，但本机下载遇 TLS 错误；旧作者路径又跳至 HTML。最终从[当前作者文件地址](https://ianm.math.kit.edu/downloads/rg-ip/griesmaier/monotonicityhelmholtzobstacle.pdf)取得正式 PDF，并核对首页及第 13 页定理图像，避免文本提取丢失闭包横线。没有重复保留旧预印本。对 AG、LP、EP 的定向勘误检索未发现对应修正，不能据此保证不存在；GH 的勘误则明确存在，不能漏读。

## 2. 单调性实际说了什么

**AG 的精确声软范围。** 空间维数 $n=2,3$；$D,B$ 为有界 Lipschitz 开集，

\[
\mathbb R^n\setminus\overline D\quad\text{连通},\qquad k>0.
\]

其算子与边界空间为

\[
\mathcal F_D:L^2(\mathbb S^{n-1})\to L^2(\mathbb S^{n-1}),\quad
G_D:H^{1/2}(\partial D)\to L^2(\mathbb S^{n-1}),
\]
\[
S_D^{\rm layer}:H^{-1/2}(\partial D)\to H^{1/2}(\partial D),\quad
H_B:L^2(\mathbb S^{n-1})\to H^{1/2}(\partial B).
\]

Thm 3.2 的分解是

\[
\mathcal F_D=-G_D(S_D^{\rm layer})^*G_D^*.
\]

Thm 5.3 的两个方向分别是

\[
\overline B\subseteq D
\ \Longrightarrow\ \Re\mathcal F_D\le_{\rm fin}-H_B^*H_B,
\qquad
B\not\subseteq D
\ \Longrightarrow\ \Re\mathcal F_D\not\le_{\rm fin}-H_B^*H_B.
\]

**第一方向要求闭包位于开障碍内部。** 不应把它抄成包含接触情形的无条件等价。这里保留论文的 $H_B^*H_B$ 记号；移植时须明确边界 Sobolev 空间的对偶／Riesz 识别，不能混用式 (3.5) 的对偶伴随与未声明的 Hilbert 伴随。

有限余维序的精确量词（Lemma 5.2）是

\[
A\le_{\rm fin}B
\iff \exists V\subset L^2,\ \dim V<\infty,
\quad\langle(B-A)g,g\rangle\ge0\quad\forall g\in V^\perp.
\]

它不是对每个入射方向的不等式。$V$ 可依赖几何、频率和探测域；该定理没有把它识别为环域共振核。Thm 4.1 的反向局域化量词是：**对任意有限维 $V$，存在另选的序列** $g_m\in V^\perp$，使 $\|H_Bg_m\|_{H^{1/2}}\to\infty$、$\|G_D^*g_m\|_{H^{-1/2}}\to0$。它不保证指定的 $g$，更不保证 $\delta_d$，就是这种入射。

证明机制：内部探测域至障碍边界的传播是紧映射；将实频单层算子与虚频 $k=i$ 的强制算子比较，余项紧，留下有限个坏谱方向。反方向用不相交的伴随值域、Rellich 与唯一延拓构造局域化序列。**该机制保留例外空间来容纳非强制部分，并未证明例外空间在单列匹配时消失。** 纯 Dirichlet 的 Thm 5.3 没有内谱非共振假设；不要误说该定理在共振处失效。混合障碍 Thm 5.5 的额外非共振条件也不能反过来附到纯声软定理上。

**GH 的相关但不同结论。** Thm 3.2 对实值、紧支撑、$L^\infty$、$q_j>-1$ 的介质对比度，存在有限维 $V\subset L^2(\mathbb S^{n-1})$，使

\[
\Re\langle\mathcal S_{q_1}^*(\mathcal F_{q_2}-\mathcal F_{q_1})g,g\rangle
\ge k^2\int(q_2-q_1)|u_{q_1,g}|^2,
\qquad g\in V^\perp.
\]

Lemma 3.9 将例外空间取为有限个坏体场方向经“散射场差映射”的伴随回拉。这个有限维构造**没有说某个指定入射自动正交**。它提示应保留实际差场能量与有限秩修正，但不是声软极限定理，更不是单列障碍定理。v2 附勘误修的是原 Thm 5.3 对局域化定理的非法调用，并加强几何／对比度假设；本次不使用那条原始形状结论。

## 3. inside–outside 对偶：频率、空间与共振

**EP 是直接二维来源。** 标准域为非空、有界、单连通、分段 $C^2$ 的平面域，角度远离 $0,2\pi$；本题光滑 Jordan 障碍属于其范围。Remark 2 允许有限个标准域的并，但仍要求补集连通。散射矩阵作用在

\[
L^2(F_k,d\mu),\quad F_k=\{p:|p|=k\},\quad d\mu=(4\pi)^{-1}d\varphi.
\]

其 Main Theorem（p.285）：内部 Dirichlet 特征值 $k_0^2$ 的重数是 $M$，当且仅当 $k\uparrow k_0$ 时恰有 $M$ 个散射相位从 $\pi$ 以下趋于 $\pi$，对应 $e^{-2i\vartheta_j(k)}\to1$。这是单侧频率极限；不额外断言整个相位分支单调。

Thm 2.2 是另一个有前件的结论：若固定 $k$ 的 $\mathcal S_k$ **实际具有** $M$ 个独立的 $L^2(F_k)$ 特征向量，特征值为 1，则内部特征值重数至少为 $M$，相应本征函数可延拓为全平面有界 Helmholtz 解。证明直接对该 **$L^2$ 向量** 做 Herglotz 积分并用 Cauchy–Schwarz。它没有从相位极限推出固定点特征向量存在，也没有把分布密度提升到 $L^2$。§2 的光滑边界例子专门警示更强的固定点透明性版本。

证明以边界单层算子、Fredholm 分解、Cayley 变换的极小极大公式，以及共振核上关于 $k$ 的正导数连接内外谱。**Cor. 4.3 的核正则性发生在物理边界 $\partial D$ 的 Sobolev 空间；它不是入射能量壳上的正则性定理。** 从光滑边界源反求角密度还要逆转光滑化的 Herglotz／远场映射，这条箭头原文没有提供。

**LP 的简化证明正文是三维。** $D\subset\mathbb R^3$ 有界 Lipschitz、补集连通，$\mathcal F(k)$ 作用于 $L^2(\mathbb S^2)$。Thm 3 在非内 Dirichlet 特征频率给出

\[
\cot\vartheta_*(k)=\max_{0\ne g\in L^2(\mathbb S^2)}
\frac{\Re(\mathcal F(k)g,g)}{\Im(\mathcal F(k)g,g)}.
\]

Thm 8：若 $(k_0-\varepsilon,k_0)$ 无其他内 Dirichlet 特征频率，则

\[
k_0^2\in\sigma(-\Delta_D)
\iff \lim_{k\uparrow k_0}\vartheta_*(k)=0.
\]

证明用 $G^*$ 的稠密值域把比值转为边界单层形式；Lemma 6 在单层核上给出导数 $2k_0\int_D|u|^2>0$；反方向用紧性和非共振单层逆得到矛盾。这里的最大化遍历全部 $L^2$ 密度，频率极限仍不可省。该三维写法不能原样作为二维新事实；EP 已提供本次所需的二维谱流来源。

**环域不能直接代入这两篇的 $D$。** 对严格嵌套 $D_1\Subset D_2$，环域 $A=D_2\setminus\overline D_1$ 的完整补集不连通。匹配导致的环域共振不能直接当作 $D_1$ 或 $D_2$ 的内部特征值，也不能直接套 EP 的标准域定理。若使用有内障碍背景的相对散射对偶，必须另列该背景定理、函数空间及全共振处理；上述来源没有这一步。

## 4. 单列的真实接口与无效跳步

以下是本次的接口分析，**不是引述出的新定理**。

AG 二维规范与本项目极限规范的关系如下（兼用 $\mathcal F_D(\hat x,d)$ 表示算子核）：

\[
c_k=\frac{e^{i\pi/4}}{\sqrt{8\pi k}},\qquad
F_D^{(2)}=c_k\mathcal F_D(\,\cdot,d),\qquad
\mathcal S_D=I+\frac{i}{4\pi}\mathcal F_D.
\]

于是原单列等式写为

\[
(\mathcal F_{D_2}-\mathcal F_{D_1})\delta_d=0,
\qquad \delta_d\in H^{-s}(\mathbb S^1)\ (s>1/2),\quad\delta_d\notin L^2.
\]

光滑远场核使算子作用于这个分布有意义；不能仅因 $\delta_d\notin L^2$ 就宣布算子方法不可用。真正的问题是：**所用不等式及其例外空间条件是否也能延拓，并且原单列是否满足它们。**

* 正规化的角向近似恒等族 $g_\epsilon\to\delta_d$ 的 $L^2$ 范数约为 $\epsilon^{-1/2}$，没有有界 $L^2$ 极限。局部物理场收敛不是角密度的有界逆估计。
* 即使例外空间 $V$ 具有光滑基，修正 $g_\epsilon$ 为 $g_\epsilon-P_Vg_\epsilon$ 的极限是 $\delta_d-P_V\delta_d$，已经改变入射场。要仍收敛于原原子，须另证所有 $v\in V$ 满足 $v(d)=0$。有限维性不会给出这些等式。
* 形状识别定理考察全部二次型或谱。单列只给出算子差在一个分布上的作用，不能代入局域化序列，也不能相减两个带例外空间的不等式而保留严格性。

可以在论证中引入未测量的物理算子；**“没有全算子测量”本身不是禁止理论使用的理由**。限制是不得把单列条件提升为算子相等、谱相等或已知所有二次型。

尤其令

\[
R=\mathcal S_{D_1}^*\mathcal S_{D_2},\qquad
R-I=\frac{i}{4\pi}\mathcal S_{D_1}^*(\mathcal F_{D_2}-\mathcal F_{D_1}).
\]

则匹配给出 $R\delta_d=\delta_d$。$R-I$ 光滑化，且 $R$ 在 $L^2$ 上酉。对特征值 $\lambda\ne1$，公式 $(\lambda-1)a=(R-I)a$ 才能给出正则性；**在所需的 $\lambda=1$ 恰好不能这样做**。同理，紧光滑化算子的非零特征向量光滑，不等于其零空间在分布域中光滑。有限维物理本征空间、有限维 $L^2$ 核、有限维分布核，都不能单独补上这一步。

单障碍的 $\mathcal F_D\delta_d\ne0$ 则只是 Rellich 与 $|e^{ikd\cdot x}|=1$ 的通常后果；它不排除两个非零列相等。不能把相对算子的 1 特征向量当成单个障碍散射算子的 1 特征向量。

## 5. 与已有诊断的接缝

仅按需读取了 R017 冻结的 `R_001/R001/PERSONAL_DERIVATION.md` §5、§6.1，及 `MAIN_003/MAIN003/PERSONAL_ADJUDICATION.md` §4。这些仍是历史建议，未当作原生接受事实。

R001 §5 已保留时间反演的完整入射

\[
\delta_{-d}+g,\qquad
g=-\frac{i}{4\pi}\overline{\mathcal F_D(-\,\cdot,d)}.
\]

它没有单独得到反向平面波或 $g$ 的匹配；互易性只把已知列变为相应行。R001 §6.1 声称一个非物理的酉／互易／解析核模型，用来反检验抽象算子增秩；本次没有重新验证构造，亦不把它当实际障碍反例。MAIN003 §4 已保留变频或伸缩后的两套实际源响应；LP 的频率导数不能被用来冻结这些响应。

main 给出的有限原子驻波近似径向 Bessel 场、可能出现嵌套零曲线的反压力，应继续标为**未证建议**。它针对“任意分布核都正则”的过强量词；既非单个复平面波的反例，也不是本次完成的构造。所审原文均没有声称这种普遍核正则性。

## 6. 已付与未付；第一个应测试的新命题

| 接口 | 本次能确认的文献输入 | 仍未支付 |
|---|---|---|
| 单调性 | 全部 $L^2$ 密度上的有限余维符号、边界因子分解、局域化存在性 | 两件嵌套声软障碍的适用比较式，以及原原子对全部有限维修正的控制；不能直接移植介质对比度不等式。 |
| 内外对偶 | 单障碍内谱与全散射谱的单侧频率极限；假定已有 $L^2$ 1 特征向量后的延拓 | 固定 $k$、相对算子、环域背景、指定原子的共同版本。 |
| 核维数 | 历史 R001 将匹配入射空间注入环域本征空间的框架 | 从空间有限维或物理场光滑到角密度 $L^2$ 的逆向正则性。 |
| 单列代数 | 原始非零列、酉性、互易性、完整时间反演可保持兼容 | 新的物理几何信息，使这些恒等式产生严格排除。 |

若路线 O 想靠核正则性推进，**第一个真正新的、可独立审查的命题**应明确写成（固定任意 $s>1/2$）

\[
\tag{R_s\;\text{未证}}
\ker_{H^{-s}(\mathbb S^1)}(\mathcal F_{D_2}-\mathcal F_{D_1})
=\ker_{L^2(\mathbb S^1)}(\mathcal F_{D_2}-\mathcal F_{D_1})
\]

对所有严格嵌套、满足本题光滑几何的 $D_1\Subset D_2$ 与所有固定 $k>0$ 成立，**包括环域共振**。升到 $L^2$ 已足以排除原子，不必先宣称升到 $C^\infty$。没有上述论文支付 $R_s$。它在严格嵌套几何下针对整个 $H^{-s}$ 密度空间，比该分支的固定单列排除更强，且正受 main 的多平面驻波反压力挑战；若 main 将它列为承重输入，应先让证据工人独立反检验这个接口，不能以“有限维”代替证明。本次没有执行该反检验。

若放弃普遍正则性，只主张 $\ker(\mathcal F_{D_2}-\mathcal F_{D_1})\cap\mathbb C\delta_d=\{0\}$，这仍可能成立，但只是严格嵌套单列问题的算子重述。要成为新路线，必须给出更小的物理引理，例如对原单列的有限维修正给出可核验控制，并在环域零模存在时仍产生严格性；本次文献没有给出这种引理。

可转移的实际工具是：AG 的强制部分加紧余项分解、GH 对坏方向的明确伴随回拉、EP/LP 对共振核的导数与谱流记账。它们可帮助设计完整的比较式，不能让例外空间或零模自动消失。没有发现新输入不等于原目标不可能，也不等于所有源敏感的算子论证均已穷尽。

检索范围：种子题名／作者与勘误；`scattering matrix / domain monotonicity / nested obstacles`；`relative scattering / obstacles / eigenvalues`；`inside-outside duality / single plane wave`；`far field operator / distribution / kernel`。Kato 1978 的一般单调性只定位到书目，未取得原文，未据其作定理判断。未检索物理反例构造。当前指导的禁止／过时引用清单已检查。

PDF SHA256（本地文件名均在 `literature/papers/`）：

```text
5e70c718b2cc4139ff24c5a5a5a3e3e35490f35e30c93b796ee80fbc626245b5  albicker-griesmaier-2020-monotonicity.pdf
03d5d3d9e2807dc9d7adf43e5e699237d70900e72c00d3921578ae02a776f034  lechleiter-peters-2014-inside-outside-v5.pdf
b570c7f930957ff0f3797555e137279b87ac620817be369f695ca50d9ed150f0  eckmann-pillet-1995-planar-duality.pdf
7c77066458410d799daf6016078d99983cabdf533dce0ecd2f838e45e2db833a  1802.06264v2.pdf
```
