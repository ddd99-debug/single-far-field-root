# ROUND024：物理相位穿越与 \(W_3\) 迁移门

**任务：** `ROUND024_PHYSICAL_PHASE_CROSSING_AND_W3_TRANSFER_GATE`  
**总裁决：** `W3_PHYSICAL_TRANSFER_REFUTED`（指无条件蕴含被否决）  
**终端目标：** 未完成；既没有证明任意光滑 sound-soft 障碍物的单平面波全局唯一性，也没有构造两个具有相同系数一平面波完整远场的不同光滑/解析障碍物。  
**Pair Gate：** `pair_required=false`；本轮不创建 Pair request，也不启动数值 seed 搜索。

本轮最强的新正定理是同心球壳的**全模态相位穿越定理**；最强的新否定结论是：ROUND023 的 current-\(W_3\) 映射正则性阻断不能无条件迁移成物理根不存在。一般非同心壳层仍停在一个明确类型化的跨边界 locality 箭头。

```mermaid
flowchart TD
    A["ROUND023 current-W3 坏序列"] --> B["映射正则性阻断"]
    B --> C{"实际碰撞高模二阶 jet？"}
    C -->|"未被 PDE 强制"| D["W3 物理迁移被否决"]
    E["同心球壳全本征空间"] --> F["相位交叉定理"]
    F --> G["同心高频 Gramian 无统一 gap"]
    H["一般 Green/Cauchy 关系"] --> I["跨边界 locality 未证"]
    D --> J["ROUND013 (18.2) 仍开放"]
    I --> J
```

## 0. 字节、范围与总账

### 0.1 授权输入复哈希

| 授权输入 | SHA-256 |
|---|---|
| `ROUND024 prompt attachment` | `152d1b8c538c7c7a2097d4e0633f128a08a6a1221ab8ab2432b4b02edc56e8d0` |
| `ROUND023_SPHERICAL_SOURCE_CURRENT_GRAMIAN_MASTER.md` | `b9e429a6bdf9b4751dbc6163629e034df3d12f14f88c741171e837b6b62da5ae` |
| `ROUND023_STATE.json` | `c1c9e97457fb93b3ef52d9fa7dcf8771b55b5929721be740748f6d6ae16845bb` |
| `ROUND022_PHASE_TRANSVERSE_MASTER.md` | `acd16675677bffb5225f2930132029c76849ed697d7b9418c9b03b6fb9c3fc9e` |
| `ROUND022_STATE.json` | `b4ac1e8bcb8c8452e24e547dd413373e98c04d595fa3fd508d2d4c4007e79e71` |
| `ROUND021_WARD_BORDERED_MASTER.md` | `97577dc6a90d5de92fc0901bf0cdb01e61f47d1d8bdd97c5bf008320522ad613` |
| `ROUND021_STATE.json` | `06117d883c69b9e9969be11a068cef247459cac4cb3b32f33f8f464e457d2bff` |
| `ROUND020_THEORY_MASTER.md` | `3f674a782fed988d07ec92bb53d1b2434ea971879c9e3c7607be783c99173a91` |
| `ROUND020_STATE.json` | `5f101d5bf162a7415aabb92566fa2a99dc7f017e2b139e143fea4e9a159c6e02` |
| `ROUND013_MINIMAL_MULTIPLICITY_MASTER_CN.md` | `17b3c1af34c7241fb18dc9499ef45dd3c4eaa2d8e0c23bf548ced991cb9639a8` |
| `one-plane-wave-half-wavelength-slab(1).pdf` | `2a6d63da6f328b68227a3507a2f17cfcaaca5ae090ffd98fbfd7e358295bc7e8` |

ROUND020--023 与 ROUND013 只在各自冻结范围内使用。特别地，ROUND023 的球形标定是 generalized-source/simple-defect 精确 PDE 标定，不是系数一真实平面波反例；ROUND021 的 bordered radii-polynomial 定理仍只是抽象条件定理；ROUND013 式 `(18.2-UNDECIDED)` 仍是唯一项目级未决箭头。

### 0.2 半波长定理的精确边界

供应的定理证明：若两个 sound-soft 障碍物对同一 \(k,d\) 的完整远场相同，且

\[
kW_d(D_1\cup D_2)\le \pi,
\]

则二者相同；等号包含在定理内。对严格嵌套的不同 pair，\(D_-\subsetneq D_+\)，故其必要条件仅是

\[
\boxed{kW_d(D_+)>\pi.}
\]

这既不是一般唯一性定理，也不受 current-\(W_3\) 估计控制。

### 0.3 三种障碍严格分型

令固定 \(k,d\)、入射系数一的物理配置为

\[
X=(D_-,D_+,U),\qquad
U=e^{ikd\cdot x}+w^s,
\]

其中 \(w^s\) 为 classical Sommerfeld outgoing 场；令 \(\mathcal F(X)\) 是两张移动边界上的完整拉回 Dirichlet/current 残差。以下三项互不等价：

| 层次 | 本轮精确状态 |
|---|---|
| `MAPPING_REGULARITY_OBSTRUCTION` | ROUND023 在指定 inverse-compatible native scale、球形 generalized-source 标定上证明 \(D^2\mathcal F\) 的归一化 \(P_1/P_M\to P_{M+1}\) 序列无界。 |
| `HIGH_GRAMIAN_OBSTRUCTION` | \(q_-q_+\ne0\) 不蕴含统一高 current-Gramian gap；同心球壳现又证明 principal balanced gap 必在某点失效。 |
| `PHYSICAL_ROOT_NONEXISTENCE` | 未证。前两项均不推出系数一物理双零根不存在。 |

因此本轮强制使用的逻辑防火墙是

\[
\boxed{
\mathcal F\text{ 在一个 ambient scale 上不具 bounded }D^2
\ \not\Longrightarrow\ 
\mathcal F^{-1}(0)=\varnothing.}
\tag{0.1}
\]

一般 Banach 映射可以有孤立根而在与零集无关的 off-shell 方向上正则性很差；在本物理问题中，“孤立”必须理解为模掉 \(G_d\) 刚性协变后孤立，因为任何假想碰撞至少带有共同平移 orbit。

### 0.4 冻结失败搜索与禁止推广

| 冻结项 | 本轮处置 |
|---|---|
| \(m=0\) P7 非轴对称 regular seed | 结构性排除；不重开 |
| 修正的 \(m\ne0\) 对象 | 仍只是 finite-residual diagnostics，不是 seed/root |
| \(q_-,q_+\) nowhere zero | 不推出 high current-Gramian gap |
| boundary-triple/Weyl residue、actual Calderón space、relative spectral shift、phase-projected adjoint | 仍未给出非等价 separator \(J\) |
| ROUND013 第二 distributional generator | 仍为 \(\delta_{-d}+\psi_{\rm sm}\)，\(\psi_{\rm sm}\ne0\)；不得偷换成纯 \(\delta_{-d}\) atom |
| outer-sphere/Stokes atlas | 冻结，不重开 |
| raw fixed-endpoint optical identity transport | 已知可能无界；不得据此称一般 unscaled \(Z_1(r)=\infty\) |
| current-\(W_3\) | 只保留 selected mapping-regularity obstruction；不推广为物理唯一性 |

本轮没有撤销任何在原量词下冻结的定理。

## 1. P1：从 current-\(W_3\) 到物理根的形式蕴含

### 1.1 拟议的无条件转移规则及其缺项

拟议的是仅凭冻结球形 W3 事实、无需任何 root-specific PDE 输入便推出物理无根的 configuration-independent **转移推理规则**：

\[
\texttt{CURRENT\_W3\_OBSTRUCTION}
\Longrightarrow
\texttt{NO\_EXACT\_COEFFICIENT\_ONE\_DOUBLE\_ZERO}.
\tag{1.1}
\]

仅由 \(\mathcal F(X_*)=0\) 得不到任何 ambient Hessian 恒等式。若有一张实际 \(C^2\) 碰撞曲面 \(X(s,t)\)，置

\[
v=\partial_sX(0,0),\quad w=\partial_tX(0,0),\quad
A=\partial_{st}X(0,0),
\]

正确的二阶恒等式是

\[
D\mathcal F(X_*)v=D\mathcal F(X_*)w=0,
\qquad
D^2\mathcal F(X_*)[v,w]+D\mathcal F(X_*)A=0.
\tag{1.2}
\]

因此即使 \(v,w\) 是实际切向量，混合 acceleration \(A\) 仍可消去 Hessian；不能把 (1.2) 错写成 \(D^2\mathcal F[v,w]=0\)。

### 1.2 本范数矛盾路线的最小充分包 \(H_{\min}\)

对 W3 的**范数型**阻断，下列逐条条件构成这一路线的最小充分 package：每个假想物理根都携带无穷列实际可积 collision \(2\)-jets

\[
(v_1^{(M)},v_M,A_{1M}),\qquad M\to\infty,
\]

满足：

1. \(D\mathcal Fv_1^{(M)}=D\mathcal Fv_M=0\)，且两输入在同一 native domain norm 中单位化；
2. 两方向可积成同一 \(C^2\) 物理碰撞盘；场变分入射部分为零、散射部分 outgoing；
3. \(\sup_M\|A_{1M}\|_{\mathcal E}<\infty\)，且 \(D\mathcal F:\mathcal E\to\mathcal Y\) 有界；
4. 它们的高频主分量把 ROUND023 系数无消去地迁移到同一 target norm：
   \[
   \|D^2\mathcal F[v_1^{(M)},v_M]\|_{\mathcal Y}
   \ge C_*\frac{Ma_M}{b_{M+1}}(1+o(1)),\qquad C_*>0.
   \tag{1.3}
   \]

在此假设下，(1.2) 给

\[
C_*\frac{Ma_M}{b_{M+1}}(1+o(1))
\le \|D\mathcal F\|\sup_M\|A_{1M}\|,
\]

与第 6 节的超指数发散矛盾。故 \(H_{\min}\) 加 root-specific 迁移确可推出无根。

另一条充分路线是证明 configuration-independent Green 协向量 \(\Lambda_{M+1}\) 满足

\[
\Lambda_{M+1}D\mathcal F=0,
\qquad
\Lambda_{M+1}D^2\mathcal F[v_1,v_M]\ne0,
\tag{1.4}
\]

从而消去 acceleration。可是 (1.4) 正是新的 PDE separator；它不包含在 W3 正则性阻断中。

### 1.3 \(H_{\min}\) 不由双零 PDE 强制

在产生 ROUND023 坏序列的精确同心球标定上，线性 current 相位系数为

\[
(DI[\mathcal P_n])_n=\frac{c^2yb_n}{x}P_n.
\tag{1.5}
\]

第 2.5 节将证明 \(b_n\ne0\)（\(n\ge1\)），故

\[
\boxed{\mathcal P_n\notin\ker D\mathcal F.}
\tag{1.6}
\]

这些 \(\mathcal P_n\) 是检验 ambient inverse-compatible mapping 的合法 off-shell 方向，却不是实际碰撞切向量。

还有两个精确 PDE-compatible 反机制：

- 非平面波球形 simple-defect 标定同时具有两张精确 Dirichlet 零面、\(q\)-regular Helmholtz 场和 current-\(W_3\) 坏序列；精确 PDE 根并未因坏正则性消失。
- ROUND013 的薄解析 torus 壳可有精确 rank-two Dirichlet 本征场和非退化 Neumann 迹，却不强制任意高模 fixed-\(k,d\) 碰撞模量。

二者都不是 coefficient-one 物理散射反例；它们精确否定的是“PDE 双零 + W3 坏正则性自动强制 \(H_{\min}\)”这一中间蕴含。由此 P1 的合法选项为

\[
\boxed{
\texttt{DECISION B},\qquad
\texttt{W3\_PHYSICAL\_TRANSFER\_REFUTED}.}
\tag{1.7}
\]

这里 `REFUTED` 只指无条件的 (1.1) 被否决，不指物理根存在，也不指终端反例已经构成。

## 2. P2：固定 \(k,d\)、系数一的协变与实际切向编译器

### 2.1 完整连续刚性群

令

\[
G_d=\mathbb R^3\rtimes SO(2)_d,
\qquad SO(2)_d=\{Q\in SO(3):Qd=d\}.
\]

对 \(g=(a,Q)\) 定义

\[
D_{j,g}=QD_j+a,
\qquad
U_g(x)=e^{ikd\cdot a}U(Q^T(x-a)),
\tag{2.1}
\]

\[
w_g^s(x)=e^{ikd\cdot a}w^s(Q^T(x-a)).
\]

因 \(Qd=d\)，入射项严格保持为 \(e^{ikd\cdot x}\)，而不是仅保持到常相位。若采用

\[
w^s(x)=\frac{e^{ik|x|}}{|x|}\bigl(w^\infty(\widehat x)+O(|x|^{-1})\bigr),
\]

则远场变换为

\[
\boxed{
w_g^\infty(\widehat x)=
e^{ik(d-\widehat x)\cdot a}
w^\infty(Q^T\widehat x).}
\tag{2.2}
\]

所以一对相等远场在共同刚性作用后仍相等；但共同远场的具体数值通常改变。

平移 \(a=tv\) 给

\[
\dot U_v=ik(d\cdot v)U-v\cdot\nabla U,
\qquad h_{j,v}=v\cdot\nu_j,
\tag{2.3}
\]

\[
\dot w_v^\infty(\widehat x)
=ik(d-\widehat x)\cdot v\,w^\infty(\widehat x).
\]

保持 \(d\) 的旋转 \(Q_t=e^{t\Omega}\)、\(\Omega x=\theta d\times x\) 给

\[
h_{j,\theta}=(\theta d\times x)\cdot\nu_j,
\qquad
\dot U_\theta=-(\theta d\times x)\cdot\nabla U.
\tag{2.4}
\]

在每张零边界上二者均满足真实一阶条件

\[
\dot U|_{\Gamma_j}=-q_jh_j.
\tag{2.5}
\]

### 2.2 被物理量排除的伪协变

| 参数 | 排除原因 |
|---|---|
| 全局相位 | \(U\mapsto e^{i\gamma}U\) 改变入射系数；系数一只允许 \(e^{i\gamma}=1\)。 |
| 缩放 | 改变 \(k\) 为 \(k/\lambda\)。 |
| \(Qd\ne d\) 的旋转 | 改变入射方向。 |
| 频率变化 | 改变方程，并给出非零入射导数。 |

隐藏源表示的 kernel 只改变表示而不改变物理场；必须先商掉

\[
\ker\bigl[(\delta\Sigma,\delta f)\mapsto\delta w^s
\text{ in the physical exterior}\bigr].
\tag{2.6}
\]

它不能增加物理 tangent 维数，也不能消去非零边界残差。

### 2.3 协变轨道的精确维数

\(\dim G_d=4\)。一个有界障碍物没有非零平移稳定子；任何非零连续稳定 Killing 场必须是绕一条平行于 \(d\) 的轴旋转。两个独立的此类轴旋转之差会产生非零平移，仍不可能。因此

\[
\dim\operatorname{Stab}_{G_d}(X)\in\{0,1\},
\]

并且

\[
\boxed{
\dim(G_d\cdot X)=
\begin{cases}
3,&X\text{ 对某条平行于 }d\text{ 的轴连续轴对称},\\
4,&\text{否则}.
\end{cases}}
\tag{2.7}
\]

若还固定共同远场的**具体数值**，则需进一步要求 (2.2) 的导数为零，纤维内轨道维数只会更小。

### 2.4 同心球上的球谐内容

同心球面上 \(\nu=\omega\)。共同平移给

\[
h_{x,v}=h_{y,v}=v\cdot\omega\in\mathcal H_1,
\tag{2.8}
\]

恰张成三维实 \(\ell=1\) 空间；绕 \(d\) 的旋转法向速度为零。因此球形协变轨道没有任意 \(\ell=M\) 的独立方向。

以原球心的 normal graph 写平移球，两个平移方向 \(v,w\) 的混合法向 acceleration 是

\[
\alpha_{R;v,w}
=\frac{(v\cdot\omega)(w\cdot\omega)-v\cdot w}{R},
\tag{2.9}
\]

只含 \(\ell=0\oplus2\)。故任意两个 covariance tangents 的完整二阶球谐内容至多为 \(\ell\le2\)。

### 2.5 对 ROUND023 \(\mathcal P_n\) 的精确 PDE 判别

球形标定缩放到 \(k=1\)，\(y=x+\pi\)，并令

\[
p_n=\frac{h_n^{(1)}(y)}{h_n^{(1)}(x)}=a_n+ib_n.
\]

ROUND023 的方向为

\[
\delta R_{x,n}=P_n,
\quad
\delta U_n(r)=-\frac cx
\frac{h_n^{(1)}(r)}{h_n^{(1)}(x)}P_n,
\quad
\delta R_{y,n}=-\frac yx a_nP_n.
\tag{2.10}
\]

内边界残差为零，但外边界残差精确为

\[
\boxed{
\delta U_n(y)+q_y\delta R_{y,n}
=-i\frac cx b_nP_n.}
\tag{2.11}
\]

若 \(b_n=0\)，则区间 \((x,y)\) 上存在 degree-\(n\) 径向 Dirichlet 模 \(v=rR\)，满足

\[
-v''+\frac{n(n+1)}{r^2}v=v,
\qquad v(x)=v(y)=0.
\]

但区间长度为 \(\pi\)，Poincaré--Rayleigh 下界给

\[
\frac{\int_x^y(|v'|^2+n(n+1)r^{-2}|v|^2)\,dr}
{\int_x^y|v|^2\,dr}
\ge1+\frac{n(n+1)}{y^2}>1
\qquad(n\ge1),
\tag{2.12}
\]

矛盾。故 \(b_n\ne0\) 对每个 \(n\ge1\) 成立。尤其

\[
\boxed{
\mathcal P_1,\mathcal P_M\notin\ker D\mathcal F
\quad(M\ge1).}
\tag{2.13}
\]

这不是形式维数计数，而是完整线性化边界方程的精确排除。P2 的两层裁决是：

\[
\boxed{
\begin{array}{l}
\text{ROUND023 的具体 }\mathcal P_1,\mathcal P_M:\ 
\texttt{NO\_ONLY\_FINITE\_DIMENSIONAL\_COVARIANCE};\\
\text{替代的非刚性高模实际切向：}
\texttt{OPEN\_AT\_ONE\_EXACT\_NONRIGID\_MODULI\_THEOREM}.
\end{array}}
\tag{2.14}
\]

首缺失定理是：每个物理碰撞都强制存在可积的 \(C^2\) 非刚性高模 tangent access，并带统一 acceleration 控制以及消去 \(D\mathcal F A\) 的完整 \(4\times4\) Green scalar。现有协变只提供至多四维轨道。

## 3. V0：完整一、二阶物理形状变分

令 \(X_j(t,s,\cdot)\) 是 \(\Gamma_j(t,s)\) 的 \(C^2\) 嵌入。在基点写

\[
V_{j,r}=\partial_rX_j=h_{j,r}\nu_j+\tau_{j,r},
\qquad
A_{j,12}=\partial_{ts}X_j,
\tag{3.1}
\]

其中 \(\tau_{j,r}\) 为切向分量。采用

\[
B_j=D_{\Gamma_j}\nu_j,\qquad H_j=\operatorname{tr}B_j
\]

的约定；半径 \(R\) 的外法向球面有 \(B=R^{-1}I,H=2/R\)。

### 3.1 moving normal 与重参数化不变 acceleration

法向的 material variation 为

\[
\mathfrak D_r\nu_j
=-\nabla_{\Gamma_j}h_{j,r}+B_j\tau_{j,r}.
\tag{3.2}
\]

定义混合二阶法向 acceleration

\[
\boxed{
\alpha_{j,12}
=A_{j,12}\cdot\nu_j+B_j(\tau_{j,1},\tau_{j,2})
-\tau_{j,1}\cdot\nabla_{\Gamma_j}h_{j,2}
-\tau_{j,2}\cdot\nabla_{\Gamma_j}h_{j,1}.}
\tag{3.3}
\]

若运动只是切向重参数化，则 (3.3) 为零；在 pure normal gauge 中，它就是 \(A_{j,12}\cdot\nu_j\)。

### 3.2 一阶场和 moving flux

实际碰撞的一阶 Eulerian 场 \(U_r\) 满足

\[
(\Delta+k^2)U_r=0,\qquad U_r^i=0,\qquad U_r\text{ outgoing},
\]

以及

\[
\boxed{U_r|_{\Gamma_j}=-q_jh_{j,r}.}
\tag{3.4}
\]

其边界切向 transport 与 Neumann material derivative 分别为

\[
\nabla_{\Gamma_j}U_r
=-h_{j,r}\nabla_{\Gamma_j}q_j-q_j\nabla_{\Gamma_j}h_{j,r},
\tag{3.5}
\]

\[
\boxed{
\mathfrak D_rq_j
=\partial_{\nu_j}U_r-H_jq_jh_{j,r}
+\tau_{j,r}\cdot\nabla_{\Gamma_j}q_j.}
\tag{3.6}
\]

(3.6) 的最后一项是切向 transport；moving-normal 的
\(-\nabla_\Gamma h+B\tau\) 与 \(\nabla U=q\nu\) 正交，故在 Dirichlet 零迹层精确消失，而非被遗漏。

### 3.3 完整混合二阶边界条件

零迹与 Helmholtz 方程给

\[
\partial_{\nu_j\nu_j}U=-H_jq_j,\qquad
D^2U(\nu_j,\tau)=\tau\cdot\nabla_{\Gamma_j}q_j,
\]

\[
D^2U(\tau_1,\tau_2)=q_jB_j(\tau_1,\tau_2).
\tag{3.7}
\]

对 \(U_{t,s}(X_j(t,s))=0\) 作混合二阶微分，并代入 (3.3)--(3.7)，全部 tangential-\(\nabla q\) 项相消，得到

\[
\boxed{
U_{12}|_{\Gamma_j}
=-h_{j,1}\partial_{\nu_j}U_2
-h_{j,2}\partial_{\nu_j}U_1
+H_jq_jh_{j,1}h_{j,2}
-q_j\alpha_{j,12}.}
\tag{3.8}
\]

同时 \(U_{12}\) 是 zero-incident outgoing Helmholtz 场。单参数式为

\[
\ddot U|_{\Gamma_j}
=-2h_j\partial_{\nu_j}\dot U+H_jq_jh_j^2-q_j\alpha_j.
\tag{3.9}
\]

隐藏源二阶变量必须先取物理场像并商掉 (2.6) 的表示 gauge；否则会重复计算 representation connection。

### 3.4 内边界全部符号

对壳层 \(\Omega=D_+\setminus\overline{D_-}\)，

\[
n_\Omega|_{\Gamma_-}=-\nu_-,
\qquad n_\Omega|_{\Gamma_+}=+\nu_+.
\tag{3.10}
\]

因此 shell variables 在内边界满足

\[
\widehat q_-=-q_-,\quad
\widehat h_-=-h_-,\quad
\widehat B_-=-B_-,\quad
\widehat H_-=-H_-,\quad
\widehat\alpha_-=-\alpha_-,
\tag{3.11}
\]

而外边界不变。成对符号使 (3.4)、(3.8) 的形式保持不变；Green 边界积分却仍保留单个内负号：

\[
\int_{\partial\Omega}(\cdots)\,dS
=-\int_{\Gamma_-}(\cdots)_{\nu_-}\,dS
+\int_{\Gamma_+}(\cdots)_{\nu_+}\,dS.
\tag{3.12}
\]

### 3.5 只插入实际切向后的裁决

由 (2.8)--(2.9)，同心球的实际 covariance 一阶方向只有 \(\ell=1\)，二阶 jet 只有 \(\ell\le2\)；由 (2.13)，ROUND023 的 \(\mathcal P_1,\mathcal P_M\) 又根本不在 \(\ker D\mathcal F\)。所以对 \(M\ge2\)，

\[
\boxed{
P_1/P_M\longmapsto P_{M+1}
\text{ 不出现在实际 covariance collision orbit 上}.}
\tag{3.13}
\]

任意真实二参数 orbit 仍满足 (1.2)。若 \(\Lambda D\mathcal F=0\)，则必有

\[
\Lambda D^2\mathcal F[v,w]=0.
\tag{3.14}
\]

因此声称刚性 orbit 上存在固定非零号二次 Green 障碍的公式，必然漏掉 (3.8) 的 acceleration、first-field 或内边界号之一。是否存在完全不同的非刚性高模实际切向，仍是 (2.14) 的未证模空间定理。

## 4. S0：同心球壳全模态相位穿越定理

### 4.1 定理、法向和有限本征展开

令

\[
\Omega_{x,y}=\{z\in\mathbb R^3:x<|z|<y\},\qquad 0<x<y,
\]

且 \(U\ne0\) 满足

\[
(\Delta+k^2)U=0,\qquad U|_{r=x}=U|_{r=y}=0.
\tag{4.1}
\]

把两球看成 \(D_-=B_x,D_+=B_y\)。两障碍物的**物理外法向**均为 \(+e_r\)，故

\[
q_-=\partial_rU(x,\omega),\qquad q_+=\partial_rU(y,\omega).
\tag{4.2}
\]

壳层法向数据则为 \((-q_-,q_+)\)。

取标准复正交球谐

\[
-\Delta_{\mathbb S^2}Y_{\ell m}=\ell(\ell+1)Y_{\ell m}.
\]

以 \(\mathsf y_\ell\) 表示球 Bessel 第二类函数，定义

\[
\mathcal D_\ell(k;x,y)
=j_\ell(kx)\mathsf y_\ell(ky)
-\mathsf y_\ell(kx)j_\ell(ky),
\qquad
\Lambda(k;x,y)=\{\ell\ge0:\mathcal D_\ell(k;x,y)=0\}.
\]

对 \(\ell\in\Lambda(k;x,y)\)，可取精确实径向基

\[
\phi_\ell(r)=kx^2\bigl[j_\ell(kx)\mathsf y_\ell(kr)
-\mathsf y_\ell(kx)j_\ell(kr)\bigr],
\]

它满足 \(\phi_\ell(x)=\phi_\ell(y)=0\)、\(\phi_\ell'(x)=1\)。置

\[
\alpha_\ell=\phi_\ell'(x),\qquad
\beta_\ell=\phi_\ell'(y).
\tag{4.3}
\]

径向 ODE 的 Cauchy 唯一性给 \(\alpha_\ell\beta_\ell\ne0\)。任意本征场精确写成

\[
\boxed{
U(r,\omega)=
\sum_{\ell\in\Lambda(k;x,y)}
\sum_{m=-\ell}^{\ell}
c_{\ell m}\phi_\ell(r)Y_{\ell m}(\omega),}
\tag{4.4}
\]

其中 \(c_{\ell m}\in\mathbb C\) 任意且不全为零；每个活跃 \(\ell\) 的全部 \(2\ell+1\) 重数均包含。

展开是有限和而非形式级数。若 degree-\(\ell\) 模非零，则能量恒等式给

\[
\int_x^y\!\left(r^2|u'|^2+\ell(\ell+1)|u|^2\right)\,dr
=k^2\int_x^y r^2|u|^2\,dr,
\]

从而

\[
\ell(\ell+1)<k^2y^2.
\tag{4.5}
\]

故活跃集合有限；每个固定 \(\ell\) 的径向 Dirichlet kernel 由 Wronskian 守恒至多一维。于是边界求导、正交积分与逐项运算都完全合法。

由 (4.4)，

\[
q_-=\sum_{\ell,m}c_{\ell m}\alpha_\ell Y_{\ell m},
\qquad
q_+=\sum_{\ell,m}c_{\ell m}\beta_\ell Y_{\ell m}.
\tag{4.6}
\]

### 4.2 第一证明：模态正交

球谐正交直接给

\[
\boxed{
\int_{\mathbb S^2}\overline{q_-}q_+\,d\omega
=\sum_{\ell,m}|c_{\ell m}|^2\alpha_\ell\beta_\ell
\in\mathbb R.}
\tag{4.7}
\]

这里未假定系数为实、未限制 \(m=0\)，也未限制单一径向/角向模态。因此

\[
\int_{\mathbb S^2}
\Im(\overline{q_-}q_+)\,d\omega=0.
\tag{4.8}
\]

### 4.3 第二证明：Green--自伴径向传递

此证明不展开 (4.7) 的交叉项。令

\[
L=-\Delta_{\mathbb S^2},\qquad v(r)=rU(r,\cdot).
\]

则在 \(L^2(\mathbb S^2)\) 中

\[
v''+\left(k^2-\frac{L}{r^2}\right)v=0,
\tag{4.9}
\]

并且

\[
v(x)=v(y)=0,\qquad v'(x)=xq_-,\quad v'(y)=yq_+.
\tag{4.10}
\]

对实参数 \(\lambda\)，令 \(s_\lambda\) 解

\[
s_\lambda''+\left(k^2-\frac{\lambda}{r^2}\right)s_\lambda=0,
\quad s_\lambda(x)=0,\quad s_\lambda'(x)=1,
\]

并置实乘子 \(C_{x,y}(\lambda)=s_\lambda'(y)\)。在由 (4.5) 限定的有限谱空间上，实谱演算给

\[
C_{x,y}(L)=C_{x,y}(L)^*.
\tag{4.11}
\]

等价地，(4.9) 的 Green--Wronskian 形式

\[
\langle v,w'\rangle-\langle v',w\rangle
\]

沿 \(r\) 守恒，而 \(SO(3)\)-equivariance 迫使每个不可约 \(\mathcal H_\ell\) 上的传递块为实标量。由 (4.10)，

\[
\boxed{yq_+=xC_{x,y}(L)q_-.}
\tag{4.12}
\]

故

\[
\langle q_-,q_+\rangle
=\frac xy\langle q_-,C_{x,y}(L)q_-\rangle\in\mathbb R.
\tag{4.13}
\]

(4.7) 是端点模态正交计算；(4.9)--(4.13) 是 Green 守恒、自伴算子传递计算。两条独立核验得到同一法向号和同一实配对。

### 4.4 点态相位交叉与 \(q=0\) 备选

连续实函数

\[
F(\omega)=\Im(\overline{q_-(\omega)}q_+(\omega))
\]

在连通球面上的积分为零。若它无零点，则紧性和连通性迫使其有固定严格符号，与 (4.8) 矛盾。因此

\[
\boxed{
\exists\omega_0\in\mathbb S^2:\ 
\Im(\overline{q_-(\omega_0)}q_+(\omega_0))=0.}
\tag{4.14}
\]

若 \(q_-(\omega_0)q_+(\omega_0)\ne0\)，两侧相位差属于 \(\pi\mathbb Z\)；若乘积为零，则 (4.14) 自动成立但相位比值未定义，必须保留这一退化备选。

### 4.5 balanced \(2\times2\) 与完整 paired \(4\times4\) 后果

在 \(q_-q_+\ne0\) 的点，同心 leading balanced current rows 为

\[
a_j^{(0)}=\frac{\overline q_j}{|q_j|}.
\]

对应实矩阵

\[
M_2^{(0)}=
\begin{pmatrix}
\Im a_-^{(0)}&\Re a_-^{(0)}\\
\Im a_+^{(0)}&\Re a_+^{(0)}
\end{pmatrix}
\]

满足

\[
\boxed{
\det_{\mathbb R}M_2^{(0)}
=\frac{\Im(\overline q_-q_+)}{|q_-||q_+|}.}
\tag{4.15}
\]

因此 (4.14) 在非零点实现时 \(s_{\min}(M_2^{(0)})=0\)；若在 \(q=0\) 点实现，balanced 归一化无定义，而未平衡块相应 observation row 为零。故不可能同时有全局 \(q\)-margin 和全局 balanced phase gap。

当 \(\xi,-\xi\) 耦合时，令

\[
\alpha_j=\frac{a_{j,+}-\overline{a_{j,-}}}{2i},\qquad
\beta_j=\frac{a_{j,+}+\overline{a_{j,-}}}{2},
\quad
\mathscr B=
\begin{pmatrix}\alpha_-&\beta_-\\ \alpha_+&\beta_+\end{pmatrix}.
\tag{4.16}
\]

完整实化 \(\mathscr B_{\mathbb R}\) 满足

\[
\det_{\mathbb C}\mathscr B
=\frac{
a_{-,+}\overline{a_{+,-}}
-\overline{a_{-,-}}a_{+,+}}{2i},
\qquad
\det_{\mathbb R}\mathscr B_{\mathbb R}
=|\det_{\mathbb C}\mathscr B|^2.
\tag{4.17}
\]

同心 leading symbol 关于 \(\xi\mapsto-\xi\) 为偶，故

\[
\mathscr B_{\mathbb R}^{(0)}
\simeq M_2^{(0)}\otimes I_2.
\tag{4.18}
\]

于是 (4.14) 排除同心偶 principal \(4\times4\) 块的统一 gap；若完整高模块是它加一致 \(o(1)\) paired remainder，则其最小奇异值沿高模趋于零。这里没有声称每个有限块精确奇异、完整算子有核、一般几何也相位穿越，或物理根不存在。

综上，

\[
\boxed{\texttt{SPHERICAL\_ALLMODE\_PHASE\_CROSSING\_PROVED}.}
\tag{4.19}
\]

## 5. G0：一般物理相位穿越尝试

令

\[
\overline{D_-}\subset D_+,\qquad
\Omega=D_+\setminus\overline{D_-},\qquad
\Gamma_\pm=\partial D_\pm.
\]

物理法向是 \(\nu_\pm\)，壳层法向为 \((-\,\nu_-,+\nu_+)\)。若 \(U\) 是碰撞壳内的公共场，则

\[
U|_{\partial\Omega}=0,\qquad
\gamma_N^\Omega U=(-q_-,q_+).
\tag{5.1}
\]

其中

\[
q_-\in H^{-1/2}(\Gamma_-),\qquad
q_+\in H^{-1/2}(\Gamma_+)
\]

属于不同流形上的不同空间；在给出显式 \(\Gamma_-\leftrightarrow\Gamma_+\) 识别和共同正密度以前，\(\overline q_-q_+\) 本身没有类型。

### 5.1 Green 第二恒等式

边界 Cauchy 数据空间

\[
\mathcal C_k\subset
\left(H^{1/2}(\partial\Omega)\oplus
H^{-1/2}(\partial\Omega)\right)
\]

相对于

\[
\omega((f,g),(h,p))=\langle g,h\rangle-\langle f,p\rangle
\tag{5.2}
\]

形成自伴 Lagrangian relation。可是两个 Dirichlet 本征场的 Cauchy 数据都是 \((0,g)\)，故

\[
\omega((0,g),(0,p))=0
\tag{5.3}
\]

只是 \(0=0\)。第一 Green 恒等式同样因 \(U|_{\partial\Omega}=0\) 而没有 \(\overline q_-q_+\) 项。Green 结构不提供点态跨边界相位。

### 5.2 实自伴 shell Cauchy relation

在 \(k^2\) 为 Dirichlet 本征值时，正确对象是多值 Cauchy relation，而非单值 DtN 图。其 Lagrangian/self-adjoint 性只配对完整 Dirichlet 与 Neumann 数据，不给两个 Neumann 分量之间的局部正乘子。球形证明多出的关键结构是共同的 \(SO(3)\) 模态识别和实径向乘子 (4.12)，一般边界没有该结构。

### 5.3 DtN、NtD 与跨边界块

当 \(z\notin\sigma(A_D)\) 时，DtN 可写成

\[
\Lambda(z)=
\begin{pmatrix}
\Lambda_{--}&\Lambda_{-+}\\
\Lambda_{+-}&\Lambda_{++}
\end{pmatrix}.
\tag{5.4}
\]

同边界块是 order-one elliptic PDO，

\[
\sigma_1(\Lambda_{jj})=|\xi|_{g_j},
\]

而由于两边界正距离分离，

\[
\Lambda_{-+},\Lambda_{+-}\in\Psi^{-\infty}.
\tag{5.5}
\]

在 \(z=k^2\) 的有限秩 meromorphic residue 仍是 smoothing。若 NtD 存在，它只给非局部核关系

\[
N(k^2)(-q_-,q_+)=0.
\tag{5.6}
\]

因此把碰撞频率的 \(q_+\) 写成一个全空间、自伴、局部正的 \(Tq_-\) 是错误的；有限维本征迹传递 \(T_E:E_-\to E_+\) 虽可定义，却作用于两个没有规范相同内积的空间。

### 5.4 Ward 恒等式

对残差 \(r_j=U|_{\Gamma_j}\)，冻结的非线性 current identity 是

\[
-\int_{\Gamma_-}\Im(\overline q_-r_-)\,dS
+\int_{\Gamma_+}\Im(\overline q_+r_+)\,dS=0.
\tag{5.7}
\]

在 exact root 上 \(r_-=r_+=0\)，故 (5.7) 退化为 \(0=0\)。其一、二阶线性化仍是各边界自己的 \(q_j\)-residual 配对，不会自动变成 \(\Im\int\overline q_-q_+\)。

### 5.5 局部 principal symbols 与完整 \(4\times4\)

一般 \(\xi,-\xi\) paired block 仍由 (4.16)--(4.17) 控制。要证明完整相位穿越，必须直接证明某个 \((x,\xi)\) 使

\[
a_{-,+}\overline{a_{+,-}}
-\overline{a_{-,-}}a_{+,+}=0.
\tag{5.8}
\]

一个标量 \(2\times2\) minor 只有在另证

\[
a_{j,+}=a_{j,-}
\tag{5.9}
\]

时才足够。Green/Cauchy/DtN/Ward 都不包含源传播的 \(m_j(x,\pm\xi)\)，故不推出 (5.9)。

### 5.6 第一未证 locality 箭头

若两边界可由物理几何**规范地**分量匹配，设

\[
\kappa_\pm:M\to\Gamma_\pm,\qquad
\widetilde q_\pm=\kappa_\pm^*q_\pm.
\]

球形证明在一般几何中所缺的第一条、已完全类型化的箭头是：

> 每个 exact coefficient-one strict-nested collision 都产生一个规范确定的连通共同参考分量 \(M\) 和正密度 \(d\mu\)，并满足
> \[
> \boxed{
> \Im\int_M\overline{\widetilde q_-}\widetilde q_+\,d\mu=0.}
> \tag{5.10-UNPROVED}
> \]

如果边界拓扑不同或不连通，首先还要证明规范分量匹配；全边界正负抵消不足以推出任一分量的点态零。即使 (5.10) 得证，仍需再证明 (5.9)，或直接证明 (5.8)。现有 Green/Lagrangian relation、smoothing cross block 和 Ward 恒等式均不推出 (5.10)。

没有一般三维物理碰撞可用于精确反驳 (5.10)，也没有证明链。因此 G0 的唯一合法裁决是

\[
\boxed{
\texttt{GENERAL\_PHASE\_CROSSING\_OPEN\_AT\_ONE\_EXACT\_LOCALITY\_ARROW}.}
\tag{5.11}
\]

它不提升为一般相位穿越，更不提升为终端唯一性。

## 6. F0：current-\(W_3\) 系数与阶乘阶分类

### 6.1 主系数复算

在 ROUND023 球形标定中，令

\[
p_n=\frac{h_n^{(1)}(y)}{h_n^{(1)}(x)}=a_n+ib_n,
\qquad
p_n'=p_n\lambda_n(y)=a_n'+ib_n'.
\]

完整 current 混合系数为

\[
\begin{aligned}
\kappa_M^{\rm cur}
={}&G_{1M,M+1}\frac{c^2y^2}{x^2}
\left(b_Ma_1'+b_1a_M'-a_Mb_1'-a_1b_M'\right)\\
&-G_{1M,M+1}\frac{c^2y}{x}
\Im\!\left[
\left(\frac2x+\lambda_1(x)+\lambda_M(x)\right)p_{M+1}
\right].
\end{aligned}
\tag{6.1}
\]

高阶 Hankel 比给

\[
a_M'=-\frac{M+1}{y}a_M+O(a_M),\qquad
|b_M|+|b_M'|=o(M^{-N}a_M)\quad(\forall N),
\]

而第二行仅为 \(O(a_M)\)。因此负号和首系数独立复算为

\[
\boxed{
\kappa_M^{\rm cur}
=-G_{1M,M+1}\frac{c^2yb_1}{x^2}
Ma_M\bigl(1+O(M^{-1})\bigr),}
\tag{6.2}
\]

其中 \(G_{1M,M+1}=(M+1)/(2M+1)\to1/2\)，且

\[
b_1=\frac{\pi x^2}{y^2(x^2+1)}>0.
\]

Jacobian、\(q^\sharp\)、trace 与 mixed source-shape 项没有消去主项；它们把相关主系数合成为 \(-1\)。

### 6.2 双阶乘等价

冻结渐近是

\[
a_M=\left(\frac xy\right)^{M+1}(1+O(M^{-1})),
\]

\[
b_{M+1}\sim
\frac{x^{M+2}y^{M+1}}
{(2M+3)((2M+1)!!)^2}.
\tag{6.3}
\]

故

\[
\frac{Ma_M}{b_{M+1}}
\sim
\frac{M(2M+3)((2M+1)!!)^2}{xy^{2M+2}}.
\tag{6.4}
\]

由

\[
(2M+1)!!
=\frac{(2M+1)!}{2^MM!}
\sim2^{M+1}\sqrt{\frac M\pi}\,M!,
\tag{6.5}
\]

得到精确等价

\[
\boxed{
\frac{Ma_M}{b_{M+1}}
\sim
\frac8{\pi xy^2}M^3
\left(\frac4{y^2}\right)^M(M!)^2.}
\tag{6.6}
\]

Stirling 公式进一步给

\[
\log\!\left[
e^{-\delta M}\frac{Ma_M}{b_{M+1}}
\right]
=2M\log M+O(M)\to+\infty,
\]

即

\[
\boxed{
\forall\delta>0,\qquad
e^{-\delta M}\frac{Ma_M}{b_{M+1}}\to\infty.}
\tag{6.7}
\]

### 6.3 球谐系数权的精确定义

定义

\[
\|u\|_{\tau,s,\gamma}^2
=\sum_{\ell,m}
e^{2\tau\ell}\langle\ell\rangle^{2s}
(\ell!)^{2\gamma}|u_{\ell m}|^2.
\tag{6.8}
\]

\(\gamma\) 是**球谐系数阶乘指数**，不是导数定义中的 Gevrey 指数。对低模 \(1\) 与高模 \(M\) 的冻结双线性测试，输入 \((\tau_i,s_i,\gamma_i)\)、输出 \((\tau_o,s_o,\gamma_o)\) 的归一化系数渐近为

\[
C\,M^{3+s_o-s_i+\gamma_o}
\left[\frac4{y^2}e^{\tau_o-\tau_i}\right]^M
(M!)^{2+\gamma_o-\gamma_i}.
\tag{6.9}
\]

因此必要条件是

\[
\boxed{\gamma_i-\gamma_o\ge2.}
\tag{6.10}
\]

若恰损失两阶，还需

\[
\tau_i-\tau_o>\log(4/y^2),
\tag{6.11}
\]

或在指数临界等号时至少 \(s_i-s_o\ge3+\gamma_o\)。(6.10)--(6.11) 对该冻结序列是渐近必要充分条件，但不自动证明全部 Clebsch--Gordan 卷积的非线性估计。

### 6.4 六类尺度审计

| 类别 | 裁决 | 精确原因 |
|---|---|---|
| ordinary analytic strip | **失败** | 任意有限宽度损失只给 \(e^{CM}\)，不能吸收 \((M!)^2\)。 |
| finite Sobolev loss | **失败** | 只改变 \(M^r\)。 |
| finite-order PDO good unknown | **作为权重机制失败** | 有限阶 PDO 只改变多项式阶；有限项渐近消去后 \(a_M/b_{M+1}\) 仍有 \((M!)^2\) 阶。 |
| Denjoy--Carleman coefficient weights | **超解析双尺度逻辑可能，物理闭包未证** | 若 associated function 为 \(\omega_{\mathcal M}\)，需 \(\omega_{\rm in}(\ell)-\omega_{\rm out}(\ell)\ge2\ell\log\ell+O(\ell)\)。通常 \(\sigma\ge1\) 的 Gevrey 权不满足。 |
| Gelfand--Shilov / entire coefficient classes | **纯函数空间上可能，same-class 不足** | 必须先指定球谐谱权；输入相对输出至少多两阶 \((\ell!)\) 权。同一固定 factorial endpoint 的相邻权比仍仅是多项式。 |
| exact principal-term cancellation | **唯一无阶乘损失的逻辑出口，未发现** | 必须证明完整修正系数 \(\kappa_M^{\rm corrected}=O(b_{M+1}e^{CM}M^r)\)，而非只消去有限个 \(1/M\) 项。 |

通常导数约定的 Gevrey-\(2\) 具有谱衰减约 \(e^{-c\ell^{1/2}}\)，反而弱于解析；所以把 (6.10) 称为“标准 Gevrey-2 修复”是错误的。系数一平面波在固定球上的系数

\[
j_\ell(kr)\sim\frac{(kr)^\ell}{(2\ell+1)!!}
\]

大约只提供一阶 factorial coefficient decay；一般解析边界/密度通常只认证有限复管的指数衰减。目前没有一个包含所需物理源与曲面、又对最小两阶输入到输出损失及完整非线性闭包稳定的自然物理类。

故本节裁决是

\[
\boxed{\texttt{FACTORIAL\_ORDER\_TWO\_CLASSIFIED}.}
\tag{6.12}
\]

## 7. R0：候选专属的精确 reopen 条件

令 \(X_*=(D_-^*,D_+^*,f_*)\) 是一个固定、非同心、实解析、严格嵌套候选，且 \(f_*\) 经冻结 source-core compiler 对应系数一平面波。令 \(\mathcal F_*\) 是 doubled-holomorphic current residual 加 Ward border 与刚性 gauge 的完整固定图映射。选定同一套输入/输出权

\[
\mathcal E_*^{\rm in}
=\mathcal E_{\tau_i,s_i,\gamma_i},\qquad
\mathcal Y_*^{\rm out}
=\mathcal E_{\tau_o,s_o,\gamma_o},
\tag{7.1}
\]

以及候选专属增长型

\[
G_\ell=e^{\alpha\ell}\langle\ell\rangle^r(\ell!)^\gamma.
\tag{7.2}
\]

### 7.1 九条件充分定理

如果以下九组条件全部有解析或可验证证书，则且仅在此后，该候选的验证线可 reopen：

1. **doubled-holomorphic \(4\times4\) complex-tube Gramian。** 在同一 Schwarz-invariant tube \(\mathcal T_\sigma\) 上，几何图、平方根支和 paired symbols 全纯；对 \(|\xi|\ge N\)，
   \[
   |\det_{\mathbb C}\mathscr B_*(z,\xi)|\ge g_*>0,
   \qquad \|\mathscr B_*(z,\xi)\|_F\le B_*.
   \tag{7.3}
   \]
   单个 scalar minor 不得替代 (7.3)。
2. **候选专属高逆与增长型。** 完整 variable-action 高块存在双侧近似逆 \(B_h:\mathcal Y_h^{\rm out}\to\mathcal E_h^{\rm in}\)，逐模增长由 (7.2) 显式控制，并注明是 exponential、factorial 或其他类型。
3. **同尺度一、二阶导数。** \(D\mathcal F_*\)、\(D^2\mathcal F_*\) 在 (7.1) 的同一权约定下有界；若 \(\gamma>0\)，必须验证 (6.10)--(6.11) 型损失，不能只给 analytic-strip 常数。
4. **low-high/high-low。** \(L_{lh},L_{hl}\) 和 \(D^2_{lh}\mathcal F_*,D^2_{hl}\mathcal F_*\) 全部有界，且包含 \(\pm\xi\) paired remainder。
5. **两侧 inverse defects。**
   \[
   \|I-B_hL_{hh}\|\le\varepsilon_L,\qquad
   \|I-L_{hh}B_h\|\le\varepsilon_R,\qquad
   \max(\varepsilon_L,\varepsilon_R)<1.
   \tag{7.4}
   \]
6. **有限 bordered Schur correction。** 消去高块后，包含 Ward 列、translation/rotation gauge 行和所有低模参数的
   \[
   S_N=
   \begin{pmatrix}L_{ll}&E_l\\ \ell_l&0\end{pmatrix}
   -\begin{pmatrix}L_{lh}\\ \ell_h\end{pmatrix}
   L_{hh}^{-1}
   \begin{pmatrix}L_{hl}&E_h\end{pmatrix}
   \tag{7.5}
   \]
   有认证逆；维数和每条 border/gauge 必须逐项冻结。
7. **same-endpoint \(Z_1(r)\)。** 完整近似逆 \(B\) 满足
   \[
   Z_1(r)=
   \sup_{\|h\|_{\mathcal E^{\rm in}}\le r}
   \|B[D\mathcal F_*(X_*+h)-D\mathcal F_*(X_*)]\|
   _{\mathcal E^{\rm in}\to\mathcal E^{\rm in}}<\infty,
   \tag{7.6}
   \]
   并与 residual/inverse constants 给出严格负的 radii polynomial；不得移动 endpoint 后仍称 same-endpoint。
8. **几何与物理 margins。** 整个认证球内同时有
   \[
   |q_j|\ge q_0,\quad J_j\ge J_0,\quad
   \operatorname{sep}(\Gamma_-,\Gamma_+)\ge s_0,\quad
   \operatorname{dist}(\operatorname{supp}f,\Gamma_-)\ge h_0,
   \tag{7.7}
   \]
   保持 embedded、strict nesting、connected exterior、source hiding，并满足
   \[
   kW_d(D_+)\ge\pi+w_0,\qquad w_0>0.
   \tag{7.8}
   \]
9. **系数一与余项闭合。** source-core compiler、hidden-source gauge quotient、doubled real slice、Sommerfeld 条件以及全部一、二阶余项在同一认证球中闭合；有限 residual 只能进入 radii polynomial，不能冒充根。

在 1--9 下，冻结的 ROUND021 abstract bordered radii-polynomial theorem 给出认证球内的精确局部根，并保持 (7.7)--(7.8)。因此上面是一个严格的

\[
\boxed{\texttt{CANDIDATE\_SPECIFIC\_REOPEN\_CONDITION\_PROVED}}
\tag{7.9}
\]

型**条件定理**；没有任何现有候选被证明满足它。

### 7.2 同心阶乘缺陷：退化率与一般不变量

精确 (6.6) 同时使用

\[
\text{共同球谐基}
+\text{角动量严格守恒}
+\text{同心 phase alignment}
+\text{逐模 Hankel--Wronskian 小量}.
\tag{7.10}
\]

若一个固定非同心候选不仅满足 (7.3)，还同时满足第 7.1 节条件 2--5，并另证其完整 variable-action 高逆的增长型为 exponential，则该证书才说明逆不被迫落到同心 \(b_\ell^{-1}\) 的精确 \((\ell!)^2\) 率。单独的 symbol determinant gap 既不构造双侧算子逆，也不控制 remainder/condition number。因此：

\[
\boxed{
\begin{array}{l}
\text{精确 }(M!)^2(4/y^2)^M\text{ 率是同心分离变量/相位对齐的退化机制；}\\
\text{跨分离边界的相位信息只存在于 smoothing/global 层是一般事实；}\\
\text{是否每个真实 coefficient-one collision 仍重现等价 factorial loss，未证。}
\end{array}}
\tag{7.11}
\]

这里 `A_DEGENERACY_OF_THE_CONCENTRIC_CALIBRATION` 是对**已算出的精确率和机制**的分类，不是“已经存在一个逃离该退化的物理根”。在某个实际候选上证明 (7.3)--(7.6) 的增长型以前，不能据此重启搜索；本轮没有执行任何 search。

## 8. 七项 countertest battery

| 反测 | 对拟议物理蕴含的精确结果 |
|---|---|
| 1. exact non-plane-wave spherical double-zero calibration | **纯 W3-to-root 蕴含失败。** exact PDE 双零根与 current-\(W_3\) 坏序列共存；\(\mathcal P_n\) 又不是 collision tangent。不是 coefficient-one 反例。 |
| 2. hypothetical physical collision 的 translation orbit | \(h_{j,v}=v\cdot\nu_j\)，保持 \(d\) 的旋转至多再给一维；球上仅 \(\ell=1\)。不提供任意 \(P_M\) 或 \(H_{\min}\)。 |
| 3. exact rank-two thin-torus nodal model | analytic shell、N2、\(q\)-regular 与非平凡相位结构相容；没有 configuration-independent sign contradiction。不是散射反例。 |
| 4. generalized-incidence double-zero fields | generalized source/Herglotz 可产生双零场；把它替换成 coefficient-one atom 是额外物理箭头，不能由 mapping regularity 推出。 |
| 5. abstract isolated root with unbounded \(D^2\) | 如 \(f(t)=t+|t|^{3/2}\) 在 \(0\) 有孤立根、为 \(C^1\) 但非 local \(C^{1,1}\)。它只反驳纯 functional implication，不冒充 PDE 模型。 |
| 6. half-wavelength width theorem | 只在 \(kW_d(D_1\cup D_2)\le\pi\) 时给唯一性；strict-nested 不同 pair 仅被迫满足 \(kW_d(D_+)>\pi\)。 |
| 7. ROUND013 N2 normal form | \(E_k=\operatorname{span}_{\mathbb C}\{U,\overline U\}\) 与第二 distributional generator \(\delta_{-d}+\psi_{\rm sm}\) 相容；\(\delta_{-d}\) 不是第二物理 collision atom，也没有局部 sign separator。 |

通过 abstract countertest 不是物理证明；第 1、3、4 项只承担 PDE-compatible 中间机制审查。全部七项共同支持：\(H_{\min}\)、(1.4) 或 (5.10) 必须另证。

## 9. 原始文献边界

### 9.1 Ikehata：positive supersolution / size restriction

`PRIMARY_SOURCE =` Masaru Ikehata, [*On uniqueness in the inverse obstacle problem via the positive supersolutions of the Helmholtz equation*](https://arxiv.org/abs/1912.05139), Theorem 1.2 and Corollary 1.1.  
`EXACT_HYPOTHESES =` 维数 \(2,3\)；有界 \(C^2\) sound-soft obstacle、连通外部；同一固定平面波、\(k,d\)；存在包含障碍物的已知连通开集 \(\Omega\) 及 \(v\in C^2(\Omega;\mathbb R)\)，\(v>0\)，满足 \(\Delta v+k_0^2v\le0\) 与 \(k\le k_0\)。有界情形由首 Dirichlet 本征值给相应尺寸条件。  
`ROUND024_CLAIM =` 对任意光滑 obstacle 的一般物理 phase crossing 或终端唯一性。  
`DOES_PRIOR_IMPLY_CLAIM =` **NO.**  
`FIRST_FAILED_HYPOTHESIS =` ROUND024 没有统一 positive-supersolution 域或 \(k^2\le\lambda_1(\Omega)\) 限制。  
`NEW_REMAINDER =` 超出该 size/supersolution regime 的光滑障碍物及可含 \(k^2\) 壳层 Dirichlet 本征场的 strict-nested 情形。

### 9.2 Stefanov--Uhlmann：fixed-energy fixed-angle local uniqueness

`PRIMARY_SOURCE =` Plamen Stefanov and Gunther Uhlmann, [*Local Uniqueness for the Fixed Energy Fixed Angle Inverse Problem in Obstacle Scattering*](https://www.math.purdue.edu/~stefanov/publications/obst.pdf), Theorem 1.  
`EXACT_HYPOTHESES =` \(C^2\) obstacles、连通外部、固定 \(k,d\)；存在共同 sandwich \(O_-\subset O_j\subset O_+\)，并有 \(\operatorname{Vol}(O_+\setminus O_-)<\omega_nk^{-n}\)。其推论是给定 obstacle 附近充分小 normal perturbations 的局部唯一性。  
`ROUND024_CLAIM =` 无接近性/小体积先验的一般 strict-nested 光滑碰撞排除。  
`DOES_PRIOR_IMPLY_CLAIM =` **NO.**  
`FIRST_FAILED_HYPOTHESIS =` 任意全局 pair 未必落在满足该体积阈值的共同 sandwich 内，也未假定为小 normal graph。  
`NEW_REMAINDER =` 大壳层和几何上相距很远的全局光滑 pair。

### 9.3 Alessandrini--Rondi：polyhedral uniqueness 及 corrigendum

`PRIMARY_SOURCE =` Giovanni Alessandrini and Luca Rondi, [*Determining a sound-soft polyhedral scatterer by a single far-field measurement*](https://arxiv.org/abs/math/0307004), Theorem 2.2；以及其 [corrigendum](https://arxiv.org/abs/math/0601406)。  
`EXACT_HYPOTHESES =` polyhedral scatterer 为紧集、外部连通，外边界由有限个开超平面 cells 的闭包组成；允许 polyhedra/cracks；固定单个 \(k,d\) 和完整远场。Corrigendum 修复原 nodal-domain 论证的缺口。  
`ROUND024_CLAIM =` 任意 \(C^\infty\) 或实解析弯曲 obstacle 的单波全局唯一性/phase crossing。  
`DOES_PRIOR_IMPLY_CLAIM =` **NO.**  
`FIRST_FAILED_HYPOTHESIS =` 一般光滑曲面没有有限 flat cells；承重的平面反射与 “no flat nodal point” 机制不可用。  
`NEW_REMAINDER =` 没有平面反射链的光滑/解析弯曲共同零面；corrigendum 不扩大几何类别。

### 9.4 Cauchy-data / Calderón Lagrangian theory

`PRIMARY_SOURCE =` Booß--Bavnbek, Lesch and Zhu, [*The Calderón projection: new definition and applications*](https://arxiv.org/abs/0803.4160)；二阶椭圆 trace-plane 版本可参照 Latushkin--Sukhtaiev, [*The Maslov Index and the Spectra of Second Order Elliptic Operators*](https://arxiv.org/abs/1610.09765)。  
`EXACT_HYPOTHESES =` 前者处理光滑紧致有边流形上的椭圆、形式自伴一阶算子，并在相应 weak inner UCP / invertible-double 框架中构造 Calderón/Cauchy Lagrangian 空间；后者在适当 Lipschitz/smooth 域和强椭圆二阶表达式上使用 \(H^{1/2}\times H^{-1/2}\) trace plane。  
`ROUND024_CLAIM =` 由 Cauchy-space 自伴/Lagrangian 性推出两个分离边界的点态 phase crossing，再推出完整 \(4\times4\) current block 奇异。  
`DOES_PRIOR_IMPLY_CLAIM =` **NO.**  
`FIRST_FAILED_HYPOTHESIS =` Lagrangian 性只给 (5.2)--(5.3) 的辛正交；没有规范 \(\Gamma_-\leftrightarrow\Gamma_+\) 局部识别、正乘子、共同 measure，也不含传播的 \(\pm\xi\) symbols。  
`NEW_REMAINDER =` (5.10) 的 exact cross-boundary real-pairing/locality 箭头，以及其后的完整 paired-symbol 条件 (5.8)--(5.9)。

这些结果分别覆盖 size-restricted、local、polyhedral 和 abstract Cauchy-data 范围；没有一项可提升为 ROUND024 的一般 \(C^\infty\) 终端目标。

## 10. 第五 agent 的两遍隔离 hostile audit

前四条作者报告先冻结，再启动第五位也是最后一位 AUDIT agent；没有第六位 agent，没有 seed search。冻结身份为

| 报告 | SHA-256 |
|---|---|
| `LOGIC_REPORT.md` | `5156c268a90ed67f90dbdd76f1a576ccda96b1380f16c66008a9bab7ecde6c63` |
| `COVARIANCE_REPORT.md` | `3888c049c5760c54ed69780cf2652f69223975078dd4208904dc10c0a63e15d6` |
| `SPHERICAL_REPORT.md` | `db31847134ab24b938ce0a863cc05e17522ece3ed6be739466321bbeeaf47ab8` |
| `GREEN_SCALE_REPORT.md` | `716aed0acd578137b4deba3bc71d683332211ef8bbd9aa92a2e2e68b7538ad9f` |
| `AUDIT_REPORT.md` | `6b2fbe9e0180d33da2235c62493e52de64d3fd68bf466ee5befedbd4e6b8a867` |

### 10.1 Pass A：数学、法向号与量词

Pass A 不审输出契约，只重新计算刚性群、形状二阶式、\(b_n\ne0\)、球壳两条证明、完整 \(4\times4\) 防火墙、W3 负号和双阶乘常数。其独立结果是：

| 检查项 | 裁决 |
|---|---|
| 内边界法向、curvature、moving normal、acceleration | PASS |
| \(G_d=\mathbb R^3\rtimes SO(2)_d\) 与 orbit \(3/4\) 维 | PASS，明确固定数值远场纤维可更小 |
| \(\mathcal P_n\notin\ker D\mathcal F\) | PASS，Rayleigh/Poincaré 证书 |
| 球壳全模态与第二条自伴 Cauchy transfer 证明 | PASS |
| principal \(2\times2\) 对完整 \(4\times4\) 的作用域 | PASS |
| \(\kappa_M^{\rm cur}\) 负号及 \(8/(\pi xy^2)\) | PASS |
| W3 到物理无根 | 仅无条件 transfer rule 被否决；终端命题未反驳 |

Pass A 要求并已在本稿修复：physical root 的“孤立”只可在模 \(G_d\) 后使用；\(H_{\min}\) 只称本范数路线的最小充分包；同心 exact modal rate 与 all-geometry lower bound 分层。

### 10.2 Pass B：从零开始的契约、文献与越权审计

Pass B 不以 Pass A 的裁决为前提，独立逐项检查 anti-early-return、七项 countertest、四组文献六字段、R0 九条件、状态枚举、Pair/search 禁令与输出文件。其结果是：

| 检查项 | 裁决 |
|---|---|
| 前四 agent 互盲及总数不超过五 | PASS |
| anti-early-return 十二项数学内容 | PASS after audit integration |
| countertest battery 1--7 | PASS |
| primary literature 的 exact hypotheses/failed hypothesis | PASS |
| R0 九条件 | PASS，仍只是充分条件定理 |
| no numerical seed search / no Pair request | PASS |
| 状态 | 推荐 `W3_PHYSICAL_TRANSFER_REFUTED`，必须限定为推理规则 |

Pass B 要求并已在本稿修复：单独的 symbol gap 不得冒充 variable-action 双侧高逆；只有同时满足 R0 条件 2--5 且另证 exponential growth 才能排除同心 exact factorial rate。两遍共同终审为

\[
\boxed{\texttt{AUDIT\_FINAL = PASS\_AFTER\_REQUIRED\_REPAIRS}.}
\tag{10.1}
\]

## 11. Anti-early-return、冻结结论与未决箭头

### 11.1 十二项门控

| 必做项 | 承载结论 |
|---|---|
| mapping regularity 与 root nonexistence 分离 | §0.3、(0.1) |
| \(H\) 的形式化与反机制 | §§1.1--1.3 |
| fixed-\(k,d\) covariance compiler | §§2.1--2.3 |
| \(\mathcal P_1,\mathcal P_M\) actual tangent 判决 | §2.5：NO |
| spherical all-mode theorem | §4：PROVED |
| general Green/locality attempt | §5：OPEN at (5.10) |
| exact \((M!)^2\) equivalent | §6.2 |
| analytic/factorial scales | §§6.3--6.4 |
| candidate-specific reopen condition | §7：九条件充分定理 |
| two fresh hostile audits | §10 |
| no numerical seed search | PASS |
| no Pair request | PASS；`pair_required=false` |

### 11.2 第一假式

本轮第一条被精确反驳的升级是

\[
\boxed{
\mathcal F(X_*)=0
\Longrightarrow
\mathcal P_n\text{ 满足完整双边界线性化碰撞方程，因而是 actual collision tangent}.}
\tag{11.1-FALSE}
\]

在标定上

\[
(DI[\mathcal P_n])_n=\frac{c^2yb_n}{x}P_n\ne0
\qquad(n\ge1),
\]

故 (11.1) 为假。由此被否决的是无条件 W3 transfer rule，而不是系数一终端存在/不存在命题。

### 11.3 三条方法级子箭头与唯一项目级箭头

本轮隔离出三条方法级子箭头：

1. **W3 tangent-access：** coefficient-one collision \(\Rightarrow H_{\min}\) 的实际高模可积 \(2\)-jets，或 (1.4) 的 acceleration-annihilating Green scalar；
2. **general phase locality：** (5.10) 的规范跨边界 real pairing，继而是 (5.8)--(5.9) 的完整 paired block；
3. **candidate inverse growth：** 一个固定非同心候选满足 §7 的全部九条件。

它们都不得取代冻结的唯一项目级第一未证箭头：

> **ROUND013 equation `(18.2-UNDECIDED)`.** 对固定 \(k,d\)，决定是否存在或不存在一个 symmetry-neutral、strict-nested、embedded smooth/analytic、connected-exterior pair，使同一个 coefficient-one true-plane-wave total field（散射部分 classical outgoing）在两张边界上精确为零；在 N2 slice 中还须认证壳层复 Dirichlet 重数恰为二。

### 11.4 最终冻结裁决

\[
\boxed{
\begin{gathered}
\texttt{SPHERICAL\_ALLMODE\_PHASE\_CROSSING = PROVED},\\
\texttt{GENERAL\_PHASE\_CROSSING = OPEN\_AT\_TYPED\_LOCALITY/FULL\_BLOCK},\\
\texttt{ROUND023\_P_N\_ACTUAL\_TANGENT = NO},\\
\texttt{GENERAL\_NONRIGID\_TANGENT\_ACCESS = OPEN},\\
\texttt{W3\_PHYSICAL\_TRANSFER\_RULE = REFUTED},\\
\texttt{FACTORIAL\_COEFFICIENT\_ORDER\_LOSS = TWO},\\
\texttt{TERMINAL\_TARGET = NOT\_RESOLVED},\\
\texttt{PAIR\_REQUIRED = false}.
\end{gathered}}
\tag{11.2}
\]

下一步不是搜索：先证明或反驳 (5.10) 及完整 paired-symbol 箭头；另一条合法路线是对一个已固定非同心候选先给出 §7 的全部解析证书。除非其中一条完成，不得把 ROUND013 `(18.2-UNDECIDED)` 改名或关闭。
