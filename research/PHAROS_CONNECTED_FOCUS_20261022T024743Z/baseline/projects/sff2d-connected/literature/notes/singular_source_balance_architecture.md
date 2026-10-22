**原盘奇异损失平衡：比值定理与历史相位锁定接口**

2026-10-21，sub1 有界文献／架构调查；不是新定理、原生事实或独立验收。精确版本、原稿及实际读段见[阅读账本](singular_source_balance_architecture_ledger.md)。

**判断：存在具体可检验的接续方案。单独的 Poltoratski 比值定理不重现原子证明；但历史 C005 已经另写了完整的“相对 Poisson 极限 → 全锥相位锁定”条件论证，且保留了真实 sheet。Jones–Poltoratski 2004 的 Theorem 1.2（二维半平面情形）提供它标作 OPEN 的测度排除工具。** 本轮找到的是这项精确文献接口；尚未由 worker 拼接、证明或送审实际源的全奇异平衡。

**这次扩展历史上确实做过，不能当新构想。** 以下均在镜像提交 `54f7103bc5fbc3c21ac86265a8fd97f708f2b705` 的 `research/CB2D_UNIQUENESS/rounds/R005/results/`，本轮全文读过：

| 原件 | 原有内容与范围 |
|---|---|
| `math/M_ATOMIC_COORDINATE_BALANCE_001.md` | 同一个盘点的两坐标原子相等；AUTHOR_RESEARCH。B `M002_ATOMIC_BALANCE_CROSSCHECK` 与 C `AUTHOR_CHALLENGE_004` 只是作者交叉核对。 |
| `lanes/C/DIFFUSE_PHASE_LOCKING_SCREEN_005.md`（下称 C005） | §1 给实际 sheet 对数的绝对连续调和上界；§2 条件性推出全 Stolz 锥相位锁定；§3 未支付“有限角共轭值集合的奇异质量为零”。不是已完成奇异平衡。 |
| `lanes/C/CORNER_DIFFUSE_LOSS_002.md`（C002） | corner-only 时，共同原子之外必须有**分布不同、总质量相等**的连续奇异损失；利用原物理环的两坐标相反周期。AUTHOR_RESEARCH。 |
| `lanes/C/RESULT.md`、B `M005_RETAINED_FAILURES_AND_PLANS.md` | C005 因另一条完整 C 链到来而降优先级；B 曾查 Poltoratski–Simon–Zinchenko 的 Hilbert 尾分布文献，未读完承重证明、未导入定理。这不等于完成本次比值／共轭值接口。 |

已完成的 C-R 正 Mixed 质量和有限端点接口继续按 H2 基线保留；它们的验收不覆盖上述作者稿。本轮没有重证 C-R 或 C093–C095。

**固定原对象和分支。** 沿用 [M 审计](m_boundary_control_audit.md) 的实际 \(q,p,C,S,R,\pi\)；写 \(Z=z\circ\pi,W=w\circ\pi,\mathcal R=R\circ\pi\)，省略正规化坐标映射。取原 \(a_0,\rho\)，在物理基点选互为共轭的对数初值：
\[
L_z=\log\frac{Z-a_0}{\rho},\quad L_w=\log\frac{W-\bar a_0}{\rho},\quad A=L_z+L_w=\mathcal R-2\log\rho,\quad e^{\mathcal R}=(Z-a_0)(W-\bar a_0).
\]
于是 \(\Re L_j>0\)，\(L_j=ib_j+\int_{\mathbb T}(\xi+\zeta)/(\xi-\zeta)\,d\sigma_j(\xi)\)，\(\sigma_j(\mathbb T)=\Re L_j(0)\)，\(b_z+b_w=0\)。任意另一组合法初值只改变固定虚常数，不能沿路径重选 principal log。

单 Jordan 使所有 \(l_a=\log((z-a)/(z-a_0))\) 的零绕数归一化同时存在。R002 `GLOBAL_PRODUCT_SOURCE_GROWTH_002` 的完整源及 M001 给，\(T=(|Z|+A_0)(|W|+A_0)\)，\(\lambda=(ik/2)e^{-i\alpha},\eta=(ik/2)e^{i\alpha}\)：
\[
|s|+|s^\#|\le C_0(1+T)(1+|\mathcal R|)e^{k\sqrt T},\qquad
|\Re(\lambda Z+\eta W)|\le k\sqrt T+\log C_0+\log(1+T)+\log(1+|\mathcal R|).
\]
第二式使用原 \(p=e^{\lambda Z+\eta W}\)、\(p^\#=p^{-1}\) 及同一提升上的两个零关系。仅固定 \(W\)、固定 sheet 的半阶增长不够；保留 \(e^{\mathcal R}\)、两相和联合平方根是这里的源特异输入。

**原子证明真正承重在哪里。** 在 \(\zeta=1-t+ivt,\ |v|\le v_0<1\)，M001 给一致的 \(tL_j\to2a_j/(1-iv)\) 与 \(|\mathcal R|=O(t^{-1})\)。若 \(a_z>a_w\)，整个横截线上 \(W/Z\to0\)，全源界除以 \(|Z|\) 后趋零；同时 \(\Im L_z\) 两端差为 \(4a_zv_0/[t(1+v_0^2)]+o(t^{-1})\)，连续相位必经过有利入射方向。这才排除反 Stokes 逃逸。非原子点的 \(tL_j\to0\) 不给同样的主项或相位摆幅。

**精确的主文献比值定理。** Poltoratskii，*The Boundary Behavior of Pseudocontinuable Functions*，原作者英文稿 Theorem 2.7 的正测度情形（正式俄文 1993／英译 1994）：对有限非零正则正 Borel 测度 \(\nu\) 及 \(f\in L^1(\nu)\)，\(\mathcal K(f\nu)/\mathcal K\nu\) 在 \(\nu\)-几乎处处有有限非切向极限，并在 \(\nu_s\)-几乎处处等于 \(f\)，其中 \(\mathcal K\nu(\zeta)=\int(1-\bar\xi\zeta)^{-1}d\nu(\xi)\)。分母无零；不要求 \(\nu\) 纯奇异，也不要求其连续奇异部分满足维数或 doubling 条件。[作者原件](https://people.math.wisc.edu/~poltoratski/CLARK.dvi)，本地 [PDF](../papers/poltoratski-1993-boundary-author.pdf)。

该稿 Lemmas 1.2–1.3 另给正 Poisson 积分的相对非切向极限及互奇异项的零比值；这正是 C005 所欠的 relative-Fatou 输入。证明机制是测度微分与 Harnack 从半径推广到锥；复杂 Cauchy 比值则通过 Clark 模型、最大函数和离散近似处理。Liaw–Martin–Treil [2005.02897v2](https://arxiv.org/abs/2005.02897v2)，§2.4 重述 \(L^2\) 版，Prop. 2.2 给正测度奇异部分上 Poisson 实部的非切向发散；本题有界密度同时满足 \(L^1,L^2\)。

具体匹配：令 \(\tau=\sigma_z+\sigma_w\)，\(f_j=d\sigma_j/d\tau\in[0,1]\)，\(f_z+f_w=1\)。在一个共同的 \(\tau_s\)-满测集，文献给
\[
L_j/A\longrightarrow f_j,\qquad \Re L_j/\Re A\longrightarrow f_j,\qquad \Re A\longrightarrow+\infty
\]
（第一式须用 \(L_j=ib_j+2\mathcal K\sigma_j-\sigma_j(\mathbb T)\) 处理常数）。每个固定有限孔径的**全锥**极限有效；可取可数孔径共同例外集，但没有跨边界点的统一速率。这里是圆周上的 \(\tau_s\)-几乎处处，不是原 \(\mu=B_*m\) 的有限 Mixed 端点定理；不能在这组 \(m\)-零角点上擅用 \(B\)。

**为何只用复杂比值仍不够，以及旧稿已经付了什么。** \(L_z=f_zA+o(|A|)\) 不能直接穿过指数：误差的虚部仍可能无界，且 \(|A|/\Re A\) 不受该定理控制。C005 没走这条错误捷径，而是设 \(\chi=\log(1+A)\)（右半平面主支），用有界 \(\Im\chi\) 与 Parseval 得 \(\chi\in H^2\)，从而
\[
\log(1+|\mathcal R|)\le C_1+\Re\chi,
\]
右边可取正调和、表示测度绝对连续。结合 Lemma 1.3，该项相对 \(\Re A\) 在 \(\tau_s\)-几乎处处的全锥中消失。**这项真实 sheet 控制已在旧作者稿中，不是本轮新估计，也无需假设连续奇异质量具有 \(t^{-1}\) 速度。**

C005 §2 接着保留全部源项：在 \(f_z>f_w\) 处得到 \(\cos(\Im L_z+\arg\lambda)\to0\) 的全锥限制，连通截锥将相位锁入一个固定整数支的反 Stokes 小区间；其条件结论是 \(\Im L_z\) 有有限角极限。另一方向对称。这是旧稿待核验的条件链，不是本轮完成的实际源证明；径向小余弦序列不能代替它。

**真正补 OPEN 的原始定理。** Jones–Poltoratski，*Asymptotic growth of Cauchy transforms*，Ann. Acad. Sci. Fenn. Math. **29 (2004), 99–120**，Theorem 1.2 的 \(n=2\) 情形：正测度 \(\nu\) 满足 \(\int(1+|t|)^{-1}d\nu(t)<\infty\)，若在 Borel 集 \(\Sigma\) 的 \(\nu\)-几乎处处有 \(Q_\nu=o(P_\nu)\) 的非切向极限，则 \(\nu|_\Sigma\ll dx\)；这里
\[
P_\nu(x+iy)=\int\frac{y\,d\nu(t)}{(x-t)^2+y^2},\qquad Q_\nu(x+iy)=\int\frac{(x-t)\,d\nu(t)}{(x-t)^2+y^2}.
\]
其 §§2–3 的关键工具是锥并域上的边界积分障碍、调和梯度平方的超调和组合，以及正规族把结论传到较窄锥。[刊物原 PDF](https://www.acadsci.fi/mathematica/Vol29/jones.pdf)，本地 [PDF](../papers/jones-poltoratski-2004-asymptotic.pdf)。

适用性接口：C005 的 OPEN 要排除的是奇异载集上“\(\Re L\to\infty\)，\(\Im L\) 有有限**角**极限”，恰给上述 \(Q=o(P)\) 型假设。圆到线需在较大闭弧 \(I\) 截取 \(\sigma\)，在较小弧工作，选 Cayley 极点不在 \(I\)；截去部分在较小弧邻域解析有界。转动后可用 \(\phi(\zeta)=i(1+\zeta)/(1-\zeta)\)、\(\widetilde\sigma=\phi_*(\sigma|_I)\)、\(d\nu(t)=(1+t^2)d\widetilde\sigma(t)\)：圆 Herglotz 核的变换为 \(P_\nu+iQ_\nu+i\int t\,d\widetilde\sigma(t)\)。这个正测度有紧支撑，满足论文的加权可积条件。worker 须核对这一核归一化、有界余项、奇异零集与锥对应；不能直接假设整圆 Cayley 后的加权可积性。

同文 Theorem 1.1 只沿垂线要求 \(Q=o(P)\)，允许纯原子，不能独自支付 OPEN。Poltoratski 2003 *Images of non-tangential sectors…* 的 Theorem 2.7 排除另一方向 \(P=o(Q)\) 沿连续非切向路径，并不提供原子型摆幅；其 §3 当时列出的相关未决问题不能用来否认 2004 的 Theorem 1.2。Volberg–Yuditskii §3 的纯连续奇异提升仍阻止一般“原子足够”捷径；这里使用额外的实际两相源限制，不与该例冲突。

**若工人接通，收益和边界。** 预期的精确候选是同一原盘上的 \(\sigma_z^s=\sigma_w^s\)，包括连续奇异部分；不是共同部分为零。C002 在 corner-only 下把这种等式与原物理周期矛盾相接，因而可形成另一条正 Mixed 质量证明，但该终端已有 C-R H2，不应重复计为突破。一般 Mixed 情形下，它会消掉两坐标对数差的奇异表示项，提供“共同奇异因子”的结构；\(\mathcal R=L_z+L_w+2\log\rho\) 的共同奇异损失却仍可保留，既不给 \(D=0\)，也不给原 \(\mu\) 下的 \(\int_{\mathrm{Mixed}_z}\sqrt{1+|W_b|}\,d\mu\) 或反射半阶矩。有限端点的指数尾与此奇异集是不同接口。

**唯一建议的 worker probe：** 接续 C005 而非重做 M001，完整核验“原实际两相源 + C005 的绝对连续 sheet 上界 + Poltoratski Lemmas 1.2–1.3 + Jones–Poltoratski Theorem 1.2 ⇒ 同盘全奇异平衡”。须保留同一 \(q,p,C,S,R,\pi\)、全锥锁相、Cayley 局部化及共同例外集；只 gate 实际调用的前提。交付一个完整 scoped 命题，或指出拼接中具体失败的箭头；不做原 μ 半阶矩、原 C 整链重证、物理构造或计算。本轮不启动该 probe。

这项接续仍使用单 Jordan 的共同源对数；C093–C095 的完整物理反馈基线继续要求保留所有非局部源项。**当前新增的是有原文支撑的可执行函数论接口；同源零 Mixed 质量与固定目标尚未降低到常规推论。**
