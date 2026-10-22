# 原两行源系统的返回能量审计

2026-10-22（香港时间）；sub5，同一 native home，U 份额。
执行 [指定任务](../../tasks/helper_original_return_energy_20261022.md)。
本文是 **advisory / 未经 verifier 接受的推导与诊断**，不作事实或 predecessor。
不改动原题、原材料、完整源、曲面、基点、覆盖或端点测度。

**结论。** M62 的零损失等价、有限半径返回公式及两行分母公式，经本轮独立核对未发现错误。旧共同奇异原子例不能反驳当前的等价。这里确实比旧有符号截帽诊断多了一项正确的范围更新。

但本轮没有得到目标返回能量的有限上界，也没有得到具备较小已核查首步及完整消费者的新候选。检查了共同零分支的完整 Jacobian、反射、两相 Wronskian 流、平移应力流、含完整单值源变换的非零流、正电流及逆坐标 Dirichlet 能量。它们停下的位置各不相同，详见 §§4–8。**本轮合格新增 worker probe 为 0**；这不是原半阶矩不成立或两行方法不可能的结论，更不否定 native45 已成功使用两行的机制。

## 1. 原对象、证据与问题

全程采用 native **62d3bf00a06845a8** 为一般假想不同等数据原对选定的
\(D,\Gamma,G,q,a_0,\rho,S,\mathfrak n,\pi,s_0\)。其中
\(\pi:\Delta\to S\)、\(\pi(0)=s_0\) 是原 based cover，
\(q=\partial_\nu U_D\) 是同一个系数严格为一的平面波的实际源。
每个源积分均用完整 \(\Gamma\) 的正弧长，第二行密度是同一个 \(\bar q\)。

记
\[
X=Z-a_0,\quad Y=W-\bar a_0,\quad
Z=z\circ\pi,\quad W=w\circ\pi,\quad \mathcal R=R\circ\pi,
\quad Q=1+\mathcal R-2\log\rho.
\]
\(R\) 是 native **e4c1af8963ee1d40** 的规范可去商，
\(e^{\mathcal R}=XY\)、\(\Re Q>1\)。所有根均由原盘的规范对数产生；
不把 \(R\) 换成坐标积的主值对数。
\(\mu=\beta_*m\)，\(m=d\theta/(2\pi)\)，是原有限到达三元组
\((b,c,r)\) 的概率。

native62 精确消费 native **45afb76ace565c1e**，给
\[
u_z=\log(|X|/\rho)=P[u_{z,b}],\qquad
u_w=\log(|Y|/\rho)=P[u_{w,b}],\qquad
u_{z,b},u_{w,b}\in L^1_+(m).                         \tag{1}
\]
下文 \(L_z,L_w\) 是该事实按物理基点固定的全纯对数，
\(e^{L_z}=X/\rho,e^{L_w}=Y/\rho\)，其实部分别为 \(u_z,u_w\)。
两式都没有奇异 Herglotz 部分。端点至少有一个坐标在相应紧源壁上；
反射保持原 \(\mu\)，交换两个 Mixed 面。

被审查的目标仍为
\[
T_{1/2}:=
\int_{\mathrm{Mixed}_z}\sqrt{1+|c|}\,d\mu+
\int_{\mathrm{Mixed}_w}\sqrt{1+|b|}\,d\mu<\infty.       \tag{2}
\]
native62、45 均没有声称 (2)。
M62 稿及 GM962e0aa54fa895ab 是新作者研究，不能因本报告赞同其某些推导而升级。
native **0e9e4b0317bb0e20** 的接受陈述仍为严格嵌套入口；这里核对 M62 从完整源重新推出的分析比较，不扩大该 fact 的陈述。

## 2. 零损失等价：成立，且常数可核对

由 (1) 和 Poisson 概率的 Jensen 不等式，若右端可积，
\[
|Y(\zeta)|^{1/2}
=\rho^{1/2}\exp\bigl(P[u_{w,b}](\zeta)/2\bigr)
\le P[|c-\bar a_0|^{1/2}](\zeta).
\]
取原圆周平均给径向均值的上界；Fatou 给反向极限不等式。
若边界积分为无穷，Fatou 本身强制径向均值的 liminf 为无穷。
因 \(|Y|^{1/2}\) 次调和，这些均值随半径增加。因此作为扩展非负实数，
\[
\int |c-\bar a_0|^{1/2}\,d\mu
=\sup_{0<t<1}\int_{\mathbb T}|Y(t\xi)|^{1/2}\,dm.       \tag{3}
\]
\(|c-\bar a_0|^{1/2}\) 与 \(\sqrt{1+|c|}\) 的差一致有界；
在 \(\mathrm{Mixed}_z\) 之外，\(c\in\Gamma^*\) 是紧的。
反射再给另一坐标。所以 (3) 有限等价于 (2)。

采用欧氏 \(\Delta=\partial_x^2+\partial_y^2\)、普通面积 \(dA\)，
\(G_t(0,\zeta)=\log(t/|\zeta|)\)，故
\(-\Delta G_t=2\pi\delta_0\)。没有零点的 \(Y\) 满足
\[
\Delta |Y|^{1/2}=\tfrac14|Y|^{-3/2}|W'|^2,
\]
从而
\[
\int_{\mathbb T}|Y(t\xi)|^{1/2}\,dm
=|Y(0)|^{1/2}+\frac1{8\pi}
\int_{t\Delta}G_t(0,\zeta)|Y|^{-3/2}|W'|^2\,dA.        \tag{4}
\]
系数 \(1/(8\pi)\) 正确。全盘的 Green 积分可用单调收敛；
这里没有截帽边界或漏掉的零点质量。

另令 \(\mathcal E=e^{\mathcal R/2}\)。端点上一坐标紧、两锚距均大于等于
\(\rho\)，故 \(|\mathcal E_b|=\sqrt{|b-a_0||c-\bar a_0|}\)
在两个 Mixed 面分别与所需半阶权重可比，Corner 项有界。
又有
\[
\log|\mathcal E|=\log\rho+\tfrac12P[u_{z,b}+u_{w,b}],\qquad
\Delta|\mathcal E|=\tfrac14|\mathcal E||\mathcal R'|^2.
\]
同一 Jensen–Fatou–Green 论证因此给
\[
(2)\iff W\in H^{1/2}(\Delta)
\iff \mathcal E\in H^1(\Delta)
\iff \int_\Delta\log\frac1{|\zeta|}
                  |\mathcal E||\mathcal R'|^2\,dA<\infty.        \tag{5}
\]
这里 \(H^{1/2}\) 指 Hardy 指数，不是边界 Sobolev 空间。
平移 \(W\mapsto Y\) 不影响此处的 Hardy 有限性。
若需 Hilbert 形式，取 \(g_w=\rho^{1/4}e^{L_w/4}\)，则
\(|g_w|^2=|Y|^{1/2}\)，故也等价于 \(g_w\in H^2\)，且
\[
|Y|^{-3/2}|W'|^2=16|g_w'|^2.                         \tag{6}
\]

这确认 M62 (7)–(11) 的结论。它只针对这些零损失坐标及其规范积，
没有把任意完整点极测试或源乘积的径向均值变成边界均值。
旧共同奇异原子模型违反 (1)，因而不能用来否定 (3)–(5)。
旧截帽公式的有符号高层项仍在它自己的公式中；这里无需删改历史来获得新的等价。

## 3. 原返回公式：没有暗换测度，也没有假定目标有限

固定一个 M62 所许可的 \(B\)，以及横截半径 \(t_j\uparrow1\)。
\(\Omega_{B,t}\) 是包含原点的 \(\{|\zeta|<t,|Z|<B\}\) 分量；
\(A_{B,t}\) 为 \(|Z|=B\) 的人工边界，\(L_{B,t}\) 为原圆部分。
令 \(\omega_{B,t}\) 为从零出发的调和测度，
\[
f=|Y|^{1/2},\qquad h_t=P_{t\Delta}[f|_{t\mathbb T}],\qquad
J_{B,t}=\int_{A_{B,t}}h_t\,d\omega_{B,t},\quad
I_{B,t}=\int_{A_{B,t}}f\,d\omega_{B,t}.
\]
M62 §§2、5 的源对数估计、完整双行模估计及 entire-cosh 主控可在 native62
给出的源接口上重新执行。它们不使用整个另一原壁的包含关系。
在 \(|z|\le B\) 上正的调和主控 \(H_B\) 给
\[
M_t:=\int f(t\xi)\,dm
=\int_{L_{B,t}}f\,d\omega_{B,t}+J_{B,t},\qquad
0\le M_t-J_{B,t}\le C_BH_B(s_0),\quad
0\le I_{B,t}\le C_BH_B(s_0).                          \tag{7}
\]
最后的不等式是分别控制两个非负量。\(h_t\) 必须来自整个原圆，
不能换成人工边界的即时终值。

设
\[
\mathcal G_{B,t}(\zeta)
=\int_{A_{B,t}}G_{t\Delta}(a,\zeta)\,d\omega_{B,t}(a).
\]
在有限半径内，去掉 Green 极点再用调和表示，得
\[
\mathcal G_{B,t}
=G_{t\Delta}(0,\cdot)-\mathbf1_{\Omega_{B,t}}
                           G_{\Omega_{B,t}}(0,\cdot),\quad
0\le\mathcal G_{B,t}\le G_{t\Delta}(0,\cdot).          \tag{8}
\]
这使用域 Green 函数，不要求 \(Z\) 单叶或其投影有限度。
把有限盘的 (4) 在人工边界起点积分，非负 Tonelli 给
\[
J_{B,t}=I_{B,t}+\frac1{8\pi}\mathsf E_w^z(B,t),\qquad
\mathsf E_w^z(B,t):=
\int_{t\Delta}\mathcal G_{B,t}|Y|^{-3/2}|W'|^2\,dA.    \tag{9}
\]
于是
\[
(2)\iff\sup_jJ_{B,t_j}<\infty
\iff\sup_j\mathsf E_w^z(B,t_j)<\infty.                \tag{10}
\]
这正是 M62 (25) 的等价目标，所有返回均在 \(\mathcal G_{B,t}\) 内。
每个固定 \(t<1\) 的量有限，不预先假设上确界有限。
无需声称人工边界测度有极限，也无需假定 \(\mathcal G_{B,t}\) 随 \(t\) 单调。

## 4. 完整两行分母及 Jacobian：准确，但没有独立切向正性

在坐标积的对数覆盖上，以局部坐标 \((z,w)\) 和兼容分支 \(L\) 写
\[
F_+=V-\frac{LH}{4\pi},\qquad
F_-=V^\#-\frac{LH^\#}{4\pi},\qquad e^L=(z-a_0)(w-\bar a_0).
\]
在原 \(S\) 上 \(L=R\)，且 \(F_+=F_-=0\)。
这里的 \(F_\pm\) 是两条总场零方程，不是远场。
定义局部偏导时必须保留
\(\partial_zL=1/(z-a_0),\partial_wL=1/(w-\bar a_0)\)。因此
\[
A_w^+=(F_+)_w
=V_w-\frac{R H_w}{4\pi}-\frac{H}{4\pi(w-\bar a_0)},\qquad
A_w^-=(F_-)_w
=V_w^\#-\frac{R H_w^\#}{4\pi}-\frac{H^\#}{4\pi(w-\bar a_0)}. \tag{11}
\]
\(z\) 行完全类似。最后一项的符号和锚点均与 M62 (29) 一致。
若把 \(R\) 错当作独立常数求偏导，就会漏掉这一项；M62 没有犯此错。

直接源形式同样正确。令
\[
T_a=R+l_a(z)+l_a^*(w),\quad t_a=(z-a)(w-\bar a),\quad
D_a^\pm=(E_k^{\pm})'(t_a)-\frac{J'(t_a)T_a}{4\pi},
\quad E_k^+=E_k,\ E_k^-=E_k^c.
\]
则
\[
A_w^+=\eta p-\int_\Gamma
\left[(z-a)D_a^+-\frac{J(t_a)}{4\pi(w-\bar a)}\right]q\,ds,
\]
\[
A_w^-=-\eta p^{-1}-\int_\Gamma
\left[(z-a)D_a^--\frac{J(t_a)}{4\pi(w-\bar a)}\right]\bar q\,ds. \tag{12}
\]
\(z\) 行把 \(z-a,w-\bar a\) 和 \(\eta,\lambda\) 相应交换。
这是 \(dT_a=dz/(z-a)+dw/(w-\bar a)\) 的完整结果。
只在产品内部紧集内逐项微分；源碰撞边界的统一大参数估计没有由此获得。
所有原整数仍在 \(R\) 内，不因局部 \(dn=0\) 而被删除。

令 \(a=(A_z^+,A_z^-)\)、\(b=(A_w^+,A_w^-)\)，并记
\(\mathsf N=\|a\|^2,\mathsf D=\|b\|^2\)。原盘上
\[
aZ'+bW'=0,\qquad
\mathsf D|W'|^2=\mathsf N|Z'|^2.                     \tag{13}
\]
因此 M62 (28)、(30) 正确。还得到请求中特别需要核对的结构：
\[
\det\begin{pmatrix}A_z^+&A_w^+\\A_z^-&A_w^-\end{pmatrix}=0,
\qquad
\mathsf N\mathsf D-|\langle a,b\rangle|^2=0
\quad\hbox{在原共同零分支上}.                        \tag{14}
\]
先在非零切向处证明，再由全纯性延拓；坐标同时临界的离散点不构成遗漏。
在非零行处，Gram 矩阵的核正是切向；两行同时消失处核更大。
在局部正则定义式 \(g=0\) 下，
\[
A_j^\pm=h_\pm g_j\ (j=z,w),\qquad
\frac{\mathsf N}{\mathsf D}=\frac{|g_z|^2}{|g_w|^2}
\quad(\mathsf D>0).                                  \tag{15}
\]
两相强度因子 \(|h_+|^2+|h_-|^2\) 完全约掉。
因此把两行平方相加不能生成一个额外的切向椭圆性常数。
这不是说第二行在找出共同分量之前没有信息：native45 正是证明某些区域的
ambient Jacobian 非零，从而排除该处原分量。不能一面保留该分量，一面假设该 Jacobian 可逆。

原行列式 \(\Phi=VH^\#-V^\#H\) 还有无除法的准确关系
\[
\Phi_j|_S=H^\#A_j^+-H A_j^-,\qquad j=z,w.            \tag{16}
\]
\(R\) 的锚点项在这个组合中精确抵消；(16) 包含完整源，即使 \(H=0\) 也有意义。
它给出的仍是原分量的余法向。没有假定原未约化行列式在该分量重数为一，
也没有把 \(\Phi_w\) 非零当作全局条件。

分母零点可作一点更精确的诊断。native62 起始弧上
\(\partial_{\nu_\ell}U_j=q_\ell\ne0\)，故 \(A_w^+(s_0)\ne0\)。
所以 \(A_w^+\) 在连通 \(S\) 不恒零，\(\{\mathsf D=0\}\) 是离散集。
这不提供统一下界。若 \(W'\ne0\)，则恰有
\(b=-(Z'/W')a\)；投影临界处的 \(\mathsf D\) 零可以由 \(Z'\) 的零完全补偿。
原能量密度 \(|Y|^{-3/2}|W'|^2\) 在每个内点光滑。
因此继续使用 (13) 的未除式及 (9)；不在零点除法，不把小分母单独当作发散证据。

最后，\(\mathcal R'=Z'/X+W'/Y\) 给
\[
\mathsf D|\mathcal R'|^2
=\sum_{\pm}|A_w^\pm/X-A_z^\pm/Y|^2|Z'|^2.            \tag{17}
\]
这核对了 M62 (31)，也说明规范积形式没有消去同一源相消成本。

## 5. 原反射与辐射：真实的对称，不是新的正性

令 \(\iota:S\to S\) 为 native62 的原反射提升，
\(\sigma:\Delta\to\Delta\) 为其固定零点的反全纯提升。
\(\sigma\) 是一个旋转后接共轭，保留每个原同心圆及其归一化测度。
\[
Z(\sigma\zeta)=\overline{W(\zeta)},\quad
\mathcal R(\sigma\zeta)=\overline{\mathcal R(\zeta)},\qquad
A_z^-(s)=\overline{A_w^+(\iota s)},\quad
A_w^-(s)=\overline{A_z^+(\iota s)}.                   \tag{18}
\]
因此 \(\mathsf N(s)=\mathsf D(\iota s)\)。在一般 Mixed 点，
右侧是**另一个点**的共轭，绝不是同一点的平方模。

对同一个 \(B,t\)，反射把 \(Z\)-停止域送到 \(W\)-停止域，并保留 Green 函数。
若 \(\mathsf E_z^w\) 是完全反射的返回能量，则在每个有限半径上准确地有
\[
\mathsf E_w^z(B,t)=\mathsf E_z^w(B,t).                 \tag{19}
\]
差为零、和为两倍共同正量。即使共同量随 \(t\uparrow1\) 无界，(19) 仍成立。
这是一条在原测度、原返回核上的实际积分恒等式，但没有收缩因子或有限预算。

第二行是物理共轭，散射部分为 incoming；不能当作另一纯反向入射的 outgoing 解。
native **f783607d295976c1(3)** 的精确整数核为
\[
K_n^+=\frac i4[(1-n)H_0^{(1)}-nH_0^{(2)}],\qquad
K_n^-=-\frac i4[nH_0^{(1)}+(1+n)H_0^{(2)}].            \tag{20}
\]
兼容反射把实际 \(n\) 送到 \(-n\)，并交换两行；不能在原分支上自行取 \(n=0\)。
已有的实径向 Hankel 渐近还直接显示：在远实圆上，对完整实际 \(q\) 的
第一源势，outgoing/incoming 远场范数分别是
\(|1-n|\|F_{\rm new}\|_2\)、\(|n|\|F_{\rm new}\|_2\)，第二源势则为
\(|n|\|F_{\rm new}\|_2\)、\(|1+n|\|F_{\rm new}\|_2\)。
其辐射虚通量分别为
\[
k(1-2n)\|F_{\rm new}\|_2^2,\qquad
-k(1+2n)\|F_{\rm new}\|_2^2.                          \tag{21}
\]
这是对同一完整源的 sheet 诊断，不声称这些远实点在原 \(S\) 上；
也不把源势通量等同于含非衰减平面波的总场通量。
它说明 outgoing 正号不能跨全部整数照搬。

真正的完整物理源正配对仍然有效：由
\(H(x)=(2\pi)^{-1}\int F_{\rm old}(\theta)e^{ik\theta\cdot x}d\theta\)
和 \(F_{\rm old}=-\int_\Gamma e^{-ik\theta\cdot a}q(a)ds_a\)，有限积分换序给
\[
\int_\Gamma q(a)\overline{H(a,\bar a)}\,ds_a
=-\frac{\|F_{\rm old}\|_2^2}{2\pi}
=-4k\|F_{\rm new}\|_2^2<0.                           \tag{22}
\]
但 (22) 的共轭在物理对角线上，测度是完整 \(q\,ds\)，不是原 \(\mu\)。
没有已付身份把它转换为 (9) 的正面积预算。

## 6. 实际守恒流逐项检验

以下在同一个对数覆盖的局部 \((z,w)\) 图上推导，再限制到原 \(S\)。
全源核和两个原平面相位都满足
\[
\partial_z\partial_w F_\pm=-\kappa F_\pm,\qquad
\partial_z\partial_w H^{(\#)}=-\kappa H^{(\#)},\qquad
\kappa=k^2/4.                                        \tag{23}
\]
这是二维 Helmholtz 方程，保留所有整数，因为增加的 \(J\) 项也满足它。

**两相 Wronskian 流。** 置 \(u=F_+,v=F_-\)，
\[
j_z=vu_z-uv_z,\quad j_w=vu_w-uv_w,\qquad
\partial_wj_z+\partial_zj_w=0.
\]
故 \(\omega=j_z\,dz-j_w\,dw\) 闭。可是 \(u=v=0\) 在原 \(S\) 上，
所以 \(\omega|_S=0\)。这条流的消失不是控制坐标速度的正项。
在物理片它正是通常相位电流的流形式；在零弧上的消失与物理事实一致。

**平移应力流。** 不能由上一项误说所有流都为零。还有闭形式
\[
\alpha_z=u_zv_z\,dz-\kappa uv\,dw,\qquad
\alpha_w=u_wv_w\,dw-\kappa uv\,dz,                    \tag{24}
\]
因为 \(\partial_w(u_zv_z)=-\kappa\partial_z(uv)\)，另一式类似。
在原分支上它们成为
\[
\alpha_z|_S=A_z^+A_z^-\,dz,\qquad
\alpha_w|_S=A_w^+A_w^-\,dw.                           \tag{25}
\]
这些一般非零，但不是 \(\mathsf N\,dz\) 或 \(\mathsf D\,dw\)。
例如在一段定向物理零弧上，令单位切向 \(\tau\)、法向 \(\nu=-i\tau\)，
\(q_A=\partial_\nu U\)。其值为
\[
\alpha_z=-\tfrac14|q_A|^2\bar\tau\,ds,\qquad
\alpha_w=-\tfrac14|q_A|^2\tau\,ds.                    \tag{26}
\]
方向相位没有消失；转为实方向应力就保留 \((e\cdot\nu)|q_A|^2\) 的符号。
离开物理片后 (18) 也不给同点共轭。对 (25) 积分是有符号的全纯形式关系，
不是正的 \(|Y|^{-3/2}|W'|^2dA\) 上界。

**含完整 \(H,H^\#\) 的非零流。** 再定义
\[
\Omega_+= (H^\#u_z-uH_z^\#)\,dz
            -(H^\#u_w-uH_w^\#)\,dw,
\]
以及以 \(v,H\) 替换 \(u,H^\#\) 的 \(\Omega_-\)。由 (23) 两者均闭。
在原分支上
\[
\Omega_+|_S=2H^\#A_z^+\,dz,\qquad
\Omega_-|_S=2HA_z^-\,dz,\qquad
(\Omega_+-\Omega_-)|_S=2\Phi_z\,dz.                  \tag{27}
\]
这保留了 (16) 的完整源组合。物理零弧上的第一式为
\(i\bar Hq_A\,ds\)，与 (22) 的真实源配对相容。
但它是一个全纯一形式，可以带源相关的周期；不能假设在 \(S\) 上全局恰当。
拉到原盘后圆周积分虽为零，端点各面、整数源周期和返回贡献仍需共同相消。
没有同点非负密度可由该零圆周积分丢掉。
一般 native62 入口更没有给一个完整外物理零 oval 作为任意变形的积分边界。

完整壁分部积分也未提供遗漏的正项。对源参数 \(\gamma(s)\)、\(\tau=\gamma'\)，
\(\partial_sK_a^+=-\tau(K_a^+)_z-\bar\tau(K_a^+)_w\)。
外域源对数绕一整壁无增量，故
\[
A_w^+=\eta p-\int_\Gamma K_a^+(\tau q)'\,ds
                 +\int_\Gamma\tau^2q(K_a^+)_z\,ds.    \tag{28}
\]
M62 (32) 的两个符号正确；共轭密度行同样保留两个完整积分。
\(\tau^2q\) 和 \((\tau q)'\) 均不是正权。把远源或另一相删掉才会出现的
局部正号不属于这个系统。

## 7. 正电流与解析能量：可支付的较弱界没有消费者

由零方程构造的正电流不能直接测量沿零曲面的坐标速度。
例如对每个 \(\varepsilon>0\)，
\[
\bigl[\log(\varepsilon+|F_+|^2+|F_-|^2)\bigr]\circ\mathfrak n
=\log\varepsilon.
\]
其 \(dd^c\) 拉回恒为零。不能先取含零除子的奇异电流极限，再把未定义的
切向限制当成一个正能量。
用导数向量的 \(dd^c\log\|A\|^2\) 会测到其射影变化；它涉及二阶导数和余法向方向变化，
不是 (9) 的坐标速度。等式 (14)–(16) 没有给二者的下界比较。

确实存在一个直接可支付的正 Green 能量。取同一原盘上的
\[
B_w=e^{-L_w/4},\qquad |B_w|<1,\qquad g_w=\rho^{1/4}/B_w.
\]
有限盘 Green 式给
\[
\int_{t\Delta}G_t(0,\zeta)|B_w'|^2\,dA
=\frac\pi2\left(\int_{\mathbb T}|B_w(t\xi)|^2dm-|B_w(0)|^2\right)
\le\frac\pi2(1-|B_w(0)|^2).                          \tag{29}
\]
由 (8)，换成返回核仍有这个上界。但是原目标准确地为
\[
\mathsf E_w^z(B,t)
=16\rho^{1/2}\int_{t\Delta}\mathcal G_{B,t}
                          \frac{|B_w'|^2}{|B_w|^4}\,dA.         \tag{30}
\]
未受控的权重是 \(|B_w|^{-4}\)，不是一个可丢的常数。
零损失保证这个无零有界函数没有奇异 inner 因子，并不使其倒数属于 \(H^2\)。

为准确检验这个特定跳步，可取标量例
\(B(\zeta)=(1-\zeta)/2\)、\(Y(\zeta)=\rho B(\zeta)^{-4}\)。
则 \(|Y|>\rho\)，
\(\log(|Y|/\rho)=4\log(2/|1-\zeta|)\) 是其非负 \(L^1\) 边界值的 Poisson 积分，
没有奇异损失；(29) 有限。但
\(\int|Y_b|^{1/2}dm=\rho^{1/2}\int|B_b|^{-2}dm=\infty\)。
这是对“零损失＋有界逆坐标能量即可支付 (30)”的准确反检验。
**它不是原 \(S\)，不满足完整实际双源系统，也不反驳 (2)。**
与旧奇异原子例不同，它没有用于分离边界矩和径向矩；两者在这个例子中一起发散。

尝试把 (13) 代入 (30)，只会将同一权重乘以 \(\mathsf N/\mathsf D\) 和 \(|Z'|^2\)；
(15) 表明两相强度并不留下一个可用的正因子。
反射则给 (19)，没有小于一的系数。
因此本轮可支付的正能量 (29) 与目标之间尚缺一条真正的实际源估计，
而不是另一条普通 Hardy/Green 恒等式。

## 8. 条件消费者、首个未付箭头与探针裁决

若将来通过其他实质机制证明 (2)，则 (5) 在**同一原盘**给
\(|\mathcal E|\) 的正调和主控。对
[原双色报告](two_color_native_source_revisit.md) §3 的有限点极拉回
\[
h^S=\sum_\ell c_\ell\left[E_k(t_{y_\ell})-
\frac{J(t_{y_\ell})}{4\pi}
\{R+l_{y_\ell}(z)+l_{y_\ell}^*(w)\}\right],\quad y_\ell\Subset D,
\]
其完整核界给
\[
\log^+|h^S\circ\pi|
\le C\left(1+\sqrt{(|Z|+A)(|W|+A)}+\log(1+|\mathcal R|)\right).
\]
由于 \(|X|,|Y|>\rho\)，平方根项不超过 \(C|\mathcal E|\)。
又因 \(Q\) 在右半平面，固定 \(0<\theta<1\) 时
\(\log(1+|\mathcal R|)\le C_\theta(1+\Re Q^\theta)\)。
所以获得的准确消费者是 \(\log^+|h^S\circ\pi|\) 的正调和主控，即这个全纯拉回的
Nevanlinna 有界特征接口。它不支付 \(|h^S|\) 的 \(L^1\) 矩、完整测试／源乘积的
绝对 Fubini、两色湮灭或零 Mixed 质量。R012 的完整另一色补偿仍在。

本轮首个未付箭头可定位如下：完整源约束虽给 (13)–(17)，尚没有把它转成
(30) 中逆四次权重的控制，或一个具有原返回核的可积分有符号通量比较。
已检查的流要么在分支上为零，要么为无固定符号的一形式；原反射只给两侧相等。
这解释了这些具体能量尝试为何没有支付 M62 (25)，并非笼统地说“小分母可能不好”。

没有找到一个严格更小、具有实际源依据且其消费者已闭合的新首步，故不把
“证明带权 coercivity”“证明返回能量有限”换名列作 worker 任务。
**本轮探针数 0。** max2 的有限坐标完整源／例外集渐近是不同的在途问题，未在此重做；
若它以后提供额外的定量原源关系，才有理由重新检验 (30) 的控制。
native45 的 \(v\Subset\mathbb C^*\) 系数和 \(1+|n|\le|r_*|^{1/4}\) 范围没有被外推到
\(v\to0\) 的有限坐标端。

C093–C095 的已审正面机制按原三维范围保留：局部输入逆、同一平面波下的真实远材料照射、
完整反馈闭合。它们提醒本轮不能冻结 \(p\) 后删去实际源响应；也没有提供二维单 Jordan
全部返回的正号。R007/R008 的局部 collar 与有限基底层界同样保留，未把它们升级为无穷端统一界。

## 9. 实际阅读与版本账本

| 材料 | 本轮实际读取范围与使用 |
|---|---|
| 指定任务；PROBLEM；GUIDANCE | 全文。PROBLEM 引用的当前 3C+3U USER_REQUEST、POLICY、HANDOFF 已读。OPERATOR 当前授权及语言偏好已读；历史阶段条目不作为本轮操作命令。 |
| `workers/max2/drafts/M62_transition_halfmoment_failure.md` | 全部 **731 行**，1–365、366–731；独立核对 §§2–6 的公式与常数。没有把其中的文献阅读记录算成本轮亲读。 |
| `worker_report/max2/20261021T204221Z.md` | 全部 **780 行**；首段摘要与尾段均读。另以 `cmp` 确认第 49–779 行与上述 731 行稿逐字一致，末行为额外空行；初次输出截断处已补读。 |
| GM962e0aa54fa895ab | 原生读取 metadata 与 evidence；状态 `unverified`、fact_id 空。`complete_argument` 与已读完整稿逐字比较相同，所列 SHA256 也与文件一致；不把 GM 当作事实。 |
| native62 | 完整接受 statement；proof §1、§§3–9。§3 核对起始非退化物理梯度，§4 核对物理共轭与正则项，§7 核对完整源单侧迹、源碰撞及整数，§§8–9 核对原反射及零损失消费者。未重审 §2 的完整比较几何。 |
| native45 | 完整接受 statement；proof §2、§6 定向重读，核对共同奇异集的整锥及 sheet 范围、两坐标同时趋大条件。其余证明不宣称本轮完整重验。 |
| nativee4 | 完整接受 statement；工具返回 proof 的外部来源前置段。未把本轮未展开的实际文件证明说成缺失；规范商作为已接受前提使用。 |
| nativef783 | 完整接受 statement；proof step 2 完整重读，核对两行相同的 \(-inJ_0/2\) 修正。未重验 product-root 全证明。 |
| native0e9 | 完整接受 statement；proof steps 1–3 完整重读，核对源对数、entire-cosh 常数、原圆人工边界比较。未重新审计 entropy 与附加 joint-growth 两节。 |
| `mixed_end_antistokes_harmonic_measure_screen.md` | 全部 250 行，作为旧失败边界读取；没有重做长度—面积或 direct-tract 文献筛查。 |
| `two_color_native_source_revisit.md` | 全部 270 行，重点 §3 完整点极拉回及 §§4–5 全源补偿。沿用该审计的历史范围，不冒充本轮重读 R012 原件。 |
| `c093_c095_positive_interfaces.md` | 全部 115 行单独读，保留正面机制及已知勘误；没有整库重证。 |
| `history_r017_interfaces.md` | 定向第 1–100 行，含全源、monodromy、真实反演和有限权重接口。未把该文件其余部分或其长原件计作本轮全文阅读。 |

本轮没有识别出可立即套用且缺口更小的外部能量定理，故没有新增一般文献巡游或导入未经检查的 primary 结论。
§§2–8 的新恒等式均在本报告中直接给出推导，仍只是 helper advice。
最初 fact_get 使用带 `native` 的 id／显式项目参数返回错误；使用本 home 的原生项目绑定及裸 fact_id 后成功。
这不是事实图缺失或 verifier 故障。

读取时的 SHA256：

| 文件 | SHA256 |
|---|---|
| 指定任务 | `8d45c5fde8de44b992061551e4698c3a80454a44a917a9cf8a3c42bd31087aee` |
| M62 完整稿 | `d9aa9d2d599f8ae4d7ab238febcac518b58346cae8ef91765223792a744bb210` |
| max2 20:42:21Z 报告 | `f98144e648054d3a0883c293fb5064f056742630aa1808d97d4748d487889b7d` |
| 两色 native 对照 | `b24598e7ceff940858ff675996c652f9d99e83b9715ea737c52fe74e184ec411` |
| 旧 anti-Stokes 筛查 | `783e4d78b9b409487efb6b5af5fb6b4f81cfec04194d2c931a5deab7e9bc074f` |

仅新增本文。未启动演员、计算、派工或 gate，未提交事实，未读工人私有记忆，
未改 GM／事实图／Goal／模型／账号，未外发。任务属于 U 的有界能量审计；
原题 C 构造及兄弟 U 渐近任务均未接管。
