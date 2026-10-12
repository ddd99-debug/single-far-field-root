# 第四阶段 N 路线独立复核：完整分量源确有增量，原固定对排除仍缺独立估计

审阅日期：2026-10-12。审阅对象是固定终场 `d8232887f120456e0b8023d22c08371d3983a63e` 及其完整阶段索引指向的固定数学版本。本文只评估 N 及必要的历史依赖，不代替 X 复核，也不把 Pharos 的原生 `correct`、本次人工式文本审阅、数学新意和专家终审混为一谈。

## 1. 主要判断与状态

**N 本轮做出了可以复用的完整源分析，但尚未找到能够排除一个固定原假想同数据对的新机制。** 工作比上一轮更明确地围绕真实单位平面波、完整双壁、所有零片及其实际源展开；这属于正确方向上的技术积累。与此同时，终场最重要的等式仍是原 PDE 与源表示的必要关系，尚无来自另一项独立物理或几何约束的相反估计。不能把“已经把所有项写全”解释为“只差计算就能证明 N”。

本轮共新增 7 项原生接受事实，是终场汇总的全项目数字；其中 N 路线有下列 **3 项**。N25 不在其中。

| 对象 | 原生状态 | 本轮相对上一终场的实际变化 | 不应扩大到的结论 |
|---|---|---|---|
| N16 → N17，`184062570f94c998` | `correct`，计入事实图 | 上一轮完整稿得到本轮完整复核；证明正文逐字节未变 | 未证明完整兼容核的源正交；未支付趋近内壁的统一估计；未排除原对 |
| N21 → N22，`d3f5f9ce49d040a2` | `correct`，计入事实图 | 完整实际帽面、底面、边缘源及全部有限阶递推；明确尖锐截断后的衰减与正则性限制 | 未给出新的帽面源反号；不能用未截断源的指数衰减直接推出实际截片的指数衰减 |
| N23 → N24，`a47c11bc04d476f2` | `correct`，计入事实图 | 实际固定场的全壳正部与振幅正测度，含完整物理壁及临界壁点排除；保留所有源余项 | 不是 N16 的变分场全壳延拓；正测度不使余弦核变正；没有逆向不等式 |
| N25 完整分量源、相位形式、谱预算 | `UNVERIFIED` 作者稿；本轮 `fact_submit` 为 0 | 全部真实非零分量的振幅源和复源，明确零片两侧相加与相消；组合已有谱和相位机制 | 不是第 8 项接受事实；不是一般 N 唯一性；谱计数不能宣传为首次发现三方向机制 |

以上状态据终场 [KEY_PROOFS][terminal-key]、相应完整原生审查回执及 [N25 ROUND_REPORT][n25-report]。我对完整 N22、N24、N25 原文逐节作了数学审阅，**在明确的陈述范围内未发现需要报告的实质证明错误**；这不等于替 N25 完成新的原生验收。

**最需要纠正的历史定位：**旧 B01 已明确证明实际失配分量的 `λ₁ < k²` 与 `λ₃ ≤ k²`；旧 C006 已证明相位能量的均匀推送、整个相位形式，甚至全局开根后的 `2ν−1 / 2ν+1` 指数；C081 已把粗糙实际分量、非零相位周期和有限谱预算组合起来。本轮新的完整源局部化值得保留，但不宜以重复的相位或谱基本机制作为一般唯一性的主要进度指标。

## 2. 固定原对、符号及真正的目标

令 `L = Δ + k²`，`k > 0`，入射波为固定方向、系数严格为一的 `p(x)=exp(ik d·x)`。严格 N 假想对为两个原障碍 `D₋ ⊂⊂ D₊`，其完整复远场相同。实际内障碍总场 `U` 在壳层 `Ω=D₊\overline{D₋}` 中满足

\[
LU=0,\qquad U|_{\Gamma_-}=U|_{\Gamma_+}=0.
\]

`q=∂ν₋U`、`r=∂ν₊U` 的法向均指向各自材料的外侧，因此完整壳层复源的符号是内壁 `+q`、外壁 `−r`。同一个实际 `q` 产生

\[
U(x)=p(x)-\int_{\Gamma_-}\Phi_k(x-y)q(y)\,dS_y,
\quad \Phi_k(z)=\frac{e^{ik|z|}}{4\pi|z|},\quad L\Phi_k=-\delta.
\]

外壁 `r`、内部规则零片的法向导数以及各分量的边界相位均由这个 `U` 决定。不能独立选取它们，不能抹掉 `ik(d·ν)p`，也不能拿任意 Helmholtz 场、自由边界源或任意正测度替代。

一般 N 所需的下一步仍是：**假设这个原固定对存在，从同一个实际场的两项已证明约束推出矛盾。** 证明一个线性化核小、分量数有限、源表示唯一或同一式子的另一种写法，均不会单独排除孤立的原同数据对。

## 3. N16 本轮接受了什么，仍未接受什么

本轮 [N17/PROOF.md][n17-proof] 与上一终场 `df89ead2.../N16/PROOF.md` 完全相同：31,093 字节，SHA-256 为

`33531376b4fb89260832e2c6fb1be4863cba0ca44dc48ec39383e296fdc839c6`。

上一轮已完整读正文、陈述及承担零集几何的 Bierstone–Milman 原文。本轮进行了逐字节同一性检查，读了新的完整回执，并全文读固定原对消费者与源反号筛查；没有把再次入库称作新增证明正文。

定理的确处理了**紧内部**的所有实际零层、规则片的全部两侧、低维异常集、每个非零分量、任意真实 `L²` 内壁源球上的一致全极限。零片的相位跳跃和源核符号保留完整，不是假设零点横截后只算普通点。完整原生回执为 `correct`，没有终局错误或缺口记录。[N17 回执][n17-verification]

它仍明确保留

\[
\mathcal H=\ker \mathcal A\subset L^2(\Gamma_-;\mathbb R),\qquad
\mathcal H_0=\overline{\mathcal H\cap C^\infty}^{L^2},
\]

以及未证明的点源正交条件

\[
\Im\!\left(q(\cdot)P(X,\cdot)\overline{\partial_nU(X)}\right)
\in\mathcal H_0^\perp\qquad(X\text{ 在内部规则零片上}).
\]

不能把 `H₀` 换成全部 `L²` 核 `H`，不能把“刚体控制使缺陷消失”提升为“所有兼容控制都使缺陷消失”。全体相位测试及全体相容源上的缺陷为零，与该源核正交等价；等价改写本身未证明其任一端。

更重要的是，即便这个内部正交条件成立，外壁原始可除条件、内壁附近全壳估计和**原固定对排除**仍是不同任务。N24 后来处理的固定 `U` 振幅测度不能自动填补含 `v_h` 的 N16 全源球壁面极限。

### 本轮固定原对消费者比此前清楚，但反向不等式尚无来源

[FIXED_PAIR_CHAIN][n17-consumer] 和 [SOURCE_SIGN_SCREEN][n17-screen] 保留完整原入射，设 `U/p=1−Ψ`、`A=Re Ψ`、`B=Im Ψ`、`T=(A−1)₊`。旧非零周期机制使每个实际完整非零分量中相应超调非空。完整弱式给出

\[
\int_C T\,\partial_dB
=-\frac{1}{2k}\int_C|\nabla T|^2<0.
\]

若另能由真实源证明至少一个完整分量上左侧非负，便有固定原对矛盾。这是合格的**目标消费者**，但本轮没有证明该反向估计。把它命名为 TW 并不产生证明机制。单独对 `A` 用标量最大值原理无效，因为方程仍耦合 `B`；双壁完整辐射通量又相互抵消。

一阶局部通用 Helmholtz 对称算子的筛查把保留入射波的方向限制到已知平移与绕入射方向旋转。其量词是特定的一阶通用局部算子，不是对所有非局部、原对专属控制核的穷尽定理。

## 4. N19–N22：帽面路线的有价值结果主要是完整性与方法界限

完整读 [N19 支撑平面推导][n19]、恢复审计、[N21 v2 / N22 接受证明][n22-proof]、陈述、回执及相关主线程备注。这里保留实际非零平面入射质量、传播频率、擦边频率、倏逝尾，以及实际帽面、底面、边缘。

### 4.1 正通道能量并没有消灭帽面干涉

在原壳内选择合法规则切片，令实际紧支撑迹为 `u=1_E f`。完整上半空间表示给出

\[
0=Q(u)+M_E,\qquad Q(u)>0,\qquad M_E=-Q(u)<0.
\]

其中 `M_E` 是真实完整帽面源与底面迹的配对，不是可以忽略的误差。全平面通量的正性不能推出局部截片通量正性；局部化后保留了完整混合项。证明 `M_E>-Q(u)` 会构成矛盾，但现有源恒等式恰好给等号，没有该独立估计。

### 4.2 本轮接受的实际帽面等式与有限阶层级

零延拓帽面场的分布源为

\[
LW=-r\,\delta_\Sigma+(1_Eg)\,\delta_0+u\,\delta'_0.
\]

底面偶极项没有丢；这一三维延拓没有凭空添加另一条边缘 δ 项。平面上 `Δ_y u` 本身的边缘源另有完整表达，两种分布计算没有混淆。

对实际指数权帽面源，完整抵消给 `S=-û`，以及保留所有边缘量的递推

\[
\widehat u
=\sum_{j=0}^{N-1}\alpha^{-2j-2}B_j+\alpha^{-2N}F_N.
\]

这里每个 `N` 有实际有限余项界，没有把它变成未经控制的无穷级数。实际增长方向的完整帽面量只得到统一 `O(τ^{-1})` 上界，不能从某个几何最高点的实指数增长推断完整复杂相位积分必有增长下界。

### 4.3 这条衰减障碍不是“尚未算出常数”

未截断实际散射场的高切向频率受正高度间隙控制。乘上尖锐截片 `1_E` 后，频域成为卷积，低频和原平面波进入完整高频尾；原指数衰减不能原样搬过去。

接受证明进一步给出非零紧支撑实际切片不能满足任意正指数的全 Fourier 平方可积权，否则它将解析且紧支撑，从而为零。规则边缘若首个非零法向阶为 `m`，精确正则性阈值是

\[
u\in H^s\quad\Longleftrightarrow\quad s<m+\tfrac12,
\]

端点不属于。外壁临界点和可能的 `m>1` 均保留；主线程关于几乎每个普通切片 `m=1` 的补充范围不能替换整个接受陈述。

**价值判断：**这是一次有用的实际源和方法边界清理。继续将同一尖锐帽面路线表述为“差一个衰减引理”会误判困难；需要能够保留全部底面/边缘负项的新工具。证明一个自由迹或任意自由控制的反例不等于构造原目标的物理反例，本轮也未将它计作后者。

## 5. N24：全壳振幅测度是确切增量，但不能自动给反号

完整读 [N24 FROZEN_PROOF][n24-proof] 第 0–9 节和完整陈述，包括作为主体保留的 N23 推导、全部外壁/内壁项、源余项、正算子比较以及最终振幅消费者。接受范围是必要条件与方法界限。

### 5.1 正部测度保留了真实漂移源

解调后的实正部 `T` 的全壳延拓满足

\[
\Delta T=2k\,1_{\{f>0\}}\partial_db+\mu,qquad\mu\ge0,
\]

并含实际内部规则零片与完整双壁密度。证明用正则化正测度、统一质量及小梯度切除控制临界零点，未借用要求有限周长的外部引理。原入射及共轭源项都被保留。

问题是右侧还含完整有符号漂移项。乘回 `p` 后得到的 `pT` 仍有非齐次源，不能把它作为新增齐次 Helmholtz 本征场。正算子 `B` 的二次型非负也不控制 `⟨Bf,1_E⟩`、`⟨Bf,T⟩` 这类混合配对；完整 Green 核的非对角 Hessian 有两种符号，正文对此没有作虚假的保正性推断。

### 5.2 固定实际场的完整振幅源

设

\[
\rho=|U|,\quad J=\Im(\overline U\nabla U),\quad
w=\frac{|J|^2}{\rho^3}\quad\text{于 }\{U\ne0\}.
\]

振幅在壳外置零后，接受证明建立有限正测度

\[
\mu_\rho=L\rho
=w\,dx+2|a_R|\mathcal H^2|_R
+|q|\,dS_{\Gamma_-}+|r|\,dS_{\Gamma_+},
\qquad
\mu_\rho(\mathbb R^3)=k^2\int_\Omega\rho.
\]

`R` 为内部规则零片，`a_R=∂n_R U`。内部系数 **2**、完整双壁项及其临界点处理都是实质部分。局部 `O(r²)` 质量界排除内部低维异常集；物理壁处另用小梯度覆盖排除临界壁质量，未将紧内部解析结论直接外推到光滑内壁。相位平均与完整质量控制相容。

旧非零相位周期给严格正相位能量，故

\[
\|q\|_{L^1(\Gamma_-)}+\|r\|_{L^1(\Gamma_+)}
+2\int_R|a_R|\,d\mathcal H^2
<k^2\int_\Omega|U|.
\]

这是固定原对必须满足的严格必要不等式。它仍缺一条从相同 `q,r,U` 或已获准一般几何推出的相反不等式。

### 5.3 不能把“正测度 + 非辐射”当作矛盾

基本解约定为 `LΦₖ=−δ`。由于振幅紧支撑，恰有

\[
\Phi_k*\mu_\rho=-\rho,
\]

相应特征球 Fourier 值为零。这是原分布方程的完整源性质。Helmholtz 余弦核 `cos(k|x−y|)/(4π|x−y|)` 会变号；空间正测度不等于旧 `4438...` 所要求的角向 Hermitian 条件正性，原平面波造成的频率平移也不能删除。

因此正测度构造正确，与实际场兼容，并没有凭自身证明原场不存在。后续 `POSTREVIEW_SOURCE_REMAINDER` 和相位重组明确保留这个问题，没有产生新的已接受反向估计。

## 6. N25：完整分量源的确切新内容及其界限

全文读 [COMPLETE_COMPONENT_AMPLITUDE_CONSUMER][n25]、[SOURCE_AUDIT][n25-audit]、[ROUND_REPORT][n25-report] 和 MAIN14、17、18、21。以下数学审阅不改变其 `UNVERIFIED / 0 fact_submit` 状态。

为避免和下节的相位周期整数混淆，本报告把 N25 记为 `ν_C` 的正测度改写为 `μ_C`，把相位周期正生成元专门记作 `ν_C`。

### 6.1 在不先假定分量数有限的情况下构造全部正测度

对任一实际完整非零分量 `C`，令 `ρ_C=1_Cρ`。使用振幅阈值构造 `C_c^∞(C)` 函数；`C` 边界上的所有点均满足 `U=0`，所以正阈值支撑真正紧含于 `C`。正则化二阶导中的正测度项收敛，另一个完整 `−k²H(ρ/ε)ρ` 项在 `L¹` 收敛，从而得到

\[
\mu_C=L\rho_C\ge0,\qquad
\mu_C(\mathbb R^3)=k^2\int_C\rho.
\]

可数正测度先求和，分布恒等式给

\[
\sum_C\mu_C=\mu_\rho,\qquad 0\le\mu_C\le\mu_\rho.
\]

所以全壳接受测度的内部异常集与物理壁临界集零质量，确实传给每个 `C`。这一步没有循环依赖稍后得到的“分量数有限”，也没有假设每个分量边界光滑或有限周长。

### 6.2 零片两侧相加与相消，必须区别处理

在一片定向规则零片附近，`i_C⁺`、`i_C⁻` 表示两侧是否属于同一个 `C`。设

\[
m_C=i_C^++i_C^-\in\{0,1,2\},\qquad
j_C=i_C^+-i_C^-\in\{-1,0,1\}.
\]

振幅边界测度和完整复源分别是

\[
\begin{aligned}
\mu_C&=1_Cw\,dx+\beta_C,\\
\beta_C&=m_C|a_R|\mathcal H^2|_R
+b_C^-|q|\,dS_{\Gamma_-}+b_C^+|r|\,dS_{\Gamma_+},\\
S_C:=L(1_CU)&=j_Ca_R\mathcal H^2|_R
+b_C^-q\,dS_{\Gamma_-}-b_C^+r\,dS_{\Gamma_+}.
\end{aligned}
\]

若同一个全局分量占据零片两侧，振幅源计 **2**，复源计 **0**。这一点不能通过“边界相位处处模为一”的简写抹掉。N25 保留了它。

复源还需要排除异常集上的**分布**残留，不能只说正测度不给它质量。正文对此单独用小梯度壁切除和低维异常集覆盖支付了加权 `∫|∇U||∇η|→0`；这项论证是新完整源局部化有实际价值之处。

由紧支撑场非零及完整源表示，`S_C` 非零。一个不接触任何实际物理壁源的分量，也必须有单侧所属的规则内部零片源，其 `|a_R|` 加权面积为正。**这不证明该分量必须接触物理壁，也不把它变成新的允许障碍。**

### 6.3 完整源比较把困难定位得更精确，却尚未反转符号

写 `S_C=σ_Cβ_C`，有 `|σ_C|≤1`；双侧所属片上 `σ_C=0`。完整表示为

\[
\Phi_k*\mu_C=K_k*\mu_C=-\rho_C,
\quad
\Phi_k*S_C=K_k*S_C=-1_CU,
\quad K_k(z)=\frac{\cos(k|z|)}{4\pi|z|}.
\]

因此对 `x∈C`，令 `ψ(x)=U(x)/|U(x)|`，有

\[
0=(K_k*(1_Cw\,dx))(x)
+\int K_k(x-y)
\left[1-\Re\bigl(\overline{\psi(x)}\sigma_C(y)\bigr)\right]d\beta_C(y).
\tag{N-source}
\]

括号非负，核变号；原 `q`、完整入射、内部法向迹、两种片重数都在场。相比此前只说“缺一个源估计”，现在可以准确指出要控制哪个实际正权测度在余弦核正区与负区的相互抵消。

**但我没有发现可据现有正文立即展开的成熟独立估计。** 把式 (N-source) 两边再分成正部负部，或要求其右侧在某点严格正，只是写明矛盾所需目标；不构成新机制。若附加很小的直径使整个核保持正，当然可排除这类小分量，但这引入额外几何限制，与旧谱/尺度排除属于同类条件性结论，不能冒充一般 CB 路线。

### 6.4 谱预算正确，但不是新的基本三方向原理

N25 对每个 `C` 用 `Re U`、`Im U` 的独立实际 Dirichlet 本征场，以及模长的严格负方向，构造三维非正子空间。其关键能量为

\[
b_C(\rho,\rho)=-E_C<0,
\qquad E_C=\int_C\frac{|J|^2}{\rho^2}.
\]

这里 `E_C` 与振幅质量式中的 `I_C=∫_C w` 不同，不能交换。振幅阈值确保所有函数属于粗糙分量的 `H₀¹`，不同分量零延拓后的函数与梯度交叉项为零。保留完整共振空间的谱维数论证遂给

\[
3M\le N_\Omega^\le(k^2),\qquad
M\le N_\Omega^<(k^2)
\]

对任意有限选取的 `M` 个分量成立，继而推出全部分量数有限。没有把各分量的两个局部齐次场误当作整个 `Ω` 的 `2M` 个本征核元素。

这些估计不能与目前任何已知的一般 CB 谱上界相冲突：壳层几何与尺度不受统一频率预算约束。有限分量性也远弱于“没有分量”。

## 7. 历史去重：B01、C006、C081 和 C029 的精确关系

| 历史正文及本次读取范围 | 已有的数学内容 | 与 N25 的关系 |
|---|---|---|
| B01 `[C1_spectral_v1]` 陈述、完整证明、完整 `correct` 回执 | 实际粗糙失配分量的两独立实本征场；由第一特征值简单性得 `λ₁<k²`，其正第一特征函数与两实际模态组成三方向，给 `λ₃≤k²`；体积/有限数后果 | N25 的三方向谱原理已有明确原文，不应只追溯到 C029 的两方向版本；B01 此处没有用实际模长 `|U|` 构造第三方向 |
| B01 `candidate_phase_v1` 完整证明与回执 | 实际有界完整非零分量的非零相位周期，处理粗糙边界与全局相位假设 | stage03 的周期入库不是首次得到这项数学机制 |
| C006 `N_circulation_v1` 前轮全文审阅；本轮保留已读基础 | 模长阈值 `H₀¹`、非零周期、实际当前场的回流/循环；明确一般固定对所需额外排除 | 为 N24/N25 严格相位能量正性提供更早来源 |
| C006 `N_bridge_tests_v2` 完整陈述、本轮重读完整相位段 (P1)–(P3) 及索引回执 | 均匀相位能量推送；完整未开根相位形式；全局开根及 `2ν−1 / 2 / 2ν+1` 指数 | N25/MAIN18 的相位形式是旧内容复用；旧开根版本还更强 |
| C081 `SUBMITTED_PROOF_REQ1` 的 Part C 完整相关论证 | 从实际失配几何得到所有有界非零分量、粗糙 `H₀¹`、独立双模式、非零周期、`2M` 立方体谱预算及有限分量性 | N25 在实际壳谱上整理 `3M`，有量词与参照域整理增量；构件不是全新 |
| C029 P5 的一般零点自由参考场判据全文相关节 | 参考场整个外域无零点 ⇒ 同数据对手包含关系；再以 `λ₂(D₀)>k²` 排除非空实际失配 | N25 以旧三方向机制替换为 `λ₃(D₀)>k²`，是正确条件性组合；仍缺一般外域无零点与谱条件 |

原固定链接见文末。[B01 谱原文][b01-spectral]、[B01 周期原文][b01-phase]、[C006 相位全文块][c006-phase]、[C081 Part C 所在完整文件][c081]、[C029 P5][c029]。

### 7.1 C029 的条件性 `λ₃` 替换可以使用，但要保留全部条件

N25 的包含关系证明确实沿用原物理场：若实际参考场 `U₀` 在整个连通外域 `G₀` 都非零，外部同场区域不能在 `G₀` 内终止于对手的零边界，从而得到对手 `D₁⊂D₀`。若真包含，粗糙失配区中存在实际非零分量，其三方向零延拓到 `D₀` 给 `λ₃(D₀)≤k²`。

因此

\[
U_0\ne0\text{ 于整个 }G_0,
\qquad \lambda_3(D_0)>k^2
\quad\Longrightarrow\quad
D_0\text{ 在允许类中唯一}.
\]

该消费者的逻辑正确。它没有从一般 CB 推出前提。球形参照下 `λ₂=λ₃` 的重数使这一替换也不能自动扩大旧认证半径；本轮没有新参考族、实际零点排除证书或半径证书。

### 7.2 不能把“相位试验最多三维”无限扩大

N25 的陈述将其限制在 `ρF(U/ρ)`，MAIN18 也大体保留该范围。对这个家族，负指数 1、根空间维数 2、最大非正维数 3 正确。问题在于 ROUND_REPORT 的简写“phase form cannot increase the three-direction count”若脱离这个限定，会遗漏 C006 已有的全局开根。

正确说法是：**给原相位增加整数倍高谐波不能增加这三个非正方向；按实际周期子群作全局开根是另一族合法试验，其旧公式可给更多方向。** 这也不能制造无限谱矛盾，因为开根次数由固定实际场决定且有限。

## 8. 可复用的旧机制重组：全分量的加权周期谱预算

本节给出完整推导，便于今后不再漏用旧 C006 的较强形式。它是**本次审阅提出的未另经验收的重组推论**，不是本轮新原生事实，也不是一般唯一性桥。已读的 C006 原文明确给单分量开根形式与指数，并提到可配固定立方体 min–max；没有在已读相位段中明确写出下列所有分量求和式。

旧 [N_bridge_tests_v2 完整陈述][c006-statement] 的 (A) 已直接列出开根、`H₀¹`、均匀推送和三个指数；[旧验收索引][c006-index] 将该完整 v2 输入登记为 `correct`，run `20260908T185030Z_c29bcf918378`，scope 明确包含 rooted-phase quadratic form。这里没有把未接受附录猜想误作旧已审事实。需要区分的只是旧单分量定理与本次显式全分量求和组合。

### 前提与符号

`Ω` 是含所有所选实际非零分量的有界壳层，使用完整实 Dirichlet 谱，计重数。`U` 是上述实际场，`U=0` 于整个壳边界。对每个 `C`，旧周期定理已给：

1. `C` 连通且 `U` 在其中非零；其全部边界上 `U=0`，振幅阈值论证适用。
2. 闭 1-形式 `α_C=Im(dU/U)` 的闭路周期属于 `2πℤ`，且周期子群非零。
3. 令其正生成元为 `ν_C≥1`，即周期集合为 `2πν_Cℤ`。它不是 N25 的两侧重数 `m_C`，也不是本文已改名为 `μ_C` 的测度。

定义 `E_C=∫_C ρ²|α_C|²`。实际梯度有界与有限体积给 `E_C<∞`，非零周期给 `E_C>0`。

### 第一步：全局开根确实存在

固定基点 `x₀∈C` 及一个相位根初值，定义

\[
\omega_{0,C}(x)=\omega_{0,C}(x_0)
\exp\!\left(\frac{i}{\nu_C}\int_{x_0}^{x}\alpha_C\right).
\]

更换路径时积分变化为 `2πν_C` 的整数倍，故定义与路径无关。选择初值使 `ω₀,C^{ν_C}=U/ρ`。局部相位微分为 `α₀=α_C/ν_C`，所以该圆值函数光滑，但并未引入不存在的全局实相位。

### 第二步：开根试验属于粗糙分量的 `H₀¹`

对光滑实周期函数 `F`，令 `u_F=ρF(ω₀,C)`。有

\[
|u_F|\le\|F\|_\infty\rho,
\qquad
|\nabla u_F|
\le\left(\|F\|_\infty+\frac{\|F'\|_\infty}{\nu_C}\right)|\nabla U|.
\]

乘振幅阈值 `H(ρ/ε)` 后是真正的 `C_c^∞(C)` 函数；过渡层导数误差由 `C∫_{ε≤ρ≤2ε}|∇U|²` 控制并趋零。因此 `u_F∈H₀¹(C)`，零延拓属于 `H₀¹(Ω)`。无需零片边界光滑、有限周长或事先分量数有限。

### 第三步：根相位的均匀推送与完整形式

用 `div J=0` 测试阈值乘圆函数，且 `J=ν_Cρ²α₀`，得到所有零均值圆函数对能量测度的积分为零。于是

\[
(\omega_{0,C})_*\bigl(\rho^2|\alpha_0|^2dx\bigr)
=\frac{E_C}{2\pi\nu_C^2}\,d\theta.
\]

局部模长方程、同一阈值极限及极化给

\[
b_C(u_F,u_G)
=\frac{E_C}{2\pi\nu_C^2}
\int_0^{2\pi}\left(F'G'-\nu_C^2FG\right)d\theta.
\tag{Root-form}
\]

正均匀能量测度还保证 `F↦u_F` 单射。注意均匀的是相位**能量**测度，不是 `ρ²dx` 的相位推送，故不能据此把高谐波称为真实 Laplace 本征函数。

### 第四步：单分量指数及跨分量相加

实 Fourier 阶数 `0≤n<ν_C` 给严格负子空间，维数 `1+2(ν_C−1)=2ν_C−1`；阶数 `n=ν_C` 给两维根空间，对应 `Re U`、`Im U`；含两者的最大非正子空间维数为 `2ν_C+1`。

不同分量的零延拓在 `L²` 和 Dirichlet 梯度配对下均正交。因此任意有限集合 `𝔽` 的这些试验形成直和。若负试验空间维数超过完整 `λ<k²` 谱维数，则存在非零试验与所有严格低模正交，能量非负，与严格负性矛盾。非正试验空间对 `λ≤k²` 作同样维数论证即可。

所以

\[
\boxed{
\sum_{C\in\mathcal F}(2\nu_C-1)\le N_\Omega^<(k^2),\qquad
\sum_{C\in\mathcal F}(2\nu_C+1)\le N_\Omega^\le(k^2).
}
\]

由于每个 `ν_C≥1`，先由任意有限集合的界推出分量总数有限，然后可对全部分量求和。故同样有

\[
\boxed{
\sum_C(2\nu_C-1)\le N_\Omega^<(k^2),\qquad
\sum_C(2\nu_C+1)\le N_\Omega^\le(k^2).
}
\]

没有去掉 `λ=k²` 共振；也没有声称根空间的分量零延拓一定属于整个 `Ω` 的算子核。这是形式空间维数论证。

### 对研究的真实用途与限度

`ν_C=1` 时退化为 N25 的 `M` 与 `3M`；若实际某个周期子群生成元更大，则旧可用预算已经比 N25 的未开根形式强。应把它登记为历史来源更充分的可复用组合，而非再开“相位计数大全”的一轮主攻。

在本次实际读到的 CB/SC 拓扑、B01、C006、C081、C029 和本轮文件中，**没有**下列任何桥：边界连通强制非零分量单连通；边界连通强制周期为零；边界连通强制足够大的 `ν_C` 以超过实际谱预算；或者边界连通给与任意壳尺度无关的谱上界。即使几何域本身单连通，删去实际零集后的 `C` 也不能直接当作单连通。没有这些桥，加权预算仍是兼容的必要条件。

## 9. 下一 N 阶段应如何投入

### 9.1 当前没有成熟 N 消费者，不意味着停止唯一性研究

这里“没有成熟消费者”的精确意思是：目前已有三类完全具体的矛盾终点——超调漂移积分反号、实际帽面混合项的严格反向估计、完整分量余弦源平衡的独立反号——但尚未展示一项能够从原单位平面波及全部几何条件证明所需反号的新技术。

这些目标不是“不能再做”，也不是“唯一性已失败”。它们说明下一轮应把有限预算放在**找到并验证新的独立约束**，而不是继续扩大同一恒等式的记号或审核数量。一般唯一性可继续，N 与 X 的预算优先级应依据谁具有已展示的、可检验的桥，而非谁产生更多接受条目。

### 9.2 最有价值的下一项 N 问题

**问题应是：在原固定对的实际 `q,r,U` 上，是否能从目前尚未被能量/Green 恒等式使用的一项外部入射约束或一般几何结构，给出至少一个完整分量的独立反向估计？**

若有人提出候选，先要求一页具体说明：

- 估计的对象是式 (N-source)、上述 `∫T∂dB` 或另一条明确的固定原对矛盾链的哪一项；
- 用到哪项新增实际约束，为什么它不是待证结论或同一原 PDE 的重写；
- 原入射、共轭项、两壁、内部单侧/双侧源与共振空间如何全部保留；
- 它若成立，怎样在有限几步内排除当前固定原对；
- 若依赖小直径、无零外域、星形性、统一谱阈值等额外条件，明确作为条件性定理，不替代一般 CB。

这项可行性筛查应有小预算和明确止损点。**本次审阅没有找到可以诚实推荐为“下一条高成功率 N 反号引理”的成熟候选。** 不宜为了填任务表而凭空拟定一个貌似强大的全壳正性定理。

### 9.3 可以收尾的资产与不值得重复的工作

N25 若将被下一条具体证明使用，可以把其完整分量源与消费者作为一个完整有限范围候选接受复核；验收目的应是保留可复用资产，而非宣称一般 N 距离缩短。不要将测度、三方向预算、旧相位形式拆成多个“新突破”重复入库。

无需重新提交已接受的 N16、N22、N24；无需重做 C006 的开根相位计算；无需再把尖锐切片的高频卷积当作缺一个指数衰减常数；无需把兼容核的闭包/值域等价式当作原对排除。任何新的全核分类投入之前，先给出它如何触发原固定对矛盾的消费者。

## 10. 读取与来源账目

### 10.1 固定终场和核心新正文

| 来源 | 本次实际读取范围 |
|---|---|
| 终场 [PROGRESS][terminal-progress]、[KEY_PROOFS][terminal-key]、[BASELINE_USE][terminal-baseline] | 全文 |
| 终场 [FULL_STAGE_INDEX][terminal-index] | 完整快照列表解析与核对 |
| `MATHEMATICS_COVERAGE.json` | 完整结构读取、按 N/main/control 查询定位；不宣称逐行认知阅读全项目索引或所有 X 文件 |
| [N17 完整证明][n17-proof]、陈述 | 前轮已全文审阅；本轮精确字节同一性复核并读取相关限定，不重复冒充新全文推导 |
| [N17 完整回执][n17-verification]、[FIXED_PAIR_CHAIN][n17-consumer]、[SOURCE_SIGN_SCREEN][n17-screen] | 全文 |
| [N19 SUPPORT_PLANE_PROBE][n19]、`RECOVERY_AUDIT_ROUND20` | 全文 |
| [N22 冻结接受证明（N21 v2）][n22-proof]、冻结陈述、[完整回执][n22-verification] | 全文；未将已被 v2 替代的 v1 作为并列事实 |
| [N24 FROZEN_PROOF][n24-proof]、冻结陈述、[完整回执][n24-verification] | 全文，第 0–9 节；含完整 N23 主体 |
| N24 `CHECKED_AMPLITUDE_CONSUMER`、`POSTREVIEW_SOURCE_REMAINDER` | 全文；后者不扩入已接受范围 |
| [N25 完整候选][n25]、[SOURCE_AUDIT][n25-audit]、[ROUND_REPORT][n25-report] | 全文；维持零提交、未验收 |
| MAIN01、02、03、05、07、08、10、12、13、14、17、18、21 | 全文；03/08 涉 X 的条件备注仅用于 N 接口，不代替 X 深审 |

缓存来源索引为 `n_sources/SOURCE_INDEX.json`；其中核心新正文和主线程文件的本地缓存逐字节归一后，31/31 与固定归档的 SHA-256 匹配，记录在 `n_sources/CACHE_BYTE_BINDING.json`。这个数字是本次选择读取的 N 源缓存核对数，不是声称全阶段只含 31 文件，也不是代替用户的全部远端回读收据。

### 10.2 历史原文与外部原文阅读界限

- **B01**：固定 `7a0e1423a4ee468bb715884724e70793f1a06f0c`，`C1_spectral_v1` 陈述、完整证明与回执；`candidate_phase_v1` 完整证明与回执。本次不重新核验谱体积常数所引外部文献，也不以该常数提出新定量结论。
- **C006**：固定 `35219379611d7b9d278a77239e939e99072511fc`。前次完整审阅 `N_circulation_v1`；本次重读 `N_bridge_tests_v2/statement.md` 全文、`proof.md` 的完整相位推送、形式及开根段 (P1)–(P3)，以及完整 `VERIFICATION_INDEX.md`。未声称本次再逐行阅读该大证明包后续所有物理 cup 计算。
- **C081**：同固定 `352193...`，`phase075/SUBMITTED_PROOF_REQ1.md` 的 Part C 完整相关第 1–8 节及对应陈述/依赖；没有声称本次重新全文读这个四千余行文件中与 N 无关的所有部分。
- **C029**：同固定 `352193...`，`native_phase_015/P5.md` 的一般零点自由参考场判据及其完整包含/粗糙域证明相关节；径向计算及认证代码未重跑。
- **Bierstone–Milman**：N16 的前次审阅已实际读原刊 PDF 中 Definitions 2.1、3.1、3.2，Proposition 2.10 / Corollary 2.11 和 Theorem 3.14 的完整陈述与印刷证明。本轮因证明字节完全一致继承这份阅读，不宣称重新逐页读论文。原刊 https://www.numdam.org/item/10.1007/BF02699126.pdf 。
- **Hunter, PDE notes, revision 18 June 2014**：本次实际打开原 PDF，核读 Theorems 4.23、4.25 的完整陈述、相应假设与所显示证明，Theorem 4.11 的陈述及开头；谱用途是完整带重数基底与变分展开，不依赖额外简单性断言。原文 https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf 。
- **Tao 245B notes 12, Theorem 24**：本次实际核读原始正泛函/Radon 测度表示陈述、唯一性证明及存在性证明起始；未声称全文递归复证该外部定理。N24 的适用域是共同紧集上的有界正泛函。原文 https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/ 。

本报告没有启动用户 Pharos、改变 Goal、运行目标反例构造、提交新的原生事实或修改 GitHub。数学读稿意见只针对上述实际已读固定范围。

## 固定来源链接

[terminal-progress]: https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/PROGRESS.md
[terminal-key]: https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/KEY_PROOFS.md
[terminal-baseline]: https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/BASELINE_USE.md
[terminal-index]: https://github.com/ddd99-debug/single-far-field-root/blob/d8232887f120456e0b8023d22c08371d3983a63e/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T204906Z/FULL_STAGE_INDEX.json
[n17-proof]: https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/N17/PROOF.md
[n17-verification]: https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/N17/VERIFICATION.json
[n17-consumer]: https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/N17/FIXED_PAIR_CHAIN.md
[n17-screen]: https://github.com/ddd99-debug/single-far-field-root/blob/b82d6c607b2f4dbad5941071fb66cbca9051c8e7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T173425Z/N17/SOURCE_SIGN_SCREEN.md
[n19]: https://github.com/ddd99-debug/single-far-field-root/blob/dd75b82e44a1fedc18a55b5a98d1e7887cb1b2ad/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T180707Z/N19/SUPPORT_PLANE_PROBE.md
[n22-proof]: https://github.com/ddd99-debug/single-far-field-root/blob/7d2f844d063ccd70ee2fffb69694b31d58b252a3/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T184010Z/N21/ACTUAL_SOURCE_CAP_CANCELLATION_V2.md
[n22-verification]: https://github.com/ddd99-debug/single-far-field-root/blob/d38b13cd912e1623057f6530292cf75a434bbef7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T190819Z/N22/VERIFICATION.json
[n24-proof]: https://github.com/ddd99-debug/single-far-field-root/blob/d12ade81fd2254078f8cf13f2a7f58cc2ece012f/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T200450Z/N24/FROZEN_PROOF.md
[n24-verification]: https://github.com/ddd99-debug/single-far-field-root/blob/ed262de1354b38df3f7c138981c37c647e83dfc7/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T200958Z/N24/VERIFICATION.json
[n25]: https://github.com/ddd99-debug/single-far-field-root/blob/16fdc3e1bcc6144ed2441db36c6146826c0aae91/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T203928Z/stage/results/max/round25/COMPLETE_COMPONENT_AMPLITUDE_CONSUMER.md
[n25-audit]: https://github.com/ddd99-debug/single-far-field-root/blob/16fdc3e1bcc6144ed2441db36c6146826c0aae91/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T203928Z/stage/results/max/round25/SOURCE_AUDIT.md
[n25-report]: https://github.com/ddd99-debug/single-far-field-root/blob/16fdc3e1bcc6144ed2441db36c6146826c0aae91/research/PHAROS_CB_NEXT_STAGE_04/20261011T164627Z_progress_20261011T203928Z/stage/results/max/round25/ROUND_REPORT.md
[b01-spectral]: https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C1_spectral_v1/proof.md
[b01-phase]: https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_phase_v1/proof.md
[c006-phase]: https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/N_bridge_tests_v2/proof.md
[c006-statement]: https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/verification/N_bridge_tests_v2/statement.md
[c006-index]: https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_006/VERIFICATION_INDEX.md
[c081]: https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_081/phase075/SUBMITTED_PROOF_REQ1.md
[c029]: https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_029/native_phase_015/P5.md
