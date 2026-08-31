# ROUND015_ASSIMILATED_OS2_MASTER_CN

```text
STATUS = CHECKPOINT_NOT_GOAL_COMPLETE
TARGET_HASH = 71c450f9fe712c4ecd633a195ea12b72371c04de58007988ea0f1da380a5c682
TARGET_HASH_KIND = PERSISTED_TARGET_IDENTIFIER; NOT A FILE DIGEST
ASSIMILATION_GATE = PASS_AFTER_EXPLICIT_PROVENANCE_REPAIR
CURRENT_STAGE = OS2B

TERMINAL_CLOSED_SURFACE = NOT_CONSTRUCTED
TERMINAL_COUNTEREXAMPLE = NOT_PROVED
OUTER_SPHERE_GLOBAL_NO_SECOND_SHEET = NOT_PROVED
COMPLETE_GLOBAL_AXIS_ROOT_CLASSIFICATION = NOT_PROVED
CERTIFIED_REAL_LOCAL_CAP = NONE

PRINCIPAL_CANDIDATE = PC-OS2-GLOBAL-NOSHEET
PRINCIPAL_CANDIDATE_SCOPE = R > alpha_(1,1), BOTH AXES, ALL INTERIOR ROOT MULTIPLICITIES
CERTIFIED_CONTINUATION_DELTA = ENDPOINT R = alpha_(1,1) EXCLUDED
FIRST_UNPROVED_ARROW = COMPLETE CERTIFIED CLASSIFICATION OF ALL INTERIOR COMPATIBLE AXIS ROOTS FOR R > alpha_(1,1)
```

## 0. 同化规则与身份隔离

候选材料先随机改名为七个中性源标签；两名新审计员只收到定义、公式、量词和候选结论，没有收到文件名、来源映射、作者结论或根节点偏好。来源映射与比较评分保存在单独的私有溯源账本中，不进入本文件。

本文件不是材料摘要。以下只登记：精确定理、精确根、精确反模型、严格覆盖、首个错误箭头，以及被选中的唯一主候选的继续结果。

采用的证据规则为：

1. 包终局判断不具裁判权；
2. 有限 jet 不是帽证书；
3. 局部帽不是闭合曲面；
4. 点根不是正维零集；
5. 有限残差、有限搜索和正测度未决覆盖都不是无根证明；
6. 同代码换精度或重复附件不是独立实现；
7. 抽象壳层谱模型必须另证真实欧氏障碍与系数一平面波匹配。

### 0.1 显式冲突登记

| 冲突 | 历史状态 | 本轮裁决 |
|---|---|---|
| 一份配对材料因缺少 ROUND014B 物理源工件而冻结在“重建场身份未证” | 当时的停止严格有效 | 当前输入另含独立接管审计；并由平面波展开、外向分离变量和球面 Dirichlet 条件重新推出同一公式。故只把该阻塞标为 `REPAIRED_IN_CURRENT_BUNDLE`，不改写其历史裁决。 |
| 一个构造材料把 (R\simeq7.9925) 的轴根列为非区间诊断，而另一材料把它列为 Krawczyk 根 | 证据层级冲突 | 非区间材料不获得证书权；精确根只从独立接管证书继承。 |
| 两份构造附件 | SHA-256 完全相同 | 计作一个材料、零独立性增益。 |
| 配对材料的两种局部代数程序与其重复 JSON | 程序算法不同，但 JSON 重复嵌入 | 两种程序只独立核验局部代数；重复 JSON 只计一次；二者都不是独立物理场或全局根求值器。 |

## 1. 冻结目标、规范与共同 PDE 域

固定

\[
k>0,\qquad d\in S^2,\qquad u^i(x)=e^{ikd\cdot x},
\]

入射系数严格为一，散射场满足经典 Sommerfeld 外向条件。终局只允许两种完成：对全部有界嵌入 (C^\infty) 声软障碍、连通外域证明一般唯一性；或给出两个不同的这样的障碍，在同一 (k,d,u^i) 下具有相同完整复远场。

外球切片旋转并尺度化为

\[
k=1,\qquad d=e_3,\qquad u^i=e^{iz}.
\]

记 (h_n=h_n^{(1)}=j_n+i y_n)。系数一外球总场是

\[
\boxed{
U_R(r,\mu)=e^{ir\mu}
-\sum_{n=0}^{\infty}(2n+1)i^n
\frac{j_n(R)}{h_n(R)}h_n(r)P_n(\mu)
}.
\tag{1.1}
\]

这里的第二项是外向散射场。规范和函数空间为

\[
U_R\in C^\omega(\mathbb R^3\setminus\{0\};\mathbb C)
\cap\bigcap_{m\ge0}H^m_{\mathrm{loc}}(\mathbb R^3\setminus\{0\}),
\qquad (\Delta+1)U_R=0.
\tag{1.2}
\]

唯一允许的延拓奇点是原点。若后来得到

\[
0\in D\Subset B_R,\qquad U_R|_{\partial D}=0,
\tag{1.3}
\]

则奇点被 (D) 隐藏，且

\[
U_R\in H^1_{\mathrm{loc}}(\mathbb R^3\setminus\overline D),
\]

在整个新外域经典无源；同一个外向散射部给 (D) 与 (B_R) 相同完整复远场。法向始终从障碍物指向外域；反实结构固定为

\[
f^\#(s,z)=\overline{f(\bar s,\bar z)}.
\tag{1.4}
\]

### 1.1 物理公式的独立重建

平面波展开为

\[
e^{ir\mu}=\sum_{n\ge0}(2n+1)i^n j_n(r)P_n(\mu).
\]

外向分离变量令第 (n) 个散射模为 (b_nh_n(r)P_n(\mu))。在 (r=R) 施加 Dirichlet 条件逐模得到

\[
b_n=-(2n+1)i^n\frac{j_n(R)}{h_n(R)}.
\]

而 (h_n(R)\ne0)：否则实部、虚部同时给 (j_n(R)=y_n(R)=0)，与 Wronskian

\[
j_n(R)y_n'(R)-j_n'(R)y_n(R)=R^{-2}
\]

矛盾。这一推导修复的是“物理源到重建公式”的身份门，不产生任何新根或曲面。[Liu–Zou 的球散射公式](https://doi.org/10.1093/imamat/hxm013)给出同一外部系数；跨球面的解析延拓机制见 [Colton 的球面反射原理](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/15C547A5FF31245A342E03F460E1B7CA/S0017089500003165a.pdf/reflection_principle_for_solutions_to_the_helmholtz_equation_and_an_application_to_the_inverse_scattering_problem.pdf)。

## 2. 精确局部轴 germ 编译器

在任意非原点轴点附近置

\[
s=\rho^2,\qquad z=x_3,\qquad F_R(s,z)=U_R(\rho,z),\qquad A_R(z)=F_R(0,z).
\]

### 定理 2.1（轴迹唯一编译全部 germ）

存在收敛展开

\[
F_R(s,z)=\sum_{m\ge0}a_m^{(R)}(z)s^m,
\]

且柱坐标 Helmholtz 方程精确等价于

\[
4(sF_{ss}+F_s)+F_{zz}+F=0,
\]

\[
\boxed{4(m+1)^2a_{m+1}+a_m''+a_m=0},
\tag{2.1}
\]

从而

\[
\boxed{
a_m(z)=\frac{(-1)^m}{4^m(m!)^2}(D_z^2+1)^mA_R(z)
}.
\tag{2.2}
\]

因此在固定 (R) 下，轴迹 (A_R) 唯一决定整个轴对称 Helmholtz germ。

### 定理 2.2（简单轴根的精确实帽判据）

若

\[
A_R(z_0)=0,\qquad A_1:=A_R'(z_0)\ne0,
\]

则复解析隐函数定理给出唯一分支

\[
z=\zeta(s)=z_0+\sum_{n\ge1}c_ns^n,
\qquad F_R(s,\zeta(s))=0.
\]

严格等价关系是

\[
\boxed{
\begin{aligned}
&\text{存在穿过 }z_0\text{ 的实解析旋转帽}\\
&\Longleftrightarrow \zeta(s)\in\mathbb R\quad(0\le s<\varepsilon)\\
&\Longleftrightarrow \zeta=\zeta^\#\\
&\Longleftrightarrow c_n\in\mathbb R\quad\forall n\ge1\\
&\Longleftrightarrow z-\zeta(s)\text{ 是 }F_R,F_R^\#\text{ 的共同 }\#\text{-不变线性因子}.
\end{aligned}}
\tag{2.3}
\]

令 (A_j=A_R^{(j)}(z_0))，并令

\[
b_{m,j}=\frac{(-1)^m}{4^m(m!)^2}
\sum_{q=0}^{m}{m\choose q}A_{j+2q}.
\]

两种不同的精确代数实现独立核验了

\[
c_1=\frac{A_2}{4A_1},
\tag{2.4}
\]

\[
c_2=\frac{A_1^2(2A_2-A_4)+4A_1A_2A_3-2A_2^3}{64A_1^3},
\tag{2.5}
\]

\[
c_3=-\frac1{A_1}\left(
A_2c_1c_2+\frac{A_3}{6}c_1^3+b_{1,1}c_2
+\frac{b_{1,2}}2c_1^2+b_{2,1}c_1+b_{3,0}
\right),
\tag{2.6}
\]

\[
\begin{aligned}
c_4=-\frac1{A_1}\bigg[&
A_2\left(c_1c_3+\frac12c_2^2\right)
+\frac{A_3}{2}c_1^2c_2+\frac{A_4}{24}c_1^4\\
&+b_{1,1}c_3+b_{1,2}c_1c_2+\frac{b_{1,3}}6c_1^3\\
&+b_{2,1}c_2+\frac{b_{2,2}}2c_1^2+b_{3,1}c_1+b_{4,0}
\bigg].
\end{aligned}
\tag{2.7}
\]

在根处

\[
J_{s,z}:=\det D_{(s,z)}(\Re F_R,\Im F_R)
=\frac14\Im(\overline{A_1}A_2)
=|A_1|^2\Im c_1.
\tag{2.8}
\]

轴上坐标变换 ((r,\mu)\mapsto(s,z)) 的行列式为 (2r_0^2)，故

\[
\boxed{
J_{r,\mu}=\frac{r_0^2}{2}\Im(\overline{A_1}A_2)
=2r_0^2|A_1|^2\Im c_1
}.
\tag{2.9}
\]

所以旧的 (J_{\rm axis}=0) 只等于 (c_1\in\mathbb R)；它不是全阶实帽证书。

### 定理 2.3（重根的 Legendre 切锥与奇偶分类）

令 (w=z-z_0)，并设轴迹有限消失阶为 (q\ge2)，其首项为 (gamma w^q)。最低加权齐次项是

\[
H_q(s,w)=\gamma\sum_{j=0}^{\lfloor q/2\rfloor}
\frac{(-1)^jq!}{4^j(j!)^2(q-2j)!}s^jw^{q-2j}
\]

\[
=\gamma(s+w^2)^{q/2}
P_q\!\left(\frac{w}{\sqrt{s+w^2}}\right).
\tag{2.10}
\]

- 若 (q=2p)，没有解析于 (s) 的水平光滑轴帽；局部分支从 (w\asymp s^{1/2}) 起步。
- 若 (q=2p+1)，恰有一个复解析水平分支

  \[
  w=s\eta(s),\qquad
  \eta(0)=\frac{A_R^{(q+1)}(z_0)}{4(p+1)^2A_R^{(q)}(z_0)}.
  \tag{2.11}
  \]

  它是实帽当且仅当 (eta=\eta^\#)。其余分支为 Puiseux 型。

Weierstrass 准备后，任何包含在复解析零集中的 (C^\infty) 轴图都对应收敛 Newton–Puiseux 分支；光滑性排除非整数指数，故它必须等于上述解析分支。奇数阶本身仍不蕴含实帽。

## 3. 精确反模型与被撤销箭头

### 3.1 有限 jet 永远不是统一帽证书

对任意 (N\ge1)，取轴迹

\[
A_N(w)=w+\frac{i\eta}{(2N+2)!}w^{2N+2},\qquad \eta\in\mathbb R\setminus\{0\}.
\]

由 (2.2) 编译出的精确 Helmholtz germ 满足

\[
c_1=\cdots=c_N=0,
\qquad
c_{N+1}=\frac{i\eta(-1)^{N+2}}{4^{N+1}((N+1)!)^2}\notin\mathbb R.
\tag{3.1}
\]

特别地，(A(w)=w+iw^{10}) 给出

\[
c_1=c_2=c_3=c_4=0,\qquad c_5=\frac{63}{256}i.
\]

### 3.2 (J=0) 仍不推出曲线

令 (Phi_\ell) 为以 (w^\ell) 为轴迹首项的正规化轴对称 Helmholtz zonal germ。则

\[
F(s,w)=\sin w+i\Phi_4(s,w)
\]

在原点满足 (F=0) 且 (J_{s,w}=0)，但实共同零集在邻域内只有原点。因此

\[
F=0,quad J_{s,w}=0
\centernot\Longrightarrow
\text{实共同零曲线}.
\tag{3.2}
\]

更强地，

\[
F(s,w)=e^{iw}\left(w-\frac{i}{2}s\right)
\]

是精确轴对称 Helmholtz germ，其唯一复分支为 (w=is/2)，实零仅为原点。

### 3.3 重根、局部帽与闭合面的逻辑互不等价

\[
\Phi_3+i\Phi_4
\]

给出奇数阶但没有实公共帽；

\[
\Phi_3+i\Phi_5
\]

含实平面因子 (w=0)，却只证明局部帽；而 (V(\rho,z)=\sin z) 的多个兼容平面属于不同非紧分量。故

\[
\text{奇数阶}\not\Rightarrow\text{实帽},\qquad
\text{实局部帽}\not\Rightarrow\text{闭合内零面}.
\tag{3.3}
\]

### 3.4 谱壳不是物理平面波反例

径向驻波

\[
\phi(r)=\frac{\sin(r-a)}r,\qquad a<r<a+\pi,
\]

满足 ((\Delta+1)\phi=0) 并在两个球面为零，但它不是“系数一平面波 + 外向散射场”。同样，抽象精确二重壳层特征值只给谱可行性；还必须证明

\[
g_+(d)\in\operatorname{Ran}Q_+
\quad\Longleftrightarrow\quad
\Delta_{\rm Cal}=0
\tag{3.4}
\]

才能得到物理碰撞。该箭头没有被证明，N2 材料不与外球候选拼接。

## 4. 唯一精确轴根账本

当前输入中只有一个轴根具有完整的无限尾与区间唯一性权重。令

\[
\begin{aligned}
R_0={}&7.9925336903326739338015940893144099317333057591013147434969918033079140768549978066251292547213,\\
r_0={}&1.187336184681983368927201344803619880627174575341893525738941643569547871784200977936231321597,
\end{aligned}
\]

并定义精确盒

\[
X=[R_0-10^{-40},R_0+10^{-40}]
\times[r_0-10^{-40},r_0+10^{-40}],\qquad \mu=-1.
\tag{4.1}
\]

独立直接尾从 (n=181) 起同时控制 (U,\partial_RU,\partial_rU,\partial_\mu U)。原求值器及不复用半整数 Bessel 路径的独立求值器分别认证

\[
K(X)\Subset X,
\qquad \|I-C[DF(X)]\|_\infty<6.81\times10^{-25}<1.
\]

故 (X) 中恰有一个精确根 ((R_*,r_*))。承重行列式区间为

\[
\det D_{(R,r)}(\Re U,\Im U)
=129640.39080689818152328872\pm5.00\times10^{-21}>0,
\]

\[
\det D_{(r,\mu)}(\Re U,\Im U)
=-32533529.550451623083600852\pm3.97\times10^{-19}<0.
\tag{4.2}
\]

因此它在负轴 ((R,r)) 切片中孤立；固定 (R_*) 后，它在 ((r,\mu)) 中局部孤立，且不是实子午曲线或帽的种子。完整三变量 ((R,r,\mu)) 零集反而因同一非零子式局部为一维解析曲线；不得把“二维切片孤立”改写为“完整参数空间孤立”。

其他浮点轴根、残差表、多起点搜索和最小二乘对象均无定向舍入、无限尾与全局覆盖，故不进入精确根账本。

## 5. 精确几何与谱定理

### 定理 5.1（零面的旋转不变性）

设 \(S\subset\mathbb R^3\setminus\{0\}\) 是连通、紧、无边界、嵌入 \(C^1\) 曲面，且 \(U_R|_S=0\)。则 \(S\) 关于 \(e_3\) 轴的所有旋转不变。

证明：旋转 (\mathcal R_\theta S) 仍含于 (U_R^{-1}(0))。若旋转生成向量场在某点横截于 (S)，映射

\[
S\times(-\varepsilon,\varepsilon)\to\mathbb R^3,
\qquad(p,\theta)\mapsto\mathcal R_\theta p
\]

在该点秩为三，因而其像含开集；这迫使解析解 \(U_R\) 在开集为零，再由唯一延拓迫使 \(U_R\equiv0\)，矛盾。故生成向量场处处切于 \(S\)，其完整流保持 \(S\)。若 \(S\) 围住原点，则 \(z\)-轴从原点向 \(\pm\infty\) 离开有界内域，故必有两个轴交点

\[
z_-<0<z_+.
\tag{5.1}
\]

在每个极点，定理 2.3 强制轴阶为奇数且中央分支全阶 \(\#\)-不变。这些只是必要条件。

### 定理 5.2（严格谱排除，含端点）

令 \(\alpha_{1,1}\) 为球 Bessel 函数 \(j_1\) 的第一正零点。则

\[
\boxed{
0<R\le\alpha_{1,1}
\Longrightarrow
\text{不存在严格内置、闭合、嵌入的 }U_R\text{ 零面围住原点}
}.
\tag{5.2}
\]

证明。若 \(S=\partial D\Subset B_R\) 是这样的曲面，令

\[
\Omega=B_R\setminus\overline D.
\]

则 \(u_1=\Re U_R,u_2=\Im U_R\in H_0^1(\Omega)\) 都是特征值 \(1\) 的实 Dirichlet 特征函数。它们实线性无关：若

\[
w=a\Re U_R+b\Im U_R=0\quad\text{于 }\Omega,
\]

唯一延拓给 \(w=0\) 于整个穿孔域；而沿 \(x=re_3\)，

\[
w(re_3)=a\cos r+b\sin r+O(r^{-1}),
\]

不可能对所有大 \(r\) 为零，除非 \(a=b=0\)。由于连通域的基态简单，而特征值 \(1\) 的实特征空间至少二维，事实上

\[
\lambda_3(\Omega)\le1
\tag{5.3}
\]

（特别地 \(\lambda_2(\Omega)\le1\)）。由于 \(D\) 含开集且 \(B_R\) 连通，Dirichlet 特征值的严格域单调性给

\[
\lambda_3(B_R)<\lambda_3(\Omega).
\tag{5.4}
\]

为避免把“严格”当成黑箱，对任意第 \(k\) 个特征值，若假设真包含下两端相等，取小域的前 \(k\) 个特征函数零延拓到大域，再选一个非零线性组合正交于大域中所有严格低于该值的特征空间。极小极大等号迫使该零延拓成为大域特征函数；它却在差集的开子集上为零，与特征函数唯一延拓矛盾。

另一方面

\[
\lambda_2(B_R)=\lambda_3(B_R)=\lambda_4(B_R)
=\frac{\alpha_{1,1}^2}{R^2}.
\]

当 \(R<\alpha_{1,1}\) 时，(5.3) 与普通单调性已矛盾；当 \(R=\alpha_{1,1}\) 时，(5.3) 与严格不等式

\[
1=\lambda_3(B_R)<\lambda_3(\Omega)\le1
\]

矛盾。端点是本次同化后对主候选的精确继续量；不是数值外推。先前发表的第二特征值排除见 [Gintides 2005](https://doi.org/10.1088/0266-5611/21/4/001)；这里的端点闭合由上述严格域单调性直接完成。

本定理不要求先证明 \(S\) 旋转不变；因而它排除该半径区间内的全部严格内置闭合零面，而不只是旋转面。

### 定理 5.3（第二欧氏球子类排除）

不存在严格内置的第二个欧氏球 \(B_a(c)\Subset B_R\) 围住原点且满足 \(U_R|_{\partial B_a(c)}=0\)。同心情形可直接逐模比较：\(n=0\) 给

\[
j_0(a)y_0(R)-j_0(R)y_0(a)=\frac{\sin(R-a)}{aR}=0,
\]

而若 \(R-a=m\pi\ne0\)，\(n=1\) 给

\[
j_1(a)y_1(R)-j_1(R)y_1(a)
=\frac{(-1)^m(a-R)}{a^2R^2}\ne0.
\]

偏心球由 [C. Liu 的单平面波球对球唯一性定理](https://link.springer.com/chapter/10.1007/978-1-4612-1878-4_16) 排除。这个结论只覆盖欧氏球类，不能升级为一般曲面无第二零面。

## 6. 严格覆盖账本

| 覆盖 ID | 参数集合 | 严格内容 | 未覆盖内容 |
|---|---|---|---|
| `COV-SPECTRAL-ENDCAP` | (0<R\le\alpha_{1,1}) | 定理 5.2 全部排除闭合内零面 | (R>\alpha_{1,1}) |
| `COV-ROOT-MICROBOX` | (4.1) 的 (10^{-40}) 盒 | 恰一负轴根；两个二维切片孤立；死亡帽候选 | 盒外任何根、曲线或面 |
| `COV-COMPACT-TAIL` | (0<R\le R_{\max},\ r_{\min}\le r\le r_{\max},\ |\mu|\le1) | 固定导数阶的正常收敛与显式全模尾 | 没有定向舍入有限部时，不是区间根覆盖 |
| `COV-PAIR-LOCAL` | 单一解析 germ 的精确有理/符号代数 | (2.1)–(2.9) 与反模型 | 物理根求值、非紧参数、拓扑 |

`COV-COMPACT-TAIL` 的一个显式值尾为：若

\[
q_N=\frac{R_{\max}^2}{(2N+3)r_{\min}}<1,
\]

则

\[
\left|\sum_{n>N}(2n+1)i^n
\frac{j_n(R)}{h_n(R)}h_n(r)P_n(\mu)\right|
\le
\frac{e^{r_{\max}+\frac{R_{\max}^2}{2(2N+5)}}}{1-q_N}
\frac{R_{\max}^{2N+3}}{(2N+1)!!\,r_{\min}^{N+2}}.
\tag{6.1}
\]

导数尾由球 Bessel/Hankel 递推以及

\[
\frac{d}{dR}\frac{j_n(R)}{h_n(R)}
=-\frac{i}{R^2h_n(R)^2}
\tag{6.2}
\]

归约为同类几何主项。该公式提供无限尾模板，但材料没有把它与全局定向舍入有限部、第二独立表示及参数盒穷尽结合；因此当前严格全局覆盖恰为

\[
\boxed{0<R\le\alpha_{1,1}},
\]

而不是任何有限搜索到的更大区域。

另一个已发表的必要条件是：任何同远场的严格嵌套候选必须满足

\[
\operatorname{Vol}(B_R\setminus D)\ge\frac{4\pi}{3}
\quad(k=1),
\tag{6.3}
\]

否则固定能量、固定角度的小体积差唯一性迫使两个障碍相同；见 [Stefanov–Uhlmann 2004](https://www.math.purdue.edu/~stefanop/publications/obst.pdf)。这是一项后续 OS2D 必检条件，不补足 (R>\alpha_{1,1}) 的轴根覆盖。

## 7. 候选排序与唯一主候选

| 优先级 | 候选类 | 同化后精确状态 |
|---:|---|---|
| 1 | 终局闭合曲面 | 无认证对象 |
| 2 | 全局外球无第二零面定理 | 只认证 (0<R\le\alpha_{1,1})；全 (R) 未完成 |
| 3 | 完整全局轴根分类 | 未完成 |
| 4 | 认证实局部帽 | 无物理候选 |
| 5 | 精确首阻塞 | 已定位于 (R>\alpha_{1,1}) 的全轴、全重数、全阶兼容性 |

据此只选择

```text
PC-OS2-GLOBAL-NOSHEET =
  在 R > alpha_(1,1) 上，用精确轴 germ 不相容性完成全局外球无第二零面定理。
```

没有并行选择 N2、AX1 或数值构造作为第二主候选。

### 7.1 主候选的精确目标式

对

\[
R>\alpha_{1,1},\qquad -R<z_0<R,\qquad z_0\ne0,
\]

若 (A_R(z_0)=0)，令 (q=\operatorname{ord}_{z_0}A_R)。定义“兼容极点”恰为

\[
\mathsf{Compat}(R,z_0)iff
q=2p+1\ \text{且唯一中央分支 }\eta_{R,z_0}=\eta_{R,z_0}^\#.
\tag{7.1}
\]

主候选拟证的充分无面命题是

\[
\boxed{
\forall R>\alpha_{1,1},\ \forall z_0\in(-R,0)\cup(0,R),\quad
A_R(z_0)=0
\Longrightarrow
\big[q\text{ 为偶数}\big]
\ \vee\ 
\big[\eta_{R,z_0}\ne\eta_{R,z_0}^\#\big]
}.
\tag{7.2}
\]

若 (7.2) 成立，则定理 5.1 排除任何围住原点的闭合零面。若 (7.2) 失败，只得到一个局部帽，必须立即进入同一主候选的 OS2C/OS2D 分支，不能输出反例。

### 7.2 已完成的继续与谱法的精确极限

本轮已经完成的继续只有：

\[
R<\alpha_{1,1}\quad\leadsto\quad R\le\alpha_{1,1}.
\]

物理场保证特征值 \(1\) 至少二重；结合连通域基态简单，谱法推出 \(\lambda_3(\Omega)\le1\)。在 \(R>\alpha_{1,1}\) 时

\[
\lambda_3(B_R)=\frac{\alpha_{1,1}^2}{R^2}<1,
\]

与严格单调性 \(\lambda_3(B_R)<\lambda_3(\Omega)\le1\) 相容。这里的“第三个”计数包含简单基态；没有额外物理通道迫使更高球特征阈值，也没有“二重特征值不可能”的一般定理。因此把同一谱不等式继续外推到所有 \(R\) 是错误箭头。

### 7.3 仍需完成的全局覆盖

令

\[
x=\frac{\alpha_{1,1}}R\in(0,1),
\qquad y=\frac zR\in(-1,1)\setminus\{0\}.
\]

一个可接受的全局证书必须同时闭合下列边界层与紧核：

1. (x\to1^-)：与已证谱端帽无缝衔接；
2. (x\to0^+)：(R\to\infty)，包括振荡、转折、倏逝模及 (n\sim R)；
3. (y\to0)：轴点趋近 Hankel 奇点，必须区分 (r/R\to0) 和移动尺度 (r\ll R^2)；
4. (|y|\to1)：先除去已知外球因子

   \[
   s+z^2-R^2,
   \]

   再排除第二因子贴近边界；
5. 剩余紧核：用向外舍入盒覆盖全部两轴根和全部可能重根。

有限部需要两个真正不同的求值表示：至少一个是带解析无限尾的部分波实现，另一个必须是独立 BIE、Watson 变换或等价但不共用同一特殊函数代码路径的实现。对每个根盒，接受的排除证书必须是：

- 偶数阶的 WPT/切锥证书；或
- 某一有限阶系数的严格非实区间，作为“全阶不实”的有限见证；或
- (F_R,F_R^\#) 的局部 Bézout/结果式/radii 证书，严格排除共同 (\#)-不变线性因子。

“检查到第 (M) 阶都为实”永远不是正证书。若某盒不能给出不相容见证，必须保留为候选并进入 OS2C/OS2D，而不是计作无根盒。

```mermaid
flowchart TD
    A["精确物理外球场"] --> B["谱覆盖 R ≤ α₁,₁"]
    B --> C["剩余区 R > α₁,₁"]
    C --> D["全轴根与全阶 germ 覆盖"]
    D -- "全部不相容" --> E["全局外球无第二零面"]
    D -- "兼容帽存活" --> F["OS2C/OS2D 全局曲面管"]
    F -- "闭合物理面" --> G["终局反例"]
```

图中从 D 开始的两条箭头均未完成。

## 8. 首个错误行、首个未证箭头与撤销账本

```text
FIRST_FALSE_LINE =
  A_R(z0)=0 AND det D_(s,z)(Re F_R,Im F_R)=0
  IMPLIES A REAL COMMON ZERO CURVE.
```

精确反模型见 (3.2)。由此依次撤销：

\[
\begin{aligned}
&c_1\in\mathbb R\Rightarrow\text{实帽},\\
&(c_1,\dots,c_M)\in\mathbb R^M\Rightarrow\text{实帽},\\
&\text{点根}\Rightarrow\text{零曲线},\\
&\text{局部帽}\Rightarrow\text{闭合面},\\
&\text{二重壳层特征值}\Rightarrow\text{系数一平面波碰撞},\\
&\text{有限搜索未发现}\Rightarrow\text{全局无根},\\
&\text{同代码重放}\Rightarrow\text{独立实现}.
\end{aligned}
\tag{8.1}
\]

当前项目级第一未证箭头是：在 \(R>\alpha_{1,1}\) 上完成全部内轴根的严格分类，并决定是否存在同一 \(R\) 的正负兼容极点对。选定的充分消去路线是 (7.2)；它强于“没有一对兼容极点落在同一紧包围分量上”，因而不是全局无面的逻辑等价改写。更弱的简单根筛选

\[
A_R(z_0)=0\Longrightarrow
A_R'(z_0)\ne0\ \text{且}\
\Im\!\left(A_R''(z_0)\overline{A_R'(z_0)}\right)\ne0
\]

不是完整目标，因为它没有覆盖奇数高重根。

## 9. 机器工件与独立性裁决

| 工件类 | 可承载结论 | 独立性裁决 |
|---|---|---|
| SymPy 消元脚本 `577A132E…46171` | 局部 (c_1,\dots,c_4) 与递推 | 与标准库有理 composition 算法不同；只对局部代数独立 |
| 标准库 Fraction 脚本 `8EEB44EE…84422E` | 同上及精确测试 | 不独立核验物理部分波或根 |
| Hensel/Gaussian-rational 审计脚本 `C007740C…0BB3` | 局部代数与反模型的第三路线 | 局部审计独立；非全局求值器 |
| 重复嵌入 JSON `9451373A…05ED9` | 一次冻结重放记录 | 只计一次 |
| ROUND014B 原求值器与独立直接递推求值器 `0c100a8a…44c15` | (4.1) 微盒中的根、尾和行列式 | 两条不同特殊函数路径；仅覆盖该微盒 |
| 构造材料中的浮点表与多起点搜索 | 诊断 | 无嵌入代码/原始区间输出；零定理权重 |
| 两份 SHA 相同的构造附件 | 同一文本 | 不是两个材料 |

不存在下列任何当前证书：

```text
GLOBAL_INTERVAL_ROOT_COVER = NONE
GLOBAL_INDEPENDENT_E2 = NONE
ALL_R_INFINITE_TAIL_PLUS_FINITE_PART_COVER = NONE
CERTIFIED_REAL_COMMON_FACTOR = NONE
INTERVAL_CURVE_TUBE = NONE
GLOBAL_TOPOLOGY_CERTIFICATE = NONE
```

## 10. 两名新非作者审计

### NONAUTHOR_AUDIT_A

```text
AUDITOR_ID = NA-A-015; SOURCE IDENTITIES WITHHELD
CLAIMS_PASS = PDE RECURRENCE; SIMPLE-ROOT REALITY EQUIVALENCE;
              BOTH-AXIS JACOBIAN FACTORS; ODD/EVEN WPT CLASSIFICATION;
              PHYSICAL PARTIAL-WAVE RECONSTRUCTION.
CLAIMS_REPAIR = A_j MEANS THE DERIVATIVE A^(j)(z0), NOT A TAYLOR
                COEFFICIENT; AXIS ROOTS MEAN STRICTLY INTERIOR ROOTS;
                THE DOUBLE 1-EIGENSPACE PLUS SIMPLE GROUND STATE GIVES
                lambda_3(Omega) <= 1; STRICT MONOTONICITY CLOSES
                R = alpha_(1,1).
CLAIMS_REVOKE = ANY ALL-R CONCLUSION FROM THE LOCAL COMPILER;
                ANY CLAIM THAT ROOTS z=+-R ARE INCOMPATIBLE.
FIRST_FALSE_LINE = WITHOUT INTERIOR, UNIVERSAL ROOT INCOMPATIBILITY
                   IS FALSE AT THE KNOWN OUTER-SPHERE ROOTS z=+-R.
FIRST_UNPROVED_ARROW = COMPLETE INTERIOR-ROOT CLASSIFICATION FOR
                       R>alpha_(1,1); UNIVERSAL PER-ROOT FAILURE IS
                       A SUFFICIENT, STRICTLY STRONGER ROUTE.
PRINCIPAL_CANDIDATE_VERDICT = VALID CONTINUATION; UNPROVED GLOBALLY.
```

### NONAUTHOR_AUDIT_B

```text
AUDITOR_ID = NA-B-015; SOURCE IDENTITIES WITHHELD
CLAIMS_PASS = ROTATION-SWEEP THEOREM FOR CLOSED BOUNDARYLESS S;
              NECESSARY ODD/#-FIXED POLE TESTS; GLOBAL TOPOLOGY
              CHECKLIST; N2 SEPARATION.
CLAIMS_REPAIR = SURFACE MUST BE CLOSED AND BOUNDARYLESS;
                THE SURVIVING RADIUS REGION IS R>alpha_(1,1), NOT >=;
                A FINITE EXHAUSTIVE INTERVAL COVER MAY PROVE A CLAIM,
                BUT ANY UNRESOLVED SET, EVEN MEASURE ZERO, BLOCKS IT;
                FINITE JETS MAY REJECT BUT NEVER ACCEPT REALITY.
CLAIMS_REVOKE = ANY COMPLETED GLOBAL-OS2-NOSHEET CLAIM;
                HASHES OR SAME-CODE REPLAYS AS INDEPENDENT CERTIFICATION.
MACHINE_INDEPENDENCE_VERDICT = DUPLICATES/SAME-CODE REPLAYS ARE ONE
                               LINEAGE; DISTINCT LOCAL RECURRENCE
                               IMPLEMENTATIONS ONLY AUDIT LOCAL ALGEBRA.
FIRST_FALSE_LINE = R>=alpha_(1,1) AS THE SURVIVING REGION;
                   REPAIR TO R>alpha_(1,1).
FIRST_UNPROVED_ARROW = EXACT LOCAL CLASSIFICATION PLUS COMPACTIFICATION
                       -> ZERO-GAP EXHAUSTIVE ENUMERATION/REJECTION OF
                       ALL INTERIOR AXIS ROOTS FOR R>alpha_(1,1).
PRINCIPAL_CANDIDATE_VERDICT = HIGHEST SURVIVOR IN THIS PORTFOLIO;
                              LEGITIMATE PROGRAM, NOT A RESULT.
```

```text
AUDIT_AGREEMENT = PASS_AFTER_REPAIR
AGREED_PERSISTED_STATE =
  LOCAL COMPILER CERTIFIED;
  ENDPOINT R=alpha_(1,1) EXCLUDED;
  SURVIVING REGION R>alpha_(1,1);
  NO GLOBAL ROOT COVER, REAL CAP, CLOSED SHEET, OR TERMINAL RESULT.
```

两名审计员分别冻结后在上述持久状态上相同；全部修复已写入定理 5.2、(7.1)–(7.2) 及机器独立性账本，没有按共识提升任何未证结论。

## 11. 先前技术边界

以下一手文献只按其精确假设使用：

- [Liu–Zou 2007](https://doi.org/10.1093/imamat/hxm013)：球的外部部分波系数；不含内部闭合零面定理。
- [Colton 1977](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/15C547A5FF31245A342E03F460E1B7CA/S0017089500003165a.pdf/reflection_principle_for_solutions_to_the_helmholtz_equation_and_an_application_to_the_inverse_scattering_problem.pdf)：跨声软球面的解析延拓；不产生新零分量。
- [Gintides 2005](https://doi.org/10.1088/0266-5611/21/4/001)：第二 Dirichlet 特征值区的单测量排除；本轮独立证明并闭合临界端点。
- [C. Liu 1997](https://link.springer.com/chapter/10.1007/978-1-4612-1878-4_16)：一个固定平面波下的球对球唯一性；不排除非球解析曲面。
- [Stefanov–Uhlmann 2004](https://www.math.purdue.edu/~stefanop/publications/obst.pdf)：小体积差/局部唯一性；只给 (6.3) 的必要条件。
- [Enciso–Peralta-Salas 2013](https://doi.org/10.1016/j.aim.2013.08.026)：自由选择的 Helmholtz 场可实现复杂零集；不实例化冻结物理族 (1.1)。

没有一项上述定理完成 (R>\alpha_{1,1}) 的 (7.2)，也没有一项给出终局反例。

## 12. 工件清单与冻结状态

| 输入工件 | SHA-256 | 同化用途 |
|---|---|---|
| `ROUND015_ROOT_OUTER_SPHERE_MASTER_CN.md` | `6177d97ab23c3d82ccc50e147c1cf54fc2d41ddba02f10875df4ebe9ac91e619` | 历史根状态、OS2A 编译器、物理规范 |
| `PAIR015_GLOBAL_AXIS_GERM_MASTER.md` | `55a95c5bf572bb09ef1f152e27e04c84450886603808eae83b88006b2b53e09e` | 独立局部代数与历史身份阻塞 |
| `BLIND_AXIS_GERM_015_PACKET.md` | `8514ff36bb5ff1af40692e1f7dceb2fc9f3d5f38d193a742e964f4d4afbf4024` | Legendre 切锥、谱区间候选 |
| `BLIND_OUTER_SPHERE_CONSTRUCTION_015_PACKET.md` | `49bcb2d66e481890b8024b8a85d1945c37bcf65fc24d90b5b19669cf367a1429` | 几何必要条件、尾模板、反模型 |
| `BLIND_N2_REALIZATION_015_PACKET.md` | `369cdc83b1c09540dd7f50ec4e982dcc5f7b25cc03e3471c189d986f0a980ff7` | 只保留 Calderón 物理匹配首阻塞 |
| `ROUND015_OUTER_SPHERE_PRIOR_ART_MAP(1).md` | `5727dc4547d59ac6e4c72ecb4023f822bc1becb175dd57142a180ac4b06aee77` | 精确假设涵盖边界 |
| `ROUND014B_TAKEOVER_AUDIT.md` | `be74a5d9a24892e9b562be650caf799a40275aae5a4a62240237818eaa2cf629` | 补充输入；独立微盒根接管与物理身份修复 |

重复构造附件的 SHA-256 与表中对应项完全相同，故不另列为独立工件。

最终冻结：

```text
CERTIFIED_LEDGER_DELTA =
  1. PHYSICAL SOURCE-TO-FORMULA IDENTITY REPAIRED IN CURRENT BUNDLE;
  2. LOCAL SIMPLE/MULTIPLE AXIS-GERM COMPILER CROSS-AUDITED;
  3. EXACT NO-SECOND-SHEET COVER EXTENDED TO 0 < R <= alpha_(1,1);
  4. ONE HISTORICAL NEGATIVE-AXIS ROOT RETAINED AS A DEAD CANDIDATE ONLY.

BLOCK_REGISTRY_DELTA =
  1. R > alpha_(1,1) HAS NO GLOBAL ROOT/CAP COVER;
  2. NO CERTIFIED PHYSICAL REAL CAP EXISTS;
  3. NO OPPOSITE-AXIS PAIR OR GLOBAL MERIDIAN TUBE EXISTS;
  4. NO CLOSED-SURFACE TOPOLOGY OR COMMON-PDE-DOMAIN CERTIFICATE EXISTS;
  5. N2 CALDERON RANGE MATCH REMAINS UNPROVED.

RETURN_STATUS = CHECKPOINT_NOT_GOAL_COMPLETE
```
