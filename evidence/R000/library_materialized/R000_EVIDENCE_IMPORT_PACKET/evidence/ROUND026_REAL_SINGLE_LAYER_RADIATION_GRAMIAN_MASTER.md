# ROUND026：系数一实单层势与辐射 Gramian 门

任务：ROUND026_COEFFICIENT_ONE_REAL_SINGLE_LAYER_AND_RADIATION_GRAMIAN_GATE  
日期：2026-08-29  
总判定：THEORY_CHECKPOINT_NOT_GOAL_COMPLETE

## 0. 结论先行与作用域

本轮没有证明终端唯一性，也没有构造系数严格为一的终端反例。它完成了四个可复核的编译器，并把唯一剩余困难重新压回冻结的 ROUND013 式 (18.2-UNDECIDED)，没有创造第二条项目级箭头。

1. REAL-RANGE-026 成立，而且有直接远场证明和独立的实化 Calderón 证明。
2. 物理 Neumann 数据 \(q=q_R+iq_I\) 的完整实辐射 Gramian 为
   \[
   R_\Gamma(q)=\frac{k}{2}
   \begin{pmatrix}
   a_0+\Re c_0&\Im c_0\\
   \Im c_0&a_0-\Re c_0
   \end{pmatrix},
   \quad
   a_0=\|A\|_2^2,\quad c_0=\langle A,CA\rangle .
   \]
   因而
   \[
   \operatorname{spec}R_\Gamma(q)
   =\left\{\frac{k}{2}(a_0-|c_0|),\frac{k}{2}(a_0+|c_0|)\right\},
   \qquad
   \det R_\Gamma(q)=\frac{k^2}{4}\Delta_A .
   \]
3. 实单层值域是闭的；其可解性精确等价于一次实椭圆求解、一次有限维校正和一次光滑商空间兼容。
4. 秩一分支仍开放在双边界的系数一交叉自洽条件 CO1-CROSS-026；固定原子加光滑尾可以精确制造两个嵌套正则结点面，却不自动制造物理系数一碰撞。
5. 秩二分支与正辐射缺陷在 PDE 层面相容；频率穿越 Gramian 在秩一和秩二两支都正定，不能用来迫使辐射 Gramian 退化。

分支判定冻结为
\[
\boxed{\text{R1}=
\texttt{N2\_RANK\_ONE\_OPEN\_AT\_DOUBLE\_REAL\_RANGE\_SELFCONSISTENCY}}
\]
和
\[
\boxed{\text{R2}=
\texttt{N2\_RANK\_TWO\_PDE\_COMPATIBLE\_AT\_POSITIVE\_RADIATION\_DEFECT}}.
\]

以下所有 Herglotz 分布入射只用于检验和机制，不替代终端命题中的系数一平面波。

## 1. 字节账本、继承范围与符号

### 1.1 授权文件及 SHA-256

| 文件 | SHA-256 |
|---|---|
| ROUND025_CANONICAL_CROSS_RESIDUE_HERGLOTZ_N2_MASTER.md | b758e0b7cc38da5b65f048f0be3640aa81c1063411356bf69245e9ff48c91776 |
| ROUND025_STATE.json | 45c2b77c512f99441fffbd43f01f904f458d9ff5b476a78db57db12b3633125f |
| ROUND013_MINIMAL_MULTIPLICITY_MASTER_CN.md | 17b3c1af34c7241fb18dc9499ef45dd3c4eaa2d8e0c23bf548ced991cb9639a8 |
| ROUND012_ASSIMILATED_TERMINAL_MASTER_CN.md | 00ccbe04d40ca0ce3f772fd4e3f01e5f9cf98b0e3498cbf249f3aff9c52a355a |
| one-plane-wave-half-wavelength-slab(1).pdf | 2a6d63da6f328b68227a3507a2f17cfcaaca5ae090ffd98fbfd7e358295bc7e8 |
| ROUND026 task attachment 粘贴的文本 (1)(5).txt | e65e32f4caa00d6ff5f60899e1428de5aec56be23047456afff394b31beec1a1 |

冻结继承：N2 中
\[
E_{\mathbb C}=\operatorname{span}_{\mathbb C}\{U,\overline U\},\qquad
E_{\mathbb R}=\operatorname{span}_{\mathbb R}\{\Re U,\Im U\},
\]
两个障碍法向迹映射均单射，\(Z=\{d\}\)，且碰撞核为
\[
K=\operatorname{span}_{\mathbb C}
\left\{\delta_d,\ \delta_{-d}-\frac{ik}{2\pi}CA\right\}.
\]
光滑尾不可删。规范特征 \(J=A_+T_+=A_-T_-\)，且
\[
JT=-4\pi F|_K .
\]
在 N2 中 \(\operatorname{rank}J\in\{1,2\}\)；秩一等价于 \(CA=e^{i\beta}A\)，秩二等价于
\[
\Delta_A=\|A\|^4-|\langle A,CA\rangle|^2>0.
\]
ROUND013 式 (18.2-UNDECIDED) 仍是唯一项目级未证箭头。

四份先行内部报告在互盲条件下冻结，其 SHA-256 为：

| 报告 | SHA-256 |
|---|---|
| REALRANGE | f8fb6981acc8c52286911ca816866d7d2324b578c145fa50a95c55f6ec733bc7 |
| GRAMIAN | 451830748038791e1c4fb3b7ed1137a4ceafc3a3b6ffd1a0f44ec0b801aee13b |
| ATOMTAIL | b1569ac77e5f21c35c4a6bb7b050f67f70de2db7ce62b5dc6a2d2e8015647b28 |
| N2PHYS | d1241537676a9e44b58b3c32655703f4316ca5a97c808b085e630a8b2ce095ef |

### 1.2 空间、配对和基本解

设 \(\Gamma=\partial D\) 是有限个互不相交的闭 \(C^\infty\) 曲面之并，物理外域连通。置
\[
X_\Gamma=H^{-1/2}(\Gamma;\mathbb R),\qquad
Y_\Gamma=H^{1/2}(\Gamma;\mathbb R),
\]
并以 \(X_\Gamma^{\mathbb C}\)、\(Y_\Gamma^{\mathbb C}\) 表示复化。实密度指 \(\rho=\overline\rho\in X_\Gamma^{\mathbb C}\)，它不同于角变量上的分布入射；特别地 \(\delta_d\in\mathcal D'(\mathbb S^2)\) 而不在 \(L^2(\mathbb S^2)\)。

取外向基本解
\[
\Phi_k^+(x,y)=\frac{e^{ik|x-y|}}{4\pi|x-y|},
\]
并定义
\[
(S_\Gamma\rho)(x)=\int_\Gamma\Phi_k^+(x,y)\rho(y)\,dS_y,
\qquad
V_\Gamma=\gamma S_\Gamma:
H^{-1/2}(\Gamma)\to H^{1/2}(\Gamma),
\]
\[
(A_\Gamma\rho)(\theta)=
\int_\Gamma e^{-ik\theta\cdot x}\rho(x)\,dS_x,
\qquad
A_\Gamma:H^{-1/2}(\Gamma)\to C^\infty(\mathbb S^2).
\]
法向 \(\nu\) 总是从障碍指向它的物理外域。跳跃约定为
\[
\partial_\nu^{\mathrm{ext}}S_\Gamma\rho-
\partial_\nu^{\mathrm{int}}S_\Gamma\rho=-\rho .
\]

边界配对用实 Sobolev 对偶
\({}_{X_\Gamma}\langle\rho,f\rangle_{Y_\Gamma}\)。球面上的复配对固定为第一槽线性：
\[
\langle f,g\rangle=\int_{\mathbb S^2}f(\theta)\overline{g(\theta)}\,dS_\theta,
\qquad
(f,g)_{\mathbb R}=\Re\langle f,g\rangle .
\]
反酉算子为
\[
(Cf)(\theta)=\overline{f(-\theta)},\qquad C^2=I,\qquad
C(\lambda f)=\overline\lambda\,Cf.
\]
直接换元给出
\[
C(A_\Gamma\rho)=A_\Gamma\overline\rho.
\]
所以实密度的特征是 \(C\)-实的。

## 2. Phase 0：FF1 与物理单层恒等式

令
\[
U=p_d+u^s,\qquad p_d(x)=e^{ikd\cdot x},\qquad
q=\partial_\nu U|_\Gamma,
\]
其中 \(U|_\Gamma=0\)。外域 Green 表示为
\[
u^s=-S_\Gamma q.
\]
由于
\[
S_\Gamma\rho(x)=\frac{e^{ik|x|}}{|x|}
\left(\frac{1}{4\pi}A_\Gamma\rho(\widehat x)+O(|x|^{-1})\right),
\]
严格的 FF1 归一化是
\[
\boxed{A_\Gamma q=-4\pi A.}
\]
取单层连续迹并用 \(u^s|_\Gamma=-p_d|_\Gamma\)，得到
\[
\boxed{V_\Gamma q=p_d|_\Gamma.}
\]
这不是在内 Dirichlet 共振处求逆。事实上跳跃式和
\(\partial_\nu^{\rm ext}S_\Gamma q=-\partial_\nu u^s\) 给出
\[
\partial_\nu^{\rm int}S_\Gamma q
=-\partial_\nu u^s+q=\partial_\nu p_d.
\]
于是 \(S_\Gamma q-p_d\) 在内侧同时具有零 Dirichlet 与零 Neumann 数据；Cauchy 唯一性给出更强的分片恒等式
\[
S_\Gamma q=p_d\quad\text{在 }D,\qquad
S_\Gamma q=-u^s\quad\text{在物理外域}.
\]

## 3. T0：共同平移的相位规范

将障碍共同平移 \(a\in\mathbb R^3\)。为保持入射波系数严格为一，定义
\[
U_a(x)=e^{ikd\cdot a}U(x-a),\qquad
u_a^s(x)=e^{ikd\cdot a}u^s(x-a).
\]
则
\[
q_a(y+a)=e^{ikd\cdot a}q(y)
\]
且远场满足
\[
\boxed{
A_a(\widehat x,d)=e^{ik(d-\widehat x)\cdot a}A(\widehat x,d).}
\]
由反酉性
\[
CA_a(\widehat x,d)
=e^{-ik(d+\widehat x)\cdot a}CA(\widehat x,d).
\]
故若 \(CA=e^{i\beta}A\)，则
\[
\boxed{CA_a=e^{i\beta-2ikd\cdot a}A_a.}
\]
选取 \(2kd\cdot a=\beta\pmod{2\pi}\)，可把秩一规范化为 \(CA_a=A_a\)。该共同平移保持 \(k,d\)、系数一入射、正则性、严格嵌套、外域连通性和壳层重数。

若 \(\beta_a=\beta-2kd\cdot a\)，则拉回原边界后
\[
e^{i\beta_a/2}q_a(\cdot+a)=e^{i\beta/2}q,\qquad
e^{i\beta_a/2}p_d(\cdot+a)=e^{i\beta/2}p_d .
\]
因此实值域方程完全协变；把 \(\beta\) 换成 \(\beta+2\pi\) 只把两边同时乘以 \(-1\)。

另外，令 \(c_0=\langle A,CA\rangle\)，则
\[
c_{0,a}=e^{2ikd\cdot a}c_0,\qquad |c_{0,a}|=|c_0|,
\]
所以 Gramian 的谱与秩对该规范不变。

## 4. R0：REAL-RANGE-026 的两个证明

要证的精确命题是
\[
\boxed{
CA=e^{i\beta}A
\quad\Longleftrightarrow\quad
e^{i\beta/2}p_d|_\Gamma
\in V_\Gamma\bigl(H^{-1/2}(\Gamma;\mathbb R)\bigr).}
\tag{RR-026}
\]

### 4.1 第一证明：物理迹、远场特征与 Rellich

写
\[
q_\beta=e^{i\beta/2}q=a_\beta+i b_\beta,
\qquad a_\beta,b_\beta\in X_\Gamma .
\]
利用 FF1、\(C(A_\Gamma\rho)=A_\Gamma\overline\rho\) 和第一槽线性约定，
\[
A_\Gamma q_\beta=-4\pi e^{i\beta/2}A,\qquad
A_\Gamma\overline{q_\beta}=-4\pi e^{-i\beta/2}CA.
\]
因此
\[
\boxed{
A_\Gamma b_\beta
=-2\pi i\,e^{-i\beta/2}
\left(CA-e^{i\beta}A\right).}
\tag{4.1}
\]

若 \(CA=e^{i\beta}A\)，则 \(A_\Gamma b_\beta=0\)。外向单层
\(S_\Gamma b_\beta\) 的远场为零；外域连通和 Rellich 定理给出其在外域恒零，故 \(V_\Gamma b_\beta=0\)。又
\[
V_\Gamma q_\beta=e^{i\beta/2}p_d|_\Gamma,
\]
所以
\[
V_\Gamma a_\beta=e^{i\beta/2}p_d|_\Gamma
\]
且 \(a_\beta\) 为实密度。

反之，若存在实 \(a\in X_\Gamma\) 使
\[
V_\Gamma a=e^{i\beta/2}p_d|_\Gamma,
\]
则 \(S_\Gamma(q_\beta-a)\) 是零外域 Dirichlet 数据的外向解，因而在外域为零。于是
\[
A_\Gamma q_\beta=A_\Gamma a.
\]
右侧因 \(a\) 实而 \(C\)-实。对上式施加 \(C\)，再代入 FF1，得
\[
-4\pi e^{-i\beta/2}CA=-4\pi e^{i\beta/2}A,
\]
即 \(CA=e^{i\beta}A\)。

### 4.2 第二证明：独立的实化 Calderón 系统

设
\[
\mathcal N_D^{\mathbb R}
=\{\partial_\nu\phi|_\Gamma:
\phi\in H_0^1(D;\mathbb R),\
(\Delta+k^2)\phi=0\text{ in }D\}.
\]
单层跳跃、外域唯一性和内域 Green 表示共同给出
\[
\ker_{X_\Gamma^{\mathbb C}}V_\Gamma
=\mathcal N_D^{\mathbb R}\oplus i\mathcal N_D^{\mathbb R}.
\tag{4.2}
\]
把 \(V_\Gamma=\mathcal C_\Gamma+i\mathcal S_\Gamma\) 限制在实密度上，其实化为
\[
\mathbb V_\Gamma=
\begin{pmatrix}
\mathcal C_\Gamma&-\mathcal S_\Gamma\\
\mathcal S_\Gamma& \mathcal C_\Gamma
\end{pmatrix}.
\]
式 (4.2) 等价于
\[
\ker\mathbb V_\Gamma
=\mathcal N_D^{\mathbb R}\times\mathcal N_D^{\mathbb R}.
\tag{4.3}
\]
置
\[
c_\beta=\cos(kd\cdot x+\beta/2)|_\Gamma,\qquad
s_\beta=\sin(kd\cdot x+\beta/2)|_\Gamma .
\]
物理解满足
\[
\mathbb V_\Gamma(a_\beta,b_\beta)=(c_\beta,s_\beta).
\]
实值域命题要求存在 \(a\in X_\Gamma\) 使
\[
\mathbb V_\Gamma(a,0)=(c_\beta,s_\beta).
\]
两式相减，并用 (4.3)，可知这等价于
\[
b_\beta\in\mathcal N_D^{\mathbb R}.
\]
该条件又等价于 \(A_\Gamma b_\beta=0\)，再由 (4.1) 等价于
\(CA=e^{i\beta}A\)。此证明通过完整的实化核完成，不以第一证明中的远场比较式作为决定步骤。

### 4.3 严格嵌套的同时版本

若 \(D_-\Subset D_+\) 是系数一碰撞，两个边界具有相同非零远场 \(A\)，则
\[
V_jq_j=p_d|_{\Gamma_j},\qquad
A_jq_j=-4\pi A,\qquad j\in\{-,+\}.
\]
分别应用 (RR-026) 得
\[
CA=e^{i\beta}A
\Longleftrightarrow
\begin{cases}
e^{i\beta/2}p_d|_{\Gamma_-}\in V_-(X_{\Gamma_-}),\\
e^{i\beta/2}p_d|_{\Gamma_+}\in V_+(X_{\Gamma_+}).
\end{cases}
\tag{4.4}
\]
若两边最初给出相位 \(\beta_-\)、\(\beta_+\)，则
\(e^{i\beta_-}A=e^{i\beta_+}A\)。因 \(A\ne0\)，二者模 \(2\pi\) 相同。相同的平方根提升给出
\[
q_{\beta,j}=a_j+ib_j,\qquad
V_ja_j=e^{i\beta/2}p_d|_{\Gamma_j},\qquad
V_jb_j=0.
\tag{4.5}
\]
这只是秩一在两墙上的等价表述，不解决 ROUND013 (18.2)。

## 5. G0：完整辐射 Gramian

### 5.1 实密度辐射恒等式

对实密度 \(\rho\in X_\Gamma\)，
\[
\Im\Phi_k^+(x,y)
=\frac{\sin(k|x-y|)}{4\pi|x-y|}
=\frac{k}{4\pi}j_0(k|x-y|),
\]
而
\[
\int_{\mathbb S^2}e^{-ik\theta\cdot(x-y)}\,dS_\theta
=4\pi j_0(k|x-y|).
\]
先对光滑实密度逐项积分，再用 Sobolev 对偶连续延拓，得到
\[
\boxed{
{}_{X_\Gamma}\langle\rho,\Im(V_\Gamma)\rho\rangle_{Y_\Gamma}
=\frac{k}{16\pi^2}
\|A_\Gamma\rho\|_{L^2(\mathbb S^2)}^2\ge0.}
\tag{5.1}
\]
实极化进一步给出
\[
{}_{X_\Gamma}\langle\rho,\Im(V_\Gamma)\sigma\rangle_{Y_\Gamma}
=\frac{k}{16\pi^2}
\langle A_\Gamma\rho,A_\Gamma\sigma\rangle .
\tag{5.2}
\]
式 (5.2) 的右侧为实数：两个特征都被 \(C\) 固定，换元
\(\theta\mapsto-\theta\) 即得其等于自身共轭。实密度假设是承重条件；这里没有把同一实二次型公式未经修改地用于任意复密度。

### 5.2 两列特征及全部常数

写
\[
q=q_R+iq_I,\qquad q_R,q_I\in X_\Gamma,\qquad B=CA.
\]
由 FF1 和反酉性
\[
\boxed{
X:=A_\Gamma q_R=-2\pi(A+B),\qquad
Y:=A_\Gamma q_I=2\pi i(A-B).}
\tag{5.3}
\]
置
\[
a_0=\|A\|_2^2=\|B\|_2^2,\qquad c_0=\langle A,B\rangle .
\]
按第一槽线性规则复核标量，得到
\[
\|X\|_2^2=8\pi^2(a_0+\Re c_0),\qquad
\|Y\|_2^2=8\pi^2(a_0-\Re c_0),
\]
\[
\langle X,Y\rangle
=(-2\pi)\overline{(2\pi i)}
\langle A+B,A-B\rangle
=8\pi^2\Im c_0.
\tag{5.4}
\]
特别是非对角元的符号为 \(+\Im c_0\)。

在有序实基 \((q_R,q_I)\) 中定义
\[
R_\Gamma(q)_{\mu\nu}
={}_{X_\Gamma}\langle q_\mu,\Im(V_\Gamma)q_\nu\rangle_{Y_\Gamma}.
\]
由 (5.2)–(5.4)，
\[
\boxed{
R_\Gamma(q)=\frac{k}{2}
\begin{pmatrix}
a_0+\Re c_0&\Im c_0\\
\Im c_0&a_0-\Re c_0
\end{pmatrix}.}
\tag{GRAM-026}
\]
矩阵的迹和行列式分别为 \(ka_0\) 和
\[
\boxed{
\det R_\Gamma(q)
=\frac{k^2}{4}(a_0^2-|c_0|^2)
=\frac{k^2}{4}\Delta_A.}
\tag{5.5}
\]
故
\[
\boxed{
\operatorname{spec}R_\Gamma(q)
=\left\{
\frac{k}{2}(a_0-|c_0|),
\frac{k}{2}(a_0+|c_0|)
\right\}.}
\tag{5.6}
\]

作为第二次独立相位检查，若 \(CA=e^{i\beta}A\)，第一槽线性给出
\[
c_0=\langle A,e^{i\beta}A\rangle=e^{-i\beta}a_0,
\]
而不是 \(e^{i\beta}a_0\)。代入 (GRAM-026) 后，其零特征方向正是
\(\Im(e^{i\beta/2}q)\)，与 (4.1) 一致。

### 5.3 相位最小化与 N2 秩

令
\[
b_\beta=\Im(e^{i\beta/2}q)
=\sin(\beta/2)q_R+\cos(\beta/2)q_I.
\]
其系数向量在单位圆上遍历。由 (5.1) 和最小特征值，
\[
\boxed{
\min_{\beta\in\mathbb R}
\|A_\Gamma b_\beta\|_2^2
=8\pi^2(a_0-|c_0|).}
\tag{5.7}
\]
又 \(a_0+|c_0|>0\)，所以
\[
\boxed{
\Delta_A
=\frac{a_0+|c_0|}{8\pi^2}
\min_\beta
\|A_\Gamma\Im(e^{i\beta/2}q)\|_2^2.}
\tag{5.8}
\]
结合冻结的 ROUND025 秩字典，
\[
\boxed{\operatorname{rank}J=1
\Longleftrightarrow R_\Gamma(q)\text{ 奇异},}
\]
\[
\boxed{\operatorname{rank}J=2
\Longleftrightarrow R_\Gamma(q)\text{ 正定}.}
\]
这是边界 PDE 重述，不是新的终端箭头。

## 6. F0：实 Fredholm 编译器

### 6.1 椭圆部分与光滑部分

在实密度上写
\[
V_\Gamma=\mathcal C_\Gamma+i\mathcal S_\Gamma,
\]
\[
(\mathcal C_\Gamma\rho)(x)
=\int_\Gamma\frac{\cos(k|x-y|)}{4\pi|x-y|}\rho(y)\,dS_y,
\]
\[
(\mathcal S_\Gamma\rho)(x)
=\int_\Gamma\frac{\sin(k|x-y|)}{4\pi|x-y|}\rho(y)\,dS_y.
\]
二者均在 \(H^{-1/2},H^{1/2}\) 实对偶下对称。局部展开
\[
\frac{\cos(kr)}{4\pi r}=\frac1{4\pi r}+O(r)
\]
给出
\[
\mathcal C_\Gamma\in\Psi^{-1}(\Gamma),\qquad
\boxed{\sigma_{-1}(\mathcal C_\Gamma)(x,\xi)
=\frac{1}{2|\xi|_{g_x}}>0.}
\]
因此
\[
\mathcal C_\Gamma:X_\Gamma\to Y_\Gamma
\]
是实对称、指标为零的椭圆 Fredholm 算子。令
\[
N_\Gamma=\ker\mathcal C_\Gamma.
\]
则 \(N_\Gamma\) 有限维，而且由对称性
\[
\operatorname{Ran}\mathcal C_\Gamma=N_\Gamma^\circ,
\]
\[
N_\Gamma^\circ
=\{f\in Y_\Gamma:
{}_{X_\Gamma}\langle n,f\rangle_{Y_\Gamma}=0
\ \forall n\in N_\Gamma\}.
\tag{6.1}
\]

另一方面
\[
\frac{\sin(kr)}{4\pi r}
=\frac{k}{4\pi}\sum_{m=0}^\infty
\frac{(-1)^m(k^2r^2)^m}{(2m+1)!}
\]
是 \(r^2\) 的解析函数，故
\[
\boxed{
\mathcal S_\Gamma\in\Psi^{-\infty}(\Gamma),\qquad
\mathcal S_\Gamma:H^s(\Gamma)\to H^t(\Gamma)
\quad\forall s,t.}
\]
式 (5.1) 证明它半正定。若 \(\Gamma\) 有有限多个分量，对角块具有同一主符号；不同分量之间相距正值，非对角块全为光滑核。因此上述结论在直和 Sobolev 空间上全部成立。

### 6.2 闭值域和精确参数化

任取 \(X_\Gamma\) 上一个等价实 Hilbert 内积并分解
\[
X_\Gamma=N_\Gamma\oplus X_{\Gamma,0},\qquad
X_{\Gamma,0}=N_\Gamma^{\perp_{X_\Gamma}}.
\]
由 (6.1)，限制
\[
\mathcal C_\Gamma|_{X_{\Gamma,0}}:
X_{\Gamma,0}\xrightarrow{\cong}N_\Gamma^\circ
\]
有有界逆。严格定型为
\[
\boxed{
G_\Gamma:N_\Gamma^\circ\subset Y_\Gamma
\longrightarrow
X_{\Gamma,0}\subset X_\Gamma.}
\tag{6.2}
\]
实密度映射
\[
L_\Gamma:X_\Gamma\to Y_\Gamma\oplus Y_\Gamma,\qquad
L_\Gamma\rho=(\mathcal C_\Gamma\rho,\mathcal S_\Gamma\rho)
\]
具有精确值域
\[
\boxed{
L_\Gamma(X_\Gamma)=
\{(c,\mathcal S_\Gamma G_\Gamma c+t):
c\in N_\Gamma^\circ,\ 
t\in\mathcal S_\Gamma(N_\Gamma)\}.}
\tag{6.3}
\]
基空间 \(N_\Gamma^\circ\) 闭，\(\mathcal S_\Gamma G_\Gamma\) 的图闭，而
\(\mathcal S_\Gamma(N_\Gamma)\) 有限维且闭；故
\[
\boxed{V_\Gamma(X_\Gamma)\text{ 在 }Y_\Gamma^{\mathbb C}\text{ 中闭}.}
\tag{6.4}
\]

### 6.3 一次求解、有限维校正、商空间兼容

实密度 \(a\) 解
\[
V_\Gamma a=c+is
\]
当且仅当
\[
c\in N_\Gamma^\circ,\qquad
\boxed{
s-\mathcal S_\Gamma G_\Gamma c
\in\mathcal S_\Gamma(N_\Gamma).}
\tag{FRED-026}
\]
其全体解先写成
\[
a=G_\Gamma c+n,\qquad n\in N_\Gamma,
\]
再由虚部方程选择有限维校正 \(n\)。对相位目标 \(c=c_\beta\)、\(s=s_\beta\)，这正是：

1. 在核补空间上求解一次实椭圆方程
   \(\mathcal C_\Gamma a_0=c_\beta\)；
2. 选择一次有限维校正 \(n\in N_\Gamma\)；
3. 检查一次光滑兼容
   \[
   [s_\beta-\mathcal S_\Gamma G_\Gamma c_\beta]=0
   \quad\text{于 }Y_\Gamma/\mathcal S_\Gamma(N_\Gamma).
   \]

题面中唯一的字面定型缺陷是把“\(G_\Gamma\) 在
\(N_\Gamma^\perp\) 上”同时当成 \(X_\Gamma\) 的正交补和
\(Y_\Gamma\) 的可解空间。正确对象分别是
\[
N_\Gamma^{\perp_{X_\Gamma}}\subset X_\Gamma,\qquad
N_\Gamma^\circ\subset Y_\Gamma.
\]
修正为 (6.2) 后，编译器无缺失余核。闭值域也不等于某个物理相位一定属于值域；后者仍需 (FRED-026) 的光滑商空间条件。

## 7. D0：双边界粘合与第一条实质缺口

设 \(D_-\Subset D_+\)，
\[
\Omega=D_+\setminus\overline{D_-}.
\]
障碍法向均指向各自物理外域；壳层外法向在 \(\Gamma_+\) 为
\(+\nu_+\)，在 \(\Gamma_-\) 为 \(-\nu_-\)。在秩一分支，取共同
\(\beta\) 并写
\[
e^{i\beta/2}q_j=a_j+ib_j,\qquad j\in\{-,+\},
\]
则 (4.5) 成立。

### 7.1 两个实壳层本征函数及因子二

定义
\[
\Phi_R=i e^{-i\beta/2}
\left(\overline U-e^{i\beta}U\right)
=2\Im(e^{i\beta/2}U),
\]
\[
\Psi_R=e^{i\beta/2}U+e^{-i\beta/2}\overline U
=2\Re(e^{i\beta/2}U).
\]
它们在两墙上均为零，并且严格地
\[
\boxed{
\partial_{\nu_j}\Phi_R=2b_j,\qquad
\partial_{\nu_j}\Psi_R=2a_j.}
\tag{7.1}
\]
因此题面要求的字面识别
\(b_j=\partial_{\nu_j}\Phi_R\) 少了因子 \(1/2\)；正确说法是
\[
b_j=\tfrac12\partial_{\nu_j}\Phi_R.
\]
由单层 Green 表示，
\[
S_jb_j=\frac12\Phi_R\text{ 在 }D_j,\qquad
S_jb_j=0\text{ 在 }D_j^{\,c}.
\tag{7.2}
\]

### 7.2 带全部法向符号的壳层表示

对壳层使用 Green 表示并代入壳层法向
\(-\nu_-\)、\(+\nu_+\)，得到
\[
\boxed{
\Phi_R=2(S_+b_+-S_-b_-)\quad\text{在 }\Omega,}
\tag{7.3}
\]
\[
\boxed{
\Psi_R=2(S_+a_+-S_-a_-)\quad\text{在 }\Omega.}
\tag{7.4}
\]
物理单层恒等式还给出
\[
S_ja_j=e^{i\beta/2}p_d-\frac{i}{2}\Phi_R
\quad\text{在 }D_j.
\tag{7.5}
\]
特别地，真实碰撞必满足两个非局部交叉迹：
\[
\gamma_{\Gamma_+}S_{\Gamma_-}a_-
=e^{i\beta/2}p_d|_{\Gamma_+},
\qquad
\gamma_{\Gamma_-}S_{\Gamma_+}a_+
=e^{i\beta/2}p_d|_{\Gamma_-}.
\tag{7.6}
\]

### 7.3 CO1-CROSS-026

从内墙实密度 \(a_-\) 构造
\[
U_{a_-}^{(\beta)}
=e^{i\beta/2}p_d-S_{\Gamma_-}a_-.
\]
它已是 \(D_-\) 对入射 \(e^{i\beta/2}p_d\) 的物理总场。它在
\(\Gamma_+\) 上也为零，当且仅当
\[
\boxed{
\mathcal C_{+-}(a_-):=
\gamma_{\Gamma_+}S_{\Gamma_-}a_-
-e^{i\beta/2}p_d|_{\Gamma_+}=0.}
\tag{CO1-CROSS-026}
\]
若成立，外域 Dirichlet 唯一性使同一场也成为外障碍的物理解；除去共同常相位后恢复原系数一入射。因此，在同时加入 N2 重数恰为二等冻结条件后，CO1-CROSS-026 正是原 ROUND013 (18.2) 的边界势表达，不是新箭头。

首条不能提升的实质推理是
\[
\boxed{
V_-a_-=e^{i\beta/2}p_d|_{\Gamma_-}
\ \not\Longrightarrow\
\gamma_{\Gamma_+}S_{\Gamma_-}a_-
=e^{i\beta/2}p_d|_{\Gamma_+}.}
\tag{7.7}
\]
左边是 \(\Gamma_-\) 上的对角迹，右边是到 \(\Gamma_+\) 的非对角光滑迹。齐次的 \(b\)-粘合只固定可延拓核方向，并不计算仿射的 \(a\)-势在另一墙上的值。

## 8. R1：七项系数一物理攻击

### 8.1 严格域单调性与本征值编号

设 \(r\) 是壳层 \(\Omega\) 上 \(k^2\) 所在的首个编号。N2 给出
\[
\lambda_r(\Omega)=\lambda_{r+1}(\Omega)=k^2,\qquad r\ge2,
\]
因为连通壳层的第一 Dirichlet 本征值简单。由
\(\Omega\subsetneq D_+\) 且差集含开集 \(D_-\)，严格域单调性给出
\[
\lambda_{r+1}(D_+)<k^2.
\]
秩一又要求 \(k^2\in\sigma_D(D_+)\)。若 \(p\) 是外域中
\(k^2\) 首次出现的编号，则
\[
\boxed{p\ge r+2\ge4.}
\tag{8.1}
\]
这是一条真实必要条件，却相容而非矛盾。不能把严格单调性应用于
\(D_-\mathbin{\dot\cup}\Omega=D_+\setminus\Gamma_-\)，因为删去的是本征函数本来就为零的超曲面而非开集；逐编号严格不等式在此不成立。

### 8.2 结点域数

\(\Phi_R\) 在 \(D_+\) 内含结点墙 \(\Gamma_-\)，故至少有壳层结点域及每个内分量中的结点域。Courant 只给由外本征值重数块末端编号控制的上界，与 (8.1) 相容。重数二不意味着每个本征函数恰有两个结点域；薄环面模型可有 \(2n\) 个结点域。

### 8.3 半波长宽度

冻结的等号版半波长定理用于严格嵌套并集 \(D_+\)。任何不同的碰撞必须满足
\[
\boxed{kW_d(D_+)>\pi.}
\tag{8.2}
\]
等号也被排除；共同平移不改变宽度。该定理在宽障碍区不给矛盾。

### 8.4 Green、Pohozaev 与辐射力

对任意实 Dirichlet 本征函数 \(v\) 于光滑域 \(G\)，平移和伸缩 Rellich 恒等式为
\[
\int_{\partial G}\nu_G(\partial_{\nu_G}v)^2\,dS=0,
\]
\[
\int_{\partial G}(x\cdot\nu_G)(\partial_{\nu_G}v)^2\,dS
=2k^2\int_Gv^2\,dx.
\]
对 \(\Phi_R,\Psi_R\) 在壳层使用 \(-\nu_-\)、\(+\nu_+\) 并代入 (7.1)，得到
\[
\int_{\Gamma_+}\nu_+b_+^2\,dS
-\int_{\Gamma_-}\nu_-b_-^2\,dS=0,
\]
\[
\int_{\Gamma_+}\nu_+a_+^2\,dS
-\int_{\Gamma_-}\nu_-a_-^2\,dS=0,
\tag{8.3}
\]
\[
\int_{\Gamma_+}(x\cdot\nu_+)b_+^2\,dS
-\int_{\Gamma_-}(x\cdot\nu_-)b_-^2\,dS
=\frac{k^2}{2}\int_\Omega\Phi_R^2\,dx,
\]
\[
\int_{\Gamma_+}(x\cdot\nu_+)a_+^2\,dS
-\int_{\Gamma_-}(x\cdot\nu_-)a_-^2\,dS
=\frac{k^2}{2}\int_\Omega\Psi_R^2\,dx.
\tag{8.4}
\]
这些式子有正确的壳层内边界负号，但没有产生同号矛盾。

复碰撞场的 Helmholtz 应力张量
\[
\mathbb T[U]=
\Re(\nabla U\otimes\nabla\overline U)
-\frac12\left(|\nabla U|^2-k^2|U|^2\right)I
\]
散度为零，故
\[
\boxed{
\int_{\Gamma_+}\nu_+|q_+|^2\,dS
=\int_{\Gamma_-}\nu_-|q_-|^2\,dS.}
\tag{8.5}
\]
这恰是 (8.3) 的两个实分量之和；共同远场使无穷远动量通量一致，仍无符号矛盾。

### 8.5 共同相位、连通外域与重数二

共同相位已由同一个非零 \(A\) 强制。平移可把它规范化为零，却同时移动两墙和全部迹，不能产生相对相位条件。外域连通性只在 Rellich 和外域唯一性处承重；它不等于单连通，也不排除实心环面。

\(\Phi_R,\Psi_R\) 实线性无关，否则 \(U\) 在连通物理域中具有固定常相位，与系数一平面波的无穷远行为矛盾。因此
\[
E_{k,\mathbb R}(\Omega)
=\operatorname{span}_{\mathbb R}\{\Phi_R,\Psi_R\}.
\]
在秩一中，可延拓外本征函数子空间恰为
\(\mathbb R\Phi_R\)，而 \(\Psi_R\) 是唯一互补实方向。这与重数恰二完全相容。

### 8.6 秩一判定

七项攻击只产生必要条件，没有系数一专属排除。反向而言，实外本征函数和齐次单层粘合也没有构造仿射物理场；还必须解 CO1-CROSS-026。因此
\[
\boxed{
\texttt{N2\_RANK\_ONE\_OPEN\_AT\_DOUBLE\_REAL\_RANGE\_SELFCONSISTENCY}.}
\]

## 9. A0：固定原子、强制光滑尾与结点反测试

### 9.1 精确的实整场

共同平移后取 \(CA=A\)。冻结的两个碰撞生成元是
\[
g_0=\delta_d,\qquad
g_1=\delta_{-d}-\frac{ik}{2\pi}A.
\]
秩一核向量及其 \(C\)-实倍数为
\[
h=g_1-g_0
=\delta_{-d}-\delta_d-\frac{ik}{2\pi}A,
\]
\[
g_A=\frac{i}{2}h
=\frac{i}{2}\delta_{-d}-\frac{i}{2}\delta_d+\frac{k}{4\pi}A.
\]
因 \(Ch=-h\) 而 \(Cg_A=g_A\)。其 Fourier–Herglotz 延拓为
\[
\boxed{
\Phi_A(x)
=\sin(kd\cdot x)
+\frac{k}{4\pi}\int_{\mathbb S^2}
e^{ik\theta\cdot x}A(\theta)\,dS_\theta.}
\tag{ATOM-TAIL-026}
\]
系数 \(k/(4\pi)\) 来自
\((i/2)(-ik/(2\pi))\)，不可改变。

由 \(Cg_A=g_A\)，\(\Phi_A\) 为实值。秩一时
\[
F_jg_0=A,\qquad F_jg_1=CA=A,
\]
故 \(F_jg_A=0\)。Rellich 唯一性使其散射场为零，因此
\[
\Phi_A|_{\Gamma_-}=\Phi_A|_{\Gamma_+}=0.
\]
它是两障碍共同的广义无散射入射场。

但物理入射标签是 \(\delta_d\)，其远场为非零 \(A\)；而
\[
g_A=-\frac{i}{2}\delta_d+\frac{i}{2}\delta_{-d}
+\frac{k}{4\pi}A
\]
还含第二个原子与强制光滑尾，远场为零。任何标量倍乘都不能删掉二者。因此 \(\Phi_A\) 绝不能替换终端命题中的
\(U=p_d+u^s\)。

### 9.2 已执行的精确固定原子反测试

令 \(\eta_{t,p}\) 是球面上以 \(p\) 为中心、积分为一的热核，并满足
\[
\eta_{t,-d}(\theta)=\eta_{t,d}(-\theta),\qquad
\eta_{t,\pm d}\to\delta_{\pm d}
\quad\text{于 }\mathcal D'(\mathbb S^2).
\]
定义
\[
\gamma_t=\frac{i}{2}(\eta_{t,-d}-\eta_{t,d}),\qquad
b_t=\frac{1}{4\pi}-\gamma_t,\qquad
A_t=\frac{4\pi}{k}b_t .
\]
则 \(A_t\in C^\infty(\mathbb S^2)\) 且 \(CA_t=A_t\)。若
\[
g_{\rm at}=\frac{i}{2}(\delta_{-d}-\delta_d),
\]
则对应的固定原子加尾场恰为
\[
\Phi_{A_t}
=j_0(k|x|)+H_{g_{\rm at}-\gamma_t}(x).
\tag{9.1}
\]
由于 \(\gamma_t\to g_{\rm at}\)，平面波核关于 \(x\) 的任意阶导数在球面上均匀光滑，故
\[
\boxed{\Phi_{A_t}\to j_0(k|x|)
\quad\text{于每个 }C^m_{\rm loc}(\mathbb R^3).}
\tag{9.2}
\]

\(j_0(kr)\) 的前两个正零点
\[
r_1=\frac{\pi}{k},\qquad r_2=\frac{2\pi}{k}
\]
均为简单零点。取两个互不相交的薄径向环带；当 \(t\) 足够小时，
\(\partial_r\Phi_{A_t}\) 在各环带内保持非零且端点异号。隐函数定理给出唯一的实解析径向图
\[
\Gamma_{j,t}=\{R_{j,t}(\omega)\omega:\omega\in\mathbb S^2\},
\]
满足
\[
\Phi_{A_t}|_{\Gamma_{j,t}}=0,\qquad
\nabla\Phi_{A_t}\ne0,\qquad
D_{-,t}\Subset D_{+,t}.
\]
两外域和壳层均连通。

中间紧环带上 \(j_0\) 离零有正距离，而每个零点环带沿每条射线恰有一个零；故壳层中没有额外零面，\(\Phi_{A_t}\) 在壳层单号。于是
\[
\boxed{k^2=\lambda_1(\Omega_t),\qquad
\dim\ker(-\Delta_{\Omega_t}^D-k^2)=1.}
\tag{9.3}
\]
若同一 \(A_t\) 真是两障碍的系数一远场，则物理碰撞场的实、虚部会在连通壳层给出两个独立本征函数，与 (9.3) 矛盾。因此下列提升被精确反驳：
\[
\left.
\begin{array}{c}
CA=A,\\
\Phi_A|_{\Gamma_-\cup\Gamma_+}=0,\\
\Gamma_-\Subset\Gamma_+\text{ 为正则结点面}
\end{array}
\right\}
\not\Longrightarrow
F_-\delta_d=F_+\delta_d=A.
\tag{9.4}
\]
该构造没有数值种子、模态截断或近似等式。它冻结
\[
\boxed{\texttt{NODAL\_GEOMETRY\_ALONE\_DOES\_NOT\_EXCLUDE\_RANK\_ONE}.}
\]

### 9.3 Runge 与结构稳定性：更广的作用域

若实整 Helmholtz 解 \(\psi\) 有有限个紧致正则结点分量，则对固定
\(d\)，先对
\(\psi-\sin(kd\cdot x)\) 作 \(C^1\) Herglotz Runge 逼近，再将密度
\(b_0\) 实化为
\[
b=\frac12(b_0+Cb_0).
\]
则 \(Cb=b\)，且
\[
\sin(kd\cdot x)+H_b
\]
仍在所选分量附近 \(C^1\)-逼近 \(\psi\)。非零法向导数和隐函数定理保持所有分量及其嵌套关系。结合可实现任意有限嵌套树的实整 Helmholtz 波，可知固定两原子加一个光滑 \(C\)-实尾本身不限制有限结点拓扑。

真正缺少的是非线性物理残差
\[
\boxed{
\mathscr R_-(A)=F_{-,A}\delta_d-A=0,\qquad
\mathscr R_+(A)=F_{+,A}\delta_d-A=0.}
\tag{9.5}
\]
式 (9.5) 等价地由 CO1-CROSS-026 表达；它不是单纯结点几何条件。

## 10. R2：正辐射缺陷下的物理相容性

### 10.1 完整的 \(2\times2\) 频率穿越矩阵

令固定障碍对的相对散射算子
\[
R(k)=S_+(k)^*S_-(k)=I+K(k).
\]
在 \(k=k_0\) 先冻结分布框架
\[
g_0=\delta_d,\qquad
g_1=\delta_{-d}-\frac{ik_0}{2\pi}CA,
\qquad
Tg_0=U,\quad Tg_1=\overline U.
\]
必须在微分前冻结 \(g_1\)；对随 \(k\) 移动的框架求导会引入连接项。对光滑第一槽和分布第二槽使用冻结的交叉配对，频率微分 Green 恒等式为
\[
\boxed{
-i\langle K'(k_0)g,h\rangle_\times
=\frac{k_0^2}{4\pi^2}
\int_\Omega Tg\,\overline{Th}\,dx,
\qquad g,h\in K(k_0).}
\tag{10.1}
\]
令
\[
g_R=\frac{g_0+g_1}{2},\qquad
g_I=\frac{g_0-g_1}{2i},\qquad
Tg_R=u=\Re U,\quad Tg_I=v=\Im U.
\]
则实框架中的完整矩阵为
\[
\boxed{
\mathcal Q_\Omega=\frac{k_0^2}{4\pi^2}
\begin{pmatrix}
\int_\Omega u^2&\int_\Omega uv\\
\int_\Omega uv&\int_\Omega v^2
\end{pmatrix}>0.}
\tag{10.2}
\]
\(u,v\) 实线性无关，故其行列式严格为正。

关键非等价性是：\(\mathcal Q_\Omega\) 在秩一和秩二两支都正定，而
\(R_\Gamma(q)\) 在秩一奇异。因此不可能存在非零普适常数 \(c\) 使
\[
\det R_\Gamma(q)=c\,\det\mathcal Q_\Omega.
\tag{10.3}
\]
边界谱流测量内部质量穿越；辐射 Gramian 测量实 Neumann 二平面与无辐射子空间的夹角。二者不是同一个正对象。

### 10.2 其余允许路线

壳层 DtN 族的极点留数在完整 N2 迹空间上为正；正性允许本征相位穿过 \(1\)，不排除穿越点。秩二时
\[
\Delta_A>0
\Longleftrightarrow
\min_\beta
\|A_\Gamma\Im(e^{i\beta/2}q)\|_2^2>0,
\]
只表示上述实二平面与无辐射实密度空间保持正角度；Green 恒等式和
\(\mathcal Q_\Omega>0\) 均不迫使角度闭合。

时间反演入射仍严格是
\[
g_1=\delta_{-d}-\frac{ik}{2\pi}CA.
\]
保留强制尾后，ROUND025 的非对角 Ward 方程成为恒等式；删除尾会虚构一个纯 \(-d\) 物理通道，并违反 \(Z=\{d\}\)。

### 10.3 两个敌对模型

ROUND025 对称酉模型可作动态延拓：在 \(\mathbb C^2\) 上取
\[
C(z_1,z_2)=(\overline z_2,\overline z_1),\qquad g_0=e_1,
\]
\[
S_+(\tau)=sI,\qquad
S_-(\tau)=s e^{ih\tau}I,\qquad |s|=1,\ s\ne1,\ h>0.
\]
在 \(\tau=0\)，可取 \(A=\rho e_1\)、\(CA=\overline\rho e_2\)，故
\(\Delta_A=|\rho|^4>0\)；但
\[
R(\tau)=e^{ih\tau}I,\qquad -iR'(0)=hI>0.
\]
\(h\) 可独立变化而辐射缺陷保持不变。因此酉性、互易性、时间反演和正谱流不能产生所需行列式恒等式。此模型是代数反模型，不是 Euclidean 障碍。

在精确薄环面 PDE 模型中，
\[
U_{\rm tor}=F_n(r,z)e^{in\theta},\qquad
u=F_n\cos(n\theta),\quad v=F_n\sin(n\theta),
\]
满足
\[
\int_\Omega uv=0,\qquad
\int_\Omega u^2=\int_\Omega v^2
=\pi\int_{A_\varepsilon}F_n(r,z)^2r\,dr\,dz>0.
\]
故质量穿越矩阵是正标量矩阵。若外延拓核为空，角动量 \(+n,-n\) 扇区正交且两特征非零，从而辐射缺陷也正。该模型外域连通、壳层重数恰二，是精确 PDE 相容机制；但其非平凡 \(SO(2)\) 权与 \(Z=\{d\}\) 不相容，所以不是系数一碰撞。

结论是
\[
\boxed{
\texttt{N2\_RANK\_TWO\_PDE\_COMPATIBLE\_AT\_POSITIVE\_RADIATION\_DEFECT}.}
\]

## 11. 非等价门、首条假行与唯一未证箭头

### 11.1 本轮满足非等价门的两项输出

第一，(FRED-026) 是一个严格的新 Fredholm 条件：它不仅说
\(\Delta_A=0\)，而是在给定边界上要求
\[
c_\beta\in N_\Gamma^\circ,\qquad
[s_\beta-\mathcal S_\Gamma G_\Gamma c_\beta]=0
\text{ 于 }Y_\Gamma/\mathcal S_\Gamma(N_\Gamma).
\]
在物理数据上它与秩一等价，但作为任意目标的边界值域编译器包含明确的有限维与商空间障碍。

第二，式 (9.1)–(9.4) 是一个已执行的、无数值种子的 PDE 相容反机制：固定两原子加光滑 \(C\)-实尾可以拥有两个严格嵌套正则结点面，而仍不满足系数一自洽。这逐字否定“结点几何自动给出物理远场”的升级。

### 11.2 两种必须分开的缺陷

字面首错为 D0 题面中的
\[
b_j=\partial_{\nu_j}\Phi_R.
\]
按题面定义的 \(\Phi_R\)，正确常数是
\[
\boxed{\partial_{\nu_j}\Phi_R=2b_j.}
\]

首条实质上不成立的编译器提升为 (7.7)：内墙的对角实值域方程不能推出外墙的非对角迹 CO1-CROSS-026。另有一个纯类型修正：不能把
\(N_\Gamma^{\perp_{X_\Gamma}}\) 与
\(N_\Gamma^\circ\subset Y_\Gamma\) 都记成同一个 \(N_\Gamma^\perp\)。

项目历史防火墙：更早继承的字面错误仍是 ROUND013
\((18.1\text{-FALSE})\)；本节只记录 ROUND026 题面及其编译器中的首错，不改写历史账本。

### 11.3 唯一未证箭头

\[
\boxed{\text{ROUND013 equation (18.2-UNDECIDED)}}
\]
保持为唯一项目级未证箭头。CO1-CROSS-026 是它在秩一边界势语言中的首个系数一自洽方程，不登记为新箭头。秩二的正辐射缺陷相容性同样不是实现。

## 12. 八项敌对反测试

| 编号 | 反测试 | 实际检验结果 | 作用域防火墙 |
|---:|---|---|---|
| 1 | 径向 Herglotz 双零壳层 | \(j_0(kr)\) 在 \(B_{2\pi/k}\setminus\overline{B_{\pi/k}}\) 验证共同实本征函数、\(V_jb_j=0\) 与 \(\Phi_R=2(S_+b_+-S_-b_-)\)，但不解 CO1-CROSS-026。 | 均匀 Herglotz 入射，不是系数一平面波，也不是 N2 碰撞。 |
| 2 | 精确薄环面 N2 模型 | 实、虚角模给正定内部质量矩阵；外延拓核为空时辐射缺陷也正，验证秩二 PDE 相容。 | 是精确 PDE/N2 模型，但没有冻结的原子外向提升；非平凡旋转权违反 \(Z=\{d\}\)。 |
| 3 | 多平面波无散射盒模型 | \(\sin x_1\sin x_2\sin x_3\) 验证实无辐射密度和多结点墙可相容。 | 八个平面波且盒边界不光滑；不能作系数一终端例。 |
| 4 | ROUND025 对称酉秩二模型 | 动态延拓使正谱流 \(hI\) 与固定 \(\Delta_A>0\) 独立，否定从酉性、互易性、时间反演和穿越正性推出秩塌缩。 | 代数、非 Euclidean；只否定抽象推理。 |
| 5 | \(k^2\notin\sigma_D(D_+)\) | 冻结的外核刻画排除秩一；任何假想 N2 碰撞只能落在秩二，并与正辐射缺陷一致。 | 条件结论，既不构造也不排除碰撞本身。 |
| 6 | 秩一内结点本征函数 | \(D_+=B_{2\pi/k}\)、\(D_-=B_{\pi/k}\)、\(\Phi=j_0(kr)\) 精确验证内结点墙、法向因子二和单层粘合。 | 广义入射/外本征函数，不是系数一碰撞，且壳层重数为一。 |
| 7 | 含等号的半波长定理 | 任意不同严格嵌套碰撞必须 \(kW_d(D_+)>\pi\)；等号被排除。径向模型宽度远大于阈值，不挑战定理。 | 宽障碍区无进一步结论。 |
| 8 | \(g_1\) 的强制光滑尾 | 所有核、穿越与 Ward 计算都保留 \(-ikCA/(2\pi)\)。删除它会虚构纯 \(-d\) 通道并破坏 \(Z=\{d\}\)。 | \(\delta_{\pm d}\) 只在分布 rigging 中出现，从未冒充 \(L^2\) 密度。 |

全部提升结论均通过该电池，且没有进行数值种子搜索。

## 13. 聚焦的第一手文献审计

以下记录只作范围核验；第 2–10 节已独立推导每条承重公式和全部常数。

### 13.1 Costabel：Sobolev 层势与跳跃

PRIMARY_SOURCE = Martin Costabel, “Boundary Integral Operators on Lipschitz Domains: Elementary Results,” SIAM Journal on Mathematical Analysis 19 (1988), 613–626, [DOI 10.1137/0519043](https://doi.org/10.1137/0519043).

EXACT_THEOREM = 该文在自然 Sobolev 迹尺度上证明二阶强椭圆方程单、双层算子的连续性、Green 公式、跳跃关系、对称性和 Gårding 型结论。

EXACT_HYPOTHESES = 有界 Lipschitz 域、二阶线性强椭圆算子及文中弱迹和 Sobolev 指标范围；标量 Helmholtz 是低阶扰动，本轮假设更强的 \(C^\infty\) 边界。

ROUND026_USE = 核验 \(V:H^{-1/2}\to H^{1/2}\)、法向跳跃、对称性及弱 Green 表示的类型。

DOES_PRIOR_IMPLY_ROUND026 = NO.

FIRST_FAILED_HYPOTHESIS = 该文没有物理关系 \(Vq=p_d\)、反酉相位 \(CA=e^{i\beta}A\) 或实密度值域限制。

NEW_REMAINDER = FF1 的 \(-4\pi\) 常数、式 (4.1) 的相位特征、双向实值域定理和闭值域编译器。

### 13.2 Costabel–Wendland：强椭圆性

PRIMARY_SOURCE = Martin Costabel and Wolfgang L. Wendland, “Strong Ellipticity of Boundary Integral Operators,” Journal für die reine und angewandte Mathematik 372 (1986), 34–63, [DOI 10.1515/crll.1986.372.34](https://doi.org/10.1515/crll.1986.372.34).

EXACT_THEOREM = 该文通过边界主符号建立椭圆边值问题相关边界积分算子的强椭圆性和 Gårding 不等式，从而得到相应 Sobolev 尺度的 Fredholm 性。

EXACT_HYPOTHESES = 光滑紧边界上的适当椭圆微分算子和满足补条件的椭圆边界系统。

ROUND026_USE = 核验正标量 \(-1\) 阶主符号蕴含 Gårding/Fredholm；本轮另行计算
\(\sigma_{-1}(\Re V)=1/(2|\xi|_g)\)。

DOES_PRIOR_IMPLY_ROUND026 = PARTIAL.

FIRST_FAILED_HYPOTHESIS = 单个实部算子的强椭圆性不描述配对映射
\(\rho\mapsto(\Re V\rho,\Im V\rho)\) 的实值域。

NEW_REMAINDER = 定型的广义逆、闭值域参数化、有限维校正与
\(Y/\mathcal S(N)\) 商空间兼容。

### 13.3 Kirsch：远场算子

PRIMARY_SOURCE = Andreas Kirsch, “Properties of Far-Field Operators in Acoustic Scattering,” Mathematical Methods in the Applied Sciences 11 (1989), 773–788, [DOI 10.1002/mma.1670110604](https://doi.org/10.1002/mma.1670110604).

EXACT_THEOREM = 该文定义外 Helmholtz 边值数据到远场的映射，计算相关 \(L^2\) 伴随，并刻画由平面波边界迹生成的闭包。

EXACT_HYPOTHESES = 有界障碍、正实波数、Sommerfeld 条件，以及文中 Dirichlet、Neumann 或阻抗问题所需正则性和边界空间。

ROUND026_USE = 核验边界数据到远场的映射框架；本轮从平面波核独立推出
\(k/(16\pi^2)\) 辐射常数。

DOES_PRIOR_IMPLY_ROUND026 = NO.

FIRST_FAILED_HYPOTHESIS = 任意边界数据的伴随或稠密性定理不含
\(Vq=p_d\) 与固定相位实值域成员关系。

NEW_REMAINDER = FF1 精确常数、实密度的 \(C\)-实特征及仅消去
\(b_\beta\) 的 Rellich 步骤。

### 13.4 Hofmann–Strohmaier：非辐射单层核

PRIMARY_SOURCE = Arne Hofmann and Alexander Strohmaier, “Relative Trace Formulas for Obstacle Scattering with Neumann and Transmission Boundary Conditions,” arXiv:2605.21201 (2026), [primary preprint](https://arxiv.org/abs/2605.21201).

EXACT_THEOREM = Proposition 4.3(1) 把 Helmholtz 单层边界算子的核刻画为内 Dirichlet 本征函数的 Neumann 边界数据；§2.3 在有限分量设定中定义
\(S_\lambda:H^{-1/2}\to H^{1/2}\)，Theorem 4.2 证明上半平面的 Fredholm 族。这里不把实频核刻画误归给 Theorem 4.2。

EXACT_HYPOTHESES = 有界 Lipschitz 域、文中的外向 resolvent 约定、弱 Dirichlet/Neumann 迹及唯一外向外问题；多障碍使用分量直和空间。

ROUND026_USE = 核验 \(\ker V\) 的内本征迹解释；本轮独立重证实化核、法向号和对 \(q_\beta-a\) 的应用。

DOES_PRIOR_IMPLY_ROUND026 = PARTIAL.

FIRST_FAILED_HYPOTHESIS = 该命题没有系数一物理密度、反酉远场相位或实密度值域问题。

NEW_REMAINDER = \(\ker\mathbb V=\mathcal N_D^{\mathbb R}\times
\mathcal N_D^{\mathbb R}\) 及第二套 REAL-RANGE-026 证明。

### 13.5 Jaming–Pérez-Esteva：固定相位 Helmholtz 波

PRIMARY_SOURCE = Philippe Jaming and Salvador Pérez-Esteva, “The Phase Retrieval Problem for Solutions of the Helmholtz Equation,” Inverse Problems 33 (2017), 105007, [DOI 10.1088/1361-6420/aa8640](https://doi.org/10.1088/1361-6420/aa8640).

EXACT_THEOREM = 对模相同的两个 Helmholtz 解，二维中证明常相位或常相位加共轭的二择一；高维中在文中列出的实值、非零均值或 zonal 假设下得到相应结论。

EXACT_HYPOTHESES = 连通域上的两个 Helmholtz 解，以及主定理中的维数和附加实值、均值或 zonal 条件。

ROUND026_USE = 核验固定相位是额外刚性，而不是 Helmholtz 方程自动结论。

DOES_PRIOR_IMPLY_ROUND026 = NO.

FIRST_FAILED_HYPOTHESIS = 本轮比较角远场与反足共轭并询问实边界密度；并未假设两个空间解模相同，也没有高维附加条件。

NEW_REMAINDER = \(CA=e^{i\beta}A\) 与实单层边界值域之间的精确等价。

### 13.6 Barceló 等：分布 Fourier 延拓

PRIMARY_SOURCE = J. A. Barceló, M. Folch-Gabayet, T. Luque, S. Pérez-Esteva, and M. C. Vilela, “The Fourier Extension Operator of Distributions in Sobolev Spaces of the Sphere and the Helmholtz Equation,” Proceedings of the Royal Society of Edinburgh A 151 (2021), 1768–1789, [DOI 10.1017/prm.2020.80](https://doi.org/10.1017/prm.2020.80).

EXACT_THEOREM = 该文以加权或平方函数条件刻画由
\(H^\alpha(\mathbb S^{d-1})\) 密度以及任意球面分布 Fourier 延拓产生的整 Helmholtz 解。

EXACT_HYPOTHESES = \(\mathbb R^d\)、\(d\ge2\) 上的全空间齐次 Helmholtz 方程，单位频率及指定 Sobolev 或分布类；一般 \(k>0\) 由缩放得到。

ROUND026_USE = 为 \(\delta_{\pm d}\) 加光滑尾的分布 Herglotz 类型和延拓单射性提供防火墙。

DOES_PRIOR_IMPLY_ROUND026 = NO.

FIRST_FAILED_HYPOTHESIS = 该文没有障碍、外向散射场、物理 conormal 或实单层边界方程。

NEW_REMAINDER = 系数一物理比较、精确生成元 \(g_A\) 和强制时间反演尾的保留。

### 13.7 Weck：Herglotz 逼近

PRIMARY_SOURCE = Norbert Weck, “Approximation by Herglotz Wave Functions,” Mathematical Methods in the Applied Sciences 27 (2004), 155–162, [DOI 10.1002/mma.448](https://doi.org/10.1002/mma.448).

EXACT_THEOREM = Herglotz 波在 reduced-wave 解空间中按
\(C^\infty(\Omega)\) 拓扑稠密；文中还给出全局 Sobolev 与边界数据逼近版本。

EXACT_HYPOTHESES = 局部版本要求开集上的 reduced-wave 解；全局版本另加文中有界域、迹和补集条件。本轮只在包含有限结点分量的球内使用局部版本。

ROUND026_USE = 逼近实解 \(\psi-\sin(kd\cdot x)\)，随后以
\((b+Cb)/2\) 对密度实化，再应用正则结点稳定性。

DOES_PRIOR_IMPLY_ROUND026 = PARTIAL.

FIRST_FAILED_HYPOTHESIS = 该定理可自由选 Herglotz 密度，不要求它等于两个结点障碍各自的
\((k/(4\pi))F_D\delta_d\)。

NEW_REMAINDER = 固定原子、共同平移规范及两个同时的系数一残差 (9.5)。

### 13.8 Enciso–García-Ruiz–Peralta-Salas：Hermitian 密度逼近

PRIMARY_SOURCE = Alberto Enciso, Alba García-Ruiz, and Daniel Peralta-Salas, “Localization Properties of High-Energy Eigenfunctions on Flat Tori,” International Mathematics Research Notices 2023, 20988–21014, [DOI 10.1093/imrn/rnac282](https://doi.org/10.1093/imrn/rnac282).

EXACT_THEOREM = Theorem 3.1：若 \(h_0\) 在有界开集闭包附近解
\(\Delta h_0+h_0=0\)，且补集连通，则对任意有限阶
\(\ell\) 和误差存在球面 Hermitian 多项式密度，其 Fourier 延拓在
\(C^\ell\) 中逼近 \(h_0\)。

EXACT_HYPOTHESES = 有界开集、连通补集、邻域中的 Helmholtz 解、有限
\(\ell\) 和正误差；Hermitian 条件
\(p(-\theta)=\overline{p(\theta)}\)，即本轮 \(Cp=p\)。

ROUND026_USE = 加强固定原子结点灵活性：光滑 \(C\)-实尾甚至可选为多项式密度。

DOES_PRIOR_IMPLY_ROUND026 = PARTIAL.

FIRST_FAILED_HYPOTHESIS = 没有障碍、散射算子、系数一原子或“逼近多项式必须是其结点墙远场”的要求。

NEW_REMAINDER = 先减去精确正弦原子、逼近后无扰动地加回，并隔离物理自洽残差。

### 13.9 Enciso–Peralta-Salas：结点分量稳定性

PRIMARY_SOURCE = Alberto Enciso and Daniel Peralta-Salas, “Submanifolds that are Level Sets of Solutions to a Second-Order Elliptic PDE,” Advances in Mathematics 249 (2013), 204–249, [DOI 10.1016/j.aim.2013.08.026](https://doi.org/10.1016/j.aim.2013.08.026).

EXACT_THEOREM = 该文结合稳健局部构造、全局逼近和 \(C^1\) 同痕定理；附录 Theorem A.1 处理二阶椭圆解的紧超曲面族，Remark A.2 说明以第一 Dirichlet 本征函数、伸缩和平移得到 Helmholtz 零水平集版本。

EXACT_HYPOTHESES = Theorem A.1 的紧超曲面内域两两不交、\(q\ge0\) 实解析且非零、正水平值；Helmholtz 备注改变局部模型且不保证最终微分同胚接近恒等。

ROUND026_USE = 核验正则紧结点面的法向图与环境同痕稳定；本轮的两个嵌套墙也由热核反测试直接证明。

DOES_PRIOR_IMPLY_ROUND026 = NO.

FIRST_FAILED_HYPOTHESIS = 严格嵌套超曲面的内域不是两两不交；来源也没有固定原子或物理远场约束。

NEW_REMAINDER = 精确正弦原子加光滑 \(C\)-实尾下的同时嵌套正则墙。

### 13.10 Canzani–Sarnak：任意有限嵌套树

PRIMARY_SOURCE = Yaiza Canzani and Peter Sarnak, “Topology and Nesting of the Zero Set Components of Monochromatic Random Waves,” Communications on Pure and Applied Mathematics 72 (2019), 343–374, [DOI 10.1002/cpa.21795](https://doi.org/10.1002/cpa.21795).

EXACT_THEOREM = Theorem 2：对每棵有限连通有根树 \(T\)，存在实整单位频率 Helmholtz 解，其某紧结点分量的 nesting end 为 \(T\)；构造含受控消奇、梯度下界与同痕稳定。

EXACT_HYPOTHESES = Euclidean 维数 \(n\ge2\)、有限连通有根树和实整单位频率 monochromatic wave；一般正频率由缩放。

ROUND026_USE = 提供可结构稳定的实目标场，包括两个或任意多个嵌套紧结点分量。

DOES_PRIOR_IMPLY_ROUND026 = PARTIAL.

FIRST_FAILED_HYPOTHESIS = 所构造整波的球面谱密度不受限制；没有指定
\(\delta_d-\delta_{-d}\) 原子部分，也没有 \(A=F_D\delta_d\)。

NEW_REMAINDER = 减去再逼近的固定原子编译器与系数一物理自洽防火墙。

## 14. 当前冻结声明与下一步

本轮新增并可冻结：

1. PHASE0_SINGLE_LAYER_IDENTITY_PROVED：
   \(A_\Gamma q=-4\pi A\)，且
   \(S_\Gamma q=p_d\) 于内域、\(S_\Gamma q=-u^s\) 于外域。
2. TRANSLATION_PHASE_GAUGE_PROVED：
   \(CA_a=e^{i\beta-2ikd\cdot a}A_a\)。
3. REAL_RANGE_026_PROVED_TWICE 与同时双墙同相位版本。
4. REAL_FREDHOLM_COMPILER_PROVED，包括闭实值域和定型商空间判据。
5. RADIATION_GRAMIAN_026_PROVED，包括矩阵、谱、行列式和相位最小化公式。
6. EXACT_DOUBLE_BOUNDARY_GLUE_PROVED，包括壳层内墙负号与
   \(\partial_{\nu_j}\Phi_R=2b_j\)。
7. CO1_CROSS_026_IS_FIRST_COEFFICIENT_ONE_SELFCONSISTENCY。
8. ATOM_PLUS_TAIL_REAL_FIELD_PROVED。
9. NODAL_GEOMETRY_ALONE_DOES_NOT_EXCLUDE_RANK_ONE。
10. FULL_FREQUENCY_CROSSING_MATRIX_POSITIVE_IN_BOTH_RANK_BRANCHES。
11. R1 与 R2 的两项分支判定。

没有撤销已冻结的正确结论。撤销的只是未经证明的候选提升：

- \(b_j=\partial_{\nu_j}\Phi_R\) 的错误归一化；
- 对角实值域方程自动推出跨墙系数一迹；
- 两个正 Gramian 行列式普适成比例；
- 固定原子结点几何自动给出系数一碰撞。

下一步只应直接攻击 CO1-CROSS-026 在对称性中性的 N2 候选上的可解性，或导出一个真正只属于系数一物理解、把正辐射 Gramian 与非对角交叉迹耦合的恒等式。不得删除 \(g_1\) 的光滑尾，不启动 W3、外球、光学束或数值种子路线。

## 15. 第五代理的两遍隔离式敌对审计

### 15.1 编排封存

本轮内部代理恰为五位：REALRANGE、GRAMIAN、ATOMTAIL、N2PHYS、AUDIT。前四份首报先完成并冻结；REALRANGE 与 ATOMTAIL 在冻结前互盲，GRAMIAN 与 N2PHYS 在冻结前互盲。AUDIT 只在四报及两份根草稿齐备后启动，没有创建子代理，也没有第六代理。

AUDIT 报告 SHA-256 为
\[
\texttt{8a378e464811f5360a7fbdb37311d9103d255fda20e7d7458d9f0f15d7b34214}.
\]

### 15.2 PASS A：符号、类型与数学

PASS A 先独立复算并封存，所审草稿哈希为
\[
\begin{aligned}
\text{master}&:\ 
\texttt{eb87b14526ccd84aa6a7365da2e28f8353c2ef7f5c265e9a04d3a696122cd7d5},\\
\text{state}&:\ 
\texttt{77bf16135c682674aad779374338bc800f5f3cc184b815a999cffd726bc0ec55}.
\end{aligned}
\]
该 pass 逐项复算基本解、跳跃、FF1、\(Vq=p_d\)、平移相位、两套 REAL-RANGE 证明、Gramian 的非对角符号/谱/行列式/最小化、Fredholm 定型和闭值域、壳层内法向与因子二、CO1-CROSS、atom-tail 系数、热核反测试及冻结框架后的频率微分。结论为
\[
\boxed{\texttt{PASS\_A\_SEALED},\qquad
\texttt{FIRST\_MATHEMATICAL\_ERROR=NONE}.}
\]
这里的 NONE 指根草稿没有新增承重数学错误；题面自身的 D0 因子二错误已在 §11.2 修复。

### 15.3 PASS B：范围、文献与合同

在 PASS A 封存之后，AUDIT 才独立执行 PASS B。它确认：

- 恰五代理、两组互盲、先冻结后审计、无第六代理；
- anti-early-return 的数学内容、八项敌对测试与系数一作用域齐全；
- 十个第一手来源的七字段各恰出现十次，没有引用替代承重推导；
- R1、R2 的量词正确，唯一未证箭头仍为 ROUND013 (18.2)；
- JSON 恰八键，且没有 Pair 文件或数值种子搜索。

该 pass 要求把 §13.4 对 Hofmann–Strohmaier Theorem 4.2 的归属收窄，并把两遍审计写入 master；两项均已完成。它还误报
\(\texttt{THEORY\_CHECKPOINT\_NOT\_GOAL\_COMPLETE}\) 不在允许列表。根代理逐字复核任务附件末尾，确认该字符串正是 ALLOWED STATUS 的最后一项，故保留该合法总体状态；R1 和 R2 的更细分支状态仍分别记录于 §§8、10 与 JSON 的 new_claims。

\[
\boxed{\texttt{PASS\_B\_SEALED}.}
\]

最终合同复核：
\[
\boxed{
\texttt{pair\_required=false},\quad
\texttt{PAIR\_REQUEST=none},\quad
\texttt{NUMERICAL\_SEED\_SEARCH=none},\quad
\texttt{SIXTH\_AGENT=none}.}
\]
