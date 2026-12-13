# 三维单远场 CB 唯一性问题 · 给接手 AI 的研究地图

**2026-12-13（香港时间）｜PAUSED · OPEN · NOT_LEAN_FORMALIZED**

这个仓库研究一个固定平面波能否区别任意两个合法三维声软障碍。当前成果已经把许多大类、几乎所有参数和多种假想反例机制分开处理。**任意给定的那一个实验仍可能落在例外集内。** 归档中没有一般唯一性的完整证明，也没有满足题设的精确反例通过独立全链核验。操作者已暂停研究。阅读、定位、复查历史状态不代表恢复目标。

这份导读站在 2026-11-29 设定长期目标之后回看全库，重点是截至 12 月 13 日暂停时的增量。与本文配套的 [map-index.tsv](map-index.tsv) 有 **12,201 行数据**，覆盖冻结时的 193 个分支头、历史来源、全套本轮目录和主要研究记忆。可先读本文，再按键取原件。历史工作保留各自的命题范围、版本与审核身份。

[快速接手](#quick) · [问题与符号](#problem) · [历史图谱](#history) · [推理主干](#spine) · [本轮成果](#new) · [最后前沿](#frontier) · [失败与修订](#fail) · [蓝图全表](#blueprint) · [容易漏检的稿件](#extra) · [索引与命令](#search) · [接续清单](#resume)

<a id="quick"></a>
## 1　先找对快照和证据

仓库为 [ddd99-debug/single-far-field-root](https://github.com/ddd99-debug/single-far-field-root)。本页在 `author/cb3d-rethlas-20261213` 的仓库根目录。以下相对路径从这个分支的根目录算起，研究包在 `research/cb3d-20261213/`。数学内容冻结于 [c178985242cc](https://github.com/ddd99-debug/single-far-field-root/tree/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213)，其父提交为 [当时的 main][H32]。本文与索引是其后的导读增补。索引中的 HEAD 是冻结时点，故本分支该行指向上述原始提交。

### 只有几分钟时

1. 读 [原题][S33] 和 [R2334][R2334]。确认实验、障碍和终点。机器记录使用 UTC，香港时间 11 月 29 日的首批请求始于 UTC 11 月 28 日。
2. 读第 4 节，把“给定一对”“给定参考体”“给定数据”“允许改变参数”分开。研究严格嵌套先打开 [R4][R4]，研究交叉先打开 [R17][R17]，准备构造反例先打开 [R5][R5]、[R6][R6]、[R13][R13]。
3. 读第 5–7 节，先核对与你的设想量词相同的最强结果，再看失败稿。只读最新的轴向工作会遗漏通用的有限性、泛型、尺度、参数例外集和共振约束。
4. 读 [R2329][R2329] 的比较，再用 [R2330][R2330]、[R2331][R2331]、[R2332][R2332]、[R2333][R2333] 和暂停记录校正当时的待审字样。没有新的研究授权时到此为止。

### 要复用证明时

| 问题 | 第一入口 | 追到哪一步 |
|---|---|---|
| 这个结论的精确量词是什么 | [文稿表][S45]、[蓝图目录][S46] | 读正文的 Statement、依赖、附录和证明，查原文里 any、fixed、among、if、assuming |
| 这个版本实际交给谁审过 | [原生审核表][S47]、[重试对应][S48] | 按证明散列取同一目录的 `request.json`、绑定文件和完整裁决，再核陈述散列 |
| 哪些旧工作已经做了 | [阅读记录][S49]、[12 月 4 日回顾][S50] | 前者分别记录本轮直接阅读、历史复核、机器比对。继续取历史提交中的原始证明和反检验 |
| 哪些方向走过且为什么停 | [失败记录][S51]、[模型反例][S52]、[裁决为 wrong 的稿件][S53] | 分辨命题为假、证明有缺口、某方法不足、条件未验证、数值上逼近这五种状态 |
| 现在可以引用什么 | [归档说明][S54]、[当前状态][S55]、[本轮结果说明][S56] | 核对日期。旧稿里的 ACTIVE、pending、CHECKPOINT、NO_NEW_INPUT 均有其当时语境 |

**编号约定**　C023 等是历史 continuation，W 是后期任务线，Pharos 用十六进制事实号。本文记 P6 为蓝图第 6 项，R6 为原生资料编号 6，D 为本导读给顶层文稿分配的检索号，V 采用实际审核目录名。它们互不等价。链接后的 `correct` 或 `wrong` 直接通往相同证明字节的回执。没有附标签的 R 可能是历史原文、分析笔记、提交记录或回执本身。P 链接指向冻结蓝图的行号，文件很大，网页不显示正文时用第 10 节的本地取段命令。

<a id="problem"></a>
## 2　数学合同与读文献时的换算

- 先任取并固定 $k>0$、$d\in S^2$。唯一入射为 $p(x)=e^{ikd\cdot x}$，系数严格为一。每个 $D$ 是非空、有界、路径连通开材料。**整个**边界是一侧嵌入的紧致连通 $C^\infty$ 曲面，$G_D=\mathbb R^3\setminus\overline D$ 连通。可有任意合法亏格、结和嵌入。
- $U_D=p+s_D$ 在整个 $G_D$ 满足 $(\Delta+k^2)U_D=0$，完整壁上 $U_D=0$，对 $s_D$ 施加出射 Sommerfeld 条件。仓库常用 FF4 约定

$$
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}).
$$

- 比较的是所有 $\theta\in S^2$ 的同一个**复函数**。远场算子的一列、整台算子、模方、有限传感器、若干入射的组合都要区分。用互易、时间反演或解析延拓导出的辅助对象须从现有信息推得。
- $E$ 表示 $G_A\cap G_B$ 的无界连通分支。Rellich 和唯一延拓给出 $U_A=U_B$ 于 $E$。共同流体的有界分支上，两边仍各有物理解，不能直接令它们相等。只把 $U_D$ 在材料内延零时会产生壁上分布源。做 Green 公式前写明法向取材料指向流体还是所在积分域的外法向。
- 归一化见 [P7][P7]。若 $Oe_3=d$，取 $D=k^{-1}O\widehat D$，则 $F_D(\theta;d,k)=k^{-1}F_{\widehat D}(O^T\theta;e_3,1)$。平移 $a$ 还带来 $e^{ik(d-\theta)\cdot a}$。同模不自动同相。

**成功条件**　证明对每一合法 $A,B$，相同列必有 $A=B$，或给出不同的合法 $A,B$，连同完整物理场和精确相等的复列。完成还要求独立核对整条证明链。两种终点都不能略去拓扑、隐流体、出射性、给定入射和全部量词。

<a id="history"></a>
## 3　设定本轮目标以前的仓库

### 3.1　从分支到原稿

本轮之前的 [源清单][S58] 统计 192 个分支头、1,019 个提交、45,886 个已索引的不同文本对象，另列 12 个大文本。[证明段统计][S59] 中 77,516 个证明段含重复、转载和修订。它们描述检索范围，不能据此声称逐行审完。加上本轮原始归档后，快照有 82 个 `author/`、79 个 `root/`、19 个 `infra/`、12 个 `archive/` 和 `main`。先在索引的 HEAD 组查名字与提交，再按内容定位。一个分支常携带许多前代的副本。

| 阶段 | 直接入口 | 应当保留的区别 |
|---|---|---|
| 早期 Sprint、A01、B01 | [早期与 B01][H60]、[B01 存档][H61] | 模型、独立反检验、形式化局部核、完整声软问题分层使用 |
| C001–C064 | [阶段表][H62]、[命题][H63]、[完整证明分组][H64] | C001 的目录后来滚动更新。C064 在固定表里缺原目录，完整历史路径复查也没有定位到 continuation_064。C063 的第二进程不能补作 C064。索引 C-src 给出表内证据落点 |
| C065–C121 | [逐项结论及未闭合推论][H65] | 先读范围及修订栏，尤其留心早期带前提的物理实现和后来真正建立的结论 |
| C122–C133 | [A01 原件][H66]、[续接目录所在提交][H67] | 在 A01 组按 `continuation_` 查 79 个证据位置，配合 12 个 archive 分支和后续修订。编号空档不据相邻序号补写 |
| C135–C158 | [C135][H68]、[C139][H69]、[C142][H70]、[C158][H71] | 逐目录看 activations 下的归档。C142 有待审和后续两个头。球、旋转椭球、三轴椭球和指定四次曲面的入射及证书条件不同 |
| Pharos 与后续 Rethlas | [3D 及 2D 原始载体][H72]、[Pharos 暂停复查][H73]、[后续研究][H74] | 选 3D 支路。CB2D、周期介质、多波实验和别的边界条件只能按原范围比较 |
| W 系列与十月末整理 | [W1][H75]、[W2][H76]、[W3][H77]、[W4][H78]、[W6][H79]、[W8][H80]、[W9][H81]、[外部定理迁移][H82]、[R1][R1] | 分别追踪恢复、有限实现、端点块、冻结源缩减、受迫领层和实补偿。W9 的六个实控制没有给出完整反馈代价下的有限步改善，见 [R11][R11] |

### 3.2　历史成果怎样接到本轮

1. **从条件有限到全纤维有限。** 早期有限多极、缺陷和条件有限结果有不同前提。固定一个可实现的完整列时用 C023 的 [R25][R25]、[R26][R26]。无界分支决定的二元编码、粗糙胞腔的下界和规则开集恢复都要保留。某参考体的上方只有有限候选，单凭这一点还缺覆盖全纤维的论证。
2. **暴露壁和几何分型。** 早期 C030 在后期携带稿常称 C033_COMPLETE，勿与 continuation_033 的轴对称局部延拓混淆。连读 [R17][R17]、[R18][R18]、[R19][R19] 和 [Pharos e069ec44][PHe069ec44db95bf21]。暴露共壁开片足以触发刚性，相切、平坦分离、横截交圈和有理角各有局部证明。只有把结论沿完整壁传播，才能转到严格嵌套或暴露横截两类。
3. **非零域、卫星和形变。** C054(B) 与 [78878123][PH788781237016f43a] 约束在参考体外增加小部件的竞争者，C055 涉及解析壁与响应的额外条件，C067 是真实 DtN 二阶形变。[ccec61f8][PHccec61f8b1a236b2] 的开稠密秩二与 [9c6765db][PH9c6765dbbdd8695f] 的原壁横截性作用不同。任意指定的另一壁未必经过流体中的开稠密集。新稿 R31 在一阶退化处另外处理二阶型。
4. **双相、填充、全壳迹。** C081 的 [R2][R2] 处理粗糙非零域，C084 的 [R3][R3] 处理填充分块，C088 的 [R4][R4] 给出严格嵌套的精确测试。有些基础稿允许更多连通分量，回到目标时逐项收回。C096 的 [R7][R7]、[R8][R8] 和 C108 的限定连接问题是反例设计的必读材料。
5. **最容易误报的反例。** C093–C095 实际研究分离环面、局部解析修正和同时全壁反馈。一起读 [R5][R5] 的证明、[R6][R6] 的冻结审查和 [R13][R13] 的 J1 乘积微分勘误。原构造使用分离部件。连成一个材料会改变所有壁上的场，公共正厚连接还可能制造暴露共壁。精确的放宽类别构造不能直接带入 CB。
6. **角谱与实际入射。** [R14][R14] 的 C135、[R16][R16] 的时间反演、[2abf7079][PH2abf707933a28273] 的正交补和 [bac853be][PHbac853bef83a2581] 的抽象酉路径先限定空间。本轮 [R15][R15] [correct][V15] 检验带光滑修正的原子入射。$\delta_d+h$ 的匹配、两个相反方向原子和 $L^2$ 密度核都不能自行消去 $h$。
7. **显式几何与近似。** C139 处理球对任意合法竞争者。C140–142 进入椭球与叶面证书，C143–158 有指定曲面、频带和轴向等限定。[b94bf5a4][PHb94bf5a4f5a56f58] 用于旋转问题。[BE009][PHbe009316fe50f7a8] 和 [R30][R30] 构造真实环形住房中的有限设计逼近，后接 R35 的能量代价。
8. **外部论证。** [R9][R9]、[R10][R10]、[R23][R23]、[两篇外部原件的出处][S109] 和阅读记录区分固定方向、变频与改变实验。原档对 Ramm 论证、局部恒等式及移植方案的检查须回到具体被检步骤。本文不提供新的文献裁定。

### 3.3　历史审核的三套口径

- **Rethlas**　[历史请求及返回][S110] 有 415 组不同陈述与证明、383 个不同返回正文，后者 352 correct、31 wrong。部分只能按同目录候选对照。[强绑定子集][S111] 有 104 次具备完整提示与散列绑定的运行，99 correct、5 wrong。两套统计不能相加。
- **Pharos**　[历史事实图][S112] 的 78 项事实与 101 条返回记录，按 [原始提示绑定][S113] 还原出 87 次不同运行，78 correct、9 wrong。[W4 的三份另列记录][S114] 单查。用 PH 的前驱事实号递归，再用 PH-run 找 [裁决][S115] 及 [整份事实][S116]。阅读末段说明无法替代核查被引用前驱。
- **Horizon / Lean**　[RHKernel][H117] 与 [公理检查][H118] 涉及指数多项式，[N18FlatGap][H119] 与 [公理检查][H120] 涉及平坦间隙和 Taylor 迹。核对导出的 Lean 命题和实际假设，整体 CB 未形式化。历史工作流作为来源保存，数学研究及证明审核的当前默认工具为原生 Rethlas。

### 3.4　另外几批容易被分支名遮住的工作

- R000 的 [Rellich 与延拓候选稿][H121]、[本征域链及反检验][H122] 可用来追踪早期符号。回到三维主线时用与本文物理合同相容的后续整稿。
- [MATH-001](https://github.com/ddd99-debug/single-far-field-root/blob/f1cff638b5f8b0a847f7bfd1e6d0d97c5aa7b4d4/research/MATH-001-UA-GLOBAL/RESULT.md) 留下全局口袋问题。[MATH-002](https://github.com/ddd99-debug/single-far-field-root/blob/3e05c322e461dbe87871c1a94f37a3ba430e2702/research/MATH-002-RADON-CROSSWALL/RESULT.md) 给出 Radon 跨壁方案的反模型，切片消去可能只重述流守恒。[MATH-003](https://github.com/ddd99-debug/single-far-field-root/blob/906872c30c8c4ab25caa52f94c4ba993ec9e27a4/research/MATH-003-PLANEWAVE-ANNIHILATOR/RESULT.md) 的平面波零化子仍遇到既有 Gram 矩阵。[MATH-004](https://github.com/ddd99-debug/single-far-field-root/blob/4bc7c0e47461d577816489d7b6bb8dc39d4b51f4/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/RESULT.md) 指出物理外迹替换漏掉外域 DtN 项。[MATH-005](https://github.com/ddd99-debug/single-far-field-root/blob/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/RESULT.md) 和阅读记录所引更正件给出保持双重本征值却有正的实际迹距离的族。这解释了为什么重数还要配合迹空间。
- [C134][H123] 的 `publication/archives` 同时有增量、停止和最后交接。看 `stop_001/files/math/roles` 下的填充定位、双源变换、相位秩、谱限制与反检验，最后按 `user_stop_final_001` 确定状态。十月末另见 [原目标路线重估][H124]、[探索材料][H125]、[专家简报归档][H126]。
- [二维 CB 分库 R001–R017](https://github.com/ddd99-debug/single-far-field-root/tree/a3331d9111f12cbdccee1ec8171929016b26866d/research/CB2D_UNIQUENESS/rounds) 可按源边界、作用量尾、混合源、双壁、层源、全局交、暴露迹、非线性、谱几何与秩二源追溯。先读同级上层 PROBLEM，再查各轮 `results/frozen`。同名 author 头可能只有任务输入。二维的零集维数、核和拓扑必须重新论证后方可用于三维。

<a id="spine"></a>
## 4　把证明拼起来之前，先找到所处的分支

### 4.1　四种固定对象

| 先固定什么 | 可以问什么 | 不能交换的量词 |
|---|---|---|
| 两个不同材料 $A,B$ | 匹配入射有多大、接收方向怎么选、频率零点有多密 | 换入射或频率后，原问题允许换竞争者 |
| 一个参考 $A$ 和一个实验 | 对任意 $B$ 能否判等 | 若只排除了伸出 $A$ 的 $B$，还要查严格内含 |
| 一个可实现的列 $F$ | 全部实现 $\mathscr D(F)$ 的数目、包围球、对称性、公共源 | 有限个仍可能有两个，候选的公共性质未必唯一指定材料 |
| 一条序列、曲线或一个紧族 | 极限约束、例外集的大小、一致常数 | 一般题没有先验紧性或可变实验，单点可能是例外 |

### 4.2　从相等到几何，再到完整边值问题

**第一步，找到真实差异区域。** 固定相等列。$E$ 上相等，暴露在 $E$ 的另一壁给出零迹。检查 [R27][R27] 及 C033/C044 的传播论证，先排除可判等的共壁或接触情形。余下的严格嵌套和暴露横截在下两段使用不同的边界条件。[R180][R180] [correct][V180] 讨论所有相关共同流体分支上场均兼容时的共同材料开集，使用前要另证那个条件。

**严格嵌套 N。** 取 $\overline A\subset B$，$W=B\setminus\overline A$。令 $E_k(W)$ 为整个 $W$ 上频率 $k^2$ 的 Dirichlet 本征空间，复线性化。$q_B$ 是从 $G_B$ 侧读到的实际总场 $\partial_{\nu_B}U_B$，$\nu_B$ 指出 $B$。C088 的测试可写作

$$
F_A=F_B\quad\Longleftrightarrow\quad
q_B\in\{\partial_{\nu_B}v|_{\partial B}:v\in E_k(W)\}.
$$

正向取 $U_A|_W$。反向在 $\partial B$ 上用同方向的值与导数接合 $v,U_B$，消掉界面分布项，再用 $G_A$ 中物理解的唯一性。这里的关键是**指定平面产生的完整函数 $q_B$**。本征值存在、重数够大、若干矩相符、可调入射下相等都还缺这一步。取相反法向时先统一符号。

**暴露横截 X。** 从 [R17][R17]、[R18][R18] 到 [R252][R252] [correct][V252]。分别标出真实壁、对方壁、面向 $E$ 的部分、隐藏共同流体和交圈。要核对分片的完整余法向、符号、可拼接性以及双方各自在自身完整外域的方程。交圈局部的有理夹角、消失阶和解析延拓只控制相邻胚。[R151][R151] [correct][V151] 给出扭转直角情形的相位约束，[R621][R621] [correct][V621] 的局部 Helmholtz 交圈反检验提醒同样的局部零几何可以存在。不能把 X 人为截成一个光滑嵌套壳。

**共同的谱代价。** 对实际总场的有界非零连通域 $V$，用截断及延零证 $U|_V\in H^1_0(V)$，不要求人工边界光滑。若两实相位线性相关，该关系沿整个自身外域延拓，与单位行波和出射修正的远处行为冲突。于是存在两个独立实本征方向。非零绕数、流量、第三本征值或更精细的体积约束，须看各稿对 $V$、比较腔及填充域的确切定义。不能把 $\{U\ne0\}$ 的一个分支与 $G_A\setminus\overline E$ 整体互换。

### 4.3　怎样从有限走到更强的约束

- [P1][P1] 固定不同体对，在共同大球上匹配 Cauchy 数据，得到有限维解对空间。[P81][P81] 的方向计数为 $2M-\lfloor s/6\rfloor\le N$，其中 $M$ 是相同列的实入射方向数，$s$ 是其中也有反向匹配的方向数，$N$ 是所取真实比较腔的 Dirichlet 重数。先核实这三个量属于同一固定体对。
- C023 → [P6][P6]。选全纤维中一个按包含极小的 $D_*$，记 $N_*$ 为其自身外域内有界非零分支数，得到 $1\le|\mathscr D(F)|\le 2^{N_*}$。极小不要求它包含于所有候选。若连续对称群作用保持该实验及数据，轨道连续且有限，于是每个候选各自固定。有限循环群仍可能置换候选。
- [P67][P67] 把不同的 $B\not\subset A$ 单射到不同的有界非零分支，并要求在 $B$ 上有朝 $E$ 的正则片。极小参考下改进为 $1+r$ 型计数。[R120][R120] [correct][V120] 的第三本征值体积常数、[R1306][R1306] [correct][V1306] 的统一住房进一步控制 $r$。如果 $A$ 不是极小的，严格内部竞争者要另查。
- [R206][R206] [correct][V206] 提供一条特别实用的组合。$\mathcal N(A,k,d)=\{x\in G_A:U_A(x)\ne0\}$ 连通时，不同竞争者只能有 $\overline B\subset A$。若 $A$ 的整壁上有一个非实解析胚，严格内含要求的解析性也被排除。若 $A$ 本身解析，最后这步不能照搬。

<a id="new"></a>
## 5　设置目标以来的新增结果

下文按能解决的子问题排列。每一个带裁决的入口都可以独立打开原稿和回执。某些原稿把前人成果列为前提，例如 C095 或 Pharos 的构造。单稿接受的范围只到它所声明的依赖边界。第 8 节按蓝图次序补足路线，第 9 节覆盖在 R 表里找不到同字节文本的已通过文稿。

### 5.1　形状、尺寸与局部变化

| 入口 | 可以复用的结论 | 对一般题还缺什么 |
|---|---|---|
| [R31][R31] [correct][V31]、[R33][R33] [correct][V33] | 可只动指定壁片。前者在固定实验的光滑形变中使流体里的复零横截，结合非解析壁片得到泛型唯一。后者在指定片附近构造唯一体，控制 Hausdorff 距离、容量和远场收敛 | 两种逼近拓扑不同。近邻数据唯一不推出极限数据唯一 |
| [R95][R95] [correct][V95]、[R224][R224] [correct][V224] | 每个光滑环境同痕类有同一个剩余子集，对所有正频率和所有方向同时唯一。R95 通过四点与伴随处理不可数参数，R224 另研究局部形变的去心直线 | 不能把固定参数的剩余集作不可数交。剩余集外可能仍有特定参考体 |
| [R206][R206] [correct][V206]、[R804][R804] [correct][V804]、[R845][R845] [correct][V845] | 非零集连通性在文中 Mosco 收敛下稳定。在紧正频带全部方向下连通的形状构成开稠密类。R804 处理与轴相交的旋转体解析近似，R845 在各光滑壁类中构造给定频带内可识别的解析参考 | 连通性对解析壁仍允许严格内含。存在稠密的解析例子不覆盖全部解析体 |
| [P106][P106]、[R57][R57] [correct][V57] | 参考体容于半径 $1/k$ 的闭球时可排除任意大小对手。另一判据按 $k\bar A$ 的格点局部 Newton 容量 $c_i$ 要求 $\sup_x\sum_i c_i/(1+\lvert x-i\rvert)$ 足够小，允许总容量和直径无界 | 不能用总容量或直径直接替代局部加权判据 |
| [R445][R445] [correct][V445]、[R820][R820] [correct][V820]、[R1306][R1306] [correct][V1306] | 在指定频率范围内，足够靠近参考体且未显著外伸的不同竞争者必须退入有正间距的内部。固定光滑 $A$ 有一个只依赖 $A$ 的球包住全部频率与方向的所有实现，每个实验的纤维大小为 $O_A((1+k)^3)$ | 统一有界没有提供竞争壁的统一曲率、拓扑或紧性 |

**复核建议**　R31 中首阶秩退化要读带极点的真实 Green 伴随和一阶核上的 Hessian。R95 的同时结论要看如何在四条不同平行线上选择观测。R206 的稳定性要检查共同包围球和闭材料的准处处零约束。只抄结论会漏掉从点态到同时量词的主要工作。

### 5.2　几何可识别类与可直接用数据检查的条件

1. **旋转体的非轴向入射。** [R191][R191] [correct][V191] 的参考体可以是任意光滑旋转体，只要 $d$ 不平行于旋转轴，竞争体完全不要求有对称性。证明利用方位变量 $\xi=e^{i\phi}$，入射的横向项含 $c\xi+\bar c/\xi$，$c\ne0$，再研究复化和紧曲线。$c=0$ 时关键步骤消失。[R193][R193] [correct][V193] 更给出判据。相对所测非平行轴过点 $o$ 中心化 $e^{ik\theta\cdot o}F$，若且唯若有正的有限常数使
   $$|f_{nm}|\le C A^n L^{|m|}/\big((2n+1)!!\,|m|!\big),$$
   材料绕该轴旋转不变，此时唯一。这个估计与第 6 节的轴向估计不同。
2. **环面和椭圆子午线。** [R81][R81] [correct][V81] 的实心圆环面族、[R218][R218] [correct][V218] 的水平椭圆和 [R220][R220] [correct][V220] 的倾斜情形到 [R602][R602] [correct][V602] 的径向及轴向对齐椭圆截面，逐步改变可比较的形状。R602 包含圆截面和两种长短轴次序，轴向结论须保留比较类。非轴向对任意对手已有 R191。
3. **球的完全识别。** 从 C139 到 [R336][R336] [correct][V336] 的有限解析邻域，另看 [P224][P224]、[P225][P225]。若以 $c$ 为中心的球谐投影 $f_\ell$ 满足 $\limsup ((\ell!)^2\|f_\ell\|_\infty)^{1/\ell}<\infty$，则材料为以 $c$ 为心的球，半径 $a$ 对应值为 $(ka)^2/4$。P225 将假设放宽到每个 $\epsilon>0$ 的接近二次阶乘衰减，见原文参数范围。
4. **测量强度的增长阶。** [R1627][R1627] [correct][V1627]、[R2076][R2076] [correct][V2076] 用复单位二次曲面上 $I=FF^\#$，$F^\#(z)=\overline{F(\bar z)}$ 的增长阶。后者给出球为 $1/2$、其余为 $1$ 的间隙。强度能识别球这一类别，中心仍需利用复列的平移相位。不要把 $I$ 的阶直接改成未中心化 $F$ 的阶。
5. **代数曲面与群作用。** [R137][R137] [correct][V137]、[R1532][R1532] [correct][V1532]、[R1548][R1548] [correct][V1548]、[R2058][R2058] [correct][V2058]、[R2092][R2092] [correct][V2092] 分别引向反射轨道、局部微分轨道、仿射作用、点状凸源支撑与代数壁片、给定次数内的开类。R2092 有双曲性、复射影光滑性及横截条件。[R2232][R2232] [correct][V2232] 在附录指定的双曲参考及普通结点比较类中至多一个不同对手，允许总共两个。
6. **高阶循环对称。** [R69][R69] [correct][V69]、[R2199][R2199] [correct][V2199]、[R2201][R2201] [correct][V2201] 从列的有限旋转到任意高阶对手。对所列紧代数族或有限参数紧解析族及频带，高阶轴与 $d$ 有任意小的非零夹角仍可排除不同对手。严格平行、一般无限维紧族均须单查。

### 5.3　改变参数来描述例外集

这是防止重复研究最有用的一组。下表中每个被测点都只用一列。即使每个例外点允许不同的竞争体，也有很强的限制。

| 已固定 | 新结论 | 仍允许 |
|---|---|---|
| 给定 $A,k$ | [R2111][R2111] [correct][V2111] 的坏方向包含于复单位二次曲面的局部多极集，实球面面积为零。每条实代数曲线的正则弧上又有逐曲线的极集结论，含每条大圆与非退化纬圈 | 指定 $d$ 本身在其中 |
| 给定 $A,d$ | [R2114][R2114] [correct][V2114] 的坏正频率包含于频率平面的极集。证明区分平稳零片与跨竞争者的延拓比较 | 极集未必离散或为空 |
| 给定 $A$ 及一条代数波矢曲线 | [R2149][R2149] [correct][V2149] 允许 $k,d$ 同时变。用紧 Riemann 面的亚纯参数且 $p\cdot p=\lambda^2$，实弧取 $\lambda>0$ | 不能用曲线方向的结论代替某点上的排除 |
| 给定 $A$ 及带指定端部增长的超越曲线 | [R2239][R2239] [correct][V2239]、[R2265][R2265] [correct][V2265] 借平移对数推广至所列三角方向曲线和代数方位角，须读端部条件 R1 | 任意光滑参数曲线未自动满足增长与实性条件 |
| 给定 $A$ 及紧频带 | [R2153][R2153] [correct][V2153] 有一个不含非常数半代数弧的紧次解析例外集，在其外非零集连通，不同竞争者只能严格在内，且参考壁要解析 | 此处控制的是外伸和有界非零域，严格内部情形需另证 |

**证明入口**　R2111 的章节依次给出公共图册、排除移动共同超曲面、在公共图上得到静止性，再比较来自不同竞争者的延拓路径。R2114 对频率变量单独处理，不能默认一般复频率下有相同的指数型。R2149 与 R2265 要重新核对曲线的极点和端部。沿一族几乎处处成立不足以在固定坏点作极限，因为竞争者可以变化。

**另一个经常混淆的量词**　[R529][R529] [correct][V529] 先固定一对体。几乎处处选定的四个接收方向可同时控制这对体的所有正频率与方向，紧频带有范数估计。这没有给出一组对所有未知体通用的四个接收器。[R1574][R1574] [correct][V1574]、[R1587][R1587] [correct][V1587] 允许未知平移或仿射放置，仍保留固定模板。模板退化还需检查平面屏极限。

### 5.4　固定频率、两相与谱流

按 [R107][R107] [correct][V107]、[R109][R109] [correct][V109]、[R1263][R1263] [correct][V1263]、[R1267][R1267]、[R1271][R1271] [correct][V1271] 的顺序读。先前两稿已经有固定频率填充、指定列有向面积、时间反演、逐腔重数。R1267 专门校正优先次序。随波数改变的物理散射与固定 $k$ 增加障碍势是两条不同路径。

- 若嵌套匹配，任一非平凡相位要在有限正填充强度出现。对逐腔的双重性须避开硬端点的例外相位。逐腔迹积分至少 $4\pi$，说明所需谱代价。
- R1271 对任意严格嵌套 $A,B$，$W=B\setminus\bar A$，在 $G_A$ 增加 $tw\mathbf1_W$，$w\in L^\infty$ 有正下界。把 $S_A^*S_B$ 的非平凡本征值写成 $e^{-i\beta_j}$，$0<\beta_j<2\pi$。$P_w(\alpha)$ 按重数计有限正强度上 $S_A^*S_t$ 穿过 $e^{-i\alpha}$ 的次数，则对 $0<\alpha<2\pi$，
  $$P_w(\alpha)=N^D_W((0,k^2])+\#\{j:\alpha<\beta_j<2\pi\}.$$
- **这个公式无须发生单列匹配。** 壳层本已有所需双重共振时，相应计数门槛会自动满足。改填充权、加相位采样、加端点迹范数余量，都不能仅凭这些数找出指定行波。还要检验列本身的轨迹、完整余法向或相位之间的耦合。[R1240][R1240] [correct][V1240] 是有界域 Hermitian 算子束的另一入口。

### 5.5　构造、退化与数值拟合

| 哪一项可以做到 | 原文 | 逐个有限阶段还要检查什么 |
|---|---|---|
| 环形住房中真实逼近，固定角扇区的隐藏能量增长 | [R35][R35] [correct][V35]、[R30][R30] | 外部观察领上很接近与全角列精确相等有别。跟踪是否出现能量失控 |
| C095 输入下的严格嵌套、完整外壁迹趋零、有限指定喷射或接收点精确符合 | [R348][R348] [correct][V348]、[R519][R519] [correct][V519] | 连通化之后剩余无限多个条件和全部互反馈 |
| 有限接收点完全相等而另一个接收点可保留差异，及双重壳谱下整列趋近固定球 | [R1211][R1211] [correct][V1211]、[R1213][R1213] [correct][V1213] | 即使两实相位投影都保留下界且谱隙不退化，极限相等也没有给出有限阶段的 CB 对 |
| 紧双壁对光滑角照明确切匹配，入射局部趋向单位平面 | [R926][R926] [correct][V926]、[R1063][R1063] [correct][V1063]、[R1081][R1081] [correct][V1081] | 每个有限指标处的入射分布；单实相位的完整壁与复总场的完整零壁 |
| 缩孔、腔室和分离模块，弱极限中留下有限秩效应或共振 | [R269][R269] [correct][V269]、[R300][R300] [correct][V300]、[R410][R410] [correct][V410]、[R989][R989] [correct][V989]、[R1164][R1164] [correct][V1164]、[R1178][R1178] [correct][V1178]、[R1025][R1025] [correct][V1025]、[R1029][R1029] [correct][V1029] | 区分固定真壁、屏、极限测度、Robin 响应和真实 Dirichlet 材料。实轴处不能无条件交换极限与逆算子 |
| 真实材料上的涡旋、相位与测量盲区 | [R859][R859] [correct][V859]、[R895][R895] [correct][V895]、[R1697][R1697] [correct][V1697]、[P238][P238] | 零曲线的维数、符号选择、两相同时为零及是否形成分离的闭曲面 |

**需要反例时先作四次验算。** 每个有限阶段的几何是否合格，所用入射是否严格为 $\delta_d$，差场是否在整张物理界面满足相容条件，远场相等是否是逐方向的解析恒等式。只要有一项需要取极限，写出极限对象的材料、整壁、外域、迹与辐射条件，再讨论它是不是原题对象。

### 5.6　源支撑、隐藏分支、实叶与能量

- **等效源不唯一。** 用 [R123][R123] [correct][V123]、[R167][R167] [correct][V167]、[R289][R289] [correct][V289]、[R317][R317] [correct][V317]、[R647][R647] [correct][V647]、[R1123][R1123] [correct][V1123]、[R1149][R1149] [correct][V1149]、[R2058][R2058] [correct][V2058] 分清所有紧支分布源的凸包交、能取到的支撑、点奇性、焦盘或平面屏和真实材料。区分某支撑上能产生该列与每个支撑必须碰到某条线。用已知测试体反求出射迹的有界性时，超出值域要保留无穷值。
- **有界共同流体。** [R274][R274] [correct][V274]、[R1671][R1671] [correct][V1671] 引入固定曲面的单、双层远场值域来检验选中的隐藏分支。先核对曲面的相对位置和选取的分支，核对是否同时有两边的 Cauchy 数据。不能先把隐流体填死再宣称从实测列恢复了内部。
- **实接触和持续匹配。** [R1952][R1952] [correct][V1952]、[R1979][R1979] [correct][V1979]、[R1950][R1950]、[R1982][R1982]、[R1997][R1997] 是解析叶、沿叶输运、通量原函数、带符号根和分支指标的入口。读清沿一片持续相等、单点零、有限阶喷射、沿闭轨返回四种假设。一个面积积分不能随意升级为整个壁上的恒等式。
- **复特征线与角代价。** [R1772][R1772] [correct][V1772]、[R1801][R1801] [correct][V1801]、[R1825][R1825] [correct][V1825]、[R1889][R1889] [correct][V1889]、[R1923][R1923] [correct][V1923]、[R2007][R2007] [correct][V2007]、[R2032][R2032] 依次指向焦盘外接触根、旋转球面、逆共形二次曲面、自由第三变量、赤道接触、复锥横截与角系数。逐项查核心的形状、延拓域、分支数及特征例外。[P465][P465] 所用的正系数是否由实验提供，是动用重建前必须另证的前提。
- **势能和压力。** [P509][P509]–[P513][P513] 将 Airy 势、模能量和边缘值关联。最后一项给出有界能量、列趋向同一固定体却留下额外腔模的序列。这能反检验从列收敛推出内部能量唯一的步骤，尚不能反驳精确同列的唯一性。

### 5.7　高频和共振

1. 先看 [R464][R464] [correct][V464]、[R479][R479] [correct][V479]、[R492][R492] [correct][V492]、[R1051][R1051] [correct][V1051]、[R2144][R2144] [correct][V2144]、[R2211][R2211] [correct][V2211]，分别定位横向支撑差、固定体对、受限孔径或阵列、解析极限、上游图与凸成员。不同结果的常数可能依赖参考体、整个紧族、频带及投影间隙。
2. [R2223][R2223] [correct][V2223]、[R2227][R2227] [correct][V2227]、[R2229][R2229] 从一个好的横向支撑推进到紧光滑族。在同一个 $C^\infty$ 法向图紧族中，高频有不同成员同列时，对每个成员看 $(a,b)\mapsto a\Re U+b\Im U$ 到共同球内自身流体的实 $L^2$ 映射。两体合计四个奇异值中至少两个不小于 $e^{ck}$，合计至少两个按重数计的出射 Dirichlet 波数共振在 $e^{-ck}$ 邻域。若一方次指数有界，另一方的最小实相位范数也必须指数大。
3. [R2269][R2269] [correct][V2269] 允许两个移动的 $C^1$ 极限，要求 Hausdorff 收敛、带材料侧的整壁局部 $C^1$ 图收敛且无附加片，$k_j\to\infty,\ d_j\to d$。两侧局部总场 $L^2$ 范数有界时，极限的支撑函数在单位法向 $d\cdot N\le0$ 上相同。仅有次指数界时只在 $-\epsilon<d\cdot N\le0$ 的带上相同。既不能去掉单位法向，也不能从极限支撑函数直接恢复每个有限指标的非凸体。

<a id="frontier"></a>
## 6　暂停前的前沿，按逻辑依赖阅读

### 6.1　从实子午线到复乘积

读 [R1416][R1416] [correct][V1416]、[R1724][R1724] [correct][V1724]、[R1747][R1747] [correct][V1747]、[R1760][R1760]、[R1883][R1883] [correct][V1883]、[R1891][R1891]。取带符号半径 $r$ 和高度 $z$，把 $\alpha=r+iz,\ \beta=r-iz$ 作为独立复变量。要区分端部旋转不变、单值实延拓、辅助核心、与轴相交的圆盘型截面及环形核心。所谓自然核心还要求原文规定的不可越壁延拓性。核上没有自动给定零迹。取实对角线时要恢复根的标记和物理侧。

- [R2246][R2246] [correct][V2246] 在实空间去掉一点后有单值延拓的假设下研究非对称子午线束。[R2253][R2253] [correct][V2253] 处理轴向穿孔，强调闭的纯一维复解析集。未证明每个列都有这样的孤立奇性。
- [R2272][R2272] [correct][V2272] 对该稿的光滑轴向自然核心，把普通接触推前成测度，控制所有实现超出核心的总体积。文中量 $B$ 有限时，数目至多 $1+\lfloor B/V_k\rfloor$，$V_k=(4\pi/3)(\pi/k)^3$，故 $B<V_k$ 足以唯一。$B$ 来自接触数据的指定积分。不能把它换作未知本体的体积。
- [R2277][R2277] [correct][V2277] 在所设轴向子午线乘积上排除共同曲线向无穷远逃逸，给普通接触支撑有界性。[R2296][R2296] [correct][V2296] 借 Green 互易从普通接触恢复约化的共同复曲线并，忘掉平方根标记。实对角线候选集合里仍需选出完整物理闭曲线。
- [R2293][R2293] [correct][V2293] 放宽旋转要求，在指定投影端排除共同曲线逃逸，仍可有孤立同时零点。[R2300][R2300] [correct][V2300] 对凸体的共同超曲面把相应逃逸限制到掠射轮廓。[R2288][R2288] 是这批工作的比较记录，修订状态以回执为准。

### 6.2　最后四个结果为何要分开

[R2310][R2310] [correct][V2310] 给出缩放片上 Borel 奇性输运。下面的坐标第三轴取 $d$，$b$ 在避开指定实体投影的开盘中，核根按原稿连续选择。令

$$
Z_1-i Z_2=t^2,\qquad Z_1+i Z_2=b-u^2,\qquad Z_3=tu,\qquad
u=G(t^{-1/h},b),\quad g(b)=G(0,b).
$$

这里 $h$ 是有限覆盖次数。共同零图的两种有符号总场、核根的两个选取、覆盖旋转后得到的不同图是三类对象。复平方为双线性平方。下面只在各稿的延拓域和图假设内使用。

| 原稿和原生回执 | 得到的约束 | 不能省掉的条件 |
|---|---|---|
| [R2312][R2312] [correct][V2312] | 允许任意有限 Puiseux 分歧，首项满足 $g\equiv0$ 或 $g^2=b-P$。排除附近的非零极限倾角后有有限的投影中心列表 | 共同超曲面有正维除子结构，孤立根不够。断言 $P$ 落在原实体投影还有填充像条件 |
| [R2317][R2317] [correct][V2317] | 两符号的 Laguerre 障碍排除文中一类共同非零首项 | 变换在相应点具有限极部和正则对数余项，即条件 (L)。本性奇性及 $g\equiv0$ 仍在 |
| [R2324][R2324] [correct][V2324] | 对同一实测列，一切合格的非零首项中心对应至多一条平行于 $d$ 的实轴，跨覆盖次数、图、选根、延拓实体与实现统一 | 非零条件加在 $g$ 上，允许 $P=0$。结论不保证有这样的图，也不要求原体已轴对称 |
| [R2327][R2327] [correct][V2327] | 对次线性高度 $z=o(t)$ 的全纯零图，在每个较小开集内可找到一些纤维，任意固定管宽下只有所给单根。于是同符号同选根、相距有界的两张图不能保持不同 | 这些纤维所在开集可以缩小。不能交换两个根选取，也未排除次线性但差距无界的分支 |

R2324 的可观测约束值得单独保存。把轴写成 $o+\mathbb R d$，$o\cdot d=0$，$o_1+io_2=P$，取 $e^{ik\omega\cdot o}F(\omega;d)$ 在极轴 $d$ 下的正交球谐系数。对任意 $\delta>0$，

$$
 |f_{nm}|\le C_\delta\,\delta^n\frac{n!}{(n+|m|)!},\qquad |m|\le n .
$$

证明入口是两根求和后的整函数表示、沿偏移参数延拓、零指数型和中心唯一性。R2327 则由增长极大处的正规族和垂向剖面控制根。把这个界代入非轴向 R193 会同时改变轴的方向条件和衰减要求。

**还缺的推论**　没有证明每一对不同的物理实现都通向上述复逃逸图。即使进入这一情形，也要处理零首项、更复杂的奇性和不同选根。有限目标接触、受困直线、真实交叉壁、隐藏共同流体仍可能绕过这一路。暂停前关于非轴向受困分支的径向零点分布只有设想。[R2329][R2329] 写作时尚待的 R2324、R2327 已分别在 R2330–2331、R2332–2333 取得回执。

<a id="fail"></a>
## 7　如何识别反例、失败稿和修订稿

### 7.1　先按失败机制检索

| 想采用的推理 | 已有的压力测试 | 重用前必须补的论证 |
|---|---|---|
| 同一远场使所有共同流体里都相等 | C011、[R2][R2]、[R1671][R1671] [correct][V1671] | 证明所选分支上的真实延拓或值域条件 |
| 两个独立本征函数足以构造匹配 | MATH-005、[R4][R4]、[R955][R955] [correct][V955]、[R1213][R1213] [correct][V1213] | 指定行波余法向落入完整外壁迹空间 |
| 连接已知分离构造只产生小误差 | [R5][R5]、[R7][R7]、[R13][R13]、[R348][R348] [correct][V348] | 连通后整壁的精确同时反馈，排除暴露共壁和隐藏界面漏项 |
| 所有角原子都只能占一维 | [R14][R14]、[R15][R15] [correct][V15]、[R28][R28] | 区分原子投影秩与无平滑尾的纯入射，追踪反向原子 |
| 相位整圈数足够大便逼出指定入射 | [R107][R107] [correct][V107]、[R109][R109] [correct][V109]、[R1271][R1271] [correct][V1271] | 说明谱计数以外的哪一项识别指定列 |
| 四个接收器或任意多阶有限数据已经足够 | [R529][R529] [correct][V529] 与 [R1211][R1211] [correct][V1211] 并读 | 说明接收器是否依赖未知体对，处理阵列外的整列 |
| 一列趋于另一列且有防退化谱隙，就能取极限 | [R35][R35] [correct][V35]、[R1213][R1213] [correct][V1213]、[P513][P513] | 确保材料、边界、场、能量和不同性都在同一极限中保留 |
| 极小异常集可由连续性消除 | [R2111][R2111] [correct][V2111]、[R2114][R2114] [correct][V2114]、[R2153][R2153] [correct][V2153] | 排除个别孤立参数和随参数换体，证明足够的紧性及闭性 |
| 所有复零点都按同一逃逸规律 | [R199][R199] [correct][V199]、[R2253][R2253] [correct][V2253]、[R2293][R2293] [correct][V2293] | 明确维数、不可约分支、根的标记、投影端与孤立点 |
| 找到唯一轴即可判定唯一材料 | [R193][R193] [correct][V193]、[R2324][R2324] [correct][V2324]、[R2327][R2327] [correct][V2327] | 证明旋转对称、轴向情形下的唯一性以及图的存在和覆盖性 |

### 7.2　按真实退稿原因复核

左栏链接的 wrong 指该次送审。右边的结论需重新读其 Statement，可能补了假设、缩小了范围或改写了论证。两稿同题也不能将右栏的裁决填回左栏。

| 先读错误报告 | 再读的文本 | 核对点 |
|---|---|---|
| [R196][R196] [wrong][V196] | [R199][R199] [correct][V199] | 全体共同零点与一维成分上的点 |
| [R351][R351] [wrong][V351] | [R379][R379] [correct][V379] | 出射展开需要完整可用的外球壳及几何包含条件 |
| [R518][R518] [wrong][V518] | [R529][R529] [correct][V529] | 接收器等价定理的末句不能越过全列唯一性本身 |
| [R796][R796] [wrong][V796] | [R804][R804] [correct][V804] | 复延拓的第二对数奇性及附录引用范围 |
| [R1268][R1268] [wrong][V1268] | [R1271][R1271] [correct][V1271] | 早期双重穿越在端点谱上的例外与新公式的精确端点 |
| [R1463][R1463] [wrong][V1463] | [R1468][R1468] [correct][V1468] | 标题也发生变化，逐项比较三阶谱测试与实际双壁变分 |
| [R1691][R1691] [wrong][V1691] | [R1697][R1697] [correct][V1697] | 定义每个竞争体的真实入射、迹与辐射条件 |
| [R2034][R2034] [wrong][V2034]、[R2064][R2064] [wrong][V2064] | [R2042][R2042]、[R2070][R2070] | 有后续文本，两份后续稿均为 NO_DIRECT_MATCH，不能因文件后缀 v2 就称其已通过 |
| [R2243][R2243] [wrong][V2243] | [R2253][R2253] [correct][V2253] | 纯一维闭解析集，混入孤立点后不能沿用曲线的增长论证 |
| [R2258][R2258] [wrong][V2258] | [R2269][R2269] [correct][V2269] | 法向限为单位向量，区分局部范数有界和次指数增长 |
| [R2283][R2283] [wrong][V2283]、[R2285][R2285] [wrong][V2285] | [R2293][R2293] [correct][V2293]、[R2300][R2300] [correct][V2300] | 外域共形映射、Green 函数、边缘 Lipschitz 估计及权重比较 |

全文索引中 108 个 wrong 的 V 行有 103 个能找到标题完全相同的 correct 文稿，标在 `related` 的 `same-title=` 后。这个字段仅供比稿，生成时没有断言先后、修复关系或命题等价。其余五份是 D0064、D0066、D0327、D0547、D1013。前两份的近名后稿 [R1000][R1000] 也没有直接匹配回执。请搜索证明散列和关键假设，尤其注意整合送审稿可能另有标题。

<a id="blueprint"></a>
## 8　原生蓝图的连续编号导航

[蓝图全文][S404] 为作者工作稿。共 504 条 Proposition、8 条 Lemma、4 条 Corollary。数字 1–513 加 [P8a][P8a]、[P8b][P8b]、[P13a][P13a] 共 516 项。下面是按邻接编号整理的检索主题，各行内可能跨多条支线。点首尾编号可找原文，单项标题和起始行以 P 组为准。**P513 之后的研究还要查 R 和 D。**

| 段落 | 适合检索什么 | 首先检查 |
|---|---|---|
| [P1][P1]–[P7][P7] | 有限维匹配、球与共焦比较、全纤维、归一化 | 固定体对和固定数据的区别 |
| [P8][P8]–[P24][P24] | 方向延拓高度、支撑、可见平片、有限设计 | 表观支撑是否实际取到 |
| [P25][P25]–[P38][P38] | 匹配空间、带符号根、缺陷源与下游端 | 源和辐射条件 |
| [P39][P39]–[P53][P53] | 共享材料容量、隐腔接触、相位、复径向与局部变换 | 真实 Cauchy 迹 |
| [P54][P54]–[P70][P70] | 对称微分算子、平移、有限控制、候选与胞腔单射 | 能否由一次实验得到 |
| [P71][P71]–[P81][P81] | 首个包围半径、压力集中、谱阈值、匹配方向计数 | 重数及反向方向 |
| [P82][P82]–[P94][P94] | 复路径所遇的源、角范数、代数压力与正混合 | 一般分布源和正源有别 |
| [P95][P95]–[P106][P106] | 重数二、谱斜率、住房与单侧尺寸唯一性 | 参考体的条件是否足够 |
| [P107][P107]–[P126][P126] | 透射流、埋藏侧、压力、Green 测试 | 法向与通量符号 |
| [P127][P127]–[P141][P141] | 互补相位、端口极限、开口与公共谐因子 | 极限材料和有限阶段 |
| [P142][P142]–[P159][P159] | 角插值、接触喷射、实源空间、时间反演 | 有限阶与整列 |
| [P160][P160]–[P178][P178] | 复水平集、总场和散射场、扭转交圈周期 | 零的是哪一个场 |
| [P179][P179]–[P197][P197] | 互易、积聚核、零室和修正入射的代价 | 修正是否真正消失 |
| [P198][P198]–[P213][P213] | 困陷、阵列与共振窗口、角阶乘估计 | 紧性和频率一致性 |
| [P214][P214]–[P229][P229] | 反射积分、对称、球判据和集中源 | 中心化与临界阶 |
| [P230][P230]–[P238][P238] | 符号域、相位临界、涡旋环 | 一维零集与完整壁 |
| [P239][P239]–[P255][P255] | 平移子空间、卷积、内部解与成对比较 | 检验是否闭合 |
| [P256][P256]–[P269][P269] | 角环带、投影凸包、逃逸与接触测度 | 逼近和真正接触 |
| [P270][P270]–[P285][P285] | 短根、交叉、方向计数、Gevrey 性和通量 | 标记方向与解析性 |
| [P286][P286]–[P297][P297] | 全纯水平集、终端切口、两张零壁 | 切口是否可越过 |
| [P298][P298]–[P313][P313] | 应力尺度、能量变分、谱坐标、Radon 损失 | 可控的入射空间 |
| [P314][P314]–[P330][P330] | 振荡拟合、直线及角窗检验、双模入射出射 | 混合照明与指定平面 |
| [P331][P331]–[P343][P343] | 解析壁、双接触、共同符号与多分支 | 局部到整体的传播 |
| [P344][P344]–[P350][P350] | 有限边界测度、标记图、临界弧 | 投影重数与标记恢复 |
| [P351][P351]–[P363][P363] | 径向损失、Newton 能量、最远壁和旋转端点 | 支撑和实际材料 |
| [P364][P364]–[P378][P378] | 流矩阵、压力、单标量消失、非零留数 | 有限标量能否推出向量恒等式 |
| [P379][P379]–[P385][P385] | 原子方程、谱转移与实现 | 抽象实现和物理实现 |
| [P386][P386]–[P398][P398] | 零直纹、全纯迹、光滑面与分支 | 解析延拓区域 |
| [P399][P399]–[P409][P409] | 相位能量、线场、临界压力、负指标 | 相位奇点与函数空间 |
| [P410][P410]–[P427][P427] | 轴向变换、传输延迟、退化核与滤波导数 | 端点和漏掉的区域 |
| [P428][P428]–[P439][P439] | 加权面积、平衡通量、复零乘子与极点 | 代价与完整性 |
| [P440][P440]–[P451][P451] | 平移二次曲面、角孔径、平方根值域与插值 | 是否需要额外数据 |
| [P452][P452]–[P460][P460] | 无界区域横向导数、稀疏双壁、薄部件和下游极限 | 能量逃逸 |
| [P461][P461]–[P470][P470] | 实解外积、压力面、三阶导数、Green 测试 | 所需正系数是否已知 |
| [P471][P471]–[P490][P490] | 乘积 Green 恒等式、遗漏区域、刚体通量、傅里叶平面 | 正负部分与看不见的迹 |
| [P491][P491]–[P502][P502] | 正环流、水平集能量、移动极点、暴露面积测度 | 数据是否可由单列确定 |
| [P503][P503]–[P508][P508] | 共形核、受困直线、普通返回、可去性和通向无穷远 | 普通返回前提是否满足 |
| [P509][P509]–[P513][P513] | Airy 势、模能量、倾斜与隐藏腔模 | 有界能量下的极限差异 |

<a id="extra"></a>
## 9　仅按原生 R 编号会漏掉的完整送审文本

将本轮文稿与原生资料按完整文件 SHA-256 作差，下列 **16 份** correct 文稿在 R 组中没有相同字节的副本。它们可能包含已在其他地方拆开讨论的结论或附录。此表补足检索，不重复计作新定理。

| 文稿 | 送审标题 | 裁决 |
|---|---|---|
| [D0020][D0020] | The physical field has no finite regular orthogonal Helmholtz expansion | [correct][VD20] |
| [D0057][D0057] | A finite-rank exterior defect for unordered limits of hard resonators | [correct][VD57] |
| [D0079][D0079] | Uniform detuning law and recovery of a shrinking aperture from one physical column | [correct][VD79] |
| [D0266][D0266] | Bounded-power limits on arbitrary nested walls and a two-family test for a pure incident plane | [correct][VD266] |
| [D0481][D0481] | Simultaneous closure of a physical quadrature and its complete far field at finite power | [correct][VD481] |
| [D0524][D0524] | Prescribing the entire wall measure of a single ground-state resonator | [correct][VD524] |
| [D0800][D0800] | An exact orthogonal decomposition for independent phase tests on arbitrary CB walls | [correct][VD800] |
| [D0824][D0824] | A fixed-plane volume exclusion test and the sharp failure of a universal trapped-volume argument | [correct][VD824] |
| [D0872][D0872] | Splitting every comparison resonance on a prescribed band by one outward deformation | [correct][VD872] |
| [D0897][D0897] | Local density of one true quadrature and arbitrarily many exact enclosing nodal walls | [correct][VD897] |
| [D1018][D1018] | Radiation cost of two nearly concentric zeros of one physical quadrature | [correct][VD1018] |
| [D1028][D1028] | Three periodic phase-current regions for a simply connected sound-soft obstacle with one incident plane | [correct][VD1028] |
| [D1031][D1031] | Local access to a physical sound-soft wall from one anchored energy estimate | [correct][VD1031] |
| [D1041][D1041] | The complementary trace on each nearly spherical real nodal wall | [correct][VD1041] |
| [D1099][D1099] | Three separate resonant rooms and the closure of genuine one-plane far fields | [correct][VD1099] |
| [D1120][D1120] | The transverse outline of a polynomially bounded collision sequence and the finite exceptional incidence set for analytic limiting walls | [correct][VD1120] |

<a id="search"></a>
## 10　给 AI 的精确检索方法

### 10.1　统计单位与时间

[文件清单][S477] 给出归档文件的路径和对象。[资料目录][S478] 中 R0–R2334 有 2,333 个包内文件，R12 和 R22 在 [外部来源页][S479] 给出出处与提取件散列。R 可指一篇证明、一次 dispatch、一个 binding、一个返回、历史副本或比较说明。编号相邻不保证属于同一审核。

本轮 1,202 份顶层文稿中，742 份不同证明文本有终局回执，[634 份 correct][S480]，[108 份 wrong][S481]。其余 460 份为 NO_DIRECT_MATCH，包含笔记、方案、比较、拆分稿和没有直接回执的证明。762 次请求中另有 [20 次未取得本次终局回执][S482]，11 次只到暂停凭据，9 次只到派发。另一次相同陈述和证明的送审已有结果，[逐一对应][S483]。从这些数无法推算出数学定理条数。

下表按审核表 `utc` 转为香港日期，再按各次请求最终记录分组。它用于定位批次，不表示定理完成时间，也未将历史回执累加。

| 香港日期 | correct | wrong | 本次无终局回执 | 共计 |
|---|---:|---:|---:|---:|
| 11-29 | 157 | 15 | 7 | 179 |
| 11-30 | 50 | 8 | 1 | 59 |
| 12-02 | 78 | 19 | 2 | 99 |
| 12-03 | 66 | 30 | 7 | 103 |
| 12-04 | 91 | 12 | 1 | 104 |
| 12-10 | 17 | 3 | 0 | 20 |
| 12-11 | 44 | 7 | 2 | 53 |
| 12-12 | 46 | 3 | 0 | 49 |
| 12-13 | 85 | 11 | 0 | 96 |
| 总计 | 634 | 108 | 20 | 762 |

**跨日阅读捷径**　先查 [分轮工作记录][S484] 和 12 月 4 日回顾，再查 [R1481][R1481] 的外部量词核对。12 月 12–13 日可按 [R1760][R1760] → [R1829][R1829] → [R1863][R1863] → [R1891][R1891] → [R1921][R1921] → [R1950][R1950] → [R1982][R1982] → [R1997][R1997] → [R2032][R2032] → [R2074][R2074] → [R2124][R2124] → [R2160][R2160] → [R2204][R2204] → [R2229][R2229] → [R2248][R2248] → [R2288][R2288] → [R2329][R2329] → [R2334][R2334] 阅读比较与暂停记录。核对每条主张时仍回到原稿。

### 10.2　索引的行和列

[map-index.tsv](map-index.tsv) 使用 UTF-8、制表符分隔、无 CSV 引号转义。每个条目一行。长标题或记忆摘录会截短，数学原文以 `commit`、`path`、`line` 所指内容为准。全部 10 列如下。

- `group` 是来源组，`key` 是检索键。多重记录可共用键，例如 C142 的两个分支，故筛选时保留全部命中。D 号只对这份快照有效。
- `status` 按来源填入标签。blueprint、reference、historical-source、record 仅说明文档身份。旧目录中的自评和本轮原生审核属于不同来源。
- `path` 是相对仓库根的路径，HEAD 组为 `.`。`line` 从 1 起计，空白表示读文件或目录。`title` 为原题、短摘录或路径提示，`related` 提供关联键、范围、前驱、运行号、散列或同题候选，视组而定。
- `digest` 在 D、R、PH、PH-run 中为对应文件的 SHA-256，在 V 中为送审证明的 SHA-256，**不等于回执文件的散列**。历史 Git 对象用 40 位对象号。`commit` 是取件提交，`utc` 仅在有对应记录时填入。

| 组 | 条数 | 用法 |
|---|---:|---|
| HEAD | 193 | 枚举冻结分支名、当时的提交与摘要，包括历史控制、二维分支和作者归档 |
| C、C-src、A01、C-late | 121、185、79、32 | 从早期阶段表到证据路径、C122–133 及交接、C134–158 与 W 目录 |
| RH-in、RH-out、RH-bound | 415、383、104 | 历史请求、返回和严格绑定。前两组定位一个实际载体，完整别名查历史 JSON。不要只按同目录自动配对 |
| PH、PH-run、PH-W4 | 78、87、3 | 事实、原生裁决、后续 W4 绑定 |
| P | 516 | 蓝图题号、行号和类型 |
| R、EXT | 2,333、2 | 原生资料与两篇外部来源 |
| D | 1,202 | 顶层文稿与精确匹配的 V 键 |
| V | 762 | 请求目录、送审证明散列、回执类型和同题查找指针。无终局回执时路径指派发等记录 |
| M | 5,706 | 9 类数学记忆的行号、短摘录和原始分支或计划号。事件流另存，不再重复展开 |

**M 组**　证明步骤 2,991、失败路径 753、模型反例 411、分支状态 975、子目标 399、重大决策 23、即时结论 132、玩具例 20、验证摘要 2。模型反例针对记录中的 target_claim，绝非 411 对 CB 反例。两条验证摘要也不代表原生审核总数。

批量解析优先读 [恢复后的证明步骤][S494] 和 [6,390 条事件][S495]。[恢复说明][S496] 记录证明步骤原第 2268 行的 71-REB2 如何由提交恢复且与末尾 1,743 字节吻合，原写入时间未知。事件原第 2103 行只有损坏的两个字节，恢复副本略过它。其他记忆读 [原始目录][S497]。引用事件时标明是原行号还是恢复副本行号。

### 10.3　不用切换已有工作目录也能读历史

如果本地尚未取库，在新短路径执行下面的 Git 命令。保留所有远端分支，避免只取 main 或浅克隆。已有完整克隆可略过这一步。为保留冻结散列，在检出前关闭本次克隆的自动换行转换。

```sh
git clone --no-single-branch --no-checkout https://github.com/ddd99-debug/single-far-field-root.git single-ff
cd single-ff
git -c core.autocrlf=false switch --detach origin/author/cb3d-rethlas-20261213
git show c178985242cc781e5b72cb79bdd325b642d9e696:research/cb3d-20261213/native/original.md
git show cb3d24a12ba770941f11dcb6dbf1c13a84d0815f:prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/C065_C121.json
```

同一工作目录内检索可用下列命令。没有 ripgrep 时用下一段 Python。

```sh
rg -i 'conormal|annihilator|hidden chamber|trace range' map-index.tsv
rg -i 'puiseux|laguerre|sublinear axial|finite projected' map-index.tsv
rg 'NO_FINAL_RECEIPT|same-title=|71-REB2' map-index.tsv
```

下面的 Python 3 示例在含有本文和索引的目录运行。它按 P 的边界取整段，按 R 的散列反查对应文稿、陈述、回执和失败报告的位置。读取 V 的 `related` 时留意重试或同题提示。

```python
from pathlib import Path
import csv, hashlib, json
with open("map-index.tsv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))

def lookup(group, key):
    return [r for r in rows if r["group"] == group and r["key"] == key]

def section(key):
    pp = [r for r in rows if r["group"] == "P"]
    j = next(i for i, r in enumerate(pp) if r["key"] == key)
    body = Path(pp[j]["path"]).read_text(encoding="utf-8-sig").splitlines()
    lo = int(pp[j]["line"]) - 1
    hi = int(pp[j+1]["line"]) - 1 if j+1 < len(pp) else len(body)
    return "\n".join(body[lo:hi])

def evidence(key):
    r, = lookup("R", key)
    assert hashlib.sha256(Path(r["path"]).read_bytes()).hexdigest() == r["digest"]
    print(key, r["path"])
    for a in rows:
        if a["group"] in ("D", "V") and a["digest"] == r["digest"]:
            print(a["group"], a["key"], a["status"], a["path"], a["related"])
            if a["group"] == "V":
                print(Path(a["path"]).with_name("request.json"))

print(section("P6")[:800])
for key in ("R1268", "R1271", "R2324", "R2327"):
    evidence(key)
for r in lookup("M", "proof_steps#2268"):
    line = Path(r["path"]).read_text(encoding="utf-8-sig").splitlines()[int(r["line"])-1]
    record = json.loads(line)["record"]
    print(record.get("id") or record.get("plan_id"), record.get("branch_id"))
```

历史行按 `commit:path` 获取。例如接着执行下面的代码，在有完整 Git 对象的克隆中取出 C088 的历史原件和 Pharos 前驱。直接读取 Git 字节可避开检出换行差异。

```python
import subprocess
def frozen(row):
    spec = row["commit"] + ":" + row["path"]
    return subprocess.check_output(["git", "show", spec])

for row in lookup("C", "C088") + lookup("PH", "e069ec44db95bf21"):
    data = frozen(row)
    print(row["key"], row["related"], data.decode("utf-8-sig")[:400])
```

离线完整性检查可在 `research/cb3d-20261213` 内运行 `python verify_archive.py`。它核对归档散列、审核绑定、重试和恢复副本。它不验证数学推理，也不把导读和外层索引纳入原冻结清单。

<a id="resume"></a>
## 11　后续 AI 的接续清单

**状态入口**　[恢复状态][S498]、[暂停记录][S499]、[最后一轮清单][S500]。本页是研究资料，不能据此自动启动新运行、恢复目标或改动历史裁决。

若操作者日后明确恢复，可先用以下顺序查重。它不限定证明或反例路线。

1. 写出要解决的一个精确推论。哪些量固定，哪些可变，参考体和竞争者分别有什么限制。指出若该推论成立，如何回到第 4 节的 N、X 或另一条覆盖所有情形的论证。
2. 用中英文同义词检索 P、R、D、历史 C 与 PH，再查 M 的失败记录。以最强相同量词的结果为起点，区分已经有的方向、逆命题、端点、真实物理版和模型版。
3. 为每个关键依赖记录原文路径、提交、陈述和证明散列、调用段落、回执、尚未证明的假设。沿附录和前驱追到底。若使用错误稿中的局部引理，独立证明所需部分。
4. 对候选证明尝试在分离材料、两个真实相位、可变入射、孤立复零、隐藏共同流体、无统一紧性的序列上反检验。对候选反例按第 5.5 节逐项回代。凡反检验改变了题设，明确它只能推翻哪一步。
5. 只有完整解决原问题并经独立全链核验才能更新数学终局。保存原文、反检验、失败原因与剩余缺口，保留旧版本和旧回执。任何局部突破都按真实范围引用。

**最短交接语**　目前知道给定列的实现有限，有很强的几何、泛型、谱和参数限制。一般情形仍须解释指定行波的完整物理边界迹如何排除或实现第二张合法壁，并覆盖暴露交叉与隐藏流体。末批轴向结果提供条件性约束，尚未建立一般竞争对到那些复图的必经推论。

<!-- 本页的版本、原稿、回执及历史路径 -->

[D0020]: research/cb3d-20261213/workspace/2026-12-02-no-finite-regular-orthogonal-mode-expansion-in-three-dimensions.md
[VD20]: research/cb3d-20261213/workspace/three-dimensional-regular-separation-full-physical-modes-review-01/verification.json
[D0057]: research/cb3d-20261213/workspace/2026-12-03-finite-rank-exterior-defect-for-unordered-multicavity-limits-review-packet-v2.md
[VD57]: research/cb3d-20261213/workspace/finite-rank-unordered-real-resonant-room-exterior-limit-review-03/verification.json
[D0079]: research/cb3d-20261213/workspace/2026-12-03-uniform-single-port-detuning-law-and-recovery-from-one-physical-column-review-packet-v2.md
[VD79]: research/cb3d-20261213/workspace/single-port-detuning-full-phase-classification-fixed-true-plane-review-03/verification.json
[D0266]: research/cb3d-20261213/workspace/bounded-power-limits-of-two-enclosing-phase-walls-and-exact-test-for-two-independent-families-review-packet.md
[VD266]: research/cb3d-20261213/workspace/bounded-power-nested-phase-walls-and-independent-pair-test-review-01/verification.json
[D0481]: research/cb3d-20261213/workspace/finite-power-closure-of-one-true-quadrature-and-its-complete-column-review-packet.md
[VD481]: research/cb3d-20261213/workspace/finite-power-closure-of-one-true-quadrature-and-complete-column-review-01/verification.json
[D0524]: research/cb3d-20261213/workspace/ground-resonators-with-prescribed-wall-measure-at-one-fixed-wavenumber-review-packet.md
[VD524]: research/cb3d-20261213/workspace/prescribed-wall-probability-hard-room-physical-plane-realizability-review-01/verification.json
[D0800]: research/cb3d-20261213/workspace/orthogonal-far-field-identity-for-independent-quadrature-tests-on-arbitrary-cb-walls-review-packet.md
[VD800]: research/cb3d-20261213/workspace/orthogonal-two-phase-real-wall-tests-and-unrestricted-geometry-review-01/verification.json
[D0824]: research/cb3d-20261213/workspace/physical-phase-current-volume-test-and-countercheck-full-chain.md
[VD824]: research/cb3d-20261213/workspace/phase-current-volume-test-and-identifiable-high-volume-reference-review-01/verification.json
[D0872]: research/cb3d-20261213/workspace/positive-outer-perturbations-full-band-shell-splitting-packet.md
[VD872]: research/cb3d-20261213/workspace/positive-outer-wall-perturbation-splits-shell-entire-band-review-01/verification.json
[D0897]: research/cb3d-20261213/workspace/real-quadrature-density-and-arbitrarily-many-actual-enclosing-nodal-walls-review-packet-v2.md
[VD897]: research/cb3d-20261213/workspace/many-exact-nested-one-phase-physical-nodal-spheres-and-density-review-02/verification.json
[D1018]: research/cb3d-20261213/workspace/sharp-radiation-cost-of-two-nearly-concentric-physical-phase-walls-review-packet.md
[VD1018]: research/cb3d-20261213/workspace/sharp-cost-two-nearly-concentric-true-phase-walls-review-01/verification.json
[D1028]: research/cb3d-20261213/workspace/single-aperture-three-vortex-tori-full-native-packet-v2.md
[VD1028]: research/cb3d-20261213/workspace/single-aperture-three-physical-vortices-genus-zero-review-02/verification.json
[D1031]: research/cb3d-20261213/workspace/single-obstacle-anchored-wall-access-full-review-packet.md
[VD1031]: research/cb3d-20261213/workspace/anchored-energy-visibility-and-Mosco-protrusions-review-01/verification.json
[D1041]: research/cb3d-20261213/workspace/size-of-the-complementary-trace-on-each-nearly-spherical-real-wall-review-packet.md
[VD1041]: research/cb3d-20261213/workspace/complementary-trace-near-spherical-true-nodal-walls-review-01/verification.json
[D1099]: research/cb3d-20261213/workspace/three-ground-rooms-and-the-optical-theorem-for-the-closure-of-one-plane-columns-review-packet.md
[VD1099]: research/cb3d-20261213/workspace/three-ground-rooms-all-optically-admissible-true-plane-column-closure-review-01/verification.json
[D1120]: research/cb3d-20261213/workspace/transverse-silhouettes-of-all-smooth-high-frequency-collision-limits-v3.md
[VD1120]: research/cb3d-20261213/workspace/true-transverse-silhouette-circle-finite-analytic-exceptions-review-04/verification.json
[H32]: https://github.com/ddd99-debug/single-far-field-root/tree/dfe8aca4e31a26fcec01e2a7ee17e499f373e384
[S33]: research/cb3d-20261213/native/original.md
[R2334]: research/cb3d-20261213/native/refs/2334_pause_20261213_1415.md
[R4]: research/cb3d-20261213/native/refs/04_trace_annihilator_proof.md
[R17]: research/cb3d-20261213/native/refs/17_C033_exposed_contact_full.md
[R5]: research/cb3d-20261213/native/refs/05_disconnected_construction_full_proof.md
[R6]: research/cb3d-20261213/native/refs/06_disconnected_frozen_review.md
[R13]: research/cb3d-20261213/native/refs/13_C095_J1_erratum.md
[R2329]: research/cb3d-20261213/native/refs/2329_comparison_20261213_axial_transport_finite_centers_and_height_graphs.md
[R2330]: research/cb3d-20261213/native/refs/2330_one_center_measured_azimuthal_minimal_type_from_axial_puiseux_escape_review_01_binding.json
[R2331]: research/cb3d-20261213/native/refs/2331_one_center_measured_azimuthal_minimal_type_from_axial_puiseux_escape_review_01_response_body.json
[R2332]: research/cb3d-20261213/native/refs/2332_sublinear_axial_graph_simple_isolation_by_a_normal_family_at_maximizers_review_01_binding.json
[R2333]: research/cb3d-20261213/native/refs/2333_sublinear_axial_graph_simple_isolation_by_a_normal_family_at_maximizers_review_01_response_body.json
[S45]: research/cb3d-20261213/index/MANUSCRIPTS.csv
[S46]: research/cb3d-20261213/index/PROPOSITIONS.csv
[S47]: research/cb3d-20261213/index/REVIEWS.csv
[S48]: research/cb3d-20261213/index/RETRIES.csv
[S49]: research/cb3d-20261213/workspace/reading-ledger.md
[S50]: research/cb3d-20261213/workspace/original-cb-history-and-proof-status-20261204.md
[S51]: research/cb3d-20261213/native/memory/failed_paths.jsonl
[S52]: research/cb3d-20261213/native/memory/counterexamples.jsonl
[S53]: research/cb3d-20261213/index/wrong.csv
[S54]: research/cb3d-20261213/README.md
[S55]: research/cb3d-20261213/STATE_DELTA.json
[S56]: research/cb3d-20261213/RESULT.md
[P7]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L228
[S58]: research/cb3d-20261213/workspace/source-inventory.json
[S59]: research/cb3d-20261213/workspace/proof-sections-summary.json
[H60]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/EARLY_B01_AUX.json
[H61]: https://github.com/ddd99-debug/single-far-field-root/tree/7a0e1423a4ee468bb715884724e70793f1a06f0c
[H62]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/C001_C064_STAGE_MAP.json
[H63]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/C001_C064_ALL_NAMED_STATEMENTS.json
[H64]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/C001_C064_FULL_PROOF_GROUPS.json
[H65]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/C065_C121.json
[H66]: https://github.com/ddd99-debug/single-far-field-root/blob/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f/prompts/PHAROS_CB_FOUNDATIONS_CONTINUATION_20261011/catalog/A01_C122_C133_EVIDENCE.json
[H67]: https://github.com/ddd99-debug/single-far-field-root/tree/cb3d24a12ba770941f11dcb6dbf1c13a84d0815f
[H68]: https://github.com/ddd99-debug/single-far-field-root/tree/3de7b9a1c6c6122a311a12768fd0a25bb47a7029/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_135
[H69]: https://github.com/ddd99-debug/single-far-field-root/tree/7cc51ec9ce79bf19e49b0514fa8bfce5756096df/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_139
[H70]: https://github.com/ddd99-debug/single-far-field-root/tree/f4788f132341cad3e94de5e98ab789add29b72bb/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142
[H71]: https://github.com/ddd99-debug/single-far-field-root/tree/a1691284a4b4899f28ed8ba9a17641e08512f269/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_158
[H72]: https://github.com/ddd99-debug/single-far-field-root/tree/4f0041b4e47e4bc56b90c3a48788cb9bf2d8a71f
[H73]: https://github.com/ddd99-debug/single-far-field-root/tree/c2fb6fdc56f5e53530de8ff9a8502481790ec644
[H74]: https://github.com/ddd99-debug/single-far-field-root/tree/c207ee8e8d811b3f01bd59aea960ed97370ef84d
[H75]: https://github.com/ddd99-debug/single-far-field-root/tree/f0e088fd664918ac11ad03f7df84b9dad96bf3dd/research/RETHLAS_CB_W1_RECOVERY_20261024
[H76]: https://github.com/ddd99-debug/single-far-field-root/tree/6db849de6a0735417abfafca3e16f70d9d44684e/research/RETHLAS_CB_W2_FINITE_REALIZATION_20261024
[H77]: https://github.com/ddd99-debug/single-far-field-root/tree/19224315feb51d6b204955bed550b5f1e1ff8461/research/RETHLAS_CB_W3_ENDPOINT_BLOCKS_20261024
[H78]: https://github.com/ddd99-debug/single-far-field-root/tree/d68d92e7002754e506af4020c375e754e913e7b5
[H79]: https://github.com/ddd99-debug/single-far-field-root/tree/c99ef21fdab230d635b05ddf7fc6e34e00525da5/research/RETHLAS_CB_W6_FROZEN_SOURCE_HALVING_001_20261026
[H80]: https://github.com/ddd99-debug/single-far-field-root/tree/bf62350cab488d2e43c6fdc51e2435e742d62580/research/RETHLAS_CB_W8_ACTUAL_FORCED_COLLAR_001_20261027
[H81]: https://github.com/ddd99-debug/single-far-field-root/tree/f5063703da6ab276a668a916aed5bd438b1b30ef/research/RETHLAS_CB_W9_REAL_COMPENSATION_001_20261028
[H82]: https://github.com/ddd99-debug/single-far-field-root/tree/bf4f0dc6f72cca13c8e7d8487d547fe8209ef2da
[R1]: research/cb3d-20261213/native/refs/01_CB_expert_mathematical_brief.md
[R11]: research/cb3d-20261213/native/refs/11_six_control_actual_failure.md
[R25]: research/cb3d-20261213/native/refs/25_C023_complete_finitedata_theorem.md
[R26]: research/cb3d-20261213/native/refs/26_C023_full_bound_proof.md
[R18]: research/cb3d-20261213/native/refs/18_C044_exposed_components_topology.md
[R19]: research/cb3d-20261213/native/refs/19_C044_bound_statement.md
[PHe069ec44db95bf21]: research/cb3d-20261213/workspace/pharos/facts/e069ec44db95bf21.md
[PH788781237016f43a]: research/cb3d-20261213/workspace/pharos/facts/788781237016f43a.md
[PHccec61f8b1a236b2]: research/cb3d-20261213/workspace/pharos/facts/ccec61f8b1a236b2.md
[PH9c6765dbbdd8695f]: research/cb3d-20261213/workspace/pharos/facts/9c6765dbbdd8695f.md
[R2]: research/cb3d-20261213/native/refs/02_actual_bounded_component_proof.md
[R3]: research/cb3d-20261213/native/refs/03_filled_component_proof.md
[R7]: research/cb3d-20261213/native/refs/07_shared_wall_proof.md
[R8]: research/cb3d-20261213/native/refs/08_contact_report.md
[R14]: research/cb3d-20261213/native/refs/14_C135_exact_source_proof.md
[R16]: research/cb3d-20261213/native/refs/16_C017_time_reversal.md
[PH2abf707933a28273]: research/cb3d-20261213/workspace/pharos/facts/2abf707933a28273.md
[PHbac853bef83a2581]: research/cb3d-20261213/workspace/pharos/facts/bac853bef83a2581.md
[R15]: research/cb3d-20261213/native/refs/15_rank_transfer_for_review.md
[V15]: research/cb3d-20261213/workspace/rank-review-01/verification.json
[PHb94bf5a4f5a56f58]: research/cb3d-20261213/workspace/pharos/facts/b94bf5a4f5a56f58.md
[PHbe009316fe50f7a8]: research/cb3d-20261213/workspace/pharos/facts/be009316fe50f7a8.md
[R30]: research/cb3d-20261213/native/refs/30_Pharos_approx_toroidal_exact_source.md
[R9]: research/cb3d-20261213/native/refs/09_fixed_frequency_derivative_scope.md
[R10]: research/cb3d-20261213/native/refs/10_pharos_actual_return_scope.md
[R23]: research/cb3d-20261213/native/refs/23_actual_Ramm_checks.md
[S109]: research/cb3d-20261213/index/EXTERNAL.md
[S110]: research/cb3d-20261213/workspace/rethlas-history.json
[S111]: research/cb3d-20261213/workspace/rethlas-receipt-bindings.json
[S112]: research/cb3d-20261213/workspace/pharos-history.json
[S113]: research/cb3d-20261213/workspace/pharos-prompt-bindings.json
[S114]: research/cb3d-20261213/workspace/pharos-later-bindings.json
[S115]: research/cb3d-20261213/workspace/pharos/returns
[S116]: research/cb3d-20261213/workspace/pharos/facts
[H117]: https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/lean/RHKernel.lean
[H118]: https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/lean/KernelAxioms.lean
[H119]: https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/autonomous_epoch_001/checkpoint_002/horizon/artifacts/lean/RHNative/N18FlatGap.lean
[H120]: https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/autonomous_epoch_001/checkpoint_002/horizon/artifacts/lean/N18FlatGapAxioms.lean
[H121]: https://github.com/ddd99-debug/single-far-field-root/tree/ebf317c6667f8d7ad8734cb84f494166ac73d3d2
[H122]: https://github.com/ddd99-debug/single-far-field-root/tree/d7285ce64ef61af8b7ffc36bb63c2d76207f6d66
[H123]: https://github.com/ddd99-debug/single-far-field-root/tree/951a1ddf61c636f3f07cbeea3ba279670844c6c9/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_134
[H124]: https://github.com/ddd99-debug/single-far-field-root/tree/71332d4de0cf795ea4210d7dec5f30dcf706d214
[H125]: https://github.com/ddd99-debug/single-far-field-root/tree/06caa072f7ed6a2c5a828a9cdad46cdcb859321a
[H126]: https://github.com/ddd99-debug/single-far-field-root/tree/952758cae5bc190436b03c6e1e082c9771cffc3b
[R27]: research/cb3d-20261213/native/refs/27_Pharos_original_NX_full.md
[R180]: research/cb3d-20261213/native/refs/180_compatible_fiber_common_material_author.md
[V180]: research/cb3d-20261213/workspace/compatible-common-interior-review-01/verification.json
[R252]: research/cb3d-20261213/native/refs/252_crossed_wall_pencil_author.md
[V252]: research/cb3d-20261213/workspace/crossing-wall-plane-matrices-review-01/verification.json
[R151]: research/cb3d-20261213/native/refs/151_orthogonal_edge_helicoid_corrected_author.md
[V151]: research/cb3d-20261213/workspace/twisted-orthogonal-edge-review-02/verification.json
[R621]: research/cb3d-20261213/native/refs/621_closed_nonremovable_seam_local_draft.md
[V621]: research/cb3d-20261213/workspace/closed-seam-flat-local-countertest-review-01/verification.json
[P1]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L9
[P81]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2530
[P6]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L179
[P67]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2141
[R120]: research/cb3d-20261213/native/refs/120_convex_hull_deficit_volume_gap_author.md
[V120]: research/cb3d-20261213/workspace/convex-hull-deficit-review-01/verification.json
[R1306]: research/cb3d-20261213/native/refs/1306_complete_all_frequency_housing_and_filled_transverse_projection_review_packet.md
[V1306]: research/cb3d-20261213/workspace/all-frequencies-one-fixed-ball-and-filled-planar-projections-for-unrestricted-rivals-review-01/verification.json
[R206]: research/cb3d-20261213/native/refs/206_stable_connected_nonzero_sets_author.md
[V206]: research/cb3d-20261213/workspace/stable-connected-nonzero-review-01/verification.json
[R31]: research/cb3d-20261213/native/refs/31_smooth_generic_singletons.md
[V31]: research/cb3d-20261213/workspace/generic-review-01/verification.json
[R33]: research/cb3d-20261213/native/refs/33_local_singleton_density.md
[V33]: research/cb3d-20261213/workspace/density-review-01/verification.json
[R95]: research/cb3d-20261213/native/refs/95_every_plane_generic_author.md
[V95]: research/cb3d-20261213/workspace/all-planes-generic-review-01/verification.json
[R224]: research/cb3d-20261213/native/refs/224_punctured_affine_families_author.md
[V224]: research/cb3d-20261213/workspace/punctured-affine-planes-review-01/verification.json
[R804]: research/cb3d-20261213/native/refs/804_axis_touching_precise_two_target_correction.md
[V804]: research/cb3d-20261213/workspace/axis-touching-analytic-profiles-all-single-planes-review-02/verification.json
[R845]: research/cb3d-20261213/native/refs/845_all_topologies_analytic_singletons_on_a_band.md
[V845]: research/cb3d-20261213/workspace/all-topologies-analytic-all-experiments-on-band-full-chain-review-01/verification.json
[P106]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L3194
[R57]: research/cb3d-20261213/native/refs/57_distributed_capacity_singleton.md
[V57]: research/cb3d-20261213/workspace/distributed-capacity-review-01/verification.json
[R445]: research/cb3d-20261213/native/refs/445_uniform_interior_full_band_clearance.md
[V445]: research/cb3d-20261213/workspace/uniform-complete-inner-clearance-review-01/verification.json
[R820]: research/cb3d-20261213/native/refs/820_mandatory_thickness_for_any_protruding_match.md
[V820]: research/cb3d-20261213/workspace/filled-private-chambers-sharp-outward-overshoot-review-01/verification.json
[R191]: research/cb3d-20261213/native/refs/191_nonaxial_arbitrary_revolution_singleton_author.md
[V191]: research/cb3d-20261213/workspace/nonaxial-revolution-singleton-review-01/verification.json
[R193]: research/cb3d-20261213/native/refs/193_measured_rotational_factorial_criterion_author.md
[V193]: research/cb3d-20261213/workspace/measured-factorial-symmetry-review-01/verification.json
[R81]: research/cb3d-20261213/native/refs/81_round_torus_all_incidences_author.md
[V81]: research/cb3d-20261213/workspace/full-round-torus-review-01/verification.json
[R218]: research/cb3d-20261213/native/refs/218_horizontally_elliptic_ring_tori_all_incidences_author.md
[V218]: research/cb3d-20261213/workspace/elliptic-ring-tori-axial-review-01/verification.json
[R220]: research/cb3d-20261213/native/refs/220_tilted_meridian_foci_vertical_comparison_author.md
[V220]: research/cb3d-20261213/workspace/tilted-foci-vertical-review-01/verification.json
[R602]: research/cb3d-20261213/native/refs/602_elliptic_family_combined_full.md
[V602]: research/cb3d-20261213/workspace/elliptic-meridian-ring-family-combined-chain-review-01/verification.json
[R336]: research/cb3d-20261213/native/refs/336_fixed_band_capacity.md
[V336]: research/cb3d-20261213/workspace/fixed-analytic-band-capacity-review-01/verification.json
[P224]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6027
[P225]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6088
[R1627]: research/cb3d-20261213/native/refs/1627_the_minimal_complex_growth_of_one_physical_intensity_characterizes_balls_v2.md
[V1627]: research/cb3d-20261213/workspace/minimum-complex-angular-order-of-a-single-intensity-and-polynomial-wall-degree-review-02/verification.json
[R2076]: research/cb3d-20261213/native/refs/2076_the_angular_order_gap_for_any_one_measured_direction_and_frequency_entire_chain.md
[V2076]: research/cb3d-20261213/workspace/complex-angular-order-gap-synthesis-of-centering-puncture-and-real-wall-results-review-01/verification.json
[R137]: research/cb3d-20261213/native/refs/137_atomic_orbits_physical_count_author.md
[V137]: research/cb3d-20261213/workspace/atomic-orbits-comparison-count-review-01/verification.json
[R1532]: research/cb3d-20261213/native/refs/1532_complete_local_differential_orbits_and_specular_tests_for_hidden_and_cornered_rooms.md
[V1532]: research/cb3d-20261213/workspace/local-differential-orbits-and-internal-specular-rooms-for-a-single-plane-review-01/verification.json
[R1548]: research/cb3d-20261213/native/refs/1548_complete_affine_group_orbits_of_a_single_outgoing_hard_field_v2.md
[V1548]: research/cb3d-20261213/workspace/all-affine-groups-with-finite-orbit-span-of-one-original-field-review-02/verification.json
[R2058]: research/cb3d-20261213/native/refs/2058_all_degrees_geometry_uniform_point_source_exclusion_by_one_algebraic_wall_patch.md
[V2058]: research/cb3d-20261213/workspace/all-degrees-point-support-uniform-forbidden-balls-adversarial-chain-review-01/verification.json
[R2092]: research/cb3d-20261213/native/refs/2092_one_prescribed_plane_separates_hyperbolic_algebraic_solids_by_recovering_an_isotropic_tangent_curve.md
[V2092]: research/cb3d-20261213/workspace/all-degrees-real-zero-solids-via-radial-continuation-and-derivative-orders-review-01/verification.json
[R2232]: research/cb3d-20261213/native/refs/2232_at_most_one_nodal_projective_rival_by_parity_on_the_characteristic_cover.md
[V2232]: research/cb3d-20261213/workspace/at-most-one-ordinary-node-rival-via-reality-parity-and-the-first-unmatched-coefficient-review-01/verification.json
[R69]: research/cb3d-20261213/native/refs/69_finite_rotation_hidden_rings_author.md
[V69]: research/cb3d-20261213/workspace/discrete-symmetry-review-01/verification.json
[R2199]: research/cb3d-20261213/native/refs/2199_arbitrarily_small_nonzero_tilts_one_cyclic_wall_and_one_regular_polynomial_wall.md
[V2199]: research/cb3d-20261213/workspace/nonaxial-uniform-one-cyclic-other-polynomial-and-complexified-tilt-review-01/verification.json
[R2201]: research/cb3d-20261213/native/refs/2201_one_arbitrarily_rough_high_cyclic_rival_against_every_compact_analytic_family.md
[V2201]: research/cb3d-20261213/workspace/high-cyclic-rival-general-analytic-family-nodal-passages-and-tilt-interpolation-review-01/verification.json
[R2111]: research/cb3d-20261213/native/refs/2111_one_plane_uniqueness_for_every_fixed_smooth_solid_and_frequency_outside_a_pluripolar_direction_set.md
[V2111]: research/cb3d-20261213/workspace/any-smooth-reference-any-fixed-frequency-generic-one-plane-uniqueness-all-competitors-review-01/verification.json
[R2114]: research/cb3d-20261213/native/refs/2114_generic_frequency_one_plane_identification_of_any_smooth_solid_at_each_fixed_incident_direction.md
[V2114]: research/cb3d-20261213/workspace/fixed-direction-polar-frequency-exclusion-any-solid-log-strip-and-resolvent-review-01/verification.json
[R2149]: research/cb3d-20261213/native/refs/2149_polar_exception_set_on_every_algebraic_curve_of_physical_wavevectors.md
[V2149]: research/cb3d-20261213/workspace/joint-frequency-direction-pole-orders-and-slit-traces-for-every-algebraic-curve-of-illumination-review-01/verification.json
[R2239]: research/cb3d-20261213/native/refs/2239_one_plane_identification_on_transcendental_rotational_arcs_by_a_strip_barrier.md
[V2239]: research/cb3d-20261213/workspace/arbitrary-smooth-rivals-on-transcendental-rotational-arcs-by-a-strip-barrier-review-01/verification.json
[R2265]: research/cb3d-20261213/native/refs/2265_one_plane_identification_on_arbitrary_algebraic_azimuths_and_trigonometric_curves_by_translating_the_logarithm.md
[V2265]: research/cb3d-20261213/workspace/translated-logarithm-at-every-finite-strip-exponent-and-trigonometric-directions-review-01/verification.json
[R2153]: research/cb3d-20261213/native/refs/2153_a_compact_subanalytic_exception_set_with_no_algebraic_arc_for_all_protruding_rivals.md
[V2153]: research/cb3d-20261213/workspace/finite-exception-counts-for-physical-rooms-on-every-polynomial-curve-no-bounded-degree-in-common-core-review-01/verification.json
[R529]: research/cb3d-20261213/native/refs/529_four_fixed_receivers_v2.md
[V529]: research/cb3d-20261213/workspace/four-fixed-receivers-full-and-near-field-review-02/verification.json
[R1574]: research/cb3d-20261213/native/refs/1574_complete_variable_frequency_direction_and_moving_translation_with_uniform_separation_v3.md
[V1574]: research/cb3d-20261213/workspace/meromorphic-experiment-curves-and-uniform-frequency-windows-under-changing-translations-review-03/verification.json
[R1587]: research/cb3d-20261213/native/refs/1587_complete_physical_affine_orbits_including_all_singular_placements_and_high_frequency_v2.md
[V1587]: research/cb3d-20261213/workspace/all-affine-copies-of-a-physical-template-and-recovery-of-singular-planar-limits-review-02/verification.json
[R107]: research/cb3d-20261213/native/refs/107_nested_relative_phase_turn_author.md
[V107]: research/cb3d-20261213/workspace/nested-phase-turn-review-01/verification.json
[R109]: research/cb3d-20261213/native/refs/109_all_chambers_relative_phase_multiplicity_author.md
[V109]: research/cb3d-20261213/workspace/chamber-phase-multiplicity-review-01/verification.json
[R1263]: research/cb3d-20261213/native/refs/1263_complete_nested_volume_filling_phase_and_single_column_area_review_packet.md
[V1263]: research/cb3d-20261213/workspace/full-nested-filling-signed-column-area-and-strict-phase-turn-review-01/verification.json
[R1267]: research/cb3d-20261213/native/refs/1267_what_the_fixed_frequency_archive_already_proves_and_why_to_leave_the_phase_count_route.md
[R1271]: research/cb3d-20261213/native/refs/1271_the_exact_filling_phase_count_is_automatic_from_the_shell_spectrum_at_fixed_frequency_v2.md
[V1271]: research/cb3d-20261213/workspace/fixed-k-exact-all-positive-profile-passage-count-from-the-shell-spectrum-review-02/verification.json
[R1240]: research/cb3d-20261213/native/refs/1240_complete_bounded_data_angular_pencil_review_packet.md
[V1240]: research/cb3d-20261213/workspace/bounded-data-complete-angular-collision-pencil-review-01/verification.json
[R35]: research/cb3d-20261213/native/refs/35_true_toroidal_sector_energy.md
[V35]: research/cb3d-20261213/workspace/energy-review-01/verification.json
[R348]: research/cb3d-20261213/native/refs/348_finite_strict_nesting_v2.md
[V348]: research/cb3d-20261213/workspace/strict-nested-finite-observations-review-01/verification.json
[R519]: research/cb3d-20261213/native/refs/519_fixed_sphere_resonant_asymmetric_inner_balls.md
[V519]: research/cb3d-20261213/workspace/fixed-sphere-resonant-asymmetric-inner-balls-review-01/verification.json
[R1211]: research/cb3d-20261213/native/refs/1211_physical_doublet_and_finite_exact_samples_complete_review_packet_v2.md
[V1211]: research/cb3d-20261213/workspace/exact-finite-original-data-with-an-independently-driven-double-shell-mode-review-02/verification.json
[R1213]: research/cb3d-20261213/native/refs/1213_fixed_ball_uniformly_driven_doublet_complete_review_packet.md
[V1213]: research/cb3d-20261213/workspace/complete-fixed-sphere-column-and-uniformly-driven-exact-doublet-review-01/verification.json
[R926]: research/cb3d-20261213/native/refs/926_closed_walls_near_a_fixed_width_plane_reflection.md
[V926]: research/cb3d-20261213/workspace/exact-dipole-two-walls-fixed-plane-reflection-limit-review-01/verification.json
[R1063]: research/cb3d-20261213/native/refs/1063_two_relative_scattering_channels_forbid_complementary_phase_walls_at_macroscopic_separation.md
[V1063]: research/cb3d-20261213/workspace/two-resonant-angular-tests-macroscopic-nested-walls-review-01/verification.json
[R1081]: research/cb3d-20261213/native/refs/1081_one_prescribed_plane_admits_at_most_one_complete_spherical_real_phase_wall_v2.md
[V1081]: research/cb3d-20261213/workspace/at-most-one-spherical-real-phase-wall-for-any-true-source-review-02/verification.json
[R269]: research/cb3d-20261213/native/refs/269_hard_satellite_author.md
[V269]: research/cb3d-20261213/workspace/hard-satellite-removal-review-01/verification.json
[R300]: research/cb3d-20261213/native/refs/300_isolated_module_resonances_author.md
[V300]: research/cb3d-20261213/workspace/isolated-module-resonances-review-01/verification.json
[R410]: research/cb3d-20261213/native/refs/410_two_trapped_states_for_nonanalytic_wall_imitation.md
[V410]: research/cb3d-20261213/workspace/two-traps-nonanalytic-wall-review-01-resumed07/verification.json
[R989]: research/cb3d-20261213/native/refs/989_one_sided_room_opening_at_exact_multi_resonance.md
[V989]: research/cb3d-20261213/workspace/one-sided-room-cluster-physical-real-resolvent-and-match-exclusion-review-01/verification.json
[R1164]: research/cb3d-20261213/native/refs/1164_frequency_splitting_and_unavoidable_radiation_of_an_exact_pure_plane_shell.md
[V1164]: research/cb3d-20261213/workspace/spectral-poles-linewidth-and-prescribed-plane-matched-shell-review-01/verification.json
[R1178]: research/cb3d-20261213/native/refs/1178_one_aperture_array_for_all_selected_spherical_dirichlet_levels_and_every_plane.md
[V1178]: research/cb3d-20261213/workspace/all-spherical-dirichlet-levels-uniform-one-plane-original-shells-review-01/verification.json
[R1025]: research/cb3d-20261213/native/refs/1025_2026_12_03_a_single_shrinking_hard_port_realizes_every_rank_one_phase_at_the_prescribed_plane_review_packet_v2.md
[V1025]: research/cb3d-20261213/workspace/true-rank-one-exterior-phase-circle-same-fixed-plane-port-review-02/native-verification.json
[R1029]: research/cb3d-20261213/native/refs/1029_2026_12_03_distributed_small_apertures_force_positive_measure_and_identifiable_one_plane_resonance_review_packet_v2.md
[V1029]: research/cb3d-20261213/workspace/distributed-hard-ports-positive-source-measure-and-recovery-review-03/verification.json
[R859]: research/cb3d-20261213/native/refs/859_true_phase_rank_and_symmetry.md
[V859]: research/cb3d-20261213/workspace/physical-local-phase-rank-free-boundary-rigidity-review-01/verification.json
[R895]: research/cb3d-20261213/native/refs/895_physical_coordinate_sheet_intensity_result.md
[V895]: research/cb3d-20261213/workspace/arbitrary-true-enclosing-wall-normal-intensity-infinite-rank-review-03/verification.json
[R1697]: research/cb3d-20261213/native/refs/1697_a_signed_vortex_test_and_arbitrarily_many_strict_reversals_in_one_identifiable_axial_solid_v2.md
[V1697]: research/cb3d-20261213/workspace/signed-meridian-current-test-and-annular-window-reversals-full-review-02/verification.json
[P238]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6509
[R123]: research/cb3d-20261213/native/refs/123_fermat_source_core_revised_author.md
[V123]: research/cb3d-20261213/workspace/fermat-source-core-review-02/verification.json
[R167]: research/cb3d-20261213/native/refs/167_nonisotropic_algebraic_ends_source_author.md
[V167]: research/cb3d-20261213/workspace/nonisotropic-algebraic-ends-review-01/verification.json
[R289]: research/cb3d-20261213/native/refs/289_entire_line_spectrum_author.md
[V289]: research/cb3d-20261213/workspace/entire-line-prolate-threshold-review-01/verification.json
[R317]: research/cb3d-20261213/native/refs/317_focal_disk_blocking.md
[V317]: research/cb3d-20261213/workspace/ellipsoid-focus-blocking-review-01/verification.json
[R647]: research/cb3d-20261213/native/refs/647_analytic_collar_revised.md
[V647]: research/cb3d-20261213/workspace/analytic-wall-uniform-equivalent-source-collar-review-02/verification.json
[R1123]: research/cb3d-20261213/native/refs/1123_zero_length_equivalent_sources_and_the_intrinsic_finite_singularities_of_an_algebraic_wall_datum.md
[V1123]: research/cb3d-20261213/workspace/zero-length-arbitrary-carriers-equivalent-to-finite-isolated-punctures-review-01/verification.json
[R1149]: research/cb3d-20261213/native/refs/1149_quantitative_one_column_uniqueness_near_an_elliptical_screen_without_a_realizer_prior.md
[V1149]: research/cb3d-20261213/workspace/elliptical-screen-one-column-quantitative-ambiguity-cost-review-01/verification.json
[R274]: research/cb3d-20261213/native/refs/274_hidden_gluing_v2_author.md
[V274]: research/cb3d-20261213/workspace/hidden-branch-gluing-review-02/verification.json
[R1671]: research/cb3d-20261213/native/refs/1671_a_single_test_solid_with_one_tunnel_per_hidden_chamber_recovers_the_exact_physical_branch_agreements.md
[V1671]: research/cb3d-20261213/workspace/an-explicit-genus-one-boundary-source-operator-for-the-rank-of-true-hidden-branches-review-01/verification.json
[R1952]: research/cb3d-20261213/native/refs/1952_analyticity_along_the_curves_of_physical_conormal_matches_by_fixed_covector_variation.md
[V1952]: research/cb3d-20261213/workspace/analytic-leaves-and-both-shape-derivative-cancellations-entire-proof-review-01/verification.json
[R1979]: research/cb3d-20261213/native/refs/1979_a_single_area_integral_of_oriented_link_fluxes_determines_the_entire_component.md
[V1979]: research/cb3d-20261213/workspace/area-integral-and-singular-indicial-recovery-in-arbitrary-physical-components-full-proof-review-01/verification.json
[R1950]: research/cb3d-20261213/native/refs/1950_comparison_20261213_elliptic_section_and_transport_on_real_matching_leaves.md
[R1982]: research/cb3d-20261213/native/refs/1982_comparison_20261213_real_matching_leaves_hidden_fluxes_and_two_root_branching.md
[R1997]: research/cb3d-20261213/native/refs/1997_comparison_20261213_branching_signed_configurations_rim_filters_and_physical_index.md
[R1772]: research/cb3d-20261213/native/refs/1772_analytic_removal_at_two_contacts_anywhere_outside_the_focal_disk_of_a_spherical_core.md
[V1772]: research/cb3d-20261213/workspace/analytic-two-root-spherical-core-transfer-kelvin-wkb-entire-ordinary-range-review-01/verification.json
[R1801]: research/cb3d-20261213/native/refs/1801_two_real_walls_force_an_analytic_timelike_patch_at_the_rotated_sphere_by_transfer_between_frames.md
[V1801]: research/cb3d-20261213/workspace/timelike-analytic-patch-transfer-of-simultaneous-exits-entire-chain-review-01/verification.json
[R1825]: research/cb3d-20261213/native/refs/1825_all_jordan_types_and_every_corner_order_for_a_pair_of_inverse_quadrics.md
[V1825]: research/cb3d-20261213/workspace/all-spectra-seam-identity-and-real-rigidity-for-inverse-quadrics-review-01/verification.json
[R1889]: research/cb3d-20261213/native/refs/1889_two_independent_roots_on_a_complex_characteristic_line_with_an_unrestricted_third_variable.md
[V1889]: research/cb3d-20261213/workspace/complex-null-line-eikonal-edge-with-a-free-third-variable-two-root-removal-proof-review-01/verification.json
[R1923]: research/cb3d-20261213/native/refs/1923_single_prescribed_plane_equatorial_rigidity_without_any_symmetry_of_the_core_by_complex_sphere_sections.md
[V1923]: research/cb3d-20261213/workspace/equator-preserving-conformal-slices-stationary-germs-and-analytic-cycle-multiplicity-full-proof-review-01/verification.json
[R2007]: research/cb3d-20261213/native/refs/2007_a_single_transverse_null_line_and_localized_harmonic_control_at_an_isolated_source.md
[V2007]: research/cb3d-20261213/workspace/one-radial-null-line-localized-binary-estimate-and-arbitrary-small-source-ball-full-proof-review-01/verification.json
[R2032]: research/cb3d-20261213/native/refs/2032_comparison_20261213_critical_angular_cost_algebraic_ends_and_null_trace.md
[P465]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L18653
[P509]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L20721
[P513]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L20951
[R464]: research/cb3d-20261213/native/refs/464_transverse_support_pressure_and_resonances.md
[V464]: research/cb3d-20261213/workspace/transverse-analytic-cap-resonance-review-02/verification.json
[R479]: research/cb3d-20261213/native/refs/479_upstream_support_all_fixed_pairs.md
[V479]: research/cb3d-20261213/workspace/all-fixed-pairs-upstream-resonance-review-01/verification.json
[R492]: research/cb3d-20261213/native/refs/492_exponential_aperture_and_array.md
[V492]: research/cb3d-20261213/workspace/exponential-aperture-finite-array-separation-review-01/verification.json
[R1051]: research/cb3d-20261213/native/refs/1051_upstream_analytic_outline_excludes_polynomially_bounded_high_frequency_collisions_v2.md
[V1051]: research/cb3d-20261213/workspace/analytic-upstream-outline-all-smooth-high-frequency-pairs-review-02/verification.json
[R2144]: research/cb3d-20261213/native/refs/2144_one_front_graph_suffices_for_nonconvex_competitors_at_large_frequencies.md
[V2144]: research/cb3d-20261213/workspace/one-graph-pressure-flux-via-two-finite-plane-transforms-no-convexity-of-rival-review-01/verification.json
[R2211]: research/cb3d-20261213/native/refs/2211_exponential_energy_on_each_intermediate_band_for_convex_collisions_and_one_cap_rivals.md
[V2211]: research/cb3d-20261213/workspace/exponential-necessity-each-band-by-positive-stress-and-ray-localization-review-01/verification.json
[R2223]: research/cb3d-20261213/native/refs/2223_two_exponentially_strong_real_quadratures_and_two_resonances_from_one_good_transverse_support.md
[V2223]: research/cb3d-20261213/workspace/one-good-transverse-support-real-polarization-and-two-resonances-review-01/verification.json
[R2227]: research/cb3d-20261213/native/refs/2227_every_smooth_compact_family_forces_two_exponential_modes_and_two_resonances.md
[V2227]: research/cb3d-20261213/workspace/two-exponential-modes-and-resonances-in-arbitrary-smooth-compact-families-review-01/verification.json
[R2229]: research/cb3d-20261213/native/refs/2229_comparison_20261213_pressure_transfer_shortest_reflection_and_real_quadratures.md
[R2269]: research/cb3d-20261213/native/refs/2269_matching_of_illuminated_supports_at_two_arbitrary_C1_limits_by_local_ray_flux_v2.md
[V2269]: research/cb3d-20261213/workspace/arbitrary-C1-support-identification-by-local-ray-flux-and-area-review-02/verification.json
[R1416]: research/cb3d-20261213/native/refs/1416_complete_meridian_zero_graph_and_one_mode_filled_limit_recovery.md
[V1416]: research/cb3d-20261213/workspace/meridian-common-zero-graph-and-one-mode-geometric-limits-review-01/verification.json
[R1724]: research/cb3d-20261213/native/refs/1724_coprime_on_the_full_complex_meridian_product_by_separation_at_infinity_and_two_root_evolution.md
[V1724]: research/cb3d-20261213/workspace/full-complex-meridian-coprimality-two-roots-and-hard-core-full-review-01/verification.json
[R1747]: research/cb3d-20261213/native/refs/1747_exact_complex_zero_curves_and_all_frequency_uniqueness_for_embedded_annuli_of_both_rotational_topologies.md
[V1747]: research/cb3d-20261213/workspace/all-embedded-analytic-annuli-torus-and-axis-regular-abel-inversion-full-review-01/verification.json
[R1760]: research/cb3d-20261213/native/refs/1760_comparison_20261212_meridian_annulus_polar_inversion_compact_slices_and_three_dimensional_moments.md
[R1883]: research/cb3d-20261213/native/refs/1883_uniqueness_at_a_natural_toroidal_axial_core_by_brownian_exit_charge_and_analytic_path_rigidity_v2.md
[V1883]: research/cb3d-20261213/workspace/natural-toroidal-core-regular-almost-everywhere-analytic-brownian-transport-full-proof-review-02/verification.json
[R1891]: research/cb3d-20261213/native/refs/1891_comparison_20261212_two_natural_axial_topologies_and_transverse_null_lines.md
[R2246]: research/cb3d-20261213/native/refs/2246_radial_count_or_nearly_linear_escape_on_every_pencil_for_general_punctured_columns.md
[V2246]: research/cb3d-20261213/workspace/radial-moments-or-maximal-logarithmic-escape-on-each-pencil-review-01/verification.json
[R2253]: research/cb3d-20261213/native/refs/2253_radial_envelope_dichotomy_on_pure_curves_at_an_axial_puncture_v2.md
[V2253]: research/cb3d-20261213/workspace/radial-envelope-dichotomy-pure-one-dimensional-components-at-axial-puncture-review-02/verification.json
[R2272]: research/cb3d-20261213/native/refs/2272_ordinary_contacts_alone_control_all_excess_volumes_at_an_axial_natural_core.md
[V2272]: research/cb3d-20261213/workspace/ordinary-contact-area-domination-and-sharp-volume-packing-at-a-smooth-axial-core-review-01/verification.json
[R2277]: research/cb3d-20261213/native/refs/2277_boundedness_of_all_common_meridian_curves_without_an_analytic_or_natural_edge.md
[V2277]: research/cb3d-20261213/workspace/no-unbounded-common-curve-on-the-entire-meridian-product-ordinary-shadow-review-01/verification.json
[R2296]: research/cb3d-20261213/native/refs/2296_reconstruction_of_the_whole_simultaneous_meridian_divisor_from_the_two_ordinary_edges.md
[V2296]: research/cb3d-20261213/workspace/green-recovery-and-reciprocity-without-joint-edge-loss-meridian-review-01/verification.json
[R2293]: research/cb3d-20261213/native/refs/2293_no_escape_of_common_curves_in_arbitrary_nonnormal_plane_products_by_polynomial_image_limits_v2.md
[V2293]: research/cb3d-20261213/workspace/simultaneous-plane-curve-escape-for-arbitrary-nonrotational-data-polynomial-images-review-02/verification.json
[R2300]: research/cb3d-20261213/native/refs/2300_confinement_of_full_complex_common_hypersurfaces_to_the_grazing_outline_at_infinity_v2.md
[V2300]: research/cb3d-20261213/workspace/whole-complex-continuation-infinity-separation-at-convex-cores-review-02/verification.json
[R2288]: research/cb3d-20261213/native/refs/2288_comparison_20261213_illuminated_supports_ordinary_volume_and_escape_at_infinity.md
[R2310]: research/cb3d-20261213/native/refs/2310_transport_of_the_borel_singularity_of_an_axial_common_sheet_over_a_projection_hole.md
[V2310]: research/cb3d-20261213/workspace/axial-borel-propagation-and-leading-slope-on-an-unramified-scaled-sheet-review-01/verification.json
[R2312]: research/cb3d-20261213/native/refs/2312_axial_escape_transport_after_arbitrary_puiseux_ramification_and_finite_transverse_centers.md
[V2312]: research/cb3d-20261213/workspace/puiseux-axial-escape-transport-and-finite-centers-review-01/verification.json
[R2317]: research/cb3d-20261213/native/refs/2317_opposite_laguerre_obstructions_to_a_common_axial_center_at_a_finite_pole_with_logarithmic_tail.md
[V2317]: research/cb3d-20261213/workspace/opposite-laguerre-and-finite-center-singularities-review-01/verification.json
[R2324]: research/cb3d-20261213/native/refs/2324_one_global_axis_detected_by_the_measured_column_for_all_nonzero_axial_escape_centers.md
[V2324]: research/cb3d-20261213/workspace/one-center-measured-azimuthal-minimal-type-from-axial-puiseux-escape-review-01/verification.json
[R2327]: research/cb3d-20261213/native/refs/2327_at_most_one_zero_in_growing_vertical_tubes_along_some_fibers_of_every_sublinear_axial_graph.md
[V2327]: research/cb3d-20261213/workspace/sublinear-axial-graph-simple-isolation-by-a-normal-family-at-maximizers-review-01/verification.json
[R955]: research/cb3d-20261213/native/refs/955_inner_wall_doublet_descent.md
[V955]: research/cb3d-20261213/workspace/true-doublet-shape-descent-and-six-moment-control-review-02/verification.json
[R28]: research/cb3d-20261213/native/refs/28_Pharos_pure_atomic_regularization.md
[R199]: research/cb3d-20261213/native/refs/199_point_core_ruling_zero_curves_corrected_author.md
[V199]: research/cb3d-20261213/workspace/point-core-ruling-escape-review-02/verification.json
[R196]: research/cb3d-20261213/native/refs/196_point_core_sublinear_ruling_escape_author.md
[V196]: research/cb3d-20261213/workspace/point-core-ruling-escape-review-01/verification.json
[R351]: research/cb3d-20261213/native/refs/351_hard_feedback_pole_distance.md
[V351]: research/cb3d-20261213/workspace/bounded-hard-feedback-resonance-review-01/verification.json
[R379]: research/cb3d-20261213/native/refs/379_feedback_pole_v2.md
[V379]: research/cb3d-20261213/workspace/bounded-hard-feedback-resonance-review-02/verification.json
[R518]: research/cb3d-20261213/native/refs/518_four_fixed_receivers_full_norm.md
[V518]: research/cb3d-20261213/workspace/four-fixed-receivers-full-and-near-field-review-01/verification.json
[R796]: research/cb3d-20261213/native/refs/796_axis_touching_sector_controls_submission.md
[V796]: research/cb3d-20261213/workspace/axis-touching-analytic-profiles-all-single-planes-review-01/verification.json
[R1268]: research/cb3d-20261213/native/refs/1268_the_exact_filling_phase_count_is_automatic_from_the_shell_spectrum_at_fixed_frequency.md
[V1268]: research/cb3d-20261213/workspace/fixed-k-exact-all-positive-profile-passage-count-from-the-shell-spectrum-review-01/verification.json
[R1463]: research/cb3d-20261213/native/refs/1463_complete_cubic_pure_plane_obstruction_and_invisible_phases_on_the_actual_axial_doublet.md
[V1463]: research/cb3d-20261213/workspace/true-doublet-pure-plane-cubic-test-and-meridian-pole-review-01/verification.json
[R1468]: research/cb3d-20261213/native/refs/1468_complete_cubic_pure_plane_obstruction_and_invisible_phases_on_the_actual_axial_doublet_v2.md
[V1468]: research/cb3d-20261213/workspace/true-doublet-pure-plane-cubic-test-and-meridian-pole-review-02/verification.json
[R1691]: research/cb3d-20261213/native/refs/1691_a_signed_vortex_test_and_arbitrarily_many_strict_reversals_in_one_identifiable_axial_solid.md
[V1691]: research/cb3d-20261213/workspace/signed-meridian-current-test-and-annular-window-reversals-full-review-01/verification.json
[R2034]: research/cb3d-20261213/native/refs/2034_sectorial_null_asymptotics_and_the_two_sign_stationary_test_at_a_wall_vertex.md
[V2034]: research/cb3d-20261213/workspace/weighted-pointwise-null-asymptotics-and-exact-two-sign-vertex-saddle-test-review-01/verification.json
[R2064]: research/cb3d-20261213/native/refs/2064_integer_order_and_concentrated_large_roots_at_maximal_null_growth.md
[V2064]: research/cb3d-20261213/workspace/quantization-of-the-order-of-a-punctured-physical-field-by-moving-fibre-traces-review-01/verification.json
[R2042]: research/cb3d-20261213/native/refs/2042_sectorial_null_asymptotics_and_the_two_sign_stationary_test_at_a_wall_vertex_v2.md
[R2070]: research/cb3d-20261213/native/refs/2070_integer_order_and_concentrated_large_roots_at_maximal_null_growth_v2.md
[R2243]: research/cb3d-20261213/native/refs/2243_radial_envelope_dichotomy_at_an_axial_physical_puncture_with_no_growth_assumption.md
[V2243]: research/cb3d-20261213/workspace/one-meridian-radial-envelope-for-arbitrary-order-punctured-physical-columns-review-01/verification.json
[R2258]: research/cb3d-20261213/native/refs/2258_matching_of_illuminated_supports_at_two_arbitrary_C1_limits_by_local_ray_flux.md
[V2258]: research/cb3d-20261213/workspace/arbitrary-C1-support-identification-by-local-ray-flux-and-area-review-01/verification.json
[R2283]: research/cb3d-20261213/native/refs/2283_no_escape_of_common_curves_in_arbitrary_nonnormal_plane_products_by_polynomial_image_limits.md
[V2283]: research/cb3d-20261213/workspace/simultaneous-plane-curve-escape-for-arbitrary-nonrotational-data-polynomial-images-review-01/verification.json
[R2285]: research/cb3d-20261213/native/refs/2285_confinement_of_full_complex_common_hypersurfaces_to_the_grazing_outline_at_infinity.md
[V2285]: research/cb3d-20261213/workspace/whole-complex-continuation-infinity-separation-at-convex-cores-review-01/verification.json
[R1000]: research/cb3d-20261213/native/refs/1000_2026_12_03_quadratic_two_phase_rigidity_at_an_exact_inner_shape_endpoint_v3.md
[S404]: research/cb3d-20261213/native/blueprint.md
[P8a]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L299
[P8b]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L324
[P13a]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L580
[P8]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L238
[P24]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L890
[P25]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L904
[P38]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L1273
[P39]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L1287
[P53]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L1749
[P54]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L1784
[P70]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2229
[P71]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2258
[P82]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2544
[P94]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2875
[P95]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L2897
[P107]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L3229
[P126]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L3716
[P127]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L3743
[P141]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4066
[P142]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4082
[P159]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4495
[P160]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4529
[P178]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4935
[P179]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L4968
[P197]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L5358
[P198]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L5377
[P213]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L5748
[P214]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L5767
[P229]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6241
[P230]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6290
[P239]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L6542
[P255]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L7353
[P256]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L7397
[P269]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L8222
[P270]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L8291
[P285]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L9176
[P286]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L9209
[P297]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L9873
[P298]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L9921
[P313]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L10779
[P314]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L10828
[P330]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L11535
[P331]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L11580
[P343]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L12179
[P344]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L12225
[P350]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L12564
[P351]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L12603
[P363]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L13360
[P364]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L13397
[P378]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L14225
[P379]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L14255
[P385]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L14543
[P386]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L14598
[P398]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L15128
[P399]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L15163
[P409]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L15728
[P410]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L15774
[P427]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L16584
[P428]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L16618
[P439]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L17249
[P440]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L17275
[P451]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L17944
[P452]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L17994
[P460]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L18426
[P461]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L18478
[P470]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L18835
[P471]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L18868
[P490]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L19831
[P491]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L19877
[P502]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L20322
[P503]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L20378
[P508]: https://github.com/ddd99-debug/single-far-field-root/blob/c178985242cc781e5b72cb79bdd325b642d9e696/research/cb3d-20261213/native/blueprint.md#L20662
[S477]: research/cb3d-20261213/index/FILES.csv
[S478]: research/cb3d-20261213/index/REFERENCES.csv
[S479]: research/cb3d-20261213/index/EXTERNAL.md
[S480]: research/cb3d-20261213/index/correct.csv
[S481]: research/cb3d-20261213/index/wrong.csv
[S482]: research/cb3d-20261213/index/NO_FINAL_RECEIPT.csv
[S483]: research/cb3d-20261213/index/RETRIES.csv
[S484]: research/cb3d-20261213/workspace/STATE.md
[R1481]: research/cb3d-20261213/native/refs/1481_literature_check_20261210_single_incidence_equivalent_media_and_original_quantifiers.md
[R1829]: research/cb3d-20261213/native/refs/1829_comparison_20261212_analytic_recovery_spherical_core_general_contacts_and_inverse_quadrics.md
[R1863]: research/cb3d-20261213/native/refs/1863_comparison_20261212_ordinary_exit_rim_tests_and_persistent_characteristic_arcs.md
[R1921]: research/cb3d-20261213/native/refs/1921_comparison_20261213_free_azimuth_and_coaxial_cores_through_1920.md
[R2074]: research/cb3d-20261213/native/refs/2074_comparison_20261213_all_degrees_at_a_puncture_transformed_powers_and_order_gap.md
[R2124]: research/cb3d-20261213/native/refs/2124_comparison_20261213_incident_parameters_real_paths_and_null_curve_contacts.md
[R2160]: research/cb3d-20261213/native/refs/2160_comparison_20261213_convex_and_nonconvex_caps_joint_curve_and_phase.md
[R2204]: research/cb3d-20261213/native/refs/2204_comparison_20261213_collar_of_centers_high_characters_and_narrow_passages.md
[R2248]: research/cb3d-20261213/native/refs/2248_comparison_20261213_winning_branches_transcendental_directions_and_radial_projections.md
[S494]: research/cb3d-20261213/native/recovery/proof_steps.jsonl
[S495]: research/cb3d-20261213/native/recovery/events.jsonl
[S496]: research/cb3d-20261213/native/recovery/README.md
[S497]: research/cb3d-20261213/native/memory
[S498]: research/cb3d-20261213/workspace/resume-20261129-research.json
[S499]: research/cb3d-20261213/workspace/pause-20261213-1415.md
[S500]: research/cb3d-20261213/workspace/native-round27y-vertical-isolation-verdict-and-operator-pause.json
