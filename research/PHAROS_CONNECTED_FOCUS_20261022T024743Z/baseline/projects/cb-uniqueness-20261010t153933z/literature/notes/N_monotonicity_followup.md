# N：障碍单调性与指定单位平面波的接口审计

2026-10-10 UTC；任务 `tasks/helper_monotonicity.md`；**ADVICE_ONLY / UNVERIFIED**。

**结论：文献提供保留内部共振的因子分解，以及除有限维空间之外的算子不等式；没有提供排除本题指定单位平面波的源限制。** 完整理论算子可以合法用于证明，不能仅因重建算法使用全入射数据就弃用它。首个缺口是：如何把只作用于已知入射列的混合配对，变成适用于该实际源的强制性估计，同时支付全部有限维例外。下述有限余维逼近问题值得一次有界 worker probe；尚未执行。

## 来源、版本与归一化

- Annalena Albicker、Roland Griesmaier，*Monotonicity in inverse obstacle scattering on unbounded domains*。指定的 [CRC Preprint 2020/6](https://publikationen.bibliothek.kit.edu/1000117730/100668100) 实际 PDF 标题页为 March 2020、正文日期 **11 March 2020**；不是仅凭目录中的 February 标签定版本。本地 [预印本](../papers/Albicker_Griesmaier_2020_CRC2020-6.pdf) / [文本](../papers/Albicker_Griesmaier_2020_CRC2020-6.txt)。
- 以正式版为定理编号及假设依据：*Inverse Problems* **36** (2020), 085014, 27 pp., [DOI 10.1088/1361-6420/ab98a3](https://doi.org/10.1088/1361-6420/ab98a3)。修订 17 May、接受 2 June、发表 **20 August 2020**。已读 §§2–5 的相关陈述及证明，并核对预印本相应段落；以下关键编号两版相同。本地 [正式 PDF](../papers/Albicker_Griesmaier_2020_published.pdf) / [文本](../papers/Albicker_Griesmaier_2020_published.txt) / [官方记录](../papers/Albicker_Griesmaier_2020_published_record.html)。
- 检查题名、DOI、作者出版表及 erratum/corrigendum 检索，**未发现这篇障碍论文的单独勘误**，并非穷尽保证。检索命中的 [Griesmaier–Harrach 2021 勘误](https://doi.org/10.1137/21M1399221) 修正的是 2018 年 *inverse medium scattering* 的 Theorem 5.3；不是本篇同号定理的勘误。
- 比较来源：Xiaoxu Xu、Bo Zhang、Haiwen Zhang，[arXiv:1709.07878v1](https://arxiv.org/abs/1709.07878v1)，22 September 2017；当前 arXiv 仍只列 v1。本次直接重读已有 [PDF](../papers/1709.07878v1.pdf) / [文本](../papers/1709.07878v1.txt) 的 §3。正式发表为 [SIAM J. Appl. Math. 78 (2018), 1737–1753](https://doi.org/10.1137/17M1149699)，此处编号和证明比较明确依据 v1，不冒称已逐式比较期刊版。

以下用 \(\mathcal F_D\) 表示远场**算子**，\(G_D^{\rm dir}\) 表示 Dirichlet-data-to-far-field 映射，避免与项目的外域 \(G_D\) 混淆。Albicker–Griesmaier 的 (2.4) 在三维取 \(C_3=1/(4\pi)\)，**恰与 FF4 相同**。Xu–Zhang–Zhang 使用散射项 \(e^{ikr}A/r\)：其算子和 data-to-pattern 映射均乘 \(4\pi\) 才成为 FF4 版本，不能把两文因子分解前的常数直接混用。

## 原文实际给出的机制

Albicker–Griesmaier 的背景为空间维数 \(n=2,3\)、固定 \(k>0\)、有界 Lipschitz 障碍及连通完整外域；纯 sound-soft 情形取其 \(D_2=\varnothing\)、\(D=D_1\)。本题的光滑 CB 障碍满足这些几何假设；原文没有要求球、无柄或星形。

| 位置（正式版页码） | 精确的相关结论与限制 |
|---|---|
| **Theorem 3.2(a),(b),(d),(e)，p.5** | \(\mathcal F_D=-G_D^{\rm dir}S_D^*(G_D^{\rm dir})^*\)；\(G_D^{\rm dir}:H^{1/2}(\partial D)\to L^2(\mathbb S^{n-1})\) 紧、单射、稠密值域；\(S_{D,i}:H^{-1/2}\to H^{1/2}\) 自伴强制，\(S_D-S_{D,i}\) 紧。**这些部分不要求内部非共振。** 只有 (c) 的 \(S_D\) 可逆性要求 \(k^2\) 不是 \(D\) 的 Dirichlet 本征值。 |
| **Theorem 4.1，pp.7–9** | 对有界 Lipschitz 的 \(B,D\)，\(\mathbb R^n\setminus\overline D\) 连通，且 \(B\not\subseteq\overline D\)，对**任意**有限维 \(V\subset L^2(\mathbb S^{n-1})\)，存在 \(\psi_m\in V^\perp\)，使 \(\|H_B\psi_m\|_{H^{1/2}(\partial B)}\to\infty\)、\(\|(G_D^{\rm dir})^*\psi_m\|_{H^{-1/2}(\partial D)}\to0\)。这里 \(H_B\psi=\int e^{ikx\cdot\theta}\psi(\theta)\,d\theta\big|_{\partial B}\)，没有指定 \(\psi_m\) 逼近某个既定平面波。 |
| **Lemma 5.2，p.12；Theorem 5.3，pp.13–14** | \(A_1\le_{\rm fin}A_2\) 的含义是 \(A_2-A_1\) 只有有限个负本征值，等价于存在有限维 \(V\)，使其二次型在 \(V^\perp\) 非负。若 **\(\overline B\subseteq D\)**，则 \(\operatorname{Re}\mathcal F_D\le_{\rm fin}-H_B^*H_B\)；若 \(B\not\subseteq\overline D\)，此关系不成立。前向结论的闭包包含保证正间隙，不能漏掉。这里也没有内部非共振假设。 |
| **Theorem 5.5、Remark 5.6，pp.14–15** | 另一组、包含型的 mixed-obstacle 判别明确要求 \(k^2\) 不是 \(D_1\) 和 \(B\) 的 Dirichlet 本征值，也不是 \(D_2\) 的 Neumann 本征值；逆向部分另有联合外域连通及相应边界分片 \(C^1\) 条件。Remark 5.6 允许取纯 Dirichlet 情形，**没有撤销这些谱假设**。不能用它绕过 N 的任意共振。 |

**有限维例外究竟是什么。** 对 \(A_{D,B}=\operatorname{Re}\mathcal F_D+H_B^*H_B\)，5.3(a) 保证其正谱子空间有限维；Lemma 5.2 允许以这个角密度空间作为例外空间。维数和空间依赖 \(D,B,k\)，原文没有给出适用于本题所有几何的统一上界，也没有断言它等于壳层本征空间。它不是“有限个入射方向”。坏符号模态和零模态均须保留；有限个坏符号本征值并不等于只需处理零共振核。

**证明的承重点。** 5.3(a) 用分离边界之间的紧传递映射 \(P_{B\to D}^{\rm dir}\) 写出 \(G_B^{\rm dir}=G_D^{\rm dir}P_{B\to D}^{\rm dir}\)，把 \(A_{D,B}\) 化为 \(-G_D^{\rm dir}(S_{D,i}+K)(G_D^{\rm dir})^*\)，其中中间的 \(K\) 紧。强制项控制尾部，有限维坏谱被隔离；没有求 \(S_D^{-1}\)。4.1 则通过 Lemma 4.2 的局部单层远场值域与 \(G_D^{\rm dir}\) 值域的分离、Rellich/唯一延续，以及 Lemma 4.3 的值域包含—范数估计等价，构造局域序列，最后投影掉指定 \(V\)。p.7 在保持局部面片 \(\Gamma\) 不变的条件下改变**辅助** \(B\)，用非共振辅助域证明无限维值域；这没有删除实际障碍或实际壳的共振。

导入证明时还有两项需要 worker 明确：原文使用 Sobolev 对偶伴随及 \(H_B^*H_B\) 的 Hilbert 二次型，须写清两者之间的 Riesz 识别；p.13 将 \(V\) 写成 \((G_D^{\rm dir})^*\) 对 \(K\) 坏本征向量原像的张成，该写法本身没有说明角空间正交如何传成中间空间正交。应重建有效的有限维投影论证，不能把这行直接当作可用的显式例外空间。以上是原文证明细节的审计提示，不是宣告定理为假，也没有在本 helper 中补作新证明。

## 与 1709.07878v1 的精确比较

该文对三维有界 \(C^2\) sound-soft 障碍、连通完整外域、固定 \(k>0\)，在 **Lemma 3.3(a)** 给出其归一化下 \(\mathcal F=-4\pi GS^*G^*\)；**Lemma 3.4(1),(2)** 给出 \(S_i\) 强制及紧余项；**Lemma 3.5** 保留有限维 \(\ker\mathcal F\)。**Theorem 3.7** 的抽象谱论要求紧正规 \(\mathcal F=GM^*G^*\)、有限维 \(\ker G^*\)、\(M=M_0+C\)，其中 \(C\) 紧、\(M_0\) 在 \(G^*(H)\) 上自伴强制。**Lemma 3.8(a)** 推出正实部本征值仅有限个，**Theorem 3.9** 推出非零本征值 \(\lambda_j/|\lambda_j|\to-1\)。§3.2 明说允许内部本征频率。

两文共享“强制中间算子 + 紧扰动”的机制。Albicker–Griesmaier 额外把测试域的几何和局域波接入，得到有限维例外意义下的支撑判别。Xu–Zhang–Zhang 的谱尾方向既没有给定量的全谱符号，也不把零核或有限坏谱删除；更没有把这些结论变成固定入射方向的点值强制性。其测量唯一性定理 2.1/2.2 仍使用变化的入射方向及双波干涉，这与其因子分解本身能否用作数学工具是两个问题。

## 单列数据可用到哪一步，首先缺什么

令 \(\Delta\mathcal F=\mathcal F_{D_-}-\mathcal F_{D_+}\)。给定数据是光滑远场核的列恒等式
\[
\Delta\mathcal F(\cdot,d)=0.
\]
用角分布语言可形式记为 \(\Delta\mathcal F\,\delta_d=0\)。这允许与**任意数学测试函数** \(h\) 配对该已知零列；不需要新增物理入射。它不允许断言 \(\Delta\mathcal F h=0\)，也不允许断言所有 \(\langle\Delta\mathcal F h,h\rangle\) 为零。局域波定理控制的是后者这种对角二次型，而非已经知道为零的混合配对。

在 N 中可取数学测试小球 \(\overline B\subset D_+\setminus\overline{D_-}\)。4.1/5.3 为两个理论算子提供区分它们的测试密度机制；这些密度取决于几何和被避开的空间。把它们用在证明里合法，但若直接令其两响应相等，就偷偷增加了未知的入射列。另须先证明真正的**两障碍差算子**估计，不能从两个同向的单独上界相减推出差算子符号。

\(\delta_d\notin L^2(\mathbb S^2)\)。质量为一、集中于 \(d\) 的平滑密度可以作为待论证的逼近方案，但其 \(L^2\) 范数不受控；改成单位 \(L^2\) 归一化会改变所需入射幅度。将密度投影到 \(V^\perp\) 还会改变入射场。即使另行证明角分布及散射解的极限成立，也必须控制投影产生的**全部有限维项**；不能因为 \(V\) 有限维就声称它们在 \(d\) 消失。原文的局域化构造不保证投影后仍逼近 \(p\)。

因此，当前缺少的明确桥是：为实际嵌套对建立一个保留有限维余项的差算子/边界恒等式，并证明该恒等式在**原单位源**上的有效强制性；或者证明一种保持此源的有限余维逼近，足以合法传递该估计。两篇原文均未完成这一步。特别是任意 \(\mathcal E_\Omega=\ker(-\Delta_{\Omega,D}-k^2;\mathbb C)\) 的重数和复系数仍在问题中。

## 唯一建议的有界 worker probe（尚未派发）

**问题：实际例外空间的正交补是否还能逼近原单位入射场？** 对原严格嵌套对，先按 5.3 的紧边界传递机制重建差算子因子分解及确切有限维角空间 \(V\)，保留所有中间核，不能使用 \(S_\pm^{-1}\)。取包住 \(\overline{D_+}\) 的球 \(B_R\)，定义体内 Herglotz 映射
\[
\mathscr H_Rg(x)=\int_{\mathbb S^2}e^{ikx\cdot\theta}g(\theta)\,d\theta.
\]
针对这个**实际** \(V\)，检验
\[
p\ \stackrel{?}{\in}
\overline{\mathscr H_R(V^\perp)}^{\,H^1(B_R)}.
\]
交付应是可检查的有限余维闭包/对偶障碍判据，并判定现有几何信息能否消掉障碍；不能仅把上述问号改写成目标。若可逼近，还须证明差算子估计中每个边界量随之收敛，特别不能在共振处从 \(S^*G^*g=Hg\) 擅自反演 \(S^*\)。若失败，保留具体的有限维阻碍并停止这次 probe，不开目标反例或参数扫描。

这与当前全阶通量矩路径不同：它测试一个有限余维 Runge 接口，而非再次假设负原子排除。它也**不是**已知的任意有限维空间版本；4.1 的“避开任意 \(V\)”不包含“同时逼近任意指定源”。成功的适用范围和未解决的 N/CB 范围必须分开。

## 审计边界与文件校验

已读任务指定的 PROBLEM、GUIDANCE、SURVEY、N_literature_report 和 1709.07878 笔记，并直接核对上述原文。`gm_search` 返回工具错误，不据此推断共享记忆为空；一次完整命题的 arXiv 定理检索主要命中旁支，随后使用指定原文、作者站和官方出版记录。未找到现成的“有限余维局域化且保持预指定单位平面波”定理，不作穷尽文献声明。指导中的禁引/撤稿条目未被使用。

两份 Albicker–Griesmaier PDF 此前不在项目中，本次下载至 `literature/papers/`，各提取文本一次；复用 1709.07878 既有文本。另保存正式版 pp.7、13 的页面图以核对上横线、定理假设和例外空间写法。没有数学计算、额外 actor、fact submission、全局记忆修改或路线调度。

```text
SHA-256  Albicker_Griesmaier_2020_CRC2020-6.pdf
3c36d7cfe91057dddc07a032442aeba385691f5ba169fef8f238b5744501ee9f
SHA-256  Albicker_Griesmaier_2020_published.pdf
c4a4909fc8d11df05427ca282632df26afb0cf45e409c7ee4b32cc4db52bd408
SHA-256  1709.07878v1.pdf
e5bb98b70410fc95e612d8644c525052b914e0bed0e83f73ff0a3c1dc25ad3ce
```
