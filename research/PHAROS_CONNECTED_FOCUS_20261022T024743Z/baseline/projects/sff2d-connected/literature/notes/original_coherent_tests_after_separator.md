# 全权重分离器失败后的相干原场测试与 U 架构审计

sub1，同一 native home；执行 [本任务](../../tasks/helper_original_uniqueness_after_separator_20261022.md)。数学状态截面 **2026-10-21 20:54:22 UTC**，两小时窗口 **18:54:22–20:54:22 UTC**（香港时间 02:54:22–04:54:22）。固定目标、完整几何和单位入射以 [PROBLEM](../../PROBLEM.md) 为准，当前 3C＋3U 方向以 [GUIDANCE](../../expert_guidance/GUIDANCE.md) 为准。

**本轮没有获得可投入证明工人的新唯一性探针，推荐数为 0。** 精确 Helmholtz 测试的线性相干叠加仍是完整远场的已有配对；同点乘积和相干压力确实出现了对角符号不控制的交叉项，但它们分别保留完整比较体源、横向混合导数和外壁缺陷。本次算出了最小的两个精确复指数测试的这些项，没有找到迫使其消失或给出排除符号的原源机制。这不是说全部相干测试代数冗余，也不是说所有边界测试不可能。

本文的新增公式和判断均为 **ADVICE／未验证推导**，不是 fact graph 前驱。没有启动 actor、派工、提交 gate、运行数学脚本或改动共享记忆。已读技能 [assessing-genuine-mathematical-progress](/home/ddd/src/Pharos/agents/skills/main/math/assessing-genuine-mathematical-progress/SKILL.md)，按其标准作下文独立评价；不执行属于 main 的分配或路线板修改。

## 1. 已接受的新输入到底关闭了什么

本次通过绑定本项目的 `fact_get` 回读 **a1c9940f513ccd0d 完整陈述**，并读取 verification **26f2ca99739ba105**：接受时间 20:38:32.171804 UTC，correct，critical errors/gaps 为空，write_error 为空。它的结论不是任意有限权窗，而是：原 k、d 预先固定，固定 ε＝1/1000、0＜δ≤ε/40000，先一次选择 459d8bd60c5aab79 的同一实际根序列；存在一个有限 K_all，使每个后续成员同时满足

\[
 \Delta P(0,a)=0\quad(\forall a),\qquad
 b^T\Delta P(\tau,a)b>0\quad(\forall\tau>0,\ a\in S^1,\ b\in\mathbb R^2\setminus\{0\}).
 \tag{1}
\]

两壁严格嵌套、解析、严格凸，边界及完整外域连通；两场各自确为同一个系数一原平面波的完整响应。陈述还保留全部 t≥T_g 的定量下界、完整内壁及负外法向集合构成的 B_K，以及固定有限弧菜单。不能在压力参数之后重新选择几何、根、δ 或相位。

故精确定义的普适 **S_W 已被否定**，该有界辅助程序完成。零权矩阵只匹配复后向散射和两个实动量分量；该事实**不声称完整 F 相等，也不声称完整 F 不相等**。不能从它推出原题反例或原唯一性失败。459d 的同族选择和 f5e1683a4b201c5b 的完整实际源估计是本结论的真实前提；f5 的有限解析正曲率参考族／紧位似／高频范围不变，不能转成任意原等数据对上的估计。

f6548348a72fbee7 的完整陈述及证明 A–D 同样已回读。其严格环域 Gram 用的是 **完整外迹 T＝0**；(1) 中的零权平衡只消去外缺陷的无权积分，不能消去缺陷本身。下面始终保留这一区别。

## 2. 合法测试、完整原源及线性相干的准确范围

令 L＝Δ＋k²，\(\Phi_k(x,y)=\tfrac i4H_0^{(1)}(k|x-y|)\)，c_k＝e^{iπ/4}/√(8πk)，\(S_\Gamma q(x)=\int_\Gamma\Phi_k(x,y)q(y)ds_y\)。材料法向指向流体，q_i＝∂ν_i U_i，U_i＝p＋s_i，p＝e^{ikd·x}。将 U_i 在自己的材料内置零，记为 \(\widetilde U_i\)，则

\[
 W=\widetilde U_1-\widetilde U_2
   =S_{\Gamma_2}q_2-S_{\Gamma_1}q_1,
 \qquad LW=q_1\,ds_{\Gamma_1}-q_2\,ds_{\Gamma_2}=:\mu_q.
 \tag{2}
\]

若完整远场相等，W 在共同无界外域为零，因而紧支撑。**隐藏共同流体内仍是 U₁−U₂；不赋予零值。** 对任意光滑测试 φ，分布 Green 式为

\[
 \langle\mu_q,\varphi\rangle=\int_{\mathbb R^2}W L\varphi\,dx.
 \tag{3}
\]

这给一般非嵌套情形的全源账本，未切去隐藏胞腔。没有完整等 F 时，取包围两壁的 B_R，右边必须另加
\(\int_{\partial B_R}(\varphi\partial_rW-W\partial_r\varphi)ds\)。增长复指数下不能令这个外圆项自动消失。

本轮明确允许的精确测试是

\[
 \varphi_r(x)=e^{\zeta_r\cdot x},\qquad
 \zeta_r\in\mathbb C^2,\quad \zeta_r\cdot\zeta_r=-k^2,
 \qquad v=\sum_{r=1}^m c_r\varphi_r .
 \tag{4}
\]

点积是复双线性，c_r 为任意有限复系数，测试在完整比较域邻域内无奇点；不要求它们出射。它们只是数学测试，**物理场始终是原 U₁、U₂**。不将 v 作为新实测入射，也不把 vU_i 冒充齐次 Helmholtz 场。

由 (3)，每个 φ_r 满足 \(\langle\mu_q,\varphi_r\rangle=0\)，其任意有限线性叠加没有新增约束。这也直接来自完整远场：

\[
 F_i(\theta)=-c_k\int_{\Gamma_i}e^{-ik\theta\cdot y}q_i(y)ds_y.
 \tag{5}
\]

以 \(\vartheta(t)=((t+t^{-1})/2,(t-t^{-1})/(2i))\)、t∈C* 参数化 \(\vartheta^2=1\)，紧壁积分是 t 的全纯函数；单位圆上的相等延伸到整个 C*，覆盖 (4)。这只是**观察变量**延拓，不是入射列的延拓，更不是有限点源 Green 响应提升。

令 A_{i,r}＝∫Γ_i q_iφ_r。等 F 已使 A_{1,r}＝A_{2,r}，所以
\(A_{1,r}\overline{A_{1,s}}-A_{2,r}\overline{A_{2,s}}=0\)
以及有限相干强度比较都只是这些已知线性等式的代数后果。与之不同，**同点** φ_r\(\overline{\varphi_s}\) 不能免费当作另一个精确测试。

## 3. 同点交叉乘积支付的是体源，不是一个新的零式

置 \(\kappa_{rs}=\zeta_r+\overline{\zeta_s}\)，则

\[
 L(\varphi_r\overline{\varphi_s})
  =(\kappa_{rs}\cdot\kappa_{rs}+k^2)e^{\kappa_{rs}\cdot x}
  =(2\zeta_r\cdot\overline{\zeta_s}-k^2)e^{\kappa_{rs}\cdot x}.
 \tag{6}
\]

完整等 F 时的准确新写法因此是

\[
 \int_{\Gamma_1}q_1e^{\kappa_{rs}\cdot x}ds
 -\int_{\Gamma_2}q_2e^{\kappa_{rs}\cdot x}ds
 =(\kappa_{rs}^2+k^2)\int W e^{\kappa_{rs}\cdot x}dx.
 \tag{7}
\]

系数为零的特殊情形回到 (4)；不为零时 (7) 是完整比较场的体矩。原 W 复值，任一实际实相位也不保证在高谱比较域内同号。没有依据从 (7) 推出右边为零、有固定符号或小于某个已知正量。双测试乘积至多把离开特征壳的源变换与 W 的变换联系起来，保留了本来就存在的未知体场。

严格嵌套时还可在有限环域 \(A=\Omega\setminus\overline D\) 上写清离根项。记 Γ＝∂D，Σ＝∂Ω，T_c＝U_D|Σ，N_c＝∂ν_Ω U_D|Σ，J_c＝N_c−q_Ω＝Λ_out T_c。直接对 U_D、φ 用 Green 公式得到

\[
 \int_\Gamma q_D\varphi\,ds-\int_\Sigma q_\Omega\varphi\,ds
 =\int_A U_D L\varphi\,dx
   +\int_\Sigma(J_c\varphi-T_c\partial_\nu\varphi)ds.
 \tag{8}
\]

故 (7) 的环域离根版还须加
\(\int_\Sigma[J_c-(\kappa_{rs}\cdot\nu)T_c]e^{\kappa_{rs}\cdot x}ds\)。J_c 是同一外壁对实际迹 T_c 的完整出射响应；不是自由密度。零权平衡不杀掉此项。这与 R013 已审的完整外零环源身份一致；没有跨过旧身份的未付排除箭头。

## 4. 相干压力：最小两个精确测试已经带回横向项

先把 f654 的矩阵应力写成可直接检查的全乘子形式。令 H＝(Re U_D, Im U_D)^T，H_i＝∂_iH，定义

\[
 \mathbb T_{ij}=H_iH_j^T+H_jH_i^T
 -\delta_{ij}\left(\sum_m H_mH_m^T-k^2HH^T\right),
 \qquad \sum_i\partial_i\mathbb T_{ij}=0.
 \tag{9}
\]

Σ 上 T＝H|Σ、N＝∂ν_ΩH、Q＝(Re q_Ω, Im q_Ω)^T、S＝∂ℓT。对任意光滑向量乘子 X，令

\[
 E_X=(X\cdot\nu)(NN^T-QQ^T-SS^T+k^2TT^T)
       +(X\cdot\ell)(NS^T+SN^T).
 \tag{10}
\]

完整恒等式是

\[
 \mathcal P[X]:=\int_\Sigma(X\cdot\nu)QQ^Tds
  -\int_\Gamma(X\cdot\nu_D)Q_DQ_D^Tds
 =\int_A\sum_{ij}(\partial_iX_j)\mathbb T_{ij}dx
   -\int_\Sigma E_Xds .
 \tag{11}
\]

推导只是对 X_j\(\mathbb T_{ij}\) 取散度；Γ 上 H＝0，Σ 上 ∇H＝νN＋ℓS。复 X 按线性延伸解释，实际实乘子取其 Re／Im。尤其 N−Q 是 Λ_out T_c 的实化，**NN^T−QQ^T 同时含源—响应交叉项和响应平方项**。将它换成仅 (N−Q)(N−Q)^T 是错误的。

固定正交单位 a、e，写 s＝a·x、t＝e·x，取任意 τ＞0 和

\[
 \beta=\sqrt{k^2+\tau^2},\qquad
 \varphi_\pm=e^{\tau s\pm i\beta t},\qquad
 v=c_+\varphi_++c_-\varphi_-,\qquad
 g(t)=|c_+e^{i\beta t}+c_-e^{-i\beta t}|^2.
 \tag{12}
\]

这两个测试**各自精确满足** Lφ＝0。取 X＝a|v|²＝a e^{2τs}g(t)，其压力正是按原 a 法向加权的相干强度。记
\(S_a=2H_aH_a^T-\sum H_mH_m^T+k^2HH^T\)。由 (11)，对任意原实际嵌套对均有

\[
 \mathcal P[a|v|^2]
 =2\tau\int_A e^{2\tau s}g S_a
  +\int_A e^{2\tau s}g'(H_eH_a^T+H_aH_e^T)
  -\int_\Sigma e^{2\tau s}g E_a .
 \tag{13}
\]

最后一项就是完整外迹缺陷，没有删除任何实际源。只有假想完整匹配 T＝0 时，才有 N＝Q、S＝0、E_a＝0。此时置 V＝e^{τs}H，对每个实相位先积分分部再极化，得到

\[
 \boxed{\mathcal P[a|v|^2]
 =4\tau\int_A g V_aV_a^T
    +\int_A g'(V_aV_e^T+V_eV_a^T).}
 \tag{14}
\]

校验：V 满足 ΔV−2τV_a＋(k²＋τ²)V＝0 且两壁零迹。标量化后乘 gV 积分，得到
\(\int g(|\nabla V|^2-(k^2+\tau^2)V^2)=\tfrac12\int g''V^2\)；这恰好抵消从 (13) 转到 (14) 的全部质量项。g 为常数时 (14) 回到 native f654 的严格 Gram。g 非常数时，标量被积二次型对 (V_a,V_e) 的系数矩阵是

\[
 \begin{pmatrix}4\tau g&g'\\g'&0\end{pmatrix},
 \qquad\det=-(g')^2.
 \tag{15}
\]

因此非负 g 不使原来的正平方证明继续成立。这里**没有**从局部不定性推断存在某个原实际匹配对使积分为负；PDE 和边界仍有关联。准确停止处是：要获得新的必要正性，必须另证对该关联的混合项控制。

把这一点写成两测试块更直观。固定实 b，h＝b^TH，V_b＝e^{τs}h，β_±＝±β。令

\[
 P_{rs}^{(b)}=\int_\Sigma(a\cdot\nu)e^{2\tau s+i(\beta_r-\beta_s)t}(b^TQ)^2ds
 -\int_\Gamma(a\cdot\nu_D)e^{2\tau s+i(\beta_r-\beta_s)t}(b^TQ_D)^2ds.
 \tag{16}
\]

在 T＝0 下，(14) 的极化给

\[
 P_{rs}^{(b)}=4\tau G_{rs}^{(b)}
             +2i(\beta_r-\beta_s)B_{rs}^{(b)},
 \quad
 G_{rs}^{(b)}=\int_A e^{i(\beta_r-\beta_s)t}(\partial_aV_b)^2,
 \quad
 B_{rs}^{(b)}=\int_A e^{i(\beta_r-\beta_s)t}\partial_aV_b\partial_eV_b.
 \tag{17}
\]

G 确是导数函数的 Hermitian Gram；P 还有明确的混合项。两对角项均为 D_b＝b^TΔP(τ,a)b，非对角为 C_b 及其共轭。若主张 P 半正定，真正需要的是 |C_b|≤D_b；**该主张尚未成为本方法已证的匹配必要条件**。普通 Cauchy–Schwarz 还留下横向导数能量，不能免费给出这个阈值。把 (17) 的 B 项移走再宣布 G≥0，只是恢复一个对实际函数自动成立的 Gram 恒等式。

这已经回答“是否增加信息”的两个层次：相干压力条目不是对角正性的不带代价推论，可能比对角符号承载更多混合信息；但本次没有证明一个有用的相干正性定理，更没有原源强迫违背它的见证。不能把待证的 |C_b|≤D_b 和待证的相反不等式一起列成新路线，然后称困难已降低。

## 5. 两种补充核对：梯度乘子与非梯度 Wronskian

**梯度乘子。** 对任意光滑实 f，用 X＝∇f 并把 Δf 项积分分部，(11) 等价于

\[
 \mathcal P[\nabla f]
 =\int_A\left[2\sum_{ij}f_{ij}H_iH_j^T-\frac12\Delta^2f HH^T\right]
 -\int_\Sigma\left[E_{\nabla f}
   +\frac{\Delta f}{2}(TN^T+NT^T)
   -\frac{\partial_\nu\Delta f}{2}TT^T\right]ds.
 \tag{18}
\]

复 f 可线性延伸。f＝φ_r\(\overline{\varphi_s}\) 时所有导数都由 κ_rs 给出；f＝|v|² 虽非负，Hess f 和 Δ²f 没有相应正性。外迹为零只去掉边界行，不去掉体内第二项。

还应区分**完整数值**与**符号集合**：设向量矩阵分布
\(\mathcal M=\nu_\Omega QQ^Tds_\Sigma-\nu_DQ_DQ_D^Tds_\Gamma\)。全部对角压力值给出
\(\langle-\operatorname{div}\mathcal M,e^{\eta\cdot x}\rangle
=|\eta|\Delta P(|\eta|/2,\eta/|\eta|)\)
（η 为非零实向量）。紧支撑使该变换整，全实 η 的**值**决定复 κ 上的梯度测试值。对角压力的**正号**则不能解析延拓成块正定性。这一点已在 weight_transform_architecture.md 明确出现；本次不计为新发现，也不将其误用于非梯度向量场的散度自由部分。

**确实不同的非梯度测试也作了一次有界核对。** 不再增加权窗，改取两个精确测试的 Wronskian 向量

\[
 X_{rs}=\varphi_r\nabla\overline{\varphi_s}
          -\overline{\varphi_s}\nabla\varphi_r
       =c_{rs}e^{\kappa_{rs}\cdot x},\quad
 c_{rs}=\overline{\zeta_s}-\zeta_r,\quad c_{rs}\cdot\kappa_{rs}=0.
 \tag{19}
\]

这里 div X＝0，通常不是梯度测试；合法实乘子取 Re X 或 Im X。将其直接代入完整 (11)，得到

\[
 \mathcal P[X_{rs}]
 =\int_Ae^{\kappa_{rs}\cdot x}
 \left[(\partial_{\kappa_{rs}}H)(\partial_{c_{rs}}H)^T
       +(\partial_{c_{rs}}H)(\partial_{\kappa_{rs}}H)^T\right]
 -\int_\Sigma E_{X_{rs}}ds.
 \tag{20}
\]

其 k² 质量行因 div X＝0 而抵消，留下剪切配对。二维实对称梯度的迹为零，非零时两个特征值异号，故仍无自动有号体项。T＝0 不增加新符号。这个核对与单轴双权 Gram 的变量不同，但停止在同样明确的原源控制缺口；没有因此再命名一个普适分离器。也未重做兄弟 sub5 的原盘配对导数／Green 返回能量。

## 6. 两个指定原生反检验

| 检查 | a1c9940f513ccd0d 的同一原入射实际对 | d485c004149d13c6 的原子多波零环对 |
|---|---|---|
| 原量词 | k、d、单位 p、严格嵌套及完整连通几何都满足；已知 Z 与全部对角正性；未给完整等 F | 任意固定 k；有限正反向对称原子 μ_M，实际总场 v_M 是实的有限 cos 和；其入射不是原单个复平面 |
| (3)／(7) 的紧支撑前件 | 尚不能用：W 在外部可能非零。必须用有外圆项的版本或环域 (8) | 实际散射均为零，W＝v_M1_A 非零且紧支撑；全部源和全部环域共振均真实存在 |
| 相干压力 | (13)、(18)、(20) 的外迹缺陷必须保留。事实不供 C_b 或其模长不超过 D_b 的界，也不供相反的界；不臆测相干块的实际符号 | T＝0，线性 exact-test 配对均抵消；乘积体项照 (7) 精确支付。不得把它删成零 |
| 检查“非零测试必严格正”的过强说法 | 只接受原生已经证明的对角两个实相位严格性，不能升级 | 可合法取数学测试 v＝v_M 本身；f 为 v_M 的模平方，在两壁上 f＝∇f＝0，故 \(\mathcal P[\nabla f]=0\)，q 却沿零环非零。这是现成原生例对源盲严格性的检查，无需新构造 |
| 不能越过的范围 | 全权正性既未恢复完整匹配，也未排除匹配；该例没有检验所有可能相干源条件 | H＝(v_M,0)^T 只有一个实相位；不反驳明确需要原单复平面所强迫两实相位独立的定理，更不是原题 C |

d485 的完整陈述还给：相邻 J₀ 零环时，所有 s＞1/2 的 H^−s 完整匹配核恰为 Cμ_M，L² 核为零。它说明有限维、平滑算子或实解析壁不自动清除奇异入射核；本报告没有把这个旧结论重算成本窗口进展。相干测试若要利用原单原子入射的特性，必须给出原源上的新约束，不能由“只有一个入射”这句话替代。

两项反检验同时保留了可能性：a1 不证明所有新测试都失败；d485 不证明原题是假。它们精确排掉的是删迹、删体项、把相干强度当正测度积分，以及没有使用原输入范围的普适排除。

## 7. 与既有失败的逐项排重

| 既有输入 | 本次的差别及未越过的断点 |
|---|---|
| weight_transform_architecture.md；crossweight_source_feasibility.md | 已经区分 Laplace 正号与块/Hankel 正性；已得到含质量 C、斜相位流 J、完整外缺陷 D(u＋v) 的修正 Gram。不能再派“添加两个权并极化”的任务。本次 (12)–(17) 加入两个**精确** Helmholtz 载波，显露横向混合项；未得到控制它的新源输入。 |
| plane_annihilator_boundary_source_audit.md | 两完整边界算子确实识别 Cq_Ω；单壁严格辐射 Gram 也真实。没有给它与完整环域法向像的零交会。相干源振幅的代数平方仍不补这一交会；本轮不重做该算子的指标／被动性。 |
| R012／两色源测试 | 单色全核点极归一化是正面已审工具；两色合并封口后另一色完整正常配对仍补偿。有限相干叠加没有把两个不同测试变成一个同时消全核的测试；(2)、(7) 保留全源支付。 |
| R013／完整实际纤维 | 有限纤维、共同芽刚性、包含极小成员保留；合法外零环一旦存在已满足完整 Green 身份。有限或极小不变成单例、共同最小或平滑选择器。 |
| R014／R017 | R014 的精确线性余核及实际重放不是抽象算子例；要用其非零原负载配对仍需同一解平滑空间的非线性余项。R017 的完整秩／真实反向共同等距限制保留，不把测试载波当额外物理相位以增加核维数。 |
| global_source_architecture_1845.md；post_source_original_goal_audit.md | 已指出原单壁源选择不等于跨壁排除。2c/f5 的高阶实际源构造现在已付，不能反复列成缺口；其限定族的误差控制没有供应任意原对中 (14) 的混合项符号。 |
| fixed_single_measurement_primary_refresh.md | 仍保留曲率帽域／局部系数抽取工具的条件范围。这里完全没有使用“一个无穷方向主项相等 ⇒ 有限点源 Green 核相等”的未付提升。 |
| C093–C095 | 一般解析局部输入实逆、同一个 p 下有限真实远材料实现局部照射、同一有限配置的联合反馈／度数，都是正面机制。它们要求新 U 断言真正使用完整单 Jordan 源支撑来排除补偿。本报告只使用二维全源公式；不把其三维分离材料端点或远环面尺度导入二维事实。 |

R001 的完整胞腔、隐藏流体和涡旋，R002 非零 incoming Hardy 类与焦点限制，R004 有号模态／仿射排除，R007–R008 的已付局部继续和全有限双坐标基底对数界，R009 原源矩，R010 五阶交点限制，R011 计数／X0 谱装填，R015 径向带，R016 条件全二重核控制均保留其准确范围。这里没有以新的否定诊断抹去它们，也没有把已有条件端点重新登记为本轮定理。

## 8. 原目标的两小时评价与当前还缺什么

以下类别针对 **18:54:22–20:54:22 UTC** 中对固定原目标的实际推进。W 的 2c、243、c5、f5、a1 在窗口内；e046、209、842 及 M 的 45／62 在窗口前，不能重复计入新增。评价不按接受数量、任务数或稿件长度。

| U 路线 | 评价 | 本窗口的内容与首个未付项 |
|---|---|---|
| W／已结束的 S_W 分离器 | **modest but real progress** | 完整原源、全角统一桥和最终同一成员的全正权结论共同给出确定的路线反证；满足新理解、关键辅助困难消除及跨过旧全权断点。它关闭的是错误的普适分离断言，未把原跨壁排除变成技术余项。 |
| M／原源、原盘和 Mixed | **lack of progress**（指新增原目标证明进展） | 45／62 仍是强基线。20:42 作者稿给出零损失下端点半矩、径向 H^(1/2)、exp(R/2)∈H¹、正 Green 能量的准确等价，纠正旧奇异原子反检验的适用性；值得保留。但尚无有限能量上界，等价改写不计为核心降难；新 finite-coordinate 与 integrated-energy 探针仍未测试。 |
| H／完整法向像 | **lack of progress** | 完整任意重数源像和单壁源直线都在；本次没有对两者的相对位置给出新见证。 |
| T／非嵌套完整几何 | **lack of progress** | R001／R010／R011 的已审控制保留；新的环域测试没有处理所有完整颜色胞腔的源补偿，更不能删隐藏流体。 |
| P／相位、电流 | **lack of progress** | 既有涡旋和严格辐射 Gram 保留；(14)、(20) 暴露剪切／混合项，未得到其原源有号控制。 |
| I／有限原纤维 | **lack of progress** | 仍缺能连接或排除第二孤立成员的合法操作、全局单射或有符号计数；相干 Green 身份没有提供这些。 |
| O／角向算子 | **lack of progress** | d485 是窗口前真实反检验；原单方向 delta 的特殊源限制仍未供应。相干数学测试不增加已测入射列。 |
| A／解析零壁、反射 | **lack of progress** | 焦点／incoming 类／已付零壁解析性保留；没有新的不相消全局返回关系。 |
| S／谱与正超解 | **lack of progress** | 仍缺原量词下独立的正 host 或谱上界，不能用共振比较域上的正性作为假设。 |
| Q／实节点除法 | **lack of progress** | 没有获得两实相位的完整实零集包含及全局过渡条件。 |
| G／原场 CGO、Carleman | **lack of progress** | 精确 CGO 测试合法；(7)、(13)、(18) 的源项并未消失。新相干推导是边界诊断，不是完成了有号消费者。 |
| L／方法总目 | **lack of progress** | 已分入 A/S/Q/G；没有独立的新承重定理，不能重复计分。 |

M 的 AUTHOR 新诊断不应被遗漏。用其原盘记号 Z、W、原半径 r_n、固定人工界 |Z|＝B，报告精确指向

\[
 \sup_n\int_{r_n\Delta}\mathcal G_{B,r_n}
       |W-\bar a_0|^{-3/2}|W'|^2dA<\infty.
 \tag{21}
\]

\(\mathcal G\) 保留原完整圆周终端的所有离开／返回，不是换测度后的局部穿带量。作者还保留了两原源微分行的未除分母恒等式 \(\mathsf D|W'|^2=\mathsf N|Z'|^2\)，包括分母零点。上述等价和微分诊断为 **962e0aa54fa895ab／report 204221Z 的作者结果**，本次没有验证成新事实。(21) 的有限性仍未证；即使以后成立，也只支付一个增长／积分接口，不能自动消去 R012 的两色源补偿或 62 的正 Mixed 均值。

三个新 C 构造是用户授权的原题工作，均按未测试探针处理：实际双壁根、连通远照射、完整局部谱种子各有未付接口。它们不是“原命题已假”的证据，也不由本助手接管或评分为完成。

U 目前真正缺的是一个**由原单位平面、完整单 Jordan 实际源产生的可检验关联或定量控制**，并能与同一假想匹配的完整反馈产生冲突。已有准确参照是 R014 的独立构造余核见证及原负载配对；推广须支付它自己的几何覆盖和非线性误差。仅把目标写成“源不在完整法向像”“Mixed＝0”或“存在一个相干分离泛函”，没有降低困难。

本次相干探针只把所欠项定位得更准确：线性振幅无需再证，同点乘积欠体场，最小双 CGO 压力欠 (17) 的混合导数关联，离根时还欠全部 (10)。**没有取得它们的控制，故未降低 U 的关键困难。** 原源的正问题可计算或构造到任意固定阶，也不等于这些跨壁控制已存在。

## 9. 交接与再访门槛

**本轮具体建议：新工人探针 0；不为 (7)、(14)、(18) 或 (20) 单独开恒等式 gate。** 不再扩 W 权窗、参考体或实相位最小化；不把“证明某个核负方向必存在”作为缺少独立机制的新任务。

本结果可作为后续提案的入口检查，而不是新的等价任务清单：若某个已有工具确实给出 (17) 中原实际混合项的定量符号／严格余量，须展示其在假想 T＝0 时仍有非空作用，并保留原两实相位、全壁和任意核重数；若走 M，须控制 (21) 的**原**返回能量或完整源相关性。只有出现这种独立输入，才有理由再次评估相干源消费者。当前 max2 的端渐近和 sub5 的积分能量各自继续其已授权问题，本报告不重复派发。

## 阅读和证据账本

- 已读指定任务、当前 PROBLEM／GUIDANCE、OPERATOR 当前方向与语言偏好；材料中的本次用户原话已回读。home 内没有独立 PROBLEM，依本任务读取指定项目根文件，没有自设目标。长 OPERATOR 旧阶段段落未作为当前指令。
- ROUTES 读取当前头部、W 变换／双权历史及各 U 路线机制；截至 20:47 头部的实际 3C＋3U 交接已补读。2010 checkpoint 读取开头目标、关键原生事实和路线概况，未冒称重新逐行读其复制的长板。
- 原生完整陈述：a1c9940f513ccd0d、f6548348a72fbee7、d485c004149d13c6、45afb76ace565c1e、62d3bf00a06845a8。f654 证明 A–D 已读；a1 完整 proof 已取得，实际阅读陈述、源契约及 §8–10 消费者／范围段，不声称本次重新独立审完 §§2–7 的长几何／相位证明。验收依据是原生记录，不是本助手补签。
- 完整阅读 weight_transform_architecture.md、crossweight_source_feasibility.md、global_source_architecture_1845.md、fixed_single_measurement_primary_refresh.md；plane_annihilator_boundary_source_audit.md 读取数学主体至历史对照；post_source_original_goal_audit.md 读取源范围、消费者和逐路线评价。未将旧报告中的 W-open 或 C-human-closed 当作当前状态。
- history_r017_interfaces.md、planar_positive_history_coverage.md、c093_c095_positive_interfaces.md 按上文机制和范围定向读取；没有宣称本轮重读或重验其全部原始祖先证明。它们是保留原审查范围的历史基线，不冒充新增 native 前驱。
- max2 的 worker_report/max2/20261021T204221Z.md 读取结果、§3、§5、§6 的完整导数／分母段及 §8；未读 worker-local memory，没有接管其后继渐近证明。GM 检索核对作者状态及自然释放。
- 最初显式 project 参数的原生读取返回工具错误，改为已绑定项目的无 project 调用即成功；不将错误说成事实缺失或 verifier 停机。
- 本轮不引入新的外部数学定理；(2)–(20) 的新增部分由明确的分布配对、乘积法则和有界域积分分部给出，仍为未验证建议。没有新文献搜索、数学计算、额外 actor、对外消息或发布，没有改动原问题、模型、账户、Goal、事实图、全局记忆或旧报告。
