# 原 Mixed 端点耦合的有界传递机制筛查

2026-10-21；sub1，同一 home 的有界任务。本文新增推导是 **advisory，不是 fact，也不是独立验收**。固定问题与当前 GUIDANCE 已读。本轮开始时，一般物理入口按 GM `de9b90e91fe73c7c` 及其独立采用 `3253f56f1eba528f` 条件使用；封稿前 **17:03 UTC** 的 `fact_search`，随后 `fact_get`，已确认该入口获原生接受为 [62d3bf00a06845a8](../../fact_graph/facts/62d3bf00a06845a8.md)。其陈述与采用稿逐字一致；本文没有凭旧 GM 的作者状态提前提升等级。没有启动角色、提交证明、执行数学计算、分配工人、改共享记忆或向外发布。

**结论：有界算子本身可以做到比普通 Markov 性更强，但本轮没有得到两条实际源行的新排除。** 同一原 μ 的调和补全给出两外域 Hardy 空间之间的收缩；原反射与正 Mixed 面还给一个依赖该对的严格 L² 收缩界，毋须假设谱隙。关键未付步骤是把完整 q,p 方程变为该算子的非恒定固定向量／等号向量。下面的准确方差身份说明：即使已经有有界、分离变量的零关系，调和补全也留下正的内部方差，不能把原关系直接改写成固定点式。因此不建议另派工人只证明这个算子包装；本件的 worker-ready statement 数量为 **0**。

已完成的 213 行 [atomic_two_phase_source_class_audit.md](atomic_two_phase_source_class_audit.md) 保持不动；其 Ax／公共因子正面机制及不可约范围照旧保留。这里不扩展该分类。

## 1. 固定原接口与两条源行

在固定目标的一个假想相异等数据对下，选定 native62 入口中的完整原障碍 D、Γ=∂D、\(G=\mathbb C\setminus\overline D\)，及反射域 G*、Γ*。实际密度 q=∂νU、同一个系数一的 p、完整不可约组件的正规化 S、物理基点 s₀、原覆盖 π:Δ→S 与真实 R 全部固定。记 \(z(s_0)=x_0,w(s_0)=\bar x_0\)，Z=z∘π，W=w∘π，m=dθ/(2π)。只使用原角端点

\[
\beta(\xi)=(Z_b,W_b,\mathcal R_b)=(b,c,r),\qquad \mu=\beta_*m.
\]

分解为不交三部分

\[
C_0=\{b\in\Gamma,c\in\Gamma^*\},\quad
M_z=\{b\in\Gamma,c\in G^*\},\quad
M_w=\{b\in G,c\in\Gamma^*\}.
\tag{1}
\]

入口的证明 §§6–9 供应有限角三元组、上述支撑、真实单侧源迹、反射
\((b,c,r)\mapsto(\bar c,\bar b,\bar r)\) 不变性，以及源面边缘支配。本文没有把局部 collar、首次退出分布或自由概率耦合认作 μ。

[e4c1af8963ee1d40](../../fact_graph/facts/e4c1af8963ee1d40.md) 与 [45afb76ace565c1e](../../fact_graph/facts/45afb76ace565c1e.md) 是读取到的原生事实：前者提供精确源／对数接口及同盘奇异平衡，后者在其明列物理接口下消去两坐标对数的奇异部分。native62 已支付其一般原对入口，并给出

\[
\int_{M_w}g_G(b)\,d\mu
=\int_{M_z}g_G(\bar c)\,d\mu=g_G(x_0)>0,
\tag{2}
\]

故两面质量均正。这里 g_G 是无穷远极点、对数系数一的外域 Green 函数。式 (2) 不作半阶矩使用；下文也不重新证明既有矩障碍。

为明确待消费对象，令

\[
\begin{aligned}
\lambda&=(ik/2)e^{-i\alpha},\quad \eta=(ik/2)e^{i\alpha},
&p(z,w)&=e^{\lambda z+\eta w},\\
t_a&=(z-a)(w-\bar a),
&T_a&=R+l_a(z)+l_a^*(w),\\
J(t)&=\sum_{n\ge0}\frac{(-k^2t/4)^n}{(n!)^2},
&E_k^c(t)&=E_k(t)-\frac i2J(t).
\end{aligned}
\]

E_k、l_a、l_a* 严格采用 e4 的定义与无穷远归一化；特别是 l_a=log((z−a)/(z−a₀))。完整两行是

\[
\boxed{
\begin{aligned}
p(z,w)&=\int_\Gamma
 \left(E_k(t_a)-\frac{J(t_a)}{4\pi}T_a\right)q(a)\,ds_a,\\
p(z,w)^{-1}&=\int_\Gamma
 \left(E_k^c(t_a)-\frac{J(t_a)}{4\pi}T_a\right)\bar q(a)\,ds_a.
\end{aligned}}
\tag{3}
\]

它们在同一 S 上成立，端点使用原侧迹及同一个 r。a 是遍历**完整源壁**的积分变量；不能认作条件分布里的端点 b，亦不能将 q 当作随耦合自由选择的密度。

## 2. 从同一 μ 得到的精确算子

记 ω=ω_G^{x₀}、ω*=ω_{G*}^{\bar x₀}，均为概率。对 b∈\overline G 定义

\[
Q_b=\begin{cases}\delta_b,&b\in\Gamma,\\
\omega_G^b,&b\in G,
\end{cases}
\qquad
Q_c^*=\begin{cases}\delta_c,&c\in\Gamma^*,\\
\omega_{G^*}^c,&c\in G^*.
\end{cases}
\]

这是普通有界调和 Dirichlet 延拓，包含无穷远的可去延拓。令 \(\mathcal Hf(b)=\int f\,dQ_b\)，反射域同记 \(\mathcal H^*\)。原盘均值给

\[
\int Q_b\,d\mu=\omega,\qquad \int Q_c^*\,d\mu=\omega^*.
\tag{4}
\]

定义由 μ **唯一按此规则导出**的壁上耦合

\[
\Lambda(da,dt)=\int Q_b(da)Q_c^*(dt)\,d\mu(b,c,r).
\tag{5}
\]

其三项恰为

\[
\Lambda=
\int_{C_0}\delta_b\otimes\delta_c\,d\mu
+\int_{M_z}\delta_b\otimes\omega_{G^*}^c\,d\mu
+\int_{M_w}\omega_G^b\otimes\delta_c\,d\mu.
\tag{6}
\]

两边缘分别为 ω、ω*。没有新独立耦合参数。Λ 只是测试算子的记法，**不是可以用来替换 (3) 的原到达律**：补全到壁上的新点一般不在原 C 上；r 已在 (5) 中被积分掉。含 r 或完整场复合的观测量没有因此获得延拓规则。

在紧的标准 Borel 边界上作通常的测度分解，定义

\[
(\mathcal Tg)(a)=\int_{\Gamma^*}g(t)\,\Lambda(dt\mid a).
\tag{7}
\]

这是 \(L^p(\omega^*)\to L^p(\omega)\) 的正收缩，1≤p≤∞；\(\mathcal T1=1\)，且保积分。Jensen 与 (4) 给出范数界，无须任何坐标或 sheet 矩。

**只保留源面时出现的“严格”有明确的丢项。** 令 ν_z 为 μ|_{C₀∪M_z} 的 b 边缘，a_z=dν_z/dω；在该源面按 b 分解 μ 得 κ_z。对应算子是

\[
A_zg(a)=a_z(a)\int\mathcal H^*g(c)\,d\kappa_z(c,r\mid a).
\tag{8}
\]

原完整边缘身份准确为

\[
\omega-\nu_z=\int_{M_w}\omega_G^b\,d\mu.
\tag{9}
\]

M_w 正质量使其某个 b∈K⊂⊂G 的部分有正质量。Harnack 比较在该紧集给 ω_G^b≥ε_Kω。因此 a_z≤1−δ_z，δ_z>0，且
\(\|A_z\|_{\infty\to\infty}\le1-\delta_z\)。其第二边缘≤ω*，还给 \(\|A_z\|_{2\to2}\le\sqrt{1-\delta_z}\)。但是完整算子为 \(\mathcal T=A_z+B_z\)，B_z 正好是 (6) 的 M_w 项，并满足 B_z1=1−a_z。省掉 B_z 才会把常数也严格压低。另一个面同理。

A_z 的输出一般只是边界可测函数；仅在另一坐标作全纯延拓不证明它关于 a 也是全纯。下一节的 Hardy 保持性使用**完整** (6)，不对单面强加此性质。

## 3. 真正可支付的严格 L² 界及 Hardy 保持性

先把 t∈Γ* 反射成 y=\bar t∈Γ，记 (5) 的推前为 Π。原 μ 的反射不变性与调和测度的共形自然性使 Π 对称，且两个边缘均为 ω。相应 Markov 算子 K 在 L²(ω) 上自伴。若 Jg(y)=g(\bar y)，则 J 是两边界 L² 间的线性等距映射，\(\mathcal T=KJ\)。这里没有用复共轭冒充线性操作。

取 K*⊂⊂G*，使

\[
E=\{(b,c,r)\in M_z:c\in K^*\},\qquad\mu(E)>0,
\]

并令 ξ 为 μ|_E 的 b 边缘。则 0≤ξ≤ω，ξ(Γ)>0。Harnack 比较给统一 ε>0，使 ω_{G*}^c≥εω* 于 K*。E 与其反射位于两个不交 Mixed 面，因此 (6) 中的两项同时给

\[
\Pi\ \ge\ \varepsilon(\xi\otimes\omega+\omega\otimes\xi).
\tag{10}
\]

这是真正来自原 μ 的下界。紧集只用于抽取一个正质量片段，没有截断或替换其余 μ。

对 \(f\in L^2(\omega)\)、\(\int f\,d\omega=0\)，对称性给

\[
\begin{aligned}
\|f\|_2^2\pm\langle Kf,f\rangle
&=\frac12\int|f(a)\pm f(y)|^2\,d\Pi(a,y)\\
&\ge\varepsilon\left(\int|f|^2\,d\xi+\xi(\Gamma)\|f\|_2^2\right)
\ge\delta\|f\|_2^2,
\qquad\delta=\varepsilon\xi(\Gamma)>0.
\end{aligned}
\tag{11}
\]

两种符号同时控制谱的两端；由自伴性得到

\[
\boxed{\ \|K|_{L^2_0(\omega)}\|\le1-\delta,
\qquad
\|\mathcal T|_{L^2_0(\omega^*)}\|\le1-\delta<1.\ }
\tag{12}
\]

这是本件的条件性短论证，未提交为 fact。δ 依赖原对与所取正质量紧片，不给障碍族的一致界。常数仍有范数比一；本件也没有证明中心化部分 \(\mathcal T_0\) 必不为零。不能把“一个已定义的传递算子”再提升为“已检测到非零物理传递模态”。

**完整算子确实保持正确的 Hardy 空间。** Γ 为单个 Jordan 壁，故 \(\widehat G=G\cup\{\infty\}\) 为球面上的单连通 Jordan 域。选共形图 χ:\(\widehat G\to\Delta\)，χ(x₀)=0；反射域取 χ*(w)=\overline{χ(\bar w)}。以 ω、ω* 定义 H²(G)、H²(G*)，即对应圆周 H² 的边界空间；H²₀ 表示在基点取零。H∞ 使用同一域，故无穷远可去。

对在两域闭包连续的有界全纯 F、G₁，(5) 和原盘上的有界全纯乘积均值给

\[
\int F(a)G_1(t)\,d\Lambda
=\int F(b)G_1(c)\,d\mu
=F(x_0)G_1(\bar x_0).
\tag{13}
\]

先用这类连续测试，避免臆定任意 H∞ 函数沿坐标到达的边界路径。取 F=χⁿ、n≥1，得 \(\int\chi^n\mathcal TG_1\,d\omega=0\)。拉回圆周后，这正是 \(\mathcal TG_1\) 的负 Fourier 系数全为零，所以其属于 H²(G)。由解析多项式的 L² 稠密性及 (7) 的收缩界，

\[
\mathcal T:H^2(G^*)\longrightarrow H^2(G),
\qquad
\mathcal T:H^\infty(G^*)\longrightarrow H^\infty(G).
\tag{14}
\]

后一项以有界径向逼近与 L² 收敛取得，保留原 ∞ 范数界。调和代表在墙上 ν≪ω、在域内按其实际值取值，使 (13) 对有界 Hardy 测试的极限也合法。伴随 \(\mathcal T^*\) 同样保持反向 Hardy 空间。中心化 H² 上有 (12)，来回算子 \(\mathcal T^*\mathcal T\) 的范数至多 (1−δ)²。

这项保持性不需要假设单值壁对应或有限投影度数。它也说明本次负结论不能简单写成“测度分解必破坏全纯性”：单面算子缺这一步，但完整补全可支付它。

## 4. 为什么完整源零式不供应收缩的等号

这里能给一个不借助任意模型耦合的准确诊断。对上述有界全纯 F、G₁，定义内部调和方差

\[
V_F(b)=\mathcal H(|F|^2)(b)-|F(b)|^2,
\quad
V_{G_1}^*(c)=\mathcal H^*(|G_1|^2)(c)-|G_1(c)|^2.
\]

墙上方差为零，域内非负。若 F 非恒定，则 V_F 在 G 每点严格正：它是边界 F 对该点全支撑调和概率的方差；若为零，F 的边界值为常数，故 F 恒定。G₁ 同理。直接展开 (5) 得

\[
\boxed{
\begin{aligned}
\|F\|_\omega^2+\|G_1\|_{\omega^*}^2
 -2\Re\langle\mathcal TG_1,F\rangle_\omega
={}&\int|F(b)-G_1(c)|^2\,d\mu\\
&+\int_{M_w}V_F(b)\,d\mu
+\int_{M_z}V_{G_1}^*(c)\,d\mu.
\end{aligned}}
\tag{15}
\]

这保留两面与 corner。即使另有一个分离变量关系 F(z)=G₁(w) 在原 S 上成立，第一项确为零，**后两项仍存在，而且对非恒定函数严格正**。此判断先在闭包连续类直接成立；一般 H∞ 情形用有界径向逼近、基点取零的坐标自映射之 H² 收缩与源面边缘支配识别边界值。式 (12) 要求的能量损失恰可由它们支付，不形成矛盾。

算子层面也能看到同一断点：在 F(b)=G₁(c) 的附加假设下，(8) 只给

\[
A_zG_1=a_zF,\qquad
\mathcal TG_1=a_zF+B_zG_1.
\tag{16}
\]

要把后式写成 F=\(\mathcal TG_1\)，仍须证明
\(B_zG_1=(1-a_z)F\)。原关系仅识别 M_w 上的**内部值** F(b)，并不识别按 ω_G^b 补全后的每个壁值 F(a)。这正是 (15) 的方差项。没有理由删除它。

若实际完整两行能合法产生

\[
F_0=\mathcal TG_0,\qquad G_0=\mathcal T^*F_0,
\qquad(F_0,G_0)\ne(0,0),
\tag{17}
\]

其中两者在相应 H²₀，(12) 就会矛盾。但 (17) 在这里仅用于标出**第一未付箭头的精确内容**，不是提出 worker-ready 命题。我们尚无从 (3) 推出它的独立机制；以“实际源应满足 (17)”作为前件只会预付目标。

更实际地，(3) 连 (15) 的分离变量前件都尚未提供：

| 原对象 | 已有合法作用域 | 进入 (7)/(14)/(17) 时缺的内容 |
|---|---|---|
| q、\bar q 的完整壁迹 | C∞(Γ)，因而也在 L²(ω) | 一般不是单坐标全纯函数的 Hardy 边界值；即便取 Hardy 投影，也没有 q 或其投影等于传递结果的源关系。 |
| p、p⁻¹ | 原 S 上的指定非零全纯函数 | 单坐标因子 exp(λz)、exp(ηw) 在完整外域无界；两行不是一个一坐标边界函数的 Markov 平均。 |
| J(t_a)、E_k(t_a)、T_a 及完整源积分 | 两独立坐标加真实层的联合源函数 | 不能将全壁 a 积分换成条件 c 分布；无现成的正概率核表示，且 r 不能被 (5) 的投影丢掉。 |
| ρ/(z−a₀)、ρ/(w−\bar a₀) | 合法有界单坐标测试 | 可用 (13)；没有从物理源产生非零固定向量。 |
| 1/(1+R−2logρ) | 合法有界函数，定义在原 S | 一般不下降为单坐标函数；没有对 (7) 的自然输入／输出对应。 |

所有这些区别都在原源与原 μ 上作出；没有自由密度或反例耦合替代。

**Helmholtz 与调和延拓的错位。** 补全 (5) 解的是 Δh=0 的正 Dirichlet 问题。物理场满足 (Δ+k²)U=0，其复化满足 \(4U_{zw}+k^2U=0\)。即使边界数据光滑，物理 Helmholtz 延拓也不是 \(\mathcal H\)。其平方模在实平面满足
\(\Delta|U|^2=2|\nabla U|^2-2k^2|U|^2\)，没有本机制所用的统一次调和符号。另一方面，固定另一复坐标的完整核虽然全纯，却没有整个外域上的有界性／调和概率表示。二者都不能通过“全纯延拓”四字互换。

**完整源补偿仍明确存在。** 独立采用稿 §7 在原真实整数 n 上给

\[
\begin{aligned}
M_z:\quad 0&=U^{ie}-\frac i2A_t[q]-\frac{in}2H,\\
M_w:\quad 0&=U^{ei}+\frac i2A_u[q]-\frac{in}2H,
\end{aligned}
\tag{18}
\]

并有同一 n 下的 \(U^\#\)、\(\bar q\)、\(H^\#\) 两伙伴。\(A_t[q]=\int_t^T J(t_{\gamma(s)})q(s)ds\)。Corner 方程是有向弧积分加同一整数的整壁圈数，亦保留。(18) 中 n 由到达尾决定，不能在做条件期望后重选。已读 C010 消费者还保留完整 cycle 上的复合、弧导数及正周期；本件没有改变其周期类别，也没有在材料内部凭空定义 U^{ie} 的全域复合。

即使将来另付所有必要可积性，(15)、(18) 的有限补偿仍不会自动消失。本轮不把这些项再命名成一个“应小于零”的算子负载，然后将反号愿望视为新估计。

## 5. 窄范围 primary 核查

先完成上述原接口阅读，再检索。两次 `search_arxiv_theorems` 查询针对 Hardy／Markov 保持性与双圆盘表示测度；返回主要是 Cowen–Douglas 或相邻算子类，未给适用源消费者，故转向精确作者／原论文搜索。未据弱命中宣称文献不存在。

以下版本与明确段落已读；外部结果都是适用性参照，**不是新原生前驱**。本节不引述长段原文。

| Primary、版本与定位 | 精确内容／证明机制及接口判断 |
|---|---|
| Eric A. Nordgren, *Composition Operators*, Canadian J. Math. 20 (1968), 442–449；[出版者 PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7A8444238EA2A78F670EB83B800B5EBE/S0008414X00051786a.pdf/div-class-title-composition-operators-div.pdf)。读 §1 Lemma 1、Theorem 1 与推论，§2 Lemmas 2–5、Theorem 2。 | 本文从 outset 假设 φ 为非恒定 inner function；边界推前密度为 P_{φ(0)}，故 L² 范数为 √((1+|φ(0)|)/(1−|φ(0)|))，φ(0)=0 时等距。证明是 Fourier 矩识别与 Poisson 密度界。不能把“非恒定／解析”当作严格性；原 S 也没有给壁间单值 composition symbol。我们的 (11) 使用实际 Mixed 的正核片段，而非套用内函数等距结论。 |
| Jonathan E. Shapiro, *Aleksandrov measures used in essential norm inequalities for composition operators*, J. Operator Theory 40 (1998), 133–146；[期刊 PDF](https://jot.theta.ro/jot/archive/1998-040-001/1998-040-001-006.pdf)。读 §§2–3、§4 Theorem 4.1／Corollary 4.2 的陈述及引用范围、§6 Theorem 6.1 与证明。 | Clark 族来自每个 λ∈∂Δ 的 Re((λ+φ)/(λ−φ))；它不是两坐标 log 的那两个 Herglotz 测度。Thm 6.1 给 \(\|C_\phi\|_e^2\ge m\{|\phi_b|=1\}\)；证明对 Clark 绝对连续质量作平均。下段给此下界在实际坐标上的直接测试。没有把文中所引用 Cima–Matheson 全定理称作本轮亲读原证明。 |
| Jun Soo Choa, Hong Oh Kim, Joel H. Shapiro, *Compact composition operators on the Smirnov class*；1998-09-03 作者稿，正式发表于 Proc. AMS 128 (2000), 2297–2308；[作者 PDF](https://users.math.msu.edu/users/shapiro/pubvit/Downloads/Smirnov/Smirnov.pdf)。读 Thm 1.1、§§2.3–2.4、2.6–2.7，§4 的 (a)⇒(b)、(b)⇔(c)。 | 对已给的全局全纯自映射 φ，Cφ 在 N⁺ 的相应有界／紧性质与在任一有限 p 的 Hᵖ 上紧性等价；证明使用对数调和上界、径向逼近及 harmonic h¹ 的绝对连续像。这里的 N⁺ 是对数拓扑类，绝非 H¹；从若干指定坐标 log 消失奇异部分，不能推出 Cφ 对**全部** N 的像在 N⁺，更不能推出源核属于 H²。 |
| T.-C. Dinh, L. Kaufmann, H. Wu, *Dynamics of holomorphic correspondences on Riemann Surfaces*, arXiv **1808.10130v1** (2018-08-30)；[原文](https://arxiv.org/abs/1808.10130v1)。读 §1 定义／Thms 1.1–1.2、Prop 2.1 完整证明、Def 3.1、Prop 3.3 及 Lemma 3.4 的完整证明。 | 对紧 Riemann 面上两投影有限同度 d 的解析对应，d⁻¹f* 在 L² 一形式上收缩；等号需所有局部分支拉回该形式相等。d≥2 且 non-weakly-modular 时范数严格小于一；证明由分支差平方控制近等号，再取紧概率极限。原 S 只有产品内部紧集上的正规化 properness，未给紧对应、两坐标有限同度或 non-weak-modularity；μ 的边缘支配也不是该文的两投影 pullback-equality 定义。不能直接调用。 |

arXiv 页面本次只列 v1；作者主页列 Dinh–Kaufmann–Wu 的 2020 International Journal of Mathematics 正式版本，本次定理号严格按已下载的 v1。针对该文与 Choa–Kim–Shapiro 的定向勘误检索未找到修正记录；不将此有限检索写成全库无勘误保证。当前 GUIDANCE 的 do-not-cite 条目未涉及上述四文。

**一个实际的 composition 检查。** 取 \(\phi_z=\chi\circ Z\)、\(\phi_w=\chi^*\circ W\)，它们是原覆盖圆盘上的自映射，且在零点取零。对有限原端点，

\[
m\{|(\phi_z)_b|=1\}=\mu(C_0\cup M_z)>0,\qquad
m\{|(\phi_w)_b|=1\}=\mu(C_0\cup M_w)>0.
\tag{19}
\]

因此两坐标的 composition operators 都**不紧**。直接核查是：单项式 ζⁿ 在 H² 弱趋零，而 \(\|\phi_z^n\|_2^2\to\mu(C_0\cup M_z)>0\)，w 同理。这也精确排除了把 native45 当成“该坐标全部 Clark 奇异测度消失”的读法。(19) 不否定 (12)：坐标拉回 Cφ 与经过两面补全／分解的 \(\mathcal T\) 是不同算子。

## 6. 连通源、历史正面机制与停止位置

单个完整 Jordan 壁在本件中有三个明确用途：所有源点共用规范零绕数对数，从而维持 (3) 的真实层；球面补上无穷远后的单连通外域使 (13) 的 Fourier 消去确实识别同一个 Hardy 空间；光滑完整壁的调和测度与完整原源使用同一支撑，且有连接外域上的 Harnack 比较。后两项支付的是算子／函数类接口，**没有支付 q 的新物理约束**。严格性本身来自原 μ 的 Mixed 片段和反射，不能归功于一个未证明的源唯一性不等式。

R002 已审的非零 incoming 类继续保留：其带阶乘衰减整角密度的波类不是本文 H²(ω) 的同义词。已有同单位入射分支差总系数为零；本件没有导出一个总 incoming 系数非零的合法新关系，也没有将旧商类强行当作 (17) 的非零向量。来源与原审查按 [planar_positive_history_coverage.md](planar_positive_history_coverage.md) 的 R002／E02H 条目保留；没有重做该历史源类证明。

R012 的单色全核成功测试不受影响，本件没有重做两色极化。C093–C095 的局部逆、同一单位平面的有限照射及联合反馈仍是必须保留完整补偿的正面基准；(15)、(18) 与它们没有冲突。这里没有声称三维机制是二维反例，也没有作物理构造。

**停止位置：** 原 μ → 有界耦合 → Hardy 保持性 → 严格中心化 L² 收缩，这些条件性箭头可以在本件内精确写出；“完整实际源两行 → 非零等号／固定向量”没有得到。它既不是欠一个通用谱隙定理，也不是先前的半阶矩问题换名。即使补齐无界核的可积性，有限调和方差、真实 sheet 与全源补偿仍需另行处理。

不建议把 (12) 单独送审或将 (17) 的愿望作为新 worker probe。再访应以已出现的实际源关系为触发：它须保留 (3)/(18) 全部项，落在已定义的空间，并独立说明为什么 (15) 的补偿不能支付收缩损失。本文没有这一输入，也不据此宣布整个 M 路线不可能。

## 7. 实际阅读与产物账本

| 对象 | 本次实际阅读范围／等级 |
|---|---|
| 固定 PROBLEM、当前 expert_guidance/GUIDANCE、指定 task | 全文；OPERATOR 当前语言／时区与启动说明。历史旧阶段控制不用于此有界任务。 |
| Native e4、native45 | `fact_get` 成功，完整陈述已读；接口按准确范围使用。工具取得证明不等于本件重审证明；不声称重做其 JP／Hankel 链。首次显式 project 参数调用失败，去掉该参数后使用本 helper 已绑定项目成功读取，没有操作服务或 gate。 |
| GM de9b90e91fe73c7c | 完整 statement；proof §§3–9 全文：原非退化芽选择、完整组件／源式、有限角端点、单侧迹／真实层、边缘与反射、Green means。未重审 §§1–2 的完整几何，也未重复 §§10–14 的 C-v2 alternative。 |
| GM 3253f56f1eba528f 与 native62d3bf00a06845a8 | 元数据／状态与 adopted proof §§7–9 全文，含两 source faces 的符号、corner 与整壁圈数。开始时条件采用；封稿前从原生事实图确认接受，陈述完全一致，完整证明仅末尾空白不同。只读取结果，不触碰 max2 的独占 gate。 |
| zero_loss_original_source_consumer_audit.md | 1–100、140–204 行；精确边缘再分配、完整源与 cycle 消费者。既有矩障碍不重证。 |
| common_factor_downstream_audit.md | 26–60、145–185 行；N⁺ 的范围、全周期及全部补偿。 |
| two_color_joint_source_pairing_audit.md | §§6.5–8；已知 Gram／极化的欠项与停止条件。未声称本轮另读全部原稿。 |
| planar_positive_history_coverage.md | R002、R008、R012、R014 等表格与相应来源绑定；定向源类／正面机制核对，不作新历史验收。 |
| GM 4ef007853b3eb38a | 完整 metadata／摘要，complete_argument §§1–2、5–6；已知 unweighted return contraction 不当作本轮新发现。其首退出／尾部任务与本文的壁上耦合不同，本件不接管。 |
| atomic_two_phase_source_class_audit.md | 定向 §6–7；213 行原件未改。保全 SHA256：`96fdeab3f22fb57007c6a8b1dd02cfb3712e24dc5e0c0f267b11491feb715c63`。 |
| Primary 四文 | 精确范围见 §5。新存 `1808.10130v1.pdf/.txt`、`nordgren-1968-composition-operators.pdf/.txt`、`shapiro-1998-aleksandrov-measures.pdf/.txt`；复用已有 `choa-kim-shapiro-1998-smirnov-author.pdf/.txt`，未重复提取。PDF 下载／文本提取是文献读取，不含数学计算。 |

本文仅新增本筛查笔记及三份公共 primary 的本地阅读副本。未改旧原子报告、ROUTES、SURVEY、任务、事实图或全局／工人私有记忆。max／max2／max3 与 sub2／sub3 的既有任务保持其原边界。
