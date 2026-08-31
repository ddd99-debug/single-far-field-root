# ROUND010：深度纪元 2——匿名包吸收与可见切触接缝排除

> **目标哈希**：`71c450f9fe712c4ecd633a195ea12b72371c04de58007988ea0f1da380a5c682`  
> **纪元裁决**：`LOAD_BEARING_LEMMA_PROVED`  
> **终局裁决**：`TERMINAL_UNIQUENESS = NOT_PROVED`；`TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED`

## 1. EXECUTIVE DECISION

本纪元只选择 **`SEAM_GATE`**。承重命题是一个严格小于终局接缝门、因而可被
独立证伪的局部命题：在公共无界域可见的一侧，两个不同的光滑声软零面不能
以同一切平面相接，只要第二零面有相对开片逼近接触点。

该命题本轮得到两套作者证明及两套非作者敌审。它覆盖有限阶切触、平坦剥离、
振荡剥离以及正密度并非必需的稀疏开 ownership cells；但它不覆盖隐藏在另一
障碍物内部的接触、只有点列而没有相对开零片的接触、局部重合，或横截有理角
接缝。因此它关闭的是一个真实的局部箭头，不是把一般接缝门换名。

六个输入只按内容哈希登记。未把任何包的终端判断当作证据；只保留下面经
逐式重证的局部引理。没有新增第二条路线族。

```mermaid
flowchart TD
    A["相同完整远场"] --> B["公共无界域 G 中同一场"]
    B --> C{"接触片对该物理场可见?"}
    C -->|"是：同切平面"| D["本纪元：不可能"]
    C -->|"是：横截"| E["临界结点；有理角仍存活"]
    C -->|"否"| F["隐藏/口袋接缝仍存活"]
    E --> G["全局弱粘合 compiler 尚缺"]
    F --> G
```

## 2. 匿名登记与最小吸收

两名非作者审稿人 `H1`、`H2` 各自收到完全相同的中性胶囊；胶囊只含哈希、
公式和声称，不含文件名、作者身份或窗口类型。下表不是路线扩张，而是本次
强制的六包去留记录。

| 匿名包 | SHA-256 | 具体机制 | 仅保留的局部完整内容 | 终端处置 | 敌审 |
|---|---|---|---|---|---|
| `A` | `91704e02e8d014040c5b9bd914ac8adc81f84cc0fe129940ff7c1d9fa52d1249` | 严格嵌套壳层的外 Neumann 迹范围、分布入射因子分解 | 嵌套同远场 iff 迹属于有限维壳层范围；迹单射；重数至少二；固定几何坏方向有限；同心球全尾排除 | `Q\delta_d=0\Rightarrow\bot` 与原嵌套门等价，拒绝作为进展 | `H1,H2` |
| `B` | `3f4b20a2b2eff4937b6b9fbcce5f4b047cb02d7e4e7898d1e64c8b36a2d12ad6` | 可见 ownership seam 的切触/横截结点几何 | 本文定理 3.1；干净横截点的临界性与有理角必要性（只在公共场合法的一侧） | 同步物理 Neumann-range 判定仍是接缝门本身 | `H1,H2` |
| `C` | `5017f3dc06b981f9d9deecef35899d242396bb28c69010368257e238adc23b92` | 公共 outgoing source-core 与两径向图的平方自由边界系统 | 仅保留条件命题：精确解析零连同辐射尾和几何裕量会给出真平面波反例；且 \(U(M\pm G)=F_0\pm GF_1\) | 无 seed、无经认证的逆算子界/存在证书；它是未证的充分 ansatz，不是等价归约 | `H1,H2` |
| `D` | `0dbc50d33e977258d4bb13caa51d5c38e4d116cd292c7b81e29075271261e635` | Herglotz 驻波横向 Kato 分支的 Joukowski edge / Landau / PL 路线 | 只保留固定 \(n\)、\(w\ne0\) 的 Legendre--Joukowski 极限；其余局部代数不交叉授粉 | 缺共同扩张复域、全模 Kato/conormal 尾、可达 cycle 与总 period；更未跨过真实平面波端点，终端候选拒绝 | `H1,H2` |
| `E` | `fa47457a3202cf1feb54677a4d447e6ec228fae62b0dbf381d35baafb4a1819c` | 一级文献 theorem-subsumption | 只保留逻辑护栏：发现证明缺口不等于证明命题为假；该包仅作检索索引 | 胶囊没有原定理全文，两个匿名敌审均拒绝认证具体 subsumption；不进入承重证明 | `H1,H2` |
| `F` | `c8245d71c96b6189f53515f4fd64fcded906338f864a492c060b0a6f2379acea` | 多分量 no-seam laminar forest 与 active-product range compiler | 在原文的有限标准光滑分量、连通物理外域假设下，`L-GEOM010`、Case D、空 inner cluster、共同背景和 mixed ownership 保持 | simultaneous active-product exclusion 未证；不覆盖 genuine seam | `H1,H2` |

这里特别撤销三个不合法的“晋升”：

1. 有限维壳层 range 不推出点质量入射不在 range；
2. 一个形式上平方的自由边界系统不等于存在 seed 或存在全无限维逆；
3. Herglotz 驻波的 edge/Kato 局部对象不等于 \(s=1\) 的真实平面波散射场。

## 3. SELECTED LOAD-BEARING LEMMA

### 定理 3.1（`L-SEAM-TAN010`：一侧可见切触零面排除）

设 \(p\in S_0\subset\mathbb R^3\)，\(S_0\) 是 \(C^\infty\) 超曲面。令
\(\mathcal O_+\) 是 \(S_0\) 的一侧，且

\[
v\in C^\infty(\overline{\mathcal O_+}\cap B_r(p);\mathbb C),
\qquad (\Delta+k^2)v=0\quad\text{于 }\mathcal O_+\cap B_r(p),
\qquad v|_{S_0}=0. \tag{3.1}
\]

再设 \(S_1\) 是经过 \(p\)、与 \(S_0\) 具有同一切平面的 \(C^\infty\) 超曲面。
假设存在 \(S_1\cap\mathcal O_+\) 的相对开集 \(A_S\)，使

\[
p\in\overline{A_S},\qquad v|_{A_S}=0. \tag{3.2}
\]

则 \(v\) 在 \(p\) 的一侧邻域恒为零。因此非平凡物理总场不可能实现
(3.1)--(3.2)。

量词锁：\(A_S\) 不必连通、不必有正密度；但必须是第二曲面上的相对开零片，
而且必须位于 \(v\) 的定义侧。仅有一列公共点或埋在障碍物内的曲面不在定理中。

本纪元在包吸收以后，把超过七成的证明/敌审资源放在这一个命题上：根线程给
冻结主符号证明，第二作者给边界倍增证明，`H1/H2` 都逐项复核此命题；没有
启动另一条反例或嵌套路线。

## 4. AUTHOR PROOF A：Hadamard 除法、重复因子与冻结主符号

### 4.1 拉直到半空间

取 \(C^\infty\) 边界法坐标 \(y=(y',t)\)，令

\[
S_0=\{t=0\},\qquad \mathcal O_+=\{t>0\},\qquad p=0.
\]

写 \(w=v\circ\Phi\)。拉回方程为实对称一致椭圆算子

\[
Lw=\partial_i(a^{ij}(y)\partial_jw)+b^i(y)\partial_iw+c(y)w=0,
\tag{4.1}
\]

其中 \(a^{ij},b^i,c\) 在闭半球光滑，矩阵 \((a^{ij}(0))\) 正定，且
\(w(y',0)=0\)。
Hadamard 引理在半空间给出

\[
w(y',t)=t\,a_0(y',t),
\qquad
a_0(y',t)=\int_0^1\partial_tw(y',\lambda t)\,d\lambda . \tag{4.2}
\]

取 \(a_0\) 的任一保持边界 jets 的光滑局部扩张。第二曲面写成

\[
t=f(y'),\qquad f(0)=0,\qquad Df(0)=0. \tag{4.3}
\]

令 \(A\subset\{f>0\}\) 是 (3.2) 在参数平面上的像。由 \(f>0\) 与
\(w(y',f(y'))=0\)，

\[
h(y'):=a_0(y',f(y'))=0\quad(y'\in A). \tag{4.4}
\]

因为 \(A\) 开且 \(0\in\overline A\)，对每个多重指标 \(\alpha\)，

\[
D^\alpha h=0\text{ 于 }A,
\qquad D^\alpha h(0)=0. \tag{4.5}
\]

这一步不使用 \(A\) 的密度，也不沿穿过障碍物的线段传播。

### 4.2 有限消失阶

若 \(a_0\) 不在 \(0\) 平坦，令 \(Q_m\) 为其第一非零齐次 Taylor 项。由
\(f(y')=O(|y'|^2)\) 及 (4.5)，\(h\) 的 \(m\) 阶项是

\[
Q_m(y',0)=0. \tag{4.6}
\]

若 \(m=0\)，(4.6) 已与常数 \(Q_0\ne0\) 矛盾；故 \(m\ge1\)。多项式
\(Q_m\) 被 \(t\) 整除，于是 \(w\) 的第一非零齐次项

\[
P_{m+1}(y)=tQ_m(y)=t^2R_{m-1}(y) \tag{4.7}
\]

具有重复切平面因子。

把 (4.7) 代入 (4.1)，最低次数项只来自二阶主部，得到

\[
a^{ij}(0)\partial_{ij}P_{m+1}=0. \tag{4.8}
\]

但 (4.7) 同时给出平面 \(t=0\) 上

\[
P_{m+1}=0,
\qquad \nabla P_{m+1}=0. \tag{4.9}
\]

平面对于正定常系数算子 (4.8) 非特征；解析 Cauchy 唯一性（或按 \(t\)
幂逐项递推）迫使 \(P_{m+1}\equiv0\)，与其定义矛盾。因此有限消失阶不可能。

### 4.3 无限消失阶

若 \(a_0\) 的所有 jets 均为零，则 (4.2) 表明 \(w\) 在边界点 \(0\) 无限阶
消失。为避免把一侧平坦错误地当作内点平坦，作如下合法倍增。

在边界法坐标中可把主部写成

\[
\partial_t(J\partial_tw)+
\partial_\alpha(Jg^{\alpha\beta}\partial_\beta w)+Jk^2w=0,
\qquad g^{\alpha t}=0. \tag{4.10}
\]

定义奇反射

\[
\widetilde w(y',t)=\operatorname{sgn}(t)w(y',|t|), \tag{4.11}
\]

并把 \(J,Jg^{\alpha\beta}\) 及零阶系数作偶反射。反射后的主系数一致椭圆且
Lipschitz。由于 \(w|_{t=0}=0\)，而法向 flux
\(J\partial_t\widetilde w\) 的两侧迹相同，(4.11) 没有产生界面
\(\delta_{t=0}\) 项；它是整个小球中的弱解。

点态无限阶消失蕴含

\[
\int_{B_\rho}|\widetilde w|^2=O(\rho^N)
\quad\text{对每个 }N. \tag{4.12}
\]

Lipschitz 主系数二阶椭圆方程的强唯一延拓给出
\(\widetilde w\equiv0\)。复值情形分别作用于实、虚部；没有使用复共轭或
固定相位假设。故无限阶情形也不可能，定理得证。

## 5. AUTHOR PROOF B：Cauchy-jet 递推与复合 Taylor 阶

第二作者不使用第 4 节的 Hadamard 商首项或“平方因子”论证。在 Fermi 坐标
中直接写

\[
\partial_t(a\partial_tw)+
\partial_\alpha(A^{\alpha\beta}\partial_\beta w)+cw=0,
\qquad a>0,qquad w(\cdot,0)=0. \tag{5.1}
\]

定义边界法向 Cauchy 数据

\[
g(y')=\partial_tw(y',0),\qquad
c_j(y')=\partial_t^jw(y',0). \tag{5.2}
\]

在 \(t=0\) 依次对 (5.1) 作法向微分，并每次用 \(a(y',0)>0\) 解出最高
法向导数。由于 \(c_0=w(\cdot,0)\) 的全部切向导数为零，归纳得到

\[
c_j=\mathcal P_j(y',D_{y'})g,qquad
\mathcal P_1=I,qquad
\operatorname{ord}\mathcal P_j\le j-1. \tag{5.3}
\]

所以 \(g\) 全平蕴含 \(w\) 的全部混合 jets 为零；反之，若 \(w\) 非全平，
则 \(d:=\operatorname{ord}_0g<\infty\)。先固定一个保持 \(t\ge0\) 一侧
全部 jets 的 \(C^\infty\) 局部延拓 \(\widehat w\)，再令

\[
\Gamma(y')=\widehat w(y',f(y')). \tag{5.4}
\]

由相对开零片及其对 \(0\) 的积聚，\(\Gamma\) 在 \(0\) 全平。

若 \(\ell:=\operatorname{ord}_0f<\infty\)，则 \(\ell\ge2\)。设 \(F_\ell\)
和 \(G_d\) 分别为 \(f,g\) 的首个非零齐次项。由 (5.3)，

\[
\operatorname{ord}_0c_j\ge\max\{d-j+1,0\}. \tag{5.5}
\]

只作有限阶光滑 Taylor 展开，不假设解析性：

\[
\Gamma=
\sum_{j=1}^{d+1}\frac{f^j}{j!}c_j+f^{d+2}\mathcal R_{d+2}. \tag{5.6}
\]

其中 \(j=1\) 项 \(fg\) 的次数为 \(\ell+d\)，首项
\(F_\ell G_d\ne0\)。对 \(2\le j\le d+1\)，

\[
\operatorname{ord}_0(f^jc_j)
\ge j\ell+d-j+1
=d+\ell+(j-1)(\ell-1)>d+\ell, \tag{5.7}
\]

而余项的次数至少 \((d+2)\ell>d+\ell\)。故 \(\Gamma\) 不可能全平，矛盾。

若 \(f\) 全阶平坦，则在参数开集 \(A\subset\{f>0\}\) 上有精确恒等式

\[
0=\frac{w(y',f(y'))-w(y',0)}{f(y')}
=g(y')+R(y'), \tag{5.8}
\]

其中

\[
R(y')=f(y')\int_0^1(1-\theta)
\partial_{tt}\widehat w(y',\theta f(y'))\,d\theta . \tag{5.9}
\]

用同一个 \(\widehat w\) 在完整邻域定义 (5.9)。对它求任意阶导数后，
每一项仍含至少一个 \(f\) 的导数因子；所以

\[
D^\alpha R(y')=O(|y'|^N)
\quad\text{对所有 }\alpha,N. \tag{5.10}
\]

在开集 \(A\) 内微分 (5.8)，再沿任意 \(y'_q\in A\)、\(y'_q\to0\) 取极限，
得到 \(D^\alpha g(0)=0\) 对所有 \(\alpha\)。于是 (5.3) 令 \(w\) 全平，
再由 (4.10)--(4.12) 的合法 Fermi doubling 与 Lipschitz-SUCP 得
\(w\equiv0\)。

Proof A 的有限阶核心是冻结齐次多项式的重复非特征因子；Proof B 的有限阶
核心是法向 Cauchy-jet 的次数分离 (5.5)--(5.7)。两者只共用最后的合法
doubling，因而是不同表示下的独立证明。

## 6. 从局部定理到 ownership seam

设 \(u_1,u_2\) 对同一 \((k,d)\) 有相同远场，并令

\[
G=\operatorname{unbcomp}
\bigl((\mathbb R^3\setminus\overline D_1)
\cap(\mathbb R^3\setminus\overline D_2)\bigr).
\]

只在 \(G\) 中有 \(u_1=u_2=:U\)。若 \(p\in\partial D_1\cap\partial D_2\)
附近，存在 \(\partial D_1\) 的相对开独占片严格位于 \(D_2\) 外、属于
\(\partial G\) 且逼近 \(p\)，则 \(u_2\) 在该片两侧均有定义，并由公共外场
连续迹满足 \(u_2=0\)。取

\[
S_0=\partial D_2,\qquad S_1=\partial D_1,\qquad v=u_2,
\]

即可应用定理 3.1。交换指标亦然。因此：

\[
\boxed{
\text{非重合、同切平面的 }G\text{-可见 ownership peel 不可能。}}
\tag{6.1}
\]

这里没有把 \(u_1=u_2\) 延伸进 \(G\) 的有界旁支，也没有在 \(D_2\) 内调用
\(u_2\)。若第二面只位于 \(D_2\) 内，(3.2) 不成立，结论不适用。

## 7. 两套 NON-AUTHOR HOSTILE AUDITS

### 7.1 `H1`

`H1` 首先否决了胶囊末尾候选引理的宽松字面读法。若只要求第二曲面位于
**闭**解侧，而不要求零开片严格位于内部，则取

\[
v(y)=\sin(ky_3),\qquad S_0=\{y_3=0\},
\]

及

\[
f(y_1,y_2)=
\begin{cases}
0,&y_1\le0,\\
e^{-1/y_1^2},&y_1>0,
\end{cases}
\qquad S_1=\{y_3=f(y')\}. \tag{7.1}
\]

\(S_1\) 与 \(S_0\) 相切且不作为 germ 重合，但 \(y_1<0\) 给出积聚于原点的
相对开零片。此时从

\[
f(y')a_0(y',f(y'))=0
\]

除以 \(f\) 是第一条假箭头。定理 3.1 已把量词修为
\(A_S\subset S_1\cap\mathcal O_+\)，即参数上 \(A\subset\{f>0\}\)；在该
修正下，`H1` 对 (4.2)--(4.12) 判为 `PASS`。

对其余匿名包，`H1` 只通过下列局部件：`A` 的 range iff、相位秩二、有限
异常方向和球尾；`B` 的可见切触及干净横截角结论；`C` 的“精确零蕴含反例”
条件命题；`D` 的逐个固定模 Legendre edge 极限；`F` 在有限标准分量假设下
的 compiler。`C/D` 的无限维存在桥与 `A/F` 的终端 range 排除均被判为未证。
`E` 的外部文献归属不因胶囊摘要而获认证。

### 7.2 `H2`

`H2` 独立找到了同一反例 (7.1)，并把最小修复锁定为“零片本身严格在解域
内部”，而不是含糊的“第二曲面在解侧”。修复后，`H2` 逐项核验：

1. 相对开但任意稀疏的 \(A\) 已足以令复合 \(h\) 的全部 jets 在接触点为零；
2. \(f=O(|y'|^2)\) 保证 \(h\) 的最低项正是 \(Q_m(y',0)\)；
3. 冻结主部中最低 \(t\)-次数不能由交叉或低阶项抵消；
4. Fermi 偶系数仅为 Lipschitz，但这正落在所用 SUCP 类中；
5. 复值性通过分别处理实、虚部，不需要常相位。

`H2` 还给出两个作用域警报。其一，匿名包 `A` 的外迹单射若允许内障碍物
外域不连通会失败；例如球壳型内障碍可留下不接触外边界的 shell component。
本目标的 admissibility 明确要求每个物理外域连通，故该反模型不在量词内；
在此量词下，每个 shell component 都必须接触外边界的开片，Cauchy 单射成立。
其二，匿名包 `B` 的 eigencell/\(H_0^1\) 与逐 cell gluing 只能在 Lipschitz
或已有容量零延拓证书时保留；对无限累积 hidden cells 不作结论。本文没有把
那一全局声称并入定理 3.1。

在最终整文复核中，`H2` 又否决了把所有 hidden cells 直接写进同一个
Neumann-range 公式：Rellich 不识别外域交集的有界分支，累积 seam 上也尚无
无残余分布源的全局证书。本文据此把下一箭头从 range exclusion 前移到
第 9 节的 capacity-safe 全局弱粘合 compiler。第二次定点敌审又排除了
\(\{V_{j,C}\}_{C\in\mathfrak C}\) 的过度索引：ownership cell 可能位于
\(D_j\) 内，最终陈述因此使用各自的 \(\mathfrak C_j\)，只在
\(G_\infty\in\mathfrak C_1\cap\mathfrak C_2\) 上要求两族相等。

两名审稿人因此给出相同的最终审计码：

\[
\boxed{
\texttt{WIDE_WORDING=REFUTED},\qquad
\texttt{STRICT_VISIBLE_INTERIOR_VERSION=PASS}.}
\tag{7.2}
\]

### 7.3 完成门的独立重审

在用户要求继续同一引理后，作者分别冻结第 4 节与修订后的第 5 节；`H1`、
`H2` 随后从零逐式审计 (4.1)--(4.12) 与 (5.1)--(5.10)，两者均返回
`PASS`。敌审特别核对了：

- (5.3) 的 \(\operatorname{ord}\mathcal P_j\le j-1\) 来自逐次解最高法向
  导数，而非假设解析 Cauchy 展开；
- (5.6) 是截止于 \(d+1\) 的有限光滑 Taylor 公式，余项确含
  \(f^{d+2}\)，没有把 \(C^\infty\) 偷换成解析；
- (5.10) 中每个 Faà di Bruno 项至少保留一个全平的 \(D^\beta f\) 因子；
- (4.10)--(4.11) 的 Fermi 块对角主部与连续法向 flux 排除界面
  \(\delta\) 源，反射系数恰为 Lipschitz-SUCP 所需等级。

四个量词端点的明确压力测试如下；它们都反驳的是**放宽版**，不反驳定理
3.1：

| 被删除的条件 | 非零 Helmholtz 解与曲面 | 第一条失败箭头 |
|---|---|---|
| 相对开片，仅留点列 | 取 \(a,b>0\)、\(a^2+b^2=k^2\)，\(v=\sin(ax_1)\sin(bt)\)，\(S_0=\{t=0\}\)，\(S_1=\{t=x_2^2\}\)；\(q_n=(0,n^{-1},n^{-2})\) 是内部零点列 | \(h(q_n)=0\not\Rightarrow D^\alpha h(0)=0\) |
| 严格内部，允许零片只落在 \(S_0\) | 反例 (7.1) | 在 \(f=0\) 上 \(fa_0=0\not\Rightarrow a_0=0\) |
| 同切平面，允许横截 | 用同一乘积解并取 \(S_1=\{x_1=0\}\) | 两个不同线性因子可同时整除首个齐次项 |
| \(p\in\overline{A_S}\) | \(v=\sin(kt)\)；令经过 \(p\) 的光滑图在远离 \(p\) 的平台满足 \(t=\pi/k\) | 远处零片不给 \(p\) 的 jet 条件 |

正则点 \(\partial_t w(0)\ne0\) 对应 Proof A 的 \(m=0\) 立即矛盾；有限阶
临界点由 (4.7)--(4.9) 排除；无限阶临界点由 doubling--SUCP 排除。有限阶、
无限平坦、振荡或变号的 \(f\)，以及不连通且无正密度的相对开 \(A\)，均已
包含在原证明中。固定有限正则性与仅 Hölder 反射系数不在本引理的认证量词内。

## 8. 保留、拒绝与不交叉授粉边界

本轮允许交叉授粉的只有：匿名包 `F` 的精确几何作用域、匿名包 `B` 的一侧
切触机制，以及标准边界倍增/SUCP。匿名包 `A` 的 point-mass endpoint、`C`
的平方自由边界零、`D` 的 Kato edge 证书都没有进入定理 3.1；这样避免用
一个尚未决定的 range/branch 命题证明另一个尚未决定的命题。

以下只作为压力测试而非反例：

\[
\sin(ax_1)\sin(bx_2),\qquad a^2+b^2=k^2,
\]

有两个正交横截零面，说明“两个零面即矛盾”为假；

\[
J_m(k\rho)\sin(m\theta)
\]

有有理角多零面，说明切触排除不能擅自扩展到全部横截接缝。

## 9. ONE AND ONLY ONE FIRST UNPROVED ARROW

切触门关闭后，不能直接把所有 hidden cells 写成一个公共场的 range
membership：若

\[
\mathcal E=(\mathbb R^3\setminus\overline D_1)
\cap(\mathbb R^3\setminus\overline D_2)
\]

有有界连通分支，远场相等只在其无界分支 \(G_\infty\) 给出
\(u_1=u_2\)。因此下一条、且仅下一条冻结箭头是：

\[
\boxed{
u_{D_1}^\infty=u_{D_2}^\infty
\quad\Longleftrightarrow\quad
\exists\,\mathfrak C,\{V_{j,C}:C\in\mathfrak C_j\}_{j=1,2}:
\operatorname{WG}_{\rm cap}^{k,d}(\mathfrak C,V)=0 }
\tag{S-GLOBAL-COMPILER-010}
\]

这里要构造的 \(\mathfrak C\) 由 \(G_\infty\)、全部有界 common-exterior
分支及 ownership cells 组成；\(\operatorname{WG}_{\rm cap}^{k,d}=0\) 必须逐字包含：

- 对 \(j=1,2\) 定义
  \(\mathfrak C_j=\{C\in\mathfrak C:C\subset
  \mathbb R^3\setminus\overline D_j\}\)；只对 \(C\in\mathfrak C_j\)
  设置 \(V_{j,C}\)，不得给位于 \(D_j\) 内的 ownership cell 虚构第 \(j\) 族场；
- 两族 pieces 分别属于各自物理外域的全局 \(H^1_{\rm loc}\)，且逐 cell 解 Helmholtz；
- 在 \(G_\infty\) 上两族严格共享
  \(V_\infty=e^{ikd\cdot x}+V_\infty^s\)，其中入射系数恰为 \(1\)、同一
  \((k,d)\)，且 \(V_\infty^s\) 满足 Sommerfeld；
- 每条 reduced interface 上定向 Cauchy 数据相配，障碍物边界上 q.e. 零迹；
- 所有 seam accumulation sets 上的分布残差严格为零。
- 每一族全部 pieces 粘合后都是相应整个物理外域中的总场；因此零场不满足
  固定入射量词。

这里的“当且仅当”是一个几何—函数空间 compiler，不是 range 判空定理。
有限、Lipschitz、无 bounded-pocket 的 clean seam 子类可用逐 cell 弱粘合
完成；任意 \(C^\infty\) 曲面允许无限接触/累积时，所需 quasi-open/capacity
迹、能量可加性及无集中源结论尚未证明。只有该 compiler 通过后，才有资格
提出同步 range exclusion。把后者现在写成 universal 公式会越过更早缺口。

## 10. 量词、空间与法向审计

| 审计项 | 本文实际使用 |
|---|---|
| \(k,d\) | 同一固定 \(k>0,d\in\mathbb S^2\)；定理 3.1 本身对每个 \(k\) 局部成立 |
| 入射 | 仅在应用段使用真实平面波；没有 Herglotz 替换 |
| 公共 PDE 域 | 只在 \(G\) 识别场；局部证明始终使用某一个物理场自己的外域 |
| 复值 | 实、虚部服从同一实系数方程；未假设常相位 |
| 法向 | 定理 3.1 不需匹配 Neumann 号；反射用同一 \(t\) 坐标的连续 flux |
| Jacobian | (4.10) 的 \(J\) 与主系数一同偶反射，未丢弃移动坐标 Jacobian |
| 正则性 | \(C^\infty\) 边界与数据给一侧 \(C^\infty\)；反射后只声称 Lipschitz 主系数 |
| 局部/全局 | (6.1) 仅排除可见切触芽，不排除横截、隐藏或局部重合 |
| connected exterior | 只用于物理场的全局 UCP/非平凡性；没有从它推出公共交域连通 |

## 11. 文献定位

反射后的强唯一延拓所需正则性可由 Garofalo--Lin 的 Lipschitz 主系数理论
支持：[Unique continuation for elliptic operators: a geometric-variational approach](https://doi.org/10.1002/cpa.3160400305)。
有限消失阶与椭圆结点集的标准背景见
[Lin 1991](https://doi.org/10.1002/cpa.3160440303) 与
[Hardt--Simon 1989](https://doi.org/10.4310/jdg/1214443599)。相交超曲面的
generic Helmholtz 唯一性可参见
[Fernández-Bertolin--Gröchenig--Jaming](https://arxiv.org/abs/1711.05520)；
它不覆盖本报告保留的有理角/隐藏接缝，也不提供一般声软终局。

文献只用于核对 SUCP 与局部结点背景；定理 3.1 的量词和 ownership 应用在
本文逐式给出，未由相邻题名代替证明。

## 12. PERSISTED CONTINUATION STATE

```text
TARGET_HASH = 71c450f9fe712c4ecd633a195ea12b72371c04de58007988ea0f1da380a5c682
PARENT_EPOCH_HASH = c8245d71c96b6189f53515f4fd64fcded906338f864a492c060b0a6f2379acea
EPOCH_RETURN = LOAD_BEARING_LEMMA_PROVED
TERMINAL_GEOMETRY_DECISION_TREE =
  D disjoint: CLOSED;
  N strict nested: OPEN_AT_EXACT_RANGE;
  S visible tangent: CLOSED_BY_L-SEAM-TAN010;
  S transverse_or_hidden: OPEN
SELECTED_GATE = SEAM_GATE
SELECTED_LOAD_BEARING_LEMMA = L-SEAM-TAN010 [exact statement: Section 3]
CERTIFIED_LOCAL_LEMMA = L-SEAM-TAN010
AUTHOR_PROOF_STATE =
  PROOF_A_HADAMARD_HOMOGENEOUS_FACTOR: PASS;
  PROOF_B_CAUCHY_JET_TAYLOR_ORDER: PASS
HOSTILE_AUDIT_STATE =
  H1_NONAUTHOR_FINAL: PASS;
  H2_NONAUTHOR_FINAL: PASS
ENDPOINT_STATE =
  FINITE_CONTACT: PASS;
  INFINITE_FLAT_OR_OSCILLATORY_CONTACT: PASS;
  DISCONNECTED_ZERO_OPEN_SET_WITHOUT_DENSITY: PASS;
  POINT_SEQUENCE_RELAXATION: REFUTED;
  BOUNDARY_ONLY_PATCH_RELAXATION: REFUTED;
  TRANSVERSE_RELAXATION: REFUTED;
  NONACCUMULATING_PATCH_RELAXATION: REFUTED
CERTIFIED_LEDGER = {L-SEAM-TAN010, PHYSICAL_VISIBLE_TANGENT_APPLICATION}
BLOCK_REGISTRY = {
  POINT_SEQUENCE_ONLY,
  BOUNDARY_OVERLAP_ONLY,
  TRANSVERSE_RATIONAL_SEAM,
  HIDDEN_OR_POCKET_SEAM,
  FINITE_REGULARITY_EXTENSION
}
QUANTIFIER_LEDGER = {
  k>0 fixed;
  complex v;
  S0,S1 C-infinity;
  A_S relatively open and strictly inside O_plus;
  p in closure(A_S);
  no density or connectedness assumption on A_S
}
CASE_D = CLOSED
CASE_N_STAR = EXACT_RANGE_COMPILER_ONLY
CASE_S_VISIBLE_TANGENCY = CLOSED
CASE_S_VISIBLE_RATIONAL_TRANSVERSE = OPEN
CASE_S_HIDDEN_OR_POCKET = OPEN
TRUE_PLANE_WAVE_COUNTEREXAMPLE = NOT_CONSTRUCTED
TERMINAL_UNIQUENESS = NOT_PROVED
FIRST_UNPROVED_ARROW = S-GLOBAL-COMPILER-010
NEW_ROUTE_FAMILIES = 0

DO_NOT_REOPEN =
  Qδ_d endpoint by smoothing/unitarity alone;
  square CAP system without seed and full inverse;
  Herglotz/Kato endpoint as true plane wave;
  tangent exclusion without a relatively open visible second zero patch;
  generic/irrational-angle exclusion as universal seam exclusion.
```

终端目标的量词保持为

\[
\forall k>0\ \forall d\in\mathbb S^2\ \forall D_1,D_2\in\mathcal A:
\quad
u_{D_1}^\infty(\hat x;d,k)=u_{D_2}^\infty(\hat x;d,k)\ \forall\hat x
\Longrightarrow D_1=D_2,
\]

其中 \(\mathcal A\) 是所有有界 \(C^\infty\) 声软障碍物且各自外域连通的类。
本纪元没有证明这一全量词命题，也没有构造其反例。
