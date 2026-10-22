**光滑零超曲面在临界点的解析性：原文核查与既有严格 N 出口**

2026-10-21 18:07 UTC；既有 sub58；execution_backend: PHAROS；**ADVICE_ONLY / PRIMARY_SOURCE_SCOPE / UNIQUENESS_ONLY**。执行 [指定有界任务](../../tasks/launch-20261021/helper_smooth_nodal_hypersurface_analyticity_sources.md)。本注不是新证明、事实提交或消费者验收。

**答案是肯定的，而且严格嵌套原对所需结论已经在本项目事实 `9777c4cd61c4e2fd` 的第一项中。** 对非零实解析函数芽，其零集中包含的光滑嵌入超曲面芽必为实解析；允许该点为函数的临界零点。原始依据是 Malgrange 的 VI Proposition 3.11，特别是紧随其后的 Example 3.11.2。因而，已知外障碍只要有一个作为嵌入超曲面真正非解析的壁点，就不能拥有严格藏于其中的同数据 CB 竞争体。这是恢复既有结论的来源和消费接口，不是此次新发现的严格 N 定理。

这没有改写 [HNS 来源笔记](N_nonanalytic_wall_consumer_sources_20261021.md) 的原文范围：HNS Theorem 2.2／Corollary 2.3 的显式陈述仍只保证临界集以外的解析性。该笔记说单点结论不能直接从那些陈述取得，是正确的来源限制；更强结论应明确归给下面另一条经典定理及已接受事实，不能偷偷归给 HNS。

**原始来源与精确结论。**

| 来源、版本及位置 | 本次核实的数学内容 |
|---|---|
| B. Malgrange, *Ideals of Differentiable Functions*, TIFR Studies in Mathematics 3, Oxford University Press，题名页和版权页为 **1966**；[TIFR 官方全文](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_03-Ideals-of-Differentiable-Functions.pdf)。VI Proposition 3.11，原页码 **96–97**，官方重排版正文页 **100–101**，PDF 第 **106–107** 页。复用[已存 PDF](../../stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.pdf)及[已存文本](../../stages/20261011T061631Z/literature/analytic_outer_wall/Malgrange_1966.txt)。 | 实解析集芽 \(X_0\subset\mathbb R^n\) 的维数为 \(k\)，且包含一个 \(k\) 维 \(C^\infty\) 流形芽 \(V_0\)，则 \(V_0\) 是实解析流形芽，并为 \(X_0\) 的一个不可约分支。假设是**包含且同维**，不是要求两个集合相等；不要求 \(X_0\) 正则或不可约。 |
| 同书 **Example 3.11.2**，正文 p.100／原 p.96。 | 若非零实解析芽 \(\Phi\in\mathcal O_{m+1}\)、光滑实函数芽 \(g\in\mathcal E_m\)、\(g(0)=0\)，满足 \(\Phi(x,g(x))=0\)，则 \(g\) 实解析。这正是本任务的超曲面图像形式；不含 \(\partial_y\Phi\ne0\) 假设。Example 3.11.1 同时明确指出不能一般地把 \(C^\infty\) 降为有限 \(C^r\)。 |
| J. Lebl, *Levi-flat hypersurfaces with real analytic boundary*，**arXiv:0710.3801v3，2008-07-24**，§2 **Theorem 2.1** 及证明，PDF pp.4–5；[版本记录](https://arxiv.org/abs/0710.3801)、[固定 PDF](https://arxiv.org/pdf/0710.3801v3)、[本地 PDF](../papers/0710.3801v3.pdf)、[文本](../papers/0710.3801v3.txt)。作者[出版清单](https://math.okstate.edu/people/lebl/)记录 *Trans. AMS* **362** (2010), 6367–6380，DOI 10.1090/S0002-9947-2010-04887-1。 | \(Y\subset\mathbb R^N\) 是 \(C^\infty\) 子流形，\(S\) 是与 \(Y\) 同维的次解析集，\(Y\subset S\)，则 \(Y\) 实解析。p.2 明定 submanifold 是嵌入子流形，不要求在整个环境中闭。§2 直接引用 Malgrange VI3.11，并给出其更强次解析版本的证明；这里的独立定理没有 Levi-flat、Stein 或复维数假设。只作原文互证，不需要引入其更广适用范围。 |

Malgrange 的完整 VI3.11 证明先由形式理想及极小素分支取得具有相同形式切触的解析分支，再**另行证明实际流形芽等于该分支**。后一步以 VI Proposition 3.6 排除平坦偏离其他分支。因此不能只取“Taylor 级数相同”便跳到解析性；原文确实支付了无限阶光滑接触／分支切换的问题。证明在实解析集及其消失理想中进行；可约零集和定义函数的多重因子不被排除，也不要求把一个实维数条件替换为未经核对的复维数条件。

Lebl 的 Theorem 2.1 证明把图像限制到二维线性截面，经一维次解析集的结构及 Malgrange 定理取得线上的解析性，再用 Theorem 2.3 的收敛准则恢复多变量解析性；高余维情形逐坐标投影。本任务直接用 Malgrange Example 3.11.2 即够，不依赖这次解析推广，也不把 Lebl 的 Theorem 2.2 边界延拓问题当成物理壁的单侧 PDE 延拓。

**对项目假设的准确匹配。** 光滑壁在任一点经线性坐标选择可写为 \(y=g(x)\)，这里 \(g\) 先只知道 \(C^\infty\)。把真正定义在壁的环境邻域、且在该点为非零芽的实解析场作为 \(\Phi\)，零迹就是 Example 3.11.2 的方程。这直接使用该书的图像结论，不作泛型维数计数，不要求事先证明壁为次解析集，不以场的非零法向导数为前件。解析的是嵌入壁本身，不是某个随意光滑参数化。结论也不把整个环境零集宣布为无奇点流形。

复值场必须检查实分量的**局部非平凡性**。对一般复解析芽，须选择非零实相位分量；不能把恰好恒零的实部拿来套定理。对本项目的实际 \(U_B=p+s_B\)，固定选择 \(\operatorname{Re}U_B\) 已足够：连通完整 \(G_B\) 上的解析性及
\[
\operatorname{Re}U_B(Rd)=\cos(kR)+O(R^{-1})
\]
保证它不恒零，且在 \(G_B\) 的每一点都是非零芽。这正是 `9777c4cd61c4e2fd` 证明 §1 已有的适用性检查，不是增加另一束物理入射。单有光滑单侧 Dirichlet 解而没有跨壁环境域，仍不能使用此定理。

**已接受输入的去重。** 本次通过 `fact_get(fact_id="9777c4cd61c4e2fd", with_proof=true)` 回读了严格嵌套 CB、固定单位平面波、完整 FF4 相等的原假设及第一项；其结论明确包括整张 \(\Gamma_+\) 实解析。完整证明的 **§1，行 78–199** 实际读完：行80–170包含临界点及光滑分支的处理，行172–181完成实际内场在外壁附近的应用。证明自身重建 C055 所需论证，只有 `ccec61f8b1a236b2` 作为图前件；不是把未读 C055 的历史状态当证据。返回正文仍保留提交时的 AUTHOR／UNVERIFIED 字样；本注的已接受身份依据是当前 verified-fact API 的回读及对应 GM verification 的 `correct` 记录，不以旧作者标题推翻或伪造状态。本次没有重新验收它，也没有复审后续源提升／辐射各节。

**仅一个供消费者复用的几何出口。** 保持原固定 \(k,d,p\) 和全部 CB 假设。若已知 \(D\) 满足
\[
\exists x_0\in\Gamma_D:\quad
\Gamma_D\text{ 在 }x_0\text{ 的任何邻域都不是实解析嵌入超曲面},
\tag{NA-point}
\]
则不存在合法 CB 障碍 \(B\) 同时满足
\[
\overline B\Subset D,
\qquad F_B(\theta;d,k)=F_D(\theta;d,k)
\quad(\forall\theta\in\mathbb S^2).
\tag{smaller-N exit}
\]
准确调用是 `9777c4cd61c4e2fd` 第一项，令 \(D_-=B,D_+=D\)。实际场 \(U_B\) 已在整张外壁的环境邻域解析，零迹来自共同无界外域的场相等；无须未知内体的统一响应上预算或第二本征值界。

若某一完整弱参考／容量消费者已独立证明每个不同匹配 \(B\) 都满足 \(\overline B\Subset D\)，它可在原量词及原正半径范围内用这一出口，把额外的 **NA-patch** 条件放宽为 **NA-point**。这只是一个有既有前件的消费规格；本注不验收该归约，不增加半径、频率一致性、密度或泛型声明，不修改 a18 的在途稿或审核范围。a18 的既定 NA-patch 消费不依赖本次调查。

方向不能交换：若 \(D\Subset B\)，有环境解析性的是 \(U_D\) 在 \(\Gamma_B\) 附近，不能用 \(D\) 的一个非解析点排除该对。一般 X 中也不能保证该点落在有合法环境解及已知零迹的暴露壁邻域。全解析外壁及一般 CB 唯一性仍未由此关闭。C020 指定平坦接合片可在此来源框架下理解，但本次只复用其[范围卡](../../control/launch-20261021/C020_C029_POSITIVE_SCOPE_INTERFACE.md)，不把其特殊 flat-jet 证明冒称上述通用定理；该片仍不是 NA-patch。出口依赖额外壁几何条件，不把 R019 所保留的真实全部材料源或任何共振核删去，也没有用材料／边界连通性自动制造非解析点。

**读取、版本和交付账目。**

| 对象 | 本次实际范围 |
|---|---|
| 指定入口 | 当前任务、`PROBLEM.md`、`GUIDANCE.md`、先行 `N_nonanalytic_wall_consumer_sources_20261021.md` 全文；`OPERATOR.md` 当前启动／偏好段；prior-work 技能。基础任务包的 `RESEARCH_REVIEW.md`、`SOURCE_MAP.json` 各1–90行仅作背景，不声称整包重读。a16 既有审查按任务视为完成，没有重开。 |
| 历史卡 | C020/C029 卡重点 **48–68行**及关键词定位，复用特殊补丁的原范围；没有新读其原 S/P/review，不增加那些历史稿的阅读信用。 |
| Malgrange | 复用项目已有一次提取文本。**2359–2415行**的实解析芽／维数定义；**4010–4448行**分段连续覆盖，包含 VI3.1–3.3的承接、VI3.5／3.6／3.7证明及 VI3.11完整陈述、例子和证明。主要用途为 VI3.11／Example3.11.2；未重读全书或所引 Zariski–Nagata／Łojasiewicz 原论文。没有重新下载或重新提取此书。 |
| Lebl | 新下载固定 v3并提取一次；实际读 p.2嵌入定义、**§2 Theorem2.1完整证明（pp.4–5）**，2.2／2.3陈述；§2相应段164–250行重新定向显示，避免合并输出截断影响。没有重审其 Levi-flat 全局定理，不给正文其余部分完整阅读信用。 |
| 事实／记忆 | 先查 GM，带 project 参数首轮报错，省略参数成功；`2a33c8df36e479e5` 指向已知 C055／VI3.11；verification 入口 `0d2ed75aa3ea9586` 指向 `9777c4cd61c4e2fd`。随后实际 fact_get 回读其假设、第一项及证明1–201行。其余搜索命中不算逐事实阅读。 |
| 公共检索 | 一次精确同维包含命题的 arXiv 定理检索命中 Lebl Theorem2.1；随后只深入上述两部原作。arXiv记录核实最新为v3；作者出版清单核实刊本信息。针对题名／DOI／TIFR的更正查询未见相关更正，未宣称穷尽勘误。AMS DOI页本次网页工具无法取得，不冒称读了出版PDF；Lebl编号按已读v3引用。Malgrange年份以实际官方题名页1966为准，区别于Lebl书目所列1967。 |

本次新增写入只有此笔记及 `literature/papers/0710.3801v3.pdf`、同名 `.txt`。没有新 actor／Goal、数学计算／证书、几何或物理构造、私有记忆读取、根记录／GM／事实图改写、模型账户变更或对外通信。此次有界来源核查自然完成；新增的是准确来源与旧事实复用接口，严格 N 外壁解析性本身不是新增事实。
