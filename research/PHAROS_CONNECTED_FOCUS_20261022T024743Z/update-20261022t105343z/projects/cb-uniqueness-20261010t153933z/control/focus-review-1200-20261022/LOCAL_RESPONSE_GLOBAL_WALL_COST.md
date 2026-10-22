**局部实际响应到整壁控制：定量 Runge 的准确可迁移范围与成本**

2026-10-22；sub62；execution_backend: PHAROS。执行本轮 [HELPER_LOCAL_CONTROL_GLOBAL_WALL_COST](../../tasks/focus-review-1200-20261022/HELPER_LOCAL_CONTROL_GLOBAL_WALL_COST.md)。这是新的有界 primary-source／架构报告；不是上一份 R019 迁移报告的续写或重新验收。**SOURCE_READING / ADVICE_ONLY；以下新接口分析均未提交原生审核。**

**结论：本次没有找到可直接把 n37 的条件性实、零积分响应族转成完整第二零壁修补的现成定理。** 已核的定量 Runge 定理提供自由边界数据下的有限精度逼近：一般费用为精度倒数的指数，目标向稍大区域延拓时可降为幂次；它们没有证明本题固定复相位权重、实控制、零积分、完整出射条件下的相应可观测性，更没有原几何的可累计成本。n37 若成功，会支付一个真正的新输入——一族实际响应的两侧符号；与普通一阶实壁响应合看，还有下述“形式上只剩一个实积分约束”的潜在简化。但联合物理实现、实际残差对齐、定量费用和正终端宽度仍未支付。

本文保留预先固定的任意 k,d、系数严格为一的 p，以及完整合法 CB 材料／边界／自身外域和全部复 FF4。所有 E_D 都是实际完整出射解算子，不是新增物理入射或自由有效源。原审 C127 与 R019 在其准确范围内继续有正面信用；没有因缺少本项目 native id 将它们降为错误。

**1．先固定 n37 假说，并保留已经读到的成本反检验。**

固定一个实际有限正宽合法 D，令 Γ=∂D、q=∂νU_D[p]。取固定开环带 A，且其闭包位于 q≠0 的壁片；零点本身和其余完整壁都保留。Σ 是固定、严格分离的完整观察壁，R=U_D|Σ，q_Σ=∂NU_D|Σ。记

\[
 \mathcal E g=\gamma_\Sigma E_D[g],\qquad
 \mathcal T r=\frac i4\mathcal E(r/\bar q),\qquad
 r\in C_c^\infty(A;\mathbb R),\quad\int_A r\,dS=0.       \tag{1}
\]

n37 尚在检验：是否对规定目标域中的每个 r，两个符号都能由同一原 p 下的真实几何序列、在整个固定观察 X 范数中归一实现。本文按这个**假说**分析；不证明其循环／协方差／多相位构造。若 n37 最终只给更小的 r 域或额外矩约束，下面相应的范围简化必须一并收缩。

首先全文读了 [实际内壁函数控制筛查](../launch-20261021/C_ACTUAL_INNER_WALL_FUNCTION_CONTROL_SCREEN.md)。其六通道作者／helper 分解给

\[
 \|Q_{N,h}\mathcal T_h f\|_2
 \le C_h e^{-c_h\sqrt{N+1}}\|f\|_{H^5},\qquad
 c_h=\frac{\pi\ell}{2\sqrt2\,a_{\max}},\quad\ell=1/4.    \tag{2}
\]

它排除满足该卡宽度阈值的完整解析目标空间上的有界右逆，也保留实际入口的实控制约束。n37 的环带未被假定处在同一内腔，故不能把这里的长管系数强加给它；可继承的教训是必须先付完整传播费用，不能由自由复入口代替真实入口。

随后全文读 n36 [RESULT](../../workers/stage11n/results/launch-20261022/C_WHOLE_WALL_TOROIDAL_CLOSURE/RESULT.md)，并定向读其 [P §6](../../workers/stage11n/results/launch-20261022/C_WHOLE_WALL_TOROIDAL_CLOSURE/P.md)。那里在一个固定分离几何上得到作者级解析平滑界，并构造宽度 τ 小于传播宽度 η 的有界目标序列，其任何完整线性修正费用至少为 C_D exp((η−τ)N)。这些目标已满足所列标量通量和点值零条件；它们**没有被证明是某个实际设计的残差**。这是指定未归一解析逆的失败，既不否定所有适当加权的逆，也不否定所有非线性构造。

对 (1)，固定 A 上乘 $1/\bar q$ 是有界的光滑乘子，不能消去分离传播的平滑性。其常数依赖 inf_A|q| 及所需导数；“环带避零”不等于环带缩近零点或基体变化时常数一致。两侧符号也不等于高频传输下界。本文因此不再建议同阶 Sobolev 逆或未支付宽度损失的解析逆。

**2．主来源真正给了什么。**

Rüland–Salo，*Quantitative Runge Approximation and Inverse Problems*，实际读取 [arXiv:1708.06307v1](https://arxiv.org/abs/1708.06307v1)，2017-08-21；当前 arXiv 仅列 v1，正式发表信息为 IMRN 2019(20), 6216–6234。Theorems 1–3 的设置是：有界 Lipschitz D₁ 紧含于 D₂，$D_2\setminus\overline{D_1}$ 连通；Γ₀⊂∂D₂ 非空开；实对称一致椭圆散度算子 L，主系数在三维 Lipschitz、零阶有界；D₂ 的 Dirichlet 问题非共振。纯 Helmholtz 可取 L=Δ+k²，但仍须满足这个辅助域的非共振条件。

对 Lh=0，Theorem 2 给边界迹支撑在 Γ₀ 的 u，满足

\[
 \|u-h\|_{L^2(D_1)}\le\epsilon\|h\|_{H^1(D_1)},\qquad
 \|u\|_{H^{1/2}(\partial D_2)}
 \le C\exp(C\epsilon^{-\mu})\|h\|_{L^2(D_1)}.           \tag{3}
\]

若 h 是 $D_1\Subset\widetilde D\Subset D_2$ 中稍大域上的解，Theorem 3 改为

\[
 \|u-h\|_{L^2(D_1)}\le\epsilon\|h\|_{H^1(\widetilde D)},\qquad
 \|u\|_{H^{1/2}(\partial D_2)}
 \le C\epsilon^{-\mu}\|h\|_{L^2(D_1)}.                 \tag{4}
\]

常数依赖这些域、控制开片、系数界及第二种情形的延拓余量；不是未知几何族的一致常数。实际读了 §2 的稠密性证明和 §4 的完整对偶证明：截去小奇异值 σ_j<α，控制为 Σ_{σ_j≥α}(β_j/σ_j)φ_j；其范数≤α⁻¹‖h‖。完整复／实标量边界观察的定量唯一延拓控制被丢弃的目标尾；在稍大域积分分部把对数稳定性换成内部 Hölder 稳定性，得到 (4)。这套证明方法可借，**其中的实际伴随观察不能换成另一个观察而不重证**。[原文 §§2、4](https://arxiv.org/pdf/1708.06307v1)

为明确 Helmholtz 参数，另读 García-Ferrero–Rüland–Zatoń，*Runge Approximation and Stability Improvement for a Partial Data Calderón Problem for the Acoustic Helmholtz Equation*，[arXiv:2101.04089v1](https://arxiv.org/abs/2101.04089v1)，2021-01-11；当前仅列 v1。以下号码按该版，不冒称已核后来的排版等价。对纯 Helmholtz，Theorems 1–2 沿用上述嵌套／连通补集／开片设置，要求 k≥1 和

\[
 \operatorname{dist}(k^2,\operatorname{spec}(-\Delta_{D,\Omega_2}))
 >c k^{2-n}.
\]

相同类型的 L² 误差／H¹ 目标归一下，H^{1/2} 控制成本分别是

\[
 C\exp(C k^s\epsilon^{-\mu})\|v\|_{L^2(\Omega_1)},
 \quad\mu>1,\ s\ge n+6;
 \qquad
 C e^{Ck}\epsilon^{-\nu}\|\widetilde v\|_{L^2(\Omega_1)},
 \quad\nu>1.                                          \tag{5}
\]

第二式要求 $\widetilde v$ 在稍大的 $\widetilde\Omega_1$ 上解方程，误差以其 $H^1(\widetilde\Omega_1)$ 范数归一。§3 的 SVD／对偶证明支付这两个率；开片和延拓间隙依赖须保留。论文 §1.1 明确选择有界 Dirichlet 设置，辐射／阻抗只是讨论，未证明为本文版本；其特殊球环定理也不是当前环面控制定理。[原文 pp.2–3、9–12](https://arxiv.org/pdf/2101.04089v1)

固定原 k 不能为了 (5) 改选频率。k≥1 可在合法坐标缩放中重写，但相应域和全部常数也必须缩放；这不支付 Dirichlet 谱距，也不把 Dirichlet 截断变为真实 outgoing DtN。

Onofrei 的 [2014 正式论文](https://www.math.uh.edu/~onofrei/JIEA-paper.pdf)，*Active manipulation of fields modeled by the Helmholtz equation*，JIEA 26(4), 553–579，确实保留出射性。Theorem 2.1 在规定分离源域／控制域、虚拟源域 Neumann 非共振及有界控制域 Dirichlet 非共振下，给自由复源的边界 L² 任意精度逼近；Corollary 2.2 给解目标在内缩区域的 C² 逼近，外区域另有 B 的谱条件。Lemma 3.1 用完整复伴随核、延拓和跳跃关系证明稠密；Remark 3.2–3.3 给 Tikhonov 与最小范数表征，**不提供可代入本题的精度—源范数显式率**。§5 的所读成本讨论／数值也不是该率。这里没有 r 实且零积分的限制，更没有被动障碍形变的实现。[Theorem 2.1、Corollary 2.2、§§3、5](https://www.math.uh.edu/~onofrei/JIEA-paper.pdf)

Onofrei 的外区域选项不能被忽略：它确实能讨论外部辐射场。另一方面，不能任取围住源的完整薄 collar 当作其普通有界控制域；其证明 (3.13) 要求从源区传播到所需补集分支。已有 [来源卡](../../literature/notes/Onofrei_2014_C_fixed_incoming_20261022.md) 已指出这个准确接口。任意整 collar 内的解与一个完整外壁的出射相容迹，是不同的目标空间。

另对“任意强边界范数”的近邻结果作范围筛查：Alberti，[arXiv:2205.00994v2](https://arxiv.org/pdf/2205.00994v2)，2022-10-13，Theorem 2／随后评论，允许实标量有界域问题中的正齐次成本 f，其有限值域必须在整个 H^{1/2}(∂Ω) 稠密；给固定 ε 的有限 C(ε,f)，**没有 ε 的显式率**。它还有所列统一椭圆／逆界和内部域几何条件。把不满足本题相位／零均值／支撑限制的控制费用设为无穷，不能满足这个稠密性前件；该来源不是绕过实约束的办法。仅筛读陈述／评论，未借其完整证明信用。

**3．为什么自由边界 Runge 不能直接用于 (1)。**

以下是本报告的算子接口分析，不是上述论文已经证明的本题推论。对真实复线性 $\mathcal E$ 取复 L² 伴随，内积约定为 $\langle g,z\rangle=\int g\bar z$，令 $z=\mathcal E^*\psi$ 在 A 上的限制。将输出视为实 Hilbert 空间，则

\[
 (\mathcal T r,\psi)_{\mathbb R}
 =\frac14\int_A r\,\Im(z/q)\,dS.                     \tag{6}
\]

所以在“所有紧支撑零积分 r”这个假定域内，(1) 的湮灭条件是

\[
 \Im(z/q)=\text{一个实常数}\quad\hbox{于 }A.           \tag{7}
\]

它不是 z=0。自由复 Dirichlet 证明用全复 Cauchy 信息启动唯一延拓；(7) 只约束一个实分量，还有常数自由度。给 (7) 套普通边界唯一延拓会漏掉另一个分量。非零相位绕数不提供缺失的定量观察不等式。若只控制外壁相位，须先将相位测试通过相应实伴随送入 (6)，不能删去该投影。

文献对实系数、有界 Dirichlet 问题也可在实函数空间工作；这与“复出射解的边界值被限制在 $i/\bar q$ 乘一个实函数”不是同一件事。把任意复控制投影到这条实线会改变其输出。对出射解取实部／虚部通常引入 incoming 分量，也不能借此维持原问题。零积分的投影会额外减去一个实际响应列，不能无成本处理。

**本次公共窄检索未找到同时处理 (7)、零积分、真实外部辐射及所需强范数费用的现成主来源。** 这只是本次所查定理的覆盖结论，不是文献不存在定理的断言。Alberti 的实值设置也没有处理这个特定限制。

**4．n37 若成功，确有一个比“增加符号”更具体的条件性用途。**

同一基体的普通实法向一阶响应为 $\mathcal E(-qf)$，$f\in C_c^\infty(A;\mathbb R)$。形式上合并两种方向，源迹是

\[
 g=-qf+\frac{i r}{4\bar q}.
\]

在固定避零 A 上，准确的代数关系是

\[
 \left\{-qf+\frac{i r}{4\bar q}:f,r\in C_c^\infty(A;\mathbb R),
                  \int_A r=0\right\}
 =\left\{g\in C_c^\infty(A;\mathbb C):
                  \Im\int_A\bar q g\,dS=0\right\}.     \tag{8}
\]

确切反解为 $f=-\Re(g/q)$，$r=4\Im(\bar qg)$；只在 A 除 q，未选择全局相位分支或跨越零点。因此，若 n37 真给全部规定 r 的两个符号，**两种形式响应合起来的源限制只剩一个实矩条件，而非每点缺一个实分量**。这提供了接近自由复控制的具体理由。

但 (8) 是源／响应的线性代数，不是单个合法障碍的可达域定理。尚须证明在同一个真实微扰序列中，以共同响应尺度合并普通一阶形变和 n37 高振荡补偿，保持全部交叉项、原载荷和成本。两份场相加或相减本身不构成一份物理散射场。没有在本报告证明或代替 n37 的这项物理工作。

相应地，两种方向的共同湮灭条件简化为

\[
 \Re(\bar qz)=0,\quad\Im(z/q)=c
 \quad\Longleftrightarrow\quad z=icq\ \hbox{于 }A,
 \qquad c\in\mathbb R.                               \tag{9}
\]

若另已证明此实际 $\mathcal E$ 从自由复片控制到所选完整迹空间的稠密性，则伴随单射使 (9) 的解空间至多一实维。这是条件性架构简化；本文没有从有界域 Runge 偷渡该外域稠密性，也没有把“闭包余维至多一”称为 Fredholm 指数、闭像或有界逆。它尤其不继承 R019 的两维缺陷。

允许合法实外壁速度 σ 时，形式全修正为

\[
 \mathcal L(f,r,\sigma)
   =\mathcal E\left(-qf+\frac{i r}{4\bar q}\right)
        +q_\Sigma\sigma.                             \tag{10}
\]

完整输出湮灭测试还要求 $\Re(\overline{q_\Sigma}\psi)=0$。实际目标 −R 必须与这些测试相容。即使解决了 L² 闭包问题，也还须在每个 q_Σ 零点保留光滑实模条件

\[
 -R-\mathcal E g\in q_\Sigma C^\infty_{\mathbb R}(\Sigma),
\]

不能只解 $\Im(\overline{q_\Sigma}(R+\mathcal E g))=0$ 就除掉全部零点／喷流要求。有限余维的形式输入条件没有代付这些完整壁条件。

**5．出射性与目标空间必须先对准。**

n37 在强 X 中实现的每个方向本来就是出射场；它不声称 X 中任意 Helmholtz germ 可达。对围住 D 的完整 Σ，出射修正的两份迹满足

\[
 \partial_Nv=\Lambda_\Sigma^{\rm out}(v|_\Sigma).
\]

若强行以 v 逼近整个 collar 上的 −U_D，值和法导同时趋近会要求

\[
 \partial_NU_D=\Lambda_\Sigma^{\rm out}R.
\]

而实际差为 ∂Np−Λ_Σ^{out}(p|Σ)，即原 incoming 负载；它不为零，否则 p 与同边界出射解的 Cauchy 唯一性会使平面波出射。这说明不能把“消去墙上值”替换成“消去整 collar 场”。这是输出相容性检查，不是完整零壁不可能定理。

完整第二零壁只要求在移动的 Σ 上消去值；应使用出射相容的迹／提升，并保留相应法导和外壁评价项。对固定原 p，真实差场始终出射；使用自由复边界工具只有在其输入由真实几何实现时才是合法中间分析。所读有界域结果没有自动给出这个外域／完整壁版本；将观察 collar 放入截断域，还可能失去其“去掉观察域后连通”的假设。

**6．费用为什么尚不足以支持正终端宽度。**

先区分两个精度尺度。若实际残差在欲收敛范数中的大小是 e，而其可用延拓／强范数为 M，则 (3)–(5) 的误差预算是 εM，不是 εe。要实现相对误差 θe，必须选 ε≤θe/M。没有对实际残差族的 M/e 控制，固定相对精度也不能保证统一费用。实轴小误差和解析延拓有界不是同一个数据。

即使乐观假设 M≈e，若直接以 ε≈e 强求下一误差 O(e²)，这些定理给的成本上界形如 e exp(Ce^{−μ}) 或 e^{1−ν}。这种上界不能证明步骤小；**它的发散也不是该实际残差必然需要大控制的下界**。相反，固定 θ<1、若能有同一强范数中的一致可实现控制成本 Ke，配合受控二阶余项，本来可能支持非精确 Newton／线性收敛。因而结论不是“Runge 费用大所以任何迭代都不可能”；缺的是这些一致性在本题的实际证明。

报告写作期间读到了 [sub61 的 C127 完整成本来源卡](C127_COST_SOURCE_CARD.md)。它恢复原固定 a,φ、基体、观察 collar 版本的

\[
 \varepsilon_N=m_N>0,\quad t_N=\sqrt{Nm_N},\quad
 m_N=O_L(N^{-L})\quad\hbox{对每个固定 }L,
\]
\[
 \left\|\frac{U_{D_N}-U_D}{\varepsilon_N}
           -\frac i4E_D[r/\bar q]\right\|_X
 \le C/N+t_N+C t_NN^6,                               \tag{11}
\]
\[
 \|\rho_N\|_{C^m}
 \le C_m\big(\sqrt{\varepsilon_N}N^{m+1/2}
                 +\varepsilon_NN^{m+4}\big),\qquad
 \frac{\|\rho_N\|_{C^0}}{\varepsilon_N}
 \ge c\sqrt{N/\varepsilon_N}\longrightarrow\infty.     \tag{12}
\]

这里引用的是该读卡所恢复的原证明／原审范围，不冒称本人再读了原 C127 P。下界确实针对该已构造序列，不能仅因几何趋零就把它称为成本≤K×响应的修正器。m_N 没有已付下衰减率、单调性或可反解的 ε_N 尺度律；(11) 在 N 中有率，不等于在给定残差大小中有率。n37 的多相位实现仍须给自己的完整估计，不能直接把 (11)–(12) 扩大为新族的统一结论。它也未被这条特定序列的成本下界否定。

普通 Runge 的 H^{1/2} 源范数不控制合法光滑壁图的高导数。对固定实 collar 中的 Helmholtz 误差，可在严格内缩后使用解析内部估计得到一个较小复宽；但必须实际给出该宽度与常数，并在每次变形后保持同一正间隙。没有“L² 逼近自动保任意解析宽度”的结论。非零紧支撑实控制也不能被称为完整连通解析壁上的解析函数；原题允许 C∞ 几何，这个事实不妨碍光滑构造，却阻止直接套旧解析壁图范数。

要从这些工具走到闭合，仍须同时得到：实际目标在受限像／闭包中的对齐；控制选择的所需强范数与 ε 的费用；真实非线性响应的尺度和余项；每次变化后 q、避零环带、前向逆及观察 collar 的共同余量。其消费者必须能使实际几何步骤在所需 C^m 范数中可求和，并有

\[
 \rho_*=\rho_0-\sum_j\delta_j>0
\]

或独立证明一个始终固定的正观察复宽，同时保正分离、嵌入与三项连通性。本文没有把这些义务打包为“假设存在整壁逆”的条件定理。

R019 的成功恰在于其指定轴对称族已经支付全高模指数归一化、完整实相位下界、明确有限缺陷、实际连续 section 和正宽迭代，再以物理反馈／联合 degree 消去辅助控制。此信用完整保留。这里没有将它扩大到所有方位模式或当前环面，也没有将局部 q 绕数等同于 R019 的参数边界 degree。n37 的可能进步位于源方向的物理实现，尚未替代这些全函数定量输入。

**7．只建议一个后续独立输入：实际残差的受限伴随检验。**

若 n37 真返回其宣称的全零积分 r 域，可由 main 在已有角色中安排一个固定 D、A、Σ 的有界问题：用真实 outgoing $\mathcal E$ 的伴随，判定

\[
 \mathcal E^*\psi=icq\ \hbox{于 }A,\quad c\in\mathbb R,
 \qquad\Re(\overline{q_\Sigma}\psi)=0\ \hbox{于 }\Sigma  \tag{13}
\]

的解空间，并检验 (−R,ψ)_R。完整保留 Σ 的伴随跳跃、原 p 和所有 q_Σ 零点。输出应为一个不相容见证，或有证明的湮灭子分类／实际残差消去；不能把 (13) 未发现见证写成精确可达或低成本。这个问题不要求完整逆、不重做 n37 协方差，也不增加端口／腔／模态。它可与 sub64 的端点检查由 main 合并去重，本文不派新任务。若它失败，停止对应的目标对齐设计；若通过，也只清除定性闭包这一关，费用与物理合成仍另欠。

**阅读账本与版本边界。** 路径均相对本项目根；长输出截断后对承重范围作了窄读补齐。

| 来源 | 本次实际读取范围 |
|---|---|
| 本 TASK、PROBLEM.md、OPERATOR.md | 全文；只执行当前有界 helper 任务，不接管主 Goal 或排班。 |
| expert_guidance/GUIDANCE.md | 当前顶部 1–34 行、禁引段 131–149；初次还显示较多历史，不以它们覆盖当前指令。 |
| replenish6-closure-mechanisms-20261022 的 START_HERE.md、POLICY.json、USER_REQUEST.txt | 三份全文。 |
| N37_PHASE_VORTEX_BALANCED_NONLINEAR_RESPONSE.md | 全文；只把其新机制当猜想。 |
| C_ACTUAL_INNER_WALL_FUNCTION_CONTROL_SCREEN.md | 全 421 行，先于新的外部文献检索。 |
| n36 C_WHOLE_WALL_TOROIDAL_CLOSURE | RESULT 全 68 行；P 373–497，即完整 §6。未读或认证其余 P、S 或自审。 |
| C_GLOBAL_FAILURE_SYNTHESIS_0115.md | 全 178 行；其中旧建议不作为本次派工命令。 |
| COUNTEREXAMPLE_PROGRESS_20261022_1203.md | 全文，保持报告时点；未重新读取其引用的原生事实证明。 |
| R019_CURRENT_WALL_INVERSE_TRANSFER.md | 本轮定向 1–145 行及已显示的后部机制／阅读账；不重读 R019 原 P、原审，不重新计旧迁移成果。 |
| N_C126_C130_ORIGINAL_SOURCE_REUSE.md | 1–115，重点 C127 完整响应与固定观察版本；不转授作者原件阅读信用。 |
| C127_COST_SOURCE_CARD.md | 本轮收到后全文读取；原 P／四份原审阅读归 sub61。本文仅消费其准确恢复结果。 |
| 1708.06307v1 | 现存 txt 1–200、267–435；完整主要陈述、§2 稠密机制、§4 对偶证明。§3 全部量化延拓证明及全文其他部分未本轮通读。当前 arXiv 版本、正式出版元数据另核。 |
| 2101.04089v1 | 官方 PDF §§1.1–1.3；Proposition 3.1、Theorems 1–2 的完整对偶证明；Lemma 3.2 陈述及证明前段。未完整读取 §2 的量化延拓源证明或 §5。网页确认只列 v1；出版页显示 2022, 16(1), 251–281、2021-05 修订，不宣称已核出版稿逐字等价。 |
| Onofrei 2014 | 现存 txt 1–205、245–465、540–582；另定向 818–839、875–892、935–960、1000–1046、1150–1220。完整 Theorem 2.1 及其稠密证明／Tikhonov，Corollary 2.2 陈述，§5 费用讨论指定段；未读其完整 Corollary 证明或数值图，不运行计算。作者正式 PDF 元数据另核；旧来源卡全文。 |
| Alberti 2205.00994v2 | 官方版本页；PDF §2.1 实函数／逆界设置的定位段、§3 Theorem 2 和随后评论。未读完整证明或采用其随机方法。 |
| GM / native graph | 本轮未调用 gm_get／fact_get；c19896a3d6b502bb 和 710f3a7e2925744b 的地位只按已指定公共基线保留，无新增事实／身份提升。 |

外部搜索只使用公共一般数学词：quantitative Runge、Helmholtz partial boundary、real-valued controls、complex phase weights、zero mean、analytic/Gevrey norms、arbitrary boundary norms；另按题名查版本／勘误。本次未见明确相关勘误记录，但不将搜索未命中当成不存在证明。未使用非主来源网页建立数学结论。新 PDF 的网页截图曾失败；随后以官方 PDF 直接文本提取核清 (5) 的指数位置，未进行数学计算，也未重复保存既有论文。

读取时的行政字节绑定：

```text
本任务             9fbc4d35dab39db04801fdec10bfd2b2ad81493c6cbedcae43bc7b869fc374f7
内壁函数控制卡     eb73debd1e2ef5477493bcbd94cf06f002f4f498a38bc4f7218948cfc75a288b
n36 RESULT         edcd896c417d7221beca57097e824ddaf5c8c8cd51b9f70f9e300d4c0b4d4a1e
n36 P              340a18581962a1edb3933f10309d93df0ffc8820808750e4fc83c44025908eaf
C127 成本卡        4018cec97b00f395b5bfb13664499e9f54eddadc563b10f4c3f5ae2cd118d31a
1708.06307v1 txt    15055f9558a49db9cac83546c4659abc9a13ad2a2091c528ef976b7d3da6621a
Onofrei 2014 txt   8a6059568a896760094209905c045f85716b7d6db0c35432e1e4de12af1097b6
```

本轮唯一交付修改为此公共报告。没有证明 n37、构造新环面源、执行数学计算、新开 actor／gate、修改事实／GM／根策略／Goal／模型／账户、操作二维或外发。主线程既定控制／宏审锚点不由本 helper 改动。本次有界任务自然结束，无自主后继。
