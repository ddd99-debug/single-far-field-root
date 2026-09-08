# Green 曲面积分辅助反模型：隐藏公共外域分支不受远场确定

日期：2026-09-08。限定任务：检查“相同完整复远场、全局外域 Helmholtz 方程、外向性、各自外域连通”是否足以推出**每一个**公共外域连通分支上的总场相等。

RH_MODE = AUDIT_RH；核验层级：AUDIT_FINDING_ONLY。本文件给出独立构造和手工证明；几何与常数另由同一父任务的独立子代理重算。没有运行 Rethlas、Horizon、Device B 或其他原生验证器，没有安装、升级或发布。只使用分派的问题与本通道新产生的计算；未读取原生 lead 的 M4 证明。本文件不是 M4 的验证意见，也不测试 M3 的物理零延拓命题。

**结论：被测辅助推论为假。** 下面保持原始固定 $k,d$、系数一平面波、完整复远场、全局外域 PDE、外向性和全部障碍物几何条件。唯一没有满足的声软物理条件被显式定位：在每个障碍物同一个远处球形边界分量上，总场处处非零，并有严格正的统一下界。

## 1. 精确陈述

任给固定 $k>0$ 和 $d\in\mathbb S^2$，设

\[
a=\frac1k,\qquad p(x)=e^{ikd\cdot x}.
\]

存在两个不同的有界开集 $D_1,D_2\subset\mathbb R^3$，各有局部单侧 $C^\infty$ 边界及连通外域

\[
G_i=\mathbb R^3\setminus\overline D_i,
\]

以及 $v_i\in C^\infty(G_i)$，令 $U_i=p+v_i$，满足：

1. $(\Delta+k^2)v_i=(\Delta+k^2)U_i=0$ 在整个 $G_i$ 成立。
2. 每个 $v_i$ 满足外向 Sommerfeld 辐射条件，并具有标准完整复远场。
3. $v_1^\infty(\widehat x)=v_2^\infty(\widehat x)$ 对所有 $\widehat x\in\mathbb S^2$ 成立；实际上在充分远处有 $v_1=v_2$。
4. $G_1\cap G_2$ 存在包含原点的有界连通分支 $C_0$，且
   \[
   U_1-U_2=-p\ne0\qquad\text{在整个 }C_0.
   \]
5. 存在共同边界分量 $\partial Q\subset\partial D_1\cap\partial D_2$，使
   \[
   |U_i(x)|\ge\frac{6981}{7921}>0
   \qquad(x\in\partial Q,\ i=1,2).
   \]

因此，前三项与各自外域连通不蕴含所有公共外域分支上的相等。但第 5 项严格排除这两个场作为 $D_i$ 的声软物理总场，故该构造不反驳原始声软单入射唯一性问题。

## 2. 两张源曲面及精确取向

以固定第三坐标轴定义南北，不要求其与既定 $d$ 对齐，也不改变入射波：

\[
S_a=\{|y|=a\},\qquad
\Sigma_N=\{y\in S_a:y_3\ge0\},\qquad
\Sigma_S=\{y\in S_a:y_3\le0\}.
\]

这里“闭半球”表示包含赤道边界的紧致曲面圆盘，不表示无边界闭曲面。赤道为面积零集合。设

\[
\Phi_k(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|}.
\]

对第一张曲面取球面向外法向 $\nu_1(y)=y/a$；对第二张曲面取球面向内法向 $\nu_2(y)=-y/a$。定义

\[
v_1(x)=\int_{\Sigma_N}
\left[p(y)\partial_{\nu_1(y)}\Phi_k(x,y)
-\Phi_k(x,y)\partial_{\nu_1(y)}p(y)\right]\,dS_y,
\tag{2.1}
\]

\[
v_2(x)=\int_{\Sigma_S}
\left[p(y)\partial_{\nu_2(y)}\Phi_k(x,y)
-\Phi_k(x,y)\partial_{\nu_2(y)}p(y)\right]\,dS_y.
\tag{2.2}
\]

这些源曲面法向不是稍后障碍物边界的法向。两个导数均是对积分变量 $y$ 求导。因为第二式的整个被积式对法向线性，

\[
v_1(x)-v_2(x)=
\int_{S_a}\left[
p(y)\partial_{n(y)}\Phi_k(x,y)
-\Phi_k(x,y)\partial_{n(y)}p(y)
\right]\,dS_y,
\qquad n(y)=y/a.
\tag{2.3}
\]

标准基本解的符号是

\[
(\Delta_y+k^2)\Phi_k(x,y)=-\delta_x(y).
\]

Green 第二恒等式因此给出

\[
\boxed{
v_1(x)-v_2(x)=
\begin{cases}
-p(x),&|x|<a,\\
0,&|x|>a.
\end{cases}}
\tag{2.4}
\]

具体说，对 $|x|<a$，第二恒等式左侧
$\int_{B_a}[p\,\Delta_y\Phi_k-\Phi_k\Delta p]\,dy$
等于 $-p(x)$；也可先挖去以 $x$ 为中心的小球再令其半径趋零。对 $|x|>a$，两个函数都在球内解齐次 Helmholtz 方程，左侧为零。这样固定了整个构造的负号；若把 $v_2$ 的向内取向误写为向外，式 (2.4) 将失效。

## 3. 显式光滑半球邻域

无需诉诸未具体化的正则邻域定理，也不声称所得障碍物是凸的。取

\[
R=\frac{17}{16},\qquad h=\frac a{16},
\qquad
\Omega=\left\{(u,t)\in\mathbb R^2\times\mathbb R:
\frac{|u|^2}{R^2}+\frac{t^2}{h^2}<1\right\}.
\]

令

\[
n(u)=\frac{(2u_1,2u_2,1-|u|^2)}{1+|u|^2},
\qquad
F(u,t)=(a+t)n(u).
\]

立体投影 $u\mapsto n(u)$ 是 $\mathbb R^2$ 到去掉南极点的单位球面的光滑微分同胚，径向坐标满足 $a+t>0$。因此 $F$ 在 $\mathbb R^2\times(-a,\infty)$ 上是到其开像的光滑微分同胚；该开像为 $\mathbb R^3$ 去掉非正第三坐标半轴。定义

\[
E_1=F(\Omega),\qquad E_2=-E_1.
\tag{3.1}
\]

因为 $F$ 在 $\overline\Omega$ 的开邻域内是微分同胚，$\overline E_i$ 是光滑嵌入的闭三维球；$E_i$ 是其内部。因此每个 $E_i$ 是有界开集、微分同胚于开三维球，边界光滑且局部单侧。

对 $|u|\le1$、$t=0$，有 $|u|^2/R^2<1$。而 $a n(u)$ 恰好参数化闭北半球，所以

\[
\Sigma_N\subset E_1,\qquad \Sigma_S\subset E_2
\tag{3.2}
\]

均是紧集包含于开集。特别地，源曲面与相应障碍物边界有正距离。所有 $x\in\overline E_i$ 均满足

\[
\frac{15a}{16}\le|x|\le\frac{17a}{16}.
\tag{3.3}
\]

再检查要求的管状距离。对于 $x=F(u,t)\in\overline E_1$，若 $|u|\le1$，其与北半球点 $a n(u)$ 的距离为 $|t|\le a/16$。若 $1<s=|u|\le R$，令 $e=u/s$，则 $a n(e)$ 位于赤道。直接计算得到

\[
|n(se)-n(e)|
=\frac{\sqrt2(s-1)}{\sqrt{1+s^2}}
\le s-1\le\frac1{16}.
\]

所以

\[
\operatorname{dist}(F(u,t),\Sigma_N)
\le|t|+a|n(u)-n(e)|
\le\frac a8<\frac a4.
\tag{3.4}
\]

南半球由中心反射同理。因此两者闭包都严格包含于指定半球的 $a/4$ 开管状邻域中。它们彼此不同：北极点属于 $E_1$，却不在 $\overline E_2$；反向的南极点亦然。

**各自外域连通的直接证明。** 对每个方向 $\omega$，$\overline E_1$ 在径向射线上的截面或者为空，或者为以 $r=a$ 为中心的闭区间

\[
\left[a-h\sqrt{1-|u|^2/R^2},
\ a+h\sqrt{1-|u|^2/R^2}\right],
\]

其中 $\omega=n(u)$、$|u|\le R$。南极射线的截面为空。对任意 $x\notin\overline E_1$，若 $|x|\le a$，沿其射线向原点收缩始终不碰到该闭区间；若 $|x|\ge a$，沿其射线向外移动可到达外部区域 $|x|>17a/16$，该区域路径连通。南极射线把原点连接到上述外部区域，且全程避开 $\overline E_1$。因此 $\mathbb R^3\setminus\overline E_1$ 路径连通。对 $E_2$ 使用北极射线，证明相同。

## 4. 加入远处球并检查公共外域

设

\[
c=10ad,\qquad Q=B_{a/10}(c),
\qquad D_i=E_i\cup Q.
\tag{4.1}
\]

由 $|d|=1$ 和 (3.3)，

\[
\min_{x\in\overline Q}|x|=\frac{99a}{10}
>\frac{17a}{16}.
\]

故 $\overline Q$ 与每个 $\overline E_i$ 正距离分离。每个 $D_i$ 有两个光滑分离的边界分量，且局部单侧；允许障碍物不连通与原始几何类一致。两个障碍物仍不相同。

加入 $\overline Q$ 后，各自外域仍路径连通。给出无需额外拓扑定理的路径修正：稍大的闭球 $\overline B_{a/5}(c)$ 与 $\overline E_i$ 不交。如果某个待连接端点位于该大球内部而在 $\overline Q$ 外，可先沿以 $c$ 为中心的径向向外移动至大球面，保持在 $\overline Q$ 外。随后取原有连通外域中的路径；把其第一次进入大球到最后一次离开大球之间的部分，替换为大球面上的一条连接弧。大球面连通且完全位于 $\mathbb R^3\setminus(\overline E_i\cup\overline Q)$。这证明 $G_i$ 路径连通。

另一方面，由 (3.2)，

\[
S_a\subset E_1\cup E_2\subset D_1\cup D_2.
\tag{4.2}
\]

同时 (3.3) 与远球位置给出

\[
B_{15a/16}(0)\subset G_1\cap G_2.
\tag{4.3}
\]

令 $C_0$ 为 $G_1\cap G_2$ 中包含原点的连通分支。由于整个 $S_a$ 都被两障碍物之并覆盖，半径连续函数不可能在同一个公共外域连通分支上从小于 $a$ 过渡到大于 $a$。因此

\[
B_{15a/16}(0)\subset C_0\subset B_a(0).
\tag{4.4}
\]

$C_0$ 非空且有界。公共外域还具有包含所有充分远处点的无界分支，所以确实存在隐藏公共外域分支，尽管每个 $G_i$ 单独都是连通的。

## 5. 全局外域 PDE、外向性与严格远场相等

源曲面 $\Sigma_N$ 紧致包含于 $D_1$，$\Sigma_S$ 紧致包含于 $D_2$。所以对每个 $i$，积分 (2.1) 或 (2.2) 在 $G_i$ 内、并且在 $\partial D_i$ 的某个邻域内，都是光滑函数。对任意紧集 $K\Subset G_i$，其与源曲面有正距离，故可以在积分号下任意次微分。核函数在该处满足

\[
(\Delta_x+k^2)\Phi_k(x,y)=0,
\]

从而 $(\Delta+k^2)v_i=0$ 在**整个**连通外域 $G_i$ 成立，而不只是在某个局部盒子或靠近无穷远的区域。因为同一个固定 $p$ 也解 Helmholtz 方程，$U_i=p+v_i$ 满足同一全局外域方程。

对于 $r=|x|\to\infty$，紧致源曲面上的核及其 $y$ 法向导数有一致渐近展开

\[
\Phi_k(r\widehat x,y)
=\frac{e^{ikr}}{4\pi r}e^{-ik\widehat x\cdot y}+O(r^{-2}),
\]

\[
\partial_{\nu_y}\Phi_k(r\widehat x,y)
=\frac{e^{ikr}}{4\pi r}
\left(-ik\widehat x\cdot\nu_y\right)
e^{-ik\widehat x\cdot y}+O(r^{-2}).
\]

这些展开及其径向导数由 $|r\widehat x-y|=r-\widehat x\cdot y+O(r^{-1})$ 直接得到，对 $\widehat x$ 和源点一致。因此

\[
v_i(r\widehat x)=\frac{e^{ikr}}r v_i^\infty(\widehat x)+O(r^{-2}),
\qquad
\partial_rv_i-ikv_i=O(r^{-2}),
\tag{5.1}
\]

给出外向 Sommerfeld 条件及完整复远场。按这里的 $e^{ikr}/r$ 规范，

\[
v_i^\infty(\widehat x)=
-\frac{ik}{4\pi}
\int_{\Sigma_i}
\big((\widehat x+d)\cdot\nu_i(y)\big)
e^{ik(d-\widehat x)\cdot y}\,dS_y,
\tag{5.2}
\]

其中 $\Sigma_1=\Sigma_N$、$\Sigma_2=\Sigma_S$，法向严格采用第 2 节的约定。

式 (2.4) 已经给出更强的精确等式 $v_1=v_2$ 于 $|x|>a$，因而尤其在两个外域共同包含的无穷远区域成立。故所有观察方向的完整复远场完全相等；改变共同远场规范不会改变这一等式。

在隐藏分支 $C_0\subset B_a$，同一个式 (2.4) 则给出

\[
U_1-U_2=v_1-v_2=-p.
\tag{5.3}
\]

因为 $|p|=1$，两场在该分支每一点均不相等，且在原点的差严格为 $-1$。

## 6. 边界条件失败的定量审计

对任意 $x\notin\Sigma_i$，设 $\rho=\operatorname{dist}(x,\Sigma_i)>0$。对 $r=|x-y|$，有

\[
|\Phi_k(x,y)|=\frac1{4\pi r},
\qquad
|\partial_{\nu_y}\Phi_k(x,y)|
\le\frac1{4\pi}\left(\frac{k}{r}+\frac1{r^2}\right).
\]

这里后一不等式来自
$\nabla_y\Phi_k=\Phi_k(ik-1/r)(y-x)/r$
及 $|\nu_y|=1$，不依赖法向取向。此外，

\[
|p(y)|=1,\qquad
|\partial_{\nu_y}p(y)|
=k|d\cdot\nu_y|\le k.
\]

每个半球的面积恰为 $2\pi a^2$，因此

\[
\begin{aligned}
|v_i(x)|
&\le\frac{2\pi a^2}{4\pi}
\left(\frac{2k}{\rho}+\frac1{\rho^2}\right)\\
&=\frac a\rho+\frac{a^2}{2\rho^2},
\end{aligned}
\tag{6.1}
\]

其中最后一步使用固定的 $ka=1$。

现在令 $x\in\partial Q$。对所有源点 $|y|=a$，

\[
|x-y|\ge |c|-|x-c|-|y|
=10a-\frac a{10}-a
=\frac{89a}{10}.
\]

所以

\[
|v_i(x)|
\le\frac{10}{89}+\frac{50}{7921}
=\frac{940}{7921}<1.
\tag{6.2}
\]

由 $|p(x)|=1$，反三角不等式给出

\[
\boxed{
|U_i(x)|=|p(x)+v_i(x)|
\ge1-\frac{940}{7921}
=\frac{6981}{7921}>0
}
\qquad (x\in\partial Q).
\tag{6.3}
\]

由于两个球形分量与其余障碍物正距离分离，$\partial Q$ 确实是每个 $\partial D_i$ 的整个边界分量。这里的数值界既不是有限点抽样，也不是浮点残差，而是对全部边界点、任意给定 $k>0,d\in\mathbb S^2$ 的严格有理数界。于是完整声软条件

\[
U_i|_{\partial D_i}=0
\]

明确失败。至于其余边界分量 $\partial E_i$ 上的数据如何，无需额外结论；一个已证处处非零的边界分量已经足够。

## 7. 假设逐项对照与逻辑范围

| 条件 | 本构造 |
|---|---|
| 原始固定 $k>0$、$d\in\mathbb S^2$ | 保持；$a=1/k$ 是构造长度 |
| 系数严格为一的 $e^{ikd\cdot x}$ | 保持 |
| 有界开障碍物、$C^\infty$ 局部单侧边界 | 显式满足 |
| 每个障碍物的外域连通 | 由径向路径及远球绕行证明 |
| 障碍物自身可不连通 | 每个有两个分量，属于允许几何 |
| 散射场在整个外域解 Helmholtz 方程 | 满足；源曲面紧致置于障碍物内部 |
| 外向 Sommerfeld 条件 | 满足 |
| 全部观察方向的完整复远场相等 | 精确满足，且在无穷远附近场完全相等 |
| 每个公共外域分支上场相等 | **失败**；在隐藏分支差为 $-p$ |
| 完整声软 Dirichlet 边界条件 | **失败**；远球边界上有 (6.3) 的严格正下界 |
| 真实声软物理零延拓结构 | 未成立，未用于测试 |

因此首个错误推理箭头被精确定位为：

\[
\boxed{
\text{等完整复远场 + 全局外域 PDE + 外向性 + 各自外域连通}
\ \not\Longrightarrow\
\text{所有公共外域分支上的场相等}.
}
\]

标准的无界公共外域分支上的相等没有被反驳：本构造正好在那个分支上相等。错误来自把每个 $G_i$ 的单独连通性替换成了它们交集的连通性，或在不连通交集上跨分支使用唯一延拓。

如果把完整声软边界条件加入待测推论，本文件没有提供满足该前提的反例。它也没有把 $U_i$ 的任意零延拓当成真实声软 $H^1_{\mathrm{loc}}$ 零延拓；远球边界上的非零迹正是两者之间的实质区别。

## 8. 复核记录与终态

复核只需重算四项：Green 第二恒等式的负号；$F(\Omega)$ 的径向区间与管状距离；核导数估计中的两个 $k/\rho$ 项；有理数恒等式 $10/89+50/7921=940/7921$。所有对象与参数均已显式给出，无需存在性搜索、数值积分或软件依赖。独立几何审计亦得到同一个立体投影椭球构造、相同的路径连通证明和相同的远球常数。

**终态：REFUTED，仅指本文件明确写出的辅助推论。** 原始声软固定单入射唯一性或精确声软反例任务未由本构造解决；本文件没有宣称原生验证或 Lean 形式化完成。
