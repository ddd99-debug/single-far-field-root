**一侧实际场的完整 filled-domain restriction：容量机制的来源接口**

2026-10-21 UTC；sub58 接续；ADVICE_ONLY / SOURCE_INTERFACE。本卡不生产新定理，不重审 `N_ONE_BODY_CAPACITY_NESTED` 或 `X_LOCAL_STABILITY`，不授予任何扩展结论接受状态。当前容量候选的在审状态按本次任务所给记录保留。

答案是肯定的，且直接承重的原生来源已经存在：**`4cd51a75ed22d09d` 第1项已给非空完整 filled 域上的非零实际场、$H^1_0$ 和变分 Helmholtz 方程。** 其证明 §§0–1 明确支付全边界零值与任意粗糙 filled 边界的距离截断。结合 `e069ec44db95bf21` 的完整 X 入口，已知 $D$ 一侧在 X 中必有非零 restriction。严格嵌套不是这个一侧 restriction 接口的必要条件。C043 的尾部限域与 C084 的 filled 定义还给同一固定球中的完整支撑，而非只限住 $B\setminus D$。这里没有识别出新的 trace、交线或 hidden-component 缺口。

这个判断的范围是“既有来源足以供应所问接口”，不是“容量邻域对所有竞争体的扩展定理已证明”。较小竞争体使已知侧 restriction 为空，仍须走既有独立支路；一般 X 的 restriction 也不是两实际零延拓场之差，不能一并继承 C043 的全部两源收敛结论。

固定原 $k,d,p=e^{ikd\cdot x}$、系数一、完整 FF4 和两原 CB 障碍 $D,B$。以下用 $E$ 表示问题所称共同无界流体 $G$，避免与自身外域混淆：

\[
G_D=\mathbb R^3\setminus\overline D,\qquad
G_B=\mathbb R^3\setminus\overline B,\qquad
E=\text{the unbounded component of }G_D\cap G_B,
\]
\[
K=\mathbb R^3\setminus E,\qquad
\boxed{\ O_D=G_D\setminus\overline E
       =\operatorname{int}K\setminus\overline D\ }.
\]

这是 `4cd` 的原定义与 C084 filled 集的**精确集合对应**，不是以 $B\setminus\overline D$ 代替完整域。令 $u_D$ 表示 $U_D$ 穿过自身材料的零延拓；原事实把 $U_D|_{O_D}$ 另记为 $u_j$，本卡为避免混淆不沿用该简写。所有这些延拓都是 Sobolev 函数的定义，没有在材料内赋予实际 Helmholtz 场。

令

\[
H=(G_D\cap G_B)\setminus\overline E,
\qquad M_D=B\cap G_D.
\]

`4cd` 第6项及证明 §7 给出 $O_D=M_D\sqcup H$ **仅在忽略原壁零体积集合的意义下**。这里 $H$ 包含全部 bounded common-fluid 分量，允许无限多个。精确开域仍是上框的定义：位于 $G_D\setminus\overline E$ 内的 hidden $B$-壁点也是 $O_D$ 的内点；不能把这些点删除后再向两侧各加 Dirichlet 条件。$U_D$ 在那里使用同一个自身外域中的实际场，无须与 $U_B$ 相等。

共同材料 $D\cap B$ 完整保留在 $K$ 中；它属于自身材料，故不属于 $O_D$，且 $u_D=w_D=0$ 于其中。不能将它删去以改造原对，也不能在那里求 $U_D$ 的正质量。C084-R3 保留全部 hidden 和共同材料的结论在此照原范围使用。

**全边界零值已有明确来源。** `4cd` 证明 §0（82–110行）与 §1（150–175行）明确给出

\[
\partial O_D\subset\Gamma_D\cup\Gamma_B,
\qquad
\partial O_D\cap G_D\subset\partial E\cap\Gamma_B.
\]

在自身壁上使用原 Dirichlet 条件；在后一个集合上，只从 $E$ 使用 $U_D=U_B$ 与 $U_B$ 的原壁零值，再利用 $U_D$ 的自身外域连续性。交到自身壁的点由自身零值覆盖。这是整个 $\partial O_D$ 的连续零值，不是只在光滑暴露面上、几乎处处或删掉交线后的断言。也没有从 $E$ 向 hidden 分量传播两场相等。

原光滑壁给 $u_D$ 在每个固定球上的 Lipschitz 零延拓，因而原证明得到

\[
|U_D(x)|\le C_D\operatorname{dist}(x,\partial O_D),\qquad x\in O_D.
\]

`4cd` 已用这个估计与距离截断、紧支撑磨光支付 $U_D|_{O_D}\in H^1_0(O_D)$。此处 $H^1_0$ 是 $C_c^\infty(O_D)$ 的 $H^1$ 闭包；不是某个未证明存在的 Lipschitz trace 空间。截断常数可以依赖单个原对，**不要求在移动对上统一**。这既不要求 $\partial O_D$ 有限分量，也不要求有限周长、光滑、Lipschitz 或全局 $H^2$ 正则性。

因此所问函数就是该已接受 restriction 的标准零延拓：

\[
w_D=\operatorname{Ext}_0(U_D|_{O_D})
   =\mathbf1_{O_D}u_D\in H^1(\mathbb R^3),
\qquad \operatorname{supp}w_D\subset\overline{O_D}\subset K,
\]
\[
\boxed{\ \nabla w_D=\mathbf1_{O_D}\nabla u_D\quad\text{a.e. on }\mathbb R^3\ },
\qquad
\boxed{\ \int_{\mathbb R^3}|\nabla w_D|^2
          =k^2\int_{\mathbb R^3}|w_D|^2\ }.
\]

第一梯度式是 $H^1_0$ 零延拓的直接接口，第二式是 `4cd` 第1项变分本征方程以自身作测试的能量式；不是本卡另提的新引理。非空 $O_D$ 时，`4cd` 同项明确保证 $w_D\ne0$，依据是自身**连通**外域的唯一延拓与原单位行波远部。全部分量及其实际振幅保留，不作任意本征函数替换或归一化。

令 $L=\Delta+k^2$。能量式不表示 $Lw_D=0$ 于全空间。完整弱源仍由

\[
\langle Lw_D,\varphi\rangle
=-\int_{O_D}\nabla U_D\cdot\nabla\varphi
  +k^2\int_{O_D}U_D\varphi,
\qquad \varphi\in C_c^\infty(\mathbb R^3),
\]

给定，属于紧支撑 $H^{-1}$ 分布。只在 $O_D$ 内的测试上由 PDE 消失。此接口不需要将所有 hidden 边界展开为面密度，更没有删去原壁源。尤其不能把 $Lw_D$ 自动写成两原完整壁源之差。

**X 中已知侧非空由 e069 支付，而非假设。** 该事实第2项在每个暴露横截点给坐标盒

\[
G_D=\{a>0\},\qquad G_B=\{b>0\},
\qquad E=\{a>0,b>0\}
\]

（等式均限于该盒）。于是两实际 restriction 的局部区域分别为

\[
O_D=\{a>0,b<0\},\qquad
O_B=\{a<0,b>0\}.
\]

X 的暴露圈非空，故任意指定为“已知”的原成员都有一个非空开扇区供 `4cd` 的非零结论使用。共同材料扇区 $\{a<0,b<0\}$ 仍在 $K$ 内，不能当作自身外域的一部分；其余 hidden 分量无需逐个清点。e069 给的是整个局部 common-fluid 象限属于 $E$，并非只有切锥，这使这里的域对应没有隐藏的局部 entry 假设。

“已知 D 侧暴露”最好用 $O_D\ne\varnothing$ 或“存在属于 $G_D$ 的对方暴露壁”表达。**仅说自身壁 $\Gamma_D$ 有暴露点不够**：当 $D$ 是严格外层时，其壁全部暴露，$O_D$ 却为空。对一个假设不同的原匹配 CB 对，e069 第3项恰给以下穷尽表：

| 原对分支，保持已知成员为 $D$ | 完整 $O_D$ | 本接口的作用 |
|---|---|---|
| N，$\overline D\Subset B$ | $B\setminus\overline D$，非空 | 当前较大竞争体所用实际壳；全域定义退回原壳 |
| X | 包括 $B\cap G_D$ 与全部 hidden 流体，且非空 | 供应同一已知场 restriction、梯度式与能量式 |
| N，$\overline B\Subset D$ | 空，因为 $E=G_D$、$K=\overline D$ | 已知场 restriction 不承载质量；须保留较小竞争体的独立支路 |

**接触包含不留第四种情形。** 所用已接受结论是 `e069ec44db95bf21` 第1项的同侧接触传播／异侧接触不可能，以及第3项对原成员的严格 N/X 二分。包含对不可能有横截交线；若它是不同的同数据 CB 对，便落在 N，原闭包严格内含。若出现同侧暴露接触，则第1项迫使两体相同。因此这里没有把“严格 N 候选”默默推广成接触 N 定理。C096/C097 的完整拓扑与 ports 不需要新增调用，e069 本身已经提供所需完整接受陈述。

**C043 限住竞争体后，完整 filled 区域也随之限住。** [C043 正容量接口卡](C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md) §3 对原 P32:84–88 的阅读已明确：由已知实际场的统一外球数据取得 $|s_D(x)|\le C/|x|$，进而在固定远部 $|U_D|\ge1/2$；任意匹配竞争体若伸到该远部，取其最大半径壁点，外向射线属于共同无界流体，整壁零值便与已知场的远部下界矛盾。这个步骤没有嵌套前提，也不要求 $B$ 容量接近参考体。

选择该半径同时超过已知 $D$ 的固定 ambient 球。于是两材料闭包均在同一闭球 $\overline{B_R}$ 内。C084-R3 Lemma 2 的原几何理由正是：包住两材料的球外 common fluid 连通且属于 $E$。因此

\[
K\subset\overline{B_R},\qquad
\overline{O_D}\subset\overline{B_R},\qquad
w_D\in H^1_0(B_{R'})\quad(R'>R).
\]

bounded hidden 分量不能越出这个球，否则其球外点已经属于 $E$。所以无需另估计 hidden 数量、直径或其相对于材料的距离。这里用的是球；没有声称任意非凸人工包络自动具有同样性质。尾部估计对容量邻域的**统一性**仍由当前候选自己的实际场收敛输入承担，本卡不从每个单体各自的存在性补出统一常数。

把四个指定疑点与来源逐项对应如下：

| 所问接口 | 已支付的准确来源 | 不附加的假设 |
|---|---|---|
| 整个 $\partial O_D$ 的已知侧零值 | `4cd` 第1项，proof §§0–1；仅在 $E$ 使用两场相等 | 不要求 hidden 两场相等，不截掉交线 |
| $H^1_0$、紧零延拓、第一梯度与能量 | 同一事实的距离截断、变分方程与 $H^1_0$ 零延拓接口 | 不要求 filled 域光滑、Lipschitz、有限周长或有限分量 |
| X 的指定 D 侧非空／实际场非零 | e069 第2–3项的两个实际独占扇区；`4cd` 第1项非零性 | 不把共同材料当流体，不从“至少一侧”偷换为指定侧 |
| 整个 filled 支撑的统一限域 | C043 P32:84–88 的已读卡；C084-R3 Lemma 2 | 不仅限 $B\setminus D$，不要求未知 $U_B$ 的范数控制 |

**可供应的容量消费者与不能一并移植的部分。** 对已知场列，正确 mask 将是

\[
\chi_n=\mathbf1_{O_{D_n}},\qquad
w_n=\chi_n u_{D_n},\qquad
\nabla w_n=\chi_n\nabla u_{D_n}.
\]

这正是当前较大 N 支路所需的单侧实际振幅接口；连同非零性、能量式与统一支撑，可交给 C043 的原质量／二值 mask／梯度机制检验。C043 的 Fourier 支撑体积步骤只消耗非零 $H^1_0$ 能量关系和支撑体积；它不消耗光滑壳边界。不能把这一方法或其常数 $v_k=3\pi^2/(16k^3)$ 重新记为新发明。

若参考体记为 $D_0$，材料内质量的范围核对仍不可省略，但新域没有增加这项负担的几何形式：由定义直接有

\[
O_{D_n}\cap D_0\subset D_0\setminus\overline{D_n}.
\]

因此应核对的是原容量小差集控制与实际 $u_{D_n}\to u_0$ 是否按当前完整候选的准确假设供应同样的材料内控制。不能因 $U_0$ 在 $G_0$ 无零点就忘掉 $u_0=0$ 在正体积 $D_0$ 中。也不能把 $H^1$ 收敛提升为移动 $U_{D_n}$ 处处无零点。本卡止于这些输入对应，不重做质量极限、$w/U_0$ 的排除或全竞争体的统一阈值证明。

有一个必须保留的**场／源身份差别**。设 $w_B$ 是另一侧的完整 restriction，$u_B$ 是另一实际场的自身零延拓，则按完整域分解

\[
u_D-u_B=w_D-w_B.
\]

一般 X 中不能删掉 $w_B$ 写成 $w_D=u_D-u_B$。在 hidden 流体上，前者的一侧值为 $U_D$，实际差场为 $U_D-U_B$；在 $D\cap G_B$ 上，$w_D=0$ 而实际差场为 $-U_B$。所以本接口确实可只用已知 $U_D$ 的强收敛与实际 restriction，但它**不**供应未知 $u_B$ 在完整球内的强收敛，也不把 $u_D-w_D$ 识别为 $u_B$。$u_D-w_D$ 是共同无界场的零延拓。C043 严格 N 中据实际差场得到的两原物理源收敛，不能原样归给这个一般 X 的单侧 mask。

同样，$K(D,B)$ 是每个假设匹配对的广义 filled 集，$O_D$ 是它在自身真实外域中的开部分；它们既不是参考障碍 $D_0$，也不是已证明存在的光滑极限障碍。上述接口不提供 $K_n$ 的光滑极限、拓扑稳定或每个 hidden 边界的正则极限。所需对象是固定球内的实际 Sobolev 函数及其 mask，而非新造 admissible obstacle。

历史归属应分清：C084-R3 已完成 arbitrary-contact filled 几何、全 hidden 保留、实际整块重组与完整差源 cutoff；其第5项明说的是两场之差，不能只凭它代言单侧本征 restriction。**这一步的直接接受来源是既有 `4cd51a75ed22d09d`，不是 stage11a11 候选。** e069 已支付当前 CB 的真实 N/X 入口及接触包含边界。C043 phase032 已完成原振幅质量、二值 mask、强梯度、弱源及非零分量消费者；C029 已完成参考体自身的无零点／第二谱准则。潜在新增工作只能是当前一方容量邻域结论在完整 filled mask 下的适用性与量词闭合，不是重新命名这些机制。

本次没有发现要求增加一个独立“全边界 trace 引理”的实质缺口。尚未完成／接受的是扩展消费者本身；较小 B 的分支仍是当前严格 N 候选的独立内容，不能由空 $O_D$ 的质量论证代付。

唯一建议的新 worker 问题：**在当前整包的自然 gate 边界之后，保持其参考体假设、容量度量和 ambient 限制，能否用 `4cd` 的完整 $O_{D_n}$ 替换较大 N 壳，将所有非包含竞争体的实际 mask 送入同一原振幅消费者，并在完整结论中仅以 e069 将剩余 proper-contained 分支归回已有严格 N 支路？** 要求明确核对材料内质量与 $w_n\ne u_{D_n}-u_{B_n}$ 的身份差别，不增加 $U_{B_n}$ 收敛假设。这里仅建议一个完整应用问题，不另派 trace、hidden 或原历史机制重证任务。

**本次定向阅读记录。** 原件仅取本项目材料及固定历史镜像 `materials/rethlas-history-20261021/repository.git`，提交 `5afeef3da02a27edf671e3b35f90083fd504ec03`。历史根缩写为 `research/SPRINT-10D-20260905/A01/independent_relay_001/`。下列行号指相应原 proof/string 的行号，不假称为 fact 文件外层包装行号。

| 来源 | 本次实际覆盖与用途 | 阅读边界 |
|---|---|---|
| [既有 C084-R3 卡](RESTORED_C084_RECOMBINATION_INTERFACE.md) | 全文，包括已完成的 R034/R035 和原 fresh correct 绑定记录 | 沿用既有直接审查链；没有重放原审或把历史 baseline 降为无效 |
| [R035](../../materials/by-id/R035.md) | 35行完整 statement | 核对任意接触、完整 hidden、完整差场及无额外正则前提 |
| [R034](../../materials/by-id/R034.md) | 定向完整读20–45、90–129行，即 Lemmas 2–3、7 与 scoped theorem；另有关键词定位摘录 | 原疑点是 filled 几何是否供应单侧 restriction；不声称本轮再读全部135行，不重证 |
| C084 `phase078/SUBMITTED_PROOF_REQ1.md` | 标题／关键词定向检索，定位 Module II 与所附 B4 F1/F5 | 搜索输出有截断，只记定位，不记整稿重读；不消费其他模块 |
| C084 `dependencies/c083/B4_CARRYING_FOUNDATIONS.md` | 1–18、60–68行；直接调用范围为 F1、F5 | 核对原壁 Lipschitz 零延拓及粗糙域边界限制；F5 指向的 rough-defect proof 未另开，所需完整截断由原生 `4cd` 直接支付 |
| [e069ec44db95bf21](../../fact_graph/facts/e069ec44db95bf21.md) | 本次 `fact_get(with_proof=false)` 完整 statement | 使用第1–3项及末尾 hidden/原域限界；本轮没有重读其 proof |
| [4cd51a75ed22d09d](../../fact_graph/facts/4cd51a75ed22d09d.md) | `fact_get` 完整 statement；proof 1–190、524–560、659–684行定向读取 | 全边界、$H^1_0$、非零、变分方程与完整 hidden；后段仅对照分解，不称全781行 proof 重读 |
| [C043 正容量接口卡](C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md) | 全文分段补齐，尤其 §§3–7；初次长显示截断后补读相应段 | 使用卡上对 P32:84–149、153 及 S:28 的明确读取；本次没有重开 C043 原 P/review、程序或证书 |
| [C020/C029 接口卡](C020_C029_POSITIVE_SCOPE_INTERFACE.md) | 75–130行，消费 §3 已证参考体准则与包含支路范围 | 不重开 C029 原计算／证明；未将准则自身当新容量邻域定理 |
| [C096/C097 接口卡](C096_C097_TOPOLOGY_PORTS_INTERFACE.md) 及 X overlap/source 卡 | 定向关键词定位，确认 e069 已消费的接触包含入口 | 未新增 C096/C097 原件或 ports 调用；不依赖其未重读部分 |
| GM `6e84a1061af6a48f` | 获取 AUTHOR_UNVERIFIED 条目，只消费开头 $O_j$ 定义及其指向 `4cd` 的来源线索，随后实际回读原生事实 | 长返回截断不计全文阅读；其 L2 conormal、kernel、source-image 与 rank 断言全部未作为事实或本卡前件 |
| 本项目 `PROBLEM.md`、`OPERATOR.md` 当前授权／偏好、`expert_guidance/GUIDANCE.md` | 固定问题与当前 N/C043/C137 优先、真实 X 并行及历史使用约束 | 不执行旧阶段运行命令；不接管主线程 |

本次仅新写本卡。没有新 actor/Goal、fact_submit、候选重审、数学计算／证书重放、物理构造、额外入射、worker 私有记忆读取、root ledgers/GM/ROUTES 编辑、模型账户变更或外部发布。
