# ROUND027 — Cross-Wall Poisson、Shell Schur 与系数一原子分离门

TASK = ROUND027_CROSS_WALL_POISSON_SCHUR_AND_COEFFICIENT_ONE_ATOMIC_SEPARATOR_GATE

STATUS = THEORY_CHECKPOINT_NOT_GOAL_COMPLETE

PAIR_REQUIRED = false

## 0. 裁决摘要

本轮没有证明任意光滑声软障碍的一次平面波终端唯一性，也没有构造系数严格为一的终端反例。唯一项目级未证箭头仍为 ROUND013 式 (18.2-UNDECIDED)。

本轮严格证明了四个主结论：

1. 交叉壁 Poisson 下降：
   \[
   V_{+-}=P_{+-}V_{--},\qquad
   \ker V_{--}\subset\ker V_{+-},
   \]
   且在内 Dirichlet 共振时也不需要 \(V_{--}^{-1}\)。
2. 壳层 Schur 算子
   \[
   S_\Omega=V_{++}-P_{+-}V_{-+}
   \]
   是阶 \(-1\)、指标零的椭圆 Fredholm 算子，并有精确同构
   \[
   T_+:E_k(\Omega)\overset{\cong}{\longrightarrow}\ker S_\Omega.
   \]
3. 对外障碍的物理系数一 Neumann 迹 \(q_{+,d}\)，
   \[
   S_\Omega q_{+,d}
   =U_{D_-}|_{\Gamma_+},\qquad
   G_+S_\Omega q_{+,d}=A_--A_+.
   \]
   因而严格嵌套碰撞等价于 \(q_{+,d}\in\ker S_\Omega\)。
4. 在不预设碰撞的 PRE-N2 层，系数一原子 Gramian
   \[
   \delta_{\rm CO1}
   =\operatorname{dist}_{L^2(\Gamma_+)}
      (q_{+,d},\ker S_\Omega)
   \]
   是基无关的，并且其零集恰是系数一碰撞。

题面 M0 的“假设完整 N2 后再用 \(\delta_{\rm CO1}\) 检验碰撞”是循环的：冻结的完整 N2 已经由碰撞编译出
\(E_k(\Omega)=\operatorname{span}_{\mathbb C}\{U,\bar U\}\)，故
\(q_{+,d}=T_+U\) 已在核中。本报告把 Gramian 前移到 PRE-N2：

\[
\mathrm{PRE\!-\!N2}:
\quad D_-\Subset D_+,\qquad
\dim_{\mathbb C}E_k(\Omega)=2,
\]

但不假设碰撞、\(E=\operatorname{span}\{U,\bar U\}\)、\(Z=\{d\}\) 或 feature rank 为一或二。只有通过原子门后，完整 N2 与 rank-one/rank-two 才合法。

本轮还满足非等价门：

- 给出一个显式 \(SO(2)_d\) 系数一 separator；
- 在同心球壳上算出闭式正 margin
  \[
  m_{\rm sph}^2=\frac{48\pi^3}{4\pi^2+1},
  \]
  并推出宽度门之外的 \(C^{2,\alpha}\) 局部无碰撞定理；
- 用精确球壳 multiplier 反驳 Schur 二次型的 universal real sign 与 geometry-uniform coercivity；
- 用精确三维球壳反模型摧毁“任意对角单层解等于物理 Neumann 迹”的错误推理。

~~~mermaid
flowchart TD
    P["Cross-wall Poisson descent"] --> S["Elliptic shell Schur operator"]
    S --> K["Kernel = shell outer Neumann traces"]
    K --> C["Physical CO1 Schur residual"]
    C --> M["PRE-N2 atomic membership"]
    M --> R{"Only after collision: feature rank"}
    R --> R1["rank 1: atomic lower bound open"]
    R --> R2["rank 2: positivity compatible"]
~~~

## 1. 字节、冻结状态与输入作用域

### 1.1 SHA-256

| 输入 | SHA-256 |
|---|---|
| ROUND026_REAL_SINGLE_LAYER_RADIATION_GRAMIAN_MASTER.md | b1726c2a40a9abc99c5a880274c9333ef0cea8df049c81b46b6cb300a4c6aee3 |
| ROUND026_STATE.json | 77bf16135c682674aad779374338bc800f5f3cc184b815a999cffd726bc0ec55 |
| ROUND025_CANONICAL_CROSS_RESIDUE_HERGLOTZ_N2_MASTER.md | b758e0b7cc38da5b65f048f0be3640aa81c1063411356bf69245e9ff48c91776 |
| ROUND013_MINIMAL_MULTIPLICITY_MASTER_CN.md | 17b3c1af34c7241fb18dc9499ef45dd3c4eaa2d8e0c23bf548ced991cb9639a8 |
| ROUND012_ASSIMILATED_TERMINAL_MASTER_CN.md | 00ccbe04d40ca0ce3f772fd4e3f01e5f9cf98b0e3498cbf249f3aff9c52a355a |
| one-plane-wave-half-wavelength-slab(1).pdf | 2a6d63da6f328b68227a3507a2f17cfcaaca5ae090ffd98fbfd7e358295bc7e8 |
| ROUND027 任务附件 | 91f3dc2f4a85076bb6df5d90244f59f7c8eba0f4230e7b07ca20d184c73b200a |

### 1.2 冻结继承

以下不重证且不扩张作用域：

- 唯一项目箭头是 ROUND013 (18.2-UNDECIDED)；
- 完整 collision-N2 中
  \[
  E_{\mathbb C}=\operatorname{span}_{\mathbb C}\{U,\bar U\},\quad
  E_{\mathbb R}=\operatorname{span}_{\mathbb R}\{\Re U,\Im U\},
  \]
  两个障碍法向迹均单射，\(Z=\{d\}\)，复重数恰二；
- 广义碰撞核为
  \[
  \operatorname{span}_{\mathbb C}
  \left\{\delta_d,\,
  \delta_{-d}-\frac{ik}{2\pi}CA\right\},
  \]
  光滑尾不可删除；
- 完整 collision-N2 中 \(\operatorname{rank}J\in\{1,2\}\)，
  rank one 当且仅当 \(CA=e^{i\beta}A\)，rank two 当且仅当
  \[
  \Delta_A=\|A\|^4-|\langle A,CA\rangle|^2>0;
  \]
- ROUND026 的实值域、实 Fredholm 编译器与 radiation Gramian 按原作用域冻结；
- 半波长定理含等号：不同严格嵌套碰撞必满足
  \[
  kW_d(D_+)>\pi.
  \]

## 2. 类型、法向、迹、配对与 Phase 0

### 2.1 空间与块类型

若边界有有限多个分量，所有空间均取 Hilbert 直和。记

\[
X_\pm=H^{-1/2}(\Gamma_\pm;\mathbb C),\qquad
Y_\pm=H^{1/2}(\Gamma_\pm;\mathbb C).
\]

障碍法向 \(\nu_\pm\) 指向各自障碍外域；壳层外法向为

\[
n_\Omega=-\nu_-\quad\text{于 }\Gamma_-,
\qquad
n_\Omega=\nu_+\quad\text{于 }\Gamma_+.
\]

单层跳跃固定为

\[
\partial_{\nu_\beta}^{\rm ext}S_\beta\rho
-\partial_{\nu_\beta}^{\rm int}S_\beta\rho=-\rho.
\tag{2.1}
\]

四个块均有类型

\[
V_{\alpha\beta}:X_\beta\longrightarrow Y_\alpha.
\tag{2.2}
\]

当 \(\alpha\ne\beta\) 时，两壁正距离分离，核光滑，故更强地

\[
V_{\alpha\beta}:H^t(\Gamma_\beta)\to H^s(\Gamma_\alpha)
\quad\forall s,t\in\mathbb R.
\tag{2.3}
\]

复 Sobolev 对偶取第一槽线性：

\[
{}_{H^{-1/2}}\langle h,f\rangle_{H^{1/2}}
=\int_\Gamma h\,\overline f\,dS
\quad\text{对光滑数据}.
\tag{2.4}
\]

必须区分：

- outgoing 块的无共轭双线性转置满足
  \[
  (V_{\alpha\beta}^{+})^\top=V_{\beta\alpha}^{+};
  \]
- 复 Hilbert 伴随满足
  \[
  (V_{\alpha\beta}^{+})^*=V_{\beta\alpha}^{-},
  \]
  右侧使用 incoming 核；
- 实 annihilator 位于对偶空间，不是把实子空间任意当作复 Hilbert 正交补；
- \(\delta_d\in\mathcal D'(\mathbb S^2)\) 是入射分布，不是边界密度。

### 2.2 物理单层恒等式

令

\[
p_d(x)=e^{ikd\cdot x},\qquad
U=p_d+u^s,\qquad
q=\partial_\nu U|_\Gamma.
\]

远场约定为

\[
u^s(x)=\frac{e^{ik|x|}}{|x|}
\left(A(\widehat x)+O(|x|^{-1})\right),
\]

而密度远场算子为

\[
(\mathcal A_\Gamma\rho)(\widehat x)
=\int_\Gamma e^{-ik\widehat x\cdot y}\rho(y)\,dS_y,
\qquad
(S_\Gamma\rho)^\infty=\frac1{4\pi}\mathcal A_\Gamma\rho.
\]

外 Green 表示给 \(u^s=-S_\Gamma q\)，从而

\[
\boxed{\mathcal A_\Gamma q=-4\pi A.}
\tag{2.5}
\]

单层连续性给

\[
\boxed{V_\Gamma q=p_d|_\Gamma.}
\tag{2.6}
\]

由 (2.1)，

\[
\partial_\nu^{\rm int}S_\Gamma q
=-\partial_\nu u^s+q
=\partial_\nu p_d.
\]

所以 \(S_\Gamma q-p_d\) 在每个内部连通分量上具有零 Dirichlet 与零 Neumann 数据。边界 Cauchy 唯一性而不是内部非共振给出

\[
\boxed{
S_\Gamma q=p_d\ \text{于 }D,\qquad
S_\Gamma q=-u^s\ \text{于 }D^e.}
\tag{2.7}
\]

这里延拓的是全空间单层势；没有把 exterior CFIE 的内部值冒充物理 continuation。

## 3. Cross-wall Poisson descent

对 \(f\in Y_-\)，令 \(w_f^-\) 是 \(D_-^e\) 中边值为 \(f\) 的唯一 outgoing 外 Dirichlet 解，并定义

\[
P_{+-}f=\gamma_{\Gamma_+}w_f^-.
\tag{3.1}
\]

### 3.1 精确映射性质

取包围 \(\Gamma_+\) 的 collars
\(\mathcal U_0\Subset\mathcal U_1\Subset D_-^e\)。外问题局部估计和内部椭圆正则性给

\[
\|w_f^-\|_{H^m(\mathcal U_0)}
\le C_m\|w_f^-\|_{H^1(\mathcal U_1)}
\le C_m'\|f\|_{H^{1/2}(\Gamma_-)}.
\]

经迹定理，

\[
\boxed{
P_{+-}:H^{1/2}(\Gamma_-)\longrightarrow H^s(\Gamma_+)
\quad\text{连续，任意有限 }s.}
\tag{3.2}
\]

它不要求 \(k^2\notin\sigma_D(D_-)\)。

### 3.2 第一证明：外唯一性与跳跃

若 \(\rho\in\ker V_{--}\)，则 \(S_-\rho\) 是零 Dirichlet 数据的 outgoing 外解。外 Dirichlet 唯一性给

\[
S_-\rho=0\quad\text{于 }D_-^e,
\]

所以

\[
\boxed{\ker V_{--}\subset\ker V_{+-}.}
\tag{3.3}
\]

因此

\[
\widetilde P_{+-}(V_{--}\rho):=V_{+-}\rho
\tag{3.4}
\]

在 \(\operatorname{Ran}V_{--}\) 上与代表元无关。对
\(f=V_{--}\rho\)，\(S_-\rho\) 与 \(w_f^-\) 具有相同 outgoing、方程和边值，故

\[
\boxed{P_{+-}V_{--}=V_{+-}.}
\tag{3.5}
\]

这同时证明 P1–P5。共振时 (3.4) 只是
\(\operatorname{Ran}V_{--}\) 上的商公式；PDE 定义 (3.1) 仍在整个 \(Y_-\) 上定义。禁止写
\(P_{+-}=V_{+-}V_{--}^{-1}\)，除非另有内非共振。

跳跃还给出精确核刻画

\[
\ker V_{--}
=\bigoplus_\ell
\left\{
\partial_{\nu_{-,\ell}}\phi_\ell:
\phi_\ell\in E_k(D_{-,\ell})
\right\}.
\tag{3.6}
\]

所以共振核的每个势在共同外域恒零，不能调节任何外墙残差。

对物理内障碍，

\[
\boxed{P_{+-}p_-=-u_-^s|_{\Gamma_+}.}
\tag{3.7}
\]

若实密度 \(a_\beta\) 满足

\[
V_{--}a_\beta=e^{i\beta/2}p_-,
\]

则

\[
\boxed{
V_{+-}a_\beta-e^{i\beta/2}p_+
=e^{i\beta/2}(P_{+-}p_--p_+)
=-e^{i\beta/2}U_{D_-}|_{\Gamma_+}.}
\tag{3.8}
\]

因此代表元核修正和相位 \(\beta\) 都不能改变 residual 是否为零。

### 3.3 第二证明：Calderón–Poisson 分解

令 \(\mathcal E_-^+\) 为 outgoing 外 Dirichlet 解算子。外 Calderón projector 的值域是 outgoing Cauchy data 的图

\[
\{(f,\Lambda_-^+f):f\in Y_-\}.
\]

单层势的外 Cauchy 数据属于该图，Calderón reproducing property 给

\[
S_-\rho|_{D_-^e}=\mathcal E_-^+(V_{--}\rho).
\]

取 \(\Gamma_+\) 迹：

\[
\boxed{
V_{+-}
=\gamma_+\mathcal E_-^+V_{--}
=P_{+-}V_{--}.}
\tag{3.9}
\]

也可用全频率 combined field

\[
\mathcal C_\eta=D_--i\eta S_-,
\qquad
B_\eta=\gamma_-^{\rm ext}\mathcal C_\eta
\]

的同构性写成

\[
P_{+-}=\gamma_+\mathcal C_\eta B_\eta^{-1}.
\]

这条实现从未求逆 \(V_{--}\)，并由分离壁的光滑核再次给出 (3.2)。

## 4. Shell Schur：符号、Fredholm 与微扰

定义

\[
\boxed{S_\Omega=V_{++}-P_{+-}V_{-+}:X_+\to Y_+.}
\tag{4.1}
\]

由 (2.3) 与 (3.2)，

\[
P_{+-}V_{-+}\in\Psi^{-\infty}(\Gamma_+).
\tag{4.2}
\]

三维 Helmholtz 单层在每个对角边界分量上属于
\(\Psi^{-1}\)，其主符号为

\[
\sigma_{-1}(V_{++})(x,\xi)
=\frac1{2|\xi|_{g_+(x)}}.
\tag{4.3}
\]

同一壁不同分量间的块也是 smoothing，故

\[
\boxed{
\sigma_{-1}(S_\Omega)(x,\xi)
=\frac1{2|\xi|_{g_+(x)}}.}
\tag{4.4}
\]

所以对任意 \(s\in\mathbb R\)，

\[
S_\Omega:H^s(\Gamma_+)\to H^{s+1}(\Gamma_+)
\]

为椭圆 Fredholm。沿 \(k\mapsto tk\) 的同主符号椭圆同伦把其指标连到三维 Laplace 单层；后者在闭光滑曲面直和上指标零。因此

\[
\boxed{\operatorname{ind}S_\Omega=0.}
\tag{4.5}
\]

这证明 SCHUR-FREDHOLM-027。

在保持严格嵌套、正壁距、边界分量拓扑和连通外域的 \(C^\infty\) 小形变下，拉回固定边界后的算子在 \(\Psi^{-1}\) 拓扑连续；椭圆性与指标零稳定。

必须撤销更强说法“固定 \(k\) 的核维数稳定”。例如

\[
\Omega=B_b\setminus\overline{B_a},\qquad k(b-a)=\pi
\]

有径向本征函数 \(\sin(k(r-a))/r\)；微扰 \(b\) 后固定 \(k\) 的该本征值一般立即离开。稳定的是 Fredholm 结构与逐几何核同构，不是固定频率重数。

## 5. 精确 Schur kernel theorem

令

\[
E_k(\Omega)=\ker(-\Delta_\Omega^D-k^2),\qquad
T_+\phi=\partial_{\nu_+}\phi|_{\Gamma_+}
\]

其中导数取壳层一侧。光滑正则性给
\(E_k(\Omega)\subset C^\infty(\overline\Omega)\) 及
\(T_+\phi\in C^\infty(\Gamma_+)\)。

### 5.1 正向

对 \(\phi\in E_k(\Omega)\)，置

\[
q_+=\partial_{\nu_+}\phi,\qquad
q_-=\partial_{\nu_-}\phi.
\]

注意内墙的壳层法向是 \(-\nu_-\)，故 Green 表示为

\[
\phi=S_+q_+-S_-q_-\quad\text{于 }\Omega.
\tag{5.1}
\]

两墙 Dirichlet 迹给

\[
V_{-+}q_+=V_{--}q_-,
\qquad
V_{++}q_+=V_{+-}q_-.
\]

用 (3.5)：

\[
S_\Omega q_+
=V_{++}q_+-P_{+-}V_{-+}q_+
=V_{+-}q_--P_{+-}V_{--}q_-=0.
\]

所以 \(T_+E_k(\Omega)\subset\ker S_\Omega\)。

### 5.2 反向

对 \(\eta\in\ker S_\Omega\)，令

\[
f=V_{-+}\eta,\qquad
\phi=S_+\eta-w_f^-\quad\text{于 }\Omega.
\tag{5.2}
\]

在 \(\Gamma_-\) 上两项迹均为 \(f\)；在 \(\Gamma_+\) 上

\[
\gamma_+\phi
=V_{++}\eta-P_{+-}f
=S_\Omega\eta=0.
\]

故 \(\phi\in E_k(\Omega)\)。在 \(D_+^e\) 中，
\(S_+\eta\) 与 \(w_f^-\) 是具有相同 \(\Gamma_+\) 迹的 outgoing 解，外唯一性给二者相等。由 (2.1)，

\[
T_+\phi
=\partial_{\nu_+}^{\rm int}S_+\eta
-\partial_{\nu_+}^{\rm ext}S_+\eta
=\eta.
\tag{5.3}
\]

故 \(T_+\) 满射。

每个壳层连通分量在冻结的连通外域假设下都接触外墙。若
\(T_+\phi=0\)，则每个分量在外墙开片上同时有零 Dirichlet 和零 Neumann 数据，边界 Cauchy 唯一性逐分量给 \(\phi=0\)。因此

\[
\boxed{
T_+:E_k(\Omega)\overset{\cong}{\longrightarrow}\ker S_\Omega.}
\tag{5.4}
\]

逆映射由 (5.2) 显式给出。这里不需要 \(D_-\) 或 \(D_+\) 内部非共振；壳层 Dirichlet 共振恰好就是 Schur kernel。

在 PRE-N2 中，(5.4) 给

\[
\dim_{\mathbb C}\ker S_\Omega=2.
\tag{5.5}
\]

它本身不解决 (18.2)。

## 6. 物理系数一 residual 与 far-field defect

令

\[
q_{+,d}
=\partial_{\nu_+}U_{D_+}(\cdot,d;k)|_{\Gamma_+}.
\]

由 (2.7)，\(S_+q_{+,d}=p_d\) 于整个 \(D_+\)，故

\[
\boxed{
V_{++}q_{+,d}=p_+,\qquad
V_{-+}q_{+,d}=p_-.}
\tag{6.1}
\]

第二条依赖 \(q_{+,d}\) 是物理 Neumann 迹，不能从第一条对任意密度推出。

结合 (3.7)：

\[
\boxed{
S_\Omega q_{+,d}
=p_+-P_{+-}p_-
=p_++u_-^s|_{\Gamma_+}
=U_{D_-}|_{\Gamma_+}.}
\tag{6.2}
\]

若 \(A_-=A_+\)，Rellich 只在共同外域给
\(u_-^s=u_+^s\)，从而 (6.2) 为零。反之，若 (6.2) 为零，则
\(u_-^s\) 在 \(\Gamma_+\) 上具有外障碍问题的边值 \(-p_+\)；外 Dirichlet 唯一性给
\(u_-^s=u_+^s\) 于 \(D_+^e\)。所以

\[
\boxed{
A_-=A_+
\iff S_\Omega q_{+,d}=0
\iff q_{+,d}\in\ker S_\Omega
\iff q_{+,d}\in T_+E_k(\Omega).}
\tag{6.3}
\]

两向都没有穿越任何障碍作非法唯一延拓。

### 6.1 远场分解

定义

\[
G_+:Y_+\to L^2(\mathbb S^2)
\]

为“边值 \(+f\)”的 outgoing 外 Dirichlet 解的远场。令
\(\mathcal G_-\) 是内障碍的同号边值到远场映射。则

\[
G_+P_{+-}=\mathcal G_-,
\qquad
G_+V_{++}=\frac1{4\pi}\mathcal A_{\Gamma_+}.
\]

因此完整算子分解为

\[
\boxed{
G_+S_\Omega
=\frac1{4\pi}\mathcal A_{\Gamma_+}
-\mathcal G_-V_{-+}.}
\tag{6.4}
\]

代入物理迹：

\[
\boxed{G_+S_\Omega q_{+,d}=A_--A_+.}
\tag{6.5}
\]

### 6.2 光学二次恒等式与题面第一处字面缺陷

定义障碍法向版本外 DtN

\[
\Lambda_+^+f
=\partial_{\nu_+}^{\rm ext}w_f.
\]

在截断外域上作 Green 恒等式；截断域在内边界的外法向是
\(-\nu_+\)。在 (2.4) 的第一槽线性约定下，

\[
\boxed{
{}_{H^{-1/2}}\langle
(\operatorname{Im}_{\!H}\Lambda_+^+)f,f
\rangle_{H^{1/2}}
=k\|G_+f\|_{L^2(\mathbb S^2)}^2,}
\tag{6.6}
\]

其中
\(\operatorname{Im}_{\!H}\Lambda=(\Lambda-\Lambda^*)/(2i)\)
使用复 Hilbert 伴随。若 DtN 改用外域自身法向 \(-\nu_+\)，右侧为 \(-k\)。

取 \(f=S_\Omega q_{+,d}\)：

\[
\boxed{
{}_{H^{-1/2}}\left\langle
(\operatorname{Im}_{\!H}\Lambda_+^+)
S_\Omega q_{+,d},
S_\Omega q_{+,d}
\right\rangle_{H^{1/2}}
=k\|A_--A_+\|_2^2.}
\tag{6.7}
\]

题面原式把 \(H^{1/2}\) 元放在冻结对偶的第一槽、把
\(H^{-1/2}\) 元放在第二槽，字面未定型。第一处 literal defect 是

\[
\langle S_\Omega q,\,
\operatorname{Im}\Lambda_+^+S_\Omega q\rangle;
\]

正确 typed 版本是 (6.7)。这是配对类型修复，不是物理常数反例。

## 7. PRE-N2 系数一原子迹 Gramian

### 7.1 量词修复

若直接采用冻结的完整 collision-N2，则

\[
E_k(\Omega)=\operatorname{span}_{\mathbb C}\{U,\bar U\},
\qquad q_{+,d}=T_+U,
\]

故 \(\delta_{\rm CO1}=0\) 已是前提的推论。它不能再作为碰撞 separator。合法顺序是：

\[
\text{PRE-N2 spectral slice}
\longrightarrow \delta_{\rm CO1}\text{ membership}
\longrightarrow \text{collision}
\longrightarrow \text{full N2}
\longrightarrow \operatorname{rank}J.
\tag{7.1}
\]

在 PRE-N2 中令

\[
K=\ker S_\Omega=T_+E_k(\Omega),\qquad \dim_{\mathbb C}K=2.
\]

由于边界光滑，\(K\) 与 \(q_{+,d}\) 都包含于
\(C^\infty(\Gamma_+)\)，所以使用 \(L^2\)-Gram–Schmidt 合法。取任意
\(L^2\)-正交归一基 \(q_1,q_2\)。

### 7.2 正交基与基不变性

定义

\[
\boxed{
\delta_{\rm CO1}^2
=\|q_{+,d}\|_2^2
-|\langle q_{+,d},q_1\rangle|^2
-|\langle q_{+,d},q_2\rangle|^2.}
\tag{7.2}
\]

因

\[
\Pi_Kq=\sum_{j=1}^2\langle q,q_j\rangle q_j,
\]

有

\[
\boxed{
\delta_{\rm CO1}
=\|(I-\Pi_K)q_{+,d}\|_2
=\operatorname{dist}_{L^2}(q_{+,d},K).}
\tag{7.3}
\]

故它只依赖子空间 \(K\)，与正交归一基无关。

### 7.3 非正交 Gram 行列式

对任意基 \(e_1,e_2\)，令

\[
G=(\langle e_i,e_j\rangle)_{i,j=1}^2,\qquad
b=(\langle q_{+,d},e_1\rangle,\langle q_{+,d},e_2\rangle).
\]

则

\[
\boxed{
\delta_{\rm CO1}^2
=\|q_{+,d}\|^2-bG^{-1}b^*
=\frac{
\det\operatorname{Gram}(q_{+,d},e_1,e_2)}
{\det\operatorname{Gram}(e_1,e_2)}.}
\tag{7.4}
\]

换基时分子、分母同乘 \(|\det M|^2\)。对非正交基使用裸和
\(\|q\|^2-\sum|\langle q,e_j\rangle|^2\) 必须撤销。

### 7.4 零点、closed range 与 Sobolev realization

\(K\) 有限维，故在 \(L^2\) 中闭。由 (6.3)，

\[
\boxed{
\delta_{\rm CO1}=0
\iff q_{+,d}\in K
\iff S_\Omega q_{+,d}=0
\iff\text{严格嵌套系数一碰撞}.}
\tag{7.5}
\]

该零点等价不使用 \(\operatorname{Ran}S_\Omega\) 闭。Closed range 只在定量估计

\[
\operatorname{dist}_{H^{-1/2}}(q,K)
\le C\|S_\Omega q\|_{H^{1/2}}
\tag{7.6}
\]

中出现。

对任意有限 Sobolev 指数 \(s\)，定义

\[
\delta_s(q,K)=\inf_{\kappa\in K}\|q-\kappa\|_{H^s}.
\]

椭圆正则性使各 realization 的算子核都是同一个光滑有限维空间 \(K\)，所以

\[
\delta_s(q,K)=0\iff q\in K
\]

与 realization 无关；正的数值依赖范数。

这证明经量词修复后的 N2_ATOMIC_TRACE_GRAMIAN_PROVED，但没有给一般
\(\delta_{\rm CO1}>0\) 或 \(=0\)。

## 8. Feature rank 的正确输运与两分支重编译

令 \(\mathcal A_+\) 表示外墙密度到单层远场的算子，并令冻结的 feature map 为

\[
J:E_k(\Omega)\to L^2(\mathbb S^2),
\qquad J\phi=\mathcal A_+T_+\phi.
\]

字面复合 \(J\circ T_+\) 不可定义。正确的输运算子是

\[
\boxed{
\widehat J
:=J\circ(T_+|_E)^{-1}
=\mathcal A_+|_K:
K\to L^2(\mathbb S^2).}
\tag{8.1}
\]

对任意 \(\eta\in X_+\)，Rellich 与外 Dirichlet 唯一性分别给

\[
\mathcal A_+\eta=0\iff V_{++}\eta=0.
\tag{8.2}
\]

因此

\[
\boxed{
\ker\widehat J=\ker(V_{++}|_K),\qquad
T_+(\ker J)=K\cap\ker V_{++},}
\tag{8.3}
\]

以及

\[
\boxed{\operatorname{rank}J
=\operatorname{rank}(V_{++}|_K).}
\tag{8.4}
\]

PRE-N2 单凭 \(\dim K=2\) 时，rank 可以为 \(0,1,2\)。只有在
\(\delta_{\rm CO1}=0\) 后，物理 \(q_{+,d}\in K\) 且

\[
\mathcal A_+q_{+,d}=-4\pi A_+\ne0
\]

才排除 rank zero，恢复完整 N2 的 rank-one/rank-two fork。

### 8.1 对角 range 的 coset 防火墙

由 \(V_{++}q_{+,d}=p_+\)，

\[
\boxed{
p_+\in V_{++}K
\iff q_{+,d}\in K+\ker V_{++}.}
\tag{8.5}
\]

这一般弱于 \(q_{+,d}\in K\)。若
\(k^2\notin\sigma_D(D_+)\)，则 \(\ker V_{++}=0\)，此时才有

\[
p_+\in V_{++}K
\iff q_{+,d}\in K
\iff\text{碰撞}.
\tag{8.6}
\]

在外障碍共振时，仅知道 \(K\cap\ker V_{++}\) 或 feature rank 不足以消除完整 coset 歧义。

### 8.2 Rank one

在原子门之后假设完整碰撞且
\(CA=e^{i\beta}A\)。内墙实值域方程的任意两个解之差属于
\(\ker V_{--}\)，由 (3.3) 它们具有相同 cross trace。并且

\[
\begin{aligned}
r_\beta
&:=V_{+-}a_\beta-e^{i\beta/2}p_+\\
&=e^{i\beta/2}(P_{+-}p_--p_+)\\
&=-e^{i\beta/2}S_\Omega q_{+,d}.
\end{aligned}
\tag{8.7}
\]

所以

\[
r_\beta=0\iff\delta_{\rm CO1}=0.
\]

\(\beta\) 只乘非零常相位；这不是一实参数求根问题。固定相位实本征函数

\[
\Phi_R
=ie^{-i\beta/2}(\bar U-e^{i\beta}U)
\]

只描述 \(K\cap\ker V_{++}\) 的核方向，严格位于原子碰撞门下游。裁决：

\[
\boxed{\text{N2\_RANK\_ONE\_OPEN\_AT\_ATOMIC\_TRACE\_GRAM\_LOWER\_BOUND}.}
\tag{8.8}
\]

### 8.3 Rank two

在完整碰撞的 rank-two 分支，
\(\mathcal A_+|_K\) 单射。对实迹空间
\(K_{\mathbb R}=T_+E_{k,\mathbb R}(\Omega)\)，ROUND026 恒等式给

\[
\langle\rho,\operatorname{Im}V_{++}\rho\rangle
=\frac{k}{16\pi^2}\|\mathcal A_+\rho\|_2^2.
\tag{8.9}
\]

有限维单射性只推出某个依赖几何的 \(c_K>0\)：

\[
\langle\rho,\operatorname{Im}V_{++}\rho\rangle
\ge c_K\|\rho\|_2^2,\qquad \rho\in K_{\mathbb R}.
\tag{8.10}
\]

但

\[
\delta_{\rm CO1}
=\|(I-\Pi_K)q_{+,d}\|_2
\]

测量的是 \(K^\perp\) 分量；(8.10) 只控制 \(K\) 内向量。正 feature/radiation Gramian 与假想的
\(\delta_{\rm CO1}=0\) 完全相容。精确薄环面 N2 在外障碍非共振参数下给
\(\operatorname{Im}V|_{K_{\mathbb R}}>0\)，而任意
\(\rho\in K_{\mathbb R}\) 仍有 \(\operatorname{dist}(\rho,K)=0\)，精确反驳“正性本身产生 atomic margin”。

裁决：

\[
\boxed{\text{N2\_RANK\_TWO\_PDE\_COMPATIBLE\_AT\_ATOMIC\_TRACE\_GRAM\_GATE}.}
\tag{8.11}
\]

## 9. 系数一 separator 与精确 no-go models

### 9.1 显式 \(SO(2)_d\) separator

令 \(G=SO(2)_d\)，并假设嵌套 pair 关于入射轴 \(d\) 旋转不变，且

\[
E_k(\Omega)^G=\{0\}.
\tag{9.1}
\]

定义显式有界泛函

\[
\boxed{
\Lambda_d(\rho)
=\int_{\Gamma_+}e^{-ikd\cdot y}\rho(y)\,dS_y.}
\tag{9.2}
\]

\(T_+\) 等变，故
\(K=T_+E_k(\Omega)\) 只含非平凡角 Fourier 扇区；而
\(e^{-ikd\cdot y}\) 是平凡扇区。因此

\[
\Lambda_d(K)=0.
\tag{9.3}
\]

物理迹满足

\[
\Lambda_d(q_{+,d})
=(\mathcal A_{\Gamma_+}q_{+,d})(d)
=-4\pi A_+(d).
\tag{9.4}
\]

在当前远场归一化下光学定理为

\[
\operatorname{Im}A_+(d)
=\frac{k}{4\pi}\|A_+\|_2^2.
\tag{9.5}
\]

非空声软障碍不可能 \(A_+=0\)：否则 Rellich 给散射场零，处处非零的平面波却须在边界为零。因此

\[
\boxed{
\delta_{\rm CO1}
\ge\frac{4\pi|A_+(d)|}{|\Gamma_+|^{1/2}}
\ge\frac{k\|A_+\|_2^2}{|\Gamma_+|^{1/2}}>0.}
\tag{9.6}
\]

事实上物理 \(q_{+,d}\) 属 \(m=0\)，而 \(K\) 只含 \(m\ne0\)，故
\(\delta_{\rm CO1}=\|q_{+,d}\|_2\)。

这直接适用于冻结薄环面

\[
E_k(\Omega)
=\operatorname{span}_{\mathbb C}
\{F_n(r,z)e^{in\theta},F_n(r,z)e^{-in\theta}\},
\qquad n\ge1,
\]

给出一个真正的 coefficient-one separator。它是显式群表示分离，不是 Hahn–Banach；它不触及 symmetry-neutral accidental doublet。

### 9.2 同心球壳的闭式 atomic margin

取

\[
D_-^0=B_{\pi/k},\qquad
D_+^0=B_{2\pi/k},\qquad
\Omega_0=D_+^0\setminus\overline{D_-^0},
\qquad R=\frac{2\pi}{k},\ x=kR=2\pi.
\tag{9.7}
\]

径向本征函数 \(j_0(kr)\) 在壳层内一号定号，故 \(k^2=\lambda_1(\Omega_0)\) 且简单。更定量地，令 \(v=ru\)。对 \(\ell=0\)，第二径向本征值为 \(4k^2\)；对
\(\ell\ge1\)，

\[
\lambda_{\ell,1}
\ge k^2+\frac{\ell(\ell+1)}{R^2}
\ge k^2+\frac{k^2}{2\pi^2}.
\tag{9.8}
\]

所以

\[
K_0=T_+E_k(\Omega_0)
=\{\Gamma_+\text{ 上的常数}\}.
\tag{9.9}
\]

令 \(\mu=d\cdot y/R\)，并定义

\[
\Lambda_{\rm sph}(\rho)
=\int_{\Gamma_+}\rho(y)\mu(y)\,dS_y.
\tag{9.10}
\]

它消灭常数。外球物理迹的 Legendre 展开为

\[
q_{+,d}(\mu)=\sum_{\ell\ge0}c_\ell P_\ell(\mu),\qquad
c_\ell
=-\frac{ik(2\ell+1)i^\ell}
{x^2h_\ell^{(1)}(x)}.
\tag{9.11}
\]

由

\[
h_1^{(1)}(2\pi)
=-\frac{2\pi+i}{(2\pi)^2}
\]

得

\[
c_1=-\frac{3k}{x+i},\qquad
\Lambda_{\rm sph}(q_{+,d})
=-\frac{4\pi x^2}{k(x+i)}.
\tag{9.12}
\]

又

\[
\|\mu\|_{L^2(\Gamma_+)}^2
=\frac{4\pi R^2}{3}.
\]

Cauchy–Schwarz 给出闭式下界

\[
\boxed{
\delta_0^2
=\operatorname{dist}_{L^2}(q_{+,d},K_0)^2
\ge m_{\rm sph}^2
:=\frac{48\pi^3}{4\pi^2+1}>0.}
\tag{9.13}
\]

### 9.3 宽度门之外的局部无碰撞定理

考虑充分小的 \(C^{2,\alpha}\) 严格嵌套形变，并用含 Jacobian 的 unitary 把
\(L^2(\Gamma_{+,\varepsilon})\) 拉回参考边界。记拉回物理迹为
\(q_\varepsilon^\sharp\)。

由 (9.8) 取只包围参考简单本征值 \(k^2\) 的固定谱窗。令
\(L_\varepsilon\) 是该 Riesz 谱簇的外 Neumann 迹空间，
\(\widehat\Pi_\varepsilon\) 是其 \(L^2\)-正交投影。固定频率的实际 Schur kernel
\(K_\varepsilon\) 满足

\[
K_\varepsilon\subseteq L_\varepsilon:
\]

若谱簇本征值不等于 \(k^2\)，左侧为零；若相等，两者一致。故

\[
\begin{aligned}
\operatorname{dist}(q_\varepsilon^\sharp,K_\varepsilon)
&\ge
\|(I-\widehat\Pi_\varepsilon)q_\varepsilon^\sharp\|\\
&\ge m_{\rm sph}
-\|q_\varepsilon^\sharp-q_0\|
-\|\widehat\Pi_\varepsilon-\Pi_0\|\,\|q_0\|.
\end{aligned}
\tag{9.14}
\]

拉回 Dirichlet forms 的 norm-resolvent 连续性、孤立谱簇的有限维椭圆正则性、Neumann 迹连续性以及外 Dirichlet 解算子的 shape continuity 使右侧两个误差趋零。因此存在一个 \(C^{2,\alpha}\) 邻域，使

\[
\boxed{
\operatorname{dist}(q_\varepsilon^\sharp,K_\varepsilon)
\ge\frac12m_{\rm sph}>0.}
\tag{9.15}
\]

该邻域中无严格嵌套系数一碰撞。参考外球满足

\[
kW_d(D_+^0)=4\pi>\pi,
\]

小邻域仍严格大于 \(\pi\)，所以 (9.15) 不被既有半波长定理覆盖。参考壳层重数为一；这是新的局部障碍子类排除，不是一般 N2 排除。

### 9.4 Schur quadratic form 的精确反模型

取

\[
D_+=B_{2\pi/k},\qquad D_-=B_{t/k}.
\]

在常数球谐上，用
\(h_0^{(1)}(z)=-ie^{iz}/z\) 直接得到

\[
\boxed{
S_\Omega1=s_0(t)1,\qquad
s_0(t)
=-\frac{\sin t\cos t}{k}
+i\frac{\sin^2t}{k}.}
\tag{9.16}
\]

在 \(t=\pi\) 时常数模属于 kernel。对 \(t\ne\pi\) 且充分接近
\(\pi\)，参考简单谱隙保证 \(\ker S_\Omega=\{0\}\)。按第一槽线性约定，

\[
Q_t=\langle S_\Omega1,1\rangle=s_0(t)\|1\|^2.
\]

\(\Re Q_t\) 在 \(t=\pi\) 两侧变号，而
\(\Im Q_t>0\) 却趋于零。因此：

- \(\Re S_\Omega\) 在 kernel complement 上没有 universal strict sign；
- \(\Im S_\Omega\) 没有 geometry-uniform coercive margin；
- 这不否定固定几何、带几何常数的 Fredholm/Gårding 估计。

这是精确 PDE no-go model，不是数值种子。

### 9.5 任意密度与 physical trace 的精确防火墙

第一条普适假式是

\[
\boxed{\ker V_{++}\subseteq K=\ker S_\Omega.}
\tag{9.17}
\]

令仍有 \(x=2\pi\)，并取 \(t_*\in(\pi/2,\pi)\) 为

\[
F(t_*):=(t_*-x)\cos t_*-(1+xt_*)\sin t_*=0
\tag{9.18}
\]

的根；根存在因为 \(F(\pi/2)<0<F(\pi)\)。对
\(a=t_*/k\)，球壳有 \(\ell=1\) 本征函数

\[
\phi(r,\omega)
=\big[j_1(kr)y_1(x)-y_1(kr)j_1(x)\big]Y_{10}(\omega).
\]

令 \(\eta=T_+\phi\in K\)。因 \(j_1(2\pi)\ne0\)，
\(V_{++}\eta\ne0\)。另一方面，外球的 \(\ell=0\) 内本征函数
\(j_0(kr)Y_{00}\) 给非零

\[
\zeta\in\ker V_{++}.
\]

由于 \(x-t_*\in(\pi,3\pi/2)\) 不是 \(\pi\) 的整数倍，该壳层无
\(\ell=0\) 的 \(k^2\)-本征模，故 \(\zeta\notin K\)。置

\[
f=V_{++}\eta,\qquad q=\eta+\zeta,
\]

则

\[
\boxed{
f\in V_{++}K,\qquad
V_{++}q=f,\qquad
q\notin K.}
\tag{9.19}
\]

这精确反驳“对角 range membership 能辨认任意 density”的 universal compiler。

重要作用域：这里 \(f\propto Y_{10}\ne p_d|_{\Gamma_+}\)。所以 (9.19) 不是 coefficient-one 散射反例，也没有反驳带额外物理结构的专门命题。对物理 \(p_+\)，合法结论只有 coset 公式 (8.5)；在共振时若要推出碰撞，仍需另证该特定 coset rigidity。

### 9.6 SEP-B–F 裁决

| 路线 | 裁决 |
|---|---|
| SEP-A | 显式 \(SO(2)_d\) coefficient-one separator 已证。 |
| SEP-B | 方向、频率导数产生额外 incident columns；它们可由 direct PDE 推导但不是测量数据。有限 jets 不推出完整 boundary membership。 |
| SEP-C | universal real sign 与 geometry-uniform coercivity 被 (9.16) 精确反驳。 |
| SEP-D | 球壳闭式 margin 与局部定理 (9.15) 位于宽度门之外；未得一般 nodal separator。 |
| SEP-E | \(\operatorname{Im}V|_K\) 与 radiation Gramian 只测 \(K\) 内 feature，不控制原子 \(K^\perp\) 分量。 |
| SEP-F | 未构造 symmetry-neutral、exact coefficient-one N2 collision；Herglotz、multipole、有限残差和数值根均未冒充终端构造。 |

## 10. 十项 hostile countertests

| 编号 | 模型 | 裁决 | 作用域防火墙 |
|---:|---|---|---|
| 1 | 径向 Herglotz 双零壳 | \(j_0(kr)\) 在 \(B_{2\pi/k}\setminus\overline{B_{\pi/k}}\) 给 \(\rho\in K\cap\ker V_{++}\)，验证 Schur kernel 与 feature-kernel 等式。 | 入射是均匀 Herglotz/广义入射，不是单个系数一平面波；不挑战 (9.6)。 |
| 2 | 精确薄环面 N2 | \(K=m=\pm n\)，而轴向系数一物理迹为 \(m=0\)；(9.2) 显式排除碰撞。外非共振参数还验证 rank-two 正性与零 membership distance 对一般 \(K\)-向量可并存。 | 这是 symmetry-protected 子类，不关闭 symmetry-neutral accidental doublet。 |
| 3 | rank-one 外可延拓壳本征函数 | \(T_+\phi\in K\cap\ker V_{++}\)，精确验证 (8.3)。 | 它可能含平凡表示，故不满足 (9.1)；核方向本身不推出物理 \(q_{+,d}\in K\)。 |
| 4 | \(k^2\in\sigma_D(D_+)\) | \(\ker V_{++}\ne0\)；物理迹加任意外内本征 Neumann 数据仍解同一对角方程。 | 必须使用 (8.5) 的 coset，而不能把任意密度认作物理迹。 |
| 5 | \(k^2\notin\sigma_D(D_+)\) | \(\ker V_{++}=0\)，故 \(p_+\in V_{++}K\iff q_{+,d}\in K\)；在 PRE-N2 中此时 feature rank 为二。 | 仍需决定该有限维 membership；非共振或正性不自动排除碰撞。 |
| 6 | ROUND025 symmetric-unitary rank-two 模型 | 验证 \(\Delta_A>0\)、unitarity、reciprocity 与正谱流可以同时成立。 | 它没有 Euclidean boundary operators，不能计算 \(\delta_{\rm CO1}\)，只反驳纯代数 rank-collapse 推理。 |
| 7 | 半波长等号 | 冻结定理排除 \(kW_d(D_+)\le\pi\) 的不同碰撞，等号保留。球壳局部定理的参考值为 \(4\pi\)。 | (9.15) 位于既有宽度门之外，不重复该定理。 |
| 8 | 多边界分量 | 所有 Sobolev 空间取直和；同壁异分量与交叉壁块 smoothing；每个壳层分量接触外墙，(5.4) 逐分量成立。 | 不假设内外壁分量一一对应；只保留连通外域和严格嵌套。 |
| 9 | \(0\ne\rho\in\ker V_{--}\) | 取 \(D_-=B_{\pi/k}\) 与 \(\rho=\partial_\nu j_0(kr)|_{\Gamma_-}\)，则 \(V_{--}\rho=V_{+-}\rho=0\)。 | 非零共振 representative 确实存在，但完全不能调节 cross residual。 |
| 10 | “\(p_+\in V_{++}K\Rightarrow\) physical collision” | 精确合法式是 (8.5)。模型 (9.19) 证明一般 boundary datum 下 range membership 不能辨认 density。 | 因 (9.19) 的 \(f\ne p_d\)，不得宣称它是 coefficient-one 反例；specialized \(p_d\) 推论在共振下仍需额外 coset rigidity。 |

十项均通过后，仍没有终端提升。

## 11. 冻结首报后的七轮 synthesis / hostile repair

以下循环发生在 POISSON、SCHUR、SEPARATOR、N2 四份隔离首报冻结之后。循环编号只是审计索引，不是正确性证据。

### Cycle 1 — Poisson quotient 与内共振

- Synthesis：候选式为 \(P_{+-}(V_{--}\rho)=V_{+-}\rho\)。
- Hostile attack：在 \(k^2\in\sigma_D(D_-)\) 时 \(V_{--}^{-1}\) 不存在，且 representative 不唯一。
- Repair：把商公式的定义域严格限制为 \(\operatorname{Ran}V_{--}\)，把 PDE Poisson 算子保留在全部 \(Y_-\)；用外唯一性和 Calderón 分解各证明一次。
- Countermodel：\(B_{\pi/k}\) 的非零径向核密度。
- Registry：提升 CROSS_WALL_POISSON_DESCENT_PROVED；撤销任何无条件 \(V_{+-}V_{--}^{-1}\) 写法。

### Cycle 2 — Schur 符号、核与几何微扰

- Synthesis：\(P_{+-}V_{-+}\) smoothing，主符号来自 \(V_{++}\)。
- Hostile attack：多分量是否破坏指标或 \(T_+\) 单射；形变后 kernel dimension 是否保持二。
- Repair：直和主符号逐分量证明，逐壳层分量用 Cauchy data 单射；只晋升 Fredholm/index 与逐几何 trace isomorphism。
- Countermodel：球壳外半径微扰使固定 \(k\) 的径向 kernel 消失。
- Registry：提升 SHELL_SCHUR_TRACE_ISOMORPHISM_PROVED；撤销 fixed-\(k\) kernel-dimension stability。

### Cycle 3 — 物理 residual、远场号与 DtN 配对

- Synthesis：得到 \(G_+S_\Omega q=A_--A_+\)。
- Hostile attack：\(G_+\) 的边值号、外域法向、Sobolev 对偶槽位都可能整体改号或未定型。
- Repair：冻结 \(G_+f\) 为边值 \(+f\) 的远场，冻结障碍法向 \(\nu_+\)，把 quadratic form 改写为 (6.7)。
- Countermodel/check：用截断外域 Green flux 独立得到常数 \(k\)；若换外域自身法向则明确为 \(-k\)。
- Registry：提升 COEFFICIENT_ONE_SCHUR_RESIDUAL_IDENTITY_PROVED；登记 F0 原配对为第一 literal defect。

### Cycle 4 — Atomic Gramian 的循环量词

- Synthesis：题面尝试在 N2 中定义二维 kernel distance。
- Hostile attack：冻结的完整 N2 已经包含 collision，故 \(\delta=0\) 为先验事实。
- Repair：引入不预设碰撞的 PRE-N2 spectral slice；允许碰撞前 feature rank 为 \(0,1,2\)。
- Countermodel/check：若仍在完整 N2 中取 \(q=T_+U\)，Gram 行列式恒零，确证原 detector 循环。
- Registry：提升经修复的 N2_ATOMIC_TRACE_GRAMIAN_PROVED；撤销“完整 N2 中用 \(\delta\) 检测碰撞”。

### Cycle 5 — Feature transport 与 physical-density firewall

- Synthesis：候选关系是 feature kernel 对应 \(V_{++}|_K\) 的核。
- Hostile attack：字面 \(J\circ T_+\) 类型不合；对角 range 在外共振时只能辨认 coset。
- Repair：定义 \(\widehat J=J\circ(T_+|_E)^{-1}\)，证明 (8.3)–(8.5)。
- Countermodel：精确 \(t_*\)-球壳 (9.19)；同时标记其 datum 不是 \(p_d\)。
- Registry：撤销任意 density \(=\) physical trace 及无条件 range-membership converse。

### Cycle 6 — Separator 的显式性与非等价

- Synthesis：抽象 Hahn–Banach 可分离 \(q\notin K\)，但不提供物理结论。
- Hostile attack：要求显式 typed functional、可计算非零值，并避开仅重述半波长门。
- Repair：构造 (9.2) 的 Fourier/Herglotz feature separator；再在球壳算出 (9.13) 的闭式 margin。
- Countermodel/check：薄环面给精确 \(m=\pm n\) 应用；球壳有 \(kW_d=4\pi\)。
- Registry：登记 EXPLICIT_COEFFICIENT_ONE_SUBCLASS_SEPARATOR_PROVED 与 LOCAL_NO_COLLISION_AT_EXPLICIT_ATOMIC_MARGIN。

### Cycle 7 — Universal Schur positivity 与 rank-two 误推

- Synthesis：尝试从 \(\operatorname{Im}V|_K>0\) 或 Schur quadratic form 推出 \(\delta>0\)。
- Hostile attack：前者只控制 \(K\) 内向量；后者可能随几何换号或退化。
- Repair/revocation：rank-two 只登记 PDE compatibility；不把 positivity 叫 separator。
- Countermodel：薄环面 \(K\)-向量的距离为零而 radiation form 为正；球壳 multiplier (9.16) 的实部换号、虚部趋零。
- Registry：登记 UNIVERSAL_SEPARATOR_CLASS_REFUTED_BY_EXACT_PDE_MODEL，但总体仍为非终端理论 checkpoint。

## 12. 聚焦的第一手文献审计

文献只核验标准工具与既有作用域；第 2–9 节的承重等式、符号和常数均已独立证明。

### 12.1 Poisson calculus

PRIMARY_SOURCE = L. Boutet de Monvel, “Boundary problems for pseudo-differential operators,” Acta Mathematica 126 (1971), 11–51, [DOI 10.1007/BF02392024](https://doi.org/10.1007/BF02392024).

EXACT_THEOREM = 在光滑流形带边界的 transmission calculus 中构造 trace、Poisson、singular Green 与边界伪微分算子；椭圆边值系统有 parametrix 和 Sobolev 映射。

EXACT_HYPOTHESES = 光滑边界、满足 transmission/ellipticity 的伪微分边值系统。

ROUND027_OBJECT = \(P_{+-}\) 的 Poisson-operator 解释和远离源壁的 smoothing。

DOES_PRIOR_IMPLY_ROUND027 = NO。

FIRST_FAILED_HYPOTHESIS = 文献的一般 calculus 不包含当前实频 outgoing 外问题、严格嵌套两壁商公式或物理 \(p_d\)。

NEW_REMAINDER = (3.3)–(3.9) 的代表元刚性、全频率 quotient descent 与物理 residual。

NOVELTY_STATUS = 标准 calculus 被专门编译；ROUND027 的 exact nested identity 未在该源中出现。

### 12.2 层势 Sobolev 类型与跳跃

PRIMARY_SOURCE = M. Costabel, “Boundary Integral Operators on Lipschitz Domains: Elementary Results,” SIAM J. Math. Anal. 19 (1988), 613–626, [DOI 10.1137/0519043](https://doi.org/10.1137/0519043).

EXACT_THEOREM = 在自然弱迹尺度上证明强椭圆二阶方程层势的连续性、Green 公式、跳跃与边界算子性质。

EXACT_HYPOTHESES = 有界 Lipschitz 域及强椭圆二阶算子；本轮边界更强为 \(C^\infty\)。

ROUND027_OBJECT = \(V:H^{-1/2}\to H^{1/2}\)、(2.1)、Green 表示与配对类型。

DOES_PRIOR_IMPLY_ROUND027 = NO。

FIRST_FAILED_HYPOTHESIS = 该文没有两张嵌套边界、outgoing Poisson descent 或 coefficient-one physical density。

NEW_REMAINDER = Schur kernel、物理原子 membership 与显式 separator。

NOVELTY_STATUS = 标准承重工具；不替代本轮证明。

### 12.3 多障碍单层块与 off-diagonal smoothing

PRIMARY_SOURCE = F. Hanisch, A. Strohmaier, A. Waters, “A relative trace formula for obstacle scattering,” [arXiv:2002.07291](https://arxiv.org/abs/2002.07291), v4 (2022).

EXACT_THEOREM = Proposition 2.1 将边界单层 \(Q_\lambda\) 写为阶 \(-1\) 伪微分族加 smoothing；论文在有限个光滑分离障碍上建立块边界层框架与 relative trace formula。

EXACT_HYPOTHESES = 有限个互不相交光滑障碍、连通共同外域；主要目标是相对谱移。

ROUND027_OBJECT = 对角单层阶 \(-1\)、异分量光滑块和 Fredholm block calculus。

DOES_PRIOR_IMPLY_ROUND027 = NO。

FIRST_FAILED_HYPOTHESIS = 其障碍是并列分离组件，不是严格嵌套双墙；没有 \(P_{+-}\) 或 \(S_\Omega\) kernel。

NEW_REMAINDER = nested Poisson factorization、shell trace isomorphism、CO1 residual。

NOVELTY_STATUS = 与标准 block smoothing 一致，但不预占 ROUND027 定理。

### 12.4 单层核与内部本征 Neumann data

PRIMARY_SOURCE = A. Hofmann, A. Strohmaier, “Relative trace formulas for obstacle scattering with Neumann and transmission boundary conditions,” [arXiv:2605.21201](https://arxiv.org/abs/2605.21201) (2026).

EXACT_THEOREM = Proposition 4.3：单层算子核恰是内部 Dirichlet 本征函数的 Neumann data；Theorem 4.2 给单层 Fredholm 指标零；Lemma C.3 给分离块的核光滑/核型估计。

EXACT_HYPOTHESES = 有界 Lipschitz 域；相应谱参数与文中 outgoing/upper-half-plane continuation。

ROUND027_OBJECT = (3.6)、外共振 density firewall 与 off-diagonal smoothing。

DOES_PRIOR_IMPLY_ROUND027 = NO。

FIRST_FAILED_HYPOTHESIS = 该源没有由内墙外 Poisson 解构成的 nested Schur 算子，也没有系数一物理迹。

NEW_REMAINDER = (5.4)、(6.2)、(7.5)。

NOVELTY_STATUS = 精确支持单墙核刻画；nested kernel theorem 仍由本轮证明。

### 12.5 单次平面波在大小或几何限制下的唯一性

PRIMARY_SOURCE = M. Ikehata, “On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation,” Inverse Problems 28 (2012), 035007, [DOI 10.1088/0266-5611/28/3/035007](https://doi.org/10.1088/0266-5611/28/3/035007).

EXACT_THEOREM = 在一个已知包含域中存在正 Helmholtz supersolution 的条件下，一次固定平面波远场唯一确定两个光滑声软障碍；它重证并扩展以包含球首 Dirichlet 本征值限制表述的 Colton–Sleeman 定理。

EXACT_HYPOTHESES = \(C^2\) 声软障碍、连通外域、共同已知包含域及相应正 supersolution/波数限制。

ROUND027_OBJECT = size/positive-phase 子类唯一性与半波长路线的 prior-art 边界。

DOES_PRIOR_IMPLY_ROUND027 = NO。

FIRST_FAILED_HYPOTHESIS = 终端目标不提供共同小包含域或正 supersolution；本轮球壳参考宽度为 \(4\pi/k\)。

NEW_REMAINDER = (9.13)–(9.15) 的 boundary atomic margin 型局部定理。

NOVELTY_STATUS = 一般大小限制已有先例；本轮的新量是显式 Schur-kernel distance margin。

PRIMARY_SOURCE = H. Liu, J. Zou, “Uniqueness in an inverse acoustic obstacle scattering problem for both sound-hard and sound-soft polyhedral scatterers,” Inverse Problems 22 (2006), 515–524, [DOI 10.1088/0266-5611/22/2/008](https://doi.org/10.1088/0266-5611/22/2/008).

EXACT_THEOREM = 其 Theorem 2 以一个固定入射平面波的完整远场唯一确定一般 sound-soft polyhedral scatterer。

EXACT_HYPOTHESES = 边界由有限平面 cells 构成的 polyhedral scatterer，可含 bodies/screens/cracks，外域连通。

ROUND027_OBJECT = fixed-angle one-wave 的几何子类唯一性。

DOES_PRIOR_IMPLY_ROUND027 = NO。

FIRST_FAILED_HYPOTHESIS = 当前目标是任意 \(C^\infty\) 边界；平面反射/corner 机制不存在。

NEW_REMAINDER = smooth nested shell 的原子 membership 门。

NOVELTY_STATUS = 不与 smooth-class open problem 冲突。

### 12.6 Entire Helmholtz / nodal flexibility

PRIMARY_SOURCE = Y. Canzani, P. Sarnak, “Topology and nesting of the zero set components of monochromatic random waves,” [arXiv:1701.00034](https://arxiv.org/abs/1701.00034).

EXACT_THEOREM = 对足够高频 monochromatic random waves，任意允许的零集拓扑与嵌套配置具有正概率；证明使用 Euclidean Laplace eigenfunctions 的 prescribed nodal construction。

EXACT_HYPOTHESES = monochromatic random-wave ensemble/Euclidean eigenfunctions、频率与拓扑构造条件。

ROUND027_OBJECT = 两张嵌套 nodal walls 的几何可实现性。

DOES_PRIOR_IMPLY_ROUND027 = NO。

FIRST_FAILED_HYPOTHESIS = 构造波不是固定 singleton \(e^{ikd\cdot x}\) 加其物理 outgoing 场，也不满足 Schur self-consistency。

NEW_REMAINDER = coefficient-one atomic membership。

NOVELTY_STATUS = 支持“nodal flexibility 不能单独排除碰撞”的防火墙。

PRIMARY_SOURCE = A. Enciso, D. Peralta-Salas, “Submanifolds that are level sets of solutions to a second-order elliptic PDE,” [arXiv:1007.5181](https://arxiv.org/abs/1007.5181).

EXACT_THEOREM = 在相应稳定/几何条件下，经全局微分同胚可把给定非紧超曲面实现为二阶椭圆方程解的 level-set 分量，并处理多分量与交集。

EXACT_HYPOTHESES = 论文的非紧 submanifold、结构稳定与全局逼近条件。

ROUND027_OBJECT = elliptic nodal/level-set flexibility 的上限。

DOES_PRIOR_IMPLY_ROUND027 = NO。

FIRST_FAILED_HYPOTHESIS = 不固定 Helmholtz singleton atom、声软散射 continuation 或 N2 重数。

NEW_REMAINDER = 物理原子到 shell trace plane 的距离。

NOVELTY_STATUS = 只作 no-shortcut 审计。

### 12.7 Far-field operator、inside–outside duality 与 physical range

PRIMARY_SOURCE = A. Kirsch, “Properties of Far Field Operators in Acoustic Scattering,” Math. Methods Appl. Sci. 11 (1989), 773–787, [DOI 10.1002/MMA.1670110604](https://doi.org/10.1002/MMA.1670110604).

EXACT_THEOREM = 研究外 Dirichlet/Neumann 边值到远场算子的伴随，并刻画平面波边值的远场像之线性张成闭包。

EXACT_HYPOTHESES = 单个声学外边值问题及其边界数据空间；结论关于算子像/稠密性。

ROUND027_OBJECT = \(G_+\)、远场因子和 arbitrary boundary-density range。

DOES_PRIOR_IMPLY_ROUND027 = NO。

FIRST_FAILED_HYPOTHESIS = 线性 span/range 结论不识别固定系数一 atom 的物理 Neumann trace，也没有 nested shell \(K\)。

NEW_REMAINDER = (6.5)、(8.5) 的 physical-density firewall。

NOVELTY_STATUS = 标准 far-field operator 理论；不解决 singleton membership。

PRIMARY_SOURCE = J.-P. Eckmann, C.-A. Pillet, “Spectral duality for planar billiards,” Commun. Math. Phys. 170 (1995), 283–313, [DOI 10.1007/BF02108330](https://doi.org/10.1007/BF02108330).

EXACT_THEOREM = 在二维平面 billiard/obstacle setting 中联系内部 Dirichlet 谱与 scattering phases，给出 inside–outside spectral duality。

EXACT_HYPOTHESES = 二维平滑 planar obstacle、完整 scattering matrix 的谱相位及相应延拓假设。

ROUND027_OBJECT = feature kernel 与内部谱的概念对照。

DOES_PRIOR_IMPLY_ROUND027 = NO。

FIRST_FAILED_HYPOTHESIS = ROUND027 是三维 nested pair、单个固定入射的 physical trace membership，而不是完整 scattering-matrix phase。

NEW_REMAINDER = transported feature (8.1) 及 atomic gate。

NOVELTY_STATUS = inside–outside duality 不提供 \(q_{+,d}\in K\) 的判别。

授权的半波长 manuscript 因没有可核验的外部出版元数据，只按输入中冻结的等号版定理使用；本报告不把它伪装成外部 primary citation。

## 13. 第五代理的两遍 hostile audit

第五位 AUDIT 只在四份首报冻结后启动，且没有创建子代理或第六代理。

### PASS A — signs、normals、types、jumps、constants

PASS A 最终裁决如下。

| 项目 | 裁决 | 冻结结论 |
|---|---|---|
| Sobolev 类型、transpose / adjoint | PASS | 对角块阶 \(-1\)，异壁块 smoothing；双线性转置与 incoming Hilbert adjoint 已严格区分。 |
| 法向与跳跃 | PASS | 障碍法向下 \(\partial_\nu^{\rm ext}S-\partial_\nu^{\rm int}S=-I\)；壳内墙法向为 \(-\nu_-\)。 |
| Poisson | PASS WITH SCOPE | 映射 (3.2) 与分解 (3.5) 通过；商公式只在 \(\operatorname{Ran}V_{--}\) 上。 |
| Schur | PASS WITH SCOPE | 主符号、指标零、核同构及多分量论证通过；只撤销核维数微扰稳定。 |
| CO1 / far field | PASS | (6.2)、(6.3)、\(A_--A_+\) 的号通过。 |
| F0 | REPAIR | 题面槽位未定型；(6.7) 的障碍法向号与常数 \(k\) 通过。 |
| \(SO(2)\) separator | PASS | \(\Lambda_d(q)=-4\pi A(d)\) 与 \(\operatorname{Im}A(d)=k\|A\|^2/(4\pi)\) 通过。 |
| 球壳 margin | PASS | \(c_1=-3k/(2\pi+i)\) 及 \(m_{\rm sph}^2=48\pi^3/(4\pi^2+1)\) 通过。 |
| Schur 常数模 | PASS | \(s_0(t)=-\sin(t)e^{-it}/k\) 通过。 |
| \(t_*\) 模型 | PASS WITH FIREWALL | 根区间和两球谐模式通过；只反驳 arbitrary-density compiler，datum 不是 \(p_d\)。 |

AUDIT 还独立复算了复密度版本：

\[
{}_{H^{-1/2}}\langle
(\operatorname{Im}_{\!H}V)\eta,\eta
\rangle_{H^{1/2}}
=\frac{k}{16\pi^2}\|\mathcal A_\Gamma\eta\|_2^2.
\tag{13.1}
\]

### PASS B — scope、equivalence、literature、novelty、output

PASS B 最终裁决：

1. PRE-N2 修复为承重量词修复；完整 N2 作为 detector 起点被撤销。
2. Gram 基不变性、非正交行列式、零点等价及 Sobolev-realization 零集均 PASS。
3. Feature transport (8.1)–(8.4) PASS；碰撞前 rank zero 必须允许。
4. Rank-one 与 rank-two 的分支裁决 PASS；正 \(\operatorname{Im}_{\!H}V|_K\) 不给 \(\delta_{\rm CO1}\) 下界。
5. 球壳局部定理 PASS WITH PRECISE PULLBACK：必须使用含 Jacobian 平方根的 unitary 边界拉回和孤立谱簇 trace-line projection；包含方向
   \[
   K_\varepsilon\subset L_\varepsilon
   \Longrightarrow
   \operatorname{dist}(q,K_\varepsilon)
   \ge\operatorname{dist}(q,L_\varepsilon)
   \]
   正确。
6. 第十反测试定为 REPAIR / FIREWALL，而不是“specialized coefficient-one implication 已被反例否定”。
7. 十项 hostile battery、文献作用域与非等价门均通过；可说“本项目新余量/未在所审来源中发现”，不宣称穷尽文献后的全球首创。
8. 最强总体状态只能是 THEORY_CHECKPOINT_NOT_GOAL_COMPLETE；输出恰为两个文件，JSON 只含八键，pair_required=false。

## 14. 最终注册表

### 14.1 新增已证结论

\[
\boxed{\text{CROSS\_WALL\_POISSON\_DESCENT\_PROVED}}
\]

\[
\boxed{\text{SHELL\_SCHUR\_TRACE\_ISOMORPHISM\_PROVED}}
\]

\[
\boxed{\text{COEFFICIENT\_ONE\_SCHUR\_RESIDUAL\_IDENTITY\_PROVED}}
\]

\[
\boxed{\text{N2\_ATOMIC\_TRACE\_GRAMIAN\_PROVED after PRE-N2 repair}}
\]

以及：

- EXPLICIT_SO2_COEFFICIENT_ONE_SEPARATOR_PROVED；
- SPHERICAL_ATOMIC_MARGIN_AND_LOCAL_NO_COLLISION_PROVED；
- UNIVERSAL_SCHUR_SIGN_OR_UNIFORM_COERCIVITY_REFUTED_BY_EXACT_PDE_MODEL；
- PHYSICAL_DENSITY_COSET_FIREWALL_PROVED。

### 14.2 撤销或修复

1. 撤销共振时无条件写 \(P_{+-}=V_{+-}V_{--}^{-1}\)。
2. 修复 F0 的未定型对偶槽位为 (6.7)。
3. 撤销 fixed-\(k\) kernel dimension 对壁形变稳定。
4. 撤销“完整 collision-N2 中用 \(\delta_{\rm CO1}\) 检测碰撞”；改为 PRE-N2。
5. 修复 ill-typed \(J\circ T_+\) 为 (8.1)。
6. 撤销碰撞前 rank 只能是一或二；PRE-N2 可为零。
7. 撤销“\(\operatorname{Im}V|_K>0\Rightarrow\delta_{\rm CO1}>0\)”。
8. 撤销“\(p_+\in V_{++}K\Rightarrow q_{+,d}\in K\)”作为无条件推理；精确替换为 (8.5)。
9. 不把 (9.19) 升级成 coefficient-one 物理反例。

### 14.3 第一处 false line 与唯一未证箭头

FIRST_FALSE_LINE =
题面 F0 的
\[
\langle S_\Omega q,\operatorname{Im}\Lambda_+^+S_\Omega q\rangle
\]
在冻结 Sobolev 对偶下字面未定型；正确式为 (6.7)。第一处 substantive quantifier defect 是在完整 collision-N2 中把 \(\delta_{\rm CO1}\) 当作 collision detector；必须改用 PRE-N2。

FIRST_UNPROVED_ARROW =

\[
\boxed{\text{ROUND013 equation (18.2-UNDECIDED)}}
\]

即对一般 symmetry-neutral、严格嵌套、复壳层重数二的候选，决定

\[
q_{+,d}\in T_+E_k(\Omega)
\]

是否可能。它既未被一般排除，也未被 exact coefficient-one construction 实现。

### 14.4 下一步

下一步应只在 symmetry-neutral PRE-N2 候选上直接估计或决定

\[
\delta_{\rm CO1}
=\operatorname{dist}_{L^2}
(q_{+,d},T_+E_k(\Omega)).
\]

合法的最短目标是：构造一个不依赖非平凡群表示的显式 functional/margin，或在一个 symmetry-neutral accidental-doublet family 中精确解出 \(S_\Omega q_{+,d}=0\)。Feature rank 只可在 membership 成立后分类；不得用数值种子、Herglotz incidence、有限 multipole 或删除光滑尾来替代系数一物理自洽。

最终状态：

\[
\boxed{\text{THEORY\_CHECKPOINT\_NOT\_GOAL\_COMPLETE}.}
\]
