Run_id: 20260908T132932Z_08e85b1c0834. Statement: # M6_optical_green_v1: exact auxiliary countermodel, NOT original sound-soft counterexample


固定任意 $k>0$、$d\in\mathbb S^2$，入射波严格为

\[
p(x)=e^{ikd\cdot x}.
\]

存在不同的有界开障碍物 $D_1,D_2\subset\mathbb R^3$，边界为局部单侧 $C^\infty$ 曲面，各自外域 $G_i=\mathbb R^3\setminus\overline D_i$ 连通，以及场

\[
U_i=p+w_i,
\]

满足以下全部条件：

1. $(\Delta+k^2)w_i=(\Delta+k^2)U_i=0$ 在整个 $G_i$；$w_i$ 外向并光滑到障碍物边界附近。
2. 按 $w_i(r\theta)=e^{ikr}F_i(\theta)/r+O(r^{-2})$ 的同一规范，完整复远场严格相同：$F_1=F_2=:F$。
3. 该完整复远场还精确满足
   \[
   \operatorname{Im}F(d)=\frac{k}{4\pi}\int_{\mathbb S^2}|F(\theta)|^2\,dS_\theta.
   \tag{OT}
   \]
4. $G_1\cap G_2$ 中有一个含原点的有界分支 $C_0$，在其每一点 $U_1\ne U_2$。
5. 存在共同边界分量 $\partial Q\subset\partial D_1\cap\partial D_2$，在全部该边界上
   \[
   |U_i|\ge\frac{1341}{7921}>0.
   \tag{BC-fail}
   \]

因此，即使补入 (OT)，这些前提仍不能推出所有公共外域分支上的场相等。(OT) 在本文中只是一条已逐项验证的标量等式。本文不声称存在满足所有入射方向的物理散射算子，不声称酉性、局部无吸收边界条件或真正声软可实现性。


Audit only this complete scoped theorem and proof. The complete original sound-soft single-far-field uniqueness goal remains UNRESOLVED. These fields strictly fail the entire-boundary Dirichlet condition. Do not upgrade a scalar optical identity to operator unitarity or physical realizability.

Execution constraints: gpt-6-astra / ultra; no installation, upgrade, paid API fallback, external publication, Device B actions, or changes to the submitted proof. Mathematical errors/gaps must be reported.
. Proof:
# 满足标量光学恒等式的 Green 曲面积分辅助反模型

日期：2026-09-08。RH_MODE = AUDIT_RH；核验层级：AUDIT_FINDING_ONLY。本文是可独立复核的完整陈述与证明，所用几何、符号和有理数常数另经独立子代理重算。没有运行原生验证器、Device B 或 Lean，没有安装、升级或发布。未读取原生 lead 的 M4 证明。

本文件是独立的缩放版本；没有修改已经冻结的 GREEN_SURFACE_COUNTERMODEL.md 或其 CHECKSUMS.sha256。两个版本都不是声软物理反例。此版本进一步精确满足一个固定入射方向的无吸收光学定理所具有的**标量恒等式**，但仍在指定整个边界分量上严格违反 Dirichlet 条件。

## 1. 待检命题与范围

固定任意 $k>0$、$d\in\mathbb S^2$，入射波严格为

\[
p(x)=e^{ikd\cdot x}.
\]

存在不同的有界开障碍物 $D_1,D_2\subset\mathbb R^3$，边界为局部单侧 $C^\infty$ 曲面，各自外域 $G_i=\mathbb R^3\setminus\overline D_i$ 连通，以及场

\[
U_i=p+w_i,
\]

满足以下全部条件：

1. $(\Delta+k^2)w_i=(\Delta+k^2)U_i=0$ 在整个 $G_i$；$w_i$ 外向并光滑到障碍物边界附近。
2. 按 $w_i(r\theta)=e^{ikr}F_i(\theta)/r+O(r^{-2})$ 的同一规范，完整复远场严格相同：$F_1=F_2=:F$。
3. 该完整复远场还精确满足
   \[
   \operatorname{Im}F(d)=\frac{k}{4\pi}\int_{\mathbb S^2}|F(\theta)|^2\,dS_\theta.
   \tag{OT}
   \]
4. $G_1\cap G_2$ 中有一个含原点的有界分支 $C_0$，在其每一点 $U_1\ne U_2$。
5. 存在共同边界分量 $\partial Q\subset\partial D_1\cap\partial D_2$，在全部该边界上
   \[
   |U_i|\ge\frac{1341}{7921}>0.
   \tag{BC-fail}
   \]

因此，即使补入 (OT)，这些前提仍不能推出所有公共外域分支上的场相等。(OT) 在本文中只是一条已逐项验证的标量等式。本文不声称存在满足所有入射方向的物理散射算子，不声称酉性、局部无吸收边界条件或真正声软可实现性。

## 2. 把半球轴明确选为固定入射方向

设

\[
a=\frac1k.
\]

选定任意 $T\in SO(3)$ 使 $Te_3=d$。这仅用于选择障碍物几何的轴；没有改变既定 $k,d$ 或入射波系数。定义

\[
\Sigma_N=\{y:|y|=a,\ y\cdot d\ge0\},
\qquad
\Sigma_S=\{y:|y|=a,\ y\cdot d\le0\}.
\]

两者是含赤道的光滑紧致曲面圆盘。取源曲面法向

\[
\nu_1(y)=y/a\quad(y\in\Sigma_N),
\qquad
\nu_2(y)=-y/a\quad(y\in\Sigma_S).
\]

设

\[
\Phi_k(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|},
\]

\[
v_i(x)=\int_{\Sigma_i}
\left[p(y)\partial_{\nu_i(y)}\Phi_k(x,y)
-\Phi_k(x,y)\partial_{\nu_i(y)}p(y)\right]\,dS_y,
\qquad
\Sigma_1=\Sigma_N,\quad\Sigma_2=\Sigma_S.
\tag{2.1}
\]

导数对 $y$ 求取。第二张曲面的法向向内，因此其整个被积式等于向外取向表达式的负值。赤道面积为零，故

\[
v_1-v_2=
\int_{S_a}[p\,\partial_n\Phi_k-\Phi_k\,\partial_n p]\,dS,
\qquad n(y)=y/a.
\]

由于 $(\Delta_y+k^2)\Phi_k(x,y)=-\delta_x(y)$，Green 第二恒等式给出

\[
\boxed{
v_1(x)-v_2(x)=
\begin{cases}
-p(x),&|x|<a,\\
0,&|x|>a.
\end{cases}}
\tag{2.2}
\]

这可在含 $x$ 的球中挖去小球再取极限证明；对球外 $x$，两个被积函数都在球内解齐次方程，结果为零。取向和负号不留隐含约定。

## 3. 显式障碍物与各自外域连通

在参数空间取

\[
R=\frac{17}{16},\qquad h=\frac a{16},\qquad
\Omega=\left\{(u,t)\in\mathbb R^2\times\mathbb R:
\frac{|u|^2}{R^2}+\frac{t^2}{h^2}<1\right\}.
\]

定义

\[
n(u)=\frac{(2u_1,2u_2,1-|u|^2)}{1+|u|^2},
\qquad
\Psi(u,t)=T\big((a+t)n(u)\big),
\]

\[
E_1=\Psi(\Omega),\qquad E_2=-E_1,
\qquad Q=B_{a/10}(10ad),\qquad D_i=E_i\cup Q.
\tag{3.1}
\]

$u\mapsto n(u)$ 是到去掉南极的球面的立体投影微分同胚；$(u,t)\mapsto(a+t)n(u)$ 在 $t>-a$ 时是到其开像的微分同胚。因此 $\Psi$ 在 $\overline\Omega$ 的邻域内是微分同胚，$\overline E_i$ 是光滑嵌入的闭三维球，$E_i$ 是其内部。边界光滑、局部单侧，不需要断言 $E_i$ 凸。

因为 $|u|\le1,t=0$ 严格满足 $\Omega$ 的不等式，

\[
\Sigma_N\Subset E_1,\qquad\Sigma_S\Subset E_2.
\tag{3.2}
\]

所有 $x\in\overline E_i$ 满足

\[
\frac{15a}{16}\le|x|\le\frac{17a}{16}.
\tag{3.3}
\]

此外 $\overline E_1$ 位于北半球的 $a/4$ 开管状邻域中：若 $|u|\le1$，到 $aTn(u)$ 的距离至多 $a/16$；若 $1<s=|u|\le17/16$，令 $e=u/s$，则赤道点 $aTn(e)$ 与 $aTn(u)$ 的距离为

\[
a\,\frac{\sqrt2(s-1)}{\sqrt{1+s^2}}\le\frac a{16}.
\]

再加径向位移 $|t|\le a/16$，得到总距离至多 $a/8<a/4$。南半球同理。

对每个射线方向，$\overline E_1$ 所占的径向集合或者为空，或者为以 $a$ 为中心的闭区间

\[
\left[a-h\sqrt{1-|u|^2/R^2},
\ a+h\sqrt{1-|u|^2/R^2}\right],
\quad |u|\le R.
\]

所以其外部半径不大于 $a$ 的点能径向收缩至原点；半径不小于 $a$ 的点能径向外移至 $|x|>17a/16$ 的连通外部区域。负 $d$ 射线避开 $\overline E_1$，连接这两部分。因此 $\mathbb R^3\setminus\overline E_1$ 路径连通。对 $E_2$ 使用正 $d$ 射线。

远球闭包满足 $|x|\ge99a/10$，与两者闭包正距离分离。因此 $\partial D_i=\partial E_i\sqcup\partial Q$ 光滑且局部单侧。移除远球不会破坏各自外域连通：在大球 $\overline B_{a/5}(10ad)$ 内可将路径改为该大球面上的连接弧，该大球与两者 $\overline E_i$ 不交；若端点在大球内、远球外，先径向外移到大球面。故 $G_i$ 路径连通。北极 $ad$ 属于 $E_1$ 却不属于 $\overline E_2\cup\overline Q$，所以 $D_1\ne D_2$。

同时

\[
S_a\subset D_1\cup D_2,\qquad
B_{15a/16}(0)\subset G_1\cap G_2.
\]

包含原点的公共外域分支 $C_0$ 无法跨越被覆盖的整个 $S_a$，因此

\[
B_{15a/16}(0)\subset C_0\subset B_a(0).
\tag{3.4}
\]

这证明隐藏有界分支的存在。

## 4. 全局外域场与基准完整远场

由于每张源曲面紧致包含于相应 $D_i$，式 (2.1) 在整个 $G_i$ 和其边界附近光滑；对任何外域紧集均可在积分号下微分，得到 $(\Delta+k^2)v_i=0$。紧致源的核展开一致给出

\[
v_i(r\theta)=\frac{e^{ikr}}r F_{0,i}(\theta)+O(r^{-2}),
\qquad \partial_rv_i-ikv_i=O(r^{-2}),
\]

\[
F_{0,i}(\theta)=
-\frac{ik}{4\pi}\int_{\Sigma_i}
(\theta+d)\cdot\nu_i(y)\,
e^{ik(d-\theta)\cdot y}\,dS_y.
\tag{4.1}
\]

故两场满足外向 Sommerfeld 条件。由 (2.2) 在球外的精确相等，$F_{0,1}=F_{0,2}=:F_0$。现在将 $F_0$ 明确计算出来。

设

\[
\mu=\theta\cdot d,\qquad z=\sqrt{1-\mu^2}\in[0,1],
\qquad
\Pi=\{y:y\cdot d=0,\ |y|\le a\}.
\]

北半球与平盘 $\Pi$ 是北半球体的完整边界，平盘的向外法向为 $-d$。应用 Green 恒等式于该半球体，远处的北半球势等于平盘势的负值。等价地，向量场

\[
(\theta+d)e^{ik(d-\theta)\cdot y}
\]

散度恒零，因为 $(\theta+d)\cdot(d-\theta)=0$。散度定理因而给出

\[
\int_{\Sigma_N}(\theta+d)\cdot(y/a)
e^{ik(d-\theta)\cdot y}\,dS_y
=(1+\mu)\int_\Pi e^{-ik\theta\cdot y}\,dS_y.
\tag{4.2}
\]

这个正号来自平盘法向为 $-d$；与 (4.1) 的前置负号一起确定最后远场的符号。

定义连续偶整函数

\[
q(z)=\frac{J_1(z)}z
=\sum_{m=0}^{\infty}
\frac{(-1)^m z^{2m}}{2^{2m+1}m!(m+1)!},
\qquad q(0)=\frac12.
\tag{4.3}
\]

平盘的二维 Fourier 积分为

\[
\int_\Pi e^{-ik\theta\cdot y}\,dS_y
=2\pi a^2q(ka\sqrt{1-\mu^2})
=2\pi a^2q(z).
\tag{4.4}
\]

式 (4.4) 可直接由幂级数逐项积分验证：奇数角矩为零，
$\int_0^{2\pi}\cos^{2m}\varphi\,d\varphi
=2\pi(2m)!/[2^{2m}(m!)^2]$，
再用径向矩 $\int_0^a r^{2m+1}dr=a^{2m+2}/(2m+2)$，恰得到 (4.3) 的系数。全部级数在该紧致积分域绝对一致收敛。

结合 (4.1)–(4.4) 与 $ka=1$，

\[
\boxed{
F_0(\theta)=F_0(\mu)
=-\frac{i}{2k}(1+\mu)q(\sqrt{1-\mu^2}).
}
\tag{4.5}
\]

特别地，

\[
F_0(d)=-\frac{i}{2k}.
\tag{4.6}
\]

## 5. 精确缩放与标量光学恒等式

令

\[
I=\int_{-1}^1(1+\mu)^2
q(\sqrt{1-\mu^2})^2\,d\mu.
\tag{5.1}
\]

它是明确给定的实常数，第 6 节将直接证明 $I>0$。由于 $q$ 在此区间实值，完整球面测度为 $dS=2\pi\,d\mu$，所以

\[
\|F_0\|_{L^2(\mathbb S^2)}^2=\frac{\pi I}{2k^2}.
\tag{5.2}
\]

取同一个实数

\[
\boxed{\lambda=-\frac4I,\qquad
w_i=\lambda v_i,\qquad U_i=p+\lambda v_i.}
\tag{5.3}
\]

只缩放散射场，入射波的系数仍严格为一。$\lambda$ 非零，所以两场在隐藏分支上的差为

\[
U_1-U_2=-\lambda p=\frac4I\,p\ne0.
\tag{5.4}
\]

外域 PDE、外向性和完整复远场相等均被同一标量缩放保持。共同新远场为 $F=\lambda F_0$，且

\[
\operatorname{Im}F(d)=-\frac{\lambda}{2k}
=\frac2{kI},
\]

\[
\|F\|_2^2=\lambda^2\frac{\pi I}{2k^2}
=\frac{8\pi}{k^2I}.
\]

因此

\[
\boxed{
\operatorname{Im}F(d)=\frac2{kI}
=\frac{k}{4\pi}\|F\|_2^2.
}
\tag{5.5}
\]

这是精确积分常数定义，不是数值拟合或数值求根。

**规范核对。** 本文使用 $e^{ikr}F/r$ 的远场规范及 $e^{ikd\cdot x}$ 入射。P. A. Martin, “On the far-field computation of acoustic radiation forces,” JASA 142 (2017), 2094–2100，附录 (A3)、(A6) 使用 $e^{ikr}f/(ikr)$，故 $f=ikF$。其零吸收平面波公式换成本文规范后，正是 $\operatorname{Im}F(d)=k\|F\|_2^2/(4\pi)$。本文的轴对称性满足其该处的几何范围；引用只核对这一个标量等式的规范，本文的满足性已经由 (5.5) 直接计算。[作者原文，附录第 2099 页](https://inside.mines.edu/~pamartin/ref-paps/R139_JASAw.pdf)

## 6. 严格 Bessel 下界与边界失败

式 (4.3) 的相邻项绝对值之比为

\[
\frac{z^2}{4(m+1)(m+2)}\le\frac18
\qquad(0\le z\le1).
\]

交错级数余项估计给出

\[
q(z)\ge\frac12-\frac{z^2}{16}\ge\frac7{16}>0.
\tag{6.1}
\]

因此

\[
I\ge\frac{49}{256}\int_{-1}^1(1+\mu)^2\,d\mu
=\frac{49}{96},
\qquad |\lambda|\le\frac{384}{49}.
\tag{6.2}
\]

现在逐项检查远球上的核估计。对 $r=|x-y|$，有

\[
|\Phi_k|=\frac1{4\pi r},\qquad
|\partial_{\nu_y}\Phi_k|
\le\frac1{4\pi}\left(\frac kr+\frac1{r^2}\right),
\qquad
|p|=1,\qquad|\partial_{\nu_y}p|\le k.
\]

每张半球面积为 $2\pi a^2$。若 $\rho=\operatorname{dist}(x,\Sigma_i)$，则

\[
|v_i(x)|
\le\frac{2\pi a^2}{4\pi}
\left(\frac{2k}{\rho}+\frac1{\rho^2}\right)
=\frac a\rho+\frac{a^2}{2\rho^2}.
\tag{6.3}
\]

对 $x\in\overline Q$，$\rho\ge10a-a/10-a=89a/10$，故

\[
|v_i(x)|\le\frac{10}{89}+\frac{50}{7921}
=\frac{940}{7921}.
\tag{6.4}
\]

于是分派时提出的常数全部严格成立：

\[
|\lambda v_i(x)|
\le\frac{384}{49}\frac{940}{7921}
=\frac{360960}{388129}<1,
\]

\[
|U_i(x)|\ge\frac{27169}{388129}>0.
\tag{6.5}
\]

保留 (6.1) 中的 $z^2=1-\mu^2$ 项，还能立即得到较简洁的更强界：

\[
q(\sqrt{1-\mu^2})\ge\frac{7+\mu^2}{16}.
\]

由于两边非负，

\[
\begin{aligned}
I
&\ge\frac1{256}\int_{-1}^1
(1+\mu)^2(7+\mu^2)^2\,d\mu\\
&=\frac1{256}\left(98+42+6+\frac27\right)
=\frac47.
\end{aligned}
\tag{6.6}
\]

因此 $|\lambda|\le7$，并在全部 $\overline Q$ 上有

\[
|\lambda v_i|\le\frac{6580}{7921},
\qquad
\boxed{|U_i|\ge\frac{1341}{7921}>0.}
\tag{6.7}
\]

特别地，(6.7) 在每个障碍物的完整边界分量 $\partial Q$ 上成立，严格违反声软 Dirichlet 条件。这里没有进行数值积分、有限采样或浮点近似。

## 7. 推理边界和复核接口

本构造精确同时满足：固定系数一平面波；有界、局部单侧光滑障碍物；连通的各自外域；全局外域 Helmholtz 方程；外向性；相同完整复远场；以及一个固定入射方向的标量恒等式 (OT)。但它在整个隐藏公共外域分支上给出 $U_1-U_2=4p/I$。

因此可以将下列辅助箭头精确否定：

\[
\begin{gathered}
\text{等完整复远场 + 全局外域 PDE + 外向性}\\
+\ \text{各自外域连通 + 固定入射的标量光学恒等式}\\
\Longrightarrow\text{每一个公共外域分支上的场相等}.
\end{gathered}
\]

本文不把 (OT) 当作真实无吸收障碍物的充分判据。它也未建立跨入射方向的关系、全散射算子酉性或零延拓的真实声软结构。恰相反，(6.7) 给出完整边界条件失败的明确证据。因此它仍不是原始声软唯一性命题的反例，也不反驳只能在无界公共外域分支上应用的标准 Rellich 结论。

所有承重计算均已独立写出：几何及隐藏分支见第 3 节；Green 负号见 (2.2)；平盘法向和完整远场见 (4.2)–(4.6)；精确缩放见 (5.1)–(5.5)；边界条件失败见 (6.1)–(6.7)。没有待补的几何存在性断言，也没有需要数值选取的自由参数。

**局部结果：精确辅助反模型及标量恒等式已给出。终态：CHECKPOINT（原始声软固定单入射任务未解决；无原生或 Lean 核验声明）。**


Use AGENTS.md to verify the above proof for the statement.