# ROUND012：匿名吸收后的终端分叉主文件

```text
TASK = ROUND012_ASSIMILATE_AND_CONTINUE_TERMINAL_FORK
OUTPUT_STATUS = CHECKPOINT_NOT_GOAL_COMPLETE
TARGET_HASH = 71c450f9fe712c4ecd633a195ea12b72371c04de58007988ea0f1da380a5c682
CURRENT_STAGE = STRICT_NESTED_MINIMAL_ACTIVE_PRODUCT
CURRENT_TERMINAL_FORK = N
CURRENT_LOAD_BEARING_STATEMENT = ANALYTIC_DOUBLE_NODAL_SHEET_ATOM_GATE_012
RESUMED_DEPTH_EPOCH = TWO_PROOFS_TWO_CONSTRUCTIONS_THREE_NONAUTHOR_AUDITS
FIXED_DATA = k>0, d in S^2, one exact incident plane wave exp(ik d·x)

TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED
TERMINAL_UNIQUENESS = NOT_PROVED
STRICT_NESTED_GATE = NOT_CLOSED
GLOBAL_ACTIVE_DOMAIN_REPRESENTATION = CERTIFIED_AS_REPRESENTATION_ONLY
```

## 1. 问题与执行裁决

本文件回答的仍是同一个全称问题：对固定 $k>0,d\in S^2$，一个真实平面波
$e^{ikd\cdot x}$ 的完整复远场能否唯一确定任意有界 $C^\infty$ 声软障碍物
（外域连通）。本轮没有得到终端唯一性，也没有得到同一真实平面波的严格反例；因此
唯一诚实状态是

\[
\boxed{\texttt{CHECKPOINT\_NOT\_GOAL\_COMPLETE}.}
\]

吸收后只选择一个主候选，并把超过七成的继续证明与反测试放在它上面：固定严格嵌套
pair 的坏方向计数及壳层谱体积门。所得新结论是一个确定性的、全无限维的必要条件：

\[
\boxed{
|Z|\le \max\{m-1,0\},\qquad
d\in Z\Longrightarrow
|\Omega|>\frac{8\pi^4}{3k^3}.}
\tag{1.1}
\]

若 $d,-d\in Z$，还有

\[
\boxed{m\ge4.}
\tag{1.2}
\]

这里 $Z$ 和 $m$ 在第 3 节定义。式 (1.1) 关闭了简单谱、小体积及许多连续对称
子类，但它没有把每个固定 pair 的有限集合 $Z$ 证明为空。继续尝试用 reciprocity、
unitarity 和 time reversal 排除最后一个原子通道时，遇到一个精确代数反模型；所以
不得晋升。

```mermaid
flowchart TD
    A["六份匿名输入"] --> B{"是否含真实平面波精确反例"}
    B -->|否| C["选择严格嵌套坏方向门"]
    C --> D["单层势/Cauchy 表示证明"]
    C --> E["散射矩阵原子-光滑表示敌审"]
    D --> F["|Z|≤m-1"]
    E --> F
    F --> G["碰撞 => m≥2 => 严格 HKS 体积门"]
    F --> H["d 与 -d 都坏 => m≥4"]
    G --> I{"互易+幺正能否推出 Z=空"}
    H --> I
    I -->|否；零列只变成零行| J["解析双结点面原子门仍开"]
    J --> K["CHECKPOINT_NOT_GOAL_COMPLETE"]
```

## 2. 匿名登记与吸收过滤

下面的标签为本文件随机内部别名；不记录来源作者、窗口类型或文件名。

| 匿名源 | SHA-256 | 仅保留的精确对象 | 裁决 |
|---|---|---|---|
| A | `f8452414d44b7f14b9dddff06569c75317664152110e98738d1beded9a4931a9` | 重数门、同心球全模排除、等远场路径刚性；无真实平面波实例 | `MERGEABLE_LOCAL_ONLY` |
| B | `67a2fcf6b76bc74e606b73cbdb761c1385fbf19926034057d063608305b0685d` | 固定 pair 的 $Z$ 计数与 HKS 门 | `SELECTED_PRINCIPAL_CANDIDATE` |
| C | `e400b2f583c5a200911d0450d3cbad18b8a08617ed95b29756c44ddc771a2243` | 真实平面波紧源方程的有限搜索；无根、无尾界 | `REJECT_FINITE_ONLY` |
| D | `58a0a6a14082c42537c0b7b23a1978a0981c129ab28de31e7d75e3ff50b9ff3c` | 精确双球非辐射面源，反驳光滑暴露点剥离 | `EXACT_ROUTE_COUNTEREXAMPLE_NOT_TERMINAL` |
| E | `e0c39ce71da865e70db49d43b77316afd788068af57975e937a5a3bfc0f6d4ad` | 既有结果边界及两条非法文献提升 | `MERGEABLE_PRIOR_ART_BOUNDARY` |
| F | `7f96c68bce1d0b37ea743273c01565f5df952efebfee53a08331c8046f85d885` | wild contact/pocket 的 capacity-safe 主动域表示接管审计 | `CERTIFY_REPRESENTATION_ONLY` |

吸收过滤的结果不是 packet 摘要，而是以下三项删除决定：

1. 没有输入给出两张认证嵌入闭曲面、精确真实平面波 incoming 原子、经典 Sommerfeld
   outgoing 场和全边界零迹同时成立的实例；故优先级 1 没有候选。
2. 所有“若某 outgoing 场有两张等势面则得到反例”或“若主动乘积非空则得到反例”的
   命题均与终端构造等强，按规则删除为 `BLOCKED_AT_EQUIVALENT_LEMMA`。
3. (36) 个配置、(72) 次 binary64 starts 的零候选记录没有区间全边界残差、无限
   Gaunt/复合尾、损失右逆或 radii polynomial；它既不证存在也不证不存在。

## 3. 选定承重候选的精确定义

固定一对非空严格嵌套障碍物

\[
D_-\Subset D_+,
\qquad
\Omega=D_+\setminus\overline{D_-},
\qquad
\Gamma_+=\partial D_+.
\tag{3.1}
\]

允许 $D_\pm$ 有有限多个 $C^\infty$ 分量，但要求

\[
X_\pm=\mathbb R^3\setminus\overline{D_\pm}
\quad\text{连通}.
\tag{3.2}
\]

令 $u_+(\cdot,d)=e^{ikd\cdot x}+u_+^s(\cdot,d)$ 是 $D_+$ 的物理总场，
$\nu_+$ 从 $D_+$ 指向 $X_+$，并置

\[
g_+(d)=\partial_{\nu_+}u_+(\cdot,d)|_{\Gamma_+},
\tag{3.3}
\]

\[
E_k(\Omega)=\ker(-\Delta_\Omega^D-k^2),
\qquad
m=\dim_{\mathbb C}E_k(\Omega),
\tag{3.4}
\]

\[
N_k=\{\partial_{\nu_+}\phi|_{\Gamma_+}:\phi\in E_k(\Omega)\},
\qquad
Z=\{d\in S^2:g_+(d)\in N_k\}.
\tag{3.5}
\]

已知的严格嵌套 criterion

\[
F(D_-;d,k)=F(D_+;d,k)
\iff g_+(d)\in N_k
\tag{3.6}
\]

只作为接口；重新证明、重命名或 factorize (3.6) 不计进展。

## 4. 主定理：固定壳层的真实平面波坏方向门

### Theorem 4.1

在 (3.1)--(3.5) 下，

\[
\boxed{|Z|\le\max\{m-1,0\}.}
\tag{4.1}
\]

若 $Z\ne\varnothing$，则

\[
\boxed{m\ge2,
\qquad
|\Omega|>\frac{8\pi^4}{3k^3}.}
\tag{4.2}
\]

若某个 $d$ 满足 $d,-d\in Z$，则

\[
\boxed{m\ge4.}
\tag{4.3}
\]

这些结论逐固定 pair 成立，不是 generic 结论，也没有把 $d$ 与几何的量词交换。

### 4.1 每个壳层分量都接触外边界，且外迹单射

任取 $\Omega$ 的连通分量 $C$。若

\[
\partial C\cap\Gamma_+=\varnothing,
\]

则 $\partial C\subset\partial D_-$，于是 $C$ 是 $X_-$ 中非空、有界、既开又闭的
子集，与 (3.2) 矛盾。因此每个 $C$ 都在一张相对开 $C^\infty$ 片上接触
$\Gamma_+$。

定义

\[
T_+:E_k(\Omega)\longrightarrow H^{-1/2}(\Gamma_+),
\qquad
T_+\phi=\partial_{\nu_+}\phi|_{\Gamma_+}.
\tag{4.4}
\]

若 $T_+\phi=0$，则每个 $C$ 所接触的外片上同时有 $\phi=0$ 和
$\partial_{\nu_+}\phi=0$。边界 Cauchy 唯一延拓逐分量给 $\phi=0$，故

\[
\boxed{T_+\text{ 单射},\qquad \dim_{\mathbb C}N_k=m.}
\tag{4.5}
\]

此处没有穿越 $D_-$ 或把一个壳层分量偷换成连通壳层。

### 4.2 单层势的内部平面波恒等式

取

\[
\Phi_k(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|},
\qquad
(S_{\Gamma_+}\rho)(x)=\int_{\Gamma_+}\Phi_k(x,y)\rho(y)\,dS_y.
\tag{4.6}
\]

外域 Green 表示和声软迹给

\[
u_+^s=-S_{\Gamma_+}g_+(d)
\quad\text{in }X_+.
\tag{4.7}
\]

以 \(+\) 表示外侧、\(-\) 表示内侧，并采用 $\nu_+$ 时，法向跳跃是

\[
\partial_{\nu_+}^{+}Sg-\partial_{\nu_+}^{-}Sg=-g.
\tag{4.8}
\]

由 (4.7)、$u_+=0$ 和 (4.8)，$Sg_+(d)-e^{ikd\cdot x}$ 在
$\Gamma_+$ 内侧具有零 Dirichlet、零 Neumann 数据。Cauchy 唯一性给出

\[
\boxed{
S_{\Gamma_+}g_+(d)=e^{ikd\cdot x}
\quad\text{in }D_+.}
\tag{4.9}
\]

这不依赖 $k^2\notin\sigma_D(D_+)$：证明使用完整 Cauchy 数据，而非内部
Dirichlet 问题的唯一可解性。

### 4.3 不同方向的 Neumann 迹线性无关

若互异 $d_1,\ldots,d_r\in S^2$ 且

\[
\sum_{j=1}^r c_jg_+(d_j)=0,
\]

则 (4.9) 给

\[
\sum_{j=1}^r c_je^{ikd_j\cdot x}=0
\quad\text{于 }D_+\text{ 的一个开分量}.
\tag{4.10}
\]

选 $v\in S^2$ 使 $d_j\cdot v$ 两两不同，把 (4.10) 限制到一条短线段；
Vandermonde 行列式非零，故所有 $c_j=0$。由 (4.5)，不同 $d\in Z$ 对应的
$\phi_d=T_+^{-1}g_+(d)$ 也线性无关。

### 4.4 共轭严格增加一维

还需排除粗界 $|Z|\le m$ 的饱和。使用下面的有限指数和引理：若

\[
P(x)=\sum_{q\in Q}a_qe^{iq\cdot x},
\qquad q\text{ 两两不同},
\qquad P(x)=O(|x|^{-1}),
\tag{4.11}
\]

则 $a_q=0$ 对所有 $q$。事实上

\[
\int_{B_R}|P|^2dx
=|B_R|\sum_q|a_q|^2+O(R),
\tag{4.12}
\]

而 (4.11) 使左边为 $O(R)$。

任取有限非空 $F=\{d_1,\dots,d_r\}\subset Z$，并固定 $d_1$。若

\[
\overline{\phi_{d_1}}
=\sum_{j=1}^r c_j\phi_{d_j},
\tag{4.13}
\]

则两边在 $\Gamma_+$ 有相同零 Dirichlet 迹和相同 Neumann 迹。只在共同物理域
$X_+$ 使用边界 UCP，得到

\[
\overline{u_+(x,d_1)}
=\sum_{j=1}^r c_ju_+(x,d_j).
\tag{4.14}
\]

散射项均为 $O(|x|^{-1})$，所以 (4.11)--(4.12) 迫使 $F$ 含 $-d_1$，
且 (4.14) 的唯一非零系数就是该方向的系数 \(1\)。于是

\[
\overline{u_+^s(\cdot,d_1)}=u_+^s(\cdot,-d_1).
\tag{4.15}
\]

左边 incoming，右边 outgoing；同一场同时满足两种 Sommerfeld 条件只能为零。
Rellich 后声软边界将要求模恒为一的 $e^{-ikd_1\cdot x}$ 在 $\Gamma_+$ 恒零，
矛盾。因此 $\overline{\phi_{d_1}}$ 严格在
$\operatorname{span}\{\phi_d:d\in F\}$ 之外。对任意有限 $F\subset Z$，

\[
|F|+1\le m.
\tag{4.16}
\]

若 $Z$ 无限，取 $m$ 个点即与 (4.16) 矛盾；故 (4.1) 得证。

### 4.5 对跖双坏方向迫使四重谱

反设 $d,-d\in Z$ 而四个向量

\[
\phi_d,\quad \phi_{-d},\quad
\overline{\phi_d},\quad\overline{\phi_{-d}}
\tag{4.17}
\]

线性相关。外边界 Cauchy UCP 把该关系合法地变成 $X_+$ 中相应四个总场的关系。
比较 $O(1)$ 的两个平面波频率后，剩余等式可写成

\[
\alpha u_+^s(\cdot,d)+\beta u_+^s(\cdot,-d)
=\alpha\overline{u_+^s(\cdot,-d)}
 +\beta\overline{u_+^s(\cdot,d)}.
\tag{4.18}
\]

左侧 outgoing，右侧 incoming，故二者都为零。Rellich 与声软边界于是给

\[
\alpha e^{ikd\cdot x}+\beta e^{-ikd\cdot x}=0
\quad\text{on }\Gamma_+.
\tag{4.19}
\]

若 $(\alpha,\beta)\ne(0,0)$，(4.19) 的实零集至多是一族离散的平行平面。一张
紧致无边界 $C^\infty$ 二维边界分量不可能包含在其中：连通性先迫使它落在单个
平面，再由 invariance of domain 排除紧致无边界嵌入。因此
$\alpha=\beta=0$，(4.17) 复线性无关，得到 (4.3)。

### 4.6 HKS 常数与严格等号排除

由 (4.1)，$Z\ne\varnothing$ 时 $m\ge2$，因而按重数排列的 Dirichlet 谱满足

\[
\lambda_2(\Omega)\le k^2.
\tag{4.20}
\]

三维 Hong--Krahn--Szegő 不等式给

\[
\lambda_2(\Omega)
\ge \pi^2\left(\frac{8\pi}{3|\Omega|}\right)^{2/3}.
\tag{4.21}
\]

故先得到

\[
|\Omega|\ge\frac{8\pi^4}{3k^3}.
\tag{4.22}
\]

HKS 的等号域（quasi-open 意义）是两个同半径球之并；该精确极值及 stability 入口见
[Brasco--Franzina](https://doi.org/10.1007/s00229-012-0582-x)。在当前
$C^\infty$ 类中，quasi-equality 可由内外球条件升级到边界的精确两球表示。
每个 $\Omega$ 分量按 §4.1 都必须接触 $\Gamma_+$。若 $\Omega$ 正是两球并，
每张连通球面被互不相交且正距离的 $\Gamma_+$、$\Gamma_-$ 分割；一旦含一片
$\Gamma_+$，整张球面都属于 $\Gamma_+$。于是两张球面全属 $\Gamma_+$，
而非空严格内障碍物的 $\Gamma_-$ 无处可在，矛盾。因此等号不可达，即 (4.2) 中
体积不等式严格；这里不要求 $\Omega$ 连通。

## 5. 终端升级的敌意反测试

### 5.1 Reciprocity 只产生零行，不产生对跖零列

令 $A=F_--F_+$ 为两个远场算子的差。一个真实入射方向的相同远场是

\[
A(\widehat x,d)=0
\quad\forall\widehat x.
\tag{5.1}
\]

声软 reciprocity 给

\[
A(\widehat x,d)=A(-d,-\widehat x),
\tag{5.2}
\]

所以 (5.1) 只推出

\[
A(-d,\eta)=0\quad\forall\eta,
\tag{5.3}
\]

即 $-d$ 的零**行**，而不是 $A(\widehat x,-d)=0$ 的零**列**。各个散射矩阵
$S_\pm$ 虽幺正，但差 $A$ 不幺正；相对矩阵 $S_+^*S_-$ 虽幺正，却一般不继承
单个障碍物的同一 reciprocity 对称。混用这两种结构是第一条终端假箭头。

### 5.2 精确 $2\times2$ 反模型

令

\[
J=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
S_+=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
S_-=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\tag{5.4}
\]

两矩阵都幺正，并满足抽象 reciprocity

\[
S_\pm^T=JS_\pm J.
\tag{5.5}
\]

但对标准基 $e_1,e_2$，

\[
S_+e_1=S_-e_1=e_2,
\qquad
S_+e_2=e_1\ne-e_1=S_-e_2.
\tag{5.6}
\]

故“一个零列 + unitarity + reciprocity \(\Rightarrow\) 对跖零列”即使在精确有限维
代数层面也是假命题。这个模型不是物理障碍物反例；它的作用恰好是证明抽象散射
恒等式不足以关闭物理原子门。

### 5.3 量词反测试

式 (4.1) 是

\[
\forall P=(D_-,D_+),\qquad |Z(P)|\le m(P)-1.
\tag{5.7}
\]

它不推出对预先固定 $d_0$ 有 $d_0\notin Z(P)$ 对所有 $P$ 成立。若一个 pair
在某方向坏，旋转整个 pair 就能把该方向送到任意预先固定方向；而 $m(P)$ 没有统一
上界。故“逐 pair 有限”不能交换成“全 pair 排除”。

相邻的一手结果也只覆盖受限范围：Stefanov--Uhlmann 证明的是固定能量、固定角度的
[局部唯一性](https://doi.org/10.1090/S0002-9939-03-07363-5)；
Ikehata 的单入射结果依赖低尺寸/正 supersolution 条件
[而非任意障碍物](https://arxiv.org/abs/1912.05139)。它们与本文件的全局开放边界
一致，不能被引用成一般全称定理。

## 6. 精确反驳的 surface-source 路线

令

\[
a=\frac{\pi}{2k},\qquad b=\frac{5\pi}{2k},\qquad
w(x)=
\begin{cases}
\dfrac{\sin(k(|x|-a))}{|x|},&a<|x|<b,\\[3pt]
0,&\text{otherwise}.
\end{cases}
\tag{6.1}
\]

弱 Green 恒等式逐号给出

\[
\mu=(-\Delta-k^2)w
=\frac{k}{b}\delta_{S_b}-\frac{k}{a}\delta_{S_a}.
\tag{6.2}
\]

因而对整个复特征二次曲面

\[
\widehat\mu(\zeta)
=(\zeta\cdot\zeta-k^2)\widehat w(\zeta)=0,
\qquad \zeta\cdot\zeta=k^2.
\tag{6.3}
\]

对每个实方向 $\eta$，$b\eta$ 是支撑的唯一、非退化、严格凸暴露点，而且该点的
面密度 $k/b\ne0$。所以

\[
\text{复特征面消失 + 唯一光滑暴露点 + 非零密度}
\Longrightarrow \mu=0
\tag{6.4}
\]

被 (6.1)--(6.3) 精确反驳；这不是有限计算。已知非辐射源理论本来也允许此类紧支撑
源，相关主文献入口可见 [Devaney](https://doi.org/10.1364/JOSAA.21.002216)。

然而 (6.2) 的外球密度是常数，其对应 regular incidence 是径向

\[
j_0(k|x|)=\frac1{4\pi}\int_{S^2}e^{ik\omega\cdot x}\,dS_\omega,
\tag{6.5}
\]

而非单个真实平面波。它没有给出 terminal counterexample；它只永久封锁不含物理
Neumann-trace provenance 的 smooth exposed-point peeling。

## 7. 主动域表示与既有结果的边界

两次独立接管审计均通过以下冻结点：对每个固定障碍物 pair，同远场当且仅当存在
共同 unbounded active field 与有限个 $H_0^1$ eigencell branches，使同一 branch
在全部 active faces 上同时满足 oriented conormal matching，且在每个物理域
$X_{D_j}$ 中没有残余 $H^{-1}_{\mathrm{loc}}$ 人工源。反向 weak gluing 重建的
incoming 部分仍是系数恰为 \(1\) 的 $e^{ikd\cdot x}$，outgoing 部分满足
Sommerfeld 条件。

因此冻结

```text
GLOBAL_ACTIVE_DOMAIN_REPRESENTATION_PROVED
```

但不冻结 `ACTIVE_PRODUCT_EMPTY`。判定该主动乘积是否含非平凡元素与终端问题等强；
再次命名它不算进展。固定角度局部唯一性确实已给差异分支 Dirichlet eigencell，故
“eigenfunction in every discrepancy component”和由 Faber--Krahn 推出的有限分支数
只登记为 prior art/rediscovery，而非本轮新颖性。

文献敌审还拒绝两条提升：固定角度远场的单个无穷远极限不能恢复任意 finite-pole
Green 函数；共同外域中的相等也不能跨过障碍物取得另一侧 Cauchy 数据。故表面声称
一般 fixed-angle 全局唯一性的论证不能替代本文件缺失的物理原子门。

## 8. 构造分叉的无限维认证结果

紧源 ansatz

\[
U_\sigma=e^{ikd\cdot x}-r_0^2
\int_{S^2}\Phi_k(x-c-r_0\eta)\sigma(\eta)\,dS_\eta
\tag{8.1}
\]

确实具有精确真实平面波 incoming 部分和 classical outgoing 余项。若能找到两个
严格嵌套径向图 $X_\pm$ 使 $U_\sigma|_{X_\pm}=0$，就会立即成为终端反例。
但所给计算只搜索了有限配置，返回零候选；更重要的是没有

\[
\|(I-P_N)R\|\text{ 的可求和严格尾界},
\tag{8.2}
\]

没有 gauge 后的无限维 inverse，也没有 interval Newton/radii polynomial。故 (8.1)
只保留为终端等价的构造坐标，不保留为候选根。有限 Herglotz/partial-wave 双结点种子
也被 incoming Wronskian 全尾提取器排除，因为真实平面波在每个角动量阶都有指定的
非零入射通道。

## 9. 双重非作者敌审

| 候选 | 敌审一 | 敌审二 | 最终作用域 |
|---|---|---|---|
| (4.1) 坏方向计数 | 单层势、Cauchy UCP、有限指数和：`PASS` | 散射矩阵的点原子/光滑核分解：`PASS` | 固定 pair；不交换量词 |
| (4.2) 严格体积门 | HKS equality + 内外边界定向：`PASS` | HKS equality + 每个分量接触 $\Gamma_+$：`REPAIR/PASS` | 允许 $\Omega$ 不连通 |
| (4.3) 对跖四重门 | 四个复场 incoming/outgoing 分解：`PASS` | 四个实/虚谱态及平面零集：`PASS` | 不证明对跖坏方向存在 |
| (6.4) 暴露点剥离 | 弱 Green 号、复特征面、暴露点逐项：`PASS AS REFUTATION` | 独立 Fourier--Laplace 与物理 provenance：`PASS AS REFUTATION` | 不是 plane-wave CE |
| 全局主动域表示 | capacity/face/reverse gluing 接管：`PASS` | 独立 solid-hull 与 $H^{-1}_{\rm loc}$ 审计：`PASS` | 仅为 iff representation |
| finite source-core | 无区间尾：`REJECT` | 无无限维 inverse：`REJECT` | 不进入 certified ledger |

本轮产生的审计证据哈希为：

| 审计证据 | SHA-256 |
|---|---|
| 主作者深挖 | `7c22ddea855855c80ab60cb18ef143b88998046c2c0cdf141992e6343133e5c0` |
| 非作者敌审一 | `ea700858bbaaf072c7305a979d32776664c8b0a7149ad8f1f4bae92fcea5b25a` |
| 非作者敌审二 | `a4c83012d9e3206c32d18841574da58eb6b9a2c67b97f80100c77140aabcbbd5` |
| 强化交叉审计一 | `e5ea12130e9b90611f2778876a856451a62a0434184cc10c4ba2f2fe3566f495` |
| 强化交叉审计二 | `bad095e58bdfe54d68a54c185f7ef6a2874ac14492e3d8c310964c2cd5e3f1ca` |

没有以“同一 packet 自证”为双审，也没有把有限模式计算列为审计通过。

## 10. 更新后的 certified / blocked ledger

### CERTIFIED

1. `GLOBAL_ACTIVE_DOMAIN_REPRESENTATION_PROVED`，严格限于充要表示。
2. 对碰撞严格嵌套 pair，跨 $\Gamma_+$ 的 Cauchy gluing 给出 $X_-$ 上的非零实解析
   Helmholtz 场；因此 $\Gamma_+$ 的每个分量实解析（上一 checkpoint 保留）。
3. `FIXED_PAIR_BAD_DIRECTION_BOUND`：式 (4.1)。
4. `GENUINE_SHELL_STRICT_HKS_GATE`：式 (4.2)，允许多分量壳层。
5. `ANTIPODAL_BAD_PAIR_MULTIPLICITY_FOUR`：式 (4.3)。
6. 同心球、简单壳层本征值、以及连续对称群能移动入射方向的固定 pair 被排除。
7. 双球面源 (6.2) 精确反驳一般 smooth exposed-point characteristic peeling。

### BLOCKED / REFUTED

1. `PAIRWISE_FINITE_Z => UNIVERSAL_Z_EMPTY`：量词错误，见 (5.7)。
2. `RECIPROCITY + UNITARITY => ANTIPODAL_ZERO_COLUMN`：被 (5.4)--(5.6) 反驳。
3. `DELTA_d_IN_L2_KERNEL`：
   $\delta_d\in\mathcal D'(S^2)\setminus L^2(S^2)$，不得调用 $L^2$ Fredholm 核。
4. `SMOOTH_EXPOSED_POINT_PEELING`：被 (6.1)--(6.3) 精确反驳。
5. `NONRADIATING_DOUBLE_SPHERE_SOURCE => TRUE_PLANE_WAVE_COLLISION`：现有密度的
   incoming provenance 是 $j_0$，不是 $e^{ikd\cdot x}$。
6. `ACTIVE_DOMAIN_IFF => ACTIVE_PRODUCT_EMPTY`：与终端问题等强。
7. `FINITE_SOURCE_CORE_RESIDUAL => EXACT_ROOT`：缺失 (8.2) 及无限维 inverse。
8. `FIXED_ANGLE_FAR_FIELD => FINITE_POLE_GREEN_EQUALITY`：远极限只给一个方向的
   leading coefficient；量词提升非法。

## 11. 唯一剩余终端箭头

本轮只留下一个、并明确标记为与严格嵌套终端门等强的箭头：

\[
\boxed{
\begin{aligned}
&\mathsf{ANALYTIC\_DOUBLE\_NODAL\_SHEET\_ATOM\_GATE}_{012}:\\
&\text{对任意非空 }D_-\Subset D_+\text{，是否不可能存在 classical outgoing }w
\text{ 使}\\
&U=e^{ikd\cdot x}+w
\quad\text{在 }X_-\text{ 解 Helmholtz，且}\quad
U|_{\partial D_-}=U|_{\partial D_+}=0?
\end{aligned}}
\tag{11.1}
\]

若全称排除 (11.1)，则严格嵌套门关闭，随后必须继续严格非嵌套主动乘积；若给出一个
实例，则 (3.6) 立即产生同一真实平面波的 `TERMINAL_COUNTEREXAMPLE`。当前没有把
(11.1) 的重述称作降阶，也没有第二条“第一未证箭头”。

## 12. 终端依赖图

```mermaid
flowchart TD
    T["固定 k,d 的一般 C∞ 单远场终端目标"]
    R["GLOBAL ACTIVE-DOMAIN REPRESENTATION"]
    N["严格嵌套 active product"]
    S["严格非嵌套 seam/pocket active product"]
    C1["|Z|≤m-1"]
    C2["碰撞 => |Ω|>8π⁴/(3k³)"]
    C3["d,-d 均坏 => m≥4"]
    RED["唯一红边：ANALYTIC DOUBLE NODAL SHEET ATOM GATE"]
    CE["一个实例 => TERMINAL_COUNTEREXAMPLE"]
    NX["全称排除 => 转入非嵌套门"]

    T --> R
    R --> N
    R --> S
    N --> C1 --> RED
    N --> C2 --> RED
    N --> C3 --> RED
    RED -->|存在| CE
    RED -->|全称不存在| NX
    S --> T
```

## 13. 法向、共轭、空间与量词审计

| 项目 | 本文件采用的精确规则 | 状态 |
|---|---|---|
| 法向 | $\nu_+$ 从 $D_+$ 指向外域；单层跳跃为 $\partial_\nu^+S-\partial_\nu^-S=-I$ | 已核对 |
| 共轭 | outgoing 场的共轭是 incoming 场；从不冒充另一物理 outgoing 场 | 已核对 |
| common PDE domain | 边界 UCP 只在 (X_+)；跨外边界 gluing 只在合法 (X_-) | 已核对 |
| 壳层分量 | 不假设 $\Omega$ 连通；每个分量接触 $\Gamma_+$ | 已证明 |
| 谱空间 | $E_k\subset H_0^1(\Omega)$，$m$ 为复维数；实算子保证共轭闭合 | 已核对 |
| 原子通道 | $\delta_d$ 只在分布通道理解，不放进 $L^2$ kernel | 已核对 |
| 真实入射 | incoming 系数固定为单个 $e^{ikd\cdot x}$，不是 Herglotz 替代 | 已核对 |
| 辐射 | 所有物理 scattered fields 为 classical Sommerfeld outgoing | 已核对 |
| connected exterior | 对 $D_\pm$ 分别要求；用于分量接触及 HKS 等号排除 | 已核对 |
| 量词 | 先固定 pair 后数 (Z(P))；不交换成对所有 pair 的共同方向命题 | 已核对 |
| 数值 | 有限搜索未进入任何存在/不存在结论 | 已核对 |

## 14. 原子门续攻：两条证明轨

本节只记录本次续攻的新推导，不重新登记既往 routes。两条证明轨互不以对方结论为
前提。

### 14.1 P1：逐壳层分支的二重谱、体积、宽度与相位拓扑门

假设冻结门中所求 \(U=e^{ikd\cdot x}+w\) 存在，并写

\[
U=u+iv,\qquad
\Omega=D_+\setminus\overline{D_-}=\coprod_j\Omega_j.
\tag{14.1}
\]

对任意非零 \((a,b)\in\mathbb R^2\)，若
\(au+bv\) 在 \(X_-\) 的一个非空开集恒零，则连通 \(X_-\) 中的 UCP 使它全域为零，
即 \(U\) 可乘常相位成为实函数。但

\[
J[U]:=\Im(\overline U\nabla U)=kd+O(|x|^{-1})
\tag{14.2}
\]

沿无穷远不为零，矛盾。因此对**每个**壳层分支，

\[
u|_{\Omega_j},v|_{\Omega_j}\in
\ker(-\Delta_{\Omega_j}^D-k^2)
\quad\text{实线性无关}.
\tag{14.3}
\]

因为连通域第一 Dirichlet 特征值单重，按重数排列有

\[
\boxed{
\lambda_1(\Omega_j)<k^2,\qquad
\lambda_3(\Omega_j)\le k^2.}
\tag{14.4}
\]

Hong--Krahn--Szegő 等号类是两个等球的不交并，故对连通 \(\Omega_j\)

\[
\boxed{
|\Omega_j|>\frac{8\pi^4}{3k^3}.}
\tag{14.5}
\]

沿任意 \(e\in S^2\) 切片的一维 Dirichlet Poincaré 不等式又给

\[
\lambda_1(\Omega_j)\ge
\frac{\pi^2}{L_e(\Omega_j)^2},
\qquad
\boxed{L_e(\Omega_j)>\frac{\pi}{k}.}
\tag{14.6}
\]

这里每条直线的截面可有多个区间；逐区间使用 Poincaré 后求和即可，不要求凸性。

还有一个独立相位结论。若 \(U\ne0\) 于 \(\Omega_j\)，并且
\(U/|U|=e^{i\theta}\) 有全局实提升，则

\[
\operatorname{div}(|U|^2\nabla\theta)=0.
\tag{14.7}
\]

用边界截断 \(\chi_\varepsilon\) 与相位截断 \(T_M(\theta)\) 测试，先令
\(\varepsilon\downarrow0\)，再令 \(M\uparrow\infty\)，利用
\(|U(x)|\le C\operatorname{dist}(x,\partial\Omega_j)\)，得到

\[
\int_{\Omega_j}|U|^2|\nabla\theta|^2=0.
\tag{14.8}
\]

这又迫使常相位，和 (14.2) 矛盾。因此每个分支必满足：

\[
\boxed{
\text{内部有共同零点 }U=0
\quad\text{或}\quad
U/|U|\text{ 有非平凡相位绕数}.}
\tag{14.9}
\]

特别地，简单连通分支必含内部共同零点。外人工零面
\(\partial D_+\Subset X_-\) 上，\(q_+=\partial_{\nu_+}U\ne0\) 的集合开且稠密，
并且该集合上的 \(\partial D_+\) 实解析；不能把这句话扩张到真实边界
\(\partial D_-\) 或 \(q_+=0\) 的临界集。

通量 no-go 在一条精确等式处失败。总场外通量为零，但

\[
\lim_{R\to\infty}
\int_{\partial B_R}\Im(\overline w\,\partial_rw)
=k\|w_\infty\|_{L^2(S^2)}^2
\tag{14.10}
\]

被 incident--scattered 交叉项
\(-k\|w_\infty\|_2^2\) 精确抵消。因此不能从正 outgoing 通量推出矛盾。

### 14.2 P2：严格正的原子频率 crossing 仍不排除一次回相

采用

\[
w_D(r\widehat x;d,k)
=\frac{e^{ikr}}r f_D(\widehat x,d;k)+O(r^{-2}),
\qquad
S_D=I+\frac{ik}{2\pi}F_D.
\tag{14.11}
\]

令 \(R(k)=S_+(k)^*S_-(k)=I+K(k)\)。候选在 \(k=k_0\) 给
\(K(k_0;\cdot,d)=0\)。若

\[
h=\partial_k(f_--f_+)(\cdot,d;k_0),
\qquad
M=\int_\Omega|U|^2\,dx,
\tag{14.12}
\]

则对频率导数场作 Green 相减，公共外域消去，得到

\[
\int_{\partial B_R}
(\overline U\,\partial_rW-W\partial_r\overline U)\,dS
\longrightarrow -2k_0M.
\tag{14.13}
\]

stationary phase 与 outgoing--outgoing Wronskian 分别给

\[
-4\pi h(d)
+2ik_0\int_{S^2}h(\widehat x)
\overline{f(\widehat x,d;k_0)}\,dS
=-2k_0M.
\tag{14.14}
\]

因而

\[
(S_+^*h)(d)=\frac{k_0}{2\pi}M,
\qquad
\boxed{
-i\,\partial_kK(k_0;d,d)
=\frac{k_0^2}{4\pi^2}M>0.}
\tag{14.15}
\]

左侧是 smoothing kernel 的合法对角值，不是
\(\langle K'\delta_d,\delta_d\rangle_{L^2}\)。式 (14.15) 说明固定 pair、固定
\(d\) 的碰撞频率孤立；它不说明该频率不存在。

reciprocity 也只给

\[
K(\cdot,d)=0\Longrightarrow\text{对跖零行},
\tag{14.16}
\]

时间反演产生的第二广义入射是
\(\delta_{-d}+C^\infty\)，不是纯 \(\delta_{-d}\)。

为敌意检验“正 crossing + 因果性必矛盾”，取正交秩一投影 \(P_g,P_f\)，其中
\(g(d)\ne0,f(d)=0\)，并置

\[
\mathcal R(z)=I+
(e^{2\pi iz/k_0}-1)P_g+
(e^{\pi iz/k_0}-1)P_f.
\tag{14.17}
\]

它在实轴幺正，核光滑且 reciprocal，在上半平面收缩，并有非负
Wigner--Smith 算子；但

\[
(\mathcal R(k_0)-I)\delta_d=0,\qquad
-i\partial_k(\mathcal R-I)(k_0;d,d)
=\frac{2\pi}{k_0}|g(d)|^2>0.
\tag{14.18}
\]

这是抽象结构反模型，不是物理障碍物。它严格封锁“仅由 unitarity / reciprocity /
Schur causality / 正 time delay 推出原子列不可能”的升级。实际 relative
scattering 的复频 Schur 延拓并未被假定。

## 15. 原子门续攻：两条构造/反证轨

### 15.1 C1：自由边界、quadrature 与可分离构造的精确子类

现有 hybrid Helmholtz quadrature-domain 变分构造在有界 Lipschitz ambient 域
\(\mathcal O\) 的获证区满足

\[
k^2<\lambda_1(\mathcal O).
\tag{15.1}
\]

若它在 \(\mathcal O\) 内产生目标双零壳
\(A=D_+\setminus\overline{D_-}\subset\mathcal O\)，则

\[
\lambda_1(A)\le k^2
\quad\text{而}\quad
\lambda_1(A)\ge\lambda_1(\mathcal O)>k^2,
\tag{15.2}
\]

矛盾。故只关闭该论文已证明的 coercive regime，不关闭未知的非 coercive
复自由边界。相关一手入口为
[Helmholtz quadrature domains](https://arxiv.org/abs/2204.13934) 和
[hybrid free-boundary minimization](https://arxiv.org/abs/2303.12605)。

若 \(\Gamma_+\) 实解析，则外物理场的 Cauchy 数据 \((0,q_+)\) 可由
Cauchy--Kowalevski 向内延拓，再把更深处误差写成 compact source：

\[
f=(\Delta+k^2)\widetilde w,\qquad
\widetilde w=R_k^+f.
\tag{15.3}
\]

所以“一张外零面 + 精确真实平面波尾”可以完成；一旦 \((0,q_+)\) 固定，改变更深
source 不能改变壳层 inward continuation。缺失的仍是该固定 continuation 的第二张
闭零面。把 \(\Re q_+,\Im q_+\) 写成正函数之差并不能调用 nonlinear hybrid
quadrature theorem 来实现一张预先固定的共同自由边界；这一旧升级已被敌审删除。

另有三个完整子类 no-go：

1. 有限多个点、有限阶 outgoing multipoles 若在一张包围所有源的球面上与平面波
   相消，则外唯一性迫使它等于球的完整散射场。后者解析延拓到穿孔空间，并在球心
   含任意大角阶的不可去奇点；有限多极只有有限角尾，矛盾。
2. 任意两个不同球都不可能。异心时由两球散射场在删去两中心的连通域相等产生
   “一侧解析、另一侧不可去奇异”的矛盾；同心时 \(\ell=0\) 先给
   \(k(b-a)\in\pi\mathbb Z\)，\(\ell=1\) determinant 随即非零。
3. 平面波的抛物坐标单分离族中，第二解在无界半轴有 logarithmic singularity；
   即使形式上忽略奇性，闭合所需支仍含 \(e^{-ikr}/r\) incoming 尾。

### 15.2 C2：active cloak 与 Runge 复零面导入的精确失败

单 outgoing monopole

\[
U=e^{ikd\cdot x}+A\frac{e^{ik|x-y|}}{4\pi|x-y|}
\tag{15.4}
\]

若在一张连通嵌入闭面 \(S\) 为零，取模迫使
\(|x-y|=|A|/(4\pi)\)。invariance of domain 使 \(S\) 等于整球面；球面上
monopole 是常数而平面波不是，矛盾。因此该模型连第一张闭零面都没有。

若一个 exact active cloak 的总场在同一连通 source-free 域的三维开集恒零，UCP
会使其一直零到无穷远，与 \(e^{ikd\cdot x}+O(r^{-1})\) 矛盾。已知离散多极
active-cloak 构造分别在被 devices 隔开的有效区域陈述 interior cancellation 与
exterior silence，不能删除其源/有效域拓扑后放进连通 \(X_-\)；参见
[Norris--Amirkulova--Parnell](https://arxiv.org/abs/1207.4801)。

最后，复零超曲面不受普通 Runge 小扰动保护。精确反例为

\[
U_0=\sin(kx_1),\qquad
U_\varepsilon=\sin(kx_1)+i\varepsilon\cos(kx_1).
\tag{15.5}
\]

二者均解 Helmholtz，且 \(U_\varepsilon\to U_0\) 于
\(C^\infty_{\rm loc}\)，但 \(\varepsilon\ne0\) 时共同零集为空。在一般零面正则片，
实法向图 \(h\) 的一阶式

\[
q h+\delta U=0,\qquad h\in\mathbb R
\tag{15.6}
\]

还要求逐点相位兼容

\[
\Im(\delta U\,\overline q)=0.
\tag{15.7}
\]

Runge 范数逼近不提供 (15.7)。因此 Herglotz/局部复零面不能仅靠近似提升成真实
平面波双零面。

## 16. 三重非作者敌审与修复结果

作者角色与敌审角色严格分离。每条保留轨至少由两名非作者检查：

| 对象 | 非作者审计 | 最终裁决 |
|---|---|---|
| P1 边界/谱轨 | 构造作者 B；散射作者 C | PASS |
| P2 散射 crossing 轨 | 边界作者 A；构造作者 B | PASS_AFTER_REPAIR |
| C1 自由边界构造轨 | 边界作者 A；散射作者 C | PASS_AFTER_REPAIR |
| C2 active-cloak/Runge 轨 | 边界作者 A；构造作者 B；散射作者 C | PASS_AFTER_REPAIR |

敌审实际删除或修复了以下承重错误，而不是只作赞同投票：

1. 删除“正密度之差 \(\Rightarrow\) 同一预定边界的 hybrid realization”；
2. 给 pure-boundary identity 加上
   \(\operatorname{supp}f\Subset D_-\)；
3. 把二维 active-cloak 文献的有效域叙述从未经证明的三维拓扑断言中分离；
4. 修正 \(S_+(z)^*\) 的反全纯类型，不把实轴 relative matrix 冒充已证 Schur
   延拓；
5. 冻结 Weyl pole 的谱变量、法向及
   \((\lambda-\lambda_0)^{-1}\) 号约定；
6. 把 \(|Z|\le m-1\) 在 \(m=0\) 时修为
   \(|Z|\le\max\{m-1,0\}\)；
7. 删除“闭曲面的 \(d\cdot\nu\) 在任一开片不能同号”的假句，正确说法仅是整张
   闭曲面不能保持同一严格号。

最终证据哈希：

| 文件 | SHA-256 |
|---|---|
| P1 | 15ea1945f2de21e905dae050622c8a21d3738d83545e1ebea9f679ac7f78caa8 |
| P2 | 92e828329632892a59677d832b23de4e5dd44f079cc77b24b8364a9b24d9bfd2 |
| C1 | ed343d337f5fe274bcf6dc4c4d2be753a2349315c099b59fbc6579ec2a6ec537 |
| C2 | 6745f1a76816a5d08627d68bf6b10dc63b10101f77baf17b35c25889f21ac2a2 |
| 敌审 A | 61b2578eaff23631c8be8d8b430414e1232713f4c1b1b3e0a28fb8fdc23e0b52 |
| 敌审 B | aa245d37204e53767420fd2c29c2eb172a6fd7ae0f8da423ae9421b18a68b1f0 |
| 敌审 C | 39b0b370e639d39edf39d17f1404347002baaae528ce591b21978b16208bcc1a |

这些哈希对应修复前后的审计快照；最终主文件只采用审计明确通过且已执行修补的式子。

## 17. 本次续攻裁决

\[
\boxed{\texttt{CHECKPOINT\_NOT\_GOAL\_COMPLETE}.}
\tag{17.1}
\]

两条证明轨都未推出全称不存在；两条构造/反证轨都没有产生 admissible exact root。
本轮新闭合的是若干真正子类及必要条件，不是等价 range 重命名。唯一承重箭头仍是
第 11 节 (11.1)，其精确量词没有改变：

\[
\begin{gathered}
\text{固定 }k>0,d\in S^2,\text{ 是否存在非空 }
D_-\Subset D_+,\ X_\pm\text{ 连通，}\\
U=e^{ikd\cdot x}+w,\quad w\text{ classical Sommerfeld outgoing},\\
(\Delta+k^2)U=0\text{ in }X_-,
\qquad U|_{\partial D_-\cup\partial D_+}=0?
\end{gathered}
\tag{17.2}
\]

一个实例立即是终端反例；全称排除只关闭 strict-nested fork，随后仍须处理 nonnested
simultaneous active-product fork。因此当前既不是终端唯一性，也不是终端反例。

流程图：

    真实平面波双闭零面门
      ├─ P1：逐分支二重谱/体积/宽度/相位门 ─┐
      ├─ P2：正原子 crossing；抽象回相反模型 ├─ 三重非作者敌审
      ├─ C1：quadrature、球/有限多极子类关闭 ┤
      └─ C2：monopole、open cloak、Runge 关闭 ┘
                         │
                         ▼
             一般非球 multiple-eigenvalue continuation
                  ├─ 存在：TERMINAL_COUNTEREXAMPLE
                  └─ 全称不存在：转入 nonnested fork

## 18. 持久化继续状态

```text
TARGET_HASH = 71c450f9fe712c4ecd633a195ea12b72371c04de58007988ea0f1da380a5c682
CURRENT_STAGE = STRICT_NESTED_MINIMAL_ACTIVE_PRODUCT
CURRENT_TERMINAL_FORK = N = STRICT_NESTED_MINIMAL_ACTIVE_PRODUCT
CURRENT_LOAD_BEARING_STATEMENT = ANALYTIC_DOUBLE_NODAL_SHEET_ATOM_GATE_012

CERTIFIED_CHECKPOINTS = {
  GLOBAL_ACTIVE_DOMAIN_REPRESENTATION_PROVED: REPRESENTATION_ONLY,
  FIXED_PAIR_BAD_DIRECTION_BOUND: |Z| <= max(m-1,0),
  GENUINE_SHELL_STRICT_HKS_GATE: |Omega| > 8*pi^4/(3*k^3),
  ANTIPODAL_BAD_PAIR_MULTIPLICITY_FOUR: m >= 4,
  PER_COMPONENT_DOUBLE_RESONANCE: dim_R E_j(k^2) >= 2 AND lambda_3(Omega_j) <= k^2,
  PER_COMPONENT_STRICT_SIZE_GATE:
    |Omega_j| > 8*pi^4/(3*k^3) AND L_e(Omega_j) > pi/k FOR ALL e,
  PHASE_TOPOLOGY_GATE:
    EACH Omega_j HAS AN INTERIOR U-ZERO OR NONTRIVIAL PHASE WINDING,
  POSITIVE_ATOMIC_FREQUENCY_CROSSING:
    -i partial_k K(k0;d,d) = k0^2 ||U||^2_L2(Omega)/(4*pi^2) > 0,
  QUADRATURE_COERCIVE_REGIME_EXCLUDED,
  FINITE_MULTIPOLES_WITH_A_SPHERICAL_ZERO_FACE_EXCLUDED,
  ALL_DISTINCT_DOUBLE_SPHERES_EXCLUDED,
  SINGLE_MONOPOLE_CLOSED_ZERO_SHEET_EXCLUDED,
  CONNECTED_SOURCE_FREE_OPEN_CLOAK_IMPORT_EXCLUDED,
  COMPLEX_NODAL_PERSISTENCE_FROM_NORM_APPROXIMATION_REFUTED
}

BLOCK_REGISTRY = {
  PAIRWISE_FINITE_Z_IMPLIES_UNIVERSAL_Z_EMPTY: FALSE_QUANTIFIER,
  RECIPROCITY_PLUS_UNITARITY_IMPLIES_ANTIPODAL_ZERO_COLUMN: REFUTED,
  DELTA_d_IN_L2_KERNEL: TYPE_ERROR,
  SMOOTH_EXPOSED_POINT_PEELING: REFUTED,
  NONRADIATING_OR_HERGLOTZ_SOURCE_IMPLIES_TRUE_PLANE_WAVE_COLLISION: FALSE_PROVENANCE,
  ACTIVE_DOMAIN_IFF_IMPLIES_ACTIVE_PRODUCT_EMPTY: TERMINAL_EQUIVALENT,
  FINITE_SOURCE_CORE_RESIDUAL_IMPLIES_EXACT_ROOT: NO_INFINITE_TAIL,
  TOTAL_CURRENT_EQUALS_POSITIVE_SCATTERED_FLUX: FALSE_CROSS_TERM,
  POSITIVE_CROSSING_IMPLIES_NO_RETURN_TO_ONE: REFUTED_BY_EXACT_INNER_MODEL,
  POSITIVE_DENSITY_DECOMPOSITION_IMPLIES_COMMON_HYBRID_FREE_BOUNDARY: FALSE,
  RUNGE_SMALL_ERROR_IMPLIES_COMPLEX_ZERO_SHEET_PERSISTENCE: FALSE_BY_EXACT_PDE_MODEL,
  TWO_DIMENSIONAL_ACTIVE_CLOAK_IMPLIES_THREE_DIMENSIONAL_CONNECTED_EXTERIOR_CE:
    FALSE_DOMAIN_TOPOLOGY
}

AUTHOR_PROOF_STATES = {
  SINGLE_LAYER_CAUCHY_PROOF: COMPLETE,
  FIXED_PAIR_DIRECTION_COUNT: COMPLETE,
  STRICT_HKS_GATE: COMPLETE,
  ANTIPODAL_MULTIPLICITY_FOUR: COMPLETE,
  TERMINAL_RECIPROCITY_UPGRADE: REFUTED_BY_EXACT_ALGEBRAIC_MODEL,
  P1_BOUNDARY_SPECTRAL_PROOF:
    COMPLETE_AS_NECESSARY_CONDITIONS_NOT_UNIVERSAL_EXCLUSION,
  P2_SCATTERING_CROSSING_PROOF:
    COMPLETE_AS_POSITIVE_ISOLATED_CROSSING_NOT_UNIVERSAL_EXCLUSION
}

CONSTRUCTION_STATE = {
  EXACT_TRUE_PLANE_WAVE_ROOT: NONE,
  HERGLOTZ_OR_PARTIAL_WAVE_SEEDS: REJECTED_AS_WRONG_INCIDENCE,
  FINITE_SOURCE_CORE_SEARCH: REJECTED_WITHOUT_INFINITE_TAIL,
  DOUBLE_SPHERE_SURFACE_SOURCE: EXACT_BUT_NONPHYSICAL_INCIDENCE,
  C1_FREE_BOUNDARY_TRACK:
    NO_ROOT__COERCIVE_QUADRATURE_AND_SPHERICAL_FINITE_MULTIPOLE_SUBCLASSES_EXCLUDED,
  C2_ACTIVE_CLOAK_TRACK:
    NO_ROOT__MONOPOLE_OPEN_CLOAK_AND_PLAIN_RUNGE_IMPORTS_EXCLUDED
}

HOSTILE_AUDIT_STATES = {
  PRINCIPAL_CANDIDATE: PASS_BY_TWO_NONAUTHORS,
  STRICT_EQUALITY_REPAIR: PASS_BY_TWO_NONAUTHORS,
  ANTIPODAL_REPAIR: PASS_BY_TWO_NONAUTHORS,
  ACTIVE_DOMAIN_REPRESENTATION: PASS_AS_REPRESENTATION_ONLY,
  P1: PASS_BY_C1_AUTHOR_AND_P2_AUTHOR,
  P2: PASS_AFTER_REPAIR_BY_P1_AUTHOR_AND_C1_AUTHOR,
  C1: PASS_AFTER_REPAIR_BY_P1_AUTHOR_AND_P2_AUTHOR,
  C2: PASS_AFTER_REPAIR_BY_THREE_NONAUTHORS
}

FIRST_FALSE_LINE =
  A(·,d)=0 + reciprocity + unitarity => A(·,-d)=0.

FIRST_UNPROVED_ARROW = equation (11.1),
  ANALYTIC_DOUBLE_NODAL_SHEET_ATOM_GATE_012.

QUANTIFIER_LEDGER = {
  k: FIXED_POSITIVE,
  d: FIXED_TRUE_PLANE_WAVE_DIRECTION_AT_TERMINAL_TARGET,
  pair_in_Theorem_4_1: FIXED_BEFORE_Z_IS_COUNTED,
  obstacles: BOUNDED_C_INFINITY_WITH_CONNECTED_EXTERIORS,
  components: FINITE_BUT_NOT_ASSUMED_SINGLE,
  shell: MAY_BE_DISCONNECTED,
  per_component_claims: FOR_EVERY_CONNECTED_SHELL_COMPONENT,
  incidence: EXACT_SINGLE_PLANE_WAVE_WITH_COEFFICIENT_ONE,
  radiation: CLASSICAL_SOMMERFELD_OUTGOING,
  construction_searches: NO_FINITE_TRUNCATION_PROMOTED,
  conclusion: STRICT_NESTED_NECESSARY_CONDITIONS_AND_SUBCLASS_NO_GOS_ONLY,
  general_nonnested_class: NOT_DECIDED
}
```

续攻后的精确停点是：任何候选的**每个**壳层分支都必须在 \(k^2\) 具有至少二重实
谱、满足 (14.5)--(14.6)，并通过 (14.9) 的相位拓扑门；相对散射原子列还必须具有
(14.15) 的严格正孤立 crossing。现有 quadrature coercive 构造、球/有限多极、
单 monopole、open-set active cloak 导入及普通 Runge persistence 均已被严格关闭。
一般非球形 multiple-eigenvalue inward continuation 仍未被证明为空，也没有找到
其中的 exact root。因此终端问题仍未解决。
