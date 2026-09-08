Run_id: 20260908T133801Z_518aa30edffb. Statement: # M7_green_realization_v1: complete scalar/one-sign source-family exclusion

Fix the original k>0 and d in S², and keep p(x)=exp(ik d·x) with coefficient one. Put a=1/k, Sigma_N={|y|=a, y·d>=0}, nu=y/a and Phi_k(x,y)=exp(ik|x-y|)/(4pi|x-y|). Define v_N(x)=integral over Sigma_N of [p(y) partial_nu_y Phi_k(x,y)-Phi_k(x,y) partial_nu p(y)], and U_lambda=p+lambda v_N.

A source-enclosing zero-boundary realization means a bounded open set D containing the entire closed hemisphere Sigma_N in its interior, such that U_lambda on R³ minus closure(D) extends continuously to every point of boundary(D) with value zero. No boundary symmetry, smoothness, connectedness or nesting is needed for the exclusion below; physical smooth connected-exterior obstacles are included.

(A) No such realization exists for any real lambda.
(B) Define q(t)=J_1(t)/t by the entire even series sum_(m>=0) (-1)^m t^(2m)/(2^(2m+1) m! (m+1)!), including q(0)=1/2. Set I=integral_(-1)^1 (1+mu)^2 q(sqrt(1-mu²))² dmu. No such realization exists for any complex lambda satisfying -4 Re(lambda)=I |lambda|². This scalar equality is exactly Im F(d)=k||F||²/(4pi) for F=lambda F_0, F_0(theta)=-i(1+theta·d)q(sqrt(1-(theta·d)²))/(2k). In particular I>=4/7 and the previously constructed optical scaling lambda=-4/I is excluded, whatever enclosing boundary is chosen.
(C) More generally take a finite family of north-facing hemispheres with centers b_j d, radii a_j>0 and outward sphere normals, using the unchanged incident p in each Green potential v_j. Suppose k a_j (sqrt(2)-1)<=pi for all j and all nonzero real coefficients lambda_j have the same sign. Then p+sum_j lambda_j v_j cannot have zero trace on the whole boundary of any bounded open D containing every closed source hemisphere in its interior. The all-zero coefficient case is also impossible.

These are exact exclusions for explicitly specified source families, not a uniqueness theorem for arbitrary physical obstacles and not an equal-data physical counterexample. Only the complete core theorem and appended far-field derivation are submitted. Mixed coefficients, edge asymptotics, and any still-open general realization attempt are outside this statement. Execution constraints: installed runtime only, GPT-6 Astra / ultra, no installs/upgrades, paid API fallback, B actions or publication. Report any genuine errors or gaps without editing the submitted files.
. Proof:
# Complete core proof: half-sphere source realization exclusion

## 1. 固定对象、实现含义与结论

保持任意固定 $k>0$、$d\in\mathbb S^2$，设

\[
a=1/k,\qquad p(x)=e^{ikd\cdot x},\qquad
\Sigma_N=\{y:|y|=a,\ y\cdot d\ge0\},
\qquad \nu(y)=y/a.
\]

定义

\[
\Phi_k(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|},
\]

\[
v_N(x)=\int_{\Sigma_N}
\left[p(y)\partial_{\nu_y}\Phi_k(x,y)
-\Phi_k(x,y)\partial_{\nu_y}p(y)\right]\,dS_y,
\qquad U_\lambda=p+\lambda v_N.
\tag{1.1}
\]

所有法向导数对 $y$ 求取；$\nu$ 是源半球的向外球面法向。本文所指“包围源的声软实现”，至少要求存在有界开集 $D$，满足 $\Sigma_N\subset D$，使 (1.1) 在 $G_D=\mathbb R^3\setminus\overline D$ 给出其总场，并连续延伸到 $\partial D$ 且在该边界为零。原始光滑单侧、连通外域的障碍物当然属于此范围。

**定理 A。** 当 $\lambda\in\mathbb R$ 时，不存在上述实现。

**定理 B。** 令

\[
q(t)=J_1(t)/t,\qquad q(0)=1/2,
\]

\[
I=\int_{-1}^1(1+\mu)^2q(\sqrt{1-\mu^2})^2\,d\mu.
\tag{1.2}
\]

如果 $\lambda\in\mathbb C$ 满足

\[
-4\operatorname{Re}\lambda=I|\lambda|^2,
\tag{1.3}
\]

则也不存在上述实现。式 (1.3) 正是这一固定源族缩放后的标量光学恒等式条件，因而包含既有缩放 $\lambda=-4/I$。

这些结论不需要远球 $Q$，也不依赖选择何种包围曲面。它们只针对显式源族，不是关于原始一般声软问题的唯一性定理。

## 2. 平盘公式及整条轴线上的精确总场

将 $x=zd$，$z\in\mathbb R$。这仅是坐标记号，不改变既定入射方向。取平盘

\[
\Pi=\{y:y\cdot d=0,\ |y|\le a\},
\qquad
S(z)=\int_\Pi\Phi_k(zd,y)\,dA_y.
\]

当 $z\ne0$，直接作盘上径向积分，令 $R_z=\sqrt{z^2+a^2}$，得到

\[
S(z)=\frac{e^{ikR_z}-e^{ik|z|}}{2ik}.
\tag{2.1}
\]

北半球体的平盘向外法向为 $-d$。平盘上的入射值为一，法向导数为 $-ik$，且 $\partial_{y\cdot d}\Phi=-\partial_z\Phi$。因此它的 Green 势是

\[
v_\Pi=(\partial_z+ik)S.
\]

闭合北半球体的 Green 恒等式给出

\[
v_N+v_\Pi=
\begin{cases}
-p,&\text{在北半球体内部},\\
0,&\text{在北半球体外部}.
\end{cases}
\tag{2.2}
\]

对 $z>0$，由 (2.1) 得

\[
v_\Pi(z)=\frac{1+z/R_z}{2}e^{ikR_z}-e^{ikz}.
\]

对 $z<0$，则为

\[
v_\Pi(z)=\frac{1+z/R_z}{2}e^{ikR_z}.
\]

定义

\[
\delta(z)=k(R_z-z)>0,\qquad
c(z)=\frac{1+z/R_z}{2}.
\]

结合 (2.2)，沿整条轴线（源北极 $z=a$ 除外）有

\[
r(z):=\frac{v_N(zd)}{p(zd)}
=
\begin{cases}
-c(z)e^{i\delta(z)},&z<a,\\
1-c(z)e^{i\delta(z)},&z>a.
\end{cases}
\tag{2.3}
\]

第一行包括负轴、$z=0$ 及 $0<z<a$：两侧公式在零点连续相接，源半球与原点有正距离。

由于 $ka=1$，可以消去 $z$：

\[
c(z)=\frac1{1+\delta(z)^2},\qquad
kz=\frac{1-\delta(z)^2}{2\delta(z)}.
\tag{2.4}
\]

$\delta(z)$ 严格递减，且 $z=a$ 对应

\[
\delta_0=\sqrt2-1.
\]

因此轴线上归一化总场完全由下列两条复平面曲线控制：

\[
r_+(s)=1-\frac{e^{is}}{1+s^2},
\quad 0<s<\delta_0
\qquad(z>a),
\tag{2.5}
\]

\[
r_-(t)=-\frac{e^{it}}{1+t^2},
\quad t>\delta_0
\qquad(z<a).
\tag{2.6}
\]

边界零点须满足 $1+\lambda r=0$。

## 3. 任意实缩放的射线障碍：定理 A

在 $z>a$ 上，

\[
\frac{U_\lambda(zd)}{p(zd)}
=1+\lambda-\lambda c(z)e^{i\delta(z)},
\]

\[
\operatorname{Im}\frac{U_\lambda(zd)}{p(zd)}
=-\lambda c(z)\sin\delta(z).
\tag{3.1}
\]

此时 $c(z)>0$，且

\[
0<\delta(z)<\sqrt2-1<\pi.
\]

故实数 $\lambda\ne0$ 时 (3.1) 始终非零；$\lambda=0$ 时 $U_\lambda=p$ 也处处非零。因此整条北极外射线 $\{zd:z>a\}$ 没有总场零点。

若有界开集 $D$ 包含 $\Sigma_N$，则 $ad\in D$。其闭包与该轴线的最后交点 $bd$ 满足 $b>a$，属于 $\partial D$，而更远的整条射线都在无界外部。边界的连续零迹要求 $U_\lambda(bd)=0$，与上式矛盾。定理 A 得证。

这个论证甚至不需要边界光滑或整个外域连通；只需要在该最终交点具有所要求的连续零迹。

## 4. 任意满足标量光学恒等式的复缩放：定理 B

本源族的完整远场（规范为 $e^{ikr}F/r$）是

\[
F_0(\theta)=-\frac{i}{2k}(1+\mu)
q(\sqrt{1-\mu^2}),\qquad\mu=\theta\cdot d.
\tag{4.1}
\]

该公式可由北半球与平盘合成的闭边界及平盘二维 Fourier 积分得到。于是

\[
F_0(d)=-\frac{i}{2k},\qquad
\|F_0\|_2^2=\frac{\pi I}{2k^2}.
\]

对 $F=\lambda F_0$，

\[
\operatorname{Im}F(d)=-\frac{\operatorname{Re}\lambda}{2k},
\qquad
\frac{k}{4\pi}\|F\|_2^2=\frac{I|\lambda|^2}{8k},
\]

所以标量光学等式等价于 (1.3)。

下面重证所需的严格积分下界，不借助数值结果。偶整函数的交错级数

\[
q(t)=\sum_{m=0}^\infty
\frac{(-1)^m t^{2m}}{2^{2m+1}m!(m+1)!}
\]

在 $0\le t\le1$ 上项幅严格递减，因此

\[
q(\sqrt{1-\mu^2})
\ge\frac12-\frac{1-\mu^2}{16}
=\frac{7+\mu^2}{16}>0.
\]

故

\[
I\ge\frac1{256}\int_{-1}^1(1+\mu)^2(7+\mu^2)^2\,d\mu
=\frac1{256}\left(98+42+6+\frac27\right)
=\frac47.
\tag{4.2}
\]

假设 $\lambda\ne0$ 且 (1.3) 成立。所有轴线零点都必须对应同一个复数

\[
r_*=-1/\lambda,\qquad
\operatorname{Re}r_*=
-\frac{\operatorname{Re}\lambda}{|\lambda|^2}
=\frac I4\ge\frac17.
\tag{4.3}
\]

**上侧轴线零点的模长下界。** 若 $r_+(s)=r_*$，$0<s<\delta_0<1/2$，则

\[
\frac17
\le \operatorname{Re}r_+(s)
=\frac{s^2+1-\cos s}{1+s^2}
\le\frac{3s^2}{2(1+s^2)}.
\]

因此 $s^2\ge2/19$。令 $h(s)=\sin s/(1+s^2)$，在 $0<s<1/2$ 上

\[
h'(s)=
\frac{(1+s^2)\cos s-2s\sin s}{(1+s^2)^2}>0,
\]

因为分子用 $\cos s\ge1-s^2/2$、$\sin s\le s$ 可下界为
$1-\tfrac32s^2-\tfrac12s^4>0$。所以

\[
|\operatorname{Im}r_*|
=h(s)\ge h\!\left(\sqrt{2/19}\right)
\ge\frac89\sqrt{2/19}>\frac27.
\tag{4.4}
\]

最后一步平方后为 $128/1539>4/49$，即 $6272>6156$。由 (4.3)–(4.4)，

\[
|r_*|>\frac{\sqrt5}{7}>\frac4{13},
\tag{4.5}
\]

其中第二个比较平方后是 $845>784$。

**下侧轴线零点的模长上界。** 若同时 $r_-(t)=r_*$、$t>\delta_0$，由 $\operatorname{Re}r_*>0$ 得 $\cos t<0$，故必有 $t>\pi/2>3/2$。于是

\[
|r_*|=\frac1{1+t^2}<\frac4{13},
\tag{4.6}
\]

与 (4.5) 矛盾。因此满足 (1.3) 的总场不能同时在源北极两侧的轴线上为零。

若 $D$ 为包住 $\Sigma_N$ 的有界开集，其闭包与整条轴线的最小、最大参数交点 $\ell d,bd$ 满足

\[
\ell<a<b.
\]

它们都在 $\partial D$，且分别邻接通向负无穷和正无穷的外部射线。声软连续零迹要求这两个点都是总场零点，已经被排除。$\lambda=0$ 的情形仍由 $p\ne0$ 排除。定理 B 得证。

## 5. 半径变化及有限个同轴源的同号实叠加

对一个北向半球，允许其中心为 $b_jd$、半径为 $a_j>0$，仍使用相同的 $p(y)=e^{ikd\cdot y}$ 和向外法向。记对应 Green 势为 $v_j$。平移相位在除以 $p(zd)$ 后消去。对

\[
z>\max_j(b_j+a_j)=:Z,
\]

有

\[
\frac{v_j(zd)}{p(zd)}
=1-c_j(z)e^{i\delta_j(z)},
\]

\[
c_j(z)=\frac{1+(z-b_j)/\sqrt{(z-b_j)^2+a_j^2}}2>0,
\]

\[
0<\delta_j(z)=
k\left(\sqrt{(z-b_j)^2+a_j^2}-(z-b_j)\right)
<ka_j(\sqrt2-1).
\tag{5.1}
\]

因此若所有半径满足

\[
ka_j(\sqrt2-1)\le\pi,
\tag{5.2}
\]

且实系数 $\lambda_j$ 非零者同号，则

\[
\operatorname{Im}
\frac{p+\sum_j\lambda_jv_j}{p}(zd)
=-\sum_j\lambda_jc_j(z)\sin\delta_j(z)\ne0
\quad(z>Z).
\tag{5.3}
\]

任何包含这些闭半球源的有界开集在最远北极外射线上都有最终边界点，故同样不能实现声软零边界。单个实缩放定理 A 因此可推广到 (5.2) 的半径范围；有限个同轴平移或改变半径、但系数仍同号，并不能修复实现缺口。

如果半径超过 (5.2)，$\delta_j$ 可以经过 $\pi$，上述同号虚部论证不再适用。本文不把这个失效范围说成已经存在闭合二维零曲面。


## Appendix: explicit derivation of the far field used above

The following independently written derivation supplies all disk Fourier and orientation steps. In this appendix v_1=v_N, Sigma_1=Sigma_N, and a=1/k. The southern potential v_2 uses inward orientation; its brief comparison is auxiliary and no obstacle geometry from the prior paper is needed. The claim about smoothness on an exterior only uses compact inclusion of the source in that obstacle.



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


## Exact coverage boundary

This proof contains the complete Theorems A and B and the same-sign finite coaxial extension. The original source report Sections 6–8 (mixed-sign example, curvature test and edge asymptotics) are deliberately outside this submitted theorem and are not verified by its outcome. The full unrestricted original uniqueness/counterexample goal remains UNRESOLVED.


Use AGENTS.md to verify the above proof for the statement.