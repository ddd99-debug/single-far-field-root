# U1：三次流函数商与 u⁴ 方程的完整光滑匹配——来源适用性审查

2026-10-22，香港时间。任务：`tasks/helper_cubic_stream_smooth_matching_20261022.md`。
执行者：sub2，同一已释放 U1 份额。**全文 ADVICE，未经本项目 verifier；没有新 fact、提交、派工或 gate。**

**交付结论：找到了一项此前任务入口未列出的、真正适用于真实拉回系数的角点有限正则性工具：Cora–Fioravanti–Pagliarin–Vita，2511.16516v1，Theorem 1.2。它允许两个指数都是 4，允许非偶变系数，并包含顶点。其结论是每个象限闭包上的 C¹,α 正则性，不是两个完整半域的 C∞ 存在与匹配。全文核对后，没有找到支付后一箭头的来源。本轮建议新增 worker 探针为 0；max2 继续拥有实际构造及耦合估计。**

不能把这个结论简化成“权不在 A₂，所以没有理论”，也不能把新找到的角点 Schauder 估计升级为 QCE 反模型。下面给出准确系数、可用范围及第一未付条件。

## 1. 消费对象、证据和阅读范围

已读根 `PROBLEM.md`、`OPERATOR.md` 当前覆盖、`expert_guidance/GUIDANCE.md` 和本任务。保持原固定正 k、原题完整几何及 C/U 各半方向。本任务只审查 QCE 的局部理论接口。

直接读取作者稿 `workers/max2/drafts/QCE_quadratic_complete_walls_failure.md`：§§1–6、8–9；其中 §§2–3 的完整除法与可逆方程、§5 的跳跃诊断、§6.2 的明确标量模型是本轮实际消费对象。§7 的其他坐标诊断不作为新前提。文件 SHA256 实测仍为

`adbb192e1d6645d818cc59e2cf66650a45289ff848a228bfc58d5f521fb76fab`。

不是根据 848 行 worker report 的摘要继承正确性，也不重复 main 已完成的整稿审查。对本轮所需的乘积法则、完整壁除法的使用位置、正 k 项及模型的平坦余项作了定向核对；以下均保持作者/咨询等级。

保留的历史接口是：R001 的两完整壁和隐藏流体，R010 的共同形式 jet 及五阶条件，R013 的有限实际纤维和原场芽。定向读取现有 `history_r017_interfaces.md`、`planar_positive_history_coverage.md` 的对应接口，以及 `crossing_common_germ_rigidity_audit.md` 的实际入口与曲壁局部机制。没有重审它们的全部历史证明，也没有把三维 C093—C095 或新的 SECTION 局部可解性改写为原题反例/唯一性。局部共同零曲壁本来就可以有多个同频解析解，不能因标准径向提升失败而宣布曲壁局部不可能。

共享记忆搜索连续返回 `Error executing tool gm_search`，因此未把搜索错误解释为“没有已有结果”；本轮依照明确指定的原稿、SHA 和已存在的公共报告读取。没有读取任何 worker 私有 memory。

## 2. 真实壁坐标中的算子与边界数据

用作者已建立的完整壁图。物理点写为 \(x=\Phi(s,t)\)，

\[
Q_1=\{s>0\},\qquad Q_2=\{t>0\},\qquad
Q_{\mathrm{act}}=Q_1\cup Q_2,
\]

缺失象限是 \(s<0,t<0\)。以下函数只须在两个完整闭半方域上光滑并在实际开重叠一致；**没有假设它们在缺失象限解 PDE**。

令

\[
u\circ\Phi=st\,a(s,t),\quad a(0)\ne0,\quad
g=(D\Phi)^T D\Phi,\quad m=|\det D\Phi|,
\]
\[
q=s^4t^4,\qquad \mu=ma^4,\qquad M^{ij}=\mu g^{ij},
\]

其中 \((g^{ij})=g^{-1}\)，\(w\) 以下表示 \(w\circ\Phi\)。真实方程准确成为

\[
\boxed{\partial_i(qM^{ij}\partial_jw)=3k^2q\mu w.}\tag{2.1}
\]

即通量的两个分量分别是

\[
q(M^{ss}w_s+M^{st}w_t),\qquad
q(M^{st}w_s+M^{tt}w_t).
\]

除去权、仅在 \(st\ne0\) 写出非散度形式，得到

\[
g^{ij}w_{ij}+b^jw_j
+\frac4s(g^{ss}w_s+g^{st}w_t)
+\frac4t(g^{st}w_s+g^{tt}w_t)-3k^2w=0,
\tag{2.2}
\]
\[
b^j=\partial_i g^{ij}+g^{ij}\partial_i\log\mu.
\]

乘 \(st\) 后所有系数光滑；这给可在整条壁上读取的退化方程。完整正则壁上的条件是

\[
g^{ss}w_s+g^{st}w_t=0\quad(s=0,t\ne0),
\qquad
g^{st}w_s+g^{tt}w_t=0\quad(t=0,s\ne0).
\tag{2.3}
\]

它们正是物理 \(\partial_\nu w=0\)，不是任意壁图中的 \(w_s=w_t=0\)。此外，这些条件由光滑方程继承，不是给自由壁另加的一条独立律。

二阶调和首项保证两切线正交。可归一化图的线性部分，使 \(g^{ij}(0)=\delta_{ij}\)。因此

\[
M=M^T>0,\qquad M^{st}(0)=0.\tag{2.4}
\]

**它不保证 \(M^{st}(0,t)=0\)、\(M^{st}(s,0)=0\)，也不保证任何全轴偶性。** 完整 Jacobian 与单位因子 \(a^4\) 都留在 (2.1) 中。把它直接换成 \(\operatorname{div}(s^4t^4\nabla w)\) 会改变方程。

## 3. 新找到的精确正项：2511.16516v1

原始来源：[G. Cora, G. Fioravanti, F. Pagliarin, S. Vita, *Regularity for elliptic equations with monomial weights*, arXiv:2511.16516v1](https://arxiv.org/abs/2511.16516v1)，2025-11-20。本轮下载 PDF、提取一次文本，并**全文阅读 55 页**；包括 §2 的变系数反射、§3 的能量空间、§4 的逼近、§5 的 Liouville 定理、§6 的完整 C¹,α 证明及 §7 的高阶结论。文件在 `literature/papers/2511.16516v1.pdf`、同名 `.txt`。

### 3.1 Theorem 1.2 的前件实际通过了什么

其区域是一个正交 orthant，权是 \(\omega=\prod y_i^{a_i}\)，每个 \(a_i>-1\)。方程有普通右端和散度右端，平面各面的自然 conormal 条件通过弱式编码。Assumption 1.1 要求一致椭圆性，以及不同退化法向之间的矩阵项在相交平面上为零；涉及不退化切向块时另有相应对称条件。

对本题每个实际象限，取 \(d=n=2\)、\((a_1,a_2)=(4,4)\)、系数矩阵 \(M\)。由于 (2.4)，其法向交叉条件恰在唯一交点满足；不存在需要另外检查的切向块。**论文没有要求 \(M^{st}\) 在整条轴上为零，也没有要求整个矩阵偶对称。** 这是可用的正面区别。

Theorem 1.2(ii) 给弱 conormal 解直到角点的 \(C^{1,\alpha}\) 估计。直接右端写为 \(f=-3k^2\mu w,F=0\) 时，需核对其 \(L^p(\omega)\) 条件；在二维的有效维数为 \(2+4+4=10\)，要求 \(p>10\)，并有相应的 \(\alpha\le1-10/p\)。不能在尚未取得有界性时直接宣称 \(f\in L^\infty\)。

### 3.2 正 k 项可准确保留，不是有限正则性工具的障碍

有一个不丢势项的适用性检查。引入一个辅助实变量 \(\tau\)，令

\[
\mathcal W(\tau,s,t)=\cos(\sqrt3 k\tau)w(s,t),\qquad
\mathcal M=\begin{pmatrix}\mu&0\\0&M\end{pmatrix},
\tag{3.1}
\]

矩阵按 \((\tau,s,t)\) 排列。由 (2.1) 直接得到

\[
\operatorname{div}_{\tau,s,t}(q\mathcal M\nabla\mathcal W)=0.
\tag{3.2}
\]

这里 \(\partial_\tau^2\cos(\sqrt3k\tau)=-3k^2\cos(\sqrt3k\tau)\)，故抵消符号准确。\(\mathcal M\) 一致正定、光滑，切向交叉块为零；在交轴上仍满足 Assumption 1.1。若 \(w\) 已是一个象限上的加权弱 conormal 解，则乘积在小圆柱、再限制到三维角球上满足该文齐次问题。因 \(f=F=0\)，可使用 Theorem 1.2 的有限正则性结论，然后限制 \(\tau=0\)。这是咨询层面的精确来源接入，不是新增物理测量或一个新的散射入射。

所以本轮不能以“论文齐次、本题有 \(3k^2w\)”为理由彻底排除 Theorem 1.2。真正缺失的是后面的全阶匹配。

### 3.3 全文证明在哪里停止

§4 的逼近与 §6 的吹胀论证都在**同一个 orthant** 上进行。§3.6 明确区分 orthant 内的 Poincaré–Wirtinger 性质与跨越超退化面的情形。§3.2 的空间分解也允许能量解在指数至少 1 的面两侧分离。该理论不会从变分能量中自动取回跨轴迹相等。

§2 Remark 2.2 反射系数使用

\[
M^\dagger(s,t)=R_sM(-s,t)R_s,
\qquad R_s=\operatorname{diag}(-1,1).
\tag{3.3}
\]

这产生一个新系数方程；即使只求反射后的连续性，也须在该轴上消去混合行/列。真实另一侧已给定的 \(M(s,t)\) 不一定等于 (3.3)。同理，反射构造的 \(w^\dagger\) 不一定是实际另一个半域的解。§2 为获得 C¹,α 而冻结系数并作局部变换，随后极限回到原 orthant，**没有声称所得正则性是 C∞ 或保留跨象限的真实识别**。

高阶部分的准确范围如下：

| 结果 | 额外结构 | 本题的未付条件 |
|---|---|---|
| Theorem 7.2 | 系数为标量 \(hI\)；\(h\in C^{2,\alpha}\)、正下界，且每面 \(\partial_{y_i}h=0\)；右端也满足 (7.2) 的轴条件及加权导数条件 | 一般 \(M=ma^4g^{-1}\) 非标量；这些面条件没有从 Helmholtz 自动推出；结论本身仅 C³,α |
| Theorem 7.4 | \(M=I\)、\(f=F=0\)，一个 orthant 的 conormal 问题 | 给 C∞；真实完整拉回矩阵不属于此类 |

Theorem 7.4 的关键是 \(G_iw=(\partial_{y_i}w)/y_i\) 仍解同类方程，只把对应权指数增加 2，再迭代。真实混合系数与非偶项使这个交换闭合不能直接沿用。不能把“系数 C∞”当成该证明允许任意变系数的替代前件。

**已付/未付：** 真实象限、真实角点、指数 4、非偶变系数及正 k 下的有限正则性，有可检查的来源接口；不同象限迹相同、全阶边界正则性、两完整闭半域相容解的存在，没有被这篇论文支付。

## 4. 两个五维径向变量：成立条件和弯壁诊断

### 4.1 标准模型为何可提升

直轴模型的归一化主部是

\[
L_0=\partial_s^2+\partial_t^2+\frac4s\partial_s+\frac4t\partial_t.
\]

对 \(X,Y\in\mathbb R^5\)、\(s=|X|,t=|Y|\)，函数 \(W(X,Y)=w(s,t)\) 满足

\[
(\Delta_X+\Delta_Y)W=(L_0w)(s,t).
\tag{4.1}
\]

\(L_0w=3k^2w\) 相应是十维 \(\Delta W-3k^2W=0\)，仍保留正 k。光滑径向提升要求 \(w\) 在两轴方向具有全阶偶延拓；仅 \(w_s=0,w_t=0\) 是一阶条件，不是全阶条件。

### 4.2 对真实散度矩阵，一个明确的充分接口

把 (2.1) 的系数直接提升成旋转不变十维散度矩阵，标准选择是

\[
\mathbf M_{XX}=M^{ss}(s,t)I_5,\quad
\mathbf M_{YY}=M^{tt}(s,t)I_5,\quad
\mathbf M_{XY}=\frac{M^{st}(s,t)}{st}X\otimes Y.
\tag{4.2}
\]

其转置给另一交叉块。对径向函数，十维散度恰还原 \(q^{-1}\partial_i(qM^{ij}\partial_jw)\)，势为 \(3k^2\mu(s,t)\)。若

\[
M^{ss},M^{tt},\mu
\quad\hbox{分别为 }s^2,t^2\hbox{ 的光滑函数},
\qquad
M^{st}=st\,\beta(s^2,t^2),
\tag{4.3}
\]

则 (4.2) 在所有轴上有光滑延拓；加上原一致椭圆性，可合法使用普通高维椭圆正则性。矩阵作用在径向子空间是原 \(M\)，在其余方向是两个正的对角系数，所以椭圆性没有隐含符号损失。

(4.3) 是本标准构造的可直接核查条件；不是宣称所有可能的奇异换元都必须有同一形式。原数据只给 (2.4)，远弱于 (4.3)。特别是 \(M^{st}(0)=0\) 不等于 \(M^{st}\) 可除以 \(st\)。在两半域上直接使用绝对值反射，还会抹掉原本不同的有符号坐标信息。

### 4.3 曲率已经产生真实非偶项

在一个非顶点的真实壁点取欧氏 Fermi 坐标 \((\ell,r)\)：弧长为 \(\ell\)，

\[
x=\gamma\(\ell\)+r n\(\ell\),\quad
g_{\ell\ell}=(1-\kappa r)^2,\quad g_{rr}=1,\quad m=1-\kappa r.
\]

约定 \(n'=-\kappa\gamma'\)。写 \(u=r b(\ell,r)\)、\(b_0=b(\ell,0)\ne0\)。沿壁 \(u=0\)，Helmholtz 方程在 \(r=0\) 给

\[
u_{rr}=\kappa u_r,\qquad
b(\ell,r)=b_0\(\ell\)(1+\tfrac12\kappa\(\ell\)r+O\(r^2\)).
\]

从真实权 \(m b^4\) 及真实度量得到

\[
M^{rr}=b_0^4(1+\kappa r+O\(r^2\)),\qquad
M^{\ell\ell}=b_0^4(1+3\kappa r+O\(r^2\)).
\tag{4.4}
\]

因此零壁上 \(u\) 解同一 Helmholtz 并不令这些系数的奇法向 jet 消失；非零曲率时，标准偶反射甚至产生一阶系数折角。这里没有删除 \(k^2u\)：它恰因 \(u=0\) 在这一级边界关系中为零，高阶方程仍含 k。

作者 §6.2 的壁在顶点对轴平坦，只说明顶点的全部 jet 与参考模型相同。它不说明穿孔壁上的曲率恒为零，也不说明整条轴的偶性成立。标准高维提升需要一个邻域内沿轴的兼容性，不是只检查顶点无限 jet。

(4.4) 是本轮的适用性诊断，**不排除其他经过证明的坐标/未知量变换，也不构成 QCE 不可能性定理**。已有解析曲壁局部例子正好要求保留这个范围。

## 5. 另外核对的来源及其精确缺口

### 5.1 单轴 even 理论不是两个真实侧的识别定理

[Y. Sire, S. Terracini, S. Vita, *Liouville type theorems and regularity of solutions to degenerate or singular problems, Part I: even solutions*, arXiv:1904.02143v2](https://arxiv.org/abs/1904.02143v2)，2020-03-23；正式刊于 CPDE 46(2), 310–361 (2021)。本轮读 §1 的 Theorems 1.1–1.3 及 Example 1.4、Assumption 2.1、Definition 2.10/Remarks 2.11，和 §7 **全文及 Theorem 7.9 完整证明**；没有声称全文重审 47 页。

Assumption 2.1 的矩阵满足反射协变 \(A(x,y)=JA(x,-y)J\)，且轴上法向是矩阵不变方向。Theorem 1.1/7.9 的全阶结果使用 \(A=I\) 和 even 解/数据；§7 开头明确了所用的常系数范围。其 \(G=\partial_y/y\) 与加权导数的交换是高阶机制。正文说可以考虑更适当的光滑矩阵，并不是已经给出允许本题两轴任意非偶 \(M\) 的定理。

Remarks 2.11 的能量空间在超退化情况下分为两侧直和，与作者 §5 的跳跃诊断吻合。这里引入 even 条件正是选择了跨侧识别，不能据此证明原有真实两侧自动识别。重复应用单轴定理还会把另一退化轴放进“普通一致椭圆系数”，在顶点失去该前件。

### 5.2 允许奇异结点的 nodal-weight 理论：连续性与满域仍在前件中

[S. Terracini, G. Tortone, S. Vita, *A priori regularity estimates for equations degenerating on nodal sets*, arXiv:2404.06980v3](https://arxiv.org/abs/2404.06980v3)，2025-07-24。当前 v3 将原稿内容拆分；不能依旧搜索摘要报告其维数范围。本轮核对 (1.4)–(1.7)、Theorems 1.2–1.4、Definition 2.3、§4.1 的 Theorem 4.1/Lemma 4.2 **完整陈述与证明**，以及 §4.4 的覆盖收尾；未重审 §4.2–4.3 全部逼近引理。

这是不同于已排除 2311.06846 的来源：它确实允许奇异结点。其 \(a\ge0\) 的二维 Theorem 1.4 把**已经连续**的加权解提高到 C¹,α；Theorem 4.1 在底层矩阵行列式常数且更光滑时给更高阶正则性。证明把每个 nodal domain 送到半平面，然后用既有连续性与 gluing lemma 接合。它没有先构造跨 nodal set 连续解。

底层 \(u\) 须在整个球内满足 \(\operatorname{div}(A\nabla u)=0\)，并且同一个 \(A\) 出现在 \(\operatorname{div}(|u|^a A\nabla w)=0\) 中。本题的 Helmholtz u、势项和缺失象限不能直接满足这些条件。常见的正 Helmholtz host 只使 \(u/\psi\) 成为 \(\psi^2I\)-harmonic；该矩阵行列式 \(\psi^4\) 不恒定，且不能把 w 的真实方程无代价改成同矩阵的齐次加权式。

还有一个准确但不闭合的势项检查：在辅助变量 \(\tau\) 上取

\[
\widetilde u=e^{k\tau}u,\qquad \widetilde w=e^{-k\tau}w.
\]

则 \(\Delta_{x,\tau}\widetilde u=0\)，且

\[
\operatorname{div}_{x,\tau}(\widetilde u^4\nabla\widetilde w)
=e^{3k\tau}\bigl[\operatorname{div}_x(u^4\nabla w)-3k^2u^4w\bigr]=0.
\tag{5.1}
\]

这个提升保留了指数和符号，却把问题变成三维，顶点仍在三扇区乘区间的边界。它既不满足当前 v3 的二维高阶定理，也没有补成完整球。故不因看到“nodal set、任意 a”而套用。

### 5.3 正规奇椭圆的另一种现成存在结论：indicial 前件不符

[Q. Han, J. Xie, *Optimal Boundary Regularity for Uniformly Degenerate Elliptic Equations*, arXiv:2411.16418v1](https://arxiv.org/abs/2411.16418v1)，2024-11-25。这是作者的综述及其 PDE 推导；本轮读取 §§1–2 的模型、Theorems 2.2–2.3 的完整条件，及 §7 Theorem 2.3 的完整存在证明。没有把综述当作整个 normal-crossing 问题的现成原始定理。

其算子为 \(\rho^2a_{ij}\partial_{ij}+\rho b_i\partial_i+c\)，要求一个边界定义函数 \(\rho\) 的梯度非零。Theorem 2.3 要求边界上 \(c<0\) 且相应 indicial 多项式在正指数处为负；边界值由 \(f/c\) 确定。

本题在一个正规壁附近乘 \(r^2\)，法向模型为

\[
r^2\partial_r^2+4r\partial_r+\text{切向项}-3k^2r^2,
\qquad I(\zeta)=\zeta(\zeta+3).
\tag{5.2}
\]

边界 \(c=0\)，根为 \(0,-3\)，与上述存在定理前件不同。\(k>0\) 也不会令 \(c|_{r=0}<0\)。在交点取 \(\rho=st\) 更不是合法单边界定义函数，因为 \(\nabla\rho(0)=0\)；若只取 \(\rho=s\)，另一轴的 \(1/t\) 漂移仍奇异。该来源不能支付双轴平坦修正。

已检索 2411.17016 的题名/摘要作为邻近方向，未全文读、未引用其定理作判断。旧 Briot–Bouquet/Tahara/双曲 Fuchs、2311.06846 和两个比值论文的已知不适用范围不再作为本轮新发现。

## 6. 形式解、Borel 实现和明确标量模型的平坦修正

### 6.1 “任意形式正解都收敛”不是合法目标

即使对两直轴的解析 Bessel 模型，正的常数项不限制所有高阶自由系数。正规多项式递推有不断出现的齐次自由项；可以把这些自由系数选成零收敛半径的形式级数。全阶偶且光滑的真实解若能作 (4.1) 的提升，则满足解析常系数椭圆方程，受到真正的解析性约束。因此形式解/Borel 函数本身绝不能替代 PDE 解。

这是对“任意形式 jet 的无条件实现”这一过强接口的诊断，不是本题特定残差不可解的证明。一个对所有平坦右端、所有给定 jet 都有效的匹配平坦右逆，也不能仅由普通 Borel 定理获得；否则上述不收敛的齐次形式解也可被实现。

### 6.2 对作者 §6.2，无须把 jet 收敛再当作第一障碍

作者的特定标量场是

\[
u=u_0+\varepsilon,\qquad
u_0=\sin(kx/\sqrt2)\sin(ky/\sqrt2),\qquad
\varepsilon=\Re W,
\]

其中 \(\varepsilon\) 在实际闭三扇区至顶点的所有导数平坦，且解同一 Helmholtz 方程。其完整壁是对轴平坦的扰动；这里不只是形式写下一个任意平坦函数。

参考 \(u_0\) 有解析的阶四独立同壁相位：可直接用作者 §5 的旋转、缩放版本。故由已核对的三次商公式，参考问题有 \(w_0>0\) 的解析芽。**选择这个已收敛的参考 jet 后，特定模型的首缺口是平坦修正及真实壁匹配，不必先去证明所有形式级数收敛。**

以物理坐标定义光滑退化算子

\[
P_u h=u(\Delta h-3k^2h)+4\nabla u\cdot\nabla h.
\]

令 \(w=w_0+h\)。精确修正问题是

\[
P_u h=R,
\qquad
R=-\varepsilon(\Delta w_0-3k^2w_0)
-4\nabla\varepsilon\cdot\nabla w_0,
\tag{6.1}
\]

还必须要求 \(h\) 在两个完整闭半域光滑、在开重叠相等并在顶点平坦。这样才保留 \(w(0)=w_0(0)>0\)。\(R\) 在顶点平坦，但这不足以调用一个任意光滑权右端的定理。

原因在于完整壁上的精确数据是

\[
4\nabla u\cdot\nabla h=R=-4\nabla u\cdot\nabla w_0,
\qquad
\partial_\nu h=-\partial_\nu w_0.
\tag{6.2}
\]

参考 \(w_0\) 的法向条件在参考轴上成立，未必在实际移动壁上成立。并且

\[
\operatorname{div}(u^4\nabla h)-3k^2u^4h=u^3R.
\tag{6.3}
\]

若除以权 \(u^4\)，普通右端是 \(R/u\)，不是 \(R\)。顶点平坦不蕴含 \(R\) 沿整条实际壁为零，故不保证 \(R/u\) 光滑或满足所需 \(L^p\) 条件。对指数 4，普通壁附近的典型 \(1/r\) 项只在加权 \(L^p(r^4dr)\) 的 \(p<5\) 范围可积，不能冒充 Theorem 1.2 所需的 \(p>10\) 数据。

可以把准确壁条件先做进另一个光滑种子，再检查其残差的可除性；但这是一项尚须实际证明的准备工作，之后仍有两个半域的匹配。本文没有替 max2 声称这一构造已完成，也没有提出一个另行派工的弱残差任务。

## 7. 匹配到底是怎样的条件

把实际三个象限记为 \(Q_{++},Q_{-+},Q_{+-}\)。各自求得一个弱 conormal 解，甚至各自 C∞ 到闭边界，也没有直接得到原来的两个完整半域解。

必须在实际内部半轴上满足

\[
w_{++}(0,t)=w_{-+}(0,t)\quad(t>0),\qquad
w_{++}(s,0)=w_{+-}(s,0)\quad(s>0),
\tag{7.1}
\]

并有相应的光滑拼接与顶点兼容。若已另证每片全阶光滑，正规壁处的方程可由共同迹递推法向 jet：在 Fermi 法向展开中主系数是 \(j(j+3)\)，正整数 j 无零因子。因此“所有法向 jet 相同”不一定是彼此独立的无穷多新数据；但**取得 (7.1) 的整弧迹相同和角点全阶正则性**仍然没有被能量条件提供。

从选取外截断弧数据再解各象限问题的观点，(7.1) 就是这些数据经各自椭圆解算子产生的轴迹必须相等。它依赖完整外弧数据和实际系数，是一个非局部的兼容条件；它不是新增物理观测，也不是比作者原两半域相容性更强的一条散射定律。仅指定 \(w(0)>0\)、相同顶点 Taylor 级数、自然零加权通量，都不等于整弧迹兼容。

作者 §5 的正 k 跳跃弱解已经说明能量空间不会强制 (7.1)。本文只用新来源的空间结构解释这一缺口，没有再生产一个同样的弱反例。对跳跃两侧选择相同常数或先对称反射，只有在真实系数具有相同对称性时才保持原 PDE。

## 8. 首未付箭头与交付边界

目前最准确的来源链是

\[
\begin{array}{c}
u=st a,\quad (\Delta+k^2)u=0,\quad \text{两个完整闭半域、真实重叠}\\
\Downarrow\quad\text{准确壁图与正交首项}\\
\partial_i(qM^{ij}w_j)=3k^2q\mu w,\quad M^{st}(0)=0\\
\Downarrow\quad\text{2511.16516v1 的可用正项，针对已存在的象限弱解}\\
\text{每个象限至顶点的 }C^{1,\alpha}\text{ 正则性}\\
\not\Downarrow\quad\text{没有可引用的来源支付}\\
\text{同一个正 }C^\infty\ w\text{ 在两完整闭半域及重叠上匹配。}
\end{array}
\]

对明确标量模型，最后一箭头可具体写成 (6.1)–(6.2) 的同一个平坦修正。它若完成，会支付作者说明的 n=4 QCE 局部反模型；不会自行产生原题同单位平面波、完整相等远场的两个合法障碍。

**新增 worker 接口：0。** 不把单象限正解、C¹,α、形式/Borel 解、已假定反射偶性的高维解，作为另一个弱版本派工。这里发现的有限正则性来源可以作为 max2 已有工作中的工具线索，是否实际需要由其完整构造决定。本轮不改作者稿、TASK、ROUTES、SURVEY、主记录或共享 stores。

## 9. 来源版本与检索账本

| 来源 | 版本核对 | 本轮实际读到的范围 |
|---|---|---|
| Cora–Fioravanti–Pagliarin–Vita | 2511.16516v1，2025-11-20；arXiv 当前仅列 v1 | 全文 55 页；本报告唯一声称整篇全文读完的新论文 |
| Sire–Terracini–Vita, Part I | 1904.02143v2，2020-03-23；arXiv 当前 v2 | §1 的 1.1–1.3、Example 1.4；Assumption 2.1；§2.5；§7 全文及 7.9 证明 |
| Terracini–Tortone–Vita | 2404.06980v3，2025-07-24；arXiv 当前 v3，页面关联 DOI 10.1016/j.aim.2026.110885 | 本报告 §5.2 指定结果与证明；没有冒称读完全文或正式排版版 |
| Han–Xie | 2411.16418v1，2024-11-25；当前 v1 | §§1–2 模型及 Theorems 2.2–2.3，§7 的 2.3 存在证明 |

以上四份 PDF 和提取文本均保存在 `literature/papers/`，没有重复下载已有同版文件。正文所有新坐标/势项/残差诊断是本轮自己的 ADVICE，不借外部定理名充当 native fact。

检索先尝试共享记忆；其错误已记录。Matlas 两次完整命题查询围绕“normal-crossing 正规奇椭圆的平坦余项实现”和“biaxially symmetric Helmholtz 的双轴光滑延拓”，结果未给出可用的匹配定理，随后使用公开网络检索。检索词还覆盖：monomial weights / orthogonal corners / conormal variable coefficients；beyond A₂ even regularity；nodal-weight Schauder；generalized biaxially symmetric Helmholtz；regular singular elliptic flat remainder。泛化双轴 Helmholtz 的基本解论文只成为线索，未导入任何未经全文核对的定理。

核对了四篇来源的当前 arXiv 版本，并检索相应 corrigendum/erratum；未发现本轮所用范围的单列更正。这里只报告检索结果，不声称文献中不存在别的定理或更正。旧审计已排除的来源没有重复计为新探针。

没有数学计算、fact_submit、额外 actor、gate、外发消息、账号/模型/Goal 变更。到此完成本次有界来源审查，自然交接。
