# U3：退化双壁交点的正则性机制与一手文献接口

2026-10-22，香港时间；sub1，同一 native home 的有界接续。任务：`tasks/helper_degenerate_corner_regularity_sources_20261022.md`。**全文为 ADVICE；文献适用性判断与下列坐标诊断均未经过本项目 verifier，不是新增事实。** 未新增 actor、gate、数学计算或主记录。

**结论：本轮没有找到能够从实际两相、两条完整光滑壁和真实三扇区直接推出 CE 的可用定理；也没有构造满足全部实际局部条件的非解析反模型。建议立即派工的探针为 0。** 这不是“退化 hodograph 没有理论”：有真正克服退化的正面机制，但逐项接入后，仍缺决定壁的完整估计或符合定理的退化结构。

本轮比旧 KN/KNS 审计增加的具体判断是：

1. 有限阶首项允许在实 blow-up 上使用加权变量；最低实相为二阶时，甚至允许一个普通的**梯度坐标**。所以“所有 hodograph 都因梯度为零而不合法”过强。合法坐标仍没有补出第四扇区，也没有自动固定两壁。
2. 最直接的极坐标系统是含完整角向二阶算子的锥型椭圆方程。它不满足已读 Briot–Bouquet 定理的横向导数消失条件，也不是光滑对称双曲 Fuchs 系统。这里找到了具体不匹配项，而非只说“尚无应用”。
3. 固定实际曲角域的经典展开可提供渐近结构；其一般光滑版本明确是形式展开。加权解析估计中的阶乘界带有随阶增加的径向权，不能直接给共同 Taylor 级数的收敛。
4. 有些 Fuchs 唯一性定理确实无需径向 Gevrey 界，不能一概排除；但它们仍需要统一横向全纯域、相应导数系数衰减，或真正的双曲能量结构。本题没有获得这些前提。

## 1. 保持的实际接口

沿用项目已有 [actual_corner_three_sector_continuation.md](/home/ddd/src/Pharos/runtime/projects/sff2d-connected/literature/notes/actual_corner_three_sector_continuation.md) 的记号与范围，不重做固定壁 SUCP、Vekua 反变换或 Watson 消费者。

\[
L=\Delta+k^2,\qquad H_j=B\cap G_j,\qquad
\Gamma_j=B\cap\partial D_j,\qquad \Omega=H_1\cup H_2.
\]

两原场在真实共同流体扇区相等，粘成同一复场 \(U=u_1+iu_2\)。每个限制在自己的完整闭半域光滑，且在自己的完整原壁为零。两条原壁横截；共同全 jet、两独立实相及每个非零实投影有限阶均保留。经常数相位调整，记两相首阶为 \(2\le m<n<\infty\)。三扇区切角为 \(\beta_*=2\pi-\alpha>\pi\)。\(k>0\)、原单位平面波、完整复远场及原几何量词没有改变。

CE 仍指同一原场在顶点的满圆盘同算子解析延拓。前报告把它分成：共同形式 jet 的收敛 (C)，以及收敛后真实两壁平坦系统 (F) 的平凡性。为避免把边界条件弱化，抄录后者的结构：

\[
\begin{aligned}
&LR_a=0\quad\text{于 }\Omega_\delta,\quad a=1,2,\\
&j_0^\infty R_a=j_0^\infty\delta_j=0,\\
&R_a(X_j(t,\delta_j(t)))
 =-\delta_j(t)A_{aj}(t,\delta_j(t)),\quad a,j=1,2.
\end{aligned}\tag{F}
\]

这里 \(V=v_1+iv_2\) 是原共同 jet 的解析和，\(R=U-V\)；\(X_j\) 是解析参考零壁的正常坐标，\(\delta_j\) 是实际壁的平坦位移，\(A_{aj}\) 是参考场的精确正常差商。\(R\) 是一个真实重叠场，不能在两半域独立选择。尤其 \(R\) 在实际壁上的迹一般不为零。以下任何正面工具都必须同时处理这两条壁、两实相及它们的域匹配。

已先读 [actual_corner_analytic_extension_audit.md](/home/ddd/src/Pharos/runtime/projects/sff2d-connected/literature/notes/actual_corner_analytic_extension_audit.md) 全文和 [mixed_source_free_boundary_applicability.md](/home/ddd/src/Pharos/runtime/projects/sff2d-connected/literature/notes/mixed_source_free_boundary_applicability.md) 的 KN/KNS、实际历史反馈及非局部响应部分。普通标量 hodograph 的非零梯度、额外解析边界律，以及 KNS 的完整覆盖条件之缺失，均视作已知审计结论，不重新领取为新进展。

## 2. 有限阶实际允许什么坐标

### 2.1 实 blow-up 可用；它不是自动解析化

在原欧氏极坐标写

\[
u_1(r,\theta)=r^m a(r,\theta),\qquad
u_2(r,\theta)=r^n b(r,\theta),\qquad D=r\partial_r.
\]

有限阶与单侧光滑性使 \(a,b\) 在相应实 blow-up 图中光滑至 \(r=0\)。每条完整壁必须保留两个半支 \(\theta_j^\pm(r)\)，并保留它们来自同一条穿过顶点的光滑曲线的兼容性。暴露半支是 \(\Omega\) 内部零弧，另外两个半支邻接缺失材料区；不能只留下后两个端边。

在每个物理图中，精确方程是

\[
\bigl((D+m)^2+\partial_\theta^2+k^2r^2\bigr)a=0,
\qquad
\bigl((D+n)^2+\partial_\theta^2+k^2r^2\bigr)b=0.\tag{2.1}
\]

每个真实壁半支同时满足 \(a=b=0\)；图的重叠处仍要求两个物理相逐点相等。两条完整壁及两半域的共同 jet 也必须保留。这确实是**有限个未知函数的局部 PDE 描述**，并非必须先引入无限个未知场。

首项在每个指定壁方向的角零点简单，因此 \(\partial_\theta a(0,\theta_j^\pm(0))\ne0\)。这允许在 blow-up 图上用 \(a=0\) 求光滑壁角，或局部用 \((r,a)\) 作坐标。它只解决坐标的可逆性；第二相仍是未知解，不能被当成一个预先给定的解析 Neumann 律。若把壁角冻结为已知系数，得到的系数仅有 C∞ 正则性；若把壁角保留为未知量，则仍须证明完整系统的覆盖或其他估计。

**第一项明确障碍：** (2.1) 中 \(\partial_\theta^2\) 的系数在 \(r=0\) 是 1，不随 \(r\) 消失。有限径向权没有把这项变成高阶小扰动。把一个角向函数称为“有限状态”不能将角向微分算子改成有限矩阵。

### 2.2 二阶首项有更强的合法梯度坐标，但壁仍是自由的

当 \(m=2\) 时，非零二次调和首项的 Hessian 非退化。可取一个仅用于坐标的相容 C∞ 延拓，应用逆函数定理；该延拓在缺失区**不被要求满足 PDE**。于是 \(y=\nabla u_1(x)\) 在小邻域内提供相容的光滑坐标，限制到两个原半域后保留真实重叠。

采用普通 Legendre 记号

\[
v(y)=x\cdot y-u_1(x),\qquad x=\nabla_yv,
\]

在变换后的真实三扇区域内得到精确局部方程

\[
\Delta_yv+k^2\bigl(y\cdot\nabla v-v\bigr)\det D^2v=0.\tag{2.2}
\]

第二相必须保留为 \(w(y)=u_2(\nabla v(y))\)。记 \(G=D^2v\)、\(J=|\det G|\)，其完整拉回方程是

\[
\operatorname{div}_y\!\left(JG^{-1}G^{-T}\nabla_yw\right)+k^2Jw=0.\tag{2.2b}
\]

\(\det G\ne0\) 使这个表达局部合法，行列式符号在所取小邻域固定。必须在两个原半域的坐标像上分别保持这些方程，并在真实开重叠上识别同一 \(v,w\)。两条像壁同时满足

\[
y\cdot\nabla v-v=0,\qquad w=0.\tag{2.3}
\]

这是含二阶首项子类的有限局部重写，不能替代所有合法有限阶；没有因为 \(\nabla u_1(0)=0\) 就否认它。可是 (2.3) 没有把像壁变成已知直线；第一条的微分部分在 \(y=0\) 退化。坐标像仍缺一个开扇区。只使用 (2.2) 的内部解析正则性，不能跨越该边界。下文的局部移动壁符号检验也没有因坐标变换而消失。

对 \(m>2\)，梯度首项有 \(m-1\) 阶退化，可在去顶点角图中讨论有限分支，但不能据此认领一个解析分支坐标延伸至顶点。实际复梯度 \(g=\partial_xu_1-i\partial_yu_1\) 满足

\[
\partial_{\bar z}g=-\tfrac12k^2u_1,
\]

并非全纯函数。直接对它使用全纯根、Weierstrass 或 Puiseux 定理会改变前提。本轮没有建立适用于所有 \(m\) 且包含两壁完整条件的解析有限分支系统。

即便另行取得合法全纯覆盖 \(z=\zeta^p\)，单个提升扇区宽度变为 \(\beta/p\)，衰减指数由 \(q\) 变成 \(pq\)，故 Watson 的乘积 \(q\beta\) 不变。拉回算子同时变为 \(\Delta_\zeta+k^2p^2|\zeta|^{2p-2}\)。有限分支本身不会免费改善已知准解析阈值，更不能删掉变换后的势或未知壁。

## 3. 真正克服退化的 hodograph 正项：Koch–Petrosyan–Shi

**一手来源：** H. Koch, A. Petrosyan, W. Shi, *Higher regularity of the free boundary in the elliptic Signorini problem*, Nonlinear Analysis 126 (2015), 3–44，DOI [10.1016/j.na.2015.01.007](https://doi.org/10.1016/j.na.2015.01.007)；[arXiv 1406.5011v2](https://arxiv.org/abs/1406.5011v2)。实际读取作者站 `Legendre-final.pdf`，随后发现并补读 [Legendre_NA-pub.pdf](https://www.math.purdue.edu/~arshak/pdf/Legendre_NA-pub.pdf) 的所用陈述及估计段；后者仍按作者提供稿记录，不冒称已核对出版社排版全文。

Theorems 1.1、1.2 与 §6 Theorem 6.1 的对象是 \(n\ge3\) 的薄障碍问题：固定平面上的 \(u\ge0,-\partial_nu\ge0,u\partial_nu=0\)，内部调和；附近均为频率 \(3/2\) 的 regular points。§1.3 还明确使用 C¹,α 自由图、单调方向导数、符号及定量非退化。其梯度 hodograph 只有 C⁰,¹ᐟ²；精确 blow-up 和两种反射使平方后的映射可逆。Legendre 方程的线性化可分解成 Baouendi–Grushin 型退化矩阵与连续正定矩阵；§5 的 Lᵖ 估计及 §6 的阶数统一归纳最终给真正解析界。

这项正面机制不能简写成“先假设梯度非零”。它确实处理梯度趋零。对本题逐项比较：

| 机制中的承重输入 | 实际双壁交点 |
|---|---|
| 固定平面上的互补条件把两部分边界送到固定坐标面 | 两条自由曲壁上仅给两实相 Dirichlet；没有该互补律或对应固定坐标面 |
| 固定 \(3/2\) 阶模型、符号和锥内非退化 | 有整数阶调和首项及两相共同零迹；不是该模型，不能删掉另一实相后代入 |
| 反射后存在供变换使用的完整局部流形与 PDE | 本题已有三扇区，缺失材料扇区仍须产生；光滑壁反射不保留原常系数算子 |
| 变换后完整线性化的正定因子、Lᵖ 估计 | 未导出与之相同的完整两壁线性化；(2.2) 的坐标合法性不替代它 |
| 阶数统一的解析归纳常数 | 原 C∞ 的各阶常数未受该估计控制 |

该文的 \(n\ge3\) 是薄自由边界具有正维数的设置，绝非三维散射结论。这里只迁移“先证明特殊退化结构，再做统一估计”的机制。它没有给本二维角点可直接调用的定理。

## 4. Fuchs 类：收敛、唯一性和光滑理论须分开

### 4.1 Briot–Bouquet 收敛有实质前提，不排斥所有共振

R. Gérard–H. Tahara, *Holomorphic and Singular Solutions of Nonlinear Singular First Order Partial Differential Equations*, Publ. RIMS 26 (1990), 979–1000，正式扫描，[原文](https://ems.press/content/serial-article-files/42545)。其方程

\[
t u_t=F(t,x,u,u_x)
\]

要求 F 在固定复多圆盘全纯，\(F(0,x,0,0)=0\)，且所有 \(F_{v_i}(0,x,0,0)=0\)。§1 Theorem 1(1) 在该类内给形式解收敛，形式系数须在同一个复 x 圆盘全纯；(2) 以特征指数 \(\rho(0)\notin\mathbb N^*\) 保证唯一形式解。证明用固定复圆盘上的 Cauchy 估计和收敛优级数。**因此“有共振就绝不收敛”不是该文的结论。**

Fengbai Li, *On systems of partial differential equations of Briot–Bouquet type*, Bull. Aust. Math. Soc. 98 (2018), 122–133，正式版 [DOI 10.1017/S000497271800014X](https://doi.org/10.1017/S000497271800014X)。Theorem 1.2 将排除正整数特征值的条件推广至有限系统：\(tU_t=F(t,x,U,U_x)\)，F 全纯、零基态成立、\(F_{U_x}(0,x,0,0)=0\)，\(F_U(0,0,0,0)\) 的各特征值均不在正整数集合。§2 的矩阵递推及优级数证明已读。

**实际匹配：** (2.1) 不满足横向线性导数消失条款。设 \(A=(a,Da,\partial_\theta a)\)，一阶化后仍有不随 r 缩小的角向导数项。减掉有限个已知首项不会改变这个主部。两个实相和壁变量若另有一个不同的闭合化，须给出该闭合化，而不能直接引用上述定理。

若改用角向本征函数展开，固定直锥的 Dirichlet indicial family 已是 \(\lambda^2+\partial_\theta^2\)，具有无限角频谱，而不是 Li 定理的有限矩阵。在 R010 保留的有理角范围会遇到反复的整数共振；已付有限 jet 兼容关系应继续保留，但不自动给全阶相容性、共振自由量的解析控制或统一逆界。这是需要研究的不同系统，不能用“不共振”的引文掩盖它。

**版本中的具体注意：** Li 正式 p.123 Theorem 1.3(1) 印有分母 \(\lambda(x)-q+1\)，而 p.126 §3.1 的准备式与递推给 \(\rho(x)=q-\lambda(x)\) 的整除条件。已查看 p.123 原图，确非 OCR 把符号读错；两处文字存在可定位的不一致。本报告不调用该印刷的共振判据，也不据此否定其非共振 Theorem 1.2。没有把这项文献注意变成本题的数学反例。

### 4.2 Tahara 的唯一性可以很少要求径向正则性，仍不覆盖实际极坐标系统

H. Tahara, *On the Uniqueness Theorem for Nonlinear Singular Partial Differential Equations*, J. Math. Sci. Univ. Tokyo 5 (1998), 477–506，正式版 [原文](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms050305.pdf)。用 M 表示该文方程阶数，以免与物理首阶 m 混淆。Theorem 2 处理

\[
D_t^M u=F(t,x,\{D_t^j\partial_x^\gamma u\}_{j+|\gamma|\le M,j<M}).
\]

完整前件为：F 连续于 t、全纯于 \((x,Z)\)；权函数 \(\mu>0\) 连续不减且 \(\int_0^T\mu(t)dt/t<\infty\)；某 \(0\le p\le M\) 使前 p 个指数在复 x 邻域满足实部不正、其余在 0 的实部严格负；无横向导数的线性系数偏差为 \(O(\mu^p)\)，有横向导数者为 \(O(\mu^{\max(p,|\gamma|)})\)。唯一性在 \(S_M\) 中成立：解 Cᴹ 于 t、在固定 x 圆盘全纯，\(D_t^ju=O(\mu^M)\)，\(j<M\)，界在该圆盘统一。

证明中 Cauchy 估计控制横向导数，再以可积的 \(\mu(t)/t\) 收缩全纯半径并令非负差范数消失。这不是简单的“形式级数唯一”。它可以不控制任意高阶 t 导数；因而若实际系统真能匹配，径向 C∞ 平坦性可能已足够，不必先支付 Watson 的 Gevrey 输入。

但是把 \(t=r,x=\theta\) 直接代入 (2.1)，\(\partial_\theta^2a\) 的系数为 -1，违反上述必须趋零的系数条件。实际场也没有在**包括移动壁端点**的一个固定复角邻域中获得所需的统一全纯界。实内点逐点解析或任意严格内子扇区的估计不足以补出这个包含两完整壁的域。该定理的特征指数更不能以顶点有限消失阶替代。

### 4.3 光滑 Fuchs 能量定理允许非 Gevrey 数据，但其主部必须真正双曲

E. Ames, F. Beyer, J. Isenberg, P. G. LeFloch, *Quasilinear symmetric hyperbolic Fuchsian systems in several space dimensions*，[1205.2166v3](https://arxiv.org/abs/1205.2166v3)，2012-09-05 的指定版本。Theorem 2.4、Definitions 2.1–2.3 处理

\[
S^0 D_tu+S^j t\partial_ju+Nu=f
\]

在 \((0,\delta]\times\mathbb T^d\) 上的奇初值问题：\(S^0\) 正定、\(S^j\) 对称；系数按 Definition 2.2 有正权衰减余项，空间主部的相应指数 \(\beta_j>0\)；与衰减权交换；耗散矩阵 \(S_0^0\operatorname{diag}\mu+N_0\) 正定；源提高衰减权并在相应加权 Sobolev 球中满足半径一致的 Lipschitz 界。还要求 \(q>d/2+2,q_0>d/2+1+q\)。这些给指定权空间中的存在唯一性，不要求统一阶乘增长。

**实际主部检验：** 忽略仅为说明主型的低阶项，\(D^2a+\partial_\theta^2a=0\)。令 \(v=Da,w=\partial_\theta a\)，则

\[
D\binom v w=
\begin{pmatrix}0&-1\\1&0\end{pmatrix}
\partial_\theta\binom v w.\tag{4.1}
\]

角向主矩阵的特征值为 \(\pm i\)，不具有正定实对称化所需的实特征值；角向项也没有定理要求的正次径向衰减。有限径向权及正波数低阶项不改变这一主型。因此该文不能直接用于 (2.1) 或 (F)。这没有排除另一种针对实际耦合边界问题的椭圆唯一性估计；只排除了把径向变量称为“时间”后直接援引此双曲定理。

## 5. 角点展开：实际可以用的部分与不能升级的部分

M. Costabel–M. Dauge, *Construction of corner singularities for Agmon–Douglis–Nirenberg elliptic systems*, Math. Nachr. 162 (1993), 209–237；[作者原文](https://perso.univ-rennes1.fr/monique.dauge/publis/CoDaADN.pdf)，[出版信息](https://dauge.pages.math.cnrs.fr/publis/CoDaADN.html)。§1 允许 C∞ 曲边角域，要求固定线性 ADN 系统适当椭圆、每条边满足 Shapiro–Lopatinski 条件。Conclusion 1.1 明确给 **formal series**；§5 Lemma 5.1 用 Mellin 逆的围道积分产生共振项，Theorem 5.2 描述各阶角函数和 \(r^\lambda\log^q r\) 结构。

这里有真实可用正项：冻结本题已经给定的两条曲壁，把 \(u_1,u_2\) 视作固定实际 \(\Omega\) 上的两个 Dirichlet 解，主椭圆性和固定壁覆盖没有问题；该框架能够组织角点相容关系。可是它不证明这些未知壁解析，也不使用两条暴露**内部**零半弧来产生新估计。其光滑 regular remainder 可以携带尚未控制的共同 Taylor jet。C∞ 可以排除与真实光滑性不兼容的非整数或对数奇项；**排除这些项并不等于证明剩余 Taylor 和收敛，更不等于识别平坦余项。**

更强的加权解析正项是 M. Costabel–M. Dauge–S. Nicaise，[1002.1772v3](https://arxiv.org/abs/1002.1772v3)，2011-10-28，M3AS 22 (2012), 1250015。此次复读 Definition 3.1、Theorem 3.2 及 §8.1：直扇区、常系数齐次二阶系统、覆盖边界条件，加上初始加权 H¹ 和相应源正则性，给

\[
\|r^{\eta+N}D^Nu\|\ \lesssim\ C^{N+1}N!\times\text{相应数据范数}.
\]

§8.1 的推广仍要求多边形上的解析系数与相应解析数据，允许低阶项。其 dyadic 环片证明使局部解析尺度与 r 同阶。原 C∞ 曲壁展平后不能直接视为解析系数；即使加权界可用，\(r^N\) 也不能靠逐阶光滑性去掉。前报告要求的统一全阶余项界并未由此产生。

## 6. 准解析类：哪些常数可以任意，哪些不可以

F. Nazarov–M. Sodin–A. Volberg, *Lower bounds for quasianalytic functions, I. How to control smooth functions?*，[math/0208233v2](https://arxiv.org/abs/math/0208233v2)，2003-01-20；正式发表 Math. Scand. 95 (2004), 59–79。正式站跳转登录，本轮以 v2 为实际读取版本。§1 的导数序列为正且对数凸，\(\|f^{(N)}\|_J\le M_N\)；准解析条件为

\[
\sum_{N\ge1}\frac{M_{N-1}}{M_N}=\infty.
\]

§2 Lemma 2.1 与 Corollary 2.3 的证明给无限阶零点的唯一性：统一序列约束各阶传播成本，其总和发散使非平凡平坦函数不可能存在。整体常数 C 和几何增长 Aᴺ 可以吸收到序列而不改变该发散性质；任意各阶常数 \(C_N\) 则不能。

这为 (C) 后的壁位移提供一个清楚的**条件消费者**：若同一实际 \(\delta_j\) 在固定参数区间内满足这样的准解析导数序列，平坦性迫使该完整壁位移为零，再由已付固定壁接口识别场。但此文是函数类唯一性定理，不从 (F) 推出序列界。不能先用任意 C∞ 高阶范数构造一个 majorant，再无理由宣称其准解析和发散。

各来源的常数边界可并列如下：

| 工具 | 可不要求什么 | 必须统一或受控的量；实际未付处 |
|---|---|---|
| KPS 解析 bootstrap | 不先假设所有高阶导数已有解析增长 | 由特殊方程、正定退化结构和低阶范数推出同一 C、R；这些结构尚未匹配 |
| GT/Li 收敛 | 不能简单因有有限共振就否定收敛 | 固定复圆盘、解析系数 majorant、适当谱递推；不是任意逐阶常数 |
| Tahara 1998 唯一性 | 不要求任意高阶径向导数的 Gevrey 增长 | 固定横向全纯圆盘、统一衰减与系数权；实际角向主项违反条件 |
| ABIL 光滑 Fuchs | 可接受有限 Sobolev 或任意 C∞ 阶数增长，无需解析序列 | 固定 q 下的正定能量、衰减和 Lipschitz 估计；实际主部是椭圆型 |
| CD 光滑角展开 | 可处理没有阶乘控制的 C∞ 几何 | 结论一般仅渐近，不由此提供收敛或准解析率 |
| CDN 加权解析 | 可给阶数一致的加权阶乘界 | 解析几何／系数及径向权仍保留；没有无权固定半径界 |
| Denjoy–Carleman/Bang | 序列不限于单一 Gevrey 幂 | 一个实际导数上界序列及准解析发散条件；任意 C_N 不够 |
| 前报告 Watson 消费者 | 不要求壁已有解析性 | 先有 (C)，再有同一实际差的定量扇区衰减；本轮未给其前提 |

尤其要避免两个反向误读：C∞ 不是已经得到任意好的 Gevrey 界；但 C∞ 的任意高阶增长也不妨碍**某个真正适用的有限正则性能量唯一性定理**。本轮未能接入后一种机制，是因为主型和边界条件，不是因为它必须先给解析率。

## 7. 完整两壁与原源：有限局部表达不等于闭合覆盖系统

可以用有限图、有限个未知函数写出局部物理 PDE 和两壁零迹，见 §2。它与“已得到可套 KN/KNS 或退化解析正则性定理的闭合系统”有实质区别。

对任一邻接缺失区的实际壁开段，远离顶点冻结主符号。保留两个场变化 \(h_1,h_2\) 和同一个正常壁位移 \(\eta\)。Dirichlet 条件的线性化为

\[
h_a+q_a\eta=0,\qquad a=1,2,
\]

其中 \(q_a=\partial_\nu u_a\) 是实际迹。取壁位移模态 \(\eta=\eta_0e^{i\xi s}\)，半平面衰减主模态写作 \(h_a=c_a e^{i\xi s-|\xi|\rho}\)。上述两行只给 \(c_a=-q_a\eta_0\)，留下一个壁位移模态。径向归一化在非顶点是可逆重标度，不额外增加一条方程。这说明**这套局部移动壁 Dirichlet 主系统本身没有标准覆盖性**，而不只是原顶点梯度为零。

这项冻结检验**没有**构造满足两条完整墙、共同重叠场和原全局数据的反例；也没有证明所有可能的角点耦合系统都不覆盖。两条暴露内部零弧以及另一半壁可能带来非局部角向约束，未来的有效机制正须在该处使用它们。不能把单个开段的模式延伸成实际 (F) 解而不支付这一步。

若试图用原散射源消去上述自由度，则必须保留两完整障碍、全部 Neumann 密度、原单位入射及外域出射选择。原外域响应是依赖完整壁的函数值算子；现有 mixed-source 审计中完整历史也未缩成有限点态状态。把 \(q_j\) 命名为一个未知量、把某些源积分在一个点求值，或保留有限个矩，都不产生局部解析边界律。若不证明等价局部化或一个真正适用的非局部解析估计，就不能把它放进要求有限局部微分系统的定理。

因此，此轮识别出的首个未付箭头是下列二者之一，尚无一项完成：

\[
\begin{gathered}
\text{实际两相、两完整壁与真实三扇区匹配}\\
\Longrightarrow\ 
\text{具有有效完整边界估计的解析／退化椭圆闭合系统}.
\end{gathered}\tag{7.1}
\]

\[
\begin{gathered}
\text{同一实际条件与 (C)}\\
\Longrightarrow\ 
\text{直接作用于 (F) 的唯一性估计或实际准解析上界}.
\end{gathered}\tag{7.2}
\]

这比要求“再找一个 Fuchs 名称”严格：需给出实际变量、完整方程、全部域和源项、每个奇系数的阶、真正的 indicial/边界算子，以及足以完成估计的条件。形式解或有限阶检验只能支付其中明确的部分。

## 8. 派工判断与原题边界

**建议 0 个立即派工探针。** 本轮提供了可用坐标和可定位的定理障碍，但没有产生能迫使移动壁的缺失模态消失的新关系。把 §2.2 的梯度坐标单独登记，或把 (7.1) 重命名为“证明退化解析性”，都还没有实质降低 CE 的核心难度。

值得重新讨论的具体触发条件是：从两条完整零壁获得此前没有的闭合约束，且其线性化实际控制上述位移；或得到包含两壁端点的统一横向解析域与可积 Fuchs 系数；或出现一个对原耦合角向算子有效的、固定正则性阶即可使用的能量／Carleman 估计。此段只是再访条件，没有派工或新建 gate。

即使 CE 将来成立，它支付的仍是局部解析延拓和零壁芽结构；不自动给全比较图的继续、隐藏流体等场、单纤维或一般唯一性。原生 `62d3bf00a06845a8` 的一般实际源入口不以 CE 为前件，按已有报告的准确范围保留，本轮未重新审查它。

R001 完整比较域／隐藏流体、R010 已审五阶条件、R013 有限真实候选与共同有向芽完成均保留。C093–C095 的一般局部解析输入双壁逆、同一原平面下有限真实远材料照射及联合反馈闭合继续作为高可信历史机制；未重证整库，未将三维实例导入二维，也未接管 U1、U2 或 C1–C3。

## 9. 阅读、版本与检索账本

### 9.1 项目材料与操作范围

- 指定任务全文；父项目 PROBLEM、GUIDANCE 全文；OPERATOR 的当前覆盖、语言偏好及部分旧历史。OPERATOR 长旧历史有截断，不以未显示部分为前提。
- `materials/launch-20261021/USER_AUTHORIZATION.md` 全文；当前 half-original-counterexamples 的 USER_REQUEST、POLICY、HANDOFF 全文。未修改任何指令摘要、路线、主 Goal 或分配。
- `actual_corner_analytic_extension_audit.md` 分段全文；`actual_corner_three_sector_continuation.md` 的配置、(C)/(F)、既有消费者和来源边界；`mixed_source_free_boundary_applicability.md` §§3 末段、4.1–4.3、§5 匹配表。没有把旧助手的原论文阅读冒充本轮亲读。
- GM 显式 project 参数首次报工具错误；按已固定项目省略参数后查询成功，返回现有 U 路线综合及旧审计记录。仅作去重，未写 GM 或事实图，未读取工人私有 memory。
- 所有新 PDF、一次文本提取、单页检查图及本报告均在本 native home；项目已有 CDN 文件只读复用。没有数学脚本、数值或符号计算；下载、文本提取、原页渲染和 SHA256 仅为文献处理。

### 9.2 一手来源逐项读取范围

| 来源 | 实际读段与版本边界 |
|---|---|
| KPS 2015，作者 `Legendre-final.pdf` | §1 全前件／Theorems 1.1–1.2；§3 变换、平方及反射机制；§4 (4.4)–(4.8)；§5.1 完整正定因子诊断；§6 Theorem 6.1、Proposition 6.2、常数与解析结论。未重建全部先行 blow-up 证明。 |
| KPS 作者后期 `Legendre_NA-pub.pdf` | 补读 §1；§6 陈述、统一常数、(6.5)；Proposition 6.2 归纳开始、截止项和第一类非线性项估计。未声称独立核查全 Lᵖ 理论或全部组合估计。arXiv 页面最新 v2 已核对。 |
| GT 1990 正式版 | pp.979–983 的 A1–A3、奇解类、Main Theorem、§1 Theorem 1；pp.983–985 的递推、共同复圆盘和 majorant 机制。扫描 OCR 有缺字，未用缺字公式认领更强奇解分类。 |
| Li 2018 正式版 | pp.122–126：全部基本假设、Theorems 1.1–1.3、§2 非共振证明、§3.1 标量共振证明；未调用 §3.2 的系统共振细则。p.123 原图亲读，记录与 p.126 的分母不一致。 |
| Tahara 1998 正式版 | pp.477–483：Definitions 1–2、权函数、C1–C4、Theorems 1–3、谱条件；§4 pp.487–490 的差方程及 Cauchy 估计、pp.494–495 的终结。中间权重技术引理未全部重证；只调用完整读到的 Theorem 2。 |
| ABIL 1205.2166v3 | §§2.1–2.3 全定义、Theorem 2.4 全假设；§3.2 能量、Definition 3.2 常数含义、Lemmas 3.3–3.4 及一阶微分证明。未重读其应用。PDF 自动标题日期为 2018，按 arXiv 页面及水印固定为 v3/2012-09-05，不把自动日期当新版本。 |
| CD 1993 作者稿，33 页 | 引言、§1 几何／ADN／覆盖／形式递推，Conclusion 1.1；§5.1 Mellin 逆公式及 §5.2/5.3、Theorem 5.2；读证明起步，未声称独立审查全部围道代数。稿件仍有旧交叉引用占位，以作者页绑定正式题名、年份、卷页。 |
| CDN 1002.1772v3 既有文件 | 重读 §3 的直锥前件、Definition 3.1、Theorem 3.2、dyadic 证明 Step 1 开头；§8.1 完整二维推广段。其他证明沿用旧审计的读取边界。 |
| NSV math/0208233v2 | §§1–2 的序列、Bang degree、准解析条件、Theorem A、Lemma 2.1 与 Corollary 2.3 全证明及平坦唯一性推论。没有调用未审的 Theorem B 定量 Remez 或 §5 非对数凸扩展。正式站登录跳转，未声称读到正式版。 |

### 9.3 查询与未采用线索

先作 GM 去重，再用两次 Matlas 完整陈述式检索：退化自由边界的 hodograph/Legendre 解析正则性，以及非线性 Fuchs PDE 的形式收敛和平坦唯一性。第一组命中弱；第二组给 ABIL Theorem 2.4 等邻近结果。弱命中不解释为不存在定理。

公开检索覆盖 Signorini 退化变换、Briot–Bouquet 系统／谱共振、Tahara 奇 PDE 唯一性、锥域渐近与收敛、Denjoy–Carleman/Bang。Gérard–Tahara 专著目录、Kichenassamy–Rendall 的讲义性转引、穿孔域尺度展开、Baouendi–Goulaouic 非解析 hypoellipticity、Alt–Phillips 和高阶 boundary Harnack 仅作为线索；没有把未亲读的原定理用作本报告依据。

定向 erratum/corrigendum 检索未找到影响已用命题的官方修订。检索遇到 Tahara **1996** 论文在 J-STAGE 的引文／PDF 元数据修正；它不是本轮所用 **1998** Theorem 2 的数学勘误，不混用。Li 的正文内部不一致另按 §4.1 明示，未假称已有官方勘误。Costabel 站一个猜测下载路径返回 404，改用 Dauge 作者原链接成功；未把访问失败当作否定数学的证据。GUIDANCE 已列禁用／修订结果均未恢复调用。

### 9.4 新下载文件绑定

同名 `.txt` 已各提取一次。文件 hash 只用于来源绑定，不是数学验收：

| PDF 文件 | SHA256 |
|---|---|
| `koch-petrosyan-shi-2015-legendre-final.pdf` | `2db4401d2dcb44e85252f12c837ad9135cf1b48eab76cc5321cd293dcc420ad6` |
| `koch-petrosyan-shi-2015-published.pdf`（文件名，实际为作者站 NA-pub 稿） | `b9d555588872c582ff5b06d9e854d464497928dcb30f02006bfe536d8741f159` |
| `gerard-tahara-1990.pdf` | `8fb69e7feea7a8819cbb67b5e8a2ed203c7ec3a98227000ec57fab5af89b1932` |
| `briot-bouquet-systems-2018.pdf` | `b95672a14dc63a4df36085e8ad5e04e5bfa27544bc75a7a9565ea07e986c0de7` |
| `tahara-1998-uniqueness.pdf` | `9f8f51c88d1ec07e1761be47bde390cf5907ad9305ae6b9bb1a5e00a05020881` |
| `ames-beyer-isenberg-lefloch-1205.2166v3.pdf` | `0c74843e48ce862ab709d5986609f5e7af1e9c3d05560b118c5a59b2e16725bf` |
| `costabel-dauge-corner-singularities.pdf` | `adb87440c838408aec4be8cff98410d1b7e88f0fe3c9808e9908cec8544a5758` |
| `nazarov-sodin-volberg-math-0208233v2.pdf` | `81467de31c264d66c83355a953e82a71d9fdc6216eccf90ba7579b6596be1d82` |

本轮自然交接：CE、共同 jet 收敛与实际 (F) 唯一性均仍开放；完成的是有界一手来源及适用性审读，没有宣告原题唯一性或原题反例完成。
