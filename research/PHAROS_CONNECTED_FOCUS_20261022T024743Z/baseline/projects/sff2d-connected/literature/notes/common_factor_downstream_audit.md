**共同奇异因子的下游用途与下降审计**

2026-10-21，sub1 有界 advisory 跟进。以下始终**条件假设**
\(\sigma_z^s=\sigma_w^s\) 在同一个原参数盘成立；该前件仍未证明。本件不是事实提交，也不接手 C005／relative-Poisson／Jones–Poltoratski 拼接。

**判断：条件平衡确实把一个已在原 \(S\) 上定义的“坐标比值平方根”提升为 Smirnov 类的可逆元；它没有消掉共同尺度的奇异分母，没有支付原 \(\mu\) 半阶矩，也没有使完整源相关性变成常规结论。未识别到一项可独立推进零 Mixed 质量的新下游接口。** 下面给出准确的因子归一化、原曲面上的可用重写，以及下降必须满足的全部周期条件。所谓“用共同因子修正 C009 乘子的角色”至多是另带可积性和周期匹配假设的形式判据，不能作为已经获得的新步骤。

**原对象与精确因子。** 固定 [M 审计](m_boundary_control_audit.md) 的实际 \(q,p,C,S,R,\pi:\Delta\to S,\mu=B_*m\)，其中 \(m=d\theta/(2\pi)\)。源仍是同一个完整 Jordan 壁；坐标、源密度、实际 sheet、覆盖及基点都不变。沿用
\[
L_z=\log\frac{Z-a_0}{\rho},\quad
L_w=\log\frac{W-\bar a_0}{\rho},\quad
L_z+L_w=\mathcal R-2\log\rho,\quad b_z+b_w=0.
\]
令
\[
\mathcal H\nu(\zeta)=\int_{\mathbb T}
 \frac{\xi+\zeta}{\xi-\zeta}\,d\nu(\xi),\qquad
\sigma_j=h_jm+\sigma,\quad h_j\ge0,\ h_j\in L^1(m),
\]
其中共同的 \(\sigma\perp m\) 是假设所得的奇异部分。于是
\[
L_j=ib_j+\mathcal H(h_jm)+\mathcal H\sigma,\qquad
S_\sigma=e^{-\mathcal H\sigma},\qquad
O_j=e^{-\mathcal H(h_jm)},
\]
\[
\boxed{\quad f_j=e^{-L_j}=e^{-ib_j}S_\sigma O_j.\quad} \tag{1}
\]
\(S_\sigma(0)=e^{-\sigma(\mathbb T)}>0\)，\(O_j(0)=e^{-\int h_jdm}>0\)；各 \(O_j\) 是无零有界外函数，\(|O_j^*|=e^{-h_j}\)，\(S_\sigma\) 是无零奇异内函数，\(|S_\sigma^*|=1\) 在 \(m\)-几乎处处成立。没有 Blaschke 因子，没有额外 \(2\pi\) 测度系数，也不能把 \(b_j\) 从两条独立 principal log 重选。

因此
\[
\frac{f_z}{f_w}
=e^{-i(b_z-b_w)}\frac{O_z}{O_w}
=\frac{W-\bar a_0}{Z-a_0},
\qquad
\frac{f_w}{f_z}\in N^+(\Delta),
\]
且第一个比值也在 \(N^+(\Delta)\)。这里“外”指 Smirnov 类中的外函数／可逆元，并不指比值有界。两者都属于 \(N^+\) 的精确理由是其对数模为 \(L^1\) 边界函数的 Poisson 积分；这也可由有界外分母表述得到。归一化及“非零奇异分母阻止 \(N^+\)”与 Choa–Kim–Shapiro 作者稿 §§2.3、2.5 一致。[原始作者稿](https://users.math.msu.edu/users/shapiro/pubvit/Downloads/Smirnov/Smirnov.pdf)

**已经下降的比值平方根，与没有消掉的尺度。** 在原 \(S\) 上定义
\[
E=e^{R/2},\qquad D=(z-a_0)e^{-R/2}.
\]
这些本来就是单值无零全纯函数，而且
\[
z-a_0=ED,\qquad w-\bar a_0=ED^{-1}.
\]
其原盘提升满足
\[
D\circ\pi=e^{(L_z-L_w)/2}
 =e^{i(b_z-b_w)/2}
   \exp\!\left[\mathcal H\!\left(\frac{h_z-h_w}{2}m\right)\right],
\qquad (D\circ\pi)^{\pm1}\in N^+(\Delta). \tag{2}
\]
准确地说，在现有坐标前提下，(2) 的双向 \(N^+\) 成员资格**等价于**两坐标奇异测度相等：若奇异差不为零，则它的正部或负部必在其中一个方向形成奇异分母。这是条件平衡的函数类重述，不是新的源不相容条件。本文所谓 \(N^+\) on \(S\) 仅指此原覆盖提升的性质，不暗中换成平面域弧长 Smirnov 空间。

另一方面，设
\[
O_0=\exp\!\left[-\mathcal H\!\left(\frac{h_z+h_w}{2}m\right)\right].
\]
则
\[
f_zf_w=S_\sigma^2O_zO_w=e^{-\mathcal R+2\log\rho},
\qquad E\circ\pi=\frac{\rho}{S_\sigma O_0}. \tag{3}
\]
乘积保留 \(2\sigma\)，平方根尺度保留 \(\sigma\)。若 \(\sigma\ne0\)，则 \(E\circ\pi\notin N^+\)，并非由 (2) 自动成为 \(H^1\)。共同质量为零没有得到证明。乘以 \(S_\sigma\) 可以去掉盘内这一奇异分母，但其边界模为一，**完全不改善原角测度下的绝对边界矩**。把 \(S_\sigma(Z-a_0)\)、\(S_\sigma(W-\bar a_0)\) 当作新的物理坐标也不合法：原入射指数及全部 \(J,E_k,l_a,R\) 源核仍依赖原坐标，不能按这种重标度保持原方程。

**与 max2 原半阶矩的准确关系。** 这是一项供其使用的等价重写，不是本任务另立的矩目标。原有限端点分类保证，\(m\)-几乎处处
\[
a=|Z_b-a_0|,\quad b=|W_b-\bar a_0|,\qquad
0<c_0\le\min(a,b)\le C_0<\infty,
\]
因为至少一个坐标在紧源壁上，另一个仍在闭外域。于是
\[
|E_b|=\sqrt{ab}
 =\min(a,b)\max\{|D_b|,|D_b|^{-1}\},
\]
所以在上述固定前提和条件平衡下
\[
\boxed{\quad
I_z+I_w<\infty
\ \Longleftrightarrow\
E_b\in L^1(\mu)
\ \Longleftrightarrow\
(D\circ\pi),(D\circ\pi)^{-1}\in H^1(\Delta).
\quad} \tag{4}
\]
\(I_z,I_w\) 是 [既有原矩](connected_log_joint_escape_sources.md)；corner 项有界，不影响等价。最后一步确实用到 (2)：对这个外函数，
\[
|D(\pi(\zeta))|
 =\exp P[\log|D_b|](\zeta)\le P[|D_b|](\zeta),
\]
逆也一样；边界 \(L^1\) 给统一圆均值，反向由 \(H^1\) 的边界性质给出。

因此未来若 max2 支付原矩，条件平衡还允许对 \(D^{\pm1}\) 使用原盘 \(H^1\) 的 Cauchy 重建与完整圆周均值。**本件没有支付这个前件。** 目前只知 \(h_j\in L^1\)，而所需边界量为
\[
|E_b|=\rho\exp[(h_z+h_w)/2],\qquad
|D_b|^{\pm1}=\exp[\pm(h_z-h_w)/2].
\]
奇异测度相等本身不提供这些指数的可积性。这是函数论前提的缺失，不是声称实际完整源永远不能给该估计；圆周奇异质量与 \(m\)-几乎处处有限端点的重尾必须继续分开。

**共同因子本身的 deck 角色。** 记 \(\mathfrak G\) 为原 \(\pi\) 的 deck 群。对每个 \(\gamma\in\mathfrak G\)，存在整数 \(n_j(\gamma)\) 使
\[
L_j\circ\gamma-L_j=2\pi i n_j(\gamma),\qquad
n_z(\gamma)+n_w(\gamma)=0. \tag{5}
\]
第二式来自真实的 \(R\) 单值，不是丢掉对数周期。Möbius 变换保留 Poisson 表示的绝对连续／奇异分解；因 \(\Re L_j\) invariant，两部分各自 invariant。令 \(\Psi=\mathcal H\sigma\)，便有一个实加性周期函数
\[
\Psi\circ\gamma-\Psi=i\tau_\gamma,\qquad
S_\sigma\circ\gamma=\chi(\gamma)S_\sigma,\quad
\chi(\gamma)=e^{-i\tau_\gamma}.
\]
相应地
\[
\mathcal H(h_jm)\circ\gamma-\mathcal H(h_jm)
 =i(2\pi n_j(\gamma)-\tau_\gamma),\qquad
O_j\circ\gamma=\chi(\gamma)^{-1}O_j. \tag{6}
\]
故共同内因子及两个有界外因子一般只是互逆角色的 automorphic 函数。**\(S_\sigma\) 作为标量函数下降，当且仅当每个 \(\tau_\gamma\in2\pi\mathbb Z\)；其指定对数下降则要求每个 \(\tau_\gamma=0\)。** 两者不可混淆。Volberg–Yuditskii 的原文也明确保留单值函数的多值外因子；本文仅用这个一般角色区分，不把其 Denjoy／Martin 定理应用到 \(S\)。[原论文 v2](https://arxiv.org/abs/1406.7737v2)

相反，(2) 的 \(D\) 无需这项额外条件：
\[
\tfrac12(L_z-L_w)\circ\gamma-\tfrac12(L_z-L_w)
 =2\pi i n_z(\gamma),
\]
故指数确实下降。沿原物理 Jordan 环，\((n_z,n_w)=(1,-1)\)，\(\log D\) 的增量仍是 \(2\pi i\)，\(\log(D^2)\) 的增量为 \(4\pi i\)。盘上外函数绝不意味着下降后有单值对数。

若同时调用原实际分支的反射 involution（固定物理 oval，并交换 \(z,w\)），条件共同奇异势在该反射下不变。以物理基点归一化的 \(\Psi\) 沿该 oval 的提升有常虚部，故 \(\tau_{\rm physical}=0\)。这至多核对了该物理闭路：没有证明 \(\pi_1(S)\) 由它生成，更没有消除所有其他 deck 周期。即使整个 \(\chi\) 恰好平凡，(3) 的非零奇异分母仍可存在；下降与 Smirnov 成员资格是不同条件。

**C009 的精确复用，以及为什么共同因子不自动修好它。** 旧 C009 已经给
\[
\exists\,0\not\equiv B\in H^\infty(\Delta):
 \int\mathcal W|B^*|\,dm<\infty
\quad\Longleftrightarrow\quad
\log\mathcal W\in L^1(m), \tag{7}
\]
其中 \(\mathcal W\ge1\) 是指定完整源 action 的绝对权。它还给原 \(S\) 上合法的
\(e^{-m(R-2\log\rho)}(1+R-2\log\rho)^{-J}\)，支付固定多项式坐标／sheet 损失。本件不把这些结论改称新增。

为了明确回答下降问题，甚至额外假设 C009 的权是按实际到达三元组固定选取的，故在原圆周满足
\(\mathcal W^*\circ\gamma=\mathcal W^*\) a.e.，并假设已支付 (7) 右侧。写
\[
\ell=\log\mathcal W,\quad K=\mathcal H(\ell m),\quad
K\circ\gamma-K=i\beta_\gamma,\quad B=e^{-K}.
\]
则 C009 的外乘子下降恰需
\(\beta_\gamma\in2\pi\mathbb Z\) 对所有 \(\gamma\) 成立。用共同内因子作修正，对于某个**固定** \(t\ge0\)，
\[
B_t=e^{-K-t\Psi}=B\,S_\sigma^t
\quad\hbox{下降}\quad\Longleftrightarrow\quad
\boxed{\ \beta_\gamma+t\tau_\gamma\in2\pi\mathbb Z
\quad\forall\gamma\in\mathfrak G.\ } \tag{8}
\]
此处实数次幂按盘上的固定 \(\Psi\) 定义。若 (8) 成立，\(B_t\) 是原 \(S\) 上非零有界乘子，其边界模仍为 \(1/\mathcal W\)。这是一个精确的**附加条件判据**，不是本题已知性质：平衡没有证明 \(\ell\) 可积，没有把 \(\beta\) 与 \(\tau\) 联系起来，也没有证明一个 \(t\) 同时解决全部周期。若 \(\tau_{\rm physical}=0\)，该因子甚至不能修复这条环上的非整数 \(\beta_{\rm physical}/(2\pi)\)。

更关键的是，这种角色修正原则在平衡之前也可对单个坐标的奇异因子提出；共同性不保证新的可解性。乘内因子不改变边界绝对权，(7) 的必要性照旧。因此 (8) 不构成超出 C009 的已付积分步骤。需要 \(S\) 上乘子时它只是准确的验收条件；只需原盘全圆均值时，C009 本来无需下降。

**完整源相关性仍在哪里。** 上述因子等式只涉及坐标对数。它们既没有产生新的非零全纯 source detector，也没有把原外侧 collar \(w=\varphi(z)\) 延拓到材料内侧。因子取掉奇异分母后，仍不能对
\(U^{ie}(z,\varphi(z))\) 在材料内使用 Cauchy 定理。\(D_b\ne0\) 几乎处处；历史已用的 Privalov 角唯一性本就不需要 \(N^+\) 假设，所以新增函数类标签没有解锁一个已知正质量零集。

旧 C010 的完整计算在其额外给定的紧 degree-one mixed cycle 上保留
\[
I=\oint2p^{-1}U_z^{ee}\,dz=-iF_{\rm old}(d),
\qquad
\Re I=\|F_{\rm old}\|_2^2/(8\pi)>0.
\]
源参数移动端点的 \(-q\)、完整弧增量、混合分支 monodromy 全部插入后只得到
\[
I=-\oint2p^{-1}U_w^{ee}\,dw,
\]
仍是原零图上的切向恒等式。反射伙伴也未将它变成绝对平方。乘以共同因子或 C009 外函数不使 \(U^{ie}\) 为零，不抹去弧项；非恒定乘子进入分部积分时还必须保留其导数项。即使所有交换次序都合法，这个非零周期并未消失。

若希望得到一个真正有用的新步骤，须由**实际完整源**额外支付所选出口。例如在 C010 的原记号 \(h=p^{-1}\)、\(\tau=\gamma'\)、\(A=A_t[q]\) 下，一个足够的具体新源估计会是
\[
\Re\!\left[
 2\int_0^T h\tau U_z^{ie}\,dt
 +i\int_0^T hq\,dt
 -i\int_0^T h\tau A_z\,dt
\right]\le0. \tag{9}
\]
这里三个完整项必须共同保留；由 C010，它们之和恰是上述正实部的 \(I\)。本件没有 (9) 的新理由，直接假设 (9) 只是重述旧的源相关性障碍。还须先有该 cycle，不能从普通 mixed collar 擅自升级成完整环。若选择一般原 \(\mu\) 的出口，则须给适用于两 source faces 与 corners 的全源关系，不能把条件 source-face 积分替换成全盘均值。

连通性已实质用于所有源点共用
\(\log((z-a)/(z-a_0))\) 的零绕数结构，进而用于实际 \(R\) 与完整源增长。要在上述相关性处进一步使用它，必须证明**全部 \(q\) 同支撑于这一个完整 Jordan 壁**对整个补偿项施加什么额外限制；(1)–(8) 的一般函数论本身不再含这项信息。[C093–C095 正面基线](c093_c095_positive_interfaces.md) 要求保留全部物理反馈，且其三维分离实现不能冒充二维反例或本题来源定理。

**第一项新增可用接口的结论。** 当前没有可另立任务的独立下游降难结果。可保留的准确工具是 (2) 的已下降 Smirnov 可逆元、(4) 在原矩成功后的 \(H^1\) 升级，以及 (8) 的全周期下降检查；其中 (4) 仍由 max2 的原任务支付，(8) 不给实际源的前件。C002 的 corner-only 周期矛盾只会重到 C-R H2 已完成的正 Mixed 终点，不计新收益。C005／M001 的 AUTHOR 身份也不借 C-R 的 H2 升级。

**本轮阅读账本。**

| 来源与版本 | 实际读段及用途 |
|---|---|
| 固定 PROBLEM、当前 GUIDANCE；OPERATOR 现行段 | 目标、报告语言及本次 bounded helper 边界；旧阶段操作规则不用。 |
| [上一份完整架构报告](singular_source_balance_architecture.md)及[精确账本](singular_source_balance_architecture_ledger.md) | 复核同盘假设、\(b_z+b_w=0\)、真实 \(R\)、C005 未付状态。未重读／重证 JP 拼接。 |
| [M 审计](m_boundary_control_audit.md) §§1–7；[联合逃逸报告](connected_log_joint_escape_sources.md)全文及其账本前 45 行 | 固定 \(S,\pi,\mu\)、H2 有限端点、原半阶矩及旧乘子／相关性障碍；未重审 C-R 原始大稿。 |
| [C093–C095 报告](c093_c095_positive_interfaces.md) 1–20、73–115 行 | 原审查身份、完整反馈和连通性／维数范围；本轮不复读其全部原始证明。 |
| 镜像固定提交 54f7103bc5fbc3c21ac86265a8fd97f708f2b705，下列路径均从 research/CB2D_UNIQUENESS/rounds/R005/results/lanes/C/ 起 | 本轮四份均 git show 全文读；全部保留 AUTHOR_RESEARCH 身份。 |
| ACTION_MULTIPLIER_CRITERION_009.md；blob f09ce32898d80e83ed4a220873b21ec9cafbb55e | §§1–7 及 provenance；精确权、双向判据、原 \(S\) 合法因子和下降未付。 |
| FULL_JUMP_CYCLE_PERIOD_010.md；blob 47973032199e7fffd303fdd3351ca7fb616eb4e0 | 全文；实际 cut 增量、移动端点、未消掉的 composition／弧相关性。 |
| CORNER_DIFFUSE_LOSS_002.md；blob 0d5beed53b17fce26f08e64bb5bbceedc94abfa8 | 全文；物理 \((1,-1)\) 周期及 corner-only 限制；不重做正 Mixed。 |
| DIFFUSE_PHASE_LOCKING_SCREEN_005.md；blob 03a67c86947af64343be081769e0a6a1ca8af4c5 | 全文；归一化、log-Q 已付上界与原 OPEN；不接手待派 worker 的证明。 |
| Choa–Kim–Shapiro，1998-09-03 作者稿；正式发表于 PAMS 128 (2000), 2297–2308 | 既有本地 literature/papers/choa-kim-shapiro-1998-smirnov-author.txt **119–269** 行，重点 §§2.3、2.5；作者 MSU PDF 已 web 核对可读，未冒称本轮读了终刊。只用标准因子归一化与 \(N^+\) 分母区分，不调用其复合紧性主定理。 |
| Volberg–Yuditskii，arXiv:1406.7737v2，2014-07-04 | 既有本地 literature/papers/1406.7737v2.txt **45–161** 行；仅核对其明确的多值外因子／角色表述，不调用 Denjoy 分类或 mean-type 定理。web 本轮原地址 cache miss，本轮数学读取来自既有本地 v2 原文。 |

首次 by-id/R005 检索命中了三维 phase024 保全条目，已排除，未用于本件；二维 R005 仅以以上固定提交和完整路径识别。MCP 只作去重读查，未编辑 global memory／fact 文件；无事实提交、actor、数学计算或物理构造。公式与下降推导在本件中均为条件性 advisory 内容，任何未来承重使用由 main 决定准确 gate。
