# 同一完整远场的复观察方向延拓：实际源支撑筛查

日期：2026-10-22（北京时间）。身份：有界文献阅读与架构建议，非已验证数学事实。任务来源：[本轮任务](../../tasks/helper_complex_observation_source_support_20261021.md)。固定目标与量词仍以 [PROBLEM.md](../../PROBLEM.md) 为准。

**结论：本轮建议零个新工人探针。** 已找到并读到证明层面的正面机制：圆周 Paley–Wiener 源表示判据、远场载体及其交集定理、单入射因子分解的外域延拓判据、固定频率单波 enclosure 配对，以及解析 Radon 支撑定理。前四类确实可以处理同一个完整复远场，不能一概以“需要新增入射”排除；解析 Radon 定理另需本题尚未供应的数据接口。但是，在本题完整实际层密度的约束下，本轮未找到把这些数据不变量提升为物理壁识别的独立机制。第一处未证衔接是实际源的全局不消去／物理壁选择，而非复观察延拓本身，也非原接口存在性。

这里的“未找到”仅限下述五篇一手来源及列明的本地历史去重，不是穷尽文献或不可能性结论。保留前轮 quadrature 筛查的全部正面机制与失败边界；不重提实正性或极小化选择要求。

## 1. 数据接口：延拓什么，支撑指什么

取法向为指向障碍外部，令
\[
p(x)=e^{ikd\cdot x},\quad q_D=\partial_\nu U_D|_{\Gamma_D},\quad
\Phi_k(x)=\frac{i}{4}H_0^{(1)}(k|x|),\quad
S_{\Gamma_D}q_D(x)=\int_{\Gamma_D}\Phi_k(x-a)q_D(a)\,ds_a .
\]
使用任务要求保留的完整实际层恒等式：
\[
S_{\Gamma_D}q_D=p\quad\hbox{在 }D,\qquad
S_{\Gamma_D}q_D=-s_D\quad\hbox{在 }G_D.                 \tag{1}
\]
因此在本项目的远场约定下，令 \(c_k=e^{i\pi/4}/\sqrt{8\pi k}\)，有
\[
F_D^{(2)}(\theta;d,k)=-c_k\int_{\Gamma_D}e^{-ik\theta\cdot a}q_D(a)\,ds_a .
                                                               \tag{2}
\]
这里明确记录换算，后文的文献归一化均只相差固定非零因子；没有改变单位入射。

将实点 \(a=(a_1,a_2)\) 记为 \(a=a_1+ia_2\)。任务中的参数化给出
\[
\mathcal A_D(\zeta):=-F_D^{(2)}(\theta(\zeta);d,k)/c_k
=\int_{\Gamma_D}
 \exp\!\left[-\frac{ik}{2}\bigl(\zeta\bar a+\zeta^{-1}a\bigr)\right]
 q_D(a)\,ds_a,\qquad \zeta\in\mathbb C^*.                         \tag{3}
\]
这是同一完整层的表达；其在 \(\mathbb C^*\) 上全纯，由单位圆上的精确数据唯一确定。有限非零 \(\zeta\) 处没有可供读取的奇点，候选信息是 \(0,\infty\) 的增长及 Laurent 系数。由实际完整层立即得到的只是
\[
|\mathcal A_D(\zeta)|\leq \|q_D\|_{L^1(\Gamma_D)}
\exp h_{\overline D}\!\left(k\,\operatorname{Im}\theta(\zeta)\right). \tag{4}
\]
**(4) 是上界；把它改成支撑函数等式，需要另一个非消去论证。**

必须区分三类对象：

| 对象 | 同一远场能提供的内容 | 尚不能由此替代的内容 |
|---|---|---|
| 物理完整层 \(\mu_D=q_D\,ds_{\Gamma_D}\) | (1)–(3) 中的实际密度与完整边界关系 | 任意等价源不自动满足 \(S_\Gamma q=p\) |
| 等价源载体、凸散射支撑 | 在指定载体类中，哪些集合或其任意邻域能够承载同一远场 | 载体最小性不等于原物理壁最小性 |
| 外场解析延拓的奇性集合 | 哪些内部区域阻止同一出射场继续延拓 | 可严格位于候选障碍内部，未必决定哪条总场零壁是物理壁 |

经典全 Fourier–Laplace 支撑定理处理两个复频率变量；(3) 仅给出特征曲面 \(\xi\cdot\xi=k^2\) 上的限制。形式上的核
\[
\widehat{(\Delta+k^2)\psi}(\xi)=(k^2-\xi\cdot\xi)\widehat\psi(\xi)
\]
在复特征曲面上仍为零。故复化观察方向没有自动消除非辐射源核。这是解释文献定理作用范围的源问题障碍，**不是**本题两个实际障碍的反例：任意改动源一般不满足 (1)。本题所需的正面工作恰是从 (1) 和完整单边界几何中抽取不能落入此消去机制的约束。

## 2. 五个一手机制及各自的适用边界

### A. Kusiak–Sylvester：圆周 Paley–Wiener 与凸散射支撑

来源：[The scattering support，作者稿](https://sites.math.washington.edu/~sylvest/papers/cscattsupp.pdf)，正式出版为 CPAM 56 (2003), 1525–1548，[DOI](https://doi.org/10.1002/cpa.3038)。以下编号按本地保存的 31 页作者稿。

§3 以产生同一远场的全部源定义凸支撑及散射支撑；§4 Theorems 9、10 给出圆周 Fourier 系数与圆盘内源存在性的等价判据及平移版本。写角系数为 \(\alpha_n\)，典型 \(L^2\) 判据是
\[
\sum_{n\in\mathbb Z}\frac{|\alpha_n|^2}{\sigma_n(R,k)^2}<\infty,
\qquad
\sigma_n(R,k)^2=\int_0^R J_n(kr)^2r\,dr,                         \tag{5}
\]
其中随远场／基函数约定的固定常数不影响收敛。原文把 \(k\) 缩放为 1。证明通过 Fourier–Bessel 展开构造全频率整个函数，再用通常的 Paley–Wiener 定理得到一个等价源；不是把受限变换的增长直接认作给定源的边界。

实际边界测度不是平面 \(L^2\) 函数；应使用 §4 Theorem 12 的负 Sobolev／分布扩展，包含相应多项式权重，不能直接将 \(q_Dds\) 塞进 (5)。§7 障碍段把内部置零的总场减去入射场，得到由实际法向导数承载的边界源。这与 (1) 相容；该段选用的 \(L^2\) Herglotz 入射类本身不含单个方向的 Dirac 密度，本题应用应通过已有 (1) 接口，不能把 Dirac 伪称为 \(L^2\)。

**可转移机制：** 从同一完整远场求等价源存在性的限制；凸散射支撑给出任何实际障碍凸包的下界。**第一处缺口：** 得到等价源后，原实际 \(q_D\) 及内部固定 \(p\) 未被保持；其支撑未必等于物理凸包。文中角点源的非辐射排除需要源在角点的具体非退化条件，不能转为本题光滑完整边界上的普遍非消去定理。

### B. Sylvester：载体交集和“最小”的准确含义

来源：[Notions of support for far fields，作者保存的期刊版](https://sites.math.washington.edu/~sylvest/papers/ff-supp.pdf)，Inverse Problems 22 (2006), 1273–1288，[DOI](https://doi.org/10.1088/0266-5611/22/4/010)。

Definition 4 的 carrier 是：每个邻域都能承载某个等价源，未要求集合本身承载一个有限阶分布。Lemma 5 将无有界补分支的载体与其外部的出射 Helmholtz 解联系起来。Lemma 6 的交集论证要求两个集合及其并的补集均没有有界分支；Definition 7／Theorem 9 在满足这些闭合条件的支撑类中产生最小载体，Theorem 14 列出凸集、固定中心星形类等例子。

**可转移机制：** 载体交集可组织“所有等价源”的几何信息，并准确说明外域延拓测到什么。**不能跳过的两步：** 每个候选障碍外域连通，不推出它们并集的外域没有有界分支；即使处于允许交集的类中，最小载体仍非实际总场零壁。文中无限角级数示例还表明，单点 carrier 不等于一个有限阶点源。不能把严格内部的奇性载体自动升级为可保留 (1) 的实际点源。

### C. Ma–Hu：单波因子分解确实只读同一数据，但识别的是延拓域

来源：[Factorization method with one plane wave: from model-driven and data-driven perspectives，作者主页期刊 PDF](https://my.nankai.edu.cn/_upload/article/files/b7/86/e529188948769fd00179fc2a96be/34c6a51b-dd49-470c-bcda-4b03aa46768b.pdf)，Inverse Problems 38 (2022), 015003；[DOI](https://doi.org/10.1088/1361-6420/ac38b5)，[arXiv v1](https://arxiv.org/abs/2101.09664) 为 2021-01-24。所读证明采用期刊版，非仅摘要。

Corollary 3.1：对满足相应内特征值排除的已知凸 Lipschitz 测试域 \(\Omega\)，以其远场算子的谱 \((\lambda_{\Omega,j},\phi_{\Omega,j})\) 检验
\[
I(\Omega)=\sum_j
\frac{|\langle F,\phi_{\Omega,j}\rangle|^2}{|\lambda_{\Omega,j}|}<\infty. \tag{6}
\]
它等价于同一 \(F\) 有一个在 \(\mathbb R^2\setminus\overline\Omega\) 中定义、迹为 \(H^{1/2}\) 的出射场。Corollary 3.3 对圆盘给出独立的 Bessel 级数证明。测试域算子来自已知模型，虽含模型上的各入射方向，**并未增加未知障碍的实测入射**，故不能用数据禁令直接否定此机制。

Theorem 3.7 将 (6) 提升为 \(D\subseteq\Omega\) 的判据，实际目标限制为文中列出的凸多边形障碍／特定角点源。关键是 Lemma 3.4 的角点不可延拓：反射延拓会给出整个出射场，继而与实际平面波边界条件冲突。

**本题缺口：** 光滑壁没有这个角点输入；p.10 明确讨论了解析壁上的局部延拓，以及声软圆盘场可延拓到穿孔平面。一般 \(C^\infty\) 类还包含这些解析障碍。把 (6) 改名为“复杂角度支撑检测”不补上这一缺口。

### D. Ikehata：同固定频率单波 enclosure 的正面实例和负载

来源：[The Herglotz wave function, the Vekua transform and the enclosure method](https://arxiv.org/pdf/2001.06947v1)，Hiroshima Mathematical Journal 35 (2005), 485–506，[DOI](https://doi.org/10.32917/hmj/1150998324)。arXiv 于 2020-01-20 收录；稿内标明 2005-03-15 Final，不能称作 2020 年新结果。

Theorem 1.2 在声硬、多边形障碍、正则支撑方向等假设下，由同一个固定 \(k,d\) 的完整远场恢复 \(h_D(\omega)\)。其构造显式截断密度 \(g_N\)，在已知大圆内用 Herglotz 场逼近
\[
v_\tau(x)=
\exp\{x\cdot(\tau\omega+i\sqrt{\tau^2+k^2}\,\omega^\perp)\}.
\]
Theorem 2.1 控制带指数权的函数及梯度误差，Lemma 3.1 将 \(\int F(-\varphi;d,k)g_N(\varphi)\,d\varphi\) 化为外圆 Green 配对。这里 \(g_N\) 是处理已有数据的测试权重，**不是新施加的物理入射**。

支撑恢复的非平凡输入位于 Theorem 1.2 证明的 (3.3)：除去 \(e^{\tau h_D(\omega)}\) 后，主项有非零的代数阶渐近，极限常数 \(A>0\)。该输入引用其先前角点结果。本轮读了 2005 文中的接口和证明，没有完整重读所引 2004 角点论文的证明。

**本题缺口：** 不能把声硬多边形的这个非零主项移植为光滑声软实际 \(q_D\) 的非零主项。方法展示了应寻找何种“下界输入”，并未供应它。只提出再证明一个增长下界仍是在复述缺口，尚不构成新工人探针。

### E. Boman–Quinto：解析波前集不是缺少径向数据的替代品

来源：[Support theorems for real-analytic Radon transforms，作者网页稿](https://bpb-us-e1.wpmucdn.com/sites.tufts.edu/dist/e/6333/files/2021/01/supp.pdf)，Duke Mathematical Journal 55 (1987), 943–948，[DOI](https://doi.org/10.1215/S0012-7094-87-05547-5)。

Theorem 2.1 对紧支分布 \(f\) 与严格正、实解析且关于方向偶的权 \(\mu(x,\omega)\)，从 \(R_\mu f(\omega,s)=0\) 在某方向邻域内、对全部 \(s>s_0\) 成立，推出相应半空间内 \(f=0\)。证明使用解析椭圆伪微分算子和支撑边界的解析波前集法向性质；Theorems 2.2–2.3 给出相关局部／几何版本。正性条件属于变换权，并非要求未知 \(f\) 为正；实际密度为复值不构成本定理的直接排除理由。

**本题缺口：** 同一频率特征曲面数据没有提供这些平移超平面上的 Radon 消失条件，也没有提供 Fourier-slice 恢复所需的独立实径向频率变量。复观察延拓仍留在同一特征曲面，(1) 尚未填补这个数据接口。另须区分完整分段势的物理层跳跃与外场的解析延拓：延拓后的外场在内部无奇性，并不表示按 (1) 拼入 \(p\) 的物理势没有层源。

本轮读到的是 Boman–Quinto 自身的定理和证明；其引用的 Hörmander 解析波前集定理没有被本轮单独全文核查，不将它另列为已读一手成果。

## 3. 已知圆盘公式只作范围诊断

Ma–Hu 的 (3.6)、(3.9)–(3.12) 及 p.10 的延拓说明已经提供诊断所需材料。按该文与本项目相同的 \(\sqrt r\,e^{-ikr}\) 远场约定，令
\[
C_k=\sqrt{2/(\pi k)}\,e^{-i\pi/4}.
\]
中心在原点、半径 \(a\) 的声软圆盘在单位方向 \(\alpha\) 平面波下，其已知部分波响应为
\[
F_a(\varphi;\alpha)
=-C_k\sum_{n\in\mathbb Z}
\frac{J_n(ka)}{H_n^{(1)}(ka)}e^{in(\varphi-\alpha)}.                \tag{7}
\]
由该文引用并使用的大阶 Bessel 渐近，正阶系数有尺度
\[
\left|\frac{J_n(ka)}{H_n^{(1)}(ka)}\right|
\sim \frac{\pi(ka/2)^{2n}}{n!(n-1)!}\qquad(n\to+\infty).          \tag{8}
\]

这是**实际边界响应**的比值，不能替换成任选紧支源的单个 Bessel 因子。双阶乘衰减使相应 Laurent 端的自然增长尺度为 \(\exp O(\sqrt{|\zeta|})\)，不能由普通线性指数型支撑指标读出半径为 \(a\) 的物理壁。这是对已有公式的适用范围解读；本轮未进行新算例证明或计算。

另一方面，(7)–(8) 的系数中仍保留半径信息；不能据此声称完整远场不区分圆盘。该例排除的是朴素支撑等式，不是所有更精细的系数反演。文中穿孔平面延拓结论表明：阻碍延拓的集合可以严格小于物理障碍；结合 carrier 定义可谈任意小中心邻域的等价源，但不能擅称存在某个有限阶中心点源，更不能擅称这些等价源满足 (1)。

因此，高角阶重标度有真实信息，不等于已有一个对任意完整光滑 Jordan 壁适用的实际源选择定理。把圆盘响应的阶乘尺度提升为一般壁的几何唯一性，需要新的全局机制，本轮来源未提供该机制。

## 4. 历史约束与已付接口：不得因新编码而回退

本轮读了 [二维正面历史全图](planar_positive_history_coverage.md)、[R002 焦点／Schwarz 实际源审查](r002_focal_schwarz_source_transfer_audit.md) 及 [C093–C095 正面接口](c093_c095_positive_interfaces.md)，并对本地 SURVEY／notes 做了先行去重。历史覆盖采用全图中记录的固定版本；下表保留其高可信、带适用范围的判断，不声称重新验证全部历史语料。

| 历史项 | 保留的正面结果 | 对此次编码的约束 |
|---|---|---|
| R002 | 实际椭圆外壁的焦点包含限制，依赖原对数周期与合法 ACCESS／两叶有理几何；实际入射 Hardy 类非零、阶乘余项及中心不变性 | 焦点限制不等于每个焦点必是实际场奇点。相同入射取差会消去共同入射类；角系数重编码不会自动留下不消去原子 |
| R004 | 实际带符号模态偏移及共同仿射分支排除 | 不能变成正支撑测度，也不能覆盖任意弯曲共同零壁 |
| R008 | 原选定曲面每个有限双坐标基上的典范对数有界性 | 不供应逃逸尾部，也未把观察变量的增长推回原覆盖、原测度 |
| R013 | 实际同场纤维有限性及极小对象层面的结果 | 极小不等于最小；共同内部奇性载体不排除多个实际零壁 |
| R014 | 固定圆种子、实际固定源的线性余核分离；含合适加权解平滑空间中的重放接口 | 不等于一般非线性全局形状唯一性 |
| C093–C095 | 局部解析输入反演、同一平面波下远端实际材料实现、完整联合反馈／度数机制 | 作为原三维历史中的高可信范围保留；不移植三维反例。任何普遍源不消去论证必须使用完整单边界的连通／全局步骤，不能只凭局部输入或“同一平面波” |

前轮 [quadrature 实际源筛查](../../subagents/sub2/literature/notes/helmholtz_quadrature_source_rigidity_audit.md) 的 GS／KSS／KLSS 选择机制和复源、高谱失败边界均保持；此次没有改写它。

本轮另以只读 fact_get 核对以下本项目 native 接口的原文：

* **e4c1af8963ee1d40：** 原实际源、所选分量／正规化及原基点圆盘接口下，两坐标典范对数的奇异测度相等，含原子与弥散部分。
* **45afb76ace565c1e：** 同一完整实际 Jordan 源接口下，两坐标奇异测度均为零；不夹带端点矩、零 mixed 或接口存在性结论。
* **62d3bf00a06845a8：** 任意假设的不同等完整远场实际对，包括嵌套与非嵌套情形，已给出实际暴露零弧、非零层势、原分量／原基点圆盘、完整迹关系、原测度上的有限端点与无奇异损失，并有两个严格正的 Green 均值及两个正 mixed 面。

**一般接口存在性这笔债已经由 native62 支付。** 本轮不重开它，不把另一个外场编码称为新接口进展。以上 native 事实没有宣称所需端点矩消失、零 mixed 或主目标唯一性；观察变量的增长也尚未自动提供这些结论。未改变原覆盖、原测度，未把文献载体定义插入事实依赖链。

## 5. 第一处未证衔接与分配建议

本轮能够保留的正向链条是
\[
\text{同一完整 }F
\longrightarrow
\{\mathcal A(\zeta),\ \text{全部角系数},\ \text{共同外场芽}\}
\longrightarrow
\{\text{等价源支撑约束、外域延拓判据}\}.
\]
这条链确实有严格文献机制。它没有继续给出
\[
\{\text{上述不变量},\ S_{\Gamma_D}q_D=p,\ 
  \text{完整单边界},\ \text{第二实际零壁}\}
\ \Longrightarrow\
\text{可排除第二壁的全局实际源非消去约束}.                     \tag{9}
\]

(9) 才是第一处未付的实际源选择箭头。非辐射核说明不能用任意源定理跳过它；解析圆盘说明不能以“物理壁必是外场奇性壁”代替它；角点 enclosure 表明一个真正有效的非零主项输入应是什么样子，但其几何和边界条件没有覆盖本题。

**零个新工人探针。** 目前没有来源提供独立于既有路线的新非消去机制。只派“证明实际支撑等于增长指标”“把 PW 下界做出来”“用更高角阶去区分零壁”会把核心困难改名后交回，不是精确、可推进的新探针。圆盘检查已由已知公式完成范围诊断，不另派重复算例任务。

重开本方向的具体条件是：出现一个可定位到原文定理／证明步骤的新输入，在同固定 \(k,d\)、单位平面波、完整光滑单 Jordan 壁、实际 \(q_D\) 约束下，给出非零增长／系数主项或其他全局选择律，并说明其怎样排除共享内部延拓载体的第二零壁。若只覆盖凸、解析、对称或角点类，须如实保留范围，不能取代原目标。凡拟接回 native e4／45／62 者，还须明确与原分量、原圆盘及原测度的接口；不是另换覆盖。

## 6. 来源、版本、阅读范围与保存记录

以下均是本轮保存的一手全文，位于原 helper home；链接从本报告所在的项目根 literature/notes 目录解析。每份 PDF 配套同 basename 的 .txt，仅作检索。Boman–Quinto 的文本层乱码，实际改读页面图像，不依据乱码摘要判读。

| 本地文件 | 版本与本轮实际阅读范围 |
|---|---|
| [Kusiak–Sylvester PDF](../../subagents/sub2/literature/papers/kusiak-sylvester-2003-scattering-support.pdf) | 作者网页 31 页稿，稿内未标明确版本日期；正式 2003 论文。读 §3 定义、交集／邻域源机制；§4 Lemma 8、Theorems 9、10、12 及证明；§5 角点假设与证明机制；§§6–8 应用／障碍／结语。未声称完整重核 §5 每步 |
| [Sylvester PDF](../../subagents/sub2/literature/papers/sylvester-2006-far-field-inverse-source.pdf) | 实际标题为 Notions of support for far fields，文件 basename 仅为本地标签。2006 期刊版，2006-06-20 发布。读引言、Definition 4 及例子、Lemmas 5–6、Definitions 7–8、Theorem 9 完整证明；Definitions 10–12／Theorem 14 陈述。未把未读分类证明算作已核 |
| [Ma–Hu PDF](../../subagents/sub2/literature/papers/ma-hu-2022-one-plane-wave-factorization.pdf) | 26 页期刊版，2021-12-01 在线发表，卷年 2022。读直接问题约定、圆盘公式，§§3.1–3.3 至 Lemma 3.4 及证明，§3.4 Theorem 3.7／Corollary 3.8 与限制。未以算例图代替证明 |
| [Ikehata PDF](../../subagents/sub2/literature/papers/ikehata-2005-2001.06947v1.pdf) | arXiv:2001.06947v1，2020 收录的 2005 Final 稿。读单波障碍问题／Theorem 1.2，Theorem 2.1 的陈述和证明，Lemma 3.1 及 Theorem 1.2 证明。未完整读裂缝／双入射分支，也未完整核读被引 2004 角点证明 |
| [Boman–Quinto PDF](../../subagents/sub2/literature/papers/boman-quinto-1987-analytic-radon-support.pdf) | 作者网页 8 页无日期稿，对应 1987 论文。逐页看 PDF 第 2–6 页图像：定义、Theorems 2.1–2.3、Lemma 3.4 与相关证明。PDF 文件元数据的晚年制作日期不当作文献发表日期 |

Boman–Quinto 页面图像保存在 [reading_inputs/complex_observation_source_support](../../subagents/sub2/reading_inputs/complex_observation_source_support/) 下的 boman-quinto-2.png 至 boman-quinto-6.png。Ikehata 期刊服务器下载曾遇 TLS 错误，实际读的是上表明确注明的 arXiv v1，不冒称成功下载期刊站 PDF。

保存 PDF 的 SHA-256：

* Kusiak–Sylvester：dc538d97e3f402fe5f1703025af735d60f3b8e851c3071ada03d3dddb5330586
* Sylvester：b3bbde21ccc677832483ff1ca84d8f0ee4699b2b73a2268e12ee0182eaf916ba
* Ma–Hu：975207f752472718e1fc2af75089601a6a1e0e300a83dba78d2f902af67bac54
* Ikehata：f873f65389f9e0bb5257ca8747c2ef659864b83d3ce8910819e5967575868aa2
* Boman–Quinto：f9f19c5d3c3b06fe535a058e8ef4ce2f80036b945d8a8e8270967394466b0840

本地去重范围：根 SURVEY 的相关条目、根 literature/notes 与 helper 已有 notes；搜索主题包括复杂观察方向、指标、角系数、scattering support、circular Paley–Wiener、one-wave factorization、analytic wavefront、Boman–Quinto、enclosure 及上述 arXiv 编号。先前匹配主要是局部唯一性 enclosure 或无关终端指标。随后以变体术语检索一手文献，并针对上述标题检查更正记录；未定位到相关更正，不等于保证不存在更正。此记录不主张文献新颖性。

本轮只新增本报告、列明的下载／文本和阅读图像；未修改既有报告、SURVEY、ROUTES、GUIDANCE、事实图或全局记忆；没有运行数学计算、派工、启动额外 actor 或改变 Goal。前轮 helper quadrature 报告 SHA-256 为 067683d0ddb0d83c7003ee61f81ad175d513fc3e8cc0c65e188d79f532e56b00；原根 R002 focal audit 为 a8c1859366fb1429e753850b78a479af1904840361d179e00f3605a602da2fb9，两者保持原样。
