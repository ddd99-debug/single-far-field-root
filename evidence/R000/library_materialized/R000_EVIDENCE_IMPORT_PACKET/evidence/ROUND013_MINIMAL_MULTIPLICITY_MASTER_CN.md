# ROUND013：最小重数原子门与精确构造

```text
STATUS = CHECKPOINT_NOT_GOAL_COMPLETE
TERMINAL_UNIQUENESS = NOT_PROVED
TERMINAL_COUNTEREXAMPLE = NOT_CONSTRUCTED
N2_EXCLUSION = NOT_PROVED
N2_TRUE_PLANE_WAVE_COUNTEREXAMPLE = NOT_CONSTRUCTED
TAKEOVER_ASSIMILATION = PASS_WITH_SCOPE_REPAIRS
INPUT_BUNDLE_SHA256 = 0c956ecc20a03b19419d754fb42eafa1db5e8555505b971585316eff79694724
```

## 1. EXECUTIVE VERDICT

固定 \(k>0\)、\(d\in\mathbb S^2\)。本轮在严格嵌套碰撞并且

\[
m=\dim_{\mathbb C}\ker(-\Delta^D_\Omega-k^2)=2
\tag{1.1}
\]

的条件下，独立证明了四条编译结论：

\[
\boxed{
\Omega\text{ 连通},\qquad
E_{k,\mathbb R}(\Omega)
=\operatorname{span}_{\mathbb R}\{\Re U,\Im U\},\qquad
E_k(\Omega)=\operatorname{span}_{\mathbb C}\{U,\bar U\},\qquad
Z=\{d\}.}
\tag{1.2}
\]

这里“连通”不能写成“单连通”。式 (1.2) 的最后一个谱陈述也必须按域写：每个
**实值**本征函数是 \(\Re U,\Im U\) 的实线性组合；任意复值本征函数是它们的
复线性组合。\(\Re U,\Im U\) 不是两个各自满足 Sommerfeld 条件的实物理态。

三条排除轨均没有推出矛盾：

1. Calderón／Green 辛轨精确算出，共轭 Neumann 态的 outgoing 内投影等于
   \(-d\) 原子加一个**严格非零**的光滑 Herglotz 尾；所以“共轭态就是对跖
   outgoing 物理态”是具体假式。
2. nodal／phase 轨给出光滑严格嵌套薄环面壳的精确 \(m=2\) 模型；无内部共同零、
   任意 phase winding、Courant 饱和及处处非零法向映射均与重数二相容。
3. 物理 inside--outside 轨的严格正 atomic frequency crossing 只说明回返频率
   横截且孤立，不排除零阶原子列恰在该频率为零。

构造轨取得两个精确但非终端的结论：存在固定任意 \(k\) 的实解析严格壳层，
其 \(k^2\) 特征值复重数恰为二；然而凡该二重性由非平凡共同对称表示保护，都不可能
匹配真实平面波原子。真正候选只能是 symmetry-neutral accidental doublet，并且
仍须满足完整的无限维 outgoing Cauchy 等式。第二结点面轨没有构造出该等式。

因此本轮既不是终端唯一性，也不是终端反例。唯一剩余箭头在第 18.4 节冻结。

接管同化新增并经两个非作者证明／两个敌审交叉通过的最强结论是：

* 若单远场在保持 \(d\) 的连通旋转群下不变，则障碍物继承该连续对称性；
* 外障碍物为球时，任何可能的严格内层必绕 \(d\) 轴旋转对称；这也可由外球总场
  零面上的旋转 Killing 场直接证明；
* 外球不可能与任何不同的内球（同心或偏心）同远场；
* 从径向双球 Herglotz 种子沿指定直线入射同伦出发，不存在具有分布型实法向速度
  和合法一阶出射场的标准 \(C^1\) 分支。

这些都是 (18.2) 的真子类排除，不关闭一般 symmetry-neutral \(m=2\) 门。大规模
区间包只认证了一个局部 all-mode evaluator；它没有根盒且仍有正测度未决叶，因此
未被晋升。第 15--19 节给出接管后的证明、敌审与最终持久化状态。

```mermaid
flowchart TD
  A["严格嵌套真实平面波碰撞 + m=2"] --> B["Ω 连通"]
  B --> C["E_R=span{Re U, Im U}"]
  C --> D["Z={d}"]
  D --> E{"N2 排除机制"}
  E -->|Calderón| F["-d 原子 + 非零 smooth tail；不矛盾"]
  E -->|nodal/phase| G["薄环面 exact m=2 反测；不矛盾"]
  E -->|frequency crossing| H["正导数、零阶回返相容"]
  D --> I{"N2 精确构造"}
  I --> J["symmetry-protected doublet 被排除"]
  I --> K["symmetry-neutral accidental doublet + 原子 Cauchy 匹配"]
  K --> L{"外球子切片"}
  L --> M["连续对称继承：内层为旋转面"]
  M --> N["所有内球排除；非球旋转零面仍开"]
  K --> O["一般 symmetry-neutral 自由边界"]
  N --> P["同一个唯一未证箭头"]
  O --> P
```

## 2. 输入与冻结审计

实际可读主输入为
`ROUND012_ASSIMILATED_TERMINAL_MASTER_CN.md`，其 SHA-256 是

```text
00ccbe04d40ca0ce3f772fd4e3f01e5f9cf98b0e3498cbf249f3aff9c52a355a
```

接管时 `ROUND012_TAKEOVER_AUDIT.md` 尚未供应；本次已收到其字节副本并由两名
非作者独立复核。其裁决为 `PASS_AFTER_REPAIR`：T1、T3 通过；T2 的严格 HKS
体积结论在补入 capacitary regular representative 后通过；T4--T6 只在碰撞已存在
时成立；T7 的固定边界频率导数经完整 Green 计算通过；T8 只是一条非物理表面源
反测。原稿中穿过 \(q_+=0\) 的“全局实解析零图”被撤销，正确量词仅是全局
\(C^\infty\)，并在 \(\{q_+\ne0\}\) 的开稠密部分实解析。这个接管只修复 provenance，
不改变 N2 的开状态。

独立重审保留了固定 pair 的结论

\[
|Z|\le \max\{m-1,0\},\qquad
d\in Z\Rightarrow m\ge2,\qquad
d,-d\in Z\Rightarrow m\ge4,
\tag{2.1}
\]

但 (1.2) 的 \(Z=\{d\}\) 还在本轮给了一个不依赖 (2.1) 的直接证明。

本轮承重作者稿／敌审稿的内容哈希如下，便于下一轮逐文件接管而不依赖作者身份：

| 匿名角色 | SHA-256 |
|---|---|
| 根编译 / P3 | `e7eee515a248f7f3a5aba60665b303a287a3d93832e30fc0111e75fcb329dcb7` |
| P1 | `f76950a03012145e7c146dfac10fa81119a6097375556396fd82e192969af7fb` |
| P2 | `ec46e067f82fd5bdd5576d8d9ed61c73d3e85e439a1ab78243a1e98f8688318b` |
| C1 | `20e530c24027c2ef2e546c1a339b54bd6b9bb4713bd40f1b5cac65ff05e3afeb` |
| C2 | `117f5aa72893689f2c421ba1a79af11126d4bbc167875f05b05cf9ef15d12d96` |
| 敌审 A | `bdc1768868d0b7c8c99022a330de242042be8d6204eea5429dcdbaa3e7b652a5` |
| 敌审 B | `7d3263b4b941ad985c0558432e195e9bd79a700ed22bf522decc11d6f5ff4030` |
| 补充敌审 | `cbbdf31f94d09274c0e6a3c0ef444700efbad67362355d0de8d0c4dc28516ac3` |

本次新增匿名输入与交叉敌审登记如下；表中只记录内容哈希，不记录来源身份或窗口：

| 对象 | SHA-256 | 审计结论 |
|---|---|---|
| takeover 审计 | `bb6f7a10a14951e8db603b4a8343eb16e6afce0e03f58df19af599e9da039a05` | `PASS_AFTER_REPAIR` |
| rank-two 机制 | `1388ac26b9674ed5da451c06543bbc97b53a41a8e89a0e1c69d39812cc1032ab` | 局部可合并；N2 未闭 |
| atomic-crossing 机制 | `10912cde08d8322d904c1ea604762a8d692e1169a377a6cb0cfa8553244b4666` | 抽象反测修复后通过；非欧氏实现 |
| nested-construction 机制 | `8ea5df21b08ffe36c8f2103626ace8f115adcbecd5f7e2f5f5d80c7b5062c37b` | 子类 no-go；无真根 |
| outer-sphere 计算母包 | `ff0605573f3f276b2281118562df69d245acce62b2ddb9649bbbd3430ae2b97c` | 尾 evaluator 通过；cover 未闭 |
| prior-art map | `2f2861697f61cde2ad279014de338f687923f6a8ff6f4d14f66727422f43839a` | 仅量词查重 |
| Round013 接管前基线 | `8039d6748b94ca1c778066755a1f23daad3ede9bc9af732e7e562a447e9beaaf` | 基线 |
| rank-two 非作者敌审 | `c95531acdee55a7f21bc83f0f87a5e92dbd163f212cc2d1912eaa9937f1e55d9` | `PASS_WITH_SCOPE_RESTRICTIONS` |
| crossing 非作者敌审 | `b03b40911828edd15892e247cbc8d3ebc7b85165f4dce128f1ec084fdf7a8cd4` | `PASS_WITH_SCOPE_REPAIRS` |
| construction 非作者敌审 | `0537d3ee366731f6a3332ff84c94a3f3893b03072d7b338c4131c4e2e61e723c` | `NO_TERMINAL_CANDIDATE` |
| 三机制交叉敌审 | `807447ebeaef986e07f0c30d03478870f283ee7747fcab283ef0449e8375b775` | `PASS/PASS/PASS_WITH_QUANTIFIER_LOCK` |
| 最终合并敌审 | `584efb20ba86cc4500e88e8afeaab882657d85c81df0fe81129c979441a6bc60` | `PASS; UNIQUE RED EDGE = (18.2)` |

## 3. 设定、法向与空间

令

\[
D_-\Subset D_+,\qquad
X_\pm=\mathbb R^3\setminus\overline{D_\pm},\qquad
\Omega=D_+\setminus\overline{D_-}.
\tag{3.1}
\]

两个 \(X_\pm\) 都连通。\(\nu_\pm\) 从障碍物 \(D_\pm\) 指向其物理外域；壳层
外法向在 \(\Gamma_+=\partial D_+\) 等于 \(\nu_+\)，在
\(\Gamma_-=\partial D_-\) 等于 \(-\nu_-\)。设

\[
U=e^{ikd\cdot x}+w^s
\tag{3.2}
\]

为小障碍物的物理总场。碰撞时，\(U\) 在 \(\Gamma_-\cup\Gamma_+\) 上为零，
且 \(w^s\) 是 classical Sommerfeld outgoing。壳层谱空间采用

\[
E_k(\Omega)=\{\phi\in H_0^1(\Omega):
(-\Delta-k^2)\phi=0\text{ in }\mathcal D'(\Omega)\}.
\tag{3.3}
\]

实系数 Dirichlet Laplacian 给

\[
E_k(\Omega)=E_{k,\mathbb R}(\Omega)\otimes_{\mathbb R}\mathbb C,\qquad
\dim_{\mathbb C}E_k=\dim_{\mathbb R}E_{k,\mathbb R}.
\tag{3.4}
\]

坏方向集合始终逐固定几何定义：

\[
Z=\{e\in\mathbb S^2:
F(D_-;e,k)=F(D_+;e,k)\}.
\tag{3.5}
\]

## 4. N2 编译定理

### Theorem 4.1

若 (3.1)--(3.5) 对方向 \(d\) 发生碰撞且 \(m=2\)，则 (1.2) 成立。

### 4.1 \(\Omega\) 连通

写 \(\Omega=\coprod_{j=1}^J\Omega_j\)。在任一分支上若

\[
a\Re U+b\Im U=0,\qquad a,b\in\mathbb R,
\tag{4.1}
\]

则因 \(\Omega_j\subset X_-\) 且 \(X_-\) 连通，UCP 把 (4.1) 延拓到
整个 \(X_-\)。沿 \(x=td\)、\(t\to+\infty\)，得到

\[
a\cos(kt)+b\sin(kt)=O(t^{-1}),
\tag{4.2}
\]

故 \(a=b=0\)。把两个限制在其分支上并在其他分支置零，得到每个分支至少贡献
两个独立实本征函数。因此

\[
2=m=\sum_j\dim_{\mathbb R}E_{k,\mathbb R}(\Omega_j)\ge2J,
\tag{4.3}
\]

从而 \(J=1\)。只用“几何 + \(m=2\)”不能得此结论；碰撞物理场是必要输入。

### 4.2 精确实谱基

由 (3.4)、(4.3) 及 (4.1) 的线性无关性，

\[
E_{k,\mathbb R}=\operatorname{span}_{\mathbb R}\{\Re U,\Im U\}.
\tag{4.4}
\]

常相位不可能性也说明 \(U,\bar U\) 复线性无关；故

\[
E_k=\operatorname{span}_{\mathbb C}\{U,\bar U\}.
\tag{4.5}
\]

精确量词是

\[
\phi\in E_{k,\mathbb R}\Rightarrow
\phi=a\Re U+b\Im U\quad(a,b\in\mathbb R),
\tag{4.6}
\]

而复值 \(\Phi\in E_k\) 的系数属于 \(\mathbb C\)。例如
\(i\Re U\) 已反驳“所有复本征函数都是实线性组合”的字面版本。

### 4.3 \(Z=\{d\}\) 的直接证明

显然 \(d\in Z\)。若另有 \(e\in Z\)，相应小障碍物物理场 \(U_e\) 的壳层限制
属于 (4.5)，故

\[
U_e=A U_d+B\bar U_d\quad\text{于 }\Omega.
\tag{4.7}
\]

三者都在合法连通域 \(X_-\) 中解 Helmholtz；UCP 给 (4.7) 于整个 \(X_-\)。
无穷远比较给

\[
e^{ike\cdot x}-Ae^{ikd\cdot x}-Be^{-ikd\cdot x}=O(|x|^{-1}).
\tag{4.8}
\]

有限平面波频率线性无关，故 \(e=d\) 或 \(e=-d\)。后一情形迫使
\(A=0,B=1\)，于是

\[
w^s_{-d}=\overline{w^s_d}.
\tag{4.9}
\]

左边 outgoing，右边 incoming。同一外域解同时满足两种 Sommerfeld 条件只能为零；
Rellich 后，非零平面波 \(e^{-ikd\cdot x}\) 又不可能在非空声软边界恒零，矛盾。
故 \(e=d\)，即 \(Z=\{d\}\)。

这里没有把远场主项作形式比较。若
\(P(x)=\sum_{j=1}^Nc_je^{ikd_j\cdot x}=O(|x|^{-1})\)，则

\[
\int_{B_R}|P|^2dx
=|B_R|\sum_j|c_j|^2+O(R),
\tag{4.10}
\]

而点态界使左边为 \(O(R)\)；除以 \(R^3\) 即得所有 \(c_j=0\)。

## 5. P1：Calderón／辛轨

固定任一光滑边界 \(\Gamma\)，用 outgoing/incoming 基本解

\[
\Phi_k^{(\pm)}(x,y)=\frac{e^{\pm ik|x-y|}}{4\pi|x-y|}
\tag{5.1}
\]

构造 Calderón 投影 \(P_{\rm int}^{(\pm)}\)。若

\[
g=\partial_\nu U|_\Gamma,\qquad
a_d=(e^{ikd\cdot x}|_\Gamma,
      \partial_\nu e^{ikd\cdot x}|_\Gamma),
\tag{5.2}
\]

则层势跳跃与完整 Cauchy 唯一性给

\[
P_{\rm int}^{(+)}(0,g)=a_d,\qquad
P_{\rm int}^{(-)}(0,\bar g)=a_{-d}.
\tag{5.3}
\]

不能把第二式中的 \((- )\) 偷换成 \((+)\)。事实上

\[
P_{\rm int}^{(+)}(0,\bar g)
=a_{-d}+\mathcal C_\Gamma H_\Gamma,
\tag{5.4}
\]

其中

\[
\begin{aligned}
H_\Gamma(x)
&=(S_\Gamma^{(+)}-S_\Gamma^{(-)})\bar g(x)\\
&=\frac{ik}{8\pi^2}
  \int_{\mathbb S^2}e^{ik\theta\cdot x}
  \widehat{\bar g}_\Gamma(\theta)\,dS(\theta),\\
\widehat{\bar g}_\Gamma(\theta)
&=\int_\Gamma e^{-ik\theta\cdot y}\bar g(y)\,dS_y.
\end{aligned}
\tag{5.5}
\]

这是球面光滑密度的 entire Herglotz 波，不是点原子。它还严格非零：若
\(H_\Gamma=0\)，则相应 single-layer far field 为零；Rellich 迫使原物理散射场
为零，继而平面波须在声软边界恒零，矛盾。因此

\[
\boxed{\mathcal C_\Gamma H_\Gamma\ne0.}
\tag{5.6}
\]

这正是时间反演广义输入

\[
\psi=\delta_{-d}+\psi_{\rm sm},\qquad
0\ne\psi_{\rm sm}\in C^\infty(\mathbb S^2)
\tag{5.7}
\]

在边界 Cauchy 空间中的版本。它与 \(m=2\) 完全相容，不能升级成第二个真实方向。

辛形式也没有留下隐藏矛盾。不带共轭的 Green 双线性形式使 outgoing 图
Lagrangian，但没有虚部正性；带共轭的 Hermitian Green 形式有

\[
\Omega_H((f,\Lambda^{\rm out}f),(f,\Lambda^{\rm out}f))
=2ik\|\mathcal Ff\|_{L^2(\mathbb S^2)}^2,
\tag{5.8}
\]

故 outgoing 图一般不是 Hermitian-Lagrangian。内部 Dirichlet 共振处的垂直
Neumann 多值部分又恰不被外 DtN 图上的正性消掉。

P1 的第一条 N2 特有假式因此是

\[
\boxed{P_{\rm int}^{(+)}(0,\bar g)=a_{-d}.}
\tag{5.9-FALSE}
\]

## 6. P2：nodal／phase 轨

置 \(u=\Re U,v=\Im U\) 及共同零集

\[
K=\{x\in\Omega:u(x)=v(x)=0\}.
\tag{6.1}
\]

若 \(K=\varnothing\)，\(U/|U|:\Omega\to S^1\) 可以有非平凡 winding；若
\(K\ne\varnothing\)，正则秩二点形成 vortex 曲线，秩一处可以形成共同零面，秩零处
允许有限阶高荷奇性。\(m=2\) 与 Courant 只限制谱序号对应的 nodal-domain 数，不把
上述端点压成矛盾。

一个全无限维精确反测如下。取柱坐标 \((r,\theta,z)\)，令

\[
A_\varepsilon
=\{a\varepsilon<\sqrt{(r-R)^2+z^2}<b\varepsilon\},
\qquad 0<a<b,\quad b\varepsilon<R,
\tag{6.2}
\]

绕轴旋转内外圆盘得到实解析 solid tori
\(D_-\Subset D_+\)；二者外域连通，壳层 \(\Omega_{\rm tor}\) 连通。第
\(\ell\) 个角动量扇区的 meridian 算子是

\[
L_\ell=-r^{-1}\partial_r(r\partial_r)-\partial_z^2+\ell^2r^{-2}.
\tag{6.3}
\]

记其特征值为 \(\mu_{\ell,j}\)。对任意固定 \(n\ge1\)，取壳足够薄使

\[
\mu_{0,2}-\mu_{0,1}>\frac{n^2}{(R-b\varepsilon)^2}.
\tag{6.4}
\]

min--max 给 \(\mu_{n,1}<\mu_{0,2}\)，而势的严格单调性给
\(\mu_{\ell,1}\) 随 \(|\ell|\) 严格增加；所有 \(j\ge2\) 的值又不低于
\(\mu_{0,2}\)。故 \(\mu_{n,1}\) 的总复重数恰为二，只来自 \(\ell=\pm n\)。
整体缩放可把它精确调到预定 \(k^2\)。若 \(F_n>0\) 是 \(L_n\) 基态，则

\[
U_{\rm tor}=F_n(r,z)e^{in\theta}
\tag{6.5}
\]

满足：\(K=\varnothing\)，phase winding 为 \(n\)，每个非零 real pencil member
恰有 \(2n\) 个 nodal domains 并饱和 Courant；Hopf 引理还给两张边界上的复法向
映射处处非零。故纯 nodal／normal topology 不能排除 N2。

该模型不是散射反例，因为尚无

\[
\partial_{\nu_+}U_{\rm tor}=g_+(d)
\tag{6.6}
\]

的真实原子 outgoing lift。把 \(\bar U\) 直接称作 \(-d\) 物理场仍在 radiation
orientation 处失败。

## 7. P3：物理散射与正频率穿越

令

\[
R(k)=S_+(k)^*S_-(k)=I+K(k).
\tag{7.1}
\]

碰撞频率 \(k_0\) 有 \(K(k_0;\cdot,d)=0\)，而变频 Green 恒等式给光滑核对角

\[
\boxed{
-i\,\partial_kK(k_0;d,d)
=\frac{k_0^2}{4\pi^2}\int_\Omega|U|^2dx>0.}
\tag{7.2}
\]

为固定常数，令
\(W=\partial_k(U_--U_+)|_{k_0}\)、
\(h=\partial_k(f_--f_+)(\cdot,d;k_0)\)。在两个外域的截断 Green 式相减后，
公共外域相消，得到

\[
\int_{S_R}(\bar U\,\partial_rW-W\partial_r\bar U)dS
=-2k_0\int_\Omega|U|^2dx.
\tag{7.2a}
\]

因零阶远场差为零，\(W=r^{-1}e^{ik_0r}h+O(r^{-2})\)。保留
plane--outgoing 与 outgoing--outgoing 两项，(7.2a) 的极限是

\[
-4\pi h(d)+2ik_0\int_{\mathbb S^2}h(\theta)
\overline{f_+(\theta,d;k_0)}dS
=-2k_0\int_\Omega|U|^2dx,
\tag{7.2b}
\]

这等价于 (7.2)。所以其正号和 \(4\pi^2\) 归一化不是抽象
inside--outside 类比。

\(\delta_d\notin L^2(\mathbb S^2)\)，所以 (7.2) 是光滑核的点值，不是 Hilbert
空间 eigenvector 的二次型。幺正 Ward 恒等式在零列点只给
\(\Re\partial_kK(k_0;d,d)=0\)，与 (7.2) 完全相容。它证明该固定 pair、固定方向的
回返频率孤立，却不禁止一次严格正向穿越。因此

\[
\boxed{
m=2\ \&\ [-i\partial_kK(k_0;d,d)>0]
\Longrightarrow K(k_0;\cdot,d)\ne0
}
\tag{7.3-FALSE}
\]

是 P3 的首个具体假式。full-aperture inside--outside eigenphase 结果也不能把分布
原子自动升级成 \(L^2\) 通道。

## 8. C1：rank-two 谱种子与对称群排除

### 8.1 对称接管定理

若紧群 \(H\subset O(3)\) 同时保持 \(D_-,D_+\)，散射协变性给

\[
d\in Z\Rightarrow Hd\subset Z.
\tag{8.1}
\]

在 N2 下 \(Z=\{d\}\)，故每个 \(h\in H\) 固定 \(d\)。入射场不变，物理外问题
唯一性给 \(U(hx)=U(x)\)。由 (4.4)，\(H\) 在整个 \(E_{k,\mathbb R}\) 上逐点
平凡。因此：

\[
\boxed{\text{任何非平凡 symmetry-protected doublet 都不能产生 N2 碰撞。}}
\tag{8.2}
\]

### 8.2 固定 \(k\) 的精确解析 \(m=2\) seed

从隔离的球壳 \(\ell=1\) 三重谱簇出发，固定内球并把外面形变为

\[
r=b\{1+tP_2(\cos\theta)\}.
\tag{8.3}
\]

Hadamard 矩阵在 \(Y_{1m}\) 基中对角，精确 Gaunt 值为

\[
\int P_2|Y_{10}|^2=\frac25,
\qquad
\int P_2|Y_{1,\pm1}|^2=-\frac15.
\tag{8.4}
\]

所以 \(m=0\) 支与 \(|m|=1\) 支一阶严格分离；\(O(2)\) 对称使后者在所有充分小
非零 \(t\) 保持精确二重，隔离 Riesz 谱隙排除第三支。按

\[
c(t)=\frac{\sqrt{\Lambda_1(t)}}k
\tag{8.5}
\]

缩放整个 pair，即得任意预定 \(k\) 的实解析严格嵌套 \(m=2\) 壳层。

这仍不是反例。非轴向 \(d\) 的 \(SO(2)\) 轨道无限，与 \(Z=\{d\}\) 矛盾；
轴向 \(d\) 的物理场是 weight zero，而二重空间是 weight one。故该 seed 对每个方向
都有 \(Z=\varnothing\)。

因此第一条构造假箭头是

\[
\boxed{\text{精确二重谱 seed}\Longrightarrow\text{真实平面波原子 Cauchy 匹配}.}
\tag{8.6-FALSE}
\]

真正候选只能是无对称 accidental doublet，或对称群在两支上均为 trivial
representation 的 accidental crossing。

## 9. C2：第二结点面构造

### 9.1 entire seed 与解析 Cauchy germ 都不够

给定实解析外面 \(\Gamma_+\) 上的完整 Cauchy 数据 \((0,q_+)\)，
Cauchy--Kowalevski 只给向内唯一的局部解析 germ；它不推出该 germ 在更深处回到
第二张零面。径向解

\[
j_0(k|x|)=\frac{\sin(k|x|)}{k|x|}
\tag{9.1}
\]

在 \(|x|=\pi/k\) 有简单零面，而在 \(0<|x|<\pi/k\) 无第二张零球面，已经反驳
这个局部到全局箭头。

另有一个严格的 entire no-go。若全空间 entire Helmholtz 解 \(H\) 满足

\[
H-e^{ikd\cdot x}=z,\qquad z\text{ 在无界外域 classical outgoing},
\tag{9.2}
\]

则对 \(z\) 在球上的 Green 通量取虚部，左端因全空间正则恒为零，Sommerfeld 极限
却为 \(k\|z^\infty\|_2^2\)。故 \(z^\infty=0\)，Rellich 和 UCP 给 \(z=0\)。
所以真实候选向内延拓的不可去奇性必须全部藏在 \(D_-\) 内；先用 entire/Herglotz
结点规定制造双面，再把余项称作 outgoing，是在 (9.2) 处非法。

### 9.2 实曲面速度的横向相位门

若 \(U_t=U_0+t\dot U+O(t^2)\)，且 \(U_0=0\) 于 \(\Gamma\)，零面以实法向
速度 \(h\) 移动，则在 \(q=\partial_\nu U_0\ne0\) 的正则片上

\[
\dot U+qh=0.
\tag{9.3}
\]

由于 \(h\in\mathbb R\)，必要且充分的逐点一阶条件是

\[
\boxed{
\Im(\dot U\bar q)=0,\qquad
h=-\frac{\Re(\dot U\bar q)}{|q|^2}.}
\tag{9.4}
\]

故

\[
\boxed{h=-\dot U/q\in\mathbb R}
\tag{9.5-FALSE}
\]

在未先证明第一条相位等式时是非法的；\(q=0\) 处还需完整高阶 jet 条件。

内面速度到正距离外面的 shape trace 算子

\[
T_{+-}:H^s(\Gamma_-)\longrightarrow H^t(\Gamma_+)
\quad\text{对所有 }t
\tag{9.6}
\]

是无限平滑的。外面实速度只能消去 \(q_+\mathbb R\) 方向，承重线性块为

\[
\Pi_{q_+}^{\perp}T_{+-}(-q_-h_-)=f_\perp,
\qquad
\Pi_q^\perp z=\frac{\Im(z\bar q)}{|q|}.
\tag{9.7}
\]

等正则空间中的左端紧且 range 非闭，故普通 Banach IFT、有限 multipole matching
和只用 Runge 接近都不能关闭 exact root；这并不证明根不存在。

### 9.3 可分离与固定相位子类

两张共焦 prolate spheroid 上，真实平面波具有无限多个非零 spheroidal angular
系数；内面声软散射逐角通道解耦。若总场又在第二张共焦面恒零，则每个被激发通道
都给同一 \(k^2\) 的壳层 Dirichlet 本征函数，造成无限重数，与有界壳层的紧
resolvent 矛盾。因此该可分离双面子类被排除。这里必须保留“同一共焦坐标、通道
完全解耦、平面波展开确有无限非零系数”三个前提，不能外推到一般双面。

若某常相位 \(e^{i\vartheta}U\) 在 \(X_-\) 的非空开集为实，UCP 使它在整个
\(X_-\) 为实；沿 \(x=td\) 将要求
\(\sin(kt+\vartheta)=O(t^{-1})\)，矛盾。热核 standing-wave 双面在
\(s<1\) 仍只是 Herglotz incidence，不能直接算终端反例。本轮不把任何“热核端点
必发散”命题用作承重结论：固定球的物理散射 multiplier 实际可超阶乘衰减；若要
排除某个特定 fixed-phase standing-sheet completion，必须另给该 completion 的
逐模乘子和收敛空间。

### 9.4 C2 裁决与局部修复

C2 没有得到真实平面波 exact root。其最短剩余方程必须直接写成

\[
U_{D_-}(X_+(\omega))=0\quad(\omega\in\mathbb S^2),
\tag{9.8}
\]

并同时保持嵌入、正间距、所有 continuation 奇性位于 \(D_-\)、classical
outgoing 及 \(m=2\)。若先以 \(\Re(e^{i\vartheta}U)=0\) 消去实零图，则横向
相位方程只有在相应局部 gauge 满足
\(\Re(e^{i\vartheta}q)\ne0\) 时才与 (9.8) 等价；仅写 \(q\ne0\) 不够。
这是敌审要求的局部修复，不改变“未构造”的裁决。

## 10. 非作者敌意审计

本轮使用两个不同作者背景的非作者敌审，并由根代理再作第三次逐式复核。任何审计者
不审自己写的作者轨；交叉覆盖如下：

| 承重对象 | 敌审 A | 敌审 B | 根复核 |
|---|---:|---:|---:|
| N2 四条编译 | PASS | PASS | PASS |
| P1 Calderón 尾 | PASS AFTER ONE LINE | 非作者复核 | PASS |
| P2 薄环面全谱模型 | PASS | 非作者复核 | PASS |
| P3 positive crossing | PASS | PASS | PASS |
| C1 Hadamard / symmetry no-go | 非作者复核 | PASS WITH REPAIR | PASS |
| C2 second-sheet track | 后续补审 | PASS WITH REPAIR | PASS WITH REPAIR |

敌审 A 对根轨、P1、P2 的总裁决是 `PASS_WITH_LOCAL_REPAIRS`。它独立核对了：

1. \(m\) 的复维等于实特征空间实维，而不是四维；每个壳层分支贡献两个实态；
2. (4.7) 只在合法的连通 \(X_-\) 中延拓，(4.8) 的有限指数和比较成立；
3. single-layer 跳跃、Calderón 共轭和 Hermitian Green 通量号一致；
4. (5.5) 的 Herglotz transform 若为零，其 entire 波及边界 Cauchy 数据均为零，
   从而与非零物理散射矛盾；这补足“平滑尾严格非零”的一行单射论证；
5. 薄环面模型中 (6.4) 确实把 \(\mu_{n,1}\) 隔离在所有第二径向模以下，势
   \(\ell^2/r^2\) 的严格次序给总复重数恰二。

它要求的两个局部修复都不承重：若在 P2 中使用 global phase，需对
\(\Omega\setminus K\) 作合法 cutoff；若声称外零面解析，需显式加入解析边界与
非临界法向导数，而不能从 \(C^\infty\) 自动升级。

敌审 B 首先发现 C1 草稿的一处过宽端点句：某个特定 standing-wave
time-reversal completion 在热核参数趋于原子时高角发散，不等于“所有热核声软
散射尾都发散”；例如固定球的物理散射 multiplier 还能提供超阶乘衰减。主文件已
删除该过宽升级，只保留第 9.3 节的特定 fixed-phase 量词。敌审 B 还要求 C2 的
实零图消元写成局部相位 gauge：\(q\ne0\) 本身不足，必须在相应片上有
\(\Re(e^{i\vartheta}q)\ne0\)。第 9.4 节已完成该修复。

敌审 B 与一名独立补充审计者还逐项通过了：

* 球壳 Hadamard 的 \(2/5,-1/5\) Gaunt 值、\(L^2\) 归一化只改变共同正因子，
  \(O(2)\) 确实保护精确 doublet；
* C1 的全方向非碰撞邻域若使用，须同时调用 \(S^2\) 紧致性和 far-field map 对
  shape 的连续性；主文件不把该邻域作为承重箭头；
* P1 在 \(H^{-1/2}\) 密度下的球面变换须按分布对偶解释，结论仍是
  \(C^\infty(\mathbb S^2)\) 密度且尾严格非零；
* 共焦 spheroid 的无限通道论证在轴向入射时由
  \(\partial_\xi^j e^{ic\xi\eta}=(ic\eta)^je^{ic\xi\eta}\) 的无限线性无关性补足，
  非轴向时由方位 Fourier--Bessel 无限尾补足；裁决仅限该可分离子类；
* C2-(8.1) 的原写法确有显式局部反测：在 \(x_3=0\) 上取
  \(U=i(\cos kx_3+k^{-1}\sin kx_3)\)，则 \(U=i,q=i\)，有
  \(q\ne0,\Re U=0,\Im(U\bar q)=0\)，但 \(U\ne0\)。第 9.4 节的 local-gauge
  修复因而是必需的。

两名敌审都没有找到能够把 (1.2) 推到矛盾的合法等式，也没有认证 exact
true-plane-wave construction；因此审计结论仍为 `N2 OPEN`，不能晋升。

## 11. 外部文献作用域检查

本轮只把外部文献用于检查已知定理的量词边界，不把文献标题替代证明：

1. Ikehata 明确把一般固定 \(k,d\) 单平面波问题称为尚未完全解决，并复述
   Colton--Sleeman 的小波数／先验包围球唯一性；其正 supersolution 结果仍有相应
   先验谱条件（[arXiv:1912.05139](https://arxiv.org/abs/1912.05139)）。
2. Stefanov--Uhlmann 给的是 fixed-energy/fixed-angle **local** uniqueness，不能
   替代这里的任意严格嵌套 pair 全称门
   （[Proc. AMS 132 (2004), DOI 10.1090/S0002-9939-03-07363-5](https://doi.org/10.1090/S0002-9939-03-07363-5)）。
3. 近期 inside--outside 工作显式使用 full-aperture fixed-frequency far fields；
   它不把单个分布原子列变成 \(L^2\) eigenchannel
   （[Audibert--Haddar--Pourre, DOI 10.1137/25M1743806](https://doi.org/10.1137/25M1743806)）。
4. 重数二本征函数的 nodal-set 形变理论说明该几何本身丰富，但不提供真实平面波
   outgoing Cauchy 匹配
   （[Lyons, arXiv:2312.05369](https://arxiv.org/abs/2312.05369)）。

这些文献与本轮证明一致地只关闭特殊尺度、局部或 full-aperture 范围；没有一项
给出第 18.4 节冻结的原子门。

## 12. 接管迁移说明

接管前的错误等式和自由边界对象已被新的非作者审计重新编号并统一移到第 18 节。
本节不再登记并行箭头；所有后续引用以 (18.1) 与 (18.2) 为准。

## 13. 量词、共轭、法向与函数空间终审

| 项目 | 冻结量词/空间 | 审计 |
|---|---|---|
| \(k\) | 预先固定正数；变频仅用于 (7.2) 的局部导数 | 未当自由调参 |
| \(d\) | 终端目标中的系数一真实平面波方向 | 未换 Herglotz |
| pair | 先固定 \((D_-,D_+)\)，再定义 \(Z\) | 未交换量词 |
| 外域 | \(X_\pm\) 均连通 | UCP 只在合法域 |
| 壳层 | 初始可多分支；\(m=2\) 后才证明连通 | 未偷设 simply connected |
| 谱维数 | \(m\) 为复维；等于实特征空间实维 | 未误写为两倍 |
| 共轭 | outgoing 的共轭是 incoming | 见 (5.3)--(5.6) |
| 法向 | 壳层内边界法向为 \(-\nu_-\) | Hadamard/Green 号分开 |
| 原子 | \(\delta_d\in\mathcal D'\setminus L^2\) | 只取 smoothing kernel 列 |
| Cauchy | \(H^{1/2}\oplus H^{-1/2}\)；本征 Neumann 空间有限维闭 | 未用 dense=range |
| radiation | scattered field classical Sommerfeld outgoing | 构造轨未绕过 |
| 数值 | 本轮没有以有限截断认证任何箭头 | 无尾部冒充 |
| 结论 | 仅 N2 编译与子类 no-go | 未升级一般唯一性 |

## 14. 接管同化分界

第 4--13 节保留接管前已审定的 N2 编译与三条失败排除轨；以下只加入本批输入经
非作者重证后能够冻结的定理、子类排除和反测，不复述数据包叙事。

## 15. 接管后可冻结的局部定理

### 15.1 双边 Neumann 迹与公共解正规形

令

\[
T_\pm:E_k(\Omega)\longrightarrow H^{-1/2}(\Gamma_\pm),
\qquad T_\pm\phi=\partial_{\nu_\pm}\phi|_{\Gamma_\pm},
\tag{15.1}
\]

其中内壳层外法向在 \(\Gamma_-\) 上是 \(-\nu_-\)；改变这一整体符号不影响单射。
若 \(T_+\phi=0\)，则把 \(\phi\) 在一块外侧邻域零延拓。Dirichlet 迹与 conormal
迹同时为零，使界面分部积分没有 \(\delta_{\Gamma_+}\) 或
\(\partial_\nu\delta_{\Gamma_+}\) 源。零延拓是弱 Helmholtz 解，在外侧开集为零；
由 UCP 和已证的 \(\Omega\) 连通性，\(\phi=0\)。内边界同理，故

\[
\boxed{T_+\text{ 与 }T_-\text{ 都在 }E_k(\Omega)\text{ 上单射}.}
\tag{15.2}
\]

在 \(m=2\) 碰撞下，若 \(q_\pm=T_\pm U\)，则

\[
T_\pm(E_k)=\operatorname{span}_{\mathbb C}
\{q_\pm,\overline{q_\pm}\}.
\tag{15.3}
\]

再令 \(\mathcal X\) 为 \(X_-\) 中满足 Helmholtz、在两张边界上为零、但允许
incoming 与 outgoing 两种球面渐近的公共解空间。限制映射
\(\mathcal X\to E_k(\Omega)\) 由 UCP 单射；而 \(U,\bar U\in\mathcal X\) 线性无关，
故

\[
\boxed{\mathcal X=\operatorname{span}_{\mathbb C}\{U,\bar U\}.}
\tag{15.4}
\]

这里不能把 \(\mathcal X\) 偷换为“平面波加 classical outgoing”类，因为
\(\bar U\) 的散射部分是 incoming。故 (15.4) 不是第二坏方向的构造。

### 15.2 固定 pair 的原子频率穿越

取统一归一化后的相对散射算子

\[
R(k)=S_+(k)^*S_-(k)=I+K(k),
\qquad K(k)\in\Psi^{-\infty}(\mathbb S^2).
\tag{15.5}
\]

碰撞的合法原子陈述是平滑列

\[
K(k_0;\cdot,d)=0,
\tag{15.6}
\]

而不是 \(\delta_d\in L^2\)。对固定边界作 \(k\)-微分，Green 恒等式、两界面
法向以及 stationary-phase 常数合并为

\[
\boxed{
-i\,\partial_kK(k_0;d,d)
=\frac{k_0^2}{4\pi^2}\int_\Omega |U|^2\,dx>0.}
\tag{15.7}
\]

所以同一固定 pair、同一方向的碰撞频率在 \(k_0\) 附近孤立且横截。它没有排除
\(k_0\) 本身，也没有使用 \(m=2\)，因此不是 N2 exclusion。

壳层 DtN 极点的有限维主部

\[
M(z)=A+\frac{C}{\lambda_0-z},\qquad C>0,
\tag{15.8}
\]

经 Cayley 变换 \(\Sigma=(M-iI)(M+iI)^{-1}\) 反而给

\[
-i\partial_k\Sigma(k^2)|_{k_0}=4k_0C^{-1}>0.
\tag{15.9}
\]

因此“正 residue／正 time delay 自动禁止返回 1”是被严格反驳的推理。

### 15.3 抽象原子回返只作 no-go 反测

抽象模型

\[
R_{\rm eff}(k)=I+(\sigma(k)-1)P_g
+\sum_{n\ge1}(b_n(k)-1)P_{\varphi_n}
\tag{15.10}
\]

可同时做到幺正、互易、平滑、迹类和
\(K_{\rm eff}(k_0;\cdot,d)=0\)，而 \(K_{\rm eff}(k_0)\ne0\)。要使其在每个
紧 \(k\)-集上连同所有角向与 \(k\)-导数收敛，必须取
\(|\alpha_n|\to\infty\)，再用对角法令 \(\gamma_n\downarrow0\)；若极点
\(\alpha_n\) 在紧集内聚集，则 \(b_n(\alpha_n)-1=-2\)，原先仅凭
\(\gamma_n\downarrow0\) 的求和论证是假的。

修复后的 (15.10) 只证明：抽象酉性、因果性、正留数和迹类正则性不足以排除原子列
回返。没有 Weyl realization 定理把它实现成“三维欧氏 Laplacian + 严格嵌套双
Dirichlet 面 + 系数一真实平面波”，所以它不是反例候选。

## 16. 外球严格子路线：两个独立降维证明

### 16.1 连续对称继承定理

**定理 16.1（S-INHERIT）。** 设 \(D\) 为边界 \(C^2\)、外域连通的声软障碍物，
\(H\le SO(3)\) 为连通紧群且 \(hd=d\)。若

\[
u_D^\infty(h\widehat x;d,k)=u_D^\infty(\widehat x;d,k)
\quad(\forall h\in H,\ \widehat x\in\mathbb S^2),
\tag{16.1}
\]

则 \(hD=D\) 对所有 \(h\in H\) 成立。

**证明。** 散射协变性给

\[
u_{hD}^\infty(\widehat x;d,k)
=u_D^\infty(h^{-1}\widehat x;h^{-1}d,k)
=u_D^\infty(\widehat x;d,k).
\tag{16.2}
\]

Stefanov--Uhlmann 的 fixed-energy/fixed-angle 局部唯一性定理：对每个固定
\(C^2\)、连通补集障碍物 \(D\) 及固定 \(k,d\)，存在一个 boundary-normal-graph
邻域，在其中同一完整远场蕴含同一障碍物。旋转作用对 \(h\) 连续；故在单位元某邻域
\(V\subset H\) 中，\(hD\) 是 \(D\) 的小法向图，(16.2) 给 \(hD=D\)。稳定子

\[
H_D=\{h\in H:hD=D\}
\tag{16.3}
\]

既闭又含单位元开邻域，因而是开子群；连通群没有真开子群，所以 \(H_D=H\)。证毕。

原定理明确固定 \(k,d\)，障碍物边界为 \(C^2\) 且补集连通；这里仅把它应用于
无穷小旋转，绝未升级成任意 pair 的全局唯一性
（[Stefanov--Uhlmann 原文](https://www.math.purdue.edu/~stefanop/publications/obst.pdf)）。

若 \(D_+=B_R(0)\)，其单平面波远场在
\(H=SO(2)_d\) 下不变。与它同远场的 \(D_-\) 因而必须绕 \(d\) 轴对称。此结论仍
允许两个平凡 \(SO(2)\) 表示组成 accidental doublet，故不排除 N2。

### 16.2 不借助逆问题局部定理的零面证明

外球物理总场 \(U_R\) 在 \(\mathbb R^3\setminus\{0\}\) 实解析并满足

\[
U_R(Qx)=U_R(x)\qquad(Q\in SO(2)_d).
\tag{16.4}
\]

设 \(S\subset\mathbb R^3\setminus\{0\}\) 是紧致、无边界、嵌入 \(C^1\) 曲面且
\(U_R|_S=0\)。令旋转 Killing 场 \(\xi(x)=d\times x\)。在
\(q=\partial_\nu U_R\ne0\) 的点，切向导数为零给
\(\nabla U_R=q\nu\)，而 (16.4) 给 \(\xi\cdot\nabla U_R=0\)，故
\(\xi\cdot\nu=0\)。这些点在每个分支稠密：否则某开片上 Dirichlet、Neumann
迹同时为零，零延拓没有界面分布源，UCP 迫使 \(U_R\equiv0\)。连续性于是给

\[
\xi(p)\in T_pS\qquad(p\in S).
\tag{16.5}
\]

完整旋转流在紧致无边界 \(S\) 上全时存在，故 \(Q(S)=S\)。独立地，若某点
\(\xi\notin TS\)，映射 \((t,p)\mapsto Q_tp\) 在该点满秩，便会把零集扩成三维开集，
同样与解析唯一性矛盾。

因此每张完整第二零面都是一般旋转面；不能把“旋转面”升级成球、星形径向图或
genus zero。

## 17. 外球子类排除与构造反测

### 17.1 所有内球严格排除

若两个同心球半径为 \(a<R\)，记 \(A=ka,K=kR\)。同一远场迫使每个角阶满足

\[
D_\ell(A,K)=j_\ell(A)y_\ell(K)-j_\ell(K)y_\ell(A)=0.
\tag{17.1}
\]

\(D_0=0\) 给 \(K-A=n\pi\)，而

\[
D_1(A,K)=(-1)^n\frac{A-K}{A^2K^2}\ne0,
\tag{17.2}
\]

矛盾。这里用了真实平面波激活所有 \(m=0\) 角阶的无限尾，不是有限模截断。

若两球球心分别为 \(0,c\ne0\)，等远场先给两个 scattered fields 在共同无界域
相等。各球显式场分别解析于 \(\mathbb R^3\setminus\{0\}\) 与
\(\mathbb R^3\setminus\{c\}\)；UCP 把等式延到
\(\mathbb R^3\setminus\{0,c\}\)。每个场借另一场使自己的中心奇性可去，得到整空间
outgoing Helmholtz 解，只能为零；这与非零平面波不可能在球面上零矛盾。因此

\[
\boxed{\text{同一真实平面波下，任意两个不同球的完整远场不可能相同}.}
\tag{17.3}
\]

此证明不能推广到非球内面，因为一般场没有第二个已知点中心供可去奇点论证使用。

### 17.2 径向种子的直线同伦无标准 \(C^1\) 分支

取 \(A=ka,K=kR=A+n\pi\) 的径向 \(j_0\) 双球种子。其基准总场是

\[
V_0(r)=e^{-iA}\frac{\sin(kr-A)}{kr},
\]

所以 \(A\) 无需是 \(\pi\) 的整数倍，而 \(V_0(a)=V_0(R)=0\)。再沿

\[
u_\varepsilon^i=j_0(kr)+\varepsilon
\bigl(e^{ikd\cdot x}-j_0(kr)\bigr)
\tag{17.4}
\]

作直线入射同伦。若存在在 \(\varepsilon=0\) 可微、具有实法向速度
\(f,g\in\mathcal D'(\mathbb S^2)\) 及合法一阶 outgoing 场的双零面分支，则对
\(\ell\ge1\) 消去一阶 outgoing coefficient 后有

\[
-\frac{e^{-iA}}a\frac{h_\ell^{(1)}(K)}{h_\ell^{(1)}(A)}f_\ell
+\frac{(-1)^ne^{-iA}}R g_\ell=-\mathcal P_\ell,
\tag{17.5}
\]

\[
\mathcal P_\ell=(2\ell+1)i^\ell
\left[j_\ell(K)-j_\ell(A)
\frac{h_\ell^{(1)}(K)}{h_\ell^{(1)}(A)}\right].
\tag{17.6}
\]

实速度条件给

\[
f_\ell=a\,
\frac{\Im(e^{iA}\mathcal P_\ell)}
{\Im\{h_\ell^{(1)}(K)/h_\ell^{(1)}(A)\}}.
\tag{17.7}
\]

大阶渐近为

\[
\Im\frac{h_\ell^{(1)}(K)}{h_\ell^{(1)}(A)}
=\frac{K^\ell A^{\ell+1}}
{(2\ell+1)[(2\ell-1)!!]^2}
\bigl(1+O(\ell^{-1})\bigr),
\tag{17.8}
\]

\[
\mathcal P_\ell=i^\ell\frac{K^\ell}{(2\ell-1)!!}
\bigl(1+O(\ell^{-1})\bigr).
\tag{17.9}
\]

至少一个无限模 \(4\) 同余类上分子有统一非零下界，故

\[
|f_\ell|\ge c a\,
\frac{(2\ell+1)(2\ell-1)!!}{A^{\ell+1}}.
\tag{17.10}
\]

右侧快于任意 \(C^\ell\ell^N\)，而球面分布的归一化球谐系数至多多项式增长，矛盾。
相关大阶公式可由
[NIST DLMF §10.57](https://dlmf.nist.gov/10.57) 交叉核对；形状导数边界条件
\(\dot U=-f\partial_\nu U\) 与
[Hettlich](https://doi.org/10.1088/0266-5611/11/2/007) 的标准框架一致。

精确量词只排除 (17.4) 这条参数化在种子处的标准 \(C^1\) 分支。它不排除非可微或
平坦重参数化、远离种子的孤立真根、其他入射路径或一般非球旋转第二零面。

### 17.3 区间母包的合法结论

外球 partial-wave 公式及 mode 40 之后的九个 jet 尾在焦点盒

\[
4\le R\le6,\qquad 0.8\le r/R\le0.9,\qquad 0.75\le\mu\le1
\tag{17.11}
\]

通过了全模区间 evaluator 审计，相邻尾项比严格小于 \(0.13\)。但重放账本给

\[
N_{\rm UNIQUE\_ROOT}=0;
\tag{17.12}
\]

内部与正极系统保留正测度未决叶，仅有 \(161\) 个指定边界 dyadic 盒被排除。
\(\mu=-1\)、大部分 \(s\)、\(R\notin[4,6]\) 及全局拓扑均未覆盖。即便找到点态
Jacobian 秩降根，也还需相位兼容 continuation、闭合、极点正则、嵌入及包围原点。
所以该计算既不是存在证书，也不是无根证书。

## 18. 非作者敌审、失败箭头与唯一未证箭头

### 18.1 交叉覆盖

| 承重机制 | 非作者审计 1 | 非作者审计 2 | 根复核 |
|---|---|---|---|
| takeover T1--T8 | `PASS_AFTER_REPAIR` | crossing 独立重算通过 | `PASS_AFTER_REPAIR` |
| 双迹单射／正规形 | `PASS_WITH_SCOPE` | 根逐界面复核 | `PASS` |
| 正原子 crossing | 固定边界重算通过 | 抽象 Cayley 反测通过 | `NON-EXCLUSION` |
| 连续对称继承 | 独立证明通过 | 独立证明通过 | 原论文量词复核通过 |
| 外球零面轴对称 | Killing 场证明通过 | 满秩开集证明通过 | `PASS` |
| 任意双球排除 | partial-wave 尾通过 | 两中心可去奇点通过 | `PASS` |
| 直线同伦 blocker | 高模推导通过 | 量词敌审通过 | `PASS_WITH_QUANTIFIER_LOCK` |
| outer-sphere interval 包 | all-mode evaluator 通过 | cover／root 账本敌审 | `NO_ROOT_CERTIFICATE` |

### 18.2 被阻断的等价或错误升级

以下均不得作为进展：

1. \(K(k_0)\delta_d=0\Rightarrow\delta_d\in\ker_{L^2}(R(k_0)-I)\)：
   \(\delta_d\notin L^2\)，这是类型错误；
2. \(\operatorname{Ran}K(k_0)^*\not\subset\ker\operatorname{ev}_d\)：它与 nested
   no-collision 逐字等价，不是较易引理；
3. 正 crossing／正 spectral shift／正 residue \(\Rightarrow\) no return：由
   (15.9)--(15.10) 反驳；
4. 连续对称继承 \(\Rightarrow\) 障碍物为球：假的升级；只得到轴对称；
5. rank-loss point \(\Rightarrow\) 零曲线或闭零面：缺少相位兼容与全局闭合；
6. 有限 Herglotz 双球 seed \(\Rightarrow\) 真平面波反例：入射类型错误，且
   \(\ell=0,4\) 球壳谱重数至少 \(1+9=10\)，不是二；
7. 直线同伦不可微 \(\Rightarrow\) 不存在孤立真根：量词越界。

### 18.3 FIRST FALSE LINE

接管前已冻结的第一条字面类型假式保持不变：

\[
\boxed{
\Phi\in E_k(\Omega)
\Longrightarrow
\Phi\in\operatorname{span}_{\mathbb R}\{\Re U,\Im U\}.}
\tag{18.1-FALSE}
\]

正确版本是：实值本征函数使用实系数；一般复值本征函数使用复系数。后续出现的
\(\delta_d\in L^2\) 误写列入阻断账本，但不另立第二个 `FIRST_FALSE_LINE`。

### 18.4 唯一 FIRST UNPROVED ARROW

同化后仍只有一个目标级箭头：

\[
\boxed{
\begin{gathered}
\text{决定是否存在 symmetry-neutral 的 }D_-\Subset D_+
\text{ 与 }U=e^{ikd\cdot x}+w^s,\\
(\Delta+k^2)U=0\text{ 于 }X_-,\qquad
w^s\text{ classical Sommerfeld outgoing},\\
U|_{\partial D_-}=U|_{\partial D_+}=0,\qquad
\dim_{\mathbb C}E_k(D_+\setminus\overline{D_-})=2,\\
D_\pm\text{ 为嵌入 }C^\infty\text{（或解析）障碍物，且 }X_\pm\text{ 连通。}
\end{gathered}}
\tag{18.2-UNDECIDED}
\]

外球问题

\[
\exists R>0\text{ 与包围 }0\text{ 的非球嵌入闭旋转面 }
S\Subset B_R(0),\quad U_R|_S=0,
\tag{18.3}
\]

再加壳层恰为 \(m=2\)，只是 (18.2) 的一个 symmetry-neutral 搜索切片，不登记为
第二未证箭头。若只追求终端反例，(18.3) 的任何 admissible 解已经足够，不必先验
要求 \(m=2\)；若专门关闭 N2，则还必须认证谱重数恰二。

## 19. 接管后持久化目标状态

```text
TARGET_HASH = 71c450f9fe712c4ecd633a195ea12b72371c04de58007988ea0f1da380a5c682

CURRENT_TERMINAL_FORK = N = STRICT_NESTED_MINIMAL_ACTIVE_PRODUCT

CURRENT_LOAD_BEARING_STATEMENT = N2-MINIMAL-ATOM-GATE:
  decide existence/nonexistence of the exact free-boundary PDE system (18.2)

N2_PROOF_STATES = {
  OMEGA_CONNECTED: PROVED,
  REAL_EIGENSPACE_BASIS: PROVED_WITH_TYPE_CORRECTION,
  COMPLEX_EIGENSPACE_BASIS: E_C = span_C{U, conjugate(U)},
  FIXED_PAIR_BAD_SET: Z = {d},
  DOUBLE_NEUMANN_TRACE_INJECTIVITY: PROVED,
  BIDIRECTIONAL_COMMON_SOLUTION_SPACE: span_C{U, conjugate(U)},
  P1_CALDERON_EXCLUSION: NOT_PROVED__NONZERO_SMOOTH_TAIL_IDENTIFIED,
  P2_NODAL_PHASE_EXCLUSION: NOT_PROVED__EXACT_TOROIDAL_COUNTERTEST,
  P3_POSITIVE_CROSSING: PROVED_BUT_REFUTED_AS_EXCLUSION,
  SYMMETRY_PROTECTED_N2: EXCLUDED,
  CONTINUOUS_SYMMETRY_INHERITANCE: PROVED,
  OUTER_SPHERE_INNER_BALL: EXCLUDED,
  OUTER_SPHERE_GENERAL_INNER_SURFACE: REDUCED_TO_NONSPHERICAL_ROTATION_SURFACE,
  SYMMETRY_NEUTRAL_N2: OPEN
}

N2_CONSTRUCTION_STATES = {
  EXACT_TRUE_PLANE_WAVE_PAIR: NONE,
  EXACT_ANALYTIC_m2_SPECTRAL_SEEDS: CONSTRUCTED_BUT_NONPHYSICAL,
  ABSTRACT_ATOMIC_RETURN_MODEL: CONSTRUCTED_AFTER_SUMMABILITY_REPAIR__NON_EUCLIDEAN,
  FINITE_HERGLOTZ_DOUBLE_SPHERE_SEED: NONPHYSICAL_AND_MULTIPLICITY_AT_LEAST_10,
  RADIAL_SEED_STRAIGHT_HOMOTOPY: NO_STANDARD_C1_BRANCH,
  OUTER_SPHERE_ALL_MODE_EVALUATOR: CERTIFIED_ON_NAMED_BOX,
  OUTER_SPHERE_ROOT_OR_NO_ROOT: NOT_CERTIFIED,
  SECOND_NODAL_SHEET_FOR_TRUE_ATOM: OPEN,
  FINITE_MULTIPOLE_OR_NUMERICAL_RESIDUAL: NOT_PROMOTED
}

HOSTILE_AUDIT_STATES = {
  TAKEOVER_AUDIT: PASS_AFTER_REPAIR,
  RANK_TWO_PACKET: PASS_WITH_SCOPE_RESTRICTIONS,
  ATOMIC_CROSSING_PACKET: PASS_WITH_SCOPE_AND_SUMMABILITY_REPAIR,
  CONSTRUCTION_PACKETS: NO_TERMINAL_CANDIDATE,
  SYMMETRY_INHERITANCE: TWO_NONAUTHOR_PROOFS_PASS,
  OUTER_SPHERE_THREE_MECHANISM_CROSS_AUDIT:
    PASS__PASS__PASS_WITH_QUANTIFIER_LOCK,
  TERMINAL_CLAIM: NOT_CERTIFIED
}

FIRST_FALSE_LINE = equation (18.1):
  a general complex shell eigenfunction need not be a real linear
  combination of Re U and Im U.

FIRST_UNPROVED_ARROW = equation (18.2), and no equivalent range,
  relative-scattering, outer-sphere-subbox, or analytic-continuation
  restatement is registered separately.

QUANTIFIER_LEDGER = {
  k: FIXED_POSITIVE,
  d: FIXED_DIRECTION,
  incidence: EXACT_COEFFICIENT_ONE_PLANE_WAVE,
  radiation: CLASSICAL_SOMMERFELD_OUTGOING,
  pair: FIXED_BEFORE_BAD_DIRECTIONS_OR_FREQUENCY_DERIVATIVES,
  obstacles: BOUNDED_EMBEDDED_C_INFINITY_OR_ANALYTIC,
  exteriors: CONNECTED_FOR_BOTH_OBSTACLES,
  nesting: STRICT_POSITIVE_SEPARATION,
  shell_components: PROVED_ONE_UNDER_m2_COLLISION,
  m: COMPLEX_EIGENSPACE_DIMENSION_TWO,
  symmetry: NONTRIVIAL_PROTECTED_DOUBLETS_EXCLUDED;
            CONTINUOUS_DATA_SYMMETRY_INHERITED;
            TRIVIAL_REPRESENTATION_ACCIDENTAL_DOUBLET_OPEN,
  outer_sphere: GENERAL_INNER_SURFACE_ONLY_AXISYMMETRIC_NOT_SPHERICAL,
  Herglotz_incidence: FORBIDDEN_AS_TERMINAL_SUBSTITUTE,
  abstract_unitary_model: COUNTERTEST_ONLY_NOT_EUCLIDEAN_REALIZATION,
  interval_computation: ALL_MODE_EVALUATOR_ONLY_NO_ROOT_CERTIFICATE,
  local_uniqueness: USED_ONLY_FOR_INFINITESIMAL_ROTATIONS,
  arbitrary_finite_m: NOT_REACHED,
  nonnested_fork: NOT_TOUCHED,
  terminal_uniqueness: NOT_PROVED,
  terminal_counterexample: NOT_CONSTRUCTED
}
```

最终状态严格为

\[
\boxed{\texttt{CHECKPOINT_NOT_GOAL_COMPLETE}.}
\]

---

## 20. N2 深度续跑：裁决

~~~text
STATUS = CHECKPOINT_NOT_GOAL_COMPLETE
N2_MINIMAL_ATOM_GATE = UNDECIDED
N2_EXCLUSION = NOT_PROVED
N2_TRUE_PLANE_WAVE_COUNTEREXAMPLE = NOT_CONSTRUCTED
~~~

本次只续跑 (18.2)，没有开启非嵌套分支，也没有把新的等价 range 命题登记为进展。
两条独立证明轨、三条物理构造/反构造轨以及至少两名非作者敌审均已完成；其共同
裁决是：现有结构与 \(m=2\) 碰撞严格相容，三个可分离构造子族失败，而一般
symmetry-neutral 双自由边界仍未决定。

~~~mermaid
flowchart TD
  A["N2 假设：真实平面波 + 严格嵌套 + m=2"] --> B{"独立证明"}
  B --> C["相对 Ward：零列→同点零行"]
  C --> D["时间反演乘积逆序；不能得 -d 零列"]
  B --> E["Cauchy/Calderón：两周期碰撞核"]
  E --> F["纯 -d 不碰撞，但无矛盾"]
  A --> G{"物理构造"}
  G --> H["单 outgoing 中心：无二维零片"]
  G --> I["共焦 prolate 双面：无限谱重数矛盾"]
  G --> J["外球：全 R 负轴门未闭"]
  D --> K["一般 symmetry-neutral N2 仍开"]
  F --> K
  H --> K
  I --> K
  J --> K
~~~

## 21. 两条独立证明尝试

### 21.1 相对散射乘积次序

令 \(R=S_+^*S_-=I+K\)，其中 \(K\) 有光滑核。碰撞给

\[
K(\theta,d)=0\qquad(\forall\theta).
\tag{21.1}
\]

幺正 Ward 恒等式 \(K+K^*+K^*K=0\) 可合法地在光滑核层面推出

\[
K(d,\theta)=0\qquad(\forall\theta).
\tag{21.2}
\]

但若 \(Cf(\theta)=\overline{f(-\theta)}\) 且 \(S_j^*=CS_jC\)，则精确乘积为

\[
CR^*C=S_-S_+^*,\qquad CRC=S_+S_-^*.
\tag{21.3}
\]

因此本证明的首个假等式是

\[
\boxed{CR^*C=R.}
\tag{21.4-FALSE}
\]

单体互易性不使两个不同障碍物的散射算子交换。式 (21.2) 不能升级为
\(K(\theta,-d)=0\)。这也没有把 \(\delta_d\notin L^2\) 偷换成 Hilbert 空间本征向量。

### 21.2 Cauchy／时间反演条件闭包

对球面分布入射定义

\[
\mathcal K:=\ker_{\mathcal D'(S^2)}(F_+-F_-),\qquad
Tg=u_-[g]|_\Omega .
\tag{21.5}
\]

因为 \(F_\pm\) 是 smoothing，\(F_\pm\delta_d\) 合法。对每个
\(g\in\mathcal D'(S^2)\)，广义 Herglotz 波在障碍物边界上光滑，故其散射部分
仍由经典外 Dirichlet 问题定义并满足 Sommerfeld 条件。Rellich、共同 PDE 域中的
UCP 以及整空间 Herglotz 变换的单射性给

\[
T:\mathcal K\hookrightarrow E_k(\Omega).
\tag{21.6}
\]

若 \(S_j=I+\frac{ik}{2\pi}F_j\)，严格时间反演输入为

\[
g_0=\delta_d,\qquad
g_1=C S_jg_0
=\delta_{-d}-\frac{ik}{2\pi}\overline{A(-\,\cdot,d)}.
\tag{21.7}
\]

光滑尾严格非零；否则共同散射远场为零，Rellich 会迫使非零平面波在声软边界上
消失。时间反演形成二周期

\[
g_0\longleftrightarrow g_1,\qquad Tg_0=U,\quad Tg_1=\bar U.
\tag{21.8}
\]

在 \(m=2\) 条件下，(21.6)--(21.8) 确切给出

\[
\mathcal K=\operatorname{span}_{\mathbb C}\{g_0,g_1\},
\qquad \delta_{-d}\notin\mathcal K.
\tag{21.9}
\]

两名非作者分别重证了 (21.6)--(21.9)。但

\[
\boxed{
\{\mathcal K=\operatorname{span}(g_0,g_1),\
\delta_{-d}\notin\mathcal K\}
\not\Longrightarrow\text{N2 不存在}.}
\tag{21.10-NONSEQUITUR}
\]

这些式子是在假设 N2 已发生后得到的无矛盾正规形。把共轭态写成纯 \(-d\) outgoing
物理态的首假式仍是

\[
C S_j\delta_d=\delta_{-d};
\tag{21.11-FALSE}
\]

被删掉的正是 (21.7) 的非零光滑尾。

## 22. 三条独立物理构造/反构造尝试

### 22.1 单中心径向 outgoing 核

对

\[
U(x)=e^{ikd\cdot x}+a\frac{e^{ik|x-z_0|}}{4\pi|x-z_0|},
\tag{22.1}
\]

若 \(U=0\)，取模先给 \(|x-z_0|=|a|/(4\pi)\)，再取相位给
\(d\cdot(x-z_0)\) 落在离散同余层。零集至多是该球面上的纬圆、点或空集，不能
含相对开 \(C^1\) 二维片。因此这一精确真实平面波、经典 outgoing、可隐藏单奇点
的物理族在第一张障碍物边界之前已经失败。它不覆盖多中心或一般无限多极场。

### 22.2 共焦长旋转椭球双自由边界

取入射方向为共轴方向，令两面为
\(\xi=\xi_-<\xi_+\) 的共焦 prolate spheroids。真实平面波的每个角向投影

\[
P_n(\xi)=\int_{-1}^{1}e^{ic\xi\eta}S_n(\eta)\,d\eta
\tag{22.2}
\]

都是非零径向解。内椭球的精确物理解逐模为

\[
V_n(\xi)=P_n(\xi)-\frac{P_n(\xi_-)}{H_n(\xi_-)}H_n(\xi),
\qquad V_n\not\equiv0.
\tag{22.3}
\]

若外共焦面也是完整零面，完备角基投影给 \(V_n(\xi_+)=0\) 对每个 \(n\) 成立，
于是

\[
V_n(\xi)S_n(\eta),\qquad n=0,1,2,\ldots
\tag{22.4}
\]

成为同一有界壳层中无限多个线性无关的 \(k^2\)-Dirichlet 本征函数，违反 compact
resolvent 的有限重数。两名非作者独立核对了分离符号、\(P_n\not\equiv0\)、
\(H_n\ne0\)、全模物理解和 (22.4)。该结论只排除共焦共轴 prolate 子族。

### 22.3 外球加一般旋转内零面

外球 \(B_R\) 的精确场为

\[
U_R(r,\mu)=e^{ir\mu}
-\sum_{n\ge0}(2n+1)i^n\frac{j_n(R)}{h_n^{(1)}(R)}
h_n^{(1)}(r)P_n(\mu).
\tag{22.5}
\]

本稿给出了每个紧参数盒上的 \(r,\mu\)-jets 全无限模尾，并证明任何包围唯一奇点
0 的闭嵌入旋转零面必须同时穿过正、负轴。没有证明、也没有用有限搜索替代下面的
全参数断言：

\[
\boxed{
V_-(R,r):=\frac{U_R(r,-1)}{R-r}\ne0
\quad\forall R>0,\ 0<r<R.}
\tag{22.6-UNPROVED}
\]

即使发现 (22.6) 的根，还须证明轴极点相位兼容、局部 cap、全局闭合、嵌入、隐藏
奇点，以及壳层谱重数恰二。式 (22.6) 只是 (18.2) 的构造切片 blocker，不登记为
第二项目级未证箭头。

## 23. 非作者敌审与主文献核对

| 对象 | 敌审 A | 敌审 B | 独立交叉审计 |
|---|---|---|---|
| 相对 Ward／乘积次序 | PASS_AS_BLOCKER | PASS_AS_BLOCKER | 首假式 (21.4) |
| P1 分布 Cauchy 二周期 | PASS_CONDITIONAL | PASS_CONDITIONAL | (21.10) 不得升级 |
| 单中心 outgoing 核 | PASS_IN_SCOPE | PASS_IN_SCOPE | 无二维零片 |
| 共焦 prolate 双面 | PASS_IN_SCOPE | PASS_IN_SCOPE | 第二面导致无限重数 |
| 外球旋转内面 | PASS_AS_EXACT_BLOCKER_REPORT | PASS_AS_EXACT_BLOCKER_REPORT | (22.6) 未证；无有限盒升级 |

主文献量词也已重查。[Stefanov--Uhlmann](https://www.math.purdue.edu/~stefanop/publications/obst.pdf)
证明的是固定能量、固定角度的局部/小壳体积唯一性；
[Ikehata](https://arxiv.org/abs/1912.05139) 的正 supersolution 定理同样带低频/先验
几何条件。它们都不关闭 (18.2)。

[Ramm](https://arxiv.org/abs/1611.09952) 声称固定单入射的全局唯一性，但其 lifting
lemma 从共同外域

\[
\mathbb R^3\setminus\overline{D_1\cup D_2}
\]

把 \(u_1=u_2\) 直接延拓到

\[
\mathbb R^3\setminus\overline{D_1\cap D_2}.
\]

后一个集合含有只属于一个场 PDE 域的 ownership region；UCP 不能穿过另一障碍物
边界。两名独立审计均把这一步判为首个非法箭头。该审计否定的是证明，不是把论文
结论的否定当作反例。

## 24. N2 决定与唯一剩余箭头

现有作者稿和敌审都没有给出：

* 对任意 symmetry-neutral \(C^\infty\) 双自由边界的排除；或
* 一对满足真实单位平面波、classical outgoing、两张嵌入闭零面、连接外域及
  \(m=2\) 的精确障碍物。

所以 N2 未关闭，不能攻击任意有限重数扩展。唯一项目级未证箭头仍严格是
(18.2-UNDECIDED)；(21.4)、(21.11) 是已定位的假式，(22.6) 是它的外球切片，均不
另立箭头。

## 25. 本次文件登记

以下文件均按最终内容哈希登记；任何审计稿只按内容识别，不依赖作者身份：

~~~text
45517546dd1a7c46456e4cd1828d7844d8f5de049e99d352fa0a5d514004c245  N2_EPOCH_P0_RELATIVE_ORDER_CN.md
767aec3b6157c77b24e22a880973de937220cd07ecbacc485d94e1fee41d4cd1  N2_EPOCH_P1_CAUCHY_CN.md
8ced29d9472f0adc51542020de67e4412225dc5fa3cf0979b21c32f1c5c543b2  N2_EPOCH_P2_NODAL_CN.md
0a977eb3886821cd9454d7eadd3d646e746ca78c0875f877371f8e9900ab1d09  N2_EPOCH_C1_OUTER_CN.md
47c81fbc9465163ea4ccfbb6471b803bd46352cb07d54ff5dc390604a9ea2468  N2_EPOCH_C2_FREEBOUNDARY_CN.md
c5f9a301b9e9874459451c6bea62d835f9b39c40266de950e19bd67edacc3e55  N2_EPOCH_C2_ROOT_SOURCE_CORE_CN.md
9920f165db3e904531a214475d3ae062340734b3035e785792b66d54a5bc8823  N2_EPOCH_AUDIT_A_CN.md
c630bd700b9d0e42abadedbe442b51cba28b952e8affc13ef31f5d40392d35e0  N2_EPOCH_AUDIT_B_CN.md
ae8f5e3471cb12cffb45ed4ca26f70ef5d38c574349bde747f4dc95751c1ad7e  N2_EPOCH_AUDIT_C_CN.md
eedc2fd075f88510cf5d0b9570373b8b5b98e621a2f3181f712d6ed4460c79c3  N2_EPOCH_PRIOR_ART_HOSTILE_CN.md
~~~

## 26. N2 续跑后的精确持久状态

~~~text
TARGET_HASH = 71c450f9fe712c4ecd633a195ea12b72371c04de58007988ea0f1da380a5c682

CURRENT_TERMINAL_FORK = N = STRICT_NESTED_MINIMAL_ACTIVE_PRODUCT

CURRENT_LOAD_BEARING_STATEMENT = N2-MINIMAL-ATOM-GATE:
  decide existence/nonexistence of the exact free-boundary PDE system
  in equation (18.2-UNDECIDED)

CERTIFIED_CHECKPOINTS = {
  OMEGA_CONNECTED_UNDER_N2: PROVED,
  REAL_EIGENSPACE: span_R{Re U, Im U},
  COMPLEX_EIGENSPACE: span_C{U, conjugate(U)},
  FIXED_PAIR_BAD_SET: Z = {d},
  DOUBLE_NEUMANN_TRACE_INJECTIVITY: PROVED,
  DISTRIBUTIONAL_COLLISION_KERNEL_UNDER_N2:
    span_C{delta_d, delta_-d + nonzero_smooth_tail},
  PURE_ANTIPODAL_ATOM_UNDER_N2: NOT_A_COLLISION,
  SYMMETRY_PROTECTED_N2: EXCLUDED,
  CONTINUOUS_DATA_SYMMETRY_INHERITANCE: PROVED,
  SINGLE_CENTER_RADIAL_SOURCE_CORE: EXACTLY_EXCLUDED,
  CONFOCAL_COAXIAL_PROLATE_DOUBLE_SHEET: EXACTLY_EXCLUDED,
  OUTER_SPHERE_COMPACT_PARAMETER_ALL_MODE_EVALUATOR: PROVED_ONLY_IN_SCOPE
}

BLOCK_REGISTRY = {
  CONJUGATE_FIELD_AS_PURE_MINUS_D_OUTGOING: FALSE_EQUATION_21_11,
  RELATIVE_RECIPROCITY_AS_CRSTAR_C_EQUALS_R: FALSE_EQUATION_21_4,
  P1_TWO_CYCLE_IMPLIES_N2_EXCLUSION: NON_SEQUITUR_21_10,
  RAMM_LIFTING_ACROSS_OWNERSHIP_REGION: ILLEGAL_UCP,
  SINGLE_OUTGOING_MONOPOLE_CONSTRUCTION: EXACTLY_REFUTED,
  CONFOCAL_PROLATE_CONSTRUCTION: EXACTLY_REFUTED,
  OUTER_SPHERE_FINITE_BOX_TO_GLOBAL_ROOT_OR_NOROOT: BLOCKED,
  FINITE_MULTIPOLE_OR_FINITE_RESIDUAL: NOT_PROMOTED
}

N2_PROOF_STATES = {
  P0_RELATIVE_WARD: ZERO_COLUMN_TO_ZERO_ROW_PROVED,
  P0_ANTIPODAL_UPGRADE: REFUTED_AT_PRODUCT_ORDER,
  P1_CAUCHY_TIME_REVERSAL: CONDITIONAL_TWO_CYCLE_PROVED,
  P1_PURE_MINUS_D: EXCLUDED_CONDITIONALLY_UNDER_N2,
  P1_N2_EXCLUSION: NOT_PROVED,
  P2_NODAL_PHASE: NOT_PROVED__EXACT_TOROIDAL_REALIZABILITY_COUNTERTEST,
  P3_POSITIVE_CROSSING: PROVED_BUT_NONEXCLUDING,
  UNIVERSAL_N2_EXCLUSION: OPEN
}

N2_CONSTRUCTION_STATES = {
  EXACT_TRUE_PLANE_WAVE_PAIR: NONE,
  SINGLE_CENTER_RADIAL_OUTGOING: REFUTED_BEFORE_FIRST_ZERO_SHEET,
  CONFOCAL_PROLATE_DOUBLE_FREE_BOUNDARY: REFUTED_BY_INFINITE_MULTIPLICITY,
  OUTER_SPHERE_ROTATIONAL_INNER_SHEET:
    OPEN_AT_GLOBAL_DEFLATED_NEGATIVE_AXIS_NONVANISHING_OR_ROOT,
  OUTER_SPHERE_EXACT_m2: NOT_REACHED,
  GENERAL_SYMMETRY_NEUTRAL_DOUBLE_FREE_BOUNDARY: OPEN,
  FINITE_NUMERICAL_RESIDUAL: NONE_PROMOTED
}

HOSTILE_AUDIT_STATES = {
  AUDITOR_A: PASS_SCOPED__P1_NONSEQUITUR_IDENTIFIED__RAMM_DOMAIN_REPAIRED,
  AUDITOR_B: PASS_SCOPED__P1_CONDITIONAL_ONLY,
  AUDITOR_C: CONSTRUCTION_CROSS_AUDIT_PASS_SCOPED,
  OBSTACLE_REALIZABILITY_TESTS: APPLIED_TO_EVERY_CONSTRUCTION,
  INFINITE_TAIL_TESTS: PASS_WHERE_CLAIMED__NO_GLOBAL_OUTER_SPHERE_CLAIM,
  TERMINAL_CLAIM: NOT_CERTIFIED
}

FIRST_FALSE_LINE = equation (18.1-FALSE):
  a general complex shell eigenfunction need not be a real linear
  combination of Re U and Im U.

FIRST_UNPROVED_ARROW = equation (18.2-UNDECIDED), and exactly one:
  decide existence/nonexistence of a symmetry-neutral strict nested
  true-plane-wave double nodal sheet with complex shell multiplicity two.

QUANTIFIER_LEDGER = {
  k: FIXED_POSITIVE,
  d: FIXED_DIRECTION,
  incidence: EXACT_COEFFICIENT_ONE_PLANE_WAVE,
  radiation: CLASSICAL_SOMMERFELD_FOR_SCATTERED_PART,
  obstacles: BOUNDED_EMBEDDED_C_INFINITY_OR_ANALYTIC,
  exteriors: CONNECTED_FOR_BOTH,
  nesting: STRICT_POSITIVE_SEPARATION,
  shell: CONNECTED_UNDER_N2,
  multiplicity: COMPLEX_DIMENSION_EXACTLY_TWO,
  generalized_Herglotz: USED_ONLY_FOR_CONDITIONAL_PROOF_AUDIT,
  Herglotz_as_terminal_incidence: FORBIDDEN,
  point_mass: D_PRIME_NOT_L2,
  subfamily_no_go: NOT_GENERALIZED,
  finite_computation: NEVER_PROMOTED_WITHOUT_INFINITE_TAIL,
  arbitrary_finite_m: NOT_REACHED_BECAUSE_N2_OPEN,
  nonnested_fork: NOT_TOUCHED,
  terminal_uniqueness: NOT_PROVED,
  terminal_counterexample: NOT_CONSTRUCTED
}
~~~

本次续跑的允许状态仍且只能是

\[
\boxed{\texttt{CHECKPOINT_NOT_GOAL_COMPLETE}.}
\]
