# 驳回、传输问题及未完成的核验

按收到的原始范围列出定位。没有回执的工作进程结果仅作反查。修复关系和历史通过后降级的两份稿件见 [audit.md](audit.md)。

## circle

[题面](review-circle/statement.md) · [circle](review-circle/manuscript.md) · [输入](review-circle/request.json) · [驳回](review-circle/binding.json) · [原回执](review-circle/return.json) · [独审](review-circle/verification.json)

- **C4，式 (C.13) 下第 1 项（prompt.md 第 897 行）**　令 q=s+3。仅控制 T 的 C^q 范数和 c 的 C^{q+1} 范数不足以得到所称估计。ω=Im(c̄c′) 只受控到 C^q，而 C2 在端点还要将 ω 除以端点距离。取 m=6，令 q 为任意充分大的偶数。选取光滑的 2π 周期奇函数 ω₀，在 (0,π) 为正且在零点附近等于 x。令 ω=ω₀+Kx^{q+1}χ(x/ε)，其中 χ 为零点附近等于 1 的光滑偶截断，K=ε^{-1/2}。令 c(θ)=exp(i∫₀^θ ω(t)dt)，T=−ic/(9b²)。当 ε 趋零时，c 在 C^{q+1} 中收敛，T 在 C^q 中收敛。投影修正不改变零点附近的 F=1。由 ωf′−ω′f=1 得 f(0)=−1 且 [x^q]f=−(q+1)K/(q−1)。因此 (C.6) 中 g 的 [x^{q−2}] 系数含无界项 q(q+1)K/(36b²)，所需的 C^{s+1} 控制失败。这个例子只检验中间的输运估计。

## analytic

[题面](review-analytic/statement.md) · [analytic](review-analytic/manuscript.md) · [输入](review-analytic/request.json) · [驳回](review-analytic/binding.json) · [原回执](review-analytic/return.json) · [独审](review-analytic/verification.json)

- **Theorem E, Uniform estimates and dependence, scaling of the two center coefficients**　令 A₆=4T₆/(π sin(3π/2))。按 (E6) 在缩放变量中用 log T 提取常数项，t=bT 使 t⁶(c₆+A₆ log t) 变为 b⁶T⁶(c₆+A₆ log b+A₆ log T)。因此六阶中心系数是 b⁶(c₆+A₆ log b)，原文漏掉了 b⁶A₆ log b。题设仅将 (E7) 列为可选例子。取 h=0 且解与 θ 无关，(E3)–(E4) 给出 T₆=c₂/(240b⁴)。例如取 b=2，在足够小的四分之一圆盘上给定边界值 2ua。由强制性及负部检验，解满足 W≥2ua，故 c₂≥1，漏项确实非零。

## analytic-02

[题面](review-analytic-02/statement.md) · [analytic-02](review-analytic-02/manuscript.md) · [输入](review-analytic-02/request.json) · [驳回](review-analytic-02/binding.json) · [原回执](review-analytic-02/return.json) · [独审](review-analytic-02/verification.json)

- **§6 首句（由镜像匹配推出 U_A 在 E 上等于 Z）**　题面没有定义“legal mirror match”，证明也没有说明它要求哪一组散射数据相等。反射不变性只能给出 U_B=U_A∘M，不能据此断言两散射场之差的远场为零。仅凭已写出的几何、共同入射波和各自壁面上的零迹，无法用 Rellich 引理推出 U_A=U_B，也就尚未证明 U_A 在 Σ 上有零迹。这个缺口只影响埋藏壁面的推论。

## rim

[题面](review-rim/statement.md) · [rim](review-rim/manuscript.md) · [输入](review-rim/request.json) · [驳回](review-rim/binding.json) · [原回执](review-rim/return.json) · [独审](review-rim/verification.json) · [附算](checks/review-rim)

- **F4, reverse local estimate after (F.6), paragraph beginning “On each ball centered at a face point”**　证明称截断函数递减至零延拓 U。实际上，对 ε>0，Uε=max(U−ε,0) 始终不超过 U。在任一 U(x)>0 的点取 0<ε₂<ε₁<U(x)，就有 Uε₂(x)>Uε₁(x)。因此 ε↓0 时是递增收敛，文中用来说明次调和性的递减极限这一步按原文不成立。

## quartic

[题面](review-quartic/statement.md) · [quartic](review-quartic/manuscript.md) · [输入](review-quartic/request.json) · [驳回](review-quartic/binding.json) · [原回执](review-quartic/return.json) · [独审](review-quartic/verification.json)

- **H2, (H.3)**　由 (H.2) 后的两式，ċ_Q 中的该项是 −(8/π)·2dD，ċ_E 中没有 dD。按 R=c_E−c_Q 相减，Ṙ 中应为 +16dD/π，(H.3) 却写成 −16dD/π。两式相差 32dD/π。迭代只在起点保证 d=0，不能把这一差额并入随 δ 消失的 (G.3) 误差。 具体地，在平衡初态取 X=1，其余独立控制为零，由 (H.10) 得到 sin²θ·ḋ 的圆周平均为 −4/π+O(δ^{1/2})。小幅调谱变形后再取 D=sin²θ，上述差额的常数模就非零。

## roots

[题面](review-roots/statement.md) · [roots](review-roots/manuscript.md) · [输入](review-roots/request.json) · [驳回](review-roots/binding.json) · [原回执](review-roots/return.json) · [独审](review-roots/verification.json)

- **X2, (X8)**　(X8) 的第 j 项只产生 A^j，算子 s∂_s 保持次数，左端却是 A^q C_q。取 q=2、k_1=k_2=0、λ_1=1、λ_2=0，令 t=v/(1−v)。由 (X5)–(X7)，F_{0,1}F_{0,0}G_{2,1}=1+t/2−t²/2+O(t³)，故 C_2=0，而 (X8) 右端为 A(1−A)/2。在 N3 选用的 A=1/16 处，右端等于 15/512。该恒等式有误，影响按原文从 (X8) 推出 (X13) 的证明。

- **M1–M2, (E7) and (M2)**　题面和证明都引用了 (E7)，但所附 E 从 (E6) 跳到 (E9)。令 h_j=[u^j]H_+。由 (E1) 和零迹逐次比较，f_i 的三、四次系数分别为 √2 c_i h_2 和 c_i(h_3+3h_2²)。因而 (M2) 中三次项消失及指定的四次项需要 h_2=0、h_3=1/(4b²)。稿中没有列出或推导这两项数据。尤其 (N5) 除以 ε 时用到了三次项消失。局部版本直接假设 (M2)，不受此缺口影响。

- **N6, Theorem N, implication 2 ⇒ 3**　以条件 2 单独为起点时，N 只给初始扇区内的幂渐近。N2–N5 补齐其余方向的论证先用了条件 1 提供的两条公共负臂，不能直接用来证明 2 ⇒ 3。单值本身不保证可去性。例如 F(z)=∫₀^∞ exp(−t^{3/2}−1/t−t/z) dt 在穿孔平面单值全纯。在 ／arg z／<5π/6 的任一闭子扇区，将积分线旋转小于 π/3 可得任意阶衰减，但 F 在负实轴趋近零时无界。此例只说明单值与初始扇区估计不足以推出可去性。稿中还需利用方程或壁面条件排除这种增长，或明确把整圈有界性列入条件 2。

## end

[题面](review-end/statement.md) · [end](review-end/manuscript.md) · [输入](review-end/request.json) · [驳回](review-end/binding.json) · [原回执](review-end/return.json) · [独审](review-end/verification.json) · [附算](checks/review-end)

- **D4 → R2, Shape derivative at the ball**　D4 给出的负端球半径恰为 r_*。R2 随即要求负端容纳半径严格大于 r_* 的同心球，却没有说明另选了更大的负端。这个余量确实必要。以均匀膨胀的特征值导数 −2 校准 R2 的矩阵，可得二重分支的导数为 2(4π/15)/(4π/3)=2/5。赤道上 n_z=0，故重标度后的赤道半径为 r_*(1+δ/5+O(δ²))，对充分小的正 δ 超出 D4 的球。由已给几何无法推出 B_* 严格内含。

## roots-02

[题面](review-roots-02/statement.md) · [roots-02](review-roots-02/manuscript.md) · [输入](review-roots-02/request.json) · [驳回](review-roots-02/binding.json) · [原回执](review-roots-02/return.json) · [独审](review-roots-02/verification.json)

- **(E8)，由 (E2)、(E5) 取 Σ 上的法向迹**　正文重述了 (E8)，但没有从 W 的角点展开推导 q 的展开。缺少对 Σ 上法向导数的符号、s⁹ log s 项系数 40T₁₀/π，以及改用测地坐标后 O_ann(s^{9+1/2}) 余项的核对。(T3) 只计算了相容性障碍的变化。

- **B3，Initial estimates using a polar chart，角向平移的能量估计**　B3 援引未附的 B2 中的反演论证，断言真实解的拉回在固定复角条带内具有 H¹ 值解析性。所给公式 (B2) 只写出延拓区域。正文没有指定待反演的算子及其有界可逆性，也没有在该极坐标图中推导所需的纯角向能量界。后续对复平移使用 (E12) 和带统一余项的 (A5) 需要这一界。

## quasi

[题面](review-quasi/statement.md) · [quasi](review-quasi/manuscript.md) · [输入](review-quasi/request.json) · [驳回](review-quasi/binding.json) · [原回执](review-quasi/return.json) · [独审](review-quasi/verification.json)

- **CP4, after (CP9) / J4, final paragraph**　推导停在 (CP9)，未证明归纳步 H=O(s^L) ⇒ H=O(s^(L+4))。每个 n 给出两个不同的正根 D，但二次式有两个根并不迫使其恒为零。这两个根可随 n 变化，文中没有利用跨通道的系数限制排除非零二次项，也没有推出 a=c=d=0。J4 末段和附录均未补上这一步，故全阶共焦结论仍缺证明。

## paired

[题面](review-paired/statement.md) · [paired](review-paired/manuscript.md) · [输入](review-paired/request.json) · [驳回](review-paired/binding.json) · [原回执](review-paired/return.json) · [独审](review-paired/verification.json)

- **R2 末段、R5–R8、C3 与 B5 的四幂算子**　正文从未给出 C₄ 的完整定义，也未指定前四个 aₚ、αₚ、i(p)、ζₚ。R2 只对 p=3,4 估计虚部，R5 使用精确的幂次与转置项，R8 又要求每个矩阵元都能读出两个实分量。幂次和的列表不能确定相位和行映射。C3 和 B5 的六幂实例因而缺少可核验的起始算子。

- **双弧编码 (C2)–(C9)**　构造两段弧时需要边缘首项 G 取到两个线性无关的值。前文只在 (R11)–(R13) 的一个条件分支中假定这一点。仅凭开面上 g 的两分量线性无关，不能保证边缘平均矩阵可逆。编码段未明确继承该假设，也未列出 (C1) 的适用条件与结论。

- **G2–G6 对 (G1)–(G3) 的引用，尤其是 G6 谱带**　G 章从 G2 开始，缺少所引的 (G1)–(G3) 及 Pδ、eⱼ 和 δ 范围的定义。G4–G5 足以还原迹与体积比较。G6 的压力和双特征值估计还需要明确投影对象与带宽上界。若允许带宽无界，带内特征函数的 H² 范数无法由统一常数乘其 L² 范数控制。

- **L3 末段的径向图例子**　文中断言 CR 提示中的式 (4) 给出实解析的开放外露面，但没有提供该径向图或其参数条件。无法据此核验这个具体例子。L1–L3 的抽象刚性论证不依赖该例。

- **题述的 H1–H5 与正文 H4 之后**　题述按章节要求核验至 H5，正文在 H4 后直接进入 W1。H2 中确有公式 (H5)，其累积余项估计成立，但没有独立的 H5 节陈述，无法确认是否还有一项待证结论。

## detune

[题面](review-detune/statement.md) · [detune](review-detune/manuscript.md) · [输入](review-detune/request.json) · [驳回](review-detune/binding.json) · [原回执](review-detune/return.json) · [独审](review-detune/verification.json)

- **DT1 最后一段及 DT4–DT5**　按通常的数学含义，原句 “Their minimizers need not coincide” 断言存在容许实例使三个极小点不全相同。DT4 只证明每个损失各有唯一极小点，且都距锚点 O(d_j)。这些估计与三个极小点完全重合相容。DT5 在三参数空间之外给出的下降方向也无法区分这三个受限极小点。原稿没有给出实例或排除必然重合的论证。

## curves

[题面](review-curves/statement.md) · [curves](review-curves/manuscript.md) · [输入](review-curves/request.json) · [驳回](review-curves/binding.json) · [原回执](review-curves/return.json) · [独审](review-curves/verification.json)

- **Y8–Y9，式 (Y.19) 及 Y16–Y18 的极限**　即使依 Y1 免去角条带，(S1) 的径向扇区 ／arg u／<π/2+ε 仍超出 Y9 控制的 Re u>D／u／²。取 arg u=π/2+ε/2，因 s−u 和 σ(s) 指数平坦，Re(ds+σ(s))<0。于是 θ=0 时 (Y.19) 的频率因子按 exp(c／l／／u／) 增长。具体地，取 Y7 的第一列除以 1+k，所得非零径向函数与频率无关，且其三个矩一致有界。把这三个矩分别乘以 l^(−p−1)cos(lθ) 作为输入，H^p 范数趋零，但在该射线上径向函数非零的固定点，修正量无界。故 Y14 的输入估计不足以保证最终图在所需扇区内有界全纯延拓。

## angular

[题面](review-angular/statement.md) · [angular](review-angular/manuscript.md) · [输入](review-angular/request.json) · [驳回](review-angular/binding.json) · [原回执](review-angular/return.json) · [独审](review-angular/verification.json)

- **U1、V1/V3、Y1/Y9、Y19 与 AR2，特别是 (AR.2)、(AR.5)**　按题面对图函数保留的 (S1) 径向扇形要求，AR2 的标记与结论矛盾。Y1 免除了扩大的角条带。即使只取实角，若 H/u² 在 ／arg u／<π/2+ε 上有界全纯，取 π/2<β<π/2+ε。在缩小的扇形内，(AR.2) 给出 P=[H(u₀+ℓP,θ)−a₀]/(1+ℓ)。由 u₀=s+平坦项、ℓ 平坦及 Cauchy 估计 Hᵤ=O(／s／)，这是 ／P／≤C／s／² 上的压缩，故每个 P̂ₙ(s)/s² 都在该扇形一致有界全纯。固定一个小外圆，在正实轴附近的一段圆弧上，开臂的联合实解析性给出 Ce^(−c／n／) 界。幂映射 (s/r₀)^α 将截断扇形映至右半圆盘，其中 α=π/(2β)<1。该弧在正实点 R 的调和测度至少为 c′R^α，由半圆盘的 Poisson 核或在直径上作奇反射可得。[两常数定理](https://www.maths.nottingham.ac.uk/plp/pmzjkl/pg1.pdf#page=188) 遂给出 ／P̂ₙ(R)／≤CR²exp(−c″／n／R^α)。取 n=L_R=⌊R^(−7/4)⌋，这与 AR2 保留的 ／P̂ₙ(R)／≥exp(−R^(−1/2)−(R/4+σ(R))L_R)/2 矛盾，因为 R^α L_R 远大于 R L_R 和 R^(−1/2)。Y9 和 Y19 只控制 Re u>D／u／² 的切圆盘。

## fold

[题面](review-fold/statement.md) · [fold](review-fold/manuscript.md) · [输入](review-fold/request.json) · [驳回](review-fold/binding.json) · [原回执](review-fold/return.json) · [独审](review-fold/verification.json)

- **G2, Robin inverse and its use in the trace estimate**　文中未定义 C，也未给出它的有界性或虚部条件。取核中的解作检验函数只能得到 Im⟨Cγu,γu⟩=0。若 C=0，此式对任意迹都成立，无法推出 γu=0。因此这里的可逆性证明和后续把 h−Cγz 当作 L² 数据的估计缺少依据。RF2 只使用独立的外域 Dirichlet 估计。

## circle-cut

[题面](review-circle-cut/statement.md) · [circle-cut](review-circle-cut/manuscript.md) · [输入](review-circle-cut/request.json) · [驳回](review-circle-cut/binding.json) · [原回执](review-circle-cut/return.json) · [独审](review-circle-cut/verification.json)

- **W §4, steps 3–4, invoking Z §5 at (Z17)–(Z18)**　Z §5 给出的乘法算子扰动上界含 C／ε／l/κ²。由于商的范数带权 D，应用 Neumann 级数前须再除以 D。代入 l=c₁*D、κ=D^(1/4)、／ε／≍r² 后，该项为 O(c₁*r²/√D)。Z 的 D≥a₀r³ 足以使它趋零。W 首步取 D=a₀r^p，上界按 r^(2−p/2) 增长，因为 (E7) 已固定极角展开至四阶，故 p≥5。第 3 步只改进了根的位置估计，第 4 步没有给出乘法扰动所需的改进。提高 (Z12) 的截断阶数无法消去这一项。

## resolution

[题面](review-resolution/statement.md) · [resolution](review-resolution/manuscript.md) · [输入](review-resolution/request.json) · [驳回](review-resolution/binding.json) · [原回执](review-resolution/return.json) · [独审](review-resolution/verification.json)

- **Three domains and the two quadratic forms：接缝处的压力展开；(R1) 后的估计及 HR3 (HR.8)**　原稿承诺证明 g=sG(θ)+O(s^{2−1/16}) 及其微分估计，但后文没有给出。HR4 处理的是完整壁面上的 U_A，不是带棱外域 E 上的 Z。原稿未说明如何利用零 Dirichlet 条件，把 Z 的弱法向迹提升为直至 Γ 的 L²(Σ) 压力，并据此在格林公式中使用该压力。

- **HR1：all the sums in (10)；HR7：增量求和**　题述和证明均未给出式 (10) 的求和项及权重。(HR.10) 是局部间隙与梯度条件，并非该式。(HR.4) 足以推出每个固定阶的增量绝对可和，但无法核对所指的全部级数。

## finite-cost

[题面](review-finite-cost/statement.md) · [finite-cost](review-finite-cost/manuscript.md) · [输入](review-finite-cost/request.json) · [驳回](review-finite-cost/binding.json) · [原回执](review-finite-cost/return.json) · [独审](review-finite-cost/verification.json)

- **Three domains and the two quadratic forms，分域公式后第 1 段（prompt.md 第 92 行）**　该段声称将证明 g = sG(θ) + O(s^{31/16})，且 G 光滑、余项有相应的导数估计。FC.6 的权指数只移到 3/2，未提取奇反射后首个允许的二次球谐项 XY。按 FC5 的缩放，对单个场的一阶导数只得到 O(s^{1/2})，FC.7 则估计两侧导数之差。两者均未给出上述展开，单个测点附近的高阶光滑性也不能覆盖整条 Γ。

## motion

[题面](review-motion/statement.md) · [motion](review-motion/manuscript.md) · [输入](review-motion/request.json) · [驳回](review-motion/binding.json) · [原回执](review-motion/return.json) · [独审](review-motion/verification.json)

- **HF8，(HF.18) 后关于远离接缝时可选带宽的推论**　按前文已选定的任意允许上限来读，不能推出可取 Λ=a／log τ／（a>0 为固定常数）。例如 Λ_max(τ)=2+√／log τ／ 满足 log Λ_max=o(／log τ／)，但对每个固定 a>0，充分小的 τ 都使 a／log τ／>Λ_max(τ)。取 a≤η/C₁ 只保证了 B=Λ 时的第二个不等式。这个反例仅涉及参数选择，后文对同时满足两项限制的阵列所作的估计仍成立。

- **Three domains and the two quadratic forms，第二段关于接缝处 g 的展开**　文中预告将证明 g=sG(θ)+O(s^{2−1/16})，并给出光滑系数和求导后的余项估计，但后文没有定义这些局部坐标和求导范围，也没有给出该展开的证明。G2 得到 Z 的局部 H² 正则性和 g∈L²(Σ)，HF3 研究的是单个光滑壁面上 U_A 的法向导数。这两项结果都没有给出上述接缝展开。该缺口只涉及这句附加断言，HR 和 HF 的推导未用到它。

## phase-step

[题面](review-phase-step/statement.md) · [phase-step](review-phase-step/manuscript.md) · [输入](review-phase-step/request.json) · [驳回](review-phase-step/binding.json) · [原回执](review-phase-step/return.json) · [独审](review-phase-step/verification.json)

- **Three domains and the two quadratic forms / promised edge estimate before (R1)**　文中预告将在下文证明接缝处 g=sG(θ)+O(s^(2−1/16)) 及其导数估计，但未给出证明或相应引用。后文的边界层远离接缝。仅凭文中列出的 H¹ 解和开面局部光滑性，尚未说明后续 L²(Σ) 估计所需的全局法向迹正则性。

- **First variation and admissible graphs / paragraph after (R2)**　“For the specified finite sum” 所指的算子、a_p 和 i(p) 在本稿中没有定义，无法核查各项的秩、范数和固定阻抗的选择。HW、HS 已另行明确采用 C=i Id，这段缺失不影响该特例的正定性。

- **HR1 / Summable motion from resolution, (HR.2)–(HR.5) and closing paragraph**　作为附带陈述，HR1 从 (HR.1)–(HR.3) 推出 (HR.4) 的定量论证及末段 C¹,¹ 完成的唯一性论证均未附上，文中的 (10) 也未列出。(HR.5) 依赖前一蕴含。HS 只需要前面的图表构造，对这些额外结论没有依赖。

## relative

[题面](review-relative/statement.md) · [relative](review-relative/manuscript.md) · [输入](review-relative/request.json) · [驳回](review-relative/binding.json) · [原回执](review-relative/return.json) · [独审](review-relative/verification.json) · [附算](checks/review-relative)

- **RR3, 319–324 · Cauchy data and (RR.12)**　两条零 Dirichlet 迹和共同的非零换算因子不能推出 ∂Y(W₁−W₂) 在 Y=0 上的全部切向导数于棱点消失。局部取 F″+F′/ρ+F=0、F(b)=1、F′(b)=0，w=F(ρ)−cos x 的两条零臂解析、正交且互为镜像。腔图中 w=XY+O(3)，w 和 2w 均有零迹却有不同的 ∂X∂Y。题面未另给两压力的全阶吻合，(RR.12) 的递推缺少初值。

- **Statement / thm:rim_relative_quadrant, prompt.md 1–86 and 88–177**　题面和内嵌 statement 均从 RR3 开始，缺少 RR 的完整命题、量词和 RR1–2。没有定义 B_i、探针、匹配与严格偏差的判据，也没有给出 (RR.6) 的结论。重复的证明段无法确定待证蕴含式。

- **PD1, 181–193 · coordinates and (PD.1)**　文中没有给出 (S1)。即使所述较大角宽能覆盖 (PD.1) 的角带，仍需确认其 z 域、全纯性和二阶界。直接假设 (PD.1) 时，后续 PD 证明不依赖 (S1)。

- **PD6, 310 · scaling and FF4**　没有定义 FF4 的远场归一化。以 exp(ikr)/r 的系数为振幅时 k^{-1}F(Pᵀω) 正确，但无法核对文中指名的 FF4 约定是否相同。

- **RR3, 315–319 · real charts and regularity**　RR3 对两个解反复在棱上求导，后面还用到 W₂ 的有界二阶导数和反射前的 C^{1,1}。PD2–4 从 H¹ 得到的光滑估计只在远离 X=0 的半球上成立。末段的物理光滑壁论证只覆盖匹配总场，没有给任意比较解或探针提供所需的棱上正则性。参见[光滑边界正则性定理 4.30–4.31](https://www.math.ucdavis.edu/~hunter/m218a_09/ch4.pdf#page=24)。

- **RR3, 326–330 · (RR.13) and retained scales**　没有给出 h、m(s)、R_N 的定义和 (RR.3)–(RR.4)。差分需要对全部 0<s≤R_N/4 有 m(2s)≤e^{−N}(2s/R_N)^N 一类的统一控制，平坦性不足。若原和为 ∑_{N=2^j}N R_N，删项上界与步长计算成立，但该发散前提未给出。

- **RR3, 339–344 · missing RR2, (RR.8) ⇒ (RR.14)**　证明调用 RR2 的 (RR.8)，但全文没有非齐次频率引理的陈述或证明。缺少从中心无限阶消失、统一椭圆性与 Lipschitz 界、缩放源项 C exp(−cN)／x／^{cN} 推出固定比例小球上统一指数 L² 界的论证。因此 (RR.14) 及依赖它的比较未获证明。

- **RR4, 346–354 · (RR.1) and the localized shift**　(RR.1) 未列出，无法核对正图在 ／y／≤Lδ、Re Z_λ≈t 处的双复变量余量，或二次项及三次余项的一致界。仅凭 (PD.1) 的一般二阶界，用所写 Cauchy 估计得 O(δ²/t)，不足以在 δ=κ√t 时推出所用的 O_L(δ)。

- **RR5, 391 · extension from a meridian to Σ**　RR5 以整张开面解析为由从局部相等推出 B₁=B₂。题设只给光滑面，RR 明说局部借用 PD2–4，未明确继承 PD1 的全局解析假设。若仅有局部解析性，还需证明沿共同内侧邻域传播柯西相等。参见[解析边界正则性定理 2.7.1](https://costabel.perso.math.cnrs.fr/publis/CoDaNi_Analytic_Part_I.pdf)。

- **RR5, 393 · (RR.5), (RR.7) and increments**　没有给出 (RR.5)、(RR.7)、增量分解、支撑和尾项界。取 R=c′/(N log N) 的数值计算可核对，但没有依据断言前 ⌊b/(s log(1/s))⌋ 项在整个指定区域消失，或余项满足所需的一致指数界。

- **RR5, 395 · Rellich and the probe inference**　最后由一个严格偏差排除匹配，尚须证明每个待排除的完成与对应探针满足同一 RR 比较的前提，尤其是压力在棱点的全阶吻合和两负臂的尺度控制。Rellich 只识别实际匹配场及其 g，不能单独给出探针的这些性质。

## annular

[题面](review-annular/statement.md) · [annular](review-annular/manuscript.md) · [输入](review-annular/request.json) · [驳回](review-annular/binding.json) · [原回执](review-annular/return.json) · [独审](review-annular/verification.json)

- **Three domains and the two quadratic forms, paragraph 2 (announced edge expansion)**　文中承诺证明 g=sG(θ)+O(s^{2−1/16}) 及其微分估计，但未定义一般接缝上的坐标 s、θ，也未给出证明或出处。DP2 给出的是伴随体源解的 L² 法向迹估计，不能推出这项逐点展开。构造 Robin 载荷只需 q∈L²(Σ)，原稿省略了把 DP2 用于 Z 的截断步骤。

- **WC2, Dirichlet mode choice of error**　WC 允许 Q 的任意复 Dirichlet 特征模。由 e 的定义可以核对有限误差时的跳量，却还须说明每个模的弱法向迹直到 Γ 都属于 L²(Σ)。开面内的光滑性只给出局部结论。DP2 处理固定外域的伴随问题，原稿未给出或引用适用于 Q 且覆盖特征值情形的迹结论。

## reentrant

[题面](review-reentrant/statement.md) · [reentrant](review-reentrant/manuscript.md) · [输入](review-reentrant/request.json) · [无完整回执](review-reentrant/transport.json) · [错误](review-reentrant/error.json)

HTTP 500

## reentrant-02

[题面](review-reentrant-02/statement.md) · [reentrant-02](review-reentrant-02/manuscript.md) · [输入](review-reentrant-02/request.json) · [驳回](review-reentrant-02/binding.json) · [原回执](review-reentrant-02/return.json) · [独审](review-reentrant-02/verification.json)

- **RI4 末段、RI5 对 (RH.22) 的沿用及 RA5–RA6**　RH6 从频率不超过 N 的试探函数和振幅界直接推出 X_k(w_j) ≤ A_k N_j^{2k/3}。RI5 的第六行另用了每步按当前 G 重算、未经傅里叶截断的核三元组 w₀。每步固定三元组、只调其标量系数，保证了试探空间有限维，却未限制三元组的频率。RI4 对三元组的 C^k 估计已假设 (RH.22)，其中 u 含四阶项 P(Gh)，而 (RP.4) 还需要更高阶的图函数界。按所给论证反推，估计下一步的 X_k 会逐步要求更高阶的先验界。增大 B₀ 可以吸收 N 的固定幂，却没有给出与步数无关的 A_k。因而 (RH.18)、(RH.23) 在同一列实际修正上的适用性以及 RA6 的全阶收敛仍缺证明。

## price

[题面](review-price/statement.md) · [price](review-price/manuscript.md) · [输入](review-price/request.json) · [历史通过，停用](review-price/binding.json) · [原回执](review-price/return.json) · [独审](review-price/verification.json)

后续发现 RI5 需要实际增量的投影估计。此版本不再单独承重。

## minimum

[题面](review-minimum/statement.md) · [minimum](review-minimum/manuscript.md) · [输入](review-minimum/request.json) · [历史通过，停用](review-minimum/binding.json) · [原回执](review-minimum/return.json) · [独审](review-minimum/verification.json)

后续发现 RI5 需要实际增量的投影估计。此版本不再单独承重。

## both-real

[题面](review-both-real/statement.md) · [both-real](review-both-real/manuscript.md) · [输入](review-both-real/request.json) · [无完整回执](review-both-real/transport.json) · [错误](review-both-real/error.json) · [未绑定 correct](review-both-real/verification.json)

HTTP 500, worker file preserved separately, no service receipt

## paid

[题面](review-paid/statement.md) · [paid](review-paid/manuscript.md) · [输入](review-paid/request.json) · [驳回](review-paid/binding.json) · [原回执](review-paid/return.json) · [独审](review-paid/verification.json)

- **HT1 关于 HE 族满足开面先验的断言，参见 HE8、HQ3 和 HT5**　HE8 给出正臂图函数在复扇形上的全纯界，HQ3 给出实臂参数下的角变量延拓。HT5 还需要实际压力差 D=P_Q−P_E 对每个实角 θ 在固定圆盘 ／q−h／<h 内全纯，并满足 ／D(q,θ)／≤C L_* ／q／^(−p)，其中 h、C、p 对整族统一。文中没有证明从壁面和角变量的估计到这一场量估计的过渡，也没有给出可核对的 FC3、PD 条件与证明。

## return

[题面](review-return/statement.md) · [return](review-return/manuscript.md) · [输入](review-return/request.json) · [无完整回执](review-return/transport.json) · [错误](review-return/error.json)

HTTP 500

## return-02

[题面](review-return-02/statement.md) · [return-02](review-return-02/manuscript.md) · [输入](review-return-02/request.json) · [无完整回执](review-return-02/transport.json) · [错误](review-return-02/error.json)

HTTP 500

## return-03

[题面](review-return-03/statement.md) · [return-03](review-return-03/manuscript.md) · [输入](review-return-03/request.json) · [无完整回执](review-return-03/transport.json) · [错误](review-return-03/error.json) · [未绑定 wrong](review-return-03/verification.json)

Desktop restart; worker file preserved separately; no service receipt

- **S2–S3、命题 V、U1 第 1 项及 U10，(S1) 与 (NC1)**　所给解析章节从 S2 开始，缺少 (S1)。V 给出了 ／H／≤C／u／²，S3 和 V3 说明了如何在缩小的扇形和角变量带域上控制级数并反演坐标。缺少 (S1) 的原始域及参数量词，无法核实反演后的定义域是否满足 U 所要求的全部 (NC1) 界。

- **RA1、MV1、MV4–MV5，公式 (5) 与 (MV.8)**　题面和正文均未给出指定的四幂阻抗公式 (5)，也未定义 α_p、i(p) 和 S_p。MV4 从压力和距离权的估计推到 C(u) 拉回后的算子范数小扰动及统一强制性，缺少可核对的算子定义。逐面有界且虚部强制不足以推出这一致性。例如一般阻抗类允许 C=iM Id、M≥1，此时能量恒等式给出 Φ≤Σ_j‖g_j‖₂²/M，故仅凭共同的虚部下界无法保证统一的损失下界。此缺口影响指定实验中 (MV.8) 的建立及 OM、OC、LG 和 RF 的物理应用。

## third

[题面](review-third/statement.md) · [third](review-third/manuscript.md) · [输入](review-third/request.json) · [无完整回执](review-third/transport.json) · [错误](review-third/error.json) · [未绑定 wrong](review-third/verification.json)

Desktop restart; worker file preserved separately; no service receipt

- **RA1 and MV1, MV4–MV5, formula (5)**　RA1 引用的四幂阻抗公式 (5) 在题面和证明中均缺失。MV4 提到 χ(s)s^{α_p}、S_p 和 i(p)，但未给出各幂次、压力分量的配对及算子组成 R、H 的方式。逐个曲面上的有界性和强制性不能推出拉回后的一致有界性和算子范数连续性。例如 C(u)=iλ(u)Id 即使 λ(u)≥1，也可在 u 趋零时无界。因此无法核实 MV4 对 (RA.5) 的延用及 MV5 的双向比较 (MV.8) 对指定阻抗成立。这影响 MV、OM、OC、LG、RF 和 RD 关于实际 Φ 的结论。

## energy

[题面](review-energy/statement.md) · [energy](review-energy/manuscript.md) · [输入](review-energy/request.json) · [无完整回执](review-energy/transport.json) · [错误](review-energy/error.json)

Worker usage limit; no service receipt or worker verdict

## gain

[题面](review-gain/statement.md) · [gain](review-gain/manuscript.md) · [输入](review-gain/request.json) · [无完整回执](review-gain/transport.json) · [错误](review-gain/error.json)

Worker usage limit; no service receipt or worker verdict

## fourth

[题面](review-fourth/statement.md) · [fourth](review-fourth/manuscript.md) · [输入](review-fourth/request.json) · [无完整回执](review-fourth/transport.json) · [错误](review-fourth/error.json)

Worker usage limit; no service receipt or worker verdict

## angular-energy

[题面](review-angular-energy/statement.md) · [angular-energy](review-angular-energy/manuscript.md) · [输入](review-angular-energy/request.json) · [无完整回执](review-angular-energy/transport.json) · [错误](review-angular-energy/error.json)

Worker usage limit; no service receipt or worker verdict

## third-02

[题面](review-third-02/statement.md) · [third-02](review-third-02/manuscript.md) · [输入](review-third-02/request.json) · [无完整回执](review-third-02/transport.json) · [错误](review-third-02/error.json)

Worker usage limit; no service verdict

## paid-02

[题面](review-paid-02/statement.md) · [paid-02](review-paid-02/manuscript.md) · [输入](review-paid-02/request.json) · [无完整回执](review-paid-02/transport.json) · [错误](review-paid-02/error.json)

Worker usage limit; no service verdict
