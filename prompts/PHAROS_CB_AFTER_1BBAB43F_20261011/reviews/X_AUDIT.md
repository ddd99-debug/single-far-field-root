# X 专项审读：完整形式构造、范围与带残差的三阶块

日期：2026-10-11。性质：网页侧读过作者稿后的技术审读及新代数推导，**不是独立盲重建，不是 Pharos 原生接受事实，也没有启动本地研究服务**。

## 1. 实际阅读范围与结论

完整读取以下固定版本：

- [round9 STATEMENT](https://github.com/ddd99-debug/single-far-field-root/blob/0d7544b4beeba543eea292bae602392ab37bdf4e/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083439Z/results/max2/round9/STATEMENT.md)。
- [round9 PROOF，§§1–7](https://github.com/ddd99-debug/single-far-field-root/blob/0d7544b4beeba543eea292bae602392ab37bdf4e/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083439Z/results/max2/round9/PROOF.md)。
- [CONVERGENCE_BARRIER，§§1–5](https://github.com/ddd99-debug/single-far-field-root/blob/0d7544b4beeba543eea292bae602392ab37bdf4e/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083439Z/results/max2/round9/CONVERGENCE_BARRIER.md)。
- 已接受 9186596065d1c965 的 [READBACK_STATEMENT](https://github.com/ddd99-debug/single-far-field-root/blob/e5d27592265eafc335f7ef8bd4f23740dc52fa4a/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T072822Z/post_snapshot_acceptance/9186596065d1c965/READBACK_STATEMENT_v1.md) 和 [完整 READBACK_PROOF](https://github.com/ddd99-debug/single-far-field-root/blob/e5d27592265eafc335f7ef8bd4f23740dc52fa4a/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T072822Z/post_snapshot_acceptance/9186596065d1c965/READBACK_PROOF_v1.md)。
- [MAIN_10](https://github.com/ddd99-debug/single-far-field-root/blob/0d7544b4beeba543eea292bae602392ab37bdf4e/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083439Z/math-main/MAIN_10_MIDRUN_EXACT_CHECKS.md)、[MAIN_08](https://github.com/ddd99-debug/single-far-field-root/blob/0d7544b4beeba543eea292bae602392ab37bdf4e/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T083439Z/math-main/MAIN_08_RESUMMED_AMPLITUDE_RESTRICTION.md)、[完整算子侧前一块推导](https://github.com/ddd99-debug/single-far-field-root/blob/7c58963a56e91b44a0ff6744616713e42908a60a/research/PHAROS_CB_FOUNDATIONS_CONTINUATION_03/20261011T061631Z_progress_20261011T081800Z/math-main/OPERATOR_MIDRUN_X_ROW_INVERSE_AND_BACKGROUND.md)。
- 同一 0d7544 快照的 DEPENDENCIES.md 和 PROGRESS.md。

没有把未提供的 round8 文件名当作已读证明；本次通过上述已接受版本、前一块完整推导与 round9 正文核对实际数学依赖。

**判断：round9 的核心形式存在性、锥内唯一性、全部后继种子参数和阶乘上界，在本次逐项审读中未发现致命缺陷。** 作者已明确保留了范围限制；如果没有另行发现的缺口，应按这个准确范围进入原生验收，而不必等待一般 X。

但这个定理不能作为一般 X 已有实际关系空间的证据。更值得推进的下一引理是 §5 的**带兼容残差的完整块分解**，而非再对每一行单独套谱隙估计。

## 2. round9 证明中实际核对了什么

### 2.1 三阶块的计算顺序正确

对 l=n+3j，V_l=W_l+A_l H_l；V_{l+1} 不依赖 A_l，V_{l+2} 的增量为

\[
\delta V_{l+2}=-\frac{(k^2+L)A_l}{4(l+1)}(X^2+Y^2)H_l.
\]

下一兼容度 l+3 的 PDE 只调用至 l+1，壁面位移至少增加三阶，故 V_{l+2} 不进入这个兼容条件。作者没有利用尚未确定的系数，三阶归纳无循环。

由 2XH_l=H_{l+1}+R^2H_{l-1} 和
\(\Delta_\perp(R^{2a}H_j)=4a(j+a)R^{2a-2}H_j\)，得到作者 P7 的两个准确分母。其第二壁值为

\[
-\frac{\kappa\sigma_l\zeta l}{8(l+1)(l+2)}LA_l.
\]

壁面差项给出 \(-l\sigma_l D A_l\)，所以 P8 的完整因子确为

\[
K_lT_l,\qquad K_l=\frac{\sigma_l\kappa\zeta l}{8(l+1)(l+2)},
\quad T_l=L-\frac{8(l+1)(l+2)D}{\kappa\zeta}.
\]

### 2.2 频率锥与所有核的保留

一次四阶位移使总度增加 3；一次五阶位移增加 4，同时最多移频 r。p 次位移中 a 次取五阶项，增加度 3p+a、最多移频 ar。P10、P11 因此控制全部混合项，不只控制一次线性位移。

在兼容度 l+3，完整残差的频率仍满足 |ell|≤m+rj。严格斜率则给出 μ(l)≥m+rj+3δj，使整个支撑内

\[
\kappa^2(\mu(l)^2-\ell^2)\ge3\kappa^2\delta j\mu(l)>0.
\]

若后继 T_l 真有周期核，其 ±μ(l) 在该锥外；对应强迫先由支撑论证为零，随后才把这个规范种子的核振幅取零。完整形式解族再把每个允许 q 的两条核通道作为 c_{q,±} 恢复。这里没有隐删核条件。

### 2.3 阶乘上界是实质估计，但不是解析收敛

P13 的最小分母 \((a+1)(c+1)\ge d-1\) 正确；P16 的二项式主控确实保留全壁复合。P23–P26 通过把 W_l、V_{l+1} 与新核 A_l 分开估计，得到实际余量，再选择 B≥C(n+1)^2 闭合归纳。没有发现把 B^s s! 偷换成 B^s 的步骤。

\[
\|V_{n+s}\|_{\tau,m}\le[C_\tau(n+1)^2]^s s!
\]

仅保证除以 s! 的辅助级数有正半径。这份稿已经清楚声明普通系数级数的收敛与发散都未解决。它构造的任意超指数种子和只有在允许种子集合无穷时才给形式发散；这不是物理反例，也不应再扩为额外研究任务。

## 3. 严格斜率到底限制了哪些对象

写成

\[
\mu(x)^2=b(x+3/2)^2+(1-b)/4,
\quad \mu'(x)=\frac{b(x+3/2)}{\mu(x)},
\quad \mu''(x)=\frac{b(1-b)}{4\mu(x)^3}.
\]

因此：

- 0<b<1 时，μ′ 从下方递增至 √b；整条 [n,∞) 上的最小值是 μ′(n)。
- b>1 时，μ′ 从上方递减至 √b；该区间的下确界是 √b。
- b=1 时，μ′=1，但 μ(n)=n+3/2 不会给整数领先共振。

所以存在 δ>0 的准确判据是

\[
\min\{\mu'(n),\sqrt b\}>r/3.
\]

这是**新增的模型条件**，没有从一般原假想对推出。其墙形也被严格固定为四阶常数项加一个五阶余弦项；一般壁有更高系数与更多频率，不能直接继承相同锥。

特别是 n=3,b=3/80,r=1，μ′(3)=27/160<1/3，且 √b<1/3，不在本定理范围。这里不是阈值可微调的小问题。正面唯一性研究若要使用该分支，必须单独证明实际原对满足它，或为其补集提供不同论证。

## 4. 现有 CONVERGENCE_BARRIER 的准确意义

作者的独立输入探针 V_{l-1}=FH_{l-1} 得到 B7、B8 的四阶角导数行，其高频系数随 l 增长。这个输入不一定属于已满足所有前阶的实际状态，所以不能迭代为实际发散下界。这个限定正确。

作者已经给出双壁解析平直化和包含混合 θ–法向导数、g″ 及改变后的横向主部的完整 PDE。直接核对 B10–B13，链式法则和 uvH 的领先矩阵都一致。因此下一轮不应只重复“把壁平直化”或“应用 Fuchsian 定理”：已经做过的平直化并未自动给出所需增长矩阵逆界。

精确剩余问题是：补空间消元与延后三阶的核兼容必须作为**关联状态**处理。标量系数绝对值一旦过早求和，会失去径向链分母及前阶残差之间的取消。

## 5. 新的可审核代数引理：把最坏角导数定位到前一兼容残差

以下由已接受 918 的完整前两块公式逐项抽出；它是本审读提出的候选恒等式，不是新原生事实。其目的不是预先假设收敛，而是给下一次真正的全块推导一个明确靶子。

### 5.1 定义离开兼容条件的干净块

令 q∈3N，低于 q 的系数取零，V_q=FH_q，其中 F 为任意光滑周期函数，**暂不设 T_qF=0**。按完整 PDE、第一壁和非共振度的两壁方程构造至 q+4；在 q+3 保留第二壁兼容残差，不把它宣布为零。

记

\[
U_q=(q+1)(q+2),\quad Q_q=(q+4)(q+5),
\quad\lambda_q=-\kappa^2bU_q,\quad T_q=L-\lambda_q,
\quad J=k^2+L.
\]

第 q+3 度的未支付残差就是 K_qT_qF。随后 q+6 的行可作为这个**有残差的代数块**计算。这不声称任意 F 生成相容形式解。

取 g_1=0,g_2=g。允许常数七阶壁系数 d_1,d_2 以便核对已接受公式；round9 的精确墙令它们为零。定义关于标量 ξ 的二次多项式

\[
\begin{aligned}
R_q(\xi)={}&-q(d_2-d_1)
-\frac{\kappa q(3q+5)}{8U_q}(a_1+\eta a_2/2)\xi\\
&-\frac{\eta\zeta\kappa^2q}{128U_qQ_q}
\xi\{-6k^2+2\kappa^2(q^2+6q-7)-3\xi(q+7)\}\\
&+\frac{3\kappa q a_1(3q+13)}{16Q_q}\xi.
\end{aligned}
\]

这是已接受 R_0 的完整表达式把 λ 换成 ξ；不能先用领先特征方程简化再推广给非领先振幅。

**离开 T_qF=0 时的实际有限递推核对。** 这里不能只把一个已经约化到特征值上的式子任意提升。按 round9 P2–P5，令 \(\sigma=\cos(q\alpha)\)，有

\[
V_{q+1}=0,\quad V_{q+2}=-\frac{JF}{4(q+1)}R^2H_q,
\]

\[
V_{q+3}=W_{q+3}+BH_{q+3},\qquad
W_{q+3}=-\kappa LF\left(\frac{R^2H_{q+1}}{4(q+2)}+
\frac{R^4H_{q-1}}{8(q+1)}\right)-qa_1F C_{q+3}.
\]

这里 W_{q+3} 满足准确 PDE 和第一壁；第二壁差就是已保留的 K_qT_qF。**没有把这个差取零。**

在 q+4，PDE 只使用 V_q 与 V_{q+2}，壁面取值也不使用 V_{q+3}，所以可准确解两壁而不使用 T_qF=0。具体为

\[
V_{q+4}=\mathcal Q_{4,q}(L)F-\frac{qgF}{\eta\zeta}H_{q+4},
\]

\[
\begin{aligned}
\mathcal Q_{4,q}(L)F={}&\frac{J^2F}{32(q+1)(q+2)}R^4H_q\\
&-3\kappa^2LF\left(\frac{R^2H_{q+2}}{16(q+3)}
+\frac{R^4H_q}{16(q+2)}+\frac{R^6H_{q-2}}{48(q+1)}\right)\\
&-\frac{\kappa^2q LF}{8(q+1)(q+3)}H_{q+4}.
\end{aligned}
\]

这个 Q 部分的两条射线值都为零，是直接的 sin(qα)=0 与 sin(2α)=−ηζ 消去；没有使用 LF=λ_qF。

q+5 对 q+6 的 PDE 与两壁差均无影响。q+6 的完整 PDE 来源为

\[
-JV_{q+4}-2\kappa XL V_{q+3}-3\kappa^2X^2LV_{q+2}
-5\kappa^4X^4LV_q.
\]

令 \(t_{1,q}(L)=-\kappa q(3q+5)L/[8U_q]\)，此度的全部必需两壁值为

\[
b_1=-qd_1F-a_1\{t_{1,q}(L)F+(q+3)B\},
\]

\[
b_2=-q\sigma d_2F-a_2\{\sigma\cos\alpha\,t_{1,q}(L)F
+(q+3)\eta\sigma B\}+\frac{q\sigma}{4(q+1)}gJF.
\]

两次四阶位移作用于 H_q 的二次法向导数仍为零；六阶位移只会作用于 V_{q+1}=0。第五壁的特别残差，除以 σ，恰为

\[
\frac q4\left(\frac{gJF}{q+1}-\frac{J(gF)}{q+5}\right).
\]

背景 PDE 用上面 W、Q 逐项代入即为已接受证明 (18) 的算子版本。取其横向逆的两射线差时，J³F 的 H_q 分量射线差为零；余下 H_{q±2},H_{q±4} 项给出

\[
Z_q(L)=\frac{\kappa^2q}{128U_qQ_q}L
\{-6k^2+2\kappa^2(q^2+6q-7)-3L(q+7)\}.
\]

C 分量给出 \(-3\sigma\kappa qa_1(3q+13)LF/(16Q_q)\)。这完全恢复上面的 R_q(L)，而没有应用 T_qF=0。q=3 的最低端点按已接受证明保留 \(R^8H_{-1}=-R^6H_1\) 整体多项式及其 80 分母；不能删除端点项。

这组中间式说明本节确实核对的是一个带第一残差的实际有限代数块，而不只是选了一个在特征值处吻合的任意多项式提升。它仍然没有说明**一般已有下阶状态**的所有来源如何相消；那正是 §5.4 的下一任务。

记 R_q(ξ)=r_{2,q}ξ²+r_{1,q}ξ+r_{0,q}，其中

\[
r_{2,q}=\frac{3\eta\zeta\kappa^2q(q+7)}{128U_qQ_q},
\]

r_{1,q} 与 r_{0,q} 由上式直接确定。由于所有这些背景系数不依赖 θ，用 L 代 ξ 是准确的微分算子多项式。

令

\[
c_q=\frac{2q(q+4)}{\kappa\eta\zeta(q+3)},\qquad
f_q=-\frac{8Q_q}{\eta\kappa\zeta(q+3)}R_q(\lambda_q),
\]

并定义

\[
\mathcal H_q=f_q I+c_q\left([L,g]-\frac{4(k^2+\lambda_q)}{q+1}g\right),
\]

\[
\mathcal S_q=-\frac{8Q_q}{\eta\kappa\zeta(q+3)}
\{r_{2,q}(L+\lambda_q)+r_{1,q}\}
-\frac{4c_q}{q+1}g.
\]

这里 g 表示左乘算子，\([L,g]F=\kappa^2(g_{\theta\theta}F+2g_\theta F_\theta)\)。不应误把 s 导数和 θ 导数混用。

**候选残差恒等式为**

\[
\boxed{\ T_{q+3}B=\mathcal H_qF+\mathcal S_q(T_qF).\ }
\tag{X-R}
\]

证明是两个精确除法：

\[
R_q(L)=R_q(\lambda_q)+(L-\lambda_q)
\{r_{2,q}(L+\lambda_q)+r_{1,q}\},
\]

\[
[L,g]F-\frac{4gJF}{q+1}
=\left([L,g]-\frac{4(k^2+\lambda_q)g}{q+1}\right)F
-\frac{4gT_qF}{q+1}.
\]

完整 q+6 行先为

\[
T_{q+3}B=-\frac{8Q_q}{\eta\kappa\zeta(q+3)}R_q(L)F
+c_q\left([L,g]F-\frac{4gJF}{q+1}\right).
\]

它通过已接受证明的 (14)–(18) 同样的有限系数抽取得到；那里所有 L 作用均应继续作为 L，不能提前代入 λ_q。第一块中唯一不再满足的方程正是已经显式记录的 K_qT_qF。上述两次除法即给出 X-R。

### 5.2 一个更直接的降阶表示

设

\[
\widetilde B=B-\mathcal S_qF,\qquad
\Delta_q=6\kappa^2b(q+3)=T_{q+3}-T_q.
\]

因为
\(T_{q+3}\mathcal S_q-\mathcal S_qT_q=[L,\mathcal S_q]+\Delta_q\mathcal S_q\)，X-R 等价于

\[
\boxed{\ T_{q+3}\widetilde B=
(\mathcal H_q-[L,\mathcal S_q]-\Delta_q\mathcal S_q)F.\ }
\tag{X-R2}
\]

\(\mathcal H_q\) 至多一阶角导数，\(\mathcal S_q\) 至多二阶，且其中二阶部分为常系数；所以 \([L,\mathcal S_q]\) 至多一阶。X-R2 的右边只有二阶角导数，原来背景中最坏的四阶导数已经通过前一兼容残差准确定位。

这就是需要保留关联的一个具体机制：不能再把四阶导数项当作可以独立指定的每层负载。

### 5.3 把系数写清，避免把降阶误当作有界变换

利用 D=a_2−ηa_1=−κ³ζb/8，可把背景部分化简成

\[
\mathcal S_q^{\rm bg}
=-\frac{3\kappa q(q+7)}{16(q+1)(q+2)(q+3)}L+s_qI,
\]

\[
\begin{aligned}
s_q={}&\frac{3a_1q(5q^2+30q+37)}{\eta\zeta(q+3)(q+1)(q+2)}\\
&-\frac{\kappa q\{3k^2+\kappa^2[(b-1)q^2+(18b-6)q+29b+7]\}}
{8(q+3)(q+1)(q+2)}.
\end{aligned}
\]

特别地 s_q→15a_1/(ηζ)+κ³(1−b)/8，而 L 的系数是 O(1/q)。七阶差 d_2−d_1 只在 f_q 中出现，不在 S_q 中出现。

以上闭式通过展开公共分母可直接验证。本包 checks/x_residual_identity.py 对公共分母后的多项式系数作精确核对，并附两种 η、四个 q 的有理数诊断；输出见 checks/x_residual_identity.json。其范围仅为背景代数，不能替代完整递推或收敛证明。

**限制必须保留：**在 |ell|≈cq 的频率上，\(q^{-1}L\) 仍有 O(q) 的乘子。因而 \(B\mapsto\widetilde B\) 尚未证明是普通固定解析范数上的一致有界变换。X-R2 是一个准确降阶恒等式，不是收敛定理。把 B̃ 有界直接解释为物理 B 有界仍会重犯尺度错误。

### 5.4 下一份真正需要的引理

把 X-R 从“低于 q 为零的有残差块”扩成**具有实际全部下阶系数的两个连续三阶块**。具体要求：

1. 从 round9 的 P2–P5 构造含全部径向部分、谐和部分、PDE 残差和两壁残差的状态。对非领先 A_q，完整 q+3 兼容式是 \(K_qT_qA_q+R_q^0=0\)，其中 R_q^0 来自已确定的全部下阶系数。绝不设 T_qA_q=0；它等于 \(-R_q^0/K_q\)。K_q 的大小是 O(1/q)，该归一化及来源的角导数也不能丢失。
2. 追踪 X-R 中 \(\mathcal S_qT_qA_q\) 与所有下阶部分在下一完整残差中的贡献，给出准确消去式，或准确展示未消去的主项。
3. 至少计算 q→q+3→q+6 的完整符号关系，包含 g 与 L 不交换的项及所有 q 依赖。不得只用某个独立 FH_{q-1} 输入替代实际状态。
4. 如果得到适配状态，证明该状态与**实际多项式/实际切片**之间的重建界，再建立截断阶数无关的解析估计。有限两个块的取消仍不是任意阶归纳。
5. 若主项仍保留，明确它作用的实际状态、量级与是否能由更早兼容消去。不能由上界增长推出发散，亦不能仅换一个“解析权重”名词就宣布恢复收敛。

这是一项有限、可核对、能够区分路线是否新增机制的推导任务，不是新增条件消费者。

## 6. 径向关联中已有一个应保留的精确分母

这里只抽出完整 PDE 中的 Δ⊥+J 部分作为重求和组件；其余圆形系数与两壁项仍必须完整作为后续来源加入，不能把它们删除。

对于单个 FH_q，零新增谐和振幅的径向链恰为

\[
\sum_{a\ge0}\frac{(-1)^aJ^aF}{4^a a!(q+1)_a}R^{2a}H_q,
\qquad (q+1)_a=(q+1)\cdots(q+a).
\]

证明只需前述 Δ⊥ 恒等式逐项移位。对 Fourier 频率 ell，J 的乘子是 k²+κ²(1/4−ell²)。若 |ell|≤Cq，则这一径向链的相对系数有界于

\[
\frac{(C' q)^a}{a!},
\]

因此在半径 ρ 上整条链可用 exp(C′qρ²) 控制。这个精确 Pochhammer 分母解释了为什么只保留每一步最坏 \(\|I_d\|\le1/[4(d-1)]\) 容易失去解析性。

下一步可以把这个径向逆与 §5 的残差降阶一起放进完整状态。它本身没有处理曲率乘子 (1−κX)^{-2}、第五壁复合或真实后继核，因此不是完整模型的解析种子构造。

## 7. 与正面唯一性任务的接口，避免方向漂移

已接受 918 的紧扰动空间排除结论要求：同一闭空间 M 包含**无穷多个允许种子的全部角系数**；实际切片版本还要求实际 germs、共同全圆流体扇区和全部切片成员关系。这是一个“这种过强公共 M 不能存在”的结论。

它不能直接推出：某一个假想物理总场不属于某个源端所需空间；也不能推出任何关系空间方案都失败。反过来，round9 生成更多形式种子，即使将来证明其收敛，也不会自动排除原指定单位平面波，因为这些新 germ 没有支付全局物理来源。

因此建议现在做的正向工作为：

- 准确验收 round9 的完整形式定理，保留它作为局部基础。
- 用 §5 的带残差块计算，判断是否存在作用于**给定实际场的必要解析关系**；不要求先证明任意自由种子都收敛，尤其不把无限种子构造作为本轮目标。
- 在每一份下一陈述中写明：严格斜率和精确壁形究竟是模型假设，还是已由实际原对推出；尚未推出时，不写一般 X producer。
- 真正进入源端消费前，单独支付“实际开流体区域中的关系”及其随传播保持的性质；C076 的稀疏谱消费者不能无条件继承到已被第五壁耦合改变的空间。

本审读不提出新反例任务，不要求额外算术实例，不启动新阶段，也不把仍未成熟的一般桥送入象征性的双审。
