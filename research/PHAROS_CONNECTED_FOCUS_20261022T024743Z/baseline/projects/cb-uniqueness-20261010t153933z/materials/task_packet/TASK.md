# Pharos 执行提示词：一般 CB 的单平面波唯一性

任务标识：`PHAROS_CB_UNIQUENESS_01`  
编写日期：2026-10-10 UTC  
性质：**可执行的下一阶段提示词；上传此文件不启动研究。**  
数学输入：`ddd99-debug/single-far-field-root@5afeef3da02a27edf671e3b35f90083fd504ec03`。  
Pharos 适配参考：`frenzymath/Pharos@aa0b72e4a7211311a3156ef7d993cd3be9f57445`；本地实际版本须另行记录。

---

## 0. 操作者意图、权限与持续约束

你在用户已经安装的 Pharos 环境中执行本文件。用户的方向原话是：

> 现在在攻克猜想的连通边界版本，并且我希望直接尝试证明它的正确性而不是找反例。

最新归档进一步明确：

> DECISION.json 已登记 SWITCH_TO_UNIQUENESS。后续只推荐一般 CB 唯一性证明，不再补开构造试验。

只有操作者明确要求“读取并执行本文件”时，才开始下面的一个有限研究阶段。届时，按该执行请求及当前会话判断已有授权，不为已具体给出的同一目标反复索取通用确认。仅收到链接、阅读请求或文件上传不算启动命令。

本轮活动方向固定为 **UNIQUENESS_ONLY**。这约束 main、worker、helper、reviewer，以及 worker 完成 TASK 后的自主工作：

- 推进一般 CB 的正向证明；允许发现候选引理错误、证明循环或缺少假设，并据此修正路线。
- 原固定族、二阶匹配、新半径、新模态、新供体、环面/材料管改造、近根搜寻和以目标反例为交付物的路线均由操作者关闭。在 `ROUTES.md` 中记为 `human-closed` 并引用本节；不得因空闲、任务结束、Goal 恢复、默认技能建议或某条证明路线失败而重开。
- 对候选引理作最小逻辑反检验属于证明审查；不得扩展为新的物理反例构造项目。选择证明方向不等于预先认定命题成立。
- 保留固定单位平面波、完整散射响应、全部原壁、全部真实流体分支和全部共振内核。不得把有限模态、辅助入射或自由指定密度当作原问题。
- 本轮运行写入明确归属的 Pharos 项目目录；Git 归档只向新建的本轮研究目录和独立分支写结果；C064、原分叉及其 index、旧作者分支、`control/**`、canonical、PR91 和不属于本轮的 Goal 均保持原状态。不得 merge、强推或自动开启下一阶段；不得发送 issue/PR 评论、邮件、Slack 或联系专家。
- 用户明确升级到 Pharos。因此旧 RH 工作流只作为历史，不伪造 `RH_MODE`、旧 Rethlas UUID 或不存在的 Pharos API。结果写 `execution_backend: PHAROS`，另记实际安装版本和真实调用证据。

## 1. 先由 ops 准备，再由 main 研究

### 1.1 只读检查

在实际 Pharos 根目录读取当地 `AGENTS.md`、`OPERATOR.md` 和相关角色契约。确认以下命令在安装版本中的真实语义：

```bash
pharos --help
pharos list --json
pharos status <project> --json
pharos main status <project>
pharos verify status <project>
pharos index status <project>
pharos monitor status <project>
```

记录安装 commit、项目标识、模型和资源上限、main/worker/服务状态。沿用已授权设置，不为了匹配本提示词重装、升级、改账号、扩大预算或更换模型。参考版本与本地差异写入 `ENVIRONMENT.md`；实际帮助和源码控制命令细节。

若已有明确为本轮准备、固定目标与本文件一致、且复用不会改变受保护旧 Goal 的 Pharos CB 项目，复用它及其项目 main；该项目已有 PROBLEM.md 只读核对，不重写。旧 Rethlas/Archon 的 Goal ID 不自动等于 Pharos 项目或 Goal。若尚无这样的 Pharos 项目，或复用只能通过改写/恢复受保护的旧 Goal 实现，则在本文件被正式执行时，按当地 ops 流程建立一个本轮独立项目；不要为了复用而修改旧 Goal，也不要另开第二个活动项目做同一阶段。新项目启动前完整准备下述目标与材料。

Pharos main 使用真实的 Codex Goal 机制。不存在 `pharos goal ...` 命令。本轮最多一个项目 main 和一个活动项目 Goal；仅恢复本轮明确归属且执行请求授权的 Goal。旧归档中的 deadline、T0、paused 记录属于历史，不能冒充现在的时钟或进程状态。

### 1.2 固定输入与项目内材料

同目录 `SOURCE_MAP.json` 给出源仓库、完整 commit、原路径、Git blob SHA、SHA-256、阅读范围和建议材料层次。用现有 Git 凭据取得指定 commit；由 ops 把所需原始字节放入项目 `materials/`，校验哈希并写源路径映射。不得把默认分支文件替代固定输入；不得把旧 packet001 当成修订后的 packet002。

同时把本次实际执行版本的 TASK.md、RESEARCH_REVIEW.md、SOURCE_MAP.json 与 CHECKSUMS.sha256 放入项目内明确的指导材料目录，记录提示词包本身的 commit 与哈希。提示词包版本与历史数学输入 baseline 分别登记。下发 TASK 使用实际项目内路径，不假定研究评估位于项目根。

main/worker 从项目内材料读取，不自行扫描其他项目、父目录、旧 archives、host 私有目录或别的 worker 的 `local_memory`。需要增补明确的承重来源时，由 ops 通过清单补入，保留来源。

至少先准备：

1. 当前 CB/SC 精确目标、T038 `DECISION.json`、`UNIQUENESS_HANDOFF.md`、packet002 陈述/证明/半径修正及两份重审报告。
2. C044 的 `S.md`、`N.md` 和完整 C033 前件；C096 陈述/证明及 C097 的贡献纠正。
3. T030 的陈述/证明；严格嵌套路线所需 C088 完整迹缺陷证明；横截路线所需 hidden-defect、完整 hidden 能量测试和实际 kink 说明。

其余按承重需要加载。旧材料只是来源，未自动成为本项目 fact。不要把全档案重验作为开始数学工作的前置条件。

仓库顶层 `collaboration/CHATBOX_HANDOFF.md` 和 `control/workflow.json` 保留较早阶段的状态，不能据此恢复旧任务。它们仍保留原来的仓库角色；本轮不改写这些受保护文件。将本轮任务的实际输入、状态和解释写入独立的 `INPUT_SNAPSHOT.md` 与 `STATE_DELTA.json`，不作 canonical 晋升。

### 1.3 持久指导

启动前准备：

- `PROBLEM.md`：新项目在启动前保存下节完整目标及“只证明”方向；复用项目则只读核对已有目标，新增执行指导写 expert_guidance，不覆盖既有固定 PROBLEM。不允许 main 缩小几何类。
- `expert_guidance/INSTRUCTIONS.md`：按日期保存操作者实际指令原文，明确区分本文件的执行细则；不要把细则伪称用户逐字说过。
- `expert_guidance/GUIDANCE.md`：当前方向、关闭路线、保护范围、资源上限及判据。
- `ROUTES.md`：初始两条互补证明路线、已有依据、下一精确命题、首个障碍及 `human-closed` 路线。

启动服务和 main 使用本地真实命令。参考版本的顺序为：

```bash
pharos verify up <project>
pharos main start <project> --tag <tag>
```

这是本轮项目所需服务的正常启用；不是重启其他项目、全局服务或修理旧 RH 环境的授权。之后由项目 main 派发数学任务，ops 不越过 main 直接调度一组无统一目标的作者。

## 2. 不可变的数学目标

固定任意给定的 $k>0$ 和 $d\in\mathbb S^2$，二者在选取两障碍之前确定。唯一入射为
$$
p(x)=e^{ikd\cdot x},
$$
系数严格为 $1$。

每个障碍 $D\subset\mathbb R^3$ 是非空有界开集，具有光滑一侧嵌入的完整 $C^\infty$ 边界 $\Gamma_D$，自身完整外域
$$
G_D=\mathbb R^3\setminus\overline D
$$
连通。CB 另要求材料路径连通、整个边界连通，允许柄及一般满足上述条件的嵌入；不能额外假定它是球、handlebody、凸体、星形体、解析壁或无共振体。

令 $U_D=p+s_D$，满足
$$
(\Delta+k^2)U_D=0\quad\text{于完整 }G_D,\qquad
U_D|_{\Gamma_D}=0,
$$
且 $s_D$ 为出射散射场。统一采用 FF4：
$$
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}).
$$

**主目标：对全部这样的 CB 对，**
$$
F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\quad
\forall\theta\in\mathbb S^2
\quad\Longrightarrow\quad D_1=D_2.
$$

SC 保留为推论目标：材料路径连通且 $\pi_1(D)=0$，自身外域仍连通。在本光滑嵌入类中，用 C096 的实际拓扑证明落实 SC $\subset$ CB；不能用 $H_1=0$ 代替单连通。一般 CB 定理覆盖 SC，但 SC 特例不覆盖一般 CB。

不得新增入射方向、频率、近场或 Cauchy 测量。证明中可对已知场施加微分算子或使用数学测试函数；它们不构成额外物理入射数据。不得从一个入射列取得未给出的入射角导数或完整 Green 核。

## 3. 已有结果的准确位置

### 3.1 T038：关闭固定族，未解决一般 CB

修订 packet002 在**原来绑定的半径与原四维族**中证明：
$$
Z_1\ne\varnothing,\qquad
\operatorname{Re}H_2(z)\le -50/a^3<0
\quad\forall z\in Z_1,\qquad Z_2=\varnothing.
$$

这保留原物理响应、全尾和几何保护，但没有“所有 CB 对都落入此族”的归约。它既不否定旧一阶存在性，也不提供任意几何的普适符号。两份非作者重审是已归档的非形式化审查；该轮 fresh 未提交、Lean 未做。不得据此填入新的 fact ID 或宣称一般 CB 已被证明。

### 3.2 本轮直接复用的旧二择

从 C044 的 $S(A),(D)$、$N$ 的第 2、3、6 节 及 C033 抽取准确前件，核对后复用：

假设原来两个不同的实际 CB 障碍有相同完整远场，则它们的材料相交，并且以下两种情况穷尽全部可能：

**N：严格嵌套。** 交换标号后，
$$
\overline{D_-}\Subset D_+.
$$

**X：暴露横截。** 两张原边界在共同无界流体 $E$ 的边界上有暴露横截相交；该集合为有限条光滑闭圈，每圈两外法向夹角为一个固定的有理 $\pi$ 倍数。

这里严格嵌套结论针对**原对本身**。不需要先取交、并或重组，也不残留共同外部材料背景。上述分类是旧结果的适用推论，不作为本轮新突破。无暴露横截时，完整材料分支耗尽与原材料各自连通才导出严格嵌套；不能遗漏这一步。

两分支都还需要关闭。只证明 N，不能报告一般 CB 完成；只研究球壳、轴对称横截圈或有限阶 jet，也不能关闭对应一般分支。

### 3.3 紧支撑差场与隐藏流体

令 $\nu_j$ 指向自身材料外部，$q_j=\partial_{\nu_j}U_j$ 为**完整实际源**，并作数学零延拓
$$
W_j=\mathbf1_{G_j}U_j,\quad V=W_1-W_2,\quad L=\Delta+k^2.
$$
则
$$
LV=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}.
$$
Rellich 先只给共同外域的无界分支 $E$ 上 $U_1=U_2$，不直接给隐藏有界流体上相等。

T030 已证明：对假想不同 CB 同数据对，$S=\operatorname{supp}V$ 非空、紧、连通，且 $\Gamma_1\cup\Gamma_2\subset S$。共同同材料侧 open patch 上，相对实际源不可能在任何 open 子片恒零。若实光滑紧支 cutoff 满足 $L(\chi V)=\chi LV$，则 $\chi$ 在 $S$ 上为常数。

这些结论不推出 $\operatorname{supp}LV=\Gamma_1\cup\Gamma_2$、$\operatorname{int}S$ 连通、正厚度连接区、隐藏场相等或一般唯一性。相反材料侧共同 patch 的源消去需要另行处理。$V$ 一般只有相应的分片正则性和 $H^1_{\mathrm{loc}}$，不能擅自提升为全局 $H^2$。

## 4. 主攻 N：完整壳层共振与实际平面波不相容

令
$$
\Omega=D_+\setminus\overline{D_-},\qquad
\mathcal E_\Omega=\{v\in H^1_0(\Omega;\mathbb C):(\Delta+k^2)v=0\}.
$$
取完整复本征空间，或完整实空间再复化，保留全部重数。精确 CB 与严格嵌套条件下，壳连通可由自身外域中的首次出界路径与完整连通外壁的内侧 collar 推出；不能靠暗中删除分量得到此结论。

以 $\nu_+$ 指向 $D_+$ 外部，$\Lambda_+^{out}$ 为完整外域的出射 Dirichlet-to-Neumann 算子。实际外障碍法向数据为
$$
q_+[p]=\partial_{\nu_+}p-
\Lambda_+^{out}(p|_{\Gamma_+}).
$$
定义 $\mathcal N_+v=\partial_{\nu_+}v|_{\Gamma_+}$，在内侧取迹，但法向仍为同一个 $\nu_+$。

优先精确核对并复用旧的 Cauchy 拼接归约：
$$
F_{D_-}=F_{D_+}
\quad\Longleftrightarrow\quad
q_+[p]\in\mathcal N_+(\mathcal E_\Omega).
\tag{N0}
$$
右向左必须用匹配 Dirichlet 与 Neumann 的局部弱拼接，保留全部原内壁，说明所得场是 $D_-$ 的实际单位平面波解。两法向迹可在 $H^{-1/2}(\Gamma_+)$ 中比较；同一 $\nu_+$ 的 Neumann 相等，对应两侧 Green 项抵消。N0 是等价重述，**不是新进展**。

若使用通量或强度信息，仍须保留完整复线性源条件。以 $(\Delta+k^2)\Phi_k=-\delta$、$\Phi_k=e^{ik|x|}/(4\pi|x|)$ 定义完整外壁出射单层势 $\mathcal S_+$，则实际匹配要求
$$
\mathcal S_+\mathcal N_+v=p\quad\text{在整个 }D_+\text{ 内}.
$$
它保留相位和系数一。在共振处，不能仅以边界 first-kind 方程替代这个整个内部的条件。

真正任务是找到并证明一个新的非归属性机制：
$$
q_+[p]\notin\mathcal N_+(\mathcal E_\Omega)
$$
对任意原合法严格嵌套 CB 对成立。优先寻找由实际 $p$、完整外域响应与整组共振空间产生的可验证分离泛函或不变量。

一个可选的具体攻点是 `RESEARCH_REVIEW.md` 第 5 节的“全阶 Green 通量与前向原子”。它给出可逐步核对的候选公式和明确的未证桥。先验证每个公式、归一化、迹正则性和信息损失；不要把“全阶矩存在”升级成“它自动是有限测度”，不要把候选的原子排除结论当公理。若该攻点不能承重，给出第一条失败推理，然后转用另一种真正不同的正向分离机制。

不得以下列事项充当完成：

- 假定简单谱、非共振，或只测试一个选定本征函数。
- 设 $h=(I-P)q_+$ 然后未经证明声称 $h\ne0$。
- 将实际 $q_+[p]$ 换成更易计算的任意密度。
- 仅重写 Green/annihilator 恒等式，或证明其符号在少数几何/有限阶中成立。
- 从有限 $N$ 的符号或矩阵数值外推全部阶数与全部几何。

## 5. 并行 X：横截闭圈与完整隐藏 Cauchy 系统

从原 CB 对及 C033 的暴露横截闭圈出发。目标是找到固定单位平面波和完整实际源所要求的**额外全局相容性**，并证明它不可能成立。

允许研究沿闭圈的完整局部解延拓、真实 Cauchy 数据传输及其闭合条件，也允许改用另一种覆盖一般 X 的正向方法。但不得预设局部 nodal sheet 可任意反射为全局解，或把所有高阶信息压成一个未经推导的有限维 monodromy 矩阵。有限阶 leading jet 与有理角条件已经属于旧输入。

逐项覆盖：

1. $\operatorname{Re}U$、$\operatorname{Im}U$ 的耦合，不丢失由同一复单位平面波产生的相位关系。
2. 任意光滑闭圈、可能多个圈、原壁与源的完整配对；不只圆或旋转对称模式。
3. 所有隐藏共同流体及其完整 Dirichlet 内核、边缘迹兼容和原材料侧信息。
4. 共同壁的同侧/反侧情况，埋入对方材料的壁带，以及局部可达性不能沿整张连通边界直接传播的问题。

两件原材料甚至都可为三球而共同流体仍含隐藏分支。整个材料在 $k^2$ 不共振，也不排除隐藏流体的共振缺陷。C088 与 T030 的具体反检验材料必须先读。不得删除这些分支来闭合论证。

若只得到带明确额外假设的 X 子类定理，可作为局部成果，但在覆盖表中仍把一般 X 标为 OPEN。主路线受阻后，允许调配研究份额到 X，不允许转回目标反例构造。

## 6. 派发给 Pharos worker 的任务模板

首次分配允许尚无历史 worker_report；重分配前，main 必须先读取该 worker 最新已完成 `worker_report`，再写 TASK。每个 TASK 必须含以下五部分；本节是可直接展开的内容，不是占位符研究计划。`fact_id` 只能在真实验收后填入，未知时明确写“源材料，尚未验收”。

### Worker A：严格嵌套的 source-specific 障碍

**Where the project stands**

一般 CB/SC 仍未解决；N/X 二择来自旧 C044。你的路线是 N。N0、T030 及全迹系统只提供结构，尚无新的矛盾。固定目标、保护范围及 UNIQUENESS_ONLY 与本文件相同。

**Your question**

针对任意严格嵌套原 CB 对，保留全 $\mathcal E_\Omega$，证明一个可用于 $q_+[p]\notin\mathcal N_+\mathcal E_\Omega$ 的新命题。先精确核对 N0；选取全阶通量/前向原子或另一种非恒等机制。交付完整推导及它真正用到 CB 和单位原入射的具体行。若不能证明，交付最强已证命题与第一条未证箭头；不能只输出规划。

**Materials**

项目内 SOURCE_MAP 对应的 C044/C033、C088 完整嵌套迹系统、C096、T030、C120 声明及本包研究评估。实际承重的 C120 特例需再补入其完整证明；声明本身不能当证明。T038 只用于避免重开固定族。

**What already failed here**

一般 annihilator 代入实际源会重述同数据；简单谱、任意密度、低阶球壳符号、全材料非共振排除所有缺陷均不能承担一般结论。

**Why this task**

严格嵌套是已知穷尽二择的一整支，且可直接保留完整原物理 Cauchy 数据；本任务要补的是新约束，而非再次归约。

### Worker B：一般暴露横截分支

**Where the project stands**

一般 X 未解决；C033 已给有限闭圈及逐圈恒定有理角，T030 给完整支撑非静默与连通。它们尚不等于全局排除。固定目标和 UNIQUENESS_ONLY 同上。

**Your question**

为一般原 CB 对的 X 分支证明一条新的必要相容性限制，再推进其与实际单位平面波/完整源的不相容。保留所有隐藏流体及相反材料侧共同 patch。若研究完整 Cauchy 传输，先定义空间、算子、闭合条件与实际可用数据，再证明；不假设未经证明的有限维化。

**Materials**

C044/C033、T030 完整证明、C088 hidden-defect、T030 的 hidden 能量和 kink 文件，以及相关旧有限 jet 结果。实际调用旧有限 jet 定理时，由 ops 补入其原陈述与完整证明。

**What already failed here**

边界连通不保证可达壁片连通；Rellich 不越过隐藏分支；完整 hidden Green 关系没有自动正性；零延拓一般不是全局 $H^2$；有限有理角分类不能排除闭圈。

**Why this task**

关闭 X 是从严格嵌套结论走到一般 CB 的必要补项；采用与壳层谱分离不同的机制，避免两个作者重复同一归约。

### Critical helper / 非作者审查任务

**Where the project stands**

两个作者在 N/X 分支推进；尚无一般 CB 结论。你不代写作者证明，不能把自己的建议作为 fact 前件。

**Your question**

对已经形成的最强候选逐条独立重建，定位首个未支持的蕴含。优先审查：是否只处理一般类的真子集、是否用到了隐藏分支上的未给数据、是否丢内核/相位、是否把有限阶当全阶、是否误把等价关系算进展。对全阶原子方案，特别检查测度表示、外壁是否完整、从矩到原 Cauchy 相容的单向信息损失。

**Materials**

精确冻结的候选版本与完整前件、原始目标和必要旧失败材料。独立审查者不先看作者的有利评语及另一审查者 verdict。

**What already failed here**

共识、fact 数、图表或作者 verifier 的接受不能代替重建。指出路线失败与指出目标命题为假必须分开。

**Why this task**

在数学承重形成时及时发现量词、源和正则性缺口；不进行无目的重复审查。

## 7. 工作节拍、资源与进展判据

沿用当前会话仍有效的更紧预算。若没有其他有效预算，本文件默认**一个至多 12 小时的有限阶段**：T0 为实际开始时刻；T0+9h 停止新增作者探索；最迟 T0+12h 完成审查、归档、回读和停止。保留最后 3h 的窗口用于这些收尾工作。没有最低耗时或最低支出要求；若提前完成或已无有价值的下一条证明箭头，可提前结束。不得重用旧归档的日期作为 T0。若更紧预算生效，按其总截止提前安排作者结束并预留收尾窗口，不能继续照搬 T0+9h；在 ENVIRONMENT.md 写出本轮实际采用的三个时刻。恢复会话不重置计时。

将 T0、作者截止和硬截止换算成绝对 UTC 写入本轮记录。Pharos 默认 worker 轮可能长达 4h，且可无限续轮；这些设置不是本轮预算。从 T0+8h 起不再开启可能越过作者截止的新长轮。到 T0+9h，禁止作者自主续开及 main 补满作者任务，安排本轮作者完成保存并停止；不能依赖无期限 graceful stop 挤掉收尾窗口。未完成推导按实际断点存档，不能伪称正常完成。以本轮预先给出的停止条件，按归属明确的 ops 流程处理仍在运行的本轮任务，确保总阶段最迟 T0+12h 结束。

遵循 Pharos 约 30 分钟控制节拍与 4 小时宏观审查；用真实 clock，不用 Goal 充当定时器。每次宏观审查要回答：本阶段到底新增了哪条证明桥，它覆盖哪些原对象，第一条未证箭头是否变小。

至多两位作者并行，持续推进互补 N/X 路线。helper、verifier 与审查者占用既有并发限额，不另加无限队列。若无更紧明确限制，以 main + 两位作者 + 一次 verifier 调用的至多四个同时模型任务为默认峰值；helper/额外审查等待空位。新项目默认 roster 不是已授权预算。模型沿用实际既有设置；不凭名称声称知道真实后台身份。

Pharos 没有本包的原生“总并发四”统一门控，故 main 必须实际串行安排提交：同一时刻至多一个在途 fact_submit；提交者等待 verifier 时仍计作活跃作者。只有 main 明确分配当前提交时段的 worker 才调用 fact_submit；这是本轮调度约定，不是虚构的 Pharos permit API。其他 worker 先保存候选、排队，不同时触发第二个 verifier。将此约定也写入两份 worker TASK。启动 helper 或 reviewer 前核验空槽；无空槽则等待或让某作者先正常结束。不要仅写资源上限却同时启动超额模型任务。

每条路线的 `ROUTES.md` 条目包含：机制、旧证据、最小下一命题、实际新内容、首个障碍、作者、状态、继续/暂停理由。完成 TASK 后仍守 UNIQUENESS_ONLY；main 不因 worker 空闲自动补开构造。

参考版的真实派发命令：

```bash
pharos assign <project>/<worker> --file <task-file>
pharos start <project>/<worker>
pharos sub <project> "具体问题；所需材料和输出路径"
pharos sub <project>/subN "跟进问题；明确给出前次报告路径"
```

`assign` 覆盖 TASK，且不立即中断正在执行的轮次。`subN` 的目录复用不保证旧对话上下文自动恢复。始终给明确项目名、材料和上次报告路径。参考版 sub 为同步调用；helper 应通过当地支持的非阻塞或受控后台方式运行，保存 actor home、日志与进程归属，避免 main 被长调用卡住而错过控制节拍。不得产生无记录的脱管任务。

## 8. 数学验收、事实图与独立审查

### 8.1 不可把包装当进展

以下仅按准确范围登记：等价重述、已知定理的特化、特殊几何定理、失败路线、条件命题和新障碍。旧二择、支撑连通、全迹恒等式、有限阶重算不重新记为新突破。

一条真正新命题必须逐项写出：陈述；全部假设；依赖；完整证明；覆盖的新原对象；源特异性与 CB 的使用位置；限制；首个未证或错误箭头。

### 8.2 Pharos 接受不等于形式化证明

只对本轮实际依赖的旧引理和新命题提交完整 proof。历史材料、helper 报告、global memory、审查评语及 checkpoint 均不自动成为 facts。内部非平凡依赖须同时出现在正文和 `predecessors`。

验收事实必须同时满足：

1. `fact_submit` 实际返回 `accepted=true`。
2. 返回非空真实 `fact_id`，且没有 `write_error`。
3. 用 `fact_get(fact_id, with_proof=true)` 回读准确陈述、完整证明与前件；另行保存本次 `fact_submit` 响应中的 `verify_log` 及对应 verification trace，核对其确实绑定此内容。
4. 递归检查所有承重 predecessor 实体存在且适用，直到明示的标准外部定理/基础事实；外部来源也需准确陈述、原文位置和假设核对。

不要伪造 fact ID。写入成功也不自动保证每个前件实体存在；内容 ID 也不是形式化证书。Pharos verifier 是独立文本审查，不会自动执行数值程序或 Lean。

### 8.3 最终候选

有实际承重的完整候选才冻结版本，交由两位新会话、非作者审查者分别重建完整链。两者先独立，再比对发现；这是本项目附加审查纪律，不是 Pharos 原生 quorum。若修订承重内容，旧审查不得继续绑定新版本；按实际改动重审相关链。

只有 N/X 覆盖完备、主目标本身的真实 fact 与依赖图闭合、两份审查完成，才能报告“本阶段完整 CB 候选证明通过 Pharos 文本验收和本轮非作者审查”。仓库章程所需专家终审、canonical 晋升是另一个状态；未完成不得宣称已完成，也不得为此擅自联系他人。

Lean/其他形式化仅在有现成适用能力且数学签名先冻结时进行。未做即 `NOT_FORMALIZED`；不能借易形式化的弱命题替代主目标。若做，保存构建日志及公理审计，不允许 `sorry/admit` 或改变原语义的黑箱前件。

## 9. 本阶段产物与停止条件

运行状态、事实、报告和 checkpoint 按本 Pharos 项目规定的目录写入；最终 Git 归档副本只放在新建的 `research/PHAROS_CB_UNIQUENESS_01/<UTC-stage-id>/`，由本轮独立分支归档。不得覆盖 C133/T038 原证明或任何旧报告。

最小完整交付：

- `RESULT.md`：唯一 terminal verdict、主目标状态、实际新命题、N/X 覆盖表、第一条未证箭头、验收与未做的检查。
- `STATEMENT.md`、`PROOF.md`：若有新命题，分别写精确陈述和完整证明；没有时明确记录本轮没有完成新定理，不制造空白“证明”。
- `STATE_DELTA.json`：只声明本阶段实际变化；一般 CB/SC 未闭合时仍是 UNRESOLVED。分别记录数学范围、Pharos 接受、独立审查、形式化、专家审查、归档和运行状态。
- `DEPENDENCY_GRAPH.mmd`：真实前件及 OPEN 箭头；fact_id 未产生前不得杜撰。
- `INPUT_SNAPSHOT.md`、`ENVIRONMENT.md`、`ROUTES.md`、worker reports、必要拒绝记录、冻结审查件和完整 checkpoint。
- `CHECKSUMS.sha256`：可复核字节；若有计算性主张，加源代码、执行环境和原始输出。

仓库允许的 terminal verdict 只能取一个：
`PROVED / REFUTED / CERTIFIED_NUMERIC / CHECKPOINT / INPUT_INVALID / AUDIT_FAILED`。

本轮只取得局部命题而主目标未闭合时，阶段 verdict 为 `CHECKPOINT`；局部命题可在各自条目中标 `PROVED`。完整 CB 候选即使已通过 Pharos 和本轮两份非作者审查，只要章程要求的专家终审尚未完成，仓库终端解决状态仍用 `CHECKPOINT`，另明确登记 candidate_passed、数学覆盖范围和 expert_review=PENDING；不得为满足该状态主动联系专家或延长本轮。若数学链本身已闭合而只是审查待办，first_open_mathematical_arrow 应为 null，另列 review_pending，不能伪造数学缺口。某候选引理被否定不等于一般 CB 为 `REFUTED`。不能以“时间到了”“多数审查通过”或“没有找到反例”晋升主目标。

归档后必须远端逐文件回读，并核对最终 commit 和哈希。上传走新本轮分支；不 merge、不发评论、不自动公开或触发下一批。写入失败就如实报告未完成归档，不能把本地文件冒充远端结果。

### 真正停止

阶段终点构成对本轮 Goal 的预先暂停指令，但不表示一般猜想已解决，不把数学 Goal 标 complete。提前收集结果与 checkpoint，再由 ops 按实际安装的项目范围停止流程收尾。总截止是结束本轮模型调用与活动的硬边界；若审查或远端回读届时未完成，保存已有结果并如实列待办，不能无限等待、重置计时或降低证明判据。逻辑 Goal 与真实进程状态分别回读；无法读取的状态记 UNKNOWN。`pharos stop <project>` 默认只让 workers 在当前轮结束后停止；它不停止 main，main 仍可能再次启动 workers。暂停 Goal 也不等于外部模型任务已停止。

核对本轮 main、workers、helpers、paper loops、模型/计算进程及项目服务的实际归属，处理本轮 main 的自动恢复条件，停止本轮 actors，回读确认没有残留或重启。参考实现的 keep-mains 可向现存 stalled main 发 `/goal resume`，不能只留下一个“paused”字段。

仅操作本轮项目。不得以批量杀进程、重启全局服务、停止其他用户任务的方式收尾。使用当地 ops 的真实流程，不编造 `pharos main stop`。未完成某部分停止时，写清实际剩余进程与原因，不声称“全部暂停”。

结束后交付仓库中的固定 commit 链接，说明：证明了什么、仍缺什么、实际验收到哪一层、文件是否回读、哪些本轮进程已停止。**不要自动续开第二个 epoch。**
