**两壁非局部反射的复合：完整源历史、可用范围与本轮零探针结论**

2026-10-21 · sub2 · bounded PRIMARY mechanism screen。执行 `tasks/helper_two_wall_nonlocal_reflection_20261021.md`；同一 native home，无新增 actor、proof gate 或路线分配。本文是咨询性推导与文献适用性分析，不是新接受事实。

**结论。** 保留 Savina 的整个积分后，两次反射确实能组成一个精确的、逐路径／逐分支的延拓算子；它没有自动产生同一原单位平面波的额外不相容关系。本轮把复合留下的两个积分、写回同一输入后的迭代积分、以及完整原源行明确列出。关键代数检查是：两次反射的缺陷行恰是两条原反射缺陷行的组合，不能把这条组合本身当作新的独立源约束。

原题入口还有一项更早的限制：严格嵌套假想对的外壁在内场真流体中，已有解析／common-germ 结论可用；内物理壁仅为完整 C-infinity 壁，不能无条件在它上面启动第二个解析反射器。即便额外给两壁解析，完整环带上的可达分支、源历史与回返条件仍须另证。所读 primary 没有为这些一般原对象交付一个新估计或不相消系数。

**交回 main 的新 first-probe 数为零。** 保留以下条件工具及明确重访条件，不自动重派“再算一个反射公式／再证局部解析性”。这不是放弃所有反射方法，也不是原目标不成立的判断。

**1. 本轮真正使用的原入口。**

固定 PROBLEM 的 k、d 和系数一的 `p=exp(ik d.x)` 全部保留。严格嵌套时记内材料为 D、内壁为 Gamma，真外域为 G，外完整零壁为 Gamma-plus；U 是内障碍的同一个实际总场。

取材料到流体法向，`q=partial_nu U`，正弧长 ds。本报告的散射归一化始终是
\[
 \Phi_k(x-a)=\frac i4H_0^{(1)}(k|x-a|),\qquad
 (\Delta+k^2)\Phi_k=-\delta_a,
 \qquad U=p-\int_\Gamma\Phi_k(x-a)q(a)\,ds_a.       \tag{1}
\]
只有 `s=U-p` 满足出射条件。与历史的换算为
\[
 F^{(2)}=\frac{e^{i\pi/4}}{\sqrt{8\pi k}}F_{\rm old},
 \qquad F_{\rm old}(\theta)=-\int_\Gamma e^{-ik\theta\cdot a}q(a)\,ds_a.
                                                               \tag{2}
\]

本轮 fresh `fact_get` 实读以下完整陈述，未重读其证明；快照保存在 [reading_inputs/two_wall_reflection](../../subagents/sub2/reading_inputs/two_wall_reflection)：

| 原生接受 | 本文沿用的准确内容；没有升级的内容 |
|---|---|
| `62d3bf00a06845a8` | 任意原假想不同同数据对可选一个实际暴露解析零弧，进入同一完整源、原 determinant component／S、原盘／mu、真实 sheet 和完整两相源式；并有零奇异坐标对数损失及两面正 Mixed 质量。它不使另一整壁均处于选定 G，也不提供跨两整壁的反射链。 |
| `45afb76ace565c1e` | 已匹配的同一实际 source-normalization interface 上，原盘两坐标 Herglotz 测度的奇异部分均为零；不含端点半阶矩、proper 坐标投影、有限 sheets 或原目标结论。 |
| `d485c004149d13c6` | 有限、正、对跖对称多平面波产生非零**实**整个 Helmholtz 场及多个完整解析零 Jordan 环，且对应散射为零。它反检验 source-blind 的两壁排除，不是单个复单位平面波的反例。 |

R001–R017 按任务要求保留高可信历史的原范围。R013 的完整外零壁解析、common-germ rigidity 与有限实际候选不重新证明；有限候选和局部重合唯一性不提供两候选之间的延拓路径。一般非嵌套问题仍用 R001 的完整比较单元和隐藏流体，未把无穷公共外域的 Rellich 相等搬入隐藏分量。本文没有将原目标缩为严格嵌套问题。

**2. Primary 公式到底交付了什么。**

主来源是 [Savina, arXiv:1009.1262v1](https://arxiv.org/abs/1009.1262v1)，对应 Trans. AMS 364 (2012), 2443–2460，DOI [10.1090/S0002-9947-2012-05462-6](https://doi.org/10.1090/S0002-9947-2012-05462-6)。复用项目既存 PDF/txt，没有重新下载。此次重读全文 25 页，重点为 Thm 3.1、Lemma 4.1、§§4.2–4.5 的构造／变形／“in the large”段和 §5。

对一条非奇异实解析零弧 Gamma-j，选定 Schwarz 分支 `w=S_j(z)`、其局部逆以及实反射 `R_j(z)=overline(S_j(z))`。这里的几何反射不同于原两相源的交换共轭 involution。对目标点 P，令
\[
 K_j(P;X)=V_{j,1}(P;X)-V_{j,2}(P;X),
\]
两个 V 解原文规定的 Cauchy–Goursat 问题：满足 Helmholtz 方程，在复化 Gamma-j 上同取 Riemann 核
\[
 J_0\!\left(k\sqrt{(z-z_P)(w-w_P)}\right),
\]
在各自指定的反射特征线上取 1。这个 J0 组合是整个函数，不需在零点另选平方根。固定原文的路径方向与起点，定义
\[
 \begin{split}
 \mathcal N_j f(P)&=\frac1{2i}\int_{\gamma_{j,P}}
       \omega[f,K_j(P;\cdot)],\\
 \omega[f,K]&=(fK_x-Kf_x)\,dy-(fK_y-Kf_y)\,dx,
 \quad\gamma_{j,P}:\Gamma_j\longrightarrow R_jP .
 \end{split}                                                     \tag{3}
\]
Thm 3.1 对总场给
\[
             U(P)=-U(R_jP)+\mathcal N_jU(P).             \tag{4}
\]

此处关键是适用域，而不是将公式中的积分称为“小误差”：

- §4.2 的系数递推及 Volterra 方程先在 Gamma-j 的复邻域收敛。§4.4 明确要求 P 足够近，使两特征交点落在复化曲线上同一个连通、可单叶投影的域内；随后变形必须始终合法。
- §4.3 的两条对数具有不同系数。§4.5 式 (4.32)–(4.38) 把它们的增量化为 (3)，并以 Goursat 解继续；“in the large”保留 Schwarz 分支与其奇性，不是“对原 G 中任意点、任意两壁均有一个无奇点全局反射域”。
- 在一个合法单值图上，`d omega=0`，且对零壁总场有 `omega|Gamma-j=0`。所以可作相应同伦变形并移动壁上起点。全局改变路径时须同步继续核与场，并计入周期；不能仅以局部闭形式推出所有闭路积分为零。
- 原文 §3 的精确入口用了 **algebraic curve**，引言、局部构造和结论用了 real-analytic curve。本文只把局部构造用于所需非奇异解析弧；不借 §4.5 为一般解析壁宣称代数性、有限分支数或整平面继续。

Savina §2 的辅助 fundamental solution 不是本项目 outgoing Hankel 核。其式 (2.22) 是
\[
 G_{\rm aux}(r)=\frac{\gamma_E+\log(k/2)}{2\pi}J_0(kr)-\frac14Y_0(kr),
 \quad
 \Phi_k-G_{\rm aux}=
 \left[\frac i4-\frac{\gamma_E+\log(k/2)}{2\pi}\right]J_0(kr).       \tag{5}
\]
这项整个齐次差不能在实际源归一化里删去；原 E-k 正则项已包含它。反射推导允许选辅助核，不意味着实际散射场换成这个非出射核的层势。

§5 的点对点例外可用来定位普遍反射律的范围，不能由其中简短的“积分非零”讨论推断每个特殊实际 U、每个点的积分必非零；本报告既未假定它总零，也未假定它处处非零。

另新读 [Savina–Sternin–Shatalov, *On the reflection law for the Helmholtz equation*](https://people.ohio.edu/savin/S92doc.pdf)，Soviet Math. Dokl. 45 (1992), 42–45，作者站正式扫描版（版面版权 1993）。四页全文实读。其 §2 为便于全局表述明确另设 `U=R^2`、Gamma 代数；Thm 1 的同一积分及其后收敛／Volterra 说明没有取消这些条件，也没有给两壁复合的特殊 fixed-source 定理。完整承重推导本轮采用上面 25 页版本，不把这个四页公告当成更强的全局定理。

**3. 两次反射的精确组成及其信息量。**

本节是条件性算子记账推导。先另外给两条可用的解析零弧、相容分支和所有所需路径，使 (4) 可在相应邻域连续两次使用；导数、路径和核全部取自同一继续的 U。两个局部邻域不必天然重叠，故这里的“给定”是一项实质前件。

令 `C_j f=f circ R_j`，`E_j=-C_j+N_j`，`L_j=Id-E_j=Id+C_j-N_j`。取 `P_1=R_1P`，`P_2=R_2P_1`，直接代入得到
\[
 U(P)-U(P_2)=\mathcal N_1U(P)-\mathcal N_2U(P_1).        \tag{6}
\]
两个积分分别用自己的目标点、Goursat 核、路径和实际继续历史。另一条零壁上的点使 U(P)=0，并不使右边为零，因而没有得到 `U(P_2)=0`。

如果第二次所需的值／导数已经位于新继续区域，必须把完整数据再写回共同输入，不能仅代入反射点的值。算子展开为
\[
 E_1E_2=C_1C_2-C_1\mathcal N_2-\mathcal N_1C_2+
                  \mathcal N_1\mathcal N_2.              \tag{7}
\]
最后一项包含迭代积分；`N_1` 对 `N_2 f` 的导数还包含第二条路径端点和参数依赖的导数。不能将它换成两个固定核的数值乘积，也不能将几何 pullback 的各部分分别当成 Helmholtz 解。这里各项只作为同一已定义积分表达式的线性展开，方程性质属于完整 E-j 的作用。

精确的信息量检查是
\[
 \begin{split}
 \mathcal B_{12}
   &:={\rm Id}-C_1C_2-\mathcal N_1+C_1\mathcal N_2
      =L_1-C_1L_2,\\
 {m Id}-E_1E_2&=L_1+E_1L_2.                              \tag{8}
 \end{split}
\]
所以 (6) 与完整迭代固定关系都是两条原关系的组合。**这不排除从它们获得新的估计或延拓几何；但单独写出 fixed-point／monodromy 等式没有减少原两壁匹配困难。** 只有另证实际源的符号、范数、可达性或不相消性质，才会增加实质内容。

特别地，`point-to-compact-set` 中的 compact 是每次所用的一条紧路径，不是某个 Banach 空间上的紧算子结论。这里没有天然的公共不变函数空间、统一复邻域、紧嵌入或收缩界。原论文局部 Volterra 构造中的可解性也不等于两壁全局反射迭代的收敛性。

**4. 单位入射和全部实际源怎样进入同一复合。**

先在所有采样点／路径均处于同一个真外域、与 Gamma 正分离的有限图上，取 `B=B_12` 或 `B=Id-E_1E_2`。固定每一项使用的路径和分支后，由 (1) 得到精确仿射源行
\[
 \boxed{\quad Bp(P)=\int_\Gamma B[\Phi_k(\cdot-a)](P)q(a)\,ds_a.\quad} \tag{9}
\]
全部 q 和完整壁 Gamma 都留下了；没有自由换密度、有限模态替换或额外照射。有限紧图上的正分离才允许这里的微分／积分交换；若之后接近源壁或走向无穷，不能继承这一有限图论证而省掉跳跃或统一估计。

公式 (9) 不声称 p 和 s 分别满足齐次零壁反射。事实上 `p|Gamma-j` 与 `s|Gamma-j` 一般均非零，只是和为零；若使用非齐次反射，两个边界数据算子也必须保留并在相加时配对取消。即便直接按 (3) 线性展开，p 项、单层项也必须用**同一条固定路径和同一起点**：单独对这些非零壁输入移动起点，不能使用 `omega|Gamma-j=0`。

这说明原单位入射没有从组成公式中消失；它在 (9) 的左侧。所缺的是一个确实作用于原实际 q 的限制，排除右侧恰好补偿左侧。仅把两边命名为“入射缺陷”和“紧源余项”不能得出不相容。

跨源壁的继续还要加上完整历史。采用已读局部继续审计的同一记号，设正向源参数为 b(t)，
\[
 A_q(t;z,w)=\int_t^T J((z-b(s))(w-\bar b(s)))q(s)\,ds,
 \quad B_q=A_q(0;z,w)=-H(z,w).
\]
在已支付局部解析性的源弧、匹配 source cut 和实际整数 n 上，原 exterior germ 的继续是
\[
 \widetilde U_{q,n}
   =V^{ie}_{q,0}-\frac i2A_q(t(z);z,w)+\frac{in}{2}B_q(z,w).       \tag{10}
\]
`V^{ie}_{q,0}` 含原入射、完整 E-k 正则核、两个对数和参考源。短复杂参数段之外仍接完整实远弧。沿另一壁复合时，移动端点导数给 `-q`，另有弧核导数、图导数和整数／参考分支变化；这些都进入 (6)–(9) 的全源历史。

物理材料内的 `p-S_Gamma q=0` 是内部层势支，不能代替 (10)。同样，原完整伴随相须使用 `bar q`、`p^{-1}` 和 `E_k^c=E_k-iJ/2`；它不是新增的出射实验。未把一个反射内侧 germ 宣布为 outgoing，也未对它调用外域 Rellich。

**5. 闭路到底返回哪一层。**

在 `G x G*` 内使用原源表达
\[
 U=V-\frac{H\ell}{4\pi},\qquad
 e^\ell=(z-a_0)(w-\bar a_0).
\]
若一条合法继续闭路使 `ell` 增加 `2 pi i n`，而 V、H 返回，则
\[
                 \Delta U=-\frac{in}{2}H.                \tag{11}
\]
因此一个返回同一基底的反射字，若实际返回不同对数层，其累计非局部项必须与 (11) 配平；对于 (6) 的两步返回，右侧是 `in H/2`，而非凭基底闭合就设为零。若途中跨源面，则还要使用 (10) 的移动弧／匹配分支，不能只留一个 deck 整数。

真实物理环的坐标绕数为 `(1,-1)`，乘积对数增量为零；径向复环的 `(1,1)` 则给 `4 pi i` 和 `-iH`。在原 S 的 canonical lift 上，R 本已单值；若真的构造出同一 S 内总坐标绕数非零的闭路，已有 R002 周期机制就会给矛盾。**Savina 的复合没有交付这条访问路径。** 这与“反射核本身多值”是两个不同问题。

故仅沿完整外 oval 回到同一物理芽，不会自动闭合径向 cover 上的反射字，更不会证明全部 handle／end 周期为零。`45afb...` 的零奇异对数损失也没有这个拓扑含义。

**6. 最接近的全局 primary 候选及其真实前件。**

新筛读 [Assier–Shanin, arXiv:2008.10673v1](https://arxiv.org/abs/2008.10673v1)，正式刊 DOI [10.1098/rspa.2020.0681](https://doi.org/10.1098/rspa.2020.0681)。这是确实处理多次继续、完整 Green 历史和 monodromy 的二维来源，故值得定向查阅。

其 Thm 5.5 在已给的有限 M 张、有限 N 个分支点的 Sommerfeld 曲面上，把所有复延拓分支写为有限个 Green 积分的整数线性组合。证明以双八字／Pochhammer contours 留下整个场及正常导数，通过已给有限拓扑控制基的数量；并不是把全源积分消去。附录 A 的原散射入口要求直线边、Dirichlet／Neumann 条件、共线或共点的支撑线，以及有理 pi 倍角。正文 §2 还用 Meixner 条件、阻尼／limiting absorption 约定，并假定该面上解已知。

这些前件均不能从一般两条光滑闭壁、R013 有限候选或 R008 有限双坐标 log 界推出。文中 S 是给定实 Sommerfeld 面，不是本项目由两相源选择的 determinant normalization。其 `G=-i H_0^(1)/4` 配合该文的 Green 次序，等于本报告 `-Phi_k`；不能只复制核而漏掉 Green 符号。原文 Thm 4.1 自称给物理严密度层面的证明草图，Thm 4.2 省略正式证明；本轮不将该链作为待接受前提。保留“已有有限源延拓面时可将历史编码为有限 contour basis”的条件方法，不把取得有限面本身当作已完成。

Savina 2019 *From reflections to a uniform elliptic growth* 的出版社检索正文也定位到非齐次数据项及同一 Goursat 反射，未找到补齐原两壁的全局定理；此次未取得／逐页读其全文，不用它承担公式推导。1993 长文和 1995 piecewise-analytic continuation 文献只核到书目，不冒称已读。Lin–Hu 的既存作者稿本轮只重开反射式 (3.16) 的域与数据项、相关核奇性段；仍不把其外点源像点的非零对数系数移植给原平面波。Martin 的 generic 奇性也保持原限制。

**7. 与最近旧失败并排比较。**

| 旧输入／失败位置 | 本次复合明确增加的记账；未支付的箭头 |
|---|---|
| R005 C013：几何 pullback 不是齐次 Helmholtz；`(Delta+k^2)delta=k^2(J_phi-1)V`，完整 Green 体项和 crosscuts 保留。 | Savina 的 N-j 将同一问题装入精确 Helmholtz 延拓器；复合后的 (7) 仍有两交叉项和迭代项。改用精确反射器没有使非局部补偿消失。 |
| C010：局部 q 跳跃被移动弧端点、弧整圈增量和 mixed 分支共同补偿。 | (9)–(10) 在复合中仍保留这三类来源；(8) 显示未新增一条独立约束。未证明原配对的反号或非零余量。 |
| R002 椭圆：显式覆盖实际支付 ACCESS，非零总坐标周期随后被 canonical log 排除。 | (11) 给相同归一化的累计历史规则，但一般反射字的合法连接／回返尚未构造。普通分歧与几何候选奇点不能代付 ACCESS 或实际不相消。 |
| R007/R008：限定的原 mixed collar／局部继续和每个有限双坐标基底上的 log 界已付。 | 两个可用局部反射器仍需连接域；小弧继续不推出整壁解析、紧 accessible side、统一半径或无源面的全局迭代。没有重做这些已付结论。 |
| physical-oval 审计：紧物理 oval 与交换共轭不推出 dividing side、saturated fibers 或 proper 投影。 | `point-to-compact-set`、两次反射或抽象 double 也不供应这些性质；未换原 S、pi、mu。 |
| C093–C095：一般局部解析输入双壁逆、原单位平面下完整共同材料反馈、联合闭合均可成立于其原三维范围。 | (9) 必须保留实际全壁 q 的响应；没有用“固定入射”否认局部照射／非局部反馈自由。三维结果不当作二维反例，也未重开已关闭构造。 |

更直接的二维检验是已接受 `d485c...`：其整个实多波场通过任意合法解析延拓都没有场的单值性障碍，且有多个完整解析零壁。因此，任何只用“二壁解析＋全场继续／零迹＋出射余项”的 source-blind 普适排除均不成立。欲回到本题，必须真正使用**一个复单位平面波**所选的完整实际源类，而不是只在前言写 p 固定。

**8. 第一未付步骤、条件工具的消费者与重访条件。**

对原严格嵌套入口，第一有限欠项是：给出一个确实能在两条指定原壁间运行的、同一原 U 的反射片段，包含第二反射器的合法解析入口及所有核／场／源路径。原题不许直接增加“内壁解析”。若第二步改为只使用某个 R007 已付解析源弧，则仍须证明本次继续真正到达该弧并支付完整历史；原 mu 的几乎处处到达不是这个连接证书。

即便条件性地给出这个片段和两解析壁，新的独立源后果仍未出现。要获得原题矛盾，至少须在**整个 (6) 或 (9)** 上证明一个新的实际源限制，例如真正强制一个几何像成为 U 的完整零壁，并能沿已知真流体路径推进到无穷远。若这种完整零壁传播另被证明，`U=p+O(r^{-1/2})` 的原外域行为会排除无穷远零点；本轮没有证明传播、迭代可达性或累积积分控制。把这些要求重写为“反射固定点唯一”没有更少的证明义务。

因此本轮只保留一个条件性工具包：**已给合法反射链时，用 (7)、(9)–(11) 保存同一原源的完整历史，检查任何拟议消去是否真实。** 它可以审查一个将来具体给出的反射字／不相消系数；当前没有一个由 primary 文献支付、比旧 C010/C013 更小的实际源命题可交给 worker。重访须带来这样的具体新输入，而非仅提供另一条解析弧或一个算子名称。

**9. 实际阅读、版本与操作账本。**

| 输入 | 本轮实际读取范围 |
|---|---|
| 固定 PROBLEM、当前 GUIDANCE、任务全文 | 全文；OPERATOR 用当前授权／语言段，未采用旧阶段时钟。helper home 无自身 PROBLEM/OPERATOR，依任务显式授权读取本项目固定文件。 |
| SURVEY | 26–48、74–106 行；相关后续章节用定向定位，未称本轮全文重读。 |
| `m_boundary_control_audit.md` | 25–44、49–101 行；定位 §§1、6、7 以确认既有接口／旧 probe，不重派原半阶矩工作。 |
| `local_continuation_global_consumer_audit.md` | 1–89、110–164 行；读取其 C013 来源绑定。 |
| `r002_focal_schwarz_source_transfer_audit.md` | 116–209、266–285 行，及开头／指定 ACCESS 的定位段；未重新审查 R002 原完整证明。 |
| `physical_oval_normalization_topology_audit.md` | 1–87、102–119、185–220 行，另外定位已有 primary 条件表；未重读全部 double 文献。 |
| `c093_c095_positive_interfaces.md` | 本文件全文，沿用已明示的维数／原审查边界；未重新打开三维 2044 行证明。 |
| 旧 C013 | 本 home `reading_inputs/local_continuation_consumer/r5_reflection.md` 全文 1–130，保持 AUTHOR_RESEARCH。 |
| Savina `1009.1262.txt` | 1–1315 覆盖全文 25 页及参考文献；网页核实 arXiv 目前列示唯一 v1，未重新下载。版心的自动排版日期不充当新 arXiv 版本。 |
| Savina–Sternin–Shatalov 1992 | 新下载正式扫描版四页，pp.42–45 全部渲染实读。文本提取仅得换页符，未伪称有可读 OCR。页面存本 home `reading_inputs/two_wall_reflection/savina1992-1.png` 至 `-4.png`。 |
| Assier–Shanin `2008.10673v1.txt` | 1–235 的 §1–2 及 §3 开头；300–435 的完整 §4；582–735 的 Thm 5.2 及其证明；735–861 的 Thms 5.3–5.5 与证明；1195–1275 的 Appendix A 入口／几何规则。未称 Thm 5.1 或其余全部依赖已经审完。网页核实 arXiv 仅列 v1。 |
| Lin–Hu 已有作者稿 | txt 385–455、614–690；为域／边界项／核奇性范围重读，未新读 Thm 4.2 的全部证明。作者稿版本仍未核定为正式刊。 |
| 三项 native statements | `fact_get` 不带 project；完整读陈述，未带 proof。快照只记录工具返回内容，不修改事实图。 |

主要 PDF SHA256：

- `1009.1262.pdf`：`0e63b73f682052255740eab9faff69618bf3b924561dcf996edff86988e828d5`。
- `savina-sternin-shatalov-1992-reflection.pdf`：`f25e3f6908e93a4b72a928f67b275d5caf9efb5ad057397b41373742de7f21eb`。
- `2008.10673v1.pdf`：`be31efafd41a3d528484dfdc52937442cf5e32964ca96fae1ba55ea1266a48d8`。

搜索先检查现有 SURVEY、逐篇笔记、检索账本和已存 PDF。`gm_search` 带 project 的第一次调用报错；改用本角色 pinned 无 project 调用成功。一个 Matlas 查询针对两解析曲线、非局部反射组成与 monodromy，返回五项无可用直接接口的弱相关结果，未把它当成文献不存在。随后使用公共关键词：Savina non-local reflection composition；Helmholtz two analytic curves；successive reflections；1992/1993 exact title；piecewise-analytic continuation；Assier–Shanin exact title；Savina 2019 title；相关 title + erratum/corrigendum。未定位到影响本文读取范围的修订公告，不声称不存在勘误。

只在本项目／本 home 保存公开论文、文本提取、页面与指定报告；未读取兄弟 worker-local memory，未做程序性数学计算、物理反例构造、GM／fact 写入、worker 分配、Goal／模型／账户变更或向外发布。此前报告均保留。本轮 bounded 阅读与综合到此结束。
