# U3：规范 Dirichlet Fock 电流的半轴非消失与全壁补弧

2026-10-22，sub7；执行
[本轮任务](../../tasks/helper_actual_glancing_source_nonvanishing_20261022.md)。
本件是 **ADVICE / UNVERIFIED**，不是 fact；未派工、未调用 gate。

**结论。尚未证明整个实轴无零，也没有找到实零。新的完整解析推导给出阴影半轴
\(x\ge0\) 的严格、显式非消失下界，包括切点本身。**
其机制是旋转 Airy 倒数的精确变换、Airy 零点处导数的交错单调性、一个粗而严格的
Sturm 比较界，以及对完整留数级数的 Abel 求和。不是第一模态截断或有限采样。
若此推导经工人核查，原来未知的两个完整切点核心只剩各自**照明侧的一个固定有限
规范区间**。全壁仍须支付这个区间及实际加权点态误差，故没有完整绕数证书。

## 1. 固定对象和来源字典

原来的 \(k>0,d,p=e^{ikd\cdot x}\) 不变。参考几何先固定一个足够小的
\(0<\eta<1/8\)：
\[
 h_\eta(\phi)=1+\eta\sin3\phi,
 \qquad \rho_\eta=1-8\eta\sin3\phi>0,
 \qquad D_K=(K/k)B_\eta.
\]
\(B_\eta\) 是合法的解析严格凸连通体。只对这个固定参考体使用 native f5 的有限
解析参考体族；不要求任意变化形状的一致性。令 \(N=K^{1/3},\epsilon=N^{-1}\)，
参考问题的 \(w_K=K^{-1}\partial_\nu U_K\) 使用从材料指向流体的法向。
物理电流恰为
\[
 q_{D_K}((K/k)X)=k w_K(X).
 \tag{1}
\]

从任一切点 \(g\) 向阴影取弧长 \(u\)，使 \(X_g'(0)=d\)。两个切点的这个方向相反，
不能都当作全壁逆时针方向。native f5 的坐标和载波为
\[
 \sigma=u/\epsilon,\quad y_{\rm old}=t/\epsilon^2,
 \quad E_g=e^{iK(d\cdot g+u)},\quad c_g=(2\kappa_g)^{1/3},
 \quad x=c_g^2\sigma/2,\quad y=c_g y_{\rm old}.
 \tag{2}
\]
复法向为 \(X+\omega t\nu\)，\(\omega=e^{i\pi/3}\)。因此物理归一化法向是
\(\omega^{-1}K^{-1}\partial_t\)。规范曲率 \(\kappa_g=1/2\) 时 \(c_g=1\)，
\(x=\sigma/2\)。以下另记
\[
 \gamma=-i\omega=e^{-i\pi/6}.
\]
它不是 native proof 中的正曲率作用量或其 deficit。

规范场及函数严格采用上一份报告 (23) / native f5 (C1)：
\[
 G_0(x,y)=e^{-ix^3/3+i\omega xy}
 -\int_{\mathbb R}e^{iqx}\operatorname{Ai}(q)
       {\operatorname{Ai}(y+\omega^2q)\over\operatorname{Ai}(\omega^2q)}\,dq,
 \qquad \mathcal F(x)=\omega^{-1}\partial_yG_0(x,0).
 \tag{3}
\]
Fourier 约定为 \(f(x)=\int e^{iqx}\widehat f(q)dq\)，其正向系数是 \(1/(2\pi)\)。
因而 \(\int e^{iqx}\operatorname{Ai}(q)dq=e^{-ix^3/3}\)，入射系数仍为一。
一般曲率的首阶电流为
\[
 w_{g,0}=\epsilon c_g E_g\mathcal F(c_g^2\sigma/2).
 \tag{4}
\]
这里保留 \(E_g\)；没有把两个 launch 的相位重新校准为同相。

**精确的 DGS07 对应。** 设 \(A(q)=\operatorname{Ai}(q)\)，
\(B(q)=\operatorname{Ai}(\omega^2q)\)。二者满足同一方程 \(v''=qv\)，故
\[
 A'B-AB'=A(0)A'(0)(1-\omega^2)={i\omega\over2\pi}.
 \tag{5}
\]
使用 \(\omega^{-1}=-\omega^2\)，在 tempered Fourier 意义下先合并入射法向和散射法向：
\[
 \boxed{\displaystyle
 \mathcal F(x)={-i\omega\over2\pi}
       \int_{\mathcal C_\theta}{e^{iqx}\over\operatorname{Ai}(\omega^2q)}\,dq
       ={-i\omega\over2\pi}e^{-ix^3/3}\Psi(-x).}
 \tag{6}
\]
其中 \(\Psi\) **就是** DGS07 (5.3)，无未定常数或共轭：
\(\Psi(\tau)=e^{-i\tau^3/3}\int_{\mathcal C_\theta}
 e^{-iq\tau}/\operatorname{Ai}(e^{2\pi i/3}q)dq\)。
\(\mathcal C_\theta\) 从 \(e^{i(\pi-\theta)}\infty\) 到 0 再到 \(+\infty\)，
\(0<\theta<\pi/6\) 可固定得足够小，所有 \(q=\omega a_n\) 极点都在轮廓上方。
这与该文 Fig.2 的方向相同；本轮查看了原 PDF 的定义页和轮廓页。
照明是 \(x<0\)，即 DGS 的 \(\tau>0\)。

特别小心：(3) 的各个 Airy Fourier 项不能未经处理就分别变形到同一衰减轮廓。
先用 \(ix e^{-ix^3/3}=-\int e^{iqx}A'(q)dq\) 和 (5) 完成抵消，
再变形 (6) 的**倒数**积分；这时两端都有 Airy 指数衰减，导数也可交换。
Hewett 的 forked-contour 讨论解释了原场拆项的这种风险。

再令
\[
 H(z)={1\over2\pi i}\int_{-i\infty}^{i\infty}
                   {e^{z\zeta}\over\operatorname{Ai}(\zeta)}d\zeta.
 \tag{7}
\]
积分绝对收敛且定义整函数：分母倒数沿虚轴为
\(O((1+|v|)^{1/4}e^{-c|v|^{3/2}})\)，压过任意固定 \(e^{C|v|}\)。
把 \(\zeta=\omega^2q\) 后的两条射线变形到虚轴，无极点穿越，给出第二个精确字典
\[
 \boxed{\mathcal F(x)=\omega^{-1}H(\gamma x).}
 \tag{8}
\]
所有积分使用向上的虚轴方向。这也独立检查了 (6) 的符号。

## 2. 新的解析推导：完整阴影半轴有非零余量

令 \(0<a_1<a_2<\cdots\) 满足 \(\operatorname{Ai}(-a_n)=0\)，
\(D_n=\operatorname{Ai}'(-a_n)\)，\(b_n=|D_n|^{-1}\)。下文得到
\[
 c_\star=1-\frac12\sqrt{\frac67}\left(1+\frac2{\sqrt3}\right)>0,
 \qquad
 \operatorname{Re}\{\omega e^{\gamma a_1x}\mathcal F(x)\}
       \ge c_\star b_1\quad (x\ge0).
 \tag{9}
\]
特别地
\[
 |\mathcal F(x)|\ge c_\star b_1 e^{-\sqrt3 a_1x/2}\quad(x\ge0).
 \tag{10}
\]
这是待工人验证的完整 proof attempt；不是已经接受的附加结论。

**2.1 全留数，而非只留第一根。** 对 \(\operatorname{Re}z>0\)，(7) 向左闭合得
\[
 H(z)=\sum_{n\ge1}{e^{-a_nz}\over D_n}.
 \tag{11}
\]
级数在每个 \(\operatorname{Re}z\ge r>0\) 绝对、一致收敛。
这里可以用具体矩形支付闭合轮廓。选趋于无穷的 \(R_j\) 满足
\(2R_j^{3/2}/3+\pi/4=\pi/2+j\pi\)，用顶底高度 \(\pm R_j\)、
左边 \(\operatorname{Re}\zeta=-R_j\)、右边为虚轴的矩形。
顶底边的 Airy 扇区渐近给 \(|1/\operatorname{Ai}(\zeta)|\le
C R_j^{1/4}e^{-cR_j^{3/2}}\)。在左边，双指数振荡展开给
\[
 |1/\operatorname{Ai}(-R_j+iv)|
       \le C R_j^{1/4}e^{-c\sqrt{R_j}|v|},\qquad |v|\le R_j.
\]
理由是：\(|v|\le R_j^{-1/2}\) 时实相位距所选 \(\pi/2+j\pi\)
为 \(O(R_j^{-3/2})\)；更大 \(|v|\) 时复相位的虚部模至少
\(c\sqrt{R_j}|v|\)，\(|\sin(a+ib)|\ge|\sinh b|\)。展开误差为
\(O(R_j^{-3/2})\) 乘同一指数，可一致吸收。
于是左边积分至多 \(C R_j^{-1/4}e^{-R_j\operatorname{Re}z}\)，
顶底边至多一个多项式乘 \(e^{-cR_j^{3/2}+C_zR_j}\)，都趋零，且对
\(\operatorname{Re}z>0\) 的紧集一致。留数是 \(1/D_n\)，不是 \(1/D_n^2\)。
同样可直接在 (6) 的上半平面闭合，得到
\(\mathcal F(x)=\omega^{-1}\sum_n e^{i\omega a_nx}/D_n\)，\(x>0\)。
这与 native f5 首模 \(\omega^{-1}e^{i\omega a_1x}/D_1\) 完全一致。

**2.2 导数幅度严格增长。** 置 \(f(t)=\operatorname{Ai}(-t)\)。则
\[
 f''+tf=0,\qquad {d\over dt}(f'^2+tf^2)=f^2.
 \tag{12}
\]
在相邻零之间积分可知 \(D_{n+1}^2>D_n^2\)。因此 \(b_n\) 严格下降；
Airy 振荡渐近还给 \(b_n\to0\)。由 Ai 在最右零右侧为正，
\(D_n=(-1)^{n-1}/b_n\)。这一步只使用实 Airy ODE 的符号，不把它直接套给 \(\mathcal F\)。

**2.3 一个无需小数表的定量二根界。** 取
\(\xi=2t^{3/2}/3\)，\(v(\xi)=t^{1/4}f(t)\)。直接微分给
\[
 v''+\left(1+{5\over36\xi^2}\right)v=0.
\]
以 \(v=R\sin\vartheta,v'=R\cos\vartheta\) 定义连续 Prüfer 角。
因为 \(\operatorname{Ai}(0)>0\)，\(v\sim C\xi^{1/6}\)，
所以 \(\vartheta(0+)=0\)，且
\[
 \vartheta'=1+{5\over36\xi^2}\sin^2\vartheta>1
 \quad\hbox{除离散点外}.
\]
第二个零对应 \(\vartheta=2\pi\)，于是
\[
 a_2^{3/2}<3\pi.
 \tag{13}
\]

在 \([a_1,a_2]\) 把 \(f\) 改变实符号并除以 \(|D_1|\)，得
\(Y(a_1)=0,Y'(a_1)=1,Y>0\) 于开区间。令 \(b=a_2\)。比较常系数方程或其 Duhamel 式
\[
 Y(a_1+\tau)={\sin(\sqrt b\tau)\over\sqrt b}
 +\int_0^\tau {\sin(\sqrt b(\tau-r))\over\sqrt b}
              (b-a_1-r)Y(a_1+r)dr
\]
首先说明 \(a_2-a_1\ge\pi/\sqrt b\)：否则在第一个零处右边仍严格正。
继而在 \(0\le\tau\le\pi/\sqrt b\) 有
\(Y(a_1+\tau)\ge\sin(\sqrt b\tau)/\sqrt b\)。由 (12)、(13)，
\[
 {D_2^2\over D_1^2}-1
  =\int_{a_1}^{a_2}Y(t)^2dt
  \ge {\pi\over2a_2^{3/2}}>\frac16,
 \qquad {b_2\over b_1}<\sqrt{\frac67}.
 \tag{14}
\]
这避免把 Airy 根的浮点表当作认证，也不依赖新的数学计算。

**2.4 Abel 求和把完整交错尾放进一个圆盘。** 令
\[
 A(u)=\sum_{a_n-a_1\le u}{1\over D_n},\qquad u\ge0.
\]
由交错幅度下降，对每个 \(u\) 都有
\[
 b_1-b_2\le A(u)\le b_1.
\]
对 \(\operatorname{Re}z>0\)，绝对收敛允许逐项积分，(11) 等价于
\[
 e^{a_1z}H(z)=z\int_0^\infty e^{-zu}A(u)du.
 \tag{15}
\]
设 \(m=b_1-b_2/2\)，则
\[
 \left|e^{a_1z}H(z)-m\right|
 \le {b_2\over2}{|z|\over\operatorname{Re}z}.
 \tag{16}
\]
故在 \(|\arg z|\le\pi/6\)，
\[
 \operatorname{Re}(e^{a_1z}H(z))
 \ge b_1-\frac{b_2}{2}\left(1+\frac2{\sqrt3}\right)
 \ge c_\star b_1>0.
\]
常数严格正是纯代数事实：
\[
 \left[\frac12\sqrt{\frac67}(1+2/\sqrt3)\right]^2
       =\frac12+\frac{2\sqrt3}{7}<1
\]
因为 \(48<49\)。取 \(z=\gamma x\)，再由整函数连续性令 \(x\downarrow0\)，得到 (9)、(10)。
每个高 Airy 模都在 (15) 中；未用一个可能在切点附近失效的首模相对误差。

## 3. 剩余区间、失败步骤与可用的正性

(9) 不能直接继续到 \(x<0\)：此时 \(\operatorname{Re}(\gamma x)<0\)，
(11)、(15) 的指数级数和 Laplace 积分都不收敛。
这不是可忽略的常数损失，而是把留数展开越过其表示域的错误。

不过切点附近也有一个明确的双侧零点排除邻域。设
\[
 M_1={1\over2\pi}\int_{\mathbb R}
       {|v|e^{|v|}\over|\operatorname{Ai}(iv)|}dv<\infty,
 \qquad
 \delta_0=\min\{1,c_\star b_1/(2M_1)\}.
\]
(7) 给 \(\sup_{|z|\le1}|H'(z)|\le M_1\)，故
\[
 |\mathcal F(x)|\ge c_\star b_1/2\quad (|x|\le\delta_0).
 \tag{17}
\]
这一定义使用收敛的确切积分，不是对 \(M_1\) 作未经认证的数值代入。

DGS07 的照明端展开与 (6) / native f5 的照明归一化相配后给
\[
 \mathcal F(x)=2ix e^{-ix^3/3}(1+O(|x|^{-3})),\quad x\to-\infty.
 \tag{18}
\]
因此可固定 \(R_->\delta_0\)，使 \(|\mathcal F(x)|\ge |x|\) 对 \(x\le-R_-\) 成立。
本件没有提供数值化的 \(R_-\) 或声称它等于 1。唯一未控制的规范实区间是
\[
                         [-R_-,-\delta_0].
 \tag{19}
\]
这个区间上的零即使存在也只有有限个，因为 \(\mathcal F\) 整且非恒零。
有限性本身不排除零，也不能把这些零删去。

**实正性连接及其限制。** 本轮新读 Balabdaoui–Wellner，arXiv:1203.0828v2，
(1.4)、Proposition 2.2 及其证明。按其正向 Fourier 符号，
\(H(z)=2^{-1/2}g_{2^{-1/2}}(-z)\)。其严格 PF∞ 性给 \(H(t)>0\) 于实 \(t\)。
这提供实轴正性的独立检查，但我们需要的是斜线 \(z=\gamma x\)；全正性、
实对数凹性不能自动旋转成 (19) 上的复值下界。新的 (15)–(16) 正是补上阴影侧旋转控制的步骤。
此统计文献不作为 (9) 的必要前提。

**能量／ODE 检验。** 在规范变量中 \(G_{0,x}=-\gamma(-\partial_y^2+y)G_0\)。
阴影正常衰减域中的能量式控制整个法向剖面的范数；齐次 Dirichlet 端的边界乘积为零，
没有产生某一个 \(x\) 的 \(|G_{0,y}(x,0)|\) 正下界。
照明侧入射在这个旋转法向上增长，更不能无条件使用同一 L² 能量。
也没有从 \(\operatorname{Ai}''=z\operatorname{Ai}\) 得到 \(\mathcal F\) 的同一实 Sturm 方程：
倒数满足非线性微分关系，Fourier 后出现卷积。本文的 Sturm 论证只用于 (14)，
没有把它误说成对复电流的振荡定理。

未取得 (19) 的正实部表示或无零论证。一个可能足够、但本件未证明的更强照明侧断言是
\(\operatorname{Re}[i e^{ix^3/3}\mathcal F(x)]>0\) 对 \(x\le0\)。
它与切点和照明渐近相容；这里只标为可反检验的想法，不作为任何消费者前提。

## 4. 从规范下界到实际全壁补弧：逐区余量

固定包含唯一作用量相等点的紧阴影弧 \(J\)，与 U2 的相同 \(J\) 及尺度区间配合。
以下只使用 native f5 的**一个完整**近似 \(w_M\)，所有高阶系数由其 (C1)–(C7) 决定。
取 \(\Gamma=\lambda\min(S_1,S_2)\)，\(\lambda=\sqrt3 a_1/2^{4/3}\)。
调用实际误差必须另有
\[
 \mathcal E_M(K):=\|e^{N\Gamma}(w_K-w_M)\|_\infty=o(\epsilon)
 \tag{20}
\]
并对所用整个尺度区间一致。U2 所追求的 \(o(K^{-1})\) 更强；这里不重推其临界迹论证。
native f5 (G2) / native209 (R) 本身只给 L²，**不直接给 (20)**。
它们支付的完整残差和宽度一致的 H² 输入仍保留为已接受工具。

每区比较如下；常数可依赖先固定的 \(\eta,J\) 和构造阶，与后取的 \(K\) 无关。

| 补弧部分 | 对完整有限近似的余量和比较 | 尚需条件 |
| --- | --- | --- |
| 固定照明核心，\(-d\cdot\nu\ge a_0>0\) | \(w_M=e^{iKd\cdot X}(2i d\cdot\nu+O(K^{-1}))\)，故 \(|w_M|\ge a_0\) | (20) 足够；无需 Fock 无零 |
| 扩大的照明尾，\(-5\rho_K\lesssim u\le-2R_-\epsilon/c_g^2\) | (18) 给首电流 \(\gtrsim\epsilon|\sigma|\asymp|u|\)。所有有限高阶项的相对误差趋零 | 下面的固定阶／窗口选择；(20) |
| 照明 GO 接缝，\(u\asymp-\rho_K\) | 两侧同为 \(2i(d\cdot\nu)e^{iKd\cdot X}\) 加小相对误差，余量 \(\gtrsim\rho_K\) | 比较复相位后才能混合 cutoff |
| 每个切点的 \(|x|\le\delta_0\) | (4)、(17) 给 \(|w_M|\gtrsim\epsilon\)；有限修正为 \(O(\epsilon^2)\) | (20)；这部分不再需要新的无零假设 |
| 每个阴影 Fock 半核心，\(0\le\sigma\le2D\log K\) | (10) 给 \(e^{N\Gamma}|w_M|\gtrsim\epsilon\)，所有正常模都保留 | 采用本件 (9) 的工人核查；(20) |
| 阴影 Airy／对数重叠，\(D\log K\le\sigma\le2D\log K\) | 同一个 launch 的完整 Fock 与有限 transport 相差 \(o(\epsilon e^{-N\Gamma})\)，混合后余量不变 | 完整匹配及余项，不只比较两个模长 |
| 对数区外的阴影补弧 \(\Gamma_{\rm wall}\setminus J\) | 短作用量支首系数非零，长支与短支之比 \(O(e^{-N\Delta_J})\)，加权余量 \(\gtrsim\epsilon\) | \(\Delta_J>0\) 固定；保留两支和全部残差；(20) |
| 两个照明侧窄条，\(x\in[-R_-,-\delta_0]\) | (4) 的首项是否有正下界，正是 (19) | **唯一剩余的规范无零条件**；若有零则用第 5 节 |

这里 \(\rho_K=\epsilon^{1-\delta}\)，与 native f5 的非对称 glancing patch 一致。
照明高阶比较的细节：先固定完整阶 \(J_*\)，把 \(G_j=p_j+S_j\) 的所需壁导数和
Taylor 余项统一记为 \(C_{J_*}(1+|\sigma|)^{P_{J_*}}\)。可再减小固定 \(\delta\)，
使 \(\delta P_{J_*}<1\) 且 \(\delta<1/8\)。于是
\(\sum_{j\ge1}\epsilon^j\partial_yG_j=o(1)\) 在
\(|\sigma|\le5\epsilon^{-\delta}\) 一致成立；相对于 (18) 更小。
精确入射相位与其 cubic 首项的差为 \(O(\epsilon\sigma^4)=o(1)\)。
因此没有把不同载波的两个非零量直接用 cutoff 相加。
GO 壁修正依次以 \((K|d\cdot\nu|^3)^{-1}\) 为小量；在该接缝为 \(K^{-\delta}\)。

阴影比较的细节：native f5 的 \(G_j\) 是第一模的多项式剖面加完整第二谱隙余项。
对于 \(0\le\sigma\le2D\log K\)，高阶相对贡献至多
\(C\epsilon(1+\log K)^{P_{J_*}}\)；很小 \(\sigma\) 用局部光滑性，较大 \(\sigma\)
用完整谱隙式。精确作用量和冻结作用量的差为 \(O(\epsilon\sigma^2)\)。
入射 Taylor 余项在 action 权下的额外 \(K^{C_D}\) 成本由完整固定阶支付。
在对数接缝，正常补谱相对第一模为
\(O((1+\log K)^P K^{-(d_2-d_1)D})\)，有限匹配余项同样趋零。
这些是同一个复场的差估计，故产生混合接缝的下界。

在固定阴影补弧，完整分支为
\[
 z_g=\epsilon B_g(s,N)e^{-N\Gamma_g(s)}
       e^{iK(d\cdot g+u_g)+i\mu N S_g},\quad
 B_g=\sum_{j=0}^{J_*}\epsilon^j b_{gj}(s),
\]
\[
 b_{g0}(s)={\omega^{-1}c(s)^{3/2}\over D_1\sqrt{c_g}},
 \qquad \mu=a_1/2^{4/3}.
\]
离开 \(J\) 后的作用量差有固定下界；主支 \(B_g=b_{g0}+O(\epsilon)\)，
\(b_{g0}\) 在完整固定弧上有正模下界。另一支包含在比较中，terminal cutoff 删除的分支
由 native f5 的正作用量差支付。实际完整圈返回由周期误差承担，未假定它等于零。

实际误差使用的准确身份仍是
\[
 e_K=U_c-V_M=\zeta_b(s_c-S_M),\quad
 P_Ke_K=[P_K,\zeta_b](s_c-S_M)-\zeta_bP_KS_M,
 \quad e_K\in D_{b_K},
\]
\[
 \|e^{N\Gamma}P_Ke_K\|_2\le C_MK^{-M},\qquad
 b_K=c_bA_0\log K/N.
 \tag{21}
\]
\(s_c\) 是完整实际原平面散射层；两端零迹、所有 normal cutoff、接缝和返回仍在 (21)。
native209 的 \(K^{A_0\Gamma_*}\) 损失及任意固定阶的次序不能略去。

所以，**若** (19) 非零且 (20) 在相同尺度区间已独立证明，则存在 \(c>0\)，
\[
 \inf_{s\in\Gamma_{\rm wall}\setminus J}
        e^{N\Gamma(s)}|w_K(s)|\ge c\epsilon.
 \tag{22}
\]
目前只能把两个 (19) 对应的照明侧窄条从这个条件性结论中分离出来。
物理源下界再乘原固定 \(k\)。U2 的 J 矩形边界有更弱的 \(K^{-1}\) 余量；
本件没有用补弧的 \(K^{-1/3}\) 余量替代它。

## 5. 假如剩余规范区间有零：应交付什么

没有发现或认证任何这样的零。若将来得到实零 \(x_j<0\)，它不自动产生实际
\(q(s,K)\) 的简单零：规范首项只依赖一个实变量，在 \((x,K)\) 平面中退化成零线。
必须使用完整 \(p_j+S_j\)、精确入射、另一支和实际误差。
对本题几何还可直接看到 \(\kappa'_g=0\)：\(\rho_\eta\) 在两个切点的局部法向角
都是偶函数。因此不能默认第一曲率导数修正提供横向解开。

可把每个切点的所有候选零放进一个随 K 移动的壁条
\(u=2x/(c_g^2N)\)，\(-R_-\le x\le-\delta_0\)。需证明在每个
条与同一尺度区间的**完整边界**上实际源非零，再给它的 Brouwer 总度。
两个局部向阴影的坐标相对全壁方向相反，转成 \(ds\wedge dK\) 后才能相加。
令这样得到的总补弧度为 \(d_{\rm gl}\)。若 U2 的 J 内实际度为 \(-1\)，则
\[
 \operatorname{wind}q(K_m^+)-\operatorname{wind}q(K_m^-)=1-d_{\rm gl}.
 \tag{23}
\]
一个充分的 glancing 消费者是完整 \(d_{\rm gl}=0\)；更一般地只需
\(d_{\rm gl}\ne1\) 即得到非零跳跃。尺度端点上的所有壁点也须非零。
此处没有声明任何度已经算出。

例如规范简单零处，有限展开的第一个不沿 \(\mathcal F'(x_j)\mathbb R\) 的修正
若出现在 \(\epsilon^r\)，且有经过核查的正横向余量，可能使实际壁无零；
这需要修正实位移后的完整有限函数下界，以及实际误差
\(o(\epsilon^{r+1})\)。若要进一步声称实际唯一简单零，则还须真实 C¹ 误差。
C⁰ 边界度允许多个或退化零，不能被简单性语言替换。

## 6. 一项明确的后续工人问题

**只建议一个问题，不派工：照明侧规范余量。** 在 (3)、(6) 的精确规范下证明
\[
 \exists c_->0\quad |\mathcal F(x)|\ge c_-(1+|x|)\quad(x\le0).
 \tag{24}
\]
具体工作域就是 (19)：先固定带严格余项的照明阈值 \(R_-\)，保留本件明确的
\(\delta_0\)，再证明该有限闭区间有正最小模。可使用一个有相位控制的精确轮廓表示，
或具有严格余项的复解析包围；有限采样不够。若否定 (24)，交付精确实零的解析认证
及其重数，不把近零数值当作答案。
工人应同时独立核查 (5)–(16)，将其作为同一个规范函数结论的阴影侧部分，
不要另开 generic literature job，也不重做 U2 的实际局部度或加权迹。

这是从整个实轴问题消掉完整阴影半轴后的一个具体剩余问题。
它仍可能需要新的复分析思想；未将“剩一个区间”夸大为已解决或例行计算。
如果 (24) 成立，结合本件条件性补弧消费者和 U2 的实际 C⁰ 结果，才可以进入全壁绕数闭合。

## 7. 来源、读取边界和评级

本轮完整读取上一份 508 行 source-winding 报告、指定任务和当前指导。
重新取回 native f5e1683a4b201c5b / 209e370a8eed8fc1 的完整接受陈述和证明；
精读 f5 §§1–3、§4 的壁归一化、§§6–9；209 §2 的宽度一致 H² 估计及 §3 迹，
并核对其完整 (R)/(A) 消费者。未把取回证明中遗留的 AUTHOR 状态行当作当前事实状态：
当前接受状态以 native fact_get 为准。未声称重新逐字审查 f5 所有局部 selector 细节。
ROUTES / 最新 checkpoint 只读相关定位范围；未读兄弟正在变化的稿件或工人私有记忆。

| 原件及版本 | 本轮读取／用途 | 限制 |
| --- | --- | --- |
| DGS07，Numer. Math. 106 (2007), 471–510，DOI 10.1007/s00211-007-0071-4；本地既有正式 PDF/TXT | Thm.5.1、Rem.5.2、Fig.2、Thm.5.4；PDF pp.494–495 的公式图像再核对 | 整函数、渐近及粗导数，不是现成的全实轴无零定理 |
| Hewett，arXiv:1404.6370v2，2015-01-22；本地既有 PDF/TXT；正式 DOI 10.1016/j.wavemoti.2015.05.003 | §2.1 的原平面 Fock 场／轮廓；§2.3 和 Appendix B 的符号及 Wronskian | caret 有 \(1/\operatorname{Ai}^2\) 或 Airy ratio，不能代换本件 \(1/\operatorname{Ai}\) |
| Balabdaoui–Wellner，arXiv:1203.0828v2，2014-02-05；Bernoulli 20(1), 231–244，DOI 10.3150/12-BEJ483 | 新下载；(1.4)、§2 Proposition 2.2 及证明，§3 的指数卷积结构 | 实 PF∞／正性可作字典；不宣称其证明复斜线无零 |
| NIST DLMF §§9.2、9.7、9.9 | Airy 初值、Wronskian、扇区渐近和实零习性；(13)–(14) 另给自足粗界 | 数值表不是本件证明输入 |

本轮新增原件：`literature/papers/1203.0828v2.pdf` 及对应 `.txt`。
下载前检查既有文件，未重复下载 DGS/Hewett。arXiv 页面确认上述两个 v2 是页面当前版本。
图像核读保存在同 notes 目录 `dgs07-fock-definition-page.png`、`dgs07-fock-contour-page.png`。

PDF SHA256：

- DGS07：`f274486a07d03f6374124ac4474439db18768ea73fb64d10de163fc71ea36599`
- Hewett v2：`f4a18d8ac2d0eefbb9568b10369c0e93365c2fbc6d28d6537774863ecbc220d5`
- Balabdaoui–Wellner v2：`6829994ec90bf7c6e9da044e9bf28325bcde24196b78344f3f735cac8fabe59d`

公开源链接：[DGS DOI](https://doi.org/10.1007/s00211-007-0071-4)，
[Hewett v2](https://arxiv.org/abs/1404.6370v2)，
[Balabdaoui–Wellner v2](https://arxiv.org/abs/1203.0828v2)，
[DLMF 初值／Wronskian](https://dlmf.nist.gov/9.2)，
[DLMF 渐近](https://dlmf.nist.gov/9.7)，[DLMF 零点](https://dlmf.nist.gov/9.9)。

搜索 ledger：先查本项目 GM，之后以 theorem search 检索 reciprocal Airy / Dirichlet Fock
real-axis nonvanishing，返回未适用条目；公开 primary-source 检索覆盖 Fock integral、
soft acoustic current、Groeneboom reciprocal transform、PF∞、Sturm Airy zero bounds。
未发现可直接调用的全实轴无零定理。Sandström 2012 页面只作线索，未采用其未读全文；
Neher 的已发表区间根表和 Pittaluga–Sacripante 摘要只作为初始查界线索，最后由 (13)
自足替代，均不是本件承重前提。没有把负搜索当不存在证明。

依据 `assessing-genuine-mathematical-progress`，评级为
**modest but real progress（有限真实进展，尚属建议）**：
相对前次只知道两端最终非零，现在有精确规范字典、无小数／无采样的整条阴影半轴
下界 (9)，以及匹配实际全壁消费者的 \(\epsilon\) 余量。
这是对关键引理的实质部分推进；有限照明区间仍未解决，实际 C⁰ 误差也在另一份额，
没有新 native 事实、完整绕数反例或一般唯一性结论。
R016/R017 在原完整孤立核、两源处处非零及规定绕数前件下的分离器不受影响。

本轮没有数学脚本或计算、fact_submit、actor、共享存储编辑、Goal／模型／账号操作、
外部消息或发布。只增加本报告、所读新公开原件和两张原文核读图像。
本有界调查自然结束，后续分配由 main 决定。
