**N：局部全纯曲线与三维不分割的准确来源接口**

2026-10-21 UTC · existing sub55 · ADVICE_ONLY。支持 stage11b7 的有界来源阅读；不是新证明、原审复验或事实前件。未读 worker 的进行中证明，未重读 a13。

**结论。** (a) C139 §2.2 已有足够的局部有限分支构造；其指定前件 C138 §4 展开了细节，包含奇点，不必再搜一套解析集教材。(b) 可直接引用已经发表且有完整证明的 **Engelking (1978), Theorem 1.8.19（Mazurkiewicz）**：任意连通开域中的拓扑余维至少二的集合不能阻断连接两点的紧连通集。相对闭情形的道路连通是它与“连通开集可用折线连接”的直接组合；后一句 C139 第172行已有初等论证。Hausdorff 版本可通过 **Szpilrajn (1937), Théorème 2** 接到同一定理。这里只确认这些独立接口，不认定实际球场的零集已经满足任何维数／局部有限前件，也不完成弱 H1 片段消费者。

**先查已有材料。** 先读了指定的 `control/launch-20261021/N_REFERENCE_WEAK_NODAL_BRIDGE.md` 与 `tasks/launch-20261021/N_SPHERE_WEAK_NODAL_BRIDGE_PROBE.md`；查 `literature/SURVEY.md` 及既有 notes 的相关词条，核读 SURVEY 开头至第58行。既有 `literature/notes/math_0601406v1.md` 已指出关键路径；本次重读保存的 Alessandrini–Rondi 勘误全部三页。其第2页明确由 Hausdorff 维数界调用 Hurewicz–Wallman 的 Chapter VII §4 与 Theorem IV 4, Corollary 2 得到连通性。它在这里是已有的来源定位线索，**不能把其实值解的临界零集结论直接赋给本任务的复零集**。`N_complex_zero_source_interface_20261021.md` 的检索／读取未给本接口新增前件；未重复其整函数分类调查。当前 GUIDANCE 的禁引／外发边界已查。

**(a) 准确的局部接口与已有构造。** 所需局部表述是：

\[
 V\subset\mathbb C^2\text{ 开},\quad f,g\in\mathcal O(V),\quad
 Z=\{f=g=0\},\quad p\in Z\text{ 为非孤立点}.
\]

结论是存在 \(\epsilon>0\) 及非恒定全纯映射
\(\gamma:\Delta_\epsilon\to V\)，满足
\(\gamma(0)=p\)、\(f\circ\gamma=g\circ\gamma=0\)。这里非孤立指 **V 内的复解析零集 germ**；只在被排除的域边界上聚积不满足此局部前提。

C139 的构造处理 proper analytic germ：至少一个定义函数在 p 的 germ 不恒为零。C138 §4 第114–124行给出根计数、有限分支参数化和将其余定义函数限制到分支上的步骤；第126–130行写出局部曲线及其分支结论。它所给的参数形状是坐标变换后的 \(w\mapsto(w^m,v(w))\)。因此允许奇点、分支交叉、\(m>1\) 及 \(\gamma'(0)=0\)；不要求 p 正规、不要求 Jacobian 满秩，也不要求曲线在 p 是光滑嵌入。有限性是局部有限分支，不是全局有限张数或坐标投影 proper。若两个定义函数 germ 都恒为零，则零集 germ 是开邻域；这属于全维的平凡情形，不是 C139 的 proper-curve 构造所需情形。没有理由为此新增一个正则点假设。

这是对已有论证的接口摘记，不在本笔记另证曲线选择定理。C139 第90行另说明其自身的 properness 来源；本次不从这句话代做 worker 对实际实零集、轴点或三维轨道的分析。

两份原件都在本项目只读镜像 `materials/rethlas-history-20261021/repository.git` 中，可用 `git show COMMIT:PATH` 精确读取；不是外部期刊论文：

| 原件 | 固定版本及准确路径 | 本次用于接口的核读范围 |
|---|---|---|
| C139 `PROOF.md` | commit `7cc51ec9ce79bf19e49b0514fa8bfce5756096df`；`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/PROOF.md` | §2.2，第88–94行；读取窗口76–103。另读 §3，第168–184行，所需普通开集折线路径论证在172行。 |
| C139 `DEPENDENCIES.md` | 同 commit、同目录，文件名 `DEPENDENCIES.md` | 全文，第1–69行；特别是 Foundational results 第2、6项。原冻结 candidate 字样不取代任务给定的后来原审绑定。 |
| C138 `PROOF_PACKET_002.md` | commit `da9c4f9a6f8d3da072ef7416aa756a0926451809`；`research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/PROOF_PACKET_002.md` | §4，第110–130行逐段核读；所在读取窗口105–151。首次定位还返回180–290行，未以该输出计作全稿或长级数／增长证明重审。 |

本次不重复下载、重证或重新认证 C139 的 P1/P2，不扩展其原审范围。该局部接口已有足够来源，因此未为 (a) 追加 Chirka／Puiseux／解析曲线选择文献清单。

**(b) 已发表的任意开域版本。** Ryszard Engelking, *Dimension Theory*, North-Holland / PWN, 1978，作者由1977年波兰文版修订扩充并英译，ISBN 0-444-85176-3。[所读原书扫描本](https://www.maths.ed.ac.uk/~v1ranick/papers/engelking.pdf)。

**Theorem 1.8.19，印刷 p.80，完整证明 p.81：** 若 \(G\subset\mathbb R^n\) 是连通开集，\(M\subset G\)，且 \(\operatorname{ind}M\le n-2\)，则任意 \(x,y\in G\setminus M\) 同属于某个紧连通集 \(C\subset G\setminus M\)。原书的 continuum 指紧连通空间（p.5）；结论不是原文直接写出的 arc／path。该定理**不要求 M 闭、不要求 G 有界，也不要求 G 单连通**。同书 Theorem 1.7.7（p.65）在可分度量空间上给出 \(\operatorname{ind}=\operatorname{Ind}=\dim\)，故这里可用通常的拓扑维数。

核读了该定理的完整证明及紧邻的 Lemmas 1.8.17–18；证明先处理全空间，再用开球链处理任意 region，因而“任意连通开域”已由出版文本支付，不是本笔记猜测的推广。另读 pp.76–80 的 Theorems 1.8.12–16 及证明作为接口背景；没有重新核证全书所有前置基础定理。

**相对闭集合的道路连通版本：** 对连通开 \(G\subset\mathbb R^3\) 和在 G 中相对闭的 \(M\)，若 \(\dim M\le1\)，则 \(G\setminus M\) 是连通开集，因此可用有限折线连接任意两点。这里“道路连通／折线连通”是定理1.8.19加上普通开集事实的标准推论，**不是另一个有独立编号、已经在本次找到的出版定理**。worker 只需交代这项组合；普通开集事实可复用 C139 第172行。若去掉相对闭性，不能仅凭原定理的 continuum 结论写成道路连通。

**圆／点表述的地位。** 设 \(M=\bigcup_{\alpha}K_\alpha\subset G\)，每个 \(K_\alpha\) 是完整嵌入圆或单点，族在 G 内局部有限，且 M 在 G 中相对闭。这一措辞的专门定理没有作为独立出版条目核到；它可用上述定理与同书 **Theorem 1.5.3（闭子空间的可数和定理，p.42，证明已读）** 组合。worker 所需的小段整理是局部有限族的可数性、每个圆／点为 M 的闭子空间及维数界，随后明确应用不分割与开集道路连通。这里不给这段新证明。

“嵌入圆”若仅指拓扑嵌入，其拓扑维数为一，不能因此称其 Hausdorff 维数也为一；若已有光滑／Lipschitz 正则性，才可走相应的 Hausdorff 维数整理。此处两种引用路径分开，不替 worker 选择实际零集的正则性。

**Hausdorff 输入的原始来源。** Edward Szpilrajn, *La dimension et la mesure*, *Fundamenta Mathematicae* **28** (1937), 81–89，[DOI 10.4064/fm-28-1-81-89](https://doi.org/10.4064/fm-28-1-81-89)，[所下载原文扫描](https://matwbn.icm.edu.pl/ksiazki/fm/fm28/fm28111.pdf)。

原文 **Théorème 2，p.86**：度量空间中的集合若有零 \((n+1)\) 维 Carathéodory–Hausdorff 测度，\(n=0,1,\ldots\)，则其 Brouwer–Menger–Urysohn 维数至多 n。定义在 pp.82–83，使用外测度；不额外要求集合可测、完备或闭。其依据 **Théorème 1，pp.84–86** 的完整证明本次已读：球面切片的低一维测度几乎处处为零；p.86 明示以归纳得到定理2。没有将1936年会议预告中的定理编号套到1937年正文。

用于本题所问的抽象接口：\(\dim_H M\le1\) 给 \(\mathcal H^2(M)=0\)，故可将 n=1 的定理2接到 Engelking 的三维结论。这里不需要有限总长度，也不需要 \(\mathcal H^1(M)=0\)。这是一条有原文支撑的标准组合，未证明本任务实际零集满足其输入。

**局部有限与被排除边界。** 本笔记中的“在 G 内局部有限”明确指每个 \(x\in G\) 都有一个 G 内邻域只遇到有限个 \(K_\alpha\)；等价的紧集表述是每个 \(K\Subset G\) 只遇到有限个族成员。不得把它换成“全局只有有限个圆／点”。相对闭是 \(\overline M^{\,G}=M\)，不是 \(\overline M^{\,\mathbb R^3}=M\)。

在 \(\partial G\) 等已排除边界或无穷远上的聚积不违反这些**域内**条件；上述定理直接以 G 为环境，不要求将这些聚积点补入 M。反之，若在 G 的内部出现聚积，就必须查验相对闭性及所用的维数／局部有限假设，不能说“都是圆／点”便略去。尤其不能擅自对全空间闭包 \(\overline M^{\,\mathbb R^3}\) 宣称同一维数界。以上是引用假设的边界说明，不是对实际球场零集结构的判定。

**下载、实读与未确认账本。** 所有本地路径以下均相对于本项目根目录。

| 来源／版本 | 保存位置 | 精确阅读范围与限制 |
|---|---|---|
| Engelking 1978 英文出版版 | `literature/papers/Engelking_1978_Dimension_theory.pdf`、同名 `.txt`；核图 `Engelking_1978_read-085.png`、`-086.png` | 下载完整316个 PDF 页，但未通读全书。核读 p.5 的 continuum 定义；pp.41–43 的1.5.1–6（重点1.5.3全证明）；p.65的1.7.7陈述及短证明；pp.76–81 的1.8.10–19（重点1.8.17–19全证明）；p.84历史说明、pp.297–298相关书目定位。印刷 pp.80–81 是文件第85–86页，已逐图核对，确认条件是 **≤ n−2**，不是 OCR 的 `< n−2`。其余前置引理未逐个重新推验。 |
| Szpilrajn 1937 原刊扫描 | `literature/papers/Szpilrajn_1937_La_dimension_et_la_mesure.pdf`；核图 `Szpilrajn_1937_read-1.png` 至 `-4.png` | 下载5个双页 PDF 页面：含前篇末页80及本文81–89。实际读本文 pp.81–86，至定理2及其归纳说明；未核读 §3 后续定理3证明、§4及pp.87–89。PDF无可提取文本层，同名 `.txt` 只含换页符；依据上述图像阅读，不能把该空文本当正文。文件第3页是印刷84–85，第4页左半为86。 |
| Alessandrini–Rondi，arXiv:math/0601406v1，2006-01-17 | 已有 `literature/papers/math_0601406v1.pdf`、`.txt`；[固定版本](https://arxiv.org/abs/math/0601406v1) | 本次读全部3页；只作既有文献接口定位。没有重新下载或将其 Helmholtz 临界集前件转给复零集。 |
| Hurewicz–Wallman, *Dimension Theory*, revised edition 1948 | 没有新增本地正文副本；[出版社预览](https://api.pageplace.de/preview/DT0400.9781400875665_A26057315/preview-9781400875665_A26057315.pdf) | 仅核封面、1941版权／1948修订版信息及目录；18页预览不含勘误所引两个承重位置。故该书 IV 4／Corollary 2／VII §4 **未由本次直接核读**，不把搜索摘要或他文引文当原文证据。已取得的 Engelking 与 Szpilrajn 足够提供本次所需替代来源。 |

网页工具读取 Szpilrajn 的出版下载端点及 ICM PDF 曾返回403；普通公开 PDF 下载随后成功，文件有可读原刊图像。这里只记录获取差异，不将其称为数学障碍。检索中的 MathOverflow／Wikipedia 仅用于找到原书或 ICM 链接，没有作为数学依据。未对复杂解析集再发宽泛检索，未为凑数追加 Mazurkiewicz 原篇；1978 教材的直接完整证明就是本次所用出版来源。

**交付边界。** 只新增本笔记及所列必要来源／核图。没有推导 stage11b7 的零集定理或 H1 排除，没有假定轴点、奇点、参考边界接触、无穷多个特征已经被处理；由 worker 选择并验证实际桥梁。没有 fact_submit、新 helper／Goal、数学计算或证书重放、私有记忆读取、根账本／GM／ROUTES 修改、账户／模型变动或外部发布。此有界来源问题到此结束。
