Run_id: 20261219T152709Z_49b7d0bcdcbb. Statement: Consider three-dimensional Helmholtz scattering by nonempty bounded path-connected open sound-soft materials with compact connected embedded one-sided smooth entire boundary and connected own exterior. Fix any $k>0$ and any real unit $d$ in advance. Use only $p=\exp(ikd\cdot x)$ of coefficient one, with outgoing Sommerfeld scattered wave, far coefficient $F$ multiplying $e^{ikr}/(4\pi r)$. Work in normalized coordinates $k=1,d=e_3$ for all geometric estimates below.

Take the triaxial reference $\Sigma$ of radius $8+\eta\omega_1\omega_2\omega_3$ for sufficiently small fixed $\eta>0$ as in the certificate and the analytic housing chart about its inward parallel as above. The following hold.

1. A residual set of housings in this chart has the property (N) of the polynomial-trace lemma, simultaneously for each finite bound on the number of shrinking caps and each fixed polynomial bound on the $L^1$ norm of the total trace, under its surviving-web hypothesis. This excludes exact strict matches against **any** legal enclosing competitor separated by a prescribed positive clearance at sufficiently small cap radii. The jet and (G), (W), (J) conclusions hold with the stated finite-parameter and compact-set quantifiers.
2. Given **before** the outlet selection any finite-dimensional subspace $F_0\subset Y=L^2_0(\Sigma;\mathbb R)$ and any sufficiently small positive tube tolerance $\kappa$, one can select a housing with these properties, three real fluid rooms with fixed finitely many positive openings, and a single compact parameter box of genuine inner materials $A(x)$, $x\in[-1,1]^{\mathbb N}$. Their true physical totals determine complete embedded outer graphs $B(x)$ by the moving real zero condition, all uniformly strictly separated and satisfying (1)–(3) of the construction (positive fibre derivative and endpoint signs, positive weighted normal derivative, zero weighted mean). The inner and outer families are compact in smooth geometry, and all materials are legal. Write $R(x)=\mathcal R(U_{A(x)})$ for the remaining real trace after subtracting the mean. At the center $\Pi_{F_0} R(0)=0$ and $\|R(0)\|_2\le (8/7)|\Sigma|^{1/2}\kappa$. The projection $\Pi_{F_0}R$ reaches a neighborhood of zero in that **same** box, with derivative of full projected rank at its center. Three additional resonant directions have the uniform scaled response described in the proof below.
3. Nevertheless there are positive constants $\gamma,\gamma'$ for this selected box such that
\[
 \min_x\|R(x)\|_2\ge\gamma,\qquad
 \min_x\|R(0)+DR(0)x\|_2\ge\gamma'.
\]
The first gap already holds throughout the compact auxiliary tuning set of the finite-data construction. The second uses the true physical shape derivative. The physical estimate (P6) holds at the calibrated geometries prior to the optional small regularizing perturbation and persists as a strict separation on bounded selected velocities afterwards. Any preassigned finite list of velocities within its bounds may be included, taking small positive coordinate intervals as needed, and one may include infinitely many directions with dense smooth linear span. The two gaps imply failure of (8) on actual global projected minimizers and failure of (11) at the center as the projections exhaust $Y$, at this fixed scale. The separate normal-box assertion (B1) holds under its stated hypotheses.

These conclusions concern a specific reverse test of a construction. They give neither a general uniqueness theorem nor a pure-plane counterexample.. Proof:
# Real phase control at positive openings and a surviving-web obstruction in 3D

This manuscript proves a single intermediate theorem. The final theorem statement includes the indicated supporting claims and bounds. The constructions and tests are for one physical incident plane, not a solution of the full CB problem. The definitions and estimates are reproduced here. Numbers R31, R95, R1030, R1040 and R1293 refer to the archived historical sources in ddd99-debug/single-far-field-root at commit 8b0a0a7456fc1024b91e46c040507d9575748af6. In particular D0524 and D1099 are the complete historical room packets. No earlier verdict is used as a mathematical premise. Standard Dirichlet exterior scattering facts used below are uniqueness, existence and local Sobolev bounds for the smooth outgoing or incoming exterior Dirichlet problem on a smooth obstacle with connected exterior, the Green representation and radiation uniqueness (Colton and Kress, Inverse Acoustic and Electromagnetic Scattering Theory, Chs. 2–3). The truncation proof and relevant separated-kernel arguments are included. All graph data spaces, row pairings and shape derivatives are real unless stated complex. The Chinese reference certificate uses the same normalized notation. Symbol names are local to sections; in particular a real DtN kernel, a residual, a physical radius and a chamber response matrix are distinguished by their definitions.

## 一、固定非球母体

按 $k=1,\ d=e_3,\ p=e^{ix_3}$ 计算。令

$$
 r_\eta(\omega)=8+\eta\omega_1\omega_2\omega_3,\qquad
 B_0=\{r\omega:0\le r<r_\eta(\omega)\},\qquad \Sigma=\partial B_0 .
$$

取一次充分小的正 $\eta<1/16$，还要求下文两条严格压力不等式。曲面是嵌入的解析径向图。内部和自身外域连通，整壁连通，内外法向由图确定。材料质心在原点，因为同时反转任何两个坐标保持该材料。任一旋转对称轴必须通过质心，而维持 $r_\eta=8$ 的旋转群要保持三个坐标大圆的并，因而至多置换三条坐标轴。故无连续轴对称。关于原点反演不保该材料，所以也非椭球。

三个球的中心选为
$$
 C_j=(4\cos(2\pi j/3),4\sin(2\pi j/3),0),\qquad j=0,1,2.
$$
半径 $\pi+1/4$ 的闭球已经两两不交，因为 $2(\pi+1/4)<4\sqrt3$。三球均留在 $|x|<7.4$。这样的余量允许后文先选内平行面再在内部设计腔室。

### 半径 8 球上的压力证书

在球上写 $H_l=j_l+i y_l$ 为第一类球汉克尔函数，$P_l$ 为取 $P_l(1)=1$ 的勒让德多项式。记 $\mu=\omega_3$。由 [DLMF 10.60.7](https://dlmf.nist.gov/10.60.E7) 的平面波展开和球面谐投影，$p$ 的第 $l$ 个勒让德分量为 $(2l+1)i^l j_l(r)$，散射波的相应径向分量为
$-(2l+1)i^l j_l(8)H_l(r)/H_l(8)$。这是由球边界条件和外向解的径向常微分方程直接决定的。按 [DLMF 10.50.1](https://dlmf.nist.gov/10.50.E1)，$j_l H_l'-j_l' H_l=i/r^2$。故 $H_l(8)\ne0$，材料外法导的系数由上述两个分量求导而得。把真实压力写成
$$
 q_{\rm sph}(\omega)=-i e^{-8i}\sum_{l\ge0} c_l P_l(\mu),\qquad
 c_l=\frac{(2l+1)i^l}{8 z_l},\qquad z_l=8e^{-8i}H_l(8).
$$
本段的 $c_l$ 是复系数，与上文球心无关。求导可先对真实光滑解的每个球谐投影进行，再由下述绝对一致收敛和球谐唯一性识别完整法导。

初值和递推见 [DLMF 10.49](https://dlmf.nist.gov/10.49) 与 [10.51.1](https://dlmf.nist.gov/10.51.E1)。
$$
 z_0=-i,\quad z_1=-1-i/8,\quad z_{l+1}=(2l+1)z_l/8-z_{l-1}.
$$
全部计算可在有理复数内完成。取 $N=32$。the embedded body-check.py 核验 $|z_N|\ge3|z_{N-1}|>0$ 和 $|c_N|<10^{-14}$。由 $(2N+1)/8-1/3>3$ 归纳得后继模长比继续至少为 3，从而 $|c_{l+1}|/|c_l|<1/2$ 对所有 $l\ge N$ 成立。$|P_l|\le1$ 由球谐加法公式及 Cauchy–Schwarz 得到。截断到第 32 度之后的逐点尾项严格小于 $10^{-14}$。

令 $x=(\mu+1)/2$。由 Rodrigues 公式和 Leibniz 公式，
$$
 P_l(2x-1)=\sum_{p=0}^l(-1)^{l-p}\binom lp^2 x^p(1-x)^{l-p}.
$$
乘以 $(x+1-x)^{N-l}$ 并收集次数，读出第 $j$ 个 $N$ 阶 Bernstein 系数为
$$
 \binom Nj^{-1}\sum_p(-1)^{l-p}\binom lp^2\binom{N-l}{j-p}.
$$
脚本对截断和的实部和虚部分别取这些系数，用二分的 de Casteljau 递推做区间限制。递推的每层用相邻系数的算术平均取下层，按二项式恒等式其左右端列分别是两个半区间变换后系数，右端列次序反转。所得 17 个叶区间覆盖 $[0,1]$，最深 7 次二分。每片上至少有一个分量的全部 Bernstein 系数同号且绝对值严格大于 $1/64$。Bernstein 基非负且和为一，故这是全壁证书。脚本还核验截断和的北极值乘南极共轭的虚部小于 $-21/200$，两者模分别小于 1 和 3。端点乘积的尾误差至多 $4\cdot10^{-14}+10^{-28}$。得到
$$
 \inf |q_{\rm sph}|>3/200,\qquad
 \Im(q_{\rm sph}(e_3)\overline{q_{\rm sph}(-e_3)})<-1/10.
$$
运行输出见 the embedded body-output.txt。

### 向一个实际非球转移

以 $\nu_0$ 表示 $\Sigma$ 的材料外法向，$U_*=U_{B_0}[p]$，$q_0=\partial_{\nu_0}U_*|_\Sigma$。选定上述小正 $\eta$ 时附加要求
$$
 \inf_\Sigma|q_0|>m_0=1/100,\qquad
 \Im(q_0(8e_3)\overline{q_0(-8e_3)})<-1/20.
$$
以下给出存在论选取。这里没有声称 $\eta=1/16$ 可用。真实解压力经径向拉回对 $\eta$ 连续，故两条严格不等式在某个整个开区间 $0<\eta<\eta_0$ 内成立。选择任一这样的固定参数即可。

为说明连续性及后续解析延拓，给出同一套拉回论证。以固定外球截断，用精确出射 Dirichlet-to-Neumann 算子 $T^+$。对总场外球数据为 $\partial_r U-T^+ U=(\partial_r-T^+)p$，内壁零 Dirichlet。标准光滑障碍物外域 Dirichlet 定理在这里给出出射唯一性，即零边界和零入射的齐次解恒零。亦可由 Green 虚部、Rellich 引理及外域连通性直接推出。截断变分算子在内迹为零的 $H^1$ 空间到其对偶之间可逆。事实上，外球半径 $R$ 上 $T^+$ 的球谐乘子为 $H_l'(R)/H_l(R)=-(l+1)/R+O(1)$，由固定参数大阶渐近和导数递推得到，见 [DLMF 10.19](https://dlmf.nist.gov/10.19)、[10.47](https://dlmf.nist.gov/10.47) 和 [10.51](https://dlmf.nist.gov/10.51)。因此该变分算子是保留负主乘子并将质量项改为正时强制算子的紧扰动。紧性来自 $H^1$ 到体及边界 $L^2$ 的紧嵌入。其核由外域唯一性消去。

对 $\eta$ 在 0 附近的小变化，在内壁附近以光滑径向截断将半径平移 $\eta\omega_1\omega_2\omega_3$，远离内壁处保持恒等。拉回后的系数在每个有限阶 $C^m$ 范数中对 $\eta$ 实解析，外球算子不变。这给出 $H^1$ 层次的连续依赖。内壁邻域的高阶连续性可具体如下获取。取两个截断半径 $R_1<R_2<R$，使变系数支持在 $r<R_1$。记 $X$ 的范数为全截断域 $H^1$ 范数加上 $r<R_2$ 的局部 $H^4$ 范数，内迹仍为零。参考算子逆把支撑在 $r<R_1$ 的 $H^2$ 体源有界送入 $X$，其外球数据为零。这使用光滑 Dirichlet 壁的局部椭圆正则估计，即在较小闭邻域控制 $H^4$ 只需较大邻域上 $H^2$ 体源与原解的 $H^1$ 界。系数差对应的二阶算子在 $X$ 到上述 $H^2$ 源空间中随参数趋零，分部积分的内壁项对零内迹测试函数消失。因而可以在 $X$ 中直接用 Neumann 级数。外球数据若变，先应用参考逆解该外球载荷，其支撑远离内壁，仍有同样的局部正则估计。由 $H^4$ 嵌入 $C^1$，得到所需压力连续性。

## 二、真实向内延拓与选取 $\delta$

这里不把实解析边界上的任意光滑 Cauchy 数据当作可延拓数据。先证 $q_0$ 本身实解析。固定选定的 $\eta$，令 $O$ 是恒等附近的小旋转，考察 $U_*(Ox)$ 和旋转后星形材料，径向函数变为 $r_\eta(O\omega)$。将该外域拉回原外域时，对 $r$ 加上
$\chi(r)[r_\eta(O\omega)-r_\eta(\omega)]$，其中固定光滑截断 $\chi$ 在所有内壁附近为 1，在 $r\ge R_1$ 为零。拉回的变系数和入射 $e^{ie_3\cdot Ox}$ 分别在所需有限阶光滑范数中对旋转参数实解析。上段在 $X$ 上的 Neumann 级数于是给出解对这些参数的实解析依赖。拉回后的法导由 $C^1$ 评价和映射的一阶导数及壁法向计算，后两者对旋转参数也实解析。固定 $\omega$，就得到
$O\mapsto q_0(r_\eta(O\omega)O\omega)$ 的实解析性。旋转到方向的投影有局部实解析截面，故 $q_0$ 在 $\Sigma$ 上实解析。

由经典 Cauchy–Kovalevskaya 定理，实解析非特征超曲面上的解析函数值和解析法导可唯一给出局部解析二阶 Helmholtz 解。此处壁为解析径向图，法向主符号为 1，数据为 $(0,q_0)$。所得解在外侧与真实解一致，因为二者差在壁上有零 Cauchy 数据，差向内侧作零延拓后是分布齐次解，椭圆内解析性使其局部为零。按壁上的法向坐标选取局部管，重叠处由外侧一致和唯一延拓粘合。由紧性，存在正的统一双侧解析领圈。

写 $F(y,t)=y+t\nu_0(y)$，$e=q_0/|q_0|$，$Q=\max|q_0|$。先取正的、严格小于管状半径且完全落在解析领圈中的半宽，在闭管上以 $M_2$ 控制 $|\partial_t^2 U_*(F(y,t))|$。之后一次选定更小的 $0<\delta<1/16$，使
$$
 \begin{split}
 \delta\|D_\Sigma\nu_0\|_\infty&\le 1/4,\quad
 \delta\|D_\Sigma e\|_\infty\le1,\\
 \sup_{|t|\le\delta}|\nabla U_*(F(y,t))-q_0(y)\nu_0(y)|&\le m_0/16,\\
 E(2Q+E)&<1/40,\qquad E=\delta M_2/2 .
 \end{split}
$$
存在性只用紧性和 $\nabla U_*|_\Sigma=q_0\nu_0$。内平行面 $F(\Sigma,-\delta)$ 围成 $K$，$F(\Sigma,-\delta/2)$ 为可用的中间传递面。两者由管内同痕给出完整解析嵌入面，保留全部连通性，三只预留球都在 $K$ 内。$U_*$ 在 $G_K$ 上单值定义。

记 $\tau_*=U_*|_{\partial K}$。则
$$
 \big\|-\tau_*(F(\cdot,-\delta))/\delta-q_0\big\|_\infty\le E.
$$
故除以 $-\delta$ 后南北两点的有向复乘积虚部仍小于 $-1/40$，保证 $\Re\tau_*,\Im\tau_*$ 实线性独立。由于 $U_*$ 在 $\Sigma$ 的完整迹为零，Green 虚部在两面之间给出
$\Im\int_{\partial K}\overline{\tau_*}\partial_{\nu_K}U_*\,dS=0$。由真实出射唯一性，
$$
 U_*=U_K[p]+P_K^+\tau_*\quad\text{于 } G_K.
$$
这里 $P_K^+$ 是出射外域 Dirichlet 解算子。没有改变入射或假设材料内部解存在于整个 $K$。

## 三、适用于全部参数的统一双侧管测试

固定 $a=\delta/4$。设一个真实内体总场 $U$ 满足 $\overline A\subset K$，并在同一闭管满足
$$
 E_0=\|U-U_*\|_{C^0(\Sigma)}\le a m_0/16,\qquad
 E_1=\sup_{|t|\le a}|\nabla(U-U_*)(F(y,t))|\le m_0/16 .
$$
以下估计对任何满足这两个界的实际构形同时成立。令 $Z(y,t)=\overline e(y)U(F(y,t))$，则 $\Re\partial_t Z\ge7m_0/8$，$|\Im\partial_t Z|\le m_0/8$。管两端的实部符号相反，绝对值至少 $13am_0/16$。因而唯一光滑零图 $t(y)$ 及其剩余实迹 $g(y)=\Im Z(y,t(y))$ 满足
$$
 \|t\|_\infty\le\frac{8E_0}{7m_0}\le a/14,\qquad
 \|g\|_\infty\le\frac{8E_0}7,\qquad
 \left|\frac{\Im\partial_t Z}{\Re\partial_t Z}\right|\le1/7 .
$$
图的有界内侧包住 $K$，与 $\overline A$ 的距离至少 $\delta-a$，这是有符号距离函数的 1-Lipschitz 性。管内图同痕保持合法性。

记 $D=I+tD_\Sigma\nu_0$ 作用在切平面上。其特征值在 $[3/4,5/4]$，方向未翻转。固定 $t$ 对 $y$ 求导，在零图上用 $|U|=|g|$ 得
$$
 \|\nabla_\Sigma t\|_\infty
 \le\frac{(5/4)m_0/8+\|D_\Sigma e\|_\infty\,a m_0/14}{7m_0/8}
 <1/3.
$$
面积因子乘真实外法向为 $\det D\,(\nu_0-D^{-T}\nabla_\Sigma t)$。于是
$$
 W=J\Re(\overline e\partial_{\nu_B}U)
 \ge(9/16)m_0\left(1-\frac{1+4/9}{8}\right)>2m_0/5 .
$$
这是对移动壁的真法导估计。$U$ 在该壁的值为 $ieg$，在内壁为零，故壳上 Green 恒等式虚部给 $-\int_\Sigma Wg\,dS=0$。只要 $P_0 g=0$，正权立即给 $g\equiv0$。

对任务式 (9) 的首项还能保留移动壁效应。令 $b=\Im\partial_t Z/\Re\partial_t Z$ 在当前图评价。实行 $z\mapsto\Im(\overline e z)-b\Re(\overline e z)$ 消去当前 $\partial_t U$，相应 $L$ 还包含正交去常数投影。不要直接用 $U_*(y)=0$ 消去移动后的 $U_*$。在图上减去 $t\partial_t U$，由管内一维积分得到
$$
 \|L U_*\|_2\le\sqrt{50/49}\,|\Sigma|^{1/2}
 \left(\frac12 M_2\|t\|_\infty^2+E_1\|t\|_\infty\right).
$$
固定近似尺度下，这个界不会因为观测阶数增长而自行消失。



### Reproducible exact calculation for the reference only

```python
"""Rational Bernstein certificate, unit frequency, radius 8 sphere.
No floating-point estimates, external packages, or PDE solver.
"""
from fractions import Fraction as Q
from math import comb

if not __debug__:
    raise RuntimeError("Run without -O")

N = 32
z = [(Q(0), Q(-1)), (Q(-1), Q(-1,8))]
for n in range(1,N):
    z.append(tuple(Q(2*n+1,8)*a-b for a,b in zip(z[-1],z[-2])))

def norm2(u):
    return u[0]**2 + u[1]**2

assert norm2(z[N]) >= 9*norm2(z[N-1]) > 0
assert Q(2*N+1,8)-Q(1,3) >= 3
assert Q(2*N+3,3*(2*N+1)) < Q(1,2)

def coeff(n):
    a,b = z[n]
    u,v = a,-b
    for j in range(n%4):
        u,v = -v,u
    factor = Q(2*n+1,8)/norm2(z[n])
    return u*factor,v*factor

c = [coeff(n) for n in range(N+1)]
tail = Q(1,10**14)
assert norm2(c[N]) < tail**2

def elevation(n,j):
    return Q(sum((-1)**(n-p)*comb(n,p)**2*comb(N-n,j-p)
                 for p in range(max(0,j-N+n),min(n,j)+1)),comb(N,j))

rows = [[sum(elevation(n,j)*c[n][d] for n in range(N+1))
         for j in range(N+1)] for d in range(2)]
x,y=[r[0] for r in rows]
u,v=[r[-1] for r in rows]
assert x*x+y*y<9 and u*u+v*v<1
assert v*x-u*y < -Q(21,200)
assert -Q(21,200) + 4*tail+tail**2 < -Q(1,10)

def split(row):
    l,r=[],[]
    while row:
        l.append(row[0])
        r.append(row[-1])
        row=[(a+b)/2 for a,b in zip(row,row[1:])]
    return l,r[::-1]

cut = Q(1,64)
def certify(rows,depth):
    if any(min(r)>cut or max(r)<-cut for r in rows):
        return 1,depth
    assert depth<25
    a,b=split(rows[0])
    c,d=split(rows[1])
    p,i=certify([a,c],depth+1)
    q,j=certify([b,d],depth+1)
    return p+q,max(i,j)

leaves,depth = certify(rows,0)
assert cut-tail>Q(3,200)
print("Truncation degree",N)
print("Uniform tail <",tail)
print("Dyadic Bernstein leaves",leaves,"max depth",depth)
print("Sphere inf |q| > 3/200 and Im(q(+d)conj(q(-d))) < -1/10")
print("Only the reference sphere checked numerically. No exact second wall inferred.")
```

```text
Truncation degree 32
Uniform tail < 1/100000000000000
Dyadic Bernstein leaves 17 max depth 7
Sphere inf |q| > 3/200 and Im(q(+d)conj(q(-d))) < -1/10
Only the reference sphere checked numerically. No exact second wall inferred.
```

## Conventions

Work at the common prescribed positive frequency $k$, with incident plane $p=e^{ikd\cdot x}$ of coefficient one. Let $\Sigma=\partial B_0$ be a connected analytic reference surface with analytic physical total $U_*$ on its closed two-sided analytic normal tube $T$, $q_0=\partial_{\nu_0}U_*$ nowhere zero and not confined to one real line in $\mathbb C$. Put $e=q_0/|q_0|$. A housing $K$ is a smooth obstacle with connected complete wall, material and exterior. Its closure is strictly in the inside of the innermost tube leaf. Use the small normal graphs and fixed clearance in the main construction. For a field $U$ sufficiently close to $U_*$ in $C^2(T)$, let $x(y)=y+t(y)\nu_0(y)$ be the unique zero of $\Re(\bar e U)$ along the fibre in $T$. The surface $\Gamma$ of these points is a connected smooth graph with $\nu_0\cdot\nu_\Gamma>0$. Put
\[
 W=\partial_t U(x(y)),\qquad \sigma=\Re(\bar e W)>0,\quad
 b=\Im(\bar e W)/\sigma,\qquad
 L z=\Im(\bar e z)-b\Re(\bar e z)=\Im(\mu z),\quad
 \mu=(1-ib)\bar e.
\]
The variable $t$ always means distance in direction $\nu_0(y)$, not the normal of $\Gamma$. Take a single sufficiently small tube and tolerance such that $W$ has two real-linearly independent values for every such $U$ (by choosing two points for $q_0$). Every Helmholtz field here is real analytic across $\Gamma$. The implicit function theorem then gives a real analytic graph. Let $P_0$ remove the mean on the **fixed** $\Sigma$.

The notation $U_D[p]$ means the exterior total with zero Dirichlet trace and outgoing scattered field. For a smooth housing use operators $\mathcal P_K^\pm$ for its exterior outgoing/incoming Dirichlet solutions and $\Lambda_K^\pm$ for the corresponding normal derivatives in the material-outward convention. Point data are surface measures, transferred by the smooth off-wall Poisson kernel $\partial_{\nu_y}G_K^\pm(x,y)$, where $(\Delta+k^2)G=-\delta$. For a positive finite number $m$ of distinct wall points $s_j$, consider
\[
 U=U_K[p]+\mathcal P_K^+\sum_{j=1}^m c_j\delta_{s_j},\qquad
 f=a U_K[p]+\mathcal P_K^+\sum_{j=1}^m z_j\delta_{s_j},\qquad c,z\in\mathbb C^m,\quad a\in\mathbb R.
\]
Allow $(a,z)$ independently of $c$. Define the real function
\[
 \mathcal D(K,s,c;a,z)= P_0 L f(x(\cdot)).
\]
In particular $\mathcal D(K,s,c;1,c)$ is the projected remaining trace for $U$. Taking $a=1$ and $z=c+d'$ adds the projected first variation for arbitrary complex amplitude changes $d'$ at the same sites. The functional $L$ includes the motion of the real zero surface. No stationarity of the angular data is assumed.

# Lemma 1. Two facts about wall transfer

## statement
Write $P^\pm$ for the trace on $\Gamma$ of $\mathcal P_K^\pm$. These are injective maps $L^2(\partial K;\mathbb C)\to L^2(\Gamma;\mathbb C)$ with dense range. They satisfy $P^+=H P^-$ for an invertible $H$ with $H-I$ smoothing. The complexification of the map on real data $h\mapsto\Im P^+h$ has range with finite-codimensional closure. If $Q$ is the conormal on an open disk of $\partial K$ of a field zero there, solving Helmholtz throughout $G_K$ with incident wave $\alpha p$, $\alpha\ne0$, and outgoing remainder decaying as $O(r^{-1})$, then
\[
 h\ \longmapsto\ L P^+(Q h)
\]
has infinite real rank on real smooth functions supported in that disk. The same holds with no incident wave for a nonzero outgoing field. Singular boundary data elsewhere are allowed.

## proof
Here and below smooth pullback between $\Gamma$ and $\Sigma$ does not change finite rank. Recall the argument of R1293, including why the radiation correction matters. The zero trace of either Poisson field on $\Gamma$ forces it to vanish outside by radiation uniqueness and hence inside by continuation, recovering the boundary datum. For $L^2$ data the trace follows by testing the equation against smooth functions vanishing on the wall with arbitrary smooth conormal and approximating the data by smooth ones. Indeed the opposite-radiation resolvent on compactly supported $L^2$ loads is bounded into local $H^2$ up to the wall, so the dual Poisson fields converge in local $L^2$. For density the adjoint-null datum makes its opposite-radiation Green single layer on $\Gamma$ have zero Cauchy data on $\partial K$. The shell is connected, as one can join any point in it to the connected outside collar of $\partial K$ by a path inside the outer body up to the first meeting with $\overline K$. Continuation, trace continuity, exterior uniqueness and the jump of the normal derivative give a zero layer density.

Let $S_K^+$ be the single layer with the outgoing Green kernel of $K$, traced on $\Gamma$. Pasting the incoming solution in the shell to the outgoing solution outside with the same outer trace and cancelling the normal jump by a single layer gives
\[
 H=I+S_K^+(\Lambda_\Gamma^+-\Lambda_\Gamma^-).
\]
Reversing signs and using the dense ranges gives its inverse. The second factor of $H-I$ is $2ik E^*E/(16\pi^2)$ by polarized flux, where $E$ is the outgoing Dirichlet-to-FF4 operator for the body enclosed by $\Gamma$. This factor is smoothing, injective by exterior uniqueness and Rellich's lemma, with dense range. The layer is bounded on $L^2$ and takes smooth data to smooth traces, by the free single-layer mapping property and the smooth correction from $\partial K$. Its adjoint kernel is finite-dimensional. Indeed a zero incoming trace gives a zero exterior field, and the interior part is a Dirichlet shell eigenfunction, determining the density by the jump. This proves that the closure of the range of $(P^+-P^-)/(2i)=(H-I)P^-/(2i)$ has finite codimension. The operator on the left is precisely the indicated complexification.

The infinite-rank proof uses only the conormal on a smaller disk. The conormal is nonzero somewhere and cannot be confined to a line on any open subdisk: otherwise a real quadrature vanishes with its conormal there, hence everywhere in the exterior by zero extension and continuation, impossible at infinity. With no incident wave the same reasoning would make a nonzero outgoing field globally real up to a constant phase. It would then also be incoming and hence zero by the two radiation conditions and Rellich's lemma. Shrinking the patch, take coordinates $(s,t)$ such that $Q/\bar Q=e^{is}$, with $|Q|$ bounded below, on a rectangle $J\times D$ where $J$ is a nonempty arc of length less than $2\pi$. Finite rank would imply by complexification
\[
 C M = V C+R,\qquad C=P^-|_{J\times D},\quad
 M h=e^{is}h,\quad V=H^{-1}M_{\bar\mu/\mu},
\]
with $R$ finite rank. Indeed take the difference $\mu P^+(Qh)-\bar\mu P^-(\bar Qh)$ and divide by the nonvanishing factors. $C$ is injective Hilbert-Schmidt, $V$ invertible with $V^*V-I$ trace class. For $D_0=C^*C$, $p_\epsilon(D_0)=D_0(D_0+\epsilon I)^{-1}$ is trace class and converges strongly to $I$. The differences between $M^*D_0 M$ and $D_2=C^*V^*VC$, and between their $p_\epsilon$ images, have rank at most $2\operatorname{rank}R$. The latter difference has norm at most one. Moreover
\[
 p_\epsilon(D_2)-p_\epsilon(D_0)
 =\sqrt\epsilon(D_0+\epsilon I)^{-1}C^*(V^*V-I)
 C(D_2+\epsilon I)^{-1}\sqrt\epsilon
\]
tends to zero in trace norm: the left factor is uniformly bounded and strongly tends to zero by the spectral multipliers $\sqrt{\epsilon x}/(x+\epsilon)$ in the polar decomposition, and the right factor is bounded using $V^{-1}$. Approximate the middle factor by finite rank. Hence $\limsup\|[p_\epsilon(D_0),M]\|_1\le 2\operatorname{rank}R$. Upon removing the smooth measure density by unitary conjugacy, compress $S^*P_{\ge0}$ on the full circle to $J$, with $S$ multiplication by $e^{is}$ and $P_{\ge0}$ the nonnegative Fourier projection. Its commutator with $S$ in the order $[S,S^*P_{\ge0}]$ is minus the projection onto frequency $-1$ before compression. Compression commutes with the multiplier. Tensor the compressed test with a rank-$N$ orthogonal projection in the $D$ coordinate, obtaining a contraction $Y_N$ with $[M,Y_N]$ finite rank of trace $-N|J|/(2\pi)$. Cyclicity and strong convergence in the traces of $p_\epsilon(D_0)[M,Y_N]$ now give $N|J|/(2\pi)\le2\operatorname{rank}R$ for all $N$, a contradiction.

# Lemma 2. Boundary kernel and shape dependence used below

## statement
For either smooth enclosing wall $S$ used here, the off-diagonal kernel of the outgoing exterior normal operator, relative to surface area, satisfies
\[
 \Re\Lambda^+(y,s)=\frac{1+o(1)}{2\pi |y-s|^3}\quad(y\to s).
\]
Its imaginary part is smooth. For an analytic inner wall the separated Poisson kernel, with any fixed number of derivatives on the distant tube, is real analytic in the inner variable with estimates uniform over the tube. The fields with point data on the inner wall are smooth on $T$, with continuously varying first derivatives in site parameters and smooth shape families (with sites transported by the wall chart). For a normal speed $h$ supported away from the sites the shape derivative, evaluated at fixed exterior points, is $-\mathcal P_K^+(q h)$ for $q$ the conormal of the unperturbed field on that patch.

## proof
The imaginary part assertion follows from the flux factorization in Lemma 1. Here is one way of checking the real principal singularity used in R1040. Truncate outside $S$ at a large sphere and take the ordinary zero-boundary Laplace Green function on the truncated domain. Cut it off smoothly to retain it in a fixed collar of $S$ and vanish near the sphere. For a pole in a smaller collar the difference from the outgoing Helmholtz Green function is bounded in local $H^2$ uniformly in the pole. Indeed the cut-off Green function is bounded by $C/|x-y|$ by the maximum principle, its cutoff derivative errors involve only regions a fixed distance from the pole with bounded gradients, and the remaining $k^2$ term is uniformly $L^2$. The exterior resolvent gives the assertion. Thus the outgoing Green function is bounded by $C(1+|x-y|^{-1})$ there. Rescale coordinates about $s$ by $r=|y-s|$ and multiply the kernel by $r$. On separated patches in the rescaled variables there is smooth convergence up to the two walls to the Dirichlet Green function of the half-space. In detail the scaled graphs converge smoothly to the tangent plane, and local boundary estimates first in one variable and then in the other, by reciprocity, give compactness with derivatives on every pair of separated patches. For each fixed interior pole the limit has the fundamental Laplace singularity by the distribution equation and uniform local integrability of $C/|x-y|$. It vanishes on the plane and tends to zero at infinity by the same pointwise bound. Reflection gives the unique limit, also identifying all boundary derivatives by smooth compactness away from the diagonal. The two inward-to-fluid normal derivatives of the difference of free and reflected Newton kernels at unit tangential separation give $1/(2\pi)$. This proves the asserted limit along all directions.

For analyticity, near the inner wall the Green functions with distant poles and their indicated pole derivatives solve the homogeneous analytic elliptic equation with analytic zero boundary values. Analytic boundary regularity is used only on this fixed separated collar. To recall the estimates, in flattened analytic coordinates the equation is in divergence form with analytic coefficients whose order-$j$ derivatives are bounded by $C_0^{j+1}j!$. Write $A_n(r)$ for the largest half-ball $H^1$ norm on radius $r$ of a tangential derivative of order $n$. For $r<R<r_0<1$, differentiating the divergence-form equation tangentially and testing by a squared cutoff times the differentiated solution gives for $n\ge1$
\[
 A_n(r)\le C\left((R-r)^{-1} A_{n-1}(R)+
 \sum_{j=1}^n {n\choose j} C_0^{j+1} j!\, A_{n-j}(R)\right).
\]
There is no flat-face contribution, since the tangential derivatives vanish there. The first term uses the $L^2$ norm of the order-$n$ derivative bounded by $A_{n-1}$. With $R=r+(r_0-r)/(n+1)$ induction gives $A_n(r)\le C_1 M^n n!(r_0-r)^{-n}$: the first ratio is at most $2eC/M$, the remaining ratios bounded by $e C C_0\sum_{j\ge1}(C_0/M)^j$. The constants are uniform for the bounded starting norms on the separated patches. Testing the weak conormal with extension by a fixed normal cutoff and integrating the tangential derivatives by parts gives the same factorial bound on a smaller face in $H^{-1}$, with a larger exponential constant by the product rule. A further three tangential derivatives give a uniform bound by cutoff, the Fourier characterization of $H^2$ and two-dimensional Sobolev embedding. The analytic wall area factor is harmless. This yields uniform analyticity and allows integrating the distant variable against $L^2$ tests.

For the shape assertion, on $T$ the kernel is obtained by taking a wall normal derivative of the Green function with pole in $T$. Construct the latter as the free kernel minus the outgoing solution for its smooth wall trace. Pull back the zero-trace variational problem on a fixed large ball with the exact outgoing DtN at its sphere, using a diffeomorphism equal to the identity near $T$ and near that sphere. The base inverse exists by the exterior Dirichlet theorem. Coefficients in the variational form depend differentiably on each smooth finite-dimensional shape family, hence so does the inverse by the resolvent identity. Local boundary elliptic estimates applied to the difference quotients yield the same conclusion in each fixed higher wall norm. This also gives continuity of these shape derivatives under $C^\infty$ convergence of speeds, since the differentiated operator coefficients and trace lifts depend linearly on the speed and finitely many derivatives in any such estimate. Thus evaluating at transported sites is legitimate. For $h$ away from the sites, differentiating the zero wall value of the Green function gives
\[
 \dot G(x,z)=-\int_{\partial K}P^+(x,y)P^+(z,y)h(y)\,dS_y,
\]
where $P^+(x,y)$ here denotes the Poisson kernel with exterior first argument. Indeed the free singularity is fixed and the derivative is outgoing with the differentiated Dirichlet data. Take the conormal in $z$ at each unmoved site by smooth separation, then add the ordinary derivative for $U_K[p]$. This gives exactly $-\mathcal P_K^+(q h)$.

# Lemma 3. Infinite rank for the affine first-order error

## statement
At any of the configurations above with real analytic $\partial K$ and at least one $c_j\ne0$ and $(a,z)\ne0$, the real derivative of $\mathcal D$ in the housing, with supports off the sites, has infinite rank. No independence of the vectors $c$ and $z$ is required.

## proof
Use a global minus sign on the shape derivative so that $u=\mathcal P_K^+(q_U h)$ and $v=\mathcal P_K^+(q_f h)$ have positive input signs. Then the graph changes by $-\Re(\bar e u)/\sigma$ with this convention. Put
\[
 B=\Re(\bar e f)/\sigma,\qquad A=L(\partial_t f-B\partial_t^2 U)/\sigma .
\]
All evaluations are on the moving graph. Differentiating $b$ by the quotient rule shows that the derivative before $P_0$ is
\[
                 L v-A\Re(\bar e u)-B L \partial_t u.                 \tag{S}
\]
This retains all terms from the moving graph and the variable projection. Suppose (S) has finite real rank, as it must if its projection does. Work on $\Gamma$ by pullback. For any real $L^2$ row annihilating its range, the coefficient of $h(y)$ in its integrated formula vanishes for all $y$ off the sites. This coefficient is a real-linear combination of $q_U(y),q_f(y)$ with real analytic coefficients in $y$, by Lemma 2. Near a site with $c_j\ne0$, up to smooth remainders these conormals are $c_j\Re\Lambda_K^+(y,s_j)$ and $z_j\Re\Lambda_K^+(y,s_j)$, respectively. The same real-linear combination applied to the **constants** $c_j,z_j$ is therefore a real analytic function $a_0(y)$ with $a_0(y)\Re\Lambda_K^+(y,s_j)$ extending smoothly across $s_j$.

This forces $a_0$ to vanish identically. If its first nonzero homogeneous Taylor term in orthonormal tangential coordinates has degree $n<3$, the product is unbounded along a ray. For $n\ge3$ its degree-$n-3$ leading term would have to be a homogeneous polynomial equal on the unit circle to the original degree-$n$ polynomial divided by $2\pi$. The two parities are opposite, which is impossible. Analyticity and connectedness conclude. As this works for every annihilating row, the new operator (S) with constant conormals $c_j,z_j$ has range contained in the original finite-dimensional space. This step uses the full set of off-site speeds, not a truncation.

Abbreviate $c_j=c_*$ and $z_j=z_*$. Write $D^\pm$ for the exterior oblique derivative at $\Gamma$ of the corresponding radiating solution with given trace on $\Gamma$. Thus $D^\pm=(\nu_0\cdot\nu_\Gamma)\Lambda_\Gamma^\pm+\partial_{\nu_0^{\tan}}$. In (S) for the constant conormals replace $\partial_t u$ by $c_* D^+ P^+ h$. Complexify the resulting real operator by expressing conjugates with $P^-,D^-$ and put $P^+=H P^-$. It has the form $Q P^-$ with
\[
 Q=M_{\Im(\mu z_*)-A\Re(\bar e c_*)}
              -M_{B\Im(\mu c_*)}D^-+\text{a smoothing operator}.
\]
Indeed $D^+-D^-$ and $H-I$ are smoothing. $Q$ is continuous from $L^2$ to $H^{-1}$ and takes smooth functions to smooth ones, as does its formal adjoint. By density of $P^-$ its range in $H^{-1}$ must be finite-dimensional and smooth. Its kernel as an operator is then smooth: take a smooth orthonormal basis of its range in $L^2$ and apply the formal adjoint to those basis elements for the other factors. Off the diagonal the $|x-y|^{-3}$ singularity of $D^-$ from Lemma 2 therefore forces $B\Im(\mu c_*)=0$. This test cannot discard an arbitrary compact remainder in place of a smoothing one. Since $\Im(\mu c_*)=\Im(\bar W c_*)/\sigma$ is real analytic and not identically zero, $B=0$ everywhere.

Now the finite-rank operator on real inputs is $\Im(\alpha P^+h)$, where $\alpha=\mu z_*-i A\bar e c_*$. The same density argument yields a finite-rank $Q=M_{\Im\alpha}+\text{a smoothing operator}$. A multiplication operator with smooth kernel is zero, so $\Im\alpha=0$. The actual operator becomes $\alpha\,\Im P^+h$. Its finite rank and Lemma 1 imply $\alpha=0$, because multiplication by a nonzero smooth function has infinite rank even after restriction to a closed finite-codimensional subspace. Thus
\[
 \gamma=z_*/c_*=iA/(1-i b)
\]
is constant and cannot be real and nonzero, by real parts in $(1-i b)\gamma=iA$. With this relation (S) on the **original** conormals is $L P^+((q_f-\gamma q_U)h)$. On any site-free disk the field $f-\gamma U$ has zero trace and has plane coefficient $a-\gamma$. This is nonzero unless $a=\gamma=0$, in which case $f$ is a nonzero outgoing field by its nonzero point data. For the latter assertion, every nonzero point coefficient gives an off-site unbounded conormal by the singularity in Lemma 2. In both cases Lemma 1 gives infinite rank. This contradiction proves the assertion.

# Lemma 4. A generic obstruction for every finite array, including all independent changes of its complex masses

## statement
For the non-spherical reference constructed in the certificate below, take the inward parallel analytic housing as base, with clearance in the collar and the three prescribed interior balls. In arbitrarily small analytic graph perturbations of this base one may fix a single housing $K$ before any number of outlets is specified, with the following property:

For every finite array of distinct sites on its wall, every $c$ with at least one nonzero entry giving $U$ in the indicated open $C^2(T)$ neighborhood of $U_*$, and **every** $(a,z)\neq0$, one has
\[
                  \|\mathcal D(K,s,c;a,z)\|_{L^2(\Sigma)}>0.                 \tag{G}
\]
For each compact family of the parameters $s,c$ the lower bound is at least $\beta\sqrt{a^2+|z|^2}$ with a single $\beta>0$. Thus even letting all three rooms vary their main amplitudes and all the fixed outlet shares does not suffice at the point-profile level, including for the test of (11) at $h=0$. The statement about the constant-free projection does not require a flux identity for the point sources.

## proof
Use radial coordinates $\theta\in S^2$ for the prescribed approximately spherical base housing, which is star-shaped at the specified small parameters. Use normal displacement there, in the real Banach space with norm $\sum_{\ell,m} e^{\kappa\ell}|b_{\ell m}|$ in a real orthonormal spherical harmonic basis, with fixed $\kappa>0$. This space embeds continuously in $C^\infty$, consists of real analytic functions and contains a dense subset of $C^\infty$ in its smooth topology. For the first claim one can use polynomial bounds for each fixed derivative of the harmonics from elliptic estimates on the sphere. For the second, in a finite cover of the sphere by rotation charts use a product of two rotations about fixed axes as analytic local coordinates. On degree $\ell$ each real rotation is unitary with generator norm at most $\ell$, by the usual azimuthal Fourier basis and conjugation. The product at complex parameters costs at most $\exp(\ell(|\Im t_1|+|\Im t_2|))$ and real point evaluation has norm $\sqrt{(2\ell+1)/(4\pi)}$ by the addition formula. The series is thus holomorphic on smaller chart strips. The last claim follows from smooth spherical harmonic approximation by finite sums (repeat integration by parts with the spherical Laplacian). Restrict to an open ball retaining all clearances, so this is a Baire space. Transport the sites by their base-surface coordinates. An arbitrary actual smooth speed off them can be effected to first order by a smooth chart direction, dividing by the positive scalar product of base and current normals. Lemma 2 and smooth approximation then preserve every finite witness of rank in Lemma 3 for allowed analytic chart directions. The approximants need not keep the sites fixed in space. Their derivatives include the transported-site terms, which converge because the limiting test directions vanish near the sites. No uniform analytic norm for all these approximants is required.

For fixed $m$, restrict $(a,z)$ to the real unit sphere. The site coordinates, the array $c$ and this unit vector have combined real dimension $p=6m$. Exhaust them by compacts with pairwise base separations bounded below, bounded coefficients, $\max_j|c_j|$ bounded below by a positive number, and $\|U-U_*\|_{C^2(T)}$ at most a closed threshold strictly below the open tolerance. The last inequality depends continuously on the housing. For each choice of these closed bounds, absence of zeros is open in housing space by compactness. To see density, at any housing cover the compact set of zeros in its parameter set by finitely many neighborhoods. On each, $p+1$ real rows of the output have an invertible $(p+1)$-minor in finitely many analytic housing directions by Lemma 3. Choose one common finite-dimensional slice containing these directions, of dimension $D$. Every zero subject to the closed bounds for sufficiently small slice displacements is still in the union of the chosen neighborhoods by compactness. In the slice times parameter space the vanishing of each corresponding $p+1$-tuple of rows is locally a $C^1$ submanifold of dimension $D-1$. Its projection to the slice has Lebesgue measure zero, by a countable cover of bounded Lipschitz coordinate patches. A small displacement outside this null set removes all zeros subject to the bounds. If there was no zero to begin with, take the original housing itself. Baire intersection over all positive integers and rational exhaustion bounds proves (G). The compact lower bound follows from continuity, compactness of the unit sphere and homogeneity.

If desired the case $c=0$ may be excluded from the neighborhood altogether. For a sufficiently small fixed inward offset $\delta$, the housing physical pressure is uniformly close to $q_0$ after pullback, with a uniform $C^2$ collar bound on its total field by smooth forward continuity. At points of $\Sigma$ normal distance $\delta$ from the base housing, the physical total for that housing has modulus at least $\delta\min|q_0|/2$ by Taylor expansion, after reducing $\delta$. This lower bound with denominator $4$ persists under a sufficiently small further perturbation. The sole field for $c=0$ is this housing total. Choose the open tolerance smaller than the latter lower bound. Actual approximations to $U_*$ can then be chosen with arbitrarily much margin inside the tolerance.

# Additional real wall controls away from the sites

## Lemma. The housing separation can include finite spaces of web velocities

### Statement

Use the definitions and Lemmas 1–3 of the point-profile test. In the coordinates of the base housing, fix any countable set of smooth real functions with linearly independent finite subsets, for instance by taking a countable dense family of smooth compactly supported bumps and dropping dependencies. One may include a separate countable family for each finite union of coordinate disks. The basis functions on the current wall are transported as scalars, not as area densities. At any fixed finite array allow any one finite linear combination $v$ whose chosen basis supports avoid all sites. In (G) include
\[
 f=aU_K[p]+\mathcal P_K^+\sum z_j\delta_{s_j}+\mathcal P_K^+(v q_U),
 \qquad q_U=\partial_{\nu_K}U .
\]
Then on a residual set of the **same** analytic housing parameters the lower bound on each compact set of admissible data, with these fixed independent supports and positive distances, is
\[
       \|P_0 L f\|_2\ \ge\ \beta
       (a^2+|z|^2+|\mathbf v|^2)^{1/2},                       \tag{W}
\]
where $\mathbf v$ denotes the real basis coefficients. This is a uniform assertion over the specified compact set, with no restriction on the coefficients. This bound has no asserted uniformity when the number of basis elements grows.

### Proof

Only the infinite-rank assertion used in the housing slice argument needs strengthening. For $v=0$ it is the point-profile Lemma 3. Take $v\ne0$. Vary the housing by a speed $h$ supported off all the basis supports and off the sites. Continue to use the negative of the shape derivative, so $u=\mathcal P_K^+(q_U h)$. Near the support of $v$ neither the wall nor the transported basis functions change. The negative derivative of $q_U$ there is $\Lambda_K^+(q_U h)$. Therefore formula (S) has its field called $v$ there replaced in this notation by
\[
   \mathcal P_K^+(q_f h)+\mathcal P_K^+\left(v\Lambda_K^+(q_U h)\right).
\]
Here $q_f$ is the normal derivative of the new $f$ on the free patch, where $f=0$. The extra term follows by differentiating the Dirichlet data $v q_U$. It is essential even though the supports of $v$ and $h$ are disjoint.

Suppose the unprojected derivative has finite rank. Projection changes rank by at most one. For any real row $\ell$ killing the unprojected derivative let $\Phi(y)$ be its complex bilinear density for $L\mathcal P_K^+$, so the pairing for data $t$ equals $\Re\int\Phi t$. The other two terms from movement of the graph and $b$ in (S) similarly have a single complex density $\Psi$ acting on the inner datum producing $u$. Both densities are real analytic on the whole inner wall by Lemma 2. By bilinear symmetry of the outgoing DtN (Green's identity, with the radiation terms cancelling), annihilation gives off the sites and supports
\[
        \Re\{q_f\Phi+q_U[\Psi+\Lambda_K^+(v\Phi)]\}=0 .
\]
Fix a site with $c_j\ne0$. The term $\Lambda_K^+(v\Phi)$ is real analytic near this site by local analytic boundary regularity, since the datum is zero nearby. The conormals have the same leading singularities as in Lemma 3, with smooth remainders (the added datum is supported away). The parity argument there gives on a neighborhood of the site
\[
       \Re[c_j\Lambda_K^+(v\Phi)]=-\Re(z_j\Phi+c_j\Psi).
\]
In particular the right hand side extends real analytically over the entire housing wall.

The real solution $w=\Re\mathcal P_K^+(c_j v\Phi)$ has zero Dirichlet data in that neighborhood. Its normal derivative there is the last displayed real analytic function. Prescribe zero Dirichlet data and this analytic normal derivative on the **whole** analytic wall. The local analytic Cauchy theorem for the Helmholtz equation at a noncharacteristic analytic surface gives a single analytic collar solution: local analytic germs agree on overlaps by uniqueness of the Cauchy problem, and compactness gives a uniform smaller collar. Zero extension of the difference across the original patch and interior uniqueness imply agreement with $w$ on the connected exterior collar. Consequently $v\Re(c_j\Phi)=0$ on the whole wall. Since $v$ is real and nonzero on an open set, $\Re(c_j\Phi)=0$ globally by analyticity.

This holds for every annihilating row. Hence $h\mapsto L P^+(c_j h)$ on arbitrary real inner data has finite rank. Upon complexification it is a multiplication by $\Im(\mu c_j)$ plus a smoothing operator, composed on the right with $P^-$, by Lemma 1. The latter has dense range. A multiplication by a nonzero continuous function on a surface cannot be compact on $L^2$ (take an orthonormal sequence supported where its modulus is bounded below). Thus $\Im(\mu c_j)\equiv0$, contrary to the two independent values of the graph derivative $W$. This proves infinite rank.

Dependence on the transported functions and on their conormal factor on a separated support is continuously differentiable in any smooth finite-dimensional slice, by the same separated Green estimates as in Lemma 2. Analytic perturbations approximate the test speeds with all needed derivatives. The slice argument for (G) now includes the finitely many real coefficients on the unit sphere for $(a,z,\mathbf v)$ and the positive distances to the supports in the compact exhaustion. A countable intersection proves (W).

The same residual set can be chosen to give (G) and (W) after **any** additional finite spherical-polynomial wall displacement in the base normal coordinates, as long as the sum stays inside the allowed analytic ball. Indeed include its coefficients as further finite real parameters on compact exhaustions. At a given sum one still varies the base through all analytic directions, so the slicing proof uses more rows but is unchanged. This last statement concerns the housing geometry, distinct from the supported velocities in (W).

# Displacing the sites as well as varying the complex masses

## Lemma. A logarithmic coefficient that persists in the non-spherical chart

### Statement

Set $k=1$. On any sufficiently smooth-close perturbation of the sphere of radius 8, at every site $s$, the off-diagonal kernel $R(y,s)=\Re\Lambda_K^+(y,s)$ has a **nonzero** coefficient $b(s)$ of $\log r$ at degree zero, where $r$ is local coordinate distance to $s$. In orthonormal coordinates at a fixed site its leading singularity is $1/(2\pi r^3)$. If $P,S$ are real analytic near $s$, $v$ is a fixed nonzero real tangential vector at $s$ and
\[
        P(y)\partial_{s,v} R(y,s)+S(y)R(y,s)
\]
extends smoothly across $s$, then both analytic germs vanish.

### Proof

Here are details of the symbol input and the derivative precision needed. We use the standard classical pseudodifferential calculus on a smooth compact surface without boundary: products have the asymptotic symbol obtained by summing $\partial_\xi^\alpha p\, D_x^\alpha q/\alpha!$ for left symbols ($D_x=\partial_x/i$), and a scalar elliptic classical symbol admits a parametrix modulo smooth kernels by successively inverting its leading homogeneous term and cancelling lower homogeneous terms. These are the composition and elliptic parametrix theorems of the classical calculus (Hörmander, *The Analysis of Linear Partial Differential Operators III*, Ch. XVIII). For the kernel expansion see also Ponge, arXiv:0710.5783, (1.4)–(1.5). We give the local justification for its use and for continuous dependence here.

For the outward-from-material normal, exterior Green representation gives $S_0\Lambda_K^+=-I/2+D_0$ on the wall, where $S_0$ is the free outgoing single-layer trace and $D_0$ the integral part of the free double-layer trace. Both are classical of order at most $-1$ in dimension two on the surface. In local coordinates expand $e^{i|x-y|}/(4\pi|x-y|)$ and its conormal derivative times the surface Jacobian about the diagonal, with $x,y$ now embedded points. The normal numerator in the double layer vanishes to second order. Thus both expansions start at degree $-1$ and proceed in integral degrees with smooth angular coefficients and conormal remainders (each difference-variable derivative costs one power). Fourier transformation of each homogeneous kernel away from frequency zero gives the corresponding homogeneous symbol; smooth polynomial terms give no homogeneous term away from zero. This follows by extending homogeneously as locally integrable tempered distributions and cutting off near the diagonal, integrating by parts on the discarded part at high frequency. The remainders satisfy the symbol estimates by splitting into dyadic annuli: degree $j$ with cutoff at distance $t$ contributes $O(t^{2+j+|\alpha|}(1+t|\xi|)^{-N})$ after $\alpha$ frequency derivatives for any fixed $N$, also after base derivatives. The leading symbol of $S_0$ is $1/(2|\xi|_g)$ by the two-dimensional Newton kernel transform. Hence the exterior normal operator is classical of order one even if $S_0$ is not globally invertible. A smoothing parametrix error composed with $\Lambda_K^+$ is smoothing by the same Sobolev regularity for the opposite radiation adjoint. Every fixed homogeneous term depends continuously on finitely many embedding jets.

Use right symbols, i.e. base variable $s$, equivalently transpose the calculus. The terms of orders $1,0,-1$ give off-diagonal homogeneous degrees $-3,-2,-1$. The term of order $-2$ gives a smooth angular term of degree zero plus a scalar multiple of $\log r$, depending continuously on the jets. Indeed extend the homogeneous symbol across zero by subtracting the constant test value near frequency zero. Under scaling the defect is a multiple of the delta distribution with coefficient given by the spherical integral of the symbol times the logarithmic scale factor. Inverse Fourier transform gives the assertion. Low-frequency modifications are smooth. The order $-3$ remainder has bounded kernel, with first derivative $O(1+|\log r|)$ by summing dyadic frequency bounds $C 2^{-j}(1+2^j r)^{-N}$ with a factor at most $2^j$ for a derivative. Including the area density in the right symbol preserves these statements. Thus along each ray the differentiated kernel through degree $-1$ has powers starting at $-4$, with no logarithms through degree $-1$. Its leading term is $3(v\cdot\theta)/(2\pi r^4)$, $\theta=(y-s)/r$. These assertions apply to its real part too.

To identify the log coefficient on a sphere of radius $R_0$ use the outgoing spherical Hankel function $H_l$. With $u$ the scalar product of unit directions, the zonal series has terms
\[
 \frac{2l+1}{4\pi R_0^2}P_l(u)
 \left[-\frac{l+1}{R_0}+\Re\frac{H_{l-1}(R_0)}{H_l(R_0)}\right]
\]
for $l\ge1$, with the omitted zeroth term smooth. For fixed $R_0$ the ratio is $O(1/l)$ by large-order Bessel asymptotics, and the three-term recurrence gives $R_0/(2l-1)+O(l^{-3})$ (NIST DLMF 10.19, 10.47 and 10.51). The first part is the exterior Laplace normal kernel. Off the diagonal it is $1/(2\pi |y-s|^3)$ with chord distance, by the sphere Poisson kernel. The remaining zonal coefficient is $(1+1/l+O(l^{-2}))/(4\pi R_0)$. The last error gives a bounded continuous function. The generating series of the $P_l$ is $(1-2ut+t^2)^{-1/2}$. Its Abel value at 1 gives only an inverse chord power. The sum with factor $1/l$ gives
\[
 \int_0^1 ((1-2ut+t^2)^{-1/2}-1)\,dt/t
            =-\log\sqrt{2-2u}+O(1).
\]
For the last estimate one can integrate $((1-t)^2+2(1-u))^{-1/2}$ on $[1/2,1]$ instead, with a uniformly bounded integral error. The Abel identities identify the kernels by distributional convergence and local uniform convergence away from the diagonal. Thus $b=-1/(4\pi R_0)$, independent of tangential coordinates and nonzero. Smooth changes of the chord or local distance in the negative homogeneous powers create no logarithm. Continuity of this coefficient proves the assertion throughout a sufficiently small housing neighborhood.

Suppose $P$ has first nonzero homogeneous term $P_n$ of degree $n$. No term of $S$ of degree less than $n-1$ is possible: its first such term times $r^{-3}$ is either unbounded or of parity opposite a smooth Taylor term of that degree after multiplication. The coefficient of degree $n-4$ in the product sum must itself vanish, by the same parity (or negative degree). Hence on the unit circle
\[
              3(v\cdot\theta)P_n(\theta)+S_{n-1}(\theta)=0
\]
with a missing term interpreted as zero. For $n=0$ this is impossible. For $n\ge1$, the coefficient of $r^{n-1}\log r$ is exactly $b(s) S_{n-1}(\theta)$. The derivative of the log only gives a power of degree $-1$, and logarithms multiplied by $P$ first occur at degree at least $n$. The bounded remainders above suffice after subtracting the lower powers along each ray. Smoothness forces that logarithmic coefficient to vanish, contradicting the last display. Thus $P$ is identically zero near $s$ and the leading parity argument forces $S=0$ there as well. Merely retaining the curvature correction of order $r^{-2}$ would not justify this step.

## Lemma. Additional tangential columns

### Statement

In (W) impose $c_j\ne0$ at every site and allow also
\[
              \sum_j c_j\,\partial_{s_j,p_j} P_j
\]
in $f$, where $P_j=\mathcal P_K^+\delta_{s_j}$ on the tube and $p_j$ is an arbitrary **real** tangential vector. Then for a residual choice of the housing in the same sufficiently small analytic chart, (W) holds with the extra $\sum |p_j|^2$ under the square root. The lower bound is uniform on compact sets avoiding vanishing $c_j$ and site collisions. Call this estimate (J).

### Proof

When all $p_j=0$ use (W). Otherwise vary the housing away from all sites and the web supports as before. The extra terms in $f$ are source derivatives of the separated Green conormal. The derivative rule for $f$ is unchanged on this free patch: the site and its tangent coordinates remain fixed during this variation, and one differentiates the separated Green formula in the site variable. In the row identity in the proof of (W), at any site with $p_j\ne0$ the additional singularity in $q_f$ is $c_j\partial_{s_j,p_j}R(y,s_j)$ plus a smooth function. With $P=\Re(c_j\Phi)$ and $S=\Re(z_j\Phi+c_j[\Psi+\Lambda_K^+(v\Phi)])$, both analytic near that site, the preceding lemma gives $P=0$ there. Continuation gives $P=0$ everywhere. As in (W) this contradicts finite rank because $\Im(\mu c_j)$ is not identically zero. The same slice proof with two extra real coordinates per site, using finitely many site charts per compact set, gives (J). All parameter derivatives required here exist by differentiating the separated smooth kernels a finite number of times. The chart may include the same additional finite spherical-polynomial displacements of the housing.

# Separating physical walls at a finite set of small outlets

## Lemma. No common zero sheet for any finite boundary jet at a generic housing

### Statement

In the same analytic housing chart one can also require the following on a residual subset. Let $K$ be the selected housing, optionally with any further finite spherical-polynomial displacement in the chart as in (W). Let $T$ be any complex distribution on $\partial K$ supported at finitely many points, of arbitrary finite order, including zero. Then
\[
                  u=U_K[p]+\mathcal P_K^+ T
\]
has a common complex zero set of two-dimensional Hausdorff measure zero in $G_K$. The distribution is used to test limits only. This assertion is not a physical change of the incident field.

### Proof

We give the multiple-point argument since the accepted generic-body results R31 and R95 deal with genuine obstacles, not the simultaneous boundary distributions here. We follow their shape-Hessian and parallel-line strategy. Use the fixed base coordinates for the points and their tangential jets (evaluation of derivatives of test functions), transporting all of them with the graph. For a fixed number and order of jets and a bound on the degree of the additional polynomial displacement there are finitely many nuisance parameters, of some real dimension $p_1$. Cover the points by coordinate charts and distinct-site parameters by compact exhaustions avoiding collisions. Their coefficients may be arbitrarily large by countable exhaustion. The fields and their derivatives away from the wall have smooth dependence in finite-dimensional smooth families by the separated kernel construction of Lemma 2, including any fixed number of inner-variable derivatives. Its pullback argument applies also to two shape derivatives and their continuous dependence on smooth speeds, by differentiating the inverse a second time and using local regularity. The charts, distances and parameters below may be exhausted by countably many closed bounds with positive clearance, as in the proof of (G).

Choose $N>p_1$ distinct parallel lines in a coordinate direction with rational transverse offsets. Allow the $N$ points $x_i$ to vary on the respective lines in $G_K$. The map $F=(u(x_i))$ has $2N$ real outputs and $p_1+N$ nuisance coordinates. The datum $T$ is fixed in the wall coordinates when differentiating in the base. On a disk $D$ of the inner wall avoiding its sites, consider smooth shape variations supported strictly in $D$. Put $q=\partial_\nu u$ there. With $P_i(y)=\partial_{\nu_y}G_K^+(x_i,y)$ and $P=\sum b_i P_i$ for a nonzero complex vector $b$, the differential of the real observation $\ell F=\Re\sum b_i u(x_i)$ is
\[
                   -\Re\int_D P q h .
\]
The singular data do not change near their sites. One may equivalently differentiate the separated Green formula there before integrating over the test disk. For disjoint velocity supports in $D$, the mixed second derivative has kernel off the diagonal
\[
       \Re\!\left[(P(y)q(z)+P(z)q(y))\Lambda_K^+(y,z)\right].       \tag{S2}
\]
Indeed differentiating the wall condition gives first trace $-h q$, hence the derivative of $q$ on the other support is $-\Lambda_K^+(h q)$ and the Green conormal differentiates the same way with $q$ replaced by $P$. Symmetry here is bilinear. In normal graph coordinates the second trace in a single direction is $2h\Lambda_K^+(h q)+(\operatorname{div}\nu) h^2 q$ by the second derivative of the zero trace and the Helmholtz equation. In the base chart one multiplies the two off-diagonal slots by the nonzero chart normal factors, with additional local terms only on the diagonal (tangential reparametrization). All these polarized forms take a smooth compactly supported input to a smooth function locally on $D$ in the other slot. This also follows by differentiating the first variation in chart coordinates, including the area and chart factors.

If $\ell D_K F=0$, analytically allowed directions approximate these disk velocities in every needed norm and $\Re(P q)=0$ on $D$. Neither $q$ nor $P$ vanishes on an open subdisk, by zero Cauchy continuation and, respectively, the true incident plane at infinity or an uncancelled interior point pole of the Green sum. On a small open disk with nonzero $q$ write $P=i a\bar q$ with real $a$. No real quadrature of $u$ vanishes identically by its plane at infinity, so the phase of $q$ is nonconstant on every subdisk. Nor is $a$ constant on a subdisk, since that would give zero Cauchy data for $\sum b_i G_K^+(x_i,\cdot)-i a\bar u$, impossible at a pole by continuation in the connected exterior minus finitely many points. Thus at some point the gradients of both $a$ and the phase are nonzero, since their respective nonzero sets are open dense there. The coefficient of $\Re\Lambda_K^+$ in (S2) is
\[
             (a(z)-a(y))\Im(\overline{q(y)}q(z)).
\]
In a direction not orthogonal to either gradient this has nonzero quadratic leading term. Lemma 2 gives an unbounded inverse-distance singularity, the imaginary-kernel term being smooth. A finite-rank polarized operator would have smooth kernel there: choose a basis of the finite range made of smooth images of test functions, and extract the coefficients by pairing with smooth dual tests and using symmetry. Its kernel would be smooth even off the diagonal up to coincidence, a contradiction. This proves infinite rank also in the allowed analytic parameter directions, by smooth approximation of every finite nonsingular minor.

Here is the dimension argument including rank loss. Normalize $\ell$ on the real unit sphere in the observation dual. At any vanishing $\ell D_KF$ choose $p_1+N+2N$ direction tests of that derivative with an invertible minor in as many analytic shape directions by the infinite-rank Hessian. In base parameter times the nuisance variables times the covector sphere the zero set of those tests has, on an appropriate finite shape slice of dimension $D_1$, dimension
\[
                 D_1+(p_1+N)+(2N-1)-(p_1+3N)=D_1-1.
\]
As in the compact-cover argument for (G), use finitely many such minors covering the compact bad set at the base, taking one common slice. The sets missing the compact bounds are not being projected. On a sufficiently small slice all bad configurations satisfying the closed bounds are in the covered neighborhoods by compactness. Hence their projection has measure zero. This gives open dense avoidance of rank loss at the given bounds. Next work in that open set. At a zero of $F$ choose $2N$ independent first-derivative columns. The same slice argument gives dimension $D_1+p_1+N-2N<D_1$ and eliminates all such zeros generically. Taking the countable intersection over bounds, line tuples, polynomial degrees, charts and jet types is legitimate. In particular a common open zero sheet transverse to one of the coordinate directions is impossible: it would contain points on a tuple of the prescribed lines.

For completeness let $u_1=\Re u$. It is an analytic, nontrivial Helmholtz solution. Its regular zero set is covered by countably many connected analytic graph charts. On each the restriction of $\Im u$ is nontrivial by the preceding paragraph and hence has area-zero zero set (use the first nonzero derivative at each zero to cover it by countably many smooth curves, stratifying by order). At a singular zero of $u_1$ its first nonzero homogeneous term has some degree $l\ge2$ and is harmonic. Its derivatives of order $l-1$ span at least two independent linear forms: otherwise the symmetric coefficient tensor is supported in the tensor power of one line and a pure power of a single real linear form is not harmonic. The corresponding two order-$(l-1)$ derivatives of $u_1$ have independent gradients. The order-$l$ stratum there lies in their joint zero curve. Again a countable cover suffices. Thus the entire common zero set is $\mathcal H^2$-null. This proof does not require an unknown limiting outer wall to be regular.

## Lemma. Polynomial trace cost cannot close the gap in finitely many shrinking caps

### Statement

Fix a housing as in the preceding lemma, a positive number $d_0$, a positive integer $m$, and finite $M\ge0$, $C_0>0$. Let $A$ be any legal material contained in $K$ (its wall may coincide with the housing wall). Suppose its prescribed-plane total trace $\tau=U_A[p]|_{\partial K}$ from the exterior is supported in at most $m$ surface balls of radii $\le r$, and $\|\tau\|_{L^1(\partial K)}\le C_0 r^{-M}$. There are $r_0,c>0$ such that for $0<r<r_0$ every legal $B$ containing $\overline A$ at distance $\ge d_0$ from $\partial B$ satisfies
\[
                          \sup_{\partial B}|U_A[p]|\ge c.             \tag{N}
\]
For this statement require also that outside these balls $\partial K$ lies on $\partial A$ (a surviving web). The caps may move or merge. The conclusion is uniform for the additional polynomial displacements of $K$ in any fixed compact coefficient set inside the chart. There are no upper bounds on the outer size, curvature, genus or derivatives. In particular a sequence of exact matches of this type at shrinking radii must have trace mass growing faster than every power of $1/r$.

### Proof

Assume the contrary with $r\downarrow0$, taking a subsequence of the compact housing parameters. Transport the measures $\tau\,dS$ to a fixed base surface, including the surface Jacobian. Merge overlaps by assigning each point to just one of the covering balls. Taylor expand tests in fixed smooth coordinate charts centered at the respective sites to a fixed integral order $L>M$ (after a subsequence all sites lie in finitely many fixed charts with uniform margins). Thus there are distributions $T_r$, sums of derivatives of point evaluations of orders at most $L$, such that
\[
 |\langle\tau\,dS-T_r,f\rangle|
               \le C r^{L+1-M}\|f\|_{C^{L+1}}.                    \tag{N1}
\]
The pairing here is bilinear, with the measure transported as indicated. Distances on the varying graphs are uniformly comparable on the finite charts. No bound on the separate coefficients of $T_r$ is used.

We detail the compactness argument when sites merge. Regard $T_r$ as a functional on ambient test functions restricted to the base surface. Let $D=m(L+1)-1$ and $b_r$ be the maximum absolute value on ambient monomials through degree $D$. Then on a fixed large ball containing the convex hull of the base surface,
\[
                    |T_r f|\le C b_r\|f\|_{C^{D+1}} .               \tag{N2}
\]
Indeed, repeat each site $L+1$ times in a list $x_0,\ldots,x_D$, padding with extra repetitions if necessary. The following simplex interpolation polynomial has degree at most $D$:
\[
 f(x_0)+\sum_{j=1}^D\int_{[x_0,\ldots,x_j]}
                D_{x-x_0}\cdots D_{x-x_{j-1}}f .
\]
Here $D_b$ is the constant-direction derivative in the integration variable and simplex integration means ordinary parameter volume on the standard simplex of mass $1/j!$, using affine interpolation even for repeated sites. The error is the analogous integral over $[x_0,\ldots,x_D,x]$ with all $D+1$ directional factors. This is the Kergin interpolation identity: start with the fundamental theorem on $[x_0,x]$, and at each step subtract from an integral over $[x_0,\ldots,x_{j-1},x]$ the version with last vertex $x_j$. Integrating the derivative as that vertex moves from $x_j$ to $x$ gives the factor of its barycentric weight, precisely the Jacobian for splitting this weight into two in the enlarged simplex. This proves the formula. The error vanishes to order at least $L+1$ at each site because of the repeated factors, so all the required jets agree. The ambient coefficients of the polynomial are bounded by $C\|f\|_{C^{D+1}}$ independently of all distances. This proves (N2), initially on smooth tests, sufficient here. Test functions on the surface can be extended by a fixed tubular projection and cutoff, continuously in each fixed smooth norm.

If $b_r$ is unbounded, pass to a subsequence tending to infinity. By (N2) the divided distributions $T_r/b_r$ converge along a subsequence on smooth tests, by separability and uniform boundedness on a fixed finite-derivative norm. The limit is nonzero by the finite monomial list. It is a distribution on the surface supported on the finitely many limit sites and is therefore a finite sum of point jets. To see the latter fact directly, use a cutoff in successively smaller coordinate balls about each point on tests with all jets through the bounding derivative order zero. The corresponding norm of the cutoff product tends to zero by Taylor's formula. This identifies a functional of the finite jets. The same compactness holds without division if $b_r$ is bounded, with possibly zero limit.

The exterior total is $U_K[p]+\mathcal P_K^+\tau$ on $G_K$. For a smooth wall bounding $K$, even when it meets the material wall, its trace from outside is well defined: the field is smooth up to its own wall and admits local smooth extensions. Both physical columns obey the optical identity. For clarity, integration of $\Im(\bar U\partial_r U)$ on large spheres with FF4 yields $\|F\|_2^2/(16\pi^2)-\Im F(d)=0$ at unit frequency, by the outgoing self-flux and the plane-wave Green identity for the mixed terms. Equivalently the imaginary flux across $\partial K$ gives exactly
\[
        \Im\int_{\partial K}\bar\tau q_K\,dS+
                      \|\mathcal B_K\tau\|_2^2/(16\pi^2)=0
\]
by the true zero wall and the real-frequency flux factorization. One can use the far sphere proof if the two walls touch. The smooth kernels of the far operator and $q_K$ converge in all fixed test norms under the housing convergence. Hence in the unbounded case division by $b_r^2$ and (N1)–(N2) force the limit distribution to have zero Poisson far field. Convergence of pairings is uniform on compact sets of tests by their uniform derivative bounds and finite nets. The far operator is injective on finite-order distributions. Indeed, zero far field makes the Poisson wave zero in the exterior by Rellich and continuation. Pair it with a smooth compactly supported volume load in the open exterior. By Green reciprocity its boundary distribution pairs to zero against the conormal of the corresponding outgoing zero-trace solution. These conormals are dense in every finite smooth norm for this test: for any smooth boundary function prescribe it as the conormal of a compact collar function with zero trace. Choose successive normal derivatives at the wall by the equation so its Helmholtz load vanishes there to any prescribed finite order (the second normal derivative has unit coefficient). A finite normal Taylor polynomial times a cutoff suffices. Cut the load off in a thinner and thinner boundary layer. By choosing the vanishing order larger than the desired Sobolev order the cut loads converge in that order by the product rule. Outgoing Dirichlet regularity and trace embedding give convergence of the corresponding conormals in the desired norm. This proves injectivity and rules out $b_r\to\infty$.

There is consequently a subsequence of the true totals converging on compact subsets of the fixed limiting $G_K$ in all smooth norms to $U_K[p]+\mathcal P_K^+T$ with a finite boundary jet $T$. This follows by applying (N1)–(N2) to the separated Poisson kernels and their spatial derivatives, with the smooth transportation of the housing. The outgoing corrections are also $O(1/|x|)$ uniformly beyond one fixed sphere, by this same convergence on an enclosing annulus and the outgoing representation on that sphere.

Pick a point $x$ a small fixed distance outside the limiting housing, with distance $<d_0/4$ from a web point different from every limiting site and with limiting total nonzero. This is possible by the unit incident plane and continuation. For large indices that web point, transported to the current wall, belongs to $\partial A$. Thus $x$ is inside every corresponding $B$ by the clearance. The limiting common zero set has $\mathcal H^2$ measure zero by the preceding lemma, so $x$ can be joined to a distant point by a compact path in $G_K$ avoiding it. Indeed in any fluid ball the radial projection of the zero set onto directions from a nonzero point has zero area by countable Lipschitz restrictions. Two such points in the ball can be joined via a third point chosen off their two null cones. Chain overlapping balls in the connected exterior. Continue the path to infinity along an exterior ray where all totals have modulus at least $1/2$ by uniform decay. The compact part has a uniform positive lower bound for the true totals by convergence. Each bounded $B$ has a boundary point on this path. This contradicts the assumed trace supremum tending to zero, and proves (N).

# Physical comparison at fixed positive mouths

This part gives the additional estimates needed when a real perturbation changes the shape of a mouth. It keeps arbitrary changes in the three large resonant coefficients. A norm on velocities below refers to an ambient extension, so existence of one such extension suffices. All constants may depend on the finite array, fixed housing, chart and spectral gaps. They do not depend on the testing dimension. Use $k=1,d=e_3$. Write $\Gamma_K=\partial K$.

## Setup and notation

Use the separated outlets of the three-room construction. At site $s_j$ let the open mouth $M_j$ and its local lip have scale $r_j>0$, let $r=\max_j r_j$ and let $m$ be the number of sites. Both $m$ and a positive lower bound on pairwise site separation are fixed before the common scale is made small. No lower bound on $r_j/r$ is assumed. Use local normal charts, with identical smooth lips up to scaling and bounded smooth chart changes. More precisely one may join the horizontal plane in scaled coordinates to a vertical straight cylindrical throat by a fixed smooth curve of revolution, turning through a right angle, straight near its ends, with the entire bend within distance 2 of the origin and throat radius between $1/4$ and $1$. For example integrate a planar unit tangent whose angle goes monotonically from horizontal inward to vertical downward over arc length $1/2$, constant near both ends, and choose the final radius $1/2$. Retain at least ten scales of straight throat in the flattened coordinates. These choices fit disjoint fixed-size chart neighborhoods and disjoint channels for small scales. The lip bounds below use only uniform smooth convergence after rescaling in a fixed ball, connectedness of the local fluid and its usual nonpinching interior paths in those coordinates.

Write $\mathcal T$ for the closed measurement tube. Let $\mathcal P$ be the outgoing Dirichlet solver outside $K$, $P_j=\mathcal P\delta_{s_j}$, $U=U_A[p]$ for the physical perforated material and $\tau=\gamma U$ on $\Gamma_K$, zero off the mouths. Put
\[
 c_j=\int_{M_j}\tau\,dS,\quad U^c=U_K[p]+\sum c_j P_j.
\]
For an admissible tube field $u$ write $\mathcal L_u v$ for the projected operator $P_0 L v$ at its real zero graph, including evaluation on the current graph, as in (S), and $\mathcal R(u)=\mathcal L_u u$. Thus $D\mathcal R(u)[v]=\mathcal L_u v$. In particular $L$ alone in this notation has no mean subtraction.

Use the actual split $U|_K=\sum_i\xi_i\phi_i/m_i+v$ on the three fluid rooms, extending by zero in the material. Here $m_i=\|\gamma\phi_i\|_1$, the real modes $\phi_i$ have unit volume norm, and $v$ is orthogonal in each room to the first mode. Use the fixed-array regime of the real ground-room construction: the first eigenvalues stay near 1, the second ones are separated above 1, $\xi$ is bounded, and
\[
 \|\gamma(\phi_i/m_i)\|_1=1,\qquad
 \|(\phi_i/m_i)_-\|_{H^1}\le C,\qquad
 \|v\|_{H^1}\le C r.
 \tag{P1}
\]
Here estimates for a single chamber use zero extensions, and absolute trace mass is the surface integral of the absolute value. These bounds do not presume positivity of the total field. To see the negative-part estimate, the real exterior DtN kernel off the diagonal is bounded below by a constant and positive close to the diagonal. Taking absolute values in the real ground-state form thus raises its value by at most $C m_i^2$ (use separated positive and negative truncations and then pass in $H^1$). Orient the eigenfunction so that $a=\langle|\phi_i|,\phi_i\rangle\ge0$. The orthogonal gap and Gårding bound give $\||\phi_i|-a\phi_i\|_{H^1}\le C m_i$. Since $1-a^2\le C m_i^2$ and $\|\phi_i\|_{H^1}$ is bounded, the assertion follows. The complement bound follows by testing on the orthogonal complement, where the real diagonal form is coercive. Its remaining cross-room and radiation interactions are bounded by $C\sum |M_j|$ since the cross kernels are smooth on separated supports and the radiation kernel is smooth. One mode against a complementary test and the incident load cost at most $C r$ by the $L^2$ trace bound. These estimates imply
\[
 \|\tau\|_1\le C,\quad
 \|U-U^c\|_{C^2(\mathcal T)}\le Cr .
 \tag{P2}
\]
The second estimate uses the first inner-variable derivatives of the separated Poisson kernels. Take the fields in a closed smaller tube neighborhood with positive margins. In uses of (G) keep $c$ in its compact nonzero range.

## Lemma. Local energy at a mouth

For each $j$ the true total satisfies, in the fluid portion of a physical ball of radius $3r_j$ at the site,
\[
          \|U\|_{H^1}\le C r_j^{-3/2}.
 \tag{P3}
\]
The same estimate holds for slightly enlarged radii below 4, by retaining the stated local channel geometry.

### Proof

It suffices to estimate one real field $u$ formed by joining the mode $\phi_i/m_i$ to $\Re\mathcal P(\gamma\phi_i/m_i)$ outside. For another room its Poisson field and derivatives are bounded near the site by separation. The imaginary part for a real datum is bounded with its first derivatives there: its boundary value is zero and its conormal is $I(\gamma\phi_i/m_i)$ with $I=\Im\Lambda_K^+$ smooth. More directly, the imaginary part of the outgoing Dirichlet Green function has no pole, and is a smooth kernel up to the wall by the outgoing flux representation or local elliptic regularity. For clarity, the representation of $\Im G_K^+(x,y)$ by $1/(16\pi^2)$ times the angular inner product of the two Green far amplitudes follows by applying Green's identity outside small balls around the two arguments and then taking the radiating sphere to infinity. The far amplitudes are the total plane fields at the two arguments for directions $-\theta$ by reciprocity (apply the exterior Green formula with a plane wave). They are smooth up to the boundary with uniform derivatives for the compact direction set. Differentiating in the source normal gives the assertion for the Poisson kernel. The complementary part has an exterior $H^1$ bound on a fixed compact collar by the trace theorem and the outgoing solver applied to $\gamma v$.

Consider a lip belonging to room $i$. The joined real field has matching normal derivatives at the open mouth by its real variational eigenfunction equation, with no jump source. It vanishes on the true material. In the local fluid it solves $-\Delta u=V u$, with $V=1$ on the exterior side and $V=\lambda_i$ on the cavity side. Both are bounded and positive. Work in Euclidean scaled variables $x=s_j+r_j X$ and put $w(X)=r_j^2 u(x)$. In the scaled ball of radius 7 we have $-\Delta w=Ww$, $0\le W\le C r_j^2$.

The negative part of $w$ has uniformly bounded $L^1$ norm in that ball. On the inner side use (P1) and the $L^6$ Sobolev embedding in the fixed $K$. On the outer side even the full absolute value has bounded integral: the Poisson kernel is bounded by $C|x-y|^{-2}$ near a smooth wall, and its integral in $x$ on a ball of radius $7r_j$ is at most $Cr_j$ uniformly in the boundary point $y$. This kernel bound follows from the Green bound and rescaled boundary gradient estimates used for Lemma 2. The scaled field is bounded at a point $X_0$ a fixed scaled distance above the mouth by the same kernel estimate.

Choose a radius in $(6,7)$ with bounded integral of the negative part on the spherical fluid cap by coarea, taking a transversal cut. On the truncated fluid split $w=w_+-w_-$ as the difference of the solutions with nonnegative positive and negative cap data and zero physical boundary data. These symbols now denote solutions, not the pointwise parts. The data have $H^1$ lifts by taking parts of $w$. Positivity follows from the first Dirichlet eigenvalue of the containing ball exceeding $\sup W$. The negative-data solution is uniformly bounded on the ball of radius $5.8$ by comparison with the solution in the whole cutting ball for constant potential $\sup W$ and its same cap data extended by zero. Indeed the latter solution is nonnegative, dominates on the boundary and is a supersolution. Its Poisson kernel on the smaller ball is uniformly bounded, by the fixed-radius range and the gap to the first eigenvalue (equivalently perturb the Laplace resolvent at zero and apply boundary regularity away from the pole). The traces on the spherical cut admit the zero extension by the local zero-wall lift. Thus $w_+(X_0)$ is bounded. Interior Harnack for nonnegative solutions with bounded zeroth-order term gives a uniform bound on compact subsets away from the physical boundary in the ball of radius $5.5$. Uniform chains follow from the fixed scaled lip and throat and smooth convergence.

Here is a justification of the bound up to the material surface. On finitely many fixed-size normal charts in the smaller ball put $\varphi=d^2\chi(y)\zeta(d)$, where $d$ is distance into the fluid, $\zeta$ equals one near zero and cuts off a short distance inside the chart, and $\chi$ is a smooth nonnegative tangential bump. One may take $\exp(-1/(1-|y|^2))$ on a rescaled disk, zero outside. On all the parallel metrics $\Delta_{\rm tan}\chi\ge-C\chi$ uniformly: at the edge the positive squared-gradient term of the exponent dominates the derivatives of order two of the exponent and the bounded metric terms. In the thin inner strip $\Delta\varphi\ge\chi$ since $\Delta d$ is bounded, and all adverse terms of $(\Delta+W)\varphi$ are supported at a positive distance from the wall. Testing with $\varphi$ gives $\int w_+(\Delta+W)\varphi=0$; both traces vanish there. Hence the integral of $w_+$ in each smaller wall chart is uniformly bounded, using the interior bound in the adverse region. Covering gives a uniform $L^1$ bound up to the wall through radius 5. Extending $w_+$ by zero into the solid yields $\Delta w_++Cw_+\ge0$ locally in distributions for $C\ge\sup W$: the outward derivative at the zero wall is nonpositive. This follows also by testing with a nonnegative test times $\min(w_+/\epsilon,1)$ and passing to the limit. The mean-value inequality for the subharmonic function $e^{\sqrt C t}w_+(X)$ in one extra variable gives a uniform sup bound through radius $4.7$. The negative-data solution already has that bound. Testing the equation with a squared cutoff times $w$ gives a uniform scaled $H^1$ bound through radius 4. Undoing the scaling proves (P3).

## Proposition. A fixed-width reverse bound for physical real controls

### Statement

Fix the generic analytic housing with (W), a finite separated array, compact admissible tube-field parameters and a finite web subspace as there. Let $X$ be a smooth ambient velocity supported strictly inside the measurement tube's inner leaf. Write $X=X_w+X_b$. The first term extends one of the web normal velocities $v$ on $\partial K$ in a fixed collar disjoint from the sites and their channels, without touching the rooms. The cost constants for this extension may depend on the array and chosen finite space. Take $X_b$ to vanish near $\partial K$ except in the balls of radii $3r_j$ at the sites. It may act on arbitrary interior walls, the throat and the lip, and need not be tangent to $\partial K$. Use
\[
 \mathcal E(X_b)=
 \||DX_b| (|\nabla U|+|U|)\|_{L^2(G_A)},\qquad
 H_r(X_b)=r^{3/2}\mathcal E(X_b).
\]
The quantity uses the actual interior field, including resonant amplification. For the outgoing Eulerian derivative $V_X$ with inner datum $-q_A X\cdot\nu_A$, there are complex numbers $z_j$ (unrestricted in size) such that
\[
 \|\mathcal R(U)+\mathcal L_U V_X\|_2
 \ge(\beta-C r)(1+|z|^2+|\mathbf v|^2)^{1/2}
                  -C r(1+H_r(X_b)).                             \tag{P4}
\]
Here $\beta$ is from (W), with a harmless sign change of $v$. Constants stay bounded for sufficiently small scales in the fixed-array regime. In particular, at one sufficiently small **positive** scale the linearization at the center cannot undo the full residual even if all deep and lip velocities with $H_r\le L_0$ and arbitrary coefficients in the chosen web subspace are allowed, for any $L_0<\infty$ fixed before the scale. This estimate uses the full pressure, not the simplified three-column derivative. For $X_b$ on lips alone, a sufficient budget by (P3) is
\[
   \sum_j (r/r_j)^3\,\|DX_b\|_{L^\infty(B(s_j,3r_j))}^2\le C_0 .
\]
In particular the test includes changes of order the mouth size at the largest lips. For fields inside room $i$ away from the mouths, $\|DX_b\|_\infty\le C_0 m_i r^{-3/2}$ suffices by (P1) and bounded ground-state energy. This includes the physical $m_i^2$ detuning directions. No claim is made that each large tangent can be followed for unit time without leaving the tube regime.

### Proof

Truncate outside on a fixed sphere with the true outgoing DtN for the scattered field. Pull back the physical problem for $A$ under $I+sX$. The radiation operator and incident forcing on that sphere are fixed. The bilinear volume perturbation for the material derivative $\dot U$ is the negative of
\[
 \int\left[
  ((\operatorname{div}X)I-DX-DX^t)\nabla U\cdot\nabla \overline\psi
             -(\operatorname{div}X)U\overline\psi\right].
\]
The form is used complex linearly in $U$, antilinearly in the test. The inverse is differentiable by the fixed-domain resolvent identity. Its Eulerian derivative $\dot U-X\cdot\nabla U$ has the asserted inner trace and is outgoing. On the measurement tube it is $\dot U$. This device permits movement of an actual rim without differentiating a moving characteristic function on $\partial K$.

Split the displayed load between the exterior of $K$ and the rooms, on the original fixed domains. The part for $X_w$ in the exterior has norm $\le C|\mathbf v|$ on $H^1$, by separation from the sites and the bounded total variation in (P2). Indeed the Green kernel and derivatives extend smoothly up to the web on that support, apart from its sources. The part for $X_b$ has norm $\le C\mathcal E(X_b)$. Let $D_X$ solve the exterior variational problem of $K$ for its part of the load with zero trace on $\partial K$. By the fixed inverse,
\[
    \|D_X\|_{H^1(\text{truncated exterior})}
           \le C(\mathcal E(X_b)+|\mathbf v|).
\]
The exterior material derivative is $D_X+\mathcal P\gamma\dot w$, where $\dot w$ denotes the material derivative inside the rooms. In the interior equation the remaining exterior forcing is a bounded functional of the trace: apply the exterior load minus the exterior form of $D_X$ to any bounded $H^1$ lift of the test trace. Its value is lift independent by the zero-trace equation. This gives a total right hand side bounded by $C(\mathcal E(X_b)+|\mathbf v|)$ in the dual of the room $H^1$ space, using a fixed lift for $K$. All these identities follow by testing the pulled-back global equation with matched traces. One may extend room functions by zero through the material and glue by the fixed Lipschitz interface $\partial K$. On the actual smooth material the common trace vanishes.

Split $\dot w=\sum\dot\xi_i\phi_i/m_i+\dot v$ in the **original** mode basis. Coercivity on the complement, as in (P1), gives
\[
   \|\dot v\|_{H^1(K)}\le C(\mathcal E(X_b)+|\mathbf v|+r|\dot\xi|).
\]
In particular no inverse bound on the three $\dot\xi_i$ is needed. The trace bound $H^1(K)\to L^4(\partial K)$ and total mouth area $O(r^2)$ show
\[
 \|\gamma\dot v\|_1\le C(H_r+r^{3/2}|\mathbf v|+r^{5/2}|\dot\xi|).
 \tag{P5}
\]
The trace on $\partial K$ outside the openings is zero for the **material** derivative. Thus $\mathcal P\gamma\dot w$ is a sum of kernels $P_j$ with coefficients $\int_{M_j}\gamma\dot w$ plus an error in $C^2(\mathcal T)$ bounded by $Cr(|\dot\xi|+\|\gamma\dot v\|_1)$.

For the exterior load of $X_b$ use the Dirichlet Green representation of $D_{X_b}$. Only the lip balls contribute. The value of the Green kernel as a function of the source variable at $s_j$ is zero, its gradient there is $P_j\nu_K(s_j)$, and the next derivatives, including any needed two derivatives of the distant observation variable, are uniformly bounded. Therefore
\[
  \left\|D_{X_b}-\sum d_j P_j\right\|_{C^2(\mathcal T)}
     \le C r H_r,\qquad
  |d|\le C H_r .
\]
Indeed the integrated absolute load coefficients are bounded by $C r^{3/2}\mathcal E(X_b)$ by the volume of the balls. Take $d_j$ to be the integral over the exterior part of the ball of the coefficient of the gradient test dotted with $\nu_K(s_j)$, using the signed differentiated load. The representation follows from Green reciprocity by smooth approximation of the load coefficients in $L^2$, with no conjugation of the outgoing kernel. For $X_w$ the same fixed exterior problem gives on the tube exactly $D_{X_w}=-\mathcal P(v\,\partial_{\nu_K}U)$. To see this, subtract $X_w\cdot\nabla U$ from $D_{X_w}$ in the exterior: the differentiated volume terms cancel, the field is outgoing and the only boundary value is the displayed one on the separated web. The conormal there differs from $q_{U^c}$ by $O(r)$ by the separated Poisson kernel on those supports. The corresponding replacement costs $Cr|\mathbf v|$.

Put $z_j=c_j+d_j+\int_{M_j}\gamma\dot w$. Summing over the mouths of each chamber recovers $\dot\xi_i$ times $\int\gamma\phi_i/m_i=1+O(r)$, since the negative part in (P1) has $L^1$ trace $O(r)$ on the mouths. Consequently (P5) and the bounds on $d,c$ give, after absorption for small $r$,
\[
          |\dot\xi|\le C(1+|z|+H_r+|\mathbf v|).
\]
Adding the estimates gives on the tube
\[
 \|U+V_X-(U_K[p]+\sum z_jP_j-\mathcal P(v q_{U^c}))\|_{C^2}
     \le Cr(1+|z|+|\mathbf v|+H_r).
\]
Finally the zero graphs for $U,U^c$ and their $b$ values differ by $O(r)$ by (P2), the positive fibre derivative and bounded second derivatives. Applied to the model field of $C^1$ norm $O(1+|z|+|\mathbf v|)$, this changes the projected $L^2$ trace by $O(r)(1+|z|+|\mathbf v|)$. Use (W) and absorb dimensional constants in $C$. This proves (P4).

## Stronger physical bound for motions on the scale of a macroscopic velocity

### Statement

Use (J), and choose $c_j=\xi_i p_{ij}^0$ for each mouth of chamber $i$, where $p_{ij}^0=\int_{M_j}\gamma\phi_i/m_i$ is a real signed share. Assume that the shares are bounded below by a fixed positive number and that each $|\xi_i|$ is bounded above and away from zero. These conditions hold at the calibrated fixed arrays for sufficiently small positive widths. This change of $c$ preserves (P2) by (P1). Keep $X_w$ as in (P4), with **arbitrary** coefficients. Allow the rest to be a sum of the following fields:
* $X_\mathrm{int}$ vanishes near the housing boundary and acts in the rooms, with $\mathcal E(X_\mathrm{int})\le L_0 r^{-3/2}$.
* $X_j$ is supported within the ball of radius $3 r_j$ at $s_j$ and satisfies
\[
       \|DX_j\|_\infty\le L_0 r^{-1}(r_j/r)^{3/2}.
\]
Here $L_0$ is arbitrary but fixed before the final scale. There is no tangency constraint at the mouth. At a largest lip the velocity can now have order one rather than order $r$. The conclusion, for suitable complex $z$ and real $p$, is
\[
 \|\mathcal R(U)+\mathcal L_U V_X\|_2
   \ge (\beta-C_{L_0} r)(1+|z|^2+|\mathbf v|^2+\sum|p_j|^2)^{1/2},
                                                               \tag{P6}
\]
where $\beta$ is from (J). In particular the real linear correction cannot work in this larger budget at small positive widths. The extra factor $1/r$ in the allowed gradients makes (P4) alone insufficient.

### Proof

Repeat the material derivative equation from (P4). Split the lip loads linearly using the unperturbed total near lip $j$. Its singular part is $\xi_i u_i$, where $u_i$ is the joined **real** mode in the proof of (P3). The remainder has $H^1$ norm bounded by a constant there, as shown in that proof. Write the corresponding leading load as $\xi_i$ times a real load. The latter has $L^2$ coefficient norm $O(r^{-5/2})$ by (P3) and $L^1$ coefficient norm $O(1/r)$ by volume. The remainder load has $L^2$ coefficient norm $O(1/r)$ globally and $L^1$ norm $O(r^{1/2})$. Interior loads from $X_{\rm int}$ are bounded by $C r^{-3/2}$ in the dual energy norm. Constants below may depend on $L_0$.

On the tube the exterior part of each leading lip load therefore produces
\[
      \xi_i (d_j P_j+\partial_{s_j,b_j} P_j) + O_{C^2}(r),
        \qquad d_j\in\mathbb R,\quad |d_j|\le C/r,\quad
        b_j\in T_{s_j}\Gamma_K\ {\rm real},\quad |b_j|\le C .
\]
To see this, expand the value and gradient of the Dirichlet Green kernel in the source variable to first order, using the $L^1$ bound for the second-order Taylor remainder. The value is zero at the site and the gradient is its normal times $P_j$. The tangential-tangential Hessian is a real curvature tensor times $P_j$ by differentiating the zero boundary value twice. The mixed entries are tangential derivatives of $P_j$ because the derivative of the unit normal is tangential. The normal-normal entry follows from the Helmholtz equation and the zero trace. This proves the real first-moment structure. The exterior part of the remainder load may be written as a complex monopole coefficient of size $O(r^{1/2})$ at each site plus error $O_{C^2}(r^{3/2})$. The web contribution is still $-\mathcal P(v q_{U^c})$ up to $O_{C^2}(r|\mathbf v|)$.

We claim that the differentiated complement admits the decomposition
\[
 \dot v=\sum_i\xi_i b_i^{\rm room}+v_{\rm err},\quad
 \|b_i^{\rm room}\|_{H^1}\le C r^{-5/2},\qquad
 \|v_{\rm err}\|_{H^1}\le C(r^{-3/2}+|\mathbf v|+r^{3/2}|\dot\xi|).
 \tag{P7}
\]
Here $b_i^{\rm room}$ is real, supported in room $i$ and orthogonal to its mode. In the exterior elimination use as test lift the **incoming** solution $\mathcal P^- \gamma\psi$ of the trace of the interior test. It kills the exterior form with $D_X$ in the first slot by adjointness and zero trace of $D_X$ on $\Gamma_K$. For a real complementary test in a given room, the imaginary part of this lift on the entire lip region is $O_{C^1}(r^{3/2}\|\psi\|_{H^1})$ by the smooth imaginary Poisson kernel and the $L^4$ trace bound. The complete lift has this bound near lips of different rooms by separation. Thus each leading exterior load, after its coefficient $\xi_i$ is factored out, acts as a real load on its own room up to an error $O(r^{1/2})$ in dual norm, including its actions on other rooms. This uses the $L^1$ load bound, with complex tests obtained by antilinear extension. On its own room the real load is bounded by $C r^{-5/2}$ by the $H^1$ bound of the lift. Interior parts of the same leading loads are already real and diagonal in this sense. Apply the bounded inverse of the real diagonal complementary form to the real leading loads. The difference from the full complementary inverse costs $O(r^3)$ in operator norm by two $L^4$ trace bounds on the cross and radiation terms. Similarly the main-to-complement coupling is $O(r^{3/2})$. The remaining loads have the bounds given above, proving (P7).

It follows that the real signed measures
\[
 T_i=\gamma\phi_i/m_i,\qquad B_i=\gamma b_i^{\rm room}
\]
on the mouths of group $i$ (densities relative to area) have variations at most $1,C/r$, respectively, and the complex error trace has variation at most $C(1+r^{3/2}|\mathbf v|+r^3|\dot\xi|)$. The material trace derivative is
$\sum(\dot\xi_i T_i+\xi_i B_i)+\gamma v_{\rm err}$.
Let $z_j$ be the **total** monopole coefficient obtained by integrating $\tau$ plus this derivative on $M_j$ and adding the two exterior load coefficients (the leading one includes $\xi_i$). The web term is kept separately. Summing in a group, put
\[
   l_i=-(\int B_i+\sum_{j\in i} d_j)/\int T_i \in\mathbb R,\qquad
   \widehat\xi_i=\dot\xi_i-l_i\xi_i .
\]
The denominators approach one, $|l_i|\le C/r$, and the sum identity implies
\[
 |\widehat\xi|\le C(1+|z|+r^{3/2}|\mathbf v|+r^3|\dot\xi|).
\]
Substitute $\dot\xi_i=\widehat\xi_i+l_i\xi_i$ and absorb the last small term. Thus the residual trace after removing $\sum_i\xi_i(l_i T_i+B_i)$ from the material derivative has variation at most $C(1+|z|+|\mathbf v|)$.

Taylor expand the Poisson response of the removed real profiles to first order in tangential geodesic coordinates around each site. Their $O(1/r)$ variation costs $O(r)$ in the second-order remainder. The first moments are bounded real tangent vectors multiplied by $\xi_i$. Together with the exterior $b_j$ term they can be written $c_j p_j$ with $p_j$ real because $c_j=\xi_i p_{ij}^0$ and $p_{ij}^0$ is real and bounded below. For the remaining trace only the zeroth moments are needed. We have proved
\[
 \left\|U+V_X-\left(U_K[p]+\sum_j(z_j P_j+c_j\partial_{s_j,p_j}P_j)
                       -\mathcal P(v q_{U^c})\right)\right\|_{C^2(\mathcal T)}
           \le C r(1+|z|+|\mathbf v|).
\]
Finish by comparing graph evaluations as in (P4) and applying (J). The size of $\dot\xi$ itself was never assumed bounded. This calculation is about the derivative at the selected genuine center, not an assumed continuation of the tuning roots.

# Realizing finite data and testing the entire compact family

## Lemma. One strictly positive aperture scale for a whole finite observation ball

### Statement

Use the non-spherical reference, a transfer surface at inward distance $\delta/2$, and a generic analytic housing $K$ within a small normal distance $<\delta/8$ of the parallel at distance $\delta$. Take all margins small enough for (J). Put $Y=L^2_0(\Sigma;\mathbb R)$ and fix any finite-dimensional subspace $F\subset Y$ **before** choosing the outlets. Fix any tolerance $\kappa>0$ sufficiently small for the $C^2(\mathcal T)$ tube conditions. There is a single finite layout (including short separated intervals for the three pair separations), a single positive common width scale and a compact family of physical three-room geometries at that scale in the tube tolerances. In this family
\[
              \Pi_F\mathcal R(U_A)
\]
takes every value in a neighborhood of zero in $F$. In particular an actual center $A_0$ can be picked with these finite rows exactly zero. At this center the full real graph residual satisfies $\|\mathcal R(U_{A_0})\|_2\le(8/7)|\Sigma|^{1/2}\kappa$ if the field error in the tube is at most $\kappa$. The array and the threshold on its common positive scale may depend on $F$ and $\kappa$. The compact family does not have to be a box. No assertion of a differentiable selection of the roots is made.

### Proof

**Virtual fields.** Put $u(t)=U_K[p]+\mathcal P_K^+t$ and $t_*=U_*|_{\partial K}$. These are auxiliary boundary problems with the given incident plane kept fixed. For complex smooth $t$ the flux constraint is
\[
 Q(t)=\Im\int_{\partial K}\bar t q_K\,dS+
       \|\mathcal B t\|_2^2/(16\pi^2)=0 ,
\]
where $\mathcal B$ is the outgoing Dirichlet far operator for $K$. Green's identity in the intervening fluid gives $Q(t)=\Im\int_\Sigma\bar u(t)\partial_{\nu_0}u(t)$. At $t_*$ the latter trace is zero (the value of $u$, not its normal derivative). Thus for an increment $h$ write $b_h=\Im(\bar e\,\mathcal P_K^+h)|_\Sigma$. The derivative of $(Q,\Pi_F\mathcal R)$ at that point is
\[
          h\mapsto(-\langle |q_0|,b_h\rangle,\Pi_F b_h).
\]
The traces $\mathcal P_K^+h$ are dense in complex $L^2(\Sigma)$ by Lemma 1, and smooth inputs suffice. The displayed real map is onto: a relation would give a multiple of the strictly positive $|q_0|$ plus a zero-mean function in $F$ equal to zero. Integration and then linear independence eliminate it. Pick a finite-dimensional real right inverse with smooth inputs and apply the ordinary finite-dimensional inverse function theorem on its range. This gives a smooth family $t(y)$ on a small closed ball about zero in $F$, giving $(Q,\Pi_F\mathcal R)=(0,y)$, with $t(0)=t_*$. Use strict tube error $<\kappa/4$ and preserve independence of the real and imaginary parts by shrinking the ball. Both properties hold at $t_*$, the latter by the two-point test after small perturbation of the inward parallel.

**Uniform realization with auxiliary real equations.** Here are details of the finite-parameter degree step, using the three-room construction of R1040 (complete packet D1099) and the joint-degree idea of 72-FQC3. The ingredients used are spelled out so the order of the parameters can be checked. For the three cubic roots of unity $\omega_i$ choose a fixed real smooth $h_0$ larger than $1+\sup|t|$ outside the real two-dimensional span at $y=0$ and keep the ball so small this independence persists. Use $w_i=h_0+(2/3)\Re(\bar\omega_i t)$, $a_i=\int w_i$, $\rho_i=w_i\,dS/a_i$ and $z_i^*=a_i\omega_i$. These three positive probabilities are independent and $t\,dS=\sum z_i^*\rho_i$. With $g_i=\int q_K\,d\rho_i$ and $G_{il}=\langle\mathcal B\rho_i,\mathcal B\rho_l\rangle/(16\pi^2)$ the matrix $G$ is real positive definite. Indeed the polarized exterior flux gives $\Im\Lambda^+=\mathcal B^*\mathcal B/(16\pi^2)$ with a real symmetric kernel. Zero far field of a smooth density forces zero trace by uniqueness. Hence there is a common positive lower eigenvalue bound. With the star on the vector denoting the label and the dagger conjugate transpose, $Q=0$ gives $\Im[(z^*)^\dagger(g+iG z^*)]=0$. A continuous real symmetric $T_0$ can therefore send $z^*$ to $g+iGz^*$: prescribe the two real images on the independent real and imaginary parts, whose cross entries agree by that equation, and use zero complementary diagonal. Set $n_i=1/a_i$, $T=T_0-Lnn^t$ so that $Tz^*=g+iGz^*$.

Approximate the three probabilities on one sufficiently fine partition with distinct sites in each cell. All weights are continuous and strictly positive uniformly on the parameter ball for this partition. Reserve a small mass $\eta'>0$ for each of two additional sites per room, multiplying old masses by $1-2\eta'$. Use three disjoint neighborhoods away from the old sites. One paired site is fixed in each, the other moves on a short arc with positive distance parameter. Denote the atomic measures by $\nu_i$. Their load $g_\nu$, Gram matrix $G_\nu$ and separated Poisson fields approximate those of $\rho_i$ uniformly over all three distance parameters in all the fixed norms needed, by compact smooth kernels. No DtN kernel approximation across the diagonal is used.

For each pair prescribe $-\int R\,d\nu_i d\nu_l=T_{il}$ using the real exterior kernel $R=\Re\Lambda_K^+$. Only the selected pair term can diverge at its own zero-distance face, with sign negative by Lemma 2. Choose $L$ large after the partition and $\eta'$ so the difference is positive at each upper distance face, then take a positive lower distance face with negative difference uniformly. Use the fixed intervals henceforth. At any simultaneous zero the three-mode equation has leading matrix $T-iG_\nu$ and right side $g_\nu$. Independently of $L$, $|(T-iG_\nu)x|\ge\lambda_{\min}(G_\nu)|x|$ by imaginary parts. Thus its solution differs from $z^*$ by at most
\[
 \lambda_{\min}(G_\nu)^{-1}
   (|g_\nu-g|+\|G_\nu-G\|\,|z^*|).
\]
Consequently all three main amplitudes are bounded and bounded away from zero, and the tube errors from this approximation can be made arbitrarily small **before** choosing $L$.

Join the three balls to the assigned sites by disjoint normal-ended arcs in the housing, with one tube per site. Paths exist by detouring around balls inside their disjoint collars. Finite embedded arcs can be made disjoint by transversality in dimension three. Paired endpoints can be transported over the compact intervals by smooth diffeomorphisms in their respective neighborhoods (use a vector field on the arc with cutoff away from the fixed endpoint). Use the scaled lips of (P3) in fixed local charts, smoothly interpolating to disjoint channels. The family is uniformly separated for each fixed layout. Use independent relative widths per room on its closed simplex, scaled by one common $\varepsilon>0$, and independent small offsets of ball radii about $\pi$. At each ball one can use a tube with a smooth flare into the ball including the ball, in local normal coordinates, keeping distinct junctions disjoint. All nonzero-width walls are smooth embedded and one-sided. The remnant material remains connected: remove the disjoint balls first, then each tubular handle meeting boundary disks; paths through a handle are detoured along its connected lateral collar on the material side, unchanged by smoothing. The first tube from a ball joins its sphere to the punctured housing wall, and subsequent tubes add handles to a connected wall. All rooms communicate with the connected exterior.

On each room use the real form and $L^2$ mass of the ground-room construction, with zero extension inside $K$. The fixed Gårding inequality follows from the positive principal symbol of $-\Re\Lambda^+$ and compact trace into $L^2$ (or comparison with the exterior Laplace map). The two lowest levels converge to the ball levels uniformly as the widths shrink. In detail, bounded energy and mass give bounded $H^1(K)$ norm. A weak limit is supported in the limiting closed ball, since tubes collapse to arcs; its trace on $\partial K$ is zero. Bulk energy is lower semicontinuous, the first-order boundary term is lower semicontinuous up to compact trace terms (compare with the nonnegative negative exterior Laplace form). Smooth interior tests give the upper inequalities and compactness gives the lower inequalities by min–max. For fixed small widths the same variational argument gives continuity through simplex faces: surviving pieces move by diffeomorphisms tending to identity, extra vanishing channels leave only zero-volume arcs, and functions on the surviving room are admissible after zero extension into newly opened channels. The junctions here are chosen by smooth enlargement of the balls, with disjoint neighborhoods. Recovery is by transporting the surviving channels and ball, then using this inclusion. The compact trace gives continuity of simple first mode absolute trace shares. Its total absolute trace mass $m_i$ cannot vanish, since variation at a surviving mouth would then force zero Cauchy data there. One mouth per room always survives.

Include as equations the differences of the absolute trace shares from the prescribed positive weights (in the sum-zero hyperplane) and the three offsets $\lambda_i-1-T_{ii}m_i^2$. The first set has the simplex face condition, since a zero width has zero share. The second set has positive and negative lower and upper face signs for small $\varepsilon$ because of the ball levels and uniform $m_i\to0$. These equations and the distance equations form a square system $D(y,u)=0$ in the physical parameters $u$. By the face signs, straight homotopy to centered simplex coordinates and signed centered interval coordinates has no boundary zero and gives degree $\pm1$ for each $y$. In particular the zero set is a compact subset of the interior at fixed sufficiently small positive $\varepsilon$. All widths there have a common strictly positive lower bound depending on this selected $\varepsilon$ and layout.

On this zero set the full scaled equations are the actual variational matching of the room field to $U_K+\mathcal P\tau$. To check the size estimates in (P1), the diagonal real mode terms are exactly $T_{ii}$, the other real entries are $-\int R\,d\sigma_i d\sigma_l$ with $\sigma_i=\gamma\phi_i\,dS/m_i$, and the imaginary matrix is $-iG_\sigma$. The right side on the principal modes is $g_\sigma$. Here $\gamma$ denotes trace and each mode is oriented as in (P1). The negative-mass argument of (P1) makes the signed shares differ from the absolute ones by $O(r)$, so each smooth kernel integral differs from the corresponding atomic integral by $O_{\rm layout}(r)$; the real cross terms have separated supports. The complementary block is uniformly invertible by its gap and its $O(r^2)$ interaction bound. The two mixed blocks and complementary load have norms $O(r)$ by the trace bounds in (P1). Eliminating the complement changes the principal matrix and right hand side by $O(r^2)$. Thus after choosing the common positive scale small the true coefficients have all asserted bounds, the signed shares are bounded below, (P1) holds, and the separated fields differ from the leading model by $O_{\rm layout}(r)$ in the tube. These estimates prove uniform approximation on $D=0$, without separate continuous choices of tuning roots. The constants in (J) can be fixed **before** this last scale choice: the allowed sites lie in compact separated sets, all the leading coefficients stay in compact annuli, and one can impose a closed tube tolerance strictly inside the open chart with a strict margin. Take these closed bounds with slack.

**Actual finite ball.** Let $Y_0$ be the parameter ball of radius $a_0>0$ above. Take the approximations fine enough that on $D=0$ the actual projected data differ from $y$ by $<a_0/4$ and the tube error is $<\kappa$ with slack. To use degree on the product, extend the output continuously off this compact zero set by blending it with $y$ using a continuous cutoff supported in an interior neighborhood where the physical fields and graphs are regular. For each target $b$ with $|b|\le a_0/2$, the homotopy from the extended output minus $b$ to $y-b$ leaves the joint system nonzero on the boundary. On the physical-parameter boundary $D$ prevents zero and on the parameter-ball boundary at $D=0$ the approximation prevents zero. Now homotope $D$ to the signed coordinates as above. The product degree is nonzero. At the resulting joint zero the field is physical. Compactness of the projections of the tuned zero set gives the family claimed. This proof freezes the layout and scale after the **one** chosen $F$; it does not establish (4).

# Retaining active real corrections on the chosen physical box

## Lemma. Regular calibration for a prescribed finite block

### Statement

In the preceding finite realization one can achieve a center at zero of the prescribed finite block where the derivative onto that block is surjective by real shape motions supported in a web disk. A small perturbation is made as part of the initial selection, before freezing the center for the infinite sequence of tests. It may be carried out by one additional finite spherical-polynomial displacement in the analytic housing chart, transported into a collar. Strict margins, including a positive lower bound for the residual and the linear separation bound on any preselected bounded family of the ambient velocities of (P6), persist with arbitrarily small loss.

### Proof

Use the compact set of physical geometries at the auxiliary degree zeros $D=0$. Every width here is positive with a uniform positive lower bound at the fixed scale. A common open disk of the housing web remains untouched by the finite set of mouth neighborhoods: take these sufficiently small at the layout step (the moving points follow finitely many short arcs). A smaller disk has a material collar disjoint from all other wall pieces uniformly. Families on the positive parameter interior are smooth in their physical parameters by construction. Perturb all members simultaneously by one ambient deformation of the housing supported in its collar. Use the original auxiliary equations $D$ as parameter equations even after this step. They are no longer claims of exact retuning of new modes. One needs only continuity of the true field in the deformation to keep the strict approximation on that compact set and the degree on the product.

Fix a true configuration in this set and a nonzero row $\lambda\in F$. The graph $\Gamma$ and material $A$ are smooth and separated. Write $J$ for the graph area factor, $q$ for the actual inner pressure, $\mu=(1-ib)\bar e$ as before. Since $\lambda$ has zero mean, its observation of a derivative is
\[
     \int_\Sigma\lambda\Im(\mu V_X)\,dS
          =\Re\int_{\Gamma} f V_X\,dS,\qquad
                   f=-i\lambda\mu/J
\]
with the understood transport. Use a bilinear outgoing Green single layer $W$ of $A$ on $\Gamma$ with this density. Its conormal $P$ on the inner wall is smooth. Hence stationarity on all real speeds on the disk gives $\Re(Pq)=0$ there. On a subdisk with $q\ne0$, $P=i a\bar q$ with smooth real $a$.

In this application the sources of the adjoint are on a whole closed surface, so an argument from isolated poles cannot exclude constant $a$. Instead suppose it is constant on some subdisk. Zero Cauchy continuation gives $W=i a\bar U$ throughout the connected shell, where $U=U_A[p]$. In fact the shell is connected by the collar argument in Lemma 1. The single layer is continuous through the graph, outgoing outside. Its interior-minus-exterior normal jump gives
\[
               f=i a(\partial_{\nu_\Gamma}\bar U
                              -\Lambda_\Gamma^+\bar U|_\Gamma).
\]
Multiplying by $i e$, taking real parts and integrating on the graph gives
\[
       0=\int_\Sigma\lambda
       =-a\int_{\Gamma}\Re\left[e(\partial_{\nu_\Gamma}\bar U
                                  -\Lambda_\Gamma^+\bar U|_\Gamma)\right].
\]
The last integral is strictly positive for the sufficiently small tube tolerance in the construction. Indeed the first term converges uniformly after pullback to $|q_0|$, and the graph trace of $U$ tends to zero in $H^1$ with the $C^2$ tube error. The exterior Dirichlet-to-Neumann maps are uniformly bounded $H^{1/2}\to H^{-1/2}$ for these graphs by truncated variational pullback, and the transported $e$ has bounded $H^{1/2}$ norm. This only needs an integrated estimate. Thus $a=0$, which would give $f=0$ and $\lambda=0$. No such subdisk exists.

As in (S2), the row Hessian for real shape motions on the open disk now has infinite rank. For clarity, differentiating the outer graph evaluation contributes the first trace projection of the second field plus products involving the first fields and their first spatial derivatives at the graph. The latter have smooth kernels on the inner disk product, even for an $L^2$ row, by positive separation. The second field from disjoint speeds has precisely the kernel (S2), now with $P=\partial_\nu W$, $q=q_A$ and $\Lambda_A^+$. Both the phase of $q$ and $a$ are nonconstant on every smaller disk where $q\ne0$. The same quadratic coefficient and inverse-distance singularity apply. Smooth changes of chart contribute only diagonal terms or smooth kernels. In particular for a fixed linear extension of a supported graph displacement in a collar, disjoint disk supports can be given disjoint ambient supports; composition with an affine base normal graph gives exactly the normal factors in (S2).

For the common perturbation use displacement at the base parallel, extended with a fixed transverse cutoff so the same web change is made for all members. Use a tubular coordinate chart of the base parallel including the current housing graph. On the selected disk the derivative in these coordinates realizes all normal speeds supported there, up to a strictly positive multiplier. The second derivative in these chart directions gives the Hessian just tested, up to local terms. Approximation by finite spherical polynomials in the smooth topology again preserves each finite rank witness, now at fixed positive widths. For the entire compact parameter set including unit rows of $F$, if a row derivative on the disk does not vanish, it stays nonzero on a neighborhood. At the remaining points, use the Hessian argument on **disk-supported test directions** and vary the housing in polynomial directions. More explicitly, allow the disk tests as auxiliary smooth graph increments in the same coordinates. At a stationary point differentiate the derivative on a finite number of such tests in the polynomial directions. The mixed matrix has as large a nonsingular minor as desired. The test directions remain supported on the web for nearby perturbations. Taking more tests than the dimension of all physical parameters plus the unit row sphere, the finite-slice argument in the jet lemma eliminates stationarity on the entire compact set by an arbitrarily small single polynomial perturbation. One may work on open neighborhoods of the compact set in the finite parameter charts. No differentiability of the auxiliary tuning equations or their zero sets is needed. If $F=0$ no rank assertion is needed.

Choose this perturbation small enough to retain all strict physical tolerances. The compact-set product degree argument therefore still gives a zero of the prescribed block. For the estimate (P6), compare responses using the original velocities transported by the ambient map. At fixed scale and for speeds in a bounded $C^2$ ball, the changes of the differentiated physical residuals tend to zero uniformly over the compact parameter set. This follows by differentiating the truncated variational form on each of finitely many fixed charts, using convergence of coefficients and first derivatives in operator norm, then the separated interior estimates on the tube. It applies to any fixed bounded-budget velocity system selected before perturbation. The full gap is also stable by forward continuity. This argument does not transfer an unbounded velocity family by continuity, nor does it assert that the surrogate atomic coefficients of a deformed body still solve the old finite system.

# Enlarging the budget on the very same center

This test drops both the smallness assumption relative to the point-profile margin and the velocity restrictions of (P6). It varies the system of controls while keeping the calibrated center fixed. Its conclusion is a lack of robustness and does not preclude a specially chosen successful box.

## Lemma. The two gaps for generically chosen compact normal boxes

### Statement

Fix **any** genuinely smooth physical center with the tube and graph margins above and $\mathcal R(U_A)\ne0$. In particular one can keep the center solving the prescribed finite observations exactly. Take normal graph coordinates on this center and absorb the radii into the directions $w_j$, with $x_j\in[-1,1]$. Use the space of all sequences with
\[
                 p_m(w)=\sum_j\|w_j\|_{C^m}<\infty
                          \quad\text{for every }m .
\]
Restrict to the open set where the whole box of graphs lies in a strict normal chart, with positive clearance, tube and graph margins, connected legal materials and a positive initial-to-current normal dot product. The housing need not be preserved. Given **any** one such budget, arbitrarily close in these seminorms there are budgets satisfying both
\[
 \min_x \|\mathcal R(U_{A(x)})\|_2>0,\qquad
 \min_x \|\mathcal R(U_A)+D\mathcal R_A[\textstyle\sum x_j w_j]\|_2>0 .
 \tag{B1}
\]
In fact both conditions together are open dense. The directions may furthermore be taken to have dense real linear span in $C^\infty$ and to be independent in every finite subset. For fixed positive radii use $v_j=w_j/\rho_j$. The assertion is about perturbing the control system in the specified topology. It is **not** a statement about a single prescribed system drawn from that open set before checking (B1), or about a relative perturbation bound on every high coordinate.

### Proof

Smooth normal graphs of a fixed embedded boundary with the stated strict margins are stable under small perturbations in finitely many smooth norms. Pullback to the fixed truncated exterior gives continuous dependence and continuous shape differentiation on finite-dimensional slices by the variational argument of Lemma 2. An ambient diffeomorphism equal to the identity far away preserves the legal geometry. Uniform convergence in every $C^m$ of the defining series, together with compactness of the product cube, gives a compact smooth family. Perturbations in the seminorms give uniform continuity at that family by a finite cover. The normal chart and margin requirements are thus open. These arguments and continuity of a minimum of uniformly varying functions on a fixed compact set prove openness of (B1).

For density, truncate a given system in the chosen open neighborhood. In this step only, the search parameter is a finite cube of dimension $N$. At a zero of the exact residual the vector $x$ is not zero, since the center is fixed with nonzero residual. Vary a column $w_j$ with $x_j\ne0$. This realizes arbitrary real smooth current normal speed: multiply the column increment by $x_j$ and by the positive dot product of normals, and transport by the graph. The map to the residual derivative has infinite real rank by Lemma 1 applied to the **actual** material and its pressure with the moving projection (dropping constants loses at most one dimension). Thus at a zero one can choose $N+1$ continuous real rows and $N+1$ smooth column perturbations giving an invertible minor. At a zero of the linear expression one has the very same freedom at the initial material, with derivative just the fixed real shape operator. This uses neither the point model nor small mouths.

For both maps use compactness of their zero sets in the cube and a common finite slice of all the selected column perturbations. On a sufficiently small slice no new zeros can occur outside the chosen finite open neighborhoods. If the slice has dimension $D$, the implicit function theorem on each neighborhood places all zeros inside a manifold of dimension $D-1$ in slice times parameter space, using just the selected rows. The maps extend locally beyond cube faces by the strict geometry margins. The projection of each such manifold has $D$-dimensional Lebesgue measure zero by countable charts and local Lipschitz continuity. Thus a single arbitrarily small perturbation eliminates zeros of both functions **on the entire cube**, including its boundary. Reinstating infinitely many columns initially equal to zero leaves the gaps unaltered. Openness then permits a summably small infinite tail. For example, perturb the finite list to independence by arbitrarily small changes within the open set and append a sequence of nonzero scaled smooth directions approximating a repeated countable dense sequence in successively many seminorms before scaling, avoiding every preceding finite span. The powers of the scaling constants may be chosen so the sum in each fixed seminorm converges and the chosen neighborhood is respected. This proves the claim.

The lemma tests the proposed remedy of introducing more wall and aperture controls while maintaining a compact feasible family. In particular no proof guaranteeing the fixed-family limit throughout an open neighborhood of such systems with fixed mismatched center is possible. It neither shows that the original class of materials has been narrowed nor that every compact set misses a solution. If an exceptional matching graph existed in the permitted chart it might be deliberately placed in a box.

# Theorem. Finite projected calibration, two positive distances at one fixed geometry scale, and an exclusion for the surviving web

## statement
Consider three-dimensional Helmholtz scattering by nonempty bounded path-connected open sound-soft materials with compact connected embedded one-sided smooth entire boundary and connected own exterior. Fix any $k>0$ and any real unit $d$ in advance. Use only $p=\exp(ikd\cdot x)$ of coefficient one, with outgoing Sommerfeld scattered wave, far coefficient $F$ multiplying $e^{ikr}/(4\pi r)$. Work in normalized coordinates $k=1,d=e_3$ for all geometric estimates below.

Take the triaxial reference $\Sigma$ of radius $8+\eta\omega_1\omega_2\omega_3$ for sufficiently small fixed $\eta>0$ as in the certificate and the analytic housing chart about its inward parallel as above. The following hold.

1. A residual set of housings in this chart has the property (N) of the polynomial-trace lemma, simultaneously for each finite bound on the number of shrinking caps and each fixed polynomial bound on the $L^1$ norm of the total trace, under its surviving-web hypothesis. This excludes exact strict matches against **any** legal enclosing competitor separated by a prescribed positive clearance at sufficiently small cap radii. The jet and (G), (W), (J) conclusions hold with the stated finite-parameter and compact-set quantifiers.
2. Given **before** the outlet selection any finite-dimensional subspace $F_0\subset Y=L^2_0(\Sigma;\mathbb R)$ and any sufficiently small positive tube tolerance $\kappa$, one can select a housing with these properties, three real fluid rooms with fixed finitely many positive openings, and a single compact parameter box of genuine inner materials $A(x)$, $x\in[-1,1]^{\mathbb N}$. Their true physical totals determine complete embedded outer graphs $B(x)$ by the moving real zero condition, all uniformly strictly separated and satisfying (1)–(3) of the construction (positive fibre derivative and endpoint signs, positive weighted normal derivative, zero weighted mean). The inner and outer families are compact in smooth geometry, and all materials are legal. Write $R(x)=\mathcal R(U_{A(x)})$ for the remaining real trace after subtracting the mean. At the center $\Pi_{F_0} R(0)=0$ and $\|R(0)\|_2\le (8/7)|\Sigma|^{1/2}\kappa$. The projection $\Pi_{F_0}R$ reaches a neighborhood of zero in that **same** box, with derivative of full projected rank at its center. Three additional resonant directions have the uniform scaled response described in the proof below.
3. Nevertheless there are positive constants $\gamma,\gamma'$ for this selected box such that
\[
 \min_x\|R(x)\|_2\ge\gamma,\qquad
 \min_x\|R(0)+DR(0)x\|_2\ge\gamma'.
\]
The first gap already holds throughout the compact auxiliary tuning set of the finite-data construction. The second uses the true physical shape derivative. The physical estimate (P6) holds at the calibrated geometries prior to the optional small regularizing perturbation and persists as a strict separation on bounded selected velocities afterwards. Any preassigned finite list of velocities within its bounds may be included, taking small positive coordinate intervals as needed, and one may include infinitely many directions with dense smooth linear span. The two gaps imply failure of (8) on actual global projected minimizers and failure of (11) at the center as the projections exhaust $Y$, at this fixed scale. The separate normal-box assertion (B1) holds under its stated hypotheses.

These conclusions concern a specific reverse test of a construction. They give neither a general uniqueness theorem nor a pure-plane counterexample.

## proof
Use the reference certificate, and take $\eta,\delta$ sufficiently small also for the nonzero log coefficient. In the chart choose the housing from the simultaneous residual sets by countable intersection. The analytic chart contains the parallel and its small normal graphs, using the radial coordinate on the parallel for the spherical harmonics. Restrict it to preserve the two trace directions, three ball clearances and the tolerances. The assertion (N) follows from the jet lemmas without any tube hypothesis on the unknown competing material. For the positive-width part apply the finite-data construction with $F=F_0$, with strict tolerance (say use $\kappa/2$) and keep the chosen compact array and coefficient margins. If $F_0=0$ one may include a nonzero test first. The small common scale will be selected once, after the following inequalities.

The auxiliary tuning roots, before the regularizing perturbation, satisfy (P1)–(P3), with the hypotheses on the signed shares and on $\xi_i$ in (P6). For any fixed finite set of separated web functions of the allowed class, (J) supplies a uniform $\beta>0$ after the layout and the compact coefficient bounds but before the scale. Take positive scale small enough for (P6) with $C_{L_0}r<\beta/4$ for any desired fixed finite $L_0$ and for all the simultaneous finite approximation tests. In particular the zero velocity gives a uniform positive residual lower bound without assuming that an optimal control is interior. Estimate (N) also applies at these geometries by (P2) and the fixed web. The latter fact can be secured by decreasing the initial common scale threshold before fixing it. For the optional polynomial perturbation below it is the direct strict residual margin that is preserved by continuity; no new uniform radius for (N) over an unbounded choice of polynomial degrees is inferred.

**Actual usable chamber scale.** There is a genuine box of independent chamber detunings, not just an arbitrarily short line in the shape space. Reserve a smooth ball patch in each room away from all tubes and choose a smooth velocity $X_i$ supported there with nonnegative nonzero outward displacement for the limiting fluid ball. With $\phi_i$ the actual unit mode define
\[
 D_i=\int\big[(\operatorname{div}X_i)(|\nabla\phi_i|^2-\phi_i^2)
                    -2\nabla\phi_i\cdot DX_i\nabla\phi_i\big].
\]
This stays bounded away from zero uniformly over the roots as the width shrinks. Indeed the ball offsets tend to zero by the tuning equation. The normalized modes converge up to sign in $H^1$ to the first ball modes by the compactness proof of the finite-data lemma: the limiting gradient energy exhausts the total since the negative Laplace DtN term is nonnegative and the compact trace remainder tends to zero. For a first ball mode $\Phi_i$, integration of the divergence of $X_i(|\nabla\Phi_i|^2-\Phi_i^2)-2(X_i\cdot\nabla\Phi_i)\nabla\Phi_i$ gives the limit $-\int(X_i\cdot\nu_{\rm ball})(\partial_{\nu_{\rm ball}}\Phi_i)^2<0$. Displacements
\[
                  I+\sum_i s_i m_i^2 X_i/D_i
\]
are diffeomorphisms for $|s_i|\le S$ with fixed $S$ and small widths. They leave the mouths and web fixed. Pull the equations back on the original modes and complement. The gradient coefficient becomes $\det D\Psi\,(D\Psi)^{-1}(D\Psi)^{-t}$ and the mass coefficient $\det D\Psi$ for this map $\Psi$. Their first and second $s_i$ derivatives in the $i$th support are $O_S(m_i^2)$ and $O_S(m_i^4)$, with disjoint supports. The original real diagonal form minus mass on $\phi_i/m_i$ thus changes by $s_i+O_{C^2_s}(m_i^2)$ by the defining normalization, the mixed blocks by $O_{C^2_s}(m_i)$ and complement by $O_{C^2_s}(m_i^2)$. The exterior and load are unchanged. Here $m_i\le C r$ by the trace bound. Complementary inversion followed by the three-mode inversion therefore gives on the tube, uniformly including up to two parameter derivatives,
\[
 U_{A(s)}
 =U_K+\sum_i (\mathcal P\nu_i)\left[(T+\operatorname{diag}s-iG_\nu)^{-1}g_\nu\right]_i
     +O_{\rm layout,S}(r).
\]
This uses the uniform positive lower eigenvalue of $G_\nu$, the bounded complement inverse, the formula for derivatives of the inverse, and the same trace estimates as in the finite-data lemma. The index on the vector in brackets is its $i$th entry. There is no differentiation of the process that selected the widths. A positive $S$ can be taken independently of the final small scale: the leading tube change is bounded by $\|\mathcal P\nu\|\,|g_\nu| S/\lambda_{\min}(G_\nu)^2$ in the fixed tube norm by the resolvent identity. Choose this less than the remaining tube margin and, by the local Lipschitz graph formula, small enough to keep at least half the residual margin. The three differentiated leading columns at zero give an injective real map even after the moving projection. Indeed the coefficient matrix is $-(T-iG_\nu)^{-1}\operatorname{diag}((T-iG_\nu)^{-1}g_\nu)$, with smallest singular value uniformly positive for the **fixed compact layout**, and each room has disjoint atomic weights summing to one. Apply (G) with $a=0$ to the leading field and its coefficient columns, retaining compact tube margins. The same positive lower bound up to a factor holds for the actual derivative at small scales. The norm costs in (P6) allow these three bounded $s$ directions by (P1). This proves real response of fixed scaled size, without a claim of a bounded inverse onto the entire trace space.

**One fixed budget.** Freeze a sufficiently small positive scale meeting the preceding estimates. Compactness of the tuned set gives positive minimum tube radii for the finite geometry charts and positive lower mouth widths. At the preperturbation centers include any fixed finite list of additional real velocities tested by (P6) with bounded smooth extensions at the chosen scale (one may select local smooth extensions continuously on compact charts). The sum of the costs of the interior and lip fields is kept within a fixed $L_0$ by taking sufficiently small but positive coordinate intervals. Web columns in (W) do not require a bound for (P6) but we take finite intervals. For this list and the detunings the second gap follows from (P6), since the square root there is at least one. For a list selected locally at a root after perturbation, the uniform continuity argument uses bounded smooth norms at the fixed scale: equivalently specify a common finite bound on those norms in advance and transport the velocities from the corresponding original geometry. The list requirement refers to those transported velocities. In particular the three detunings can be transported by conjugating the flow maps by the ambient diffeomorphism. Decrease the extra intervals so their full finite box also preserves the strict graph and residual margins by uniform forward continuity over the compact detuning boxes.

Apply the regular calibration lemma, using the finite-dimensional perturbation small enough to retain these strict conclusions, and choose a center at exact projected zero. Retain $S$ up to a fixed positive factor. Add finitely many smooth disk-supported velocities giving the derivative onto $F_0$. Even if outside the previous fixed list, sufficiently small positive intervals preserve the two strict gaps: their full output changes are uniformly small by continuity and their linear contributions are bounded by the sum of the scaled column norms. The ordinary implicit function theorem on these last finitely many directions gives the entire stated open neighborhood of projected values. Finally include a countable set of smooth normal directions on the center of dense linear span, smoothly extended by a fixed tubular cutoff. Scale them by strictly positive numbers so their ambient $C^m$ norms are summable for every $m$ and the sums for any prescribed finite list of norms are as small as needed. For instance at the $j$th direction bound these norms through order $j$ plus the fixed finite list by $\epsilon 2^{-j}$. Compose these additional ambient changes with the existing maps, using a sum inside an identity-plus-displacement map with derivative norm below $1/2$. Compactness of the existing parameter set and continuity preserve the two strict gaps. This constructs all velocities in actual smooth coordinates with the stated box property. Each coordinate has both signs before imposing its interval, and its speed is the ambient coordinate derivative dotted with the current normal after transport. In a normal graph this is exactly $v_j\nu_{\rm base}\cdot\nu_{\rm current}$.

By uniform convergence in every fixed norm the product cube gives a compact smooth inner family. Pullback, the positive tube derivative and implicit differentiation give continuous smooth graphs and hence a compact outer family. The fixed transfer wall at $-\delta/2$ still encloses all inner bodies by keeping the changes of the web smaller than the initial strict margin. The carrier clearance is at least $\delta/4$ with these choices. The graph estimate in the certificate applies also here since it used only the tube errors to prove its sign and positive weight. On the real zero graph, the actual value is $i e g$, so the imaginary flux is $-\int W g$. The current total vanishes on the inner wall. Thus the mean subtraction loses only the constant, which vanishes if $R=0$ because $W>0$. No variation of the phase factor was used as a change of PDE.

**Two tests with the same geometry.** For any finite-rank orthogonal projections $\Pi_n$ strongly tending to the identity on $Y$, the errors $(I-\Pi_n)R(x)$ tend to zero uniformly by compactness and a finite net. Hence every projected minimum on every coordinate subbox is at least $\gamma/2$ for large $n$. At a minimizing point of the first $N$ coordinates put $\lambda=\Pi_n R/\|\Pi_n R\|$ and $d_j=\langle\lambda,\Pi_n\partial_jR\rangle$. The exact Eulerian shape derivative has datum $-q_A$ times actual normal velocity. Differentiating the graph gives $\dot t=-\Re(\bar e V_X)/\sigma$, hence $\partial R=\mathcal L_U V_X$. The one-sided box tests give $x_j d_j=-|d_j|$, including interior coordinates where $d_j=0$. Thus
\[
 \langle\lambda,\Pi_n R-D(\Pi_n R)[x]\rangle-\sum_{j\le N}|d_j|
                            \ge\gamma/2 .
\]
Here the positive lower bound came from physical separation, not the optimality identity. For the second test the compact convex image $R(0)+DR(0)[-1,1]^{\mathbb N}$ has distance at least $\gamma'$ from zero. Its nearest point normalized to a unit row separates it from zero with margin $\gamma'$. Approximating this row by $\Pi_n$ and using boundedness gives a violation of the support comparison at the center with margin at least $\gamma'/2$ for all sufficiently large $n$, also after truncating the columns. This is a physical countertest to both sufficient estimates for this box. The distinct robustness statement (B1) was proved above.

Finally rotate by $Oe_3=d$ and scale every normalized material by $k^{-1}O$. The corresponding total at $x$ is the normalized one at $kO^t x$. The plane coefficient stays one, radiation is preserved, and the FF4 amplitude becomes $k^{-1}\widehat F(O^t\omega)$. All clearances and physical tube lengths scale by $k^{-1}$ and legal topology is unchanged. This proves the theorem.


Use AGENTS.md to verify the above proof for the statement.