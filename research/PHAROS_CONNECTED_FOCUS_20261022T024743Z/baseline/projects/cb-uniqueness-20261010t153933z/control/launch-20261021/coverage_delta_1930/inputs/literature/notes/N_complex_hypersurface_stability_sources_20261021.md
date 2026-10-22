**N：除去已知壁因子后的共同复超曲面稳定性——来源及适用接口**

2026-10-21 UTC；existing native sub56；execution_backend: PHAROS；ADVICE_ONLY / SOURCE_APPLICABILITY。执行 `tasks/launch-20261021/helper_complex_factor_stability_sources.md`。本文只核查下游复解析集工具；未读 a21 活跃证明，未判定 FC，未完成新的物理零墙排除定理，也不是 fact 或 gate。

**判断。** 有可用的局部稳定机制，而且不需要两函数 Jacobian 秩为二、零点简单或法向导数处处非零。最直接的来源是 Demailly 的适当投影证明：在一个固定较大复域中，基准共同零集的维数至多一，就能在固定紧集的较小复邻域保持这个上界。所需定量信息是有限个局部投影的**侧边界上两函数联合模的正下界**，可以从基准解析集取得；不是未知墙的几何预算。

但它必须用于**除壁后的两个函数**。原场的共同零集含已知复化壁，维数二，不能直接套用。C139 的 P2 单独是集合层面的曲线限制，不决定壁因子的重数。补上 P1 可直接核对的球壁因子一般重数为一，并写出轴附近投影的实际纤维，便有一条具体、有限的基线互素性核查链。没有发现还须假设球场点点非零或 rank-two 的理由。这个局部应用仍应由下游 worker 写入完整证明并经过 gate；本札记不将应用建议登记成已接受事实。

**准确的抽象接口。** 设 \(\Omega\subset\mathbb C^3\) 开，\(K\Subset\Omega\cap\mathbb R^3\) 为固定紧集，\(P_0,Q_0\in\mathcal O(\Omega)\)。要求对每个 \(x\in K\)，

\[
 \dim_{\mathbb C}\bigl(\{P_0=Q_0=0\},x\bigr)\le1,       \tag{B}
\]

其中空 germ 允许；等价地，在这些点没有共同复超曲面 germ／共同非单位全纯因子。条件检查在复局部环中进行，不能以实零集上的横截性取代。

所需的稳定表述是：可以选固定开邻域

\[
 K\subset\Omega^-\Subset\Omega^+\Subset\Omega
\]

及 \(\varepsilon>0\)，使任意 \(P,Q\in\mathcal O(\Omega)\) 满足

\[
 \sup_{\Omega^+}\bigl(|P-P_0|+|Q-Q_0|\bigr)<\varepsilon      \tag{S}
\]

时，\(\{P=Q=0\}\) 在 \(\Omega^-\) 中仍处处维数至多一。所有域及阈值只依赖基准 pair、K 和初始复域，先于扰动选定。用包含下述有限侧边界的固定紧集代替 \(\Omega^+\) 上范数也足够；固定较大开域范数是 FC 更方便提供的形式。

这是下述原文证明的明确推论，不是声称作者原文逐字陈述了这个紧集版本。它只保持**没有维数二的共同分量**；不保持零点数、每点重数、曲线拓扑或光滑性，不禁止三复变量中正常存在的一维交集。

**承重来源一：适当投影，所需边界控制在哪里。** Jean-Pierre Demailly, *Complex Analytic and Differential Geometry*，作者网站当前提供的版本标注 **2012-06-21**。准确位置是 Chapter II，Lemma 8.1(a) 与 Proposition 8.2 及其完整证明，印刷 pp.116–117；所用“紧解析集有限”是 II, Theorem 5.9，p.104。[作者原书 PDF](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)

原 Proposition 8.2 说一个固定全纯映射的纤维维数在源点处上半连续；**仅引用这句陈述不足以处理任意扰动映射**。本题能用的是其证明中的下列稳定结构：

1. 在基准共同零点 p 附近，取局部线性坐标 \((w,z)\in\mathbb C\times\mathbb C^2\)，使 \(Z_0=\{P_0=Q_0=0\}\) 与 \(\{w=0\}\) 在 p 仅有孤立交点。维数至多一及有限局部分支允许此选择；不要求 \(d(P_0,Q_0)\) 满秩。
2. 先选 \(z\)-球 \(B\Subset\mathbb C^2\)，再缩小 \(w\)-圆盘 \(\Delta\)，使
   \[
   Z_0\cap(\overline\Delta\times\partial B)=\varnothing,
   \qquad
   m=\min_{\overline\Delta\times\partial B}
          \sqrt{|P_0|^2+|Q_0|^2}>0.                       \tag{E}
   \]
   所有闭包都在起初复域内。这里是投影的侧边界，非整个乘积域的边界；曲线可穿过 \(\partial\Delta\times B\)。
3. 扰动在该紧侧边界上的联合误差小于 \(m/2\)，其共同零集便不接触侧边界。向 \(\Delta\) 的投影因此 proper：紧的基底子集的原像不会从 \(\partial B\) 逃出。每根纤维是 B 内紧解析集，故有限。II-8.1(a) 给共同零集维数至多 \(\dim\Delta=1\)。
4. 在 \((P_0,Q_0)(p)\ne0\) 的点，用一个非零分量的局部正下界。对 K 取有限个较小图、把所有较大图侧边界收进 \(\Omega^+\)，取有限阈值的最小值，即得到 (S)。

这里把原证明的目标平移 \(F-y\) 替换成任意在同一侧边界上足够接近 F 的全纯映射；证明的 properness 与有限纤维步骤完全相同。这说明真正需要的界是什么，也说明不存在暗含的解析参数族、全局 properness、边界光滑性、竞争者曲率界或一致零阶数假设。若只有 K 上的实点一致接近，没有复侧边界控制，这个论证就不能启动。

同书 II-2.1、II-2.3（pp.80–81）给 Weierstrass 准备／带范数界的除法；II-6.6（pp.106–107）给复流形中超曲面局部主理想及因子重数。故这里的“无共同因子”和“无共同超曲面”可作同一局部检查。准备／resultant 是可选实现，不是另一个必须寻找的高级稳定性假设；单纯写“resultant 非零”而不固定准备域及边界裕量仍不足够。本次采用上面的适当投影实现，不另引未读的 resultant 连续性定理。

**承重来源二：参数定理的确切限制及除壁的连续性。** Maciej P. Denkowski, *A c-holomorphic effective Nullstellensatz with parameter*，实际全文来源为 **arXiv:1406.5310v1，2014-06-20**；Theorem 1.1 在 p.2，证明在 pp.3–6，Lemma 2.1 在 p.5。[固定版本 PDF](https://arxiv.org/pdf/1406.5310v1)

原文设 T 局部紧、第一可数，A 是开 \(\Omega\subset\mathbb C^m\) 中的纯 k 维解析集，\(f:T\times A\to\mathbb C^n\) 连续且各截面 c-holomorphic。Theorem 1.1 另要求 **每个参数都有 \(f_t(0)=0\)**，以及基准零集纯维数 \(k-n\)。其第(1)项在邻域中保持该纯维数。取 \(m=k=3,n=2\)，得到的就是维数一的 proper intersection；没有正则值或简单零点假设。证明 pp.3–4 用图收敛、适当投影和交数控制，允许分支、交点碰撞及重数。

不能直接把整个无限维解析形变球当作 T：它通常不局部紧；也不能假定除壁后每个扰动都在同一个点为零。若采用此定理，可在反证序列中取共同零点 \(p_j\to p\)，在较小固定域平移到原点，并取紧参数空间 \(\{0\}\cup\{1/j:j\ge1\}\)。这给出满足两项技术前件的用法，但须写明域缩小和连续性。本文推荐第一来源的侧边界机制，直接避免这两个额外转接。

原 Lemma 2.1 的参数 Hadamard 除法也正好说明已知光滑壁因子如何处理：对固定乘积域 \(\Delta\times V\subset\mathbb C\times\mathbb C^2\)，若 \(h_t(0,y)=0\)，则

\[
 h_t(s,y)=s\int_0^1\partial_s h_t(\theta s,y)\,d\theta .    \tag{D}
\]

在较大固定复域上一致收敛，经过 Cauchy 导数估计在缩小域上给商的一致收敛。这里除的是已知坐标 s，不是 \(\partial_\nu H\)；即使商在一些壁点为零也完全合法。原引理本身给连续性；固定域范数估计及下述移动壁拉回是本题需要书写的应用，不冒称原文已有散射场结论。

发表记录为 *Univ. Iagel. Acta Math.* **54** (2017), 33–41，DOI [10.4467/20843828AM.17.003.7079](https://doi.org/10.4467/20843828AM.17.003.7079)。本次未成功取得可读的发表版完整 PDF，因此以上页码、条件和证明阅读信用严格属于 v1。arXiv 版本页仅列 v1；窄查未见专门勘误，不据此断言不存在勘误。[版本记录](https://arxiv.org/abs/1406.5310)

**C139 基线：P2 给了什么，还须核哪一项。** 以下是来源适用核查，不是重做球唯一性。仍记 \(A=ka>0\)，取 P1 的全模场 \(W_A(t,\mu)\) 及 \(W_A^\sharp\)。定义

\[
 R_A(t,\mu)=\frac{W_A(t,\mu)}{t-A},\qquad
 R_A^\sharp(t,\mu)=\frac{W_A^\sharp(t,\mu)}{t-A}.          \tag{Q}
\]

P1 的全角零迹使两个商在 \(t=A\) 可去；其余域仍为 \(\mathbb C^*\times\mathbb C\)。检查基准互素性时有三项不可省略：

| 检查 | 精确来源及适用判断 |
|---|---|
| 非参考正半径 \(b\ne A\) | P2 原量词覆盖每个 \(b>0\) 及任意复 \(\mu\)。若 (Q) 的共同零集在 \((b,\mu_0)\) 有曲线 germ，它也是原两场的共同 germ，直接矛盾。奇点／分歧由原 §2.2 的有限局部分支参数化保留。 |
| 参考半径 \(b=A\) 的其他曲线 | 原证明 §2.5 已给每个承载的共同曲线 t 恒定；也可只用 P2 的全正半径量词与一变量开映射：若 t 沿经过 \(t=A\) 的分支非恒定，其像含有 \(b>0,b\ne A\)，可在那里重新取 germ，违 P2。因此任何剩余共同曲线只能沿 \(t=A\)。 |
| 是否还剩一个 \(t-A\) 因子 | **P2 的集合陈述不回答重数。** 还要核 \(\partial_tW_A(A,\cdot)\not\equiv0\)。这是 P1 原全模公式和 Wronskian 即可提供的检查，见下式；不需要点点非零。 |

具体地，C139 P1 使用的 \(h_l=j_l+i y_l\) 与
\(j_l y_l'-j_l' y_l=A^{-2}\) 给

\[
 \left.\frac{d}{dt}\left(j_l(t)-
             \frac{j_l(A)}{h_l(A)}h_l(t)\right)\right|_{t=A}
       =-\frac{i}{A^2h_l(A)}.
\]

由于 P1 给全部导数的紧集收敛，Legendre 零阶系数可合法取出：

\[
 \frac12\int_{-1}^{1}\partial_tW_A(A,\mu)\,d\mu
       =-\frac{i}{A^2h_0(A)}\ne0.                        \tag{M}
\]

所以 \(R_A(A,\mu)=\partial_tW_A(A,\mu)\) 并非恒零整个函数；它不能在任意 \(\mu_0\) 的开角邻域恒零。即使 \(R_A(A,\mu_0)=0\)，也不使 \(t-A\) 整除该二变量 germ。共轭商同理。这是**沿球壁除子的一般重数为一**，不是每点径向零简单。径向导数在个别点的零、切向高阶零、分歧均未被删除。

因此，P1/P2 与这项明确的重数检查支持的基线是：在每个 \(b>0\)、\(\mu_0\in[-1,1]\) 附近，(Q) 的共同零 germ 是空或零维。若非孤立，C139 §2.2 的局部曲线参数化会给前两行所讨论的曲线；剩下 \(t=A\) 的可能由 (M) 排除。这不是要求两商无共同零点，更不是把 P2 改写成三变量没有共同曲线。

**提升到三复变量：轴与平方根。** 在离中心正距离的实紧集附近，先取与实正半径一致的单值分支

\[
 r(z)=\sqrt{(z-c)\cdot(z-c)},\quad
 t=kr(z),\quad \mu=\frac{(z-c)\cdot d}{r(z)}.
\]

点积为复双线性；通过缩小管状复域可保持 \(r\ne0\)，没有穿越 \(t=0\) 或声称中心可去。对 C139 中 \(e^{ikd\cdot c}\) 的非零相位及因子 k，局部因子问题不变。球场除 \(r-a\) 后，正是 (Q) 经这个映射的拉回，乘一个固定非零常数。

离轴处 \(z\mapsto(t,\mu)\) 为局部 submersion；轴上不能引用该句。取复正交坐标使 \(d=e_3,c=0\)，固定 \((t,\mu)=(b,\eta)\)，\(b\ne0\)，其纤维满足

\[
 z_3=\frac{b\eta}{k},\qquad
 z_1^2+z_2^2=\frac{b^2}{k^2}(1-\eta^2).                 \tag{A}
\]

每根纤维的复维数都是一。尤其 \(\eta=\pm1\) 时，第二式成为
\((z_1+i z_2)(z_1-i z_2)=0\)：两条一维复支在实轴点相遇，没有二维异常纤维。故一个局部孤立的二变量共同零点提升后至多给一维复零集，**不会变成共同超曲面**。这也说明“二维 P2 禁止三变量共同曲线”是错误的说法：轴上的这两条复支和离轴的一维纤维原本就允许。

这里需要的只是 K 上逐点局部核查及有限覆盖，不是全域有限分支、无分歧投影或全角紧性。若使用 P2 的弱摘要却没有 (M)/(A)，基线应用就未写完整；若使用本次重开的 P1/P2 原文，这两项有具体可核的来源／坐标形式，不应重新把它们包装成未知的法向导数下界。

**FC 之后仍须写出的除壁接口。** 假设仅为讨论下游用途，FC 在其固定 \(T_\tau\) 上确实成立，且 f 在指定复角邻域小。记 \(H_f^\sharp(z)=\overline{H_f(\bar z)}\)，选共轭对称的较小管域。与实壁相容的已知因子为

\[
 g_f(z)=r(z)-a-f(\omega(z)),\qquad \omega(z)=(z-c)/r(z).
\]

f 在实 S² 上取实值，恒等原理使相关复图中 \(g_f^\sharp=g_f\)。正确接口有三步，不能仅把 \(H_f\to H_0\) 的范数除以 \(\inf|g_f|\)：该 inf 在壁上为零。

- **确切消失。** 从 H_f 在实际外侧等于原场、实际 Dirichlet 迹为零，得到实已知壁上的零值。其在复化壁图上的全纯限制，由实解析壁的极大全实实片上的恒等原理为零；同样处理 \(H_f^\sharp\)。所以局部确实可除 g_f。只知道近似零迹不够。
- **固定图及较大域。** 在有限个固定复角图 \(y\in\mathbb C^2\) 中用 \(s=r-a\)。移动壁为 \(s=f(y)\)，拉回 \(\Phi_f(s,y)=(s+f(y),y)\) 后因子成为 s。选定 \(\Omega^-\Subset\Omega^+\Subset T_\tau\) 的图版本，使全部小 f 的拉回留在较大原域；所有缩域余量、角图和阈值先于 f 选定。实相容图使 sharp 也可用同一拉回。
- **商的范数。** FC 与 \(\Phi_f\to\mathrm{id}\) 给 \(H_f\circ\Phi_f\to H_0\) 在较大固定图上一致接近；(D) 及 Cauchy 估计再给
  \[
    \frac{H_f\circ\Phi_f}{s}\longrightarrow\frac{H_0}{s},
    \qquad
    \frac{H_f^\sharp\circ\Phi_f}{s}
          \longrightarrow\frac{H_0^\sharp}{s}
  \]
  在缩小固定图上一致接近。远离已知壁的有限图可直接除以离零有正距离的 g_f。由此向 (S) 提交的是**商 pair**的复域控制。所需导数来自较大复域的 Cauchy 估计，不是另索原物理 Neumann 数据。

完成上述接口后，(B)/(S) 排除较小固定域中的**额外共同复超曲面**；已知壁仍作为原两场的共同因子存在。这里不除以任何未知内体场、不归一化未知振幅、不假定未知体的几何紧性，也不删共振内核。因子可在重叠图间相差非零全纯单位，局部维数结论不要求一个全局主因子规范。

**实际尚未支付的边界。**

| 事项 | 本次结论 |
|---|---|
| 抽象稳定性来源 | 已实际读到足够机制；推荐固定侧边界／有限投影实现，明确是原文证明的推论。无需再假设 rank-two 或简单零。 |
| 球的复局部基线 | P2 不能单独控制重数；P1 的 (M) 加 (A) 给出准确可核补项。本文是适用性建议，新应用仍由 worker 完整书写与 gate。 |
| FC 本身 | 未读、未判定；仍由 a21/sub58 负责。本文不以条件分析暗示其已成立。 |
| 移动已知壁的定量除法 | 给出了固定图、缩域、恒等迹及 Cauchy 范数接口；不能省略成原函数连续即商连续。此处没有检查 a21 是否已经提供这些量词。 |
| 任意未知内墙到共同因子的入口 | 不在本任务内。需要实际场识别、真实可达流体侧和墙片的合法解析化；不先假定完整未知墙解析或 \(G_B\setminus\overline{B_\rho}\) 连通。 |
| 中心及环带以外 | 只讨论预定 \(\rho>0\) 的固定紧集；不支付中心延拓或小内体消费者。 |
| 一般 CB、全频一致邻域、通常 C¹/Cᵐ 近球 | 均未得到；这里只是固定 k、固定解析拓扑及固定复域上的下游工具。没有世界新颖性判断。 |

**阅读及获取账本。** 下列位置均在本项目内；未读其他项目或 worker 私有记忆，未访问兄弟活跃证明。

| 对象 | 实际读取范围／保存位置 |
|---|---|
| 本任务与约束 | 本任务全文、PROBLEM 全文、OPERATOR 当前授权／偏好段；GUIDANCE 当前优先级／历史使用／禁止外发段。长合并输出有截断，未将 OPERATOR 历史长段记为全文信用。应用了 prior-work 的窄范围来源核查程序，未执行其 main 分配／全局账本流程。 |
| 指定前沿卡 | `control/launch-20261021/N_ANALYTIC_REFERENCE_FRONTIER.md` 的判断、P1/P2范围表、FC完整量词、三变量除壁段及边界；`N_REFERENCE_WEAK_NODAL_BRIDGE.md` 全文。没有重做独立 N 审读。 |
| 既有文献 | `literature/notes/N_analytic_set_nonseparation_sources_20261021.md` 与 `N_complex_zero_source_interface_20261021.md` 全文；文件名索引未显示本次两篇承重来源的既有副本，才新增下载。既有不分割来源不能代替本次复域稳定性。 |
| C139 原件 | 只读镜像 `materials/rethlas-history-20261021/repository.git`；commit `7cc51ec9ce79bf19e49b0514fa8bfce5756096df`；路径前缀 `research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139/activations/20261015T091130Z/publication/archives/receipt_final_001/files/math/`。本次精读 `PROOF.md` P24–166（P1/P2、全模收敛、局部分支、常半径）；先前大输出中其余部分不计本次完整重读。`review_001/ACTUAL_RESPONSE.json` 本次全文：correct、errors/gaps空，明确覆盖全正半径 P2 及其承重证明。源 hash 在返回内为 `638f8279486437a2c7a1700050591003079710d432254bb38424e93f65b8405a`；本次没有重复原 gate 或完整请求字节核验。 |
| Demailly 2012-06-21 | 新保存 `literature/papers/Demailly_Complex_Analytic_Differential_Geometry_2012.pdf` 及一次提取 `.txt`。实际读 II-2.1/2.3 pp.80–81（准备陈述、除法完整证明）；II-5.7–5.9 p.104及证明；II-6.2/6.6 pp.106–107相关陈述／因子证明；II-8.1/8.2 pp.116–117完整证明。p.117 已逐图核对，侧边界确为闭基底乘纤维边界；核图 `Demailly_2012_factor_stability_p117.png`。455页并未通读。 |
| Denkowski arXiv v1 | 新保存 `literature/papers/1406.5310v1.pdf` 及一次提取 `.txt`。实际读 pp.1–6 的定义、Theorem1.1及证明、Lemma2.1及证明，及pp.8–9书目；§3未完整核读。Theorem1.1 p.2 已逐图核对，核图 `1406.5310v1_factor_stability_p2.png`。原文明确含固定原点零值前件，不能略去。 |
| Denkowski 发表版 | 核对作者机构书目／期刊和 arXiv 发表记录。期刊 PDF curl 遇证书链错误；公开仓库下载返回 HTML而非PDF，已正确保存为 `Denkowski_2017_repository_download_response.html`。网页抓取亦未取得可读完整正文。没有绕过账户或把 HTML 记作论文阅读。 |
| Tworzewski–Winiarski 1983 | 仅查到 *Continuity of intersection of analytic sets*, Ann. Polon. Math.42,387–393的准确书目及Denkowski的引用。公开下载返回HTML，另一个候选路径404，未取得原正文，故**不把其主定理作为本次直接已读的承重引用**。HTML记为 `Tworzewski_Winiarski_1983_download_response.html`。没有继续展开第三条长文献链。 |
| 检索 | 先作 GM 查询；显式项目短名报错，默认当前绑定成功，但返回主要是既有N桥，未继续读取其活跃稿。arXiv theorem检索一次，查局部一致全纯映射及proper零集；Bilski等命中只有线索，未采用也未下载。随后公共网页窄查 proper intersection／Tworzewski／Demailly／Denkowski；二手页面只用于定位，数学依据仅以上两份实际原文。 |

本次只有本札记及必要公开来源／提取文本／核图写入。没有新 actor、Goal、gate、数学计算、证书重放、私有记忆读取、GM／事实图／ROUTES／根控制修改、模型／账户变更或外部发布。此有界来源适用任务完成后自然结束。
