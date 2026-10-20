# C152 数学程序：从有限共振事件进入真正的系数一迹匹配

证据等级：COORDINATOR_RESEARCH。以下推导是任务设计与待独立核验的研究入口，不是新的原生 correct，不是 Lean 证明。明确已有的历史结论按来源复用，不申报新颖性。

## 1. 原物理等价接口与正确迹来源

令 D 为合法严格内障碍物，Omega=K\Dbar。设 U_K 为 K 的原系数一平面波散射总场，g_K 为其外法向迹。E_D 是 Omega 上 kappa² 的完整复 Dirichlet 特征空间，T_D 是外壁法向迹。

正向：若 D/K 精确同远场，Rellich 与实际连通外域的 UCP 给 U_D=U_K 于 K 外。限制 w=U_D|Omega，则 w 两壁 Dirichlet 为零，且 T_Dw=g_K。

反向：若 w∈E_D 且 T_Dw=g_K，定义
\[
\widetilde U(x)=
\begin{cases}
w(x),&x\in\Omega,\\
U_K(x),&x\in\mathbb R^3\setminus\overline K.
\end{cases}
\]
两侧值均零，且按同一 nu_K 的法向导数相等。对测试函数分部积分时内部接口通量抵消，得到整个 D 外域上的弱 Helmholtz 解；内点椭圆正则性消除人工接口。它在 D 边界为零，K 外保持同一个 p_delta 加出射波，由原外 Dirichlet 问题唯一性得到 \(\widetilde U=U_D\)。因而完整复远场相同。

要重建上述法向符号、迹空间和正则性，不假定内部 Dirichlet 逆存在。对本轮光滑壳，可在 H²∩H0¹ 上定义 E_D，T_D:E_D→H^{1/2}(∂K)，再连续嵌入 L² 或历史 H^{-1/2} 迹空间。不同槽位须明确，不混用二次型与对偶配对。

T_D 单射：若同一 w 的外壁 Dirichlet、Neumann 均零，可先跨外壁零延拓为局部弱解，再用 UCP，得 w=0。E_D 有限维，但“有限维”本身不告诉 g_K 是否在其像内。

这个等价已在旧 MATH-004 的正确 q_plus fork 中出现；旧 exact-m=2 的记号范围不能变成本轮的 m=2 假设。上述胶合论证适用于任意有限重数。

## 2. 位似族是原问题的合法子族

\[
K=\left\{\sum_j(x_j^4+x_j^2)<1\right\},\qquad D_\rho=\rho K.
\]
P 的实 Hessian 对角项为 12x_j²+2>0，因此 K 严格凸、包含原点；∇P 在 P=0 上非零。K 与 rho K 都有光滑实解析连通嵌入单侧完整边界、连通材料和连通物理外域，且对 0<rho<1 有 D_rhobar compactly contained in K。Omega_rho 是连通光滑壳。

本族只具有原 K 的真实带符号置换对称；不能把任意旋转后的多项式重新写成原对角四次式。研究这个子族没有限制原 CB 猜想的范围：成功排除只报告子族；精确碰撞成员则是真反例。

沿 nu=e1 的支持足点：
\[
r_*=\sqrt{(\sqrt5-1)/2},\quad A_\rho=(\rho r_*,0,0).
\]
故原支持坐标 alpha=beta=0，原 C0=alpha t2³+beta t3³=0。该族不受 C149–C151 的 C0≠0 远段输运结论覆盖。此处仍须核对原坐标定义；不能将这一观察扩大为全部 C0=0 情形的处理。

## 3. 固定频率下的有限候选半径

令 lambda_n(rho) 为 Omega_rho 的 Dirichlet 特征值，按重数非降序排列。以下三件事必须给严格证明：

### 3.1 连续与严格域单调

在任意 0<a≤rho≤b<1 内，用光滑径向 diffeomorphism 拉回固定壳；系数的统一椭圆性、连续性及 min-max 给有序 lambda_n 连续。不要为此要求每个特征分支全程解析。

rho2>rho1 给 Omega_rho2 严格包含于 Omega_rho1，差集有非空开部。用 H0¹ 零延拓、min-max 及 connected-domain UCP 证明每个**有序**特征值严格增大。重数或偶然碰撞不得省略；若使用“等号导致本征函数在开集为零”的标准结论，须完整实现其维数论证或绑定准确来源。

### 3.2 两端极限

rho↓0 时，障碍物收缩到原点。在三维 H¹ 意义下点的容量为零；构造切断 eta_epsilon，使 eta=0 于包住 rho K 的小球、eta=1 于更大球外，且 \(\int|\nabla\eta|^2=O(\epsilon)\)。对任意固定有限维 K 本征空间，截断近似在 H¹ 一致成立，结合 min-max 得
\[
\lambda_n(\rho)\longrightarrow\lambda_n(K).
\]
“小洞体积趋零”单独不足，容量/能量估计不能省。

rho↑1 时，用 K 的径向函数 R(omega) 与双壁 Dirichlet 条件，对每条径向线上的区间 (rho R,R) 做一维 Poincare。rho≥1/2 时径向权 r² 上下可比，故
\[
\lambda_1(\rho)\ge \frac{c_K}{(1-\rho)^2}\longrightarrow\infty.
\]
径向导数能量受完整梯度控制。常数只依赖已固定 K，不依赖 rho 逼近 1。

### 3.3 有限候选与重复根

于是每个满足 lambda_n(K)<kappa² 的有序指标 n 恰有一个 rho_n∈(0,1) 使 lambda_n(rho_n)=kappa²；lambda_n(K)≥kappa² 的指标没有解。多个 n 可对应同一 rho，必须合并成同一个完整共振块：
\[
\mathcal R_\kappa=\{\rho_n:\lambda_n(K)<\kappa^2\},\quad
\#\mathcal R_\kappa\le N_<(K;\kappa^2).
\]

实际上，按上述有序指标逐个计数还得到
\[
\sum_{\rho\in\mathcal R_\kappa}\dim_{\mathbb C}E_{\rho,\kappa}
=N_<(K;\kappa^2).
\]
每个 n 恰穿过一次，同一 rho 的所有指标正好构成其完整重数。这是有限事件的重数预算，不得删除重合事件。

若需一个显式有限指标上界，K⊂(-r_*,r_*)³，Dirichlet 域单调给
\[
N_<(K;\kappa^2)
\le\#\{(n_1,n_2,n_3)\in\mathbb N_{>0}^3:
\pi^2(n_1^2+n_2^2+n_3^2)/(4r_*^2)<\kappa^2\}.
\]
该上界不是 K 的精确谱，也不是共振半径的定位证书。

这一部分将无穷连续几何搜索缩到固定 kappa 下有限个完整事件；它没有决定任何剩余事件的物理迹 membership。若事件集为空，则该参数范围已排除全族；否则只是进入剩余块主验收的准备。

## 4. 对称轨道给完整表示必要条件

设 H 是 48 个带符号坐标置换组成的正交群，O_delta=H·delta 为互异方向的有限轨道。所有 h 都保持 K 与 rho K。

散射唯一性和正交协变给
\[
U_{D,h\delta}(x)=U_{D,\delta}(h^{-1}x).
\]
因此若原 delta 的 D_rho/K 碰撞成立，则对每个 e∈O_delta 都碰撞。这是从**同一**数据相等假设推出的结论，不是额外测量假设。

设 w_e=U_{D_rho,e}|Omega_rho。若 \(\sum c_e w_e=0\)，UCP 给其在整个 D_rho 外域为零。远场衰减则给
\[
\sum c_e e^{i\kappa e\cdot x}=O(|x|^{-1}).
\]
在大球面取模平方平均；互异方向的交叉项趋零，左侧平均趋 \(\sum|c_e|^2\)，右侧趋零，所以所有 c_e=0。应将平均计算完整写出，而非把“不同平面波显然独立”直接用于只知壳域的场。

由 h·w_e=w_he，
\[
\mathbb C[O_\delta]\hookrightarrow E_{\rho,\kappa}
\tag{S}
\]
是 H-等变单射。于是每个 irreducible representation 的重数都须满足包含条件。generic 互异非零绝对坐标方向轨道大小 48，轴向大小 6，体对角向大小 8；所有其他稳定子类型须保留。

特别地，一个普通双重特征值已不足以容纳这个位似族的碰撞。但不允许无证假设该壳所有重数≤3、偶然简并不存在，或把 generic 情形替代所有方向。若表示条件通过，仍不证明 g_K 已被匹配。

令 q=|O_delta|，重数预算给满足必要维数的候选半径数至多 \(\lfloor N_</q\rfloor\)；完整表示可能进一步排除。若 N_{<}<q 或准确表示检查已穷尽剔除全部候选，应报告所覆盖参数范围的全族非碰撞，并核历史新颖性。不能因为它是必要条件筛查就否认一个已穷尽排除的有效证明；有剩余块时才必须继续全迹判决。

旧 U_- = conjugate(U_+) 是 incoming/sharp 历史；不要将它当作独立 outgoing 的 -delta 物理解。这里的 U_{D,-delta} 若出现，来自真实几何协变及原碰撞推论，必须保持其 outgoing 条件。

## 5. 完整物理迹的精确计算与非循环分离

对一个尚未排除的 rho_*，取 E 的真实完备基 phi_1,…,phi_m，h_j=Tphi_j。h_j 线性无关。使用 L²(∂K) 内积 \(\langle f,g\rangle=\int\overline f g\)，定义
\[
G_{ij}=\langle h_i,h_j\rangle,\quad b_i=\langle h_i,g_K\rangle,
\quad
\Delta(\rho_*)=\|g_K\|^2-b^*G^{-1}b.
\]
G 正定，且 Delta 等于 g_K 到完整 T E 的平方距离。这一式可以用于**有实际证据的**计算；不能把 Delta 非负误写为严格正，也不能用假定 Delta>0 的残差重新定义自己的分离证书。

可接受的排除证书包括：

- 明确构造的连续线性泛函 ell，已证 ell(h_j)=0，对实际 g_K 有严格非零下界；
- 对整个完备谱块和物理解的严格包围，给 Delta≥epsilon>0；
- 精确对称通道的实际物理迹非零，而该通道在 E 中缺失；
- 一个独立完整证明的等价物理不匹配条件。

可接受的构造证书必须给 Delta=0 的**精确**理由或完整函数等式；区间包含零、采样为零、残差很小、有限矩满足均不是精确匹配。

g_K 本身不得通过待证明的碰撞来确定。边界积分或透明边界实现须在共振时仍表述正确；如果用组合场避免表示算子内共振，须说明它求的是原物理问题，且恢复的是实际法向迹。Riesz 投影围住一簇，不意味着簇中每个本征值都恰等于 kappa²。若证明精确 m 重数，须控制簇外谱、全部簇内值与完整 eigentraces。

若只对有限个 boundary moments 构造 ell，有可能成为严格排除证书，但必须精确/严格认证 ell 对**完整** TE 消失及对实际 g_K 非零。有限矩能够作排除证据；它们一般不能作全迹相等的构造证据。

## 6. 独立的缩放一致性反检

三维单位平面波散射满足
\[
U_{\rho K}(x;\kappa,\delta)
=U_K(x/\rho;\rho\kappa,\delta),
\]
由出射展开得到
\[
A_{\rho K}(\widehat x;\kappa,\delta)
=\rho A_K(\widehat x;\rho\kappa,\delta).
\]
因此本族碰撞等价于
\[
A_K(\widehat x;\kappa,\delta)
=\rho A_K(\widehat x;\rho\kappa,\delta)
\quad \forall\widehat x.
\]

这是同一个固定 kappa 候选的模型恒等反检，不是允许要求另一个频率的观测等数据。一个频率的等式不能迭代、不能套解析性变成所有频率的等式。一个经严格认证的真实标量观测不相等，足以排除完整远场相等；标量相等则不足以证明完整复远场匹配。两种方向必须分开。

### 6.1 一次具体见证到原固定参数的严格转换

P152 保持原 K、kappa、delta。为了不把“相同固定照明”误解为禁止一切存在性见证，TASK 另允许一次明确冻结的 GLOBAL_CB_WITNESS 分支。假设它真的取得在同一 \(\kappa_0,\delta_0\) 下的合法精确同数据对 \(D_1^0,D_2^0\)，并非只取得近零。

取 \(\lambda=\kappa_0/\kappa>0\)、\(R\in SO(3)\) 满足 \(R\delta_0=\delta\)，置
\[
D_i=\lambda R D_i^0,\qquad U_i(x)=U_i^0(R^{-1}x/\lambda).
\]
则 \((\Delta+\kappa^2)U_i=0\)，入射项恰为 \(e^{i\kappa\delta\cdot x}\)，系数一不变；出射条件保持，且
\[
A_i(\widehat x;\kappa,\delta)
=\lambda A_i^0(R^{-1}\widehat x;\kappa_0,\delta_0).
\]
同一个变换施于两障碍物，故全复远场相等，所有光滑、连通、单侧边界与严格嵌套性质保持。此时是真正原固定参数的一般 CB 反例。

但若起始外壁为 K，变换后为 lambda R K，一般不是原 quartic K。不得以此宣称已反驳原固定 K/固定参数的 T_QN；不得在变换后把 P 偷换回原对角多项式。变换只是构造成功后的证书，不许可使用多次照明或参数扫描代替实际匹配。

## 7. 证据级别与数学出口

| 实际获得 | 能报告什么 | 不能报告什么 |
|---|---|---|
| 准确旧谱/迹等价、m≥2 | 基础重建 | 新排除或反例进展 |
| 有限化/轨道表示筛查 | 候选结构；若严格穷尽剔除则为对应参数范围的全族排除 | 有剩余块时的全族排除、一般唯一性 |
| 新的共振子族完整迹不匹配 | 指定原障碍物子族排除 | 未覆盖半径/方向/重数也排除 |
| 所有本族事件不匹配 | 整个位似族非碰撞 | 全部 D、全部 T_QN 或 CB |
| 一个合法成员精确全迹匹配并胶合 | 真正严格嵌套同数据反例 | 省略原物理门的直接晋升 |
| 数值近零、机制反模型 | 作者研究/有精确范围的机制结论 | 原猜想为假 |

下一决定取决于实际获得哪一行。整个旧复路线保存为可复用资产；只有得到可覆盖固定负 b_s 深度片的新实际全场定理，才重新开启其主输运预算。不得因为本轮共振筛查困难就自动回去重复初始图册。
