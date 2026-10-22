# C3：固定原平面的闭合复零壁——原始 nodal/Runge 迁移检验

2026-10-22（香港）· sub57 · execution_backend: PHAROS · **ADVICE_ONLY；本次有界任务自然完成**。
执行 `tasks/launch-20261021/helper_c_fixed_incoming_nodal_design.md`。以下来源读取与接口推理不是本项目新事实，没有 fact_submit。

**结论：已读四项原始来源的承重接口，没有一项直接供应固定系数一原平面下的两张完整 CB 复零壁。** 两个独立缺口不能互相代付：闭壁 collar 的源域/补集与完整 incoming 数据限制；复共同零壁的余维一退化与实相位修补。一个正面工具确实可用：共同材料内适当源面上的出射基本解，可以逼近**一张**完整壁的 Dirichlet 数据；不能把它误报成只能控制开片。该工具仍未提供第二张零壁或任意整 collar 的 Cauchy 数据。

本次具体测试了“实局部本征场造两壁 → 减去原 p → 内源 outgoing Runge → Thom 保壁”的构造架构，逐项定位了未满足的假设。没有把缺口改名为新 worker 任务；没有否定其它非微扰构造，也没有宣布一般 CB 唯一性。

**原始来源及实际阅读。**

| 来源 | 亲读的承重位置与正面内容 | 对本任务的边界 |
|---|---|---|
| Enciso–Peralta-Salas, *Bounded solutions to the Allen–Cahn equation with level sets of any compact topology*, Analysis & PDE 9 (2016), 1433–1446；[正式 PDF](https://msp.org/apde/2016/9-6/apde-v9-n6-p05-p.pdf)，arXiv:1506.00940v1 | 正式版 §2 全部，Definition 2.1、Theorem 2.2、Remark 2.3，pp.1435–1440。实 Helmholtz 整解，任意指定单个紧定向超曲面的拓扑，以及若干满足其 not-linked 条件的分量；保非零梯度与衰减。 | 使用填满的、两两不交的本征域；实核与最后的正则 Bessel 整解不满足本任务的固定 incoming 条件。多分量定理不提供嵌套同源两壁。 |
| Enciso–Hartley–Peralta-Salas, *A problem of Berry and knotted zeros in the eigenfunctions of the harmonic oscillator*, JEMS 20 (2018), 301–314；[正式 PDF](https://ems.press/content/serial-article-files/32276)，arXiv:1503.05101v1 | Lemma 2.2 全文、§4 全证明及 §5 余维比较，pp.304、306–313。Helmholtz 中间场为有限正则 Fourier–Bessel 和；局部两实场横截、全局逼近及秩二稳定性。 | 稳定对象是复场余维二 link。§5 本身明确指出余维一 collar 的补集不连通，须另用填满内部的第一本征函数，不能照搬 §4。 |
| Onofrei, *Active manipulation of fields modeled by the Helmholtz equation*, J. Integral Equations Appl. 26 (2014), 553–579；[作者保存的正式 PDF](https://www.math.uh.edu/~onofrei/JIEA-paper.pdf) | §2、§3 全部，尤其 Theorem 2.1、Corollary 2.2、Lemma 3.1 的 (3.12)→(3.13)，pp.555–565。源在固定内置源面，实际 outgoing 双层势，控制分离区域；内缩后提升到 C²。 | 传播必须能从源域到达有关补集分支。完整围源 collar 截断这一步。原文“simply-connected”用词在三维不能自动保证无空腔；不能据此把球壳纳入 (3.13)。 |
| Alves–Antunes, *Wave scattering problems in exterior domains with the method of fundamental solutions*, Numer. Math. 156 (2024), 375–394；[正式全文](https://link.springer.com/article/10.1007/s00211-024-01395-x) | §§2–3 及 §4 Theorem 1 全证明，pp.377–380；Theorem 2 陈述与证明首段另读。内置源面上的 outgoing 点源对一张边界的 H^{1/2} 值迹稠密。 | 本卡仅使用实 k>0、真实连通内域/连通外域的 proof。定理写任意复 κ 的范围不在本次采用之列。值迹稠密不是任意 collar 数据稠密，也不保证有限点源精确达到零值。 |

来源笔记分别在 `literature/notes/{1506.00940_C_fixed_incoming_20261022,1503.05101_C_fixed_incoming_20261022,Onofrei_2014_C_fixed_incoming_20261022,Alves_Antunes_2024_C_fixed_incoming_20261022}.md`。精确本地行号、版本差异、下载/未读范围、SHA256 与检索记录在 `subagents/sub57/review_binding/nodal_design/READING_LEDGER.md` 及 `SOURCE_SHA256SUMS`。四份正式 PDF 和各自一次提取的文本均保存在 `literature/papers/`。没有把 snippet、下载或相邻证明算作全文阅读。

**1. 一场两壁若真正造出，原题消费者是合法的。**

令 K 为紧源集，p(x)=exp(ik d·x) 中 k,d 预先固定、系数一。假设 s 在整个 R³\K 解 Helmholtz，真正 outgoing，并且 U=p+s 在两张完整、光滑、一侧嵌入闭壁 Σ_j 上为零。还必须有两个不同的合法有界材料 D_j，Σ_j=∂D_j，K 紧含于 D_1∩D_2，且每个材料、完整边界及自身外域分别满足原 CB 条件。

于是每个**完整自身外域** G_{D_j} 都包含在 R³\K 内；U 在其中满足原方程、整壁零值和同一个 radiation 条件。外 Dirichlet 唯一性识别 U=U_{D_j}[p]，所以两者是同一 s，完整 FF4 逐角相等。这里没有丢失 union 所隐藏的流体，没有新增物理测量，也无需先把拟设复源系数解释成实际表面密度。**虚拟源只在成功的完整几何实现后才被屏蔽于材料内。**

对于一张连通闭合嵌入定向曲面，可取其有界侧作材料并检查上述条件；若两张壁互不相交且均包住同一非空 K，其有界侧必须嵌套。源点放在壁外再用“以后加材料管包住”补救，会改变完整边界，必须重新支付新增壁的全部复零条件。本卡没有作这种补救。允许相交零壁的其它几何也没有被排除。

**2. 实零壁与复零结：稳定性不能交换。**

2016 Theorem 2.2 的实际办法是：把各曲面解析化，分别缩放使有界域的第一 Dirichlet 本征值为1，取正本征函数；Hopf 给整壁非零梯度；在填满的域及其延拓邻域逼近；最后实标量 Thom 稳定性保壁。缩放到原 k 是允许的几何选择，但并不选择原 incoming 波。两两不交的填充域没有共同非空内部 K，也不涵盖所需嵌套两壁。

2018 Lemma 2.2 的局部输入则是两张横截解析曲面各自的 Cauchy–Kowalevski 解。复零集满足 rank(∇Re v,∇Im v)=2，因此在三维是曲线。其稳定性正靠这个秩二条件。论文 §5 已明确区分余维一并采用另一填域办法；不能说作者没有处理超曲面，也不能把其超曲面办法说成复秩二结果。

以下是本任务的 **ADVICE 接口判断**：在一个共同复零的光滑壁上，Re U、Im U 的切向导数都为零，两个梯度只能沿同一实法向，秩至多1。因此不满足上述复 link 稳定性前件。即使 q=∂ν U 处处非零，实法向位移 h 对场扰动 δU 的首阶消零要求仍是

\[
\delta U+q h=0,\qquad h\in\mathbb R,
\qquad \Im(\overline q\,\delta U)=0\quad\hbox{on the entire wall}.
\]

这只是标明缺失的相位行，不是新实逆或 C067 二阶推导。一般复小扰动不保持整壁：局部模型 sin(kx₁)+iε cos(kx₁) 仍解 Helmholtz，却没有共同零点；此模型只反检验错误的 Thom 引用，**不是固定原平面物理反例**。q 的临界零点还需额外分析，不能删去。C109 的复传递逆没有补上这条实约束。

**3. outgoing Runge 的准确源域与补集接口。**

先区分近似对象：A 表示有正厚度的紧逼近区域，O 表示允许点源的开集，O∩A=∅，且本任务要求 O⊂K⊂D_1∩D_2。固定

\[
\Phi_k^+(x-y)=\frac{e^{ik|x-y|}}{4\pi|x-y|},\qquad
\mathcal R_O=\operatorname{span}\{\Phi_k^+(\cdot-y):y\in O\}.
\]

原文采用的对偶机制可在这里作如下**精确筛查**，本卡不给它事实身份。对有限复测度 μ 支撑于 A，令 F_μ(y)=∫_A Φ_k^+(x-y)dμ(x)。则

\[
v\in\overline{\mathcal R_O}^{C^0(A)}
\iff
\int_Av\,d\mu=0\quad\text{for every }\mu\text{ with }F_\mu|_O=0.
\tag{R}
\]

这是 Hahn–Banach 的具体 annihilator 条件，不是假定所有局部解自动满足它。若允许源集只有点/曲线而无内部，以该实际源集替代 O 后 (R) 仍是精确条件，但“每个分支放一个点”并不自动使解析场为零，需另有唯一性输入。F_μ 在 A 外解析。若 O 在 **R³\A 的每个连通分支，包括无界分支** 中都含有非空开片，则唯一延拓使 F_μ 在 A 外全零；由 (Δ+k²)F_μ=−μ 和局部解的 cutoff 配对，可得 (R) 对任何 A 邻域内的 Helmholtz 解成立。先在稍厚 A 上做 C⁰ 逼近，再用内部椭圆估计，才得到内缩区域的 C¹/Cauchy 控制。仅在一张二维曲面上的值逼近不能这样升级。

对有限光滑、正厚度 collar，漏掉一个补集分支不是无关技术问题。可在该分支选非零齐次场，跨它的边界向 A 内平滑截断，令 F 在其它分支为零、μ=−(Δ+k²)F。无界分支取 outgoing 场，保证 F 仍 outgoing；有限分支可取局部整解。于是 μ 支撑 A、F|_O=0，而该漏掉分支内某点 z 的 Φ_k^+(·−z) 在 A 邻域为合法局部解且其 μ 配对为 F(z)≠0。这是 (R) 的具体未消 annihilator。这里的截断仅用于**对偶诊断**，不是在 eventual material 外添加设计源。

特别地，围住整个 K 的完整闭壁 collar 将 K 所在侧与无界侧分开，O 不可能到达外侧。两张严格嵌套 collar 之间还有无源的中间分支；不能独立指定两边任意局部场。给开片切一道缝可以改变补集，但合缝时的完整零条件与近似成本不受原定理控制。增加源数或将复系数取大都不能改变 (R)。

这与通常允许自由整解的 Runge 不同：自由整解可承担另一类无穷远数据，而本任务的修正空间被限定为 outgoing。也与单一边界值稠密不同，后者见第5节。

Onofrei 的实际证明在 (3.12) 先使 adjoint 层势在 D_a' 内零，再在 (3.13) 延拓到控制区的整个补集；只有源域所在连通分支内可直接这样做。球壳在三维虽然 π₁=0，却把内腔与无穷远隔开。因此不能只援引该文 §2 对 domain 的 simply-connected 定义来支付 (3.13) 的传播。其图示的分离控制区/开扇区保留了通道；本卡不把这个限定读成所有主动控制无用，也不将论文扩到一个它的证明没有处理的封闭 collar。

**4. 固定 incoming 的全模约束：衰减不等于 outgoing。**

2016 的核由实 Y-Bessel 构成；2018 用 cos(r)/(4πr)。最终两篇都产生正则 j_l 的整解。它们有 incoming 与 outgoing 两部分。O(r⁻¹) 衰减本身不等于 Sommerfeld。取实部或共轭也会改变 outgoing/incoming 分解。Herglotz 场 ∫_{S²} exp(ikω·x)g(ω)dω 也选择了新的整个入射谱；原 p 对应固定的 δ_d，而非可调光滑密度 g。允许这类场作辅助数学函数，不允许把它作为自由物理入射后靠缩放消掉。

在包含全部 K 的球外，用标准正交复球谐展开原平面：

\[
p(r\theta)=\sum_{l=0}^{\infty}\sum_{m=-l}^{l}a_{lm}j_l(kr)Y_{lm}(\theta),
\qquad a_{lm}=4\pi i^l\overline{Y_{lm}(d)}.
\]

任何合法设计场都只能具有

\[
U_{lm}(r)=a_{lm}j_l(kr)+b_{lm}h_l^{(1)}(kr)
=\tfrac12a_{lm}h_l^{(2)}(kr)+(b_{lm}+\tfrac12a_{lm})h_l^{(1)}(kr).
\tag{I}
\]

这里全部 l,m 的 incoming 系数 a_lm/2 已固定。它是平面波的精确径向模式表达，不把平面的无穷远角分布假装成光滑 L² incoming 振幅。有限正则 Fourier–Bessel 场的高阶 incoming 系数为零；一次复缩放或添加 outgoing 尾不能使之成为原平面。

同一限制在完整球面 Cauchy 数据上是连续约束。令 prime 对球 Bessel 自变量求导、∂r 对 U 求导，则

\[
R^2\{h_l^{(1)}(kR)\,\partial_r U_{lm}(R)
-k(h_l^{(1)})'(kR)U_{lm}(R)\}=-\frac{i}{k}a_{lm}.
\tag{W}
\]

(W) 直接来自 j_l、y_l 的 Wronskian；纯 outgoing 修正对左端贡献0。写全族 (I)–(W) 只是定位此 Runge 迁移为何不能任意更改 incoming；没有重证 C069/C070 的源支持输运或派发有限角匹配任务。

对任意光滑闭合围源曲面 Σ，也可不借助球坐标，记 Λ_Σ^+ 为真实 outgoing 外 Dirichlet-to-Neumann 图。任何可能的 collar 极限 v 必须满足

\[
\partial_\nu v-\Lambda_\Sigma^+(v|_\Sigma)
=\partial_\nu p-\Lambda_\Sigma^+(p|_\Sigma).
\tag{C}
\]

当 v|_Σ=0 时，其法向迹只能是右端，即该几何原 p 的实际 q_Σ。不能另选方便的本征场 Cauchy 数据。外域实 k Dirichlet 问题的这一步不删除任何内域或壳共振核；由 (C) 得到相容外场后，它是否能无额外奇性延拓至 R³\K，仍是另一个源支持义务。(C) 本身不代付它。

**5. 单壁正面密度工具，以及它的双壁极限。**

Alves–Antunes Theorem 1 的实 k 证明确有本任务需要的 source confinement：取一个小光滑源域 ω，\barω⊂int K⊂D，γ=∂ω；k² 不为 −Δ_ω 的 Dirichlet 本征值。γ 上 outgoing 点源的有限和对 H^{1/2}(∂D) 值迹稠密。若 K 含开球，可选足够小 ω 使这一**人工源域**条件成立；不是给原 D 或真实壳添加无共振假设。K 仅为无内部的曲线/点集时不能自动使用这个版本。

证明中的单层势先在 ω 为零，再在连通 D 内延拓；连续值迹和外 Dirichlet 唯一性使外场也为零，最后由法向跳跃消去 dual density。这个机制确实允许逼近整张 Σ 上的 −p。其陈述是 H^{1/2} 值迹稠密；没有声称一个有限和恰好零，也没有给所有 source coefficients 的统一预算，或任意内侧 collar 的 C¹ 收敛。外域近似极限是实际散射场，不保证同一序列在整个 R³\K 收敛，因此不能仅凭边界密度宣称极限的奇性仍被限制在 K。

对固定严格嵌套 D_1⊂⊂D_2、K⊂⊂D_1，令 P_12 是从 Γ_1 的值迹到 Γ_2 的真实 outgoing 外解迹映射。每个内源场 s 都满足

\[
(s|_{\Gamma_1},s|_{\Gamma_2})=(f,P_{12}f).
\tag{G}
\]

P_12 在相应迹空间有界，间距正时还平滑。因此不能将单壁密度 theorem 对两张壁分别用两次后拼合：同时逼近 (−p|Γ_1,−p|Γ_2) 必须先有

\[
P_{12}(-p|_{\Gamma_1})=-p|_{\Gamma_2}.
\]

这正是 D_1 的实际场在第二壁全零，尚未独立取得。与第3节不同，这里甚至只要求两张整壁的值而非任意 Cauchy 对，限制已经出现。该观察与 C121 既有“先修好 A 后实际场被唯一确定”一致，不能记作历史未有的新消元。非嵌套/相交壁不由 (G) 分类，但也不因此取得任意两壁密度。

**6. 具体架构的迁移判决与后续边界。**

| 架构中的实际箭头 | 已有独立输入 | 本次结论 |
|---|---|---|
| 给定拓扑 → 一个实局部零壁，或若干分离的实零壁 | 第一 Dirichlet 本征函数、Hopf、实标量稳定性 | 这是正面构造工具；不自动成为同源嵌套复零壁。 |
| 令 outgoing s 逼近 v−p | 开通道/补集可达时的对偶 Runge；单壁仅值迹的 MFS 密度 | 完整闭 collar 要求 (R)/(C)，不能自由搬 real germ；两固定嵌套壁的值迹还须 (G)。 |
| 小误差 → 两张精确复零壁 | 所读复稳定性只给横截秩二 links | 余维一两相相容与真实实修补未付；没有可引用的 whole-wall inverse。 |
| 源被两材料包住 → 两个实际原 p 散射体 | 第1节的外问题唯一性消费者 | 一旦几何与全零真的成立，此箭头合法；尚无符合前件的 seed。 |

没有找到一项独立于原未付条件、值得立即转给 worker 的新增存在输入。因此不建议把“证明一个固定 incoming 的闭复壁 Runge 定理”当作已分解的新任务。若将来出现**已满足完整外 Cauchy 图与共同源支持的非平凡两壁 seed**，或独立保证完整实相位行可解的修补机制，才有具体返回理由；本轮来源本身没有提供它们。

**7. 历史信用与本轮实际范围。**

已全文重读 `C_C104_C124_PHYSICAL_INPUT_REUSE.md`；保留其21份指定 RESULT 的准确摘要，以及 C109 packet02、C120-D 的原 P/原审信用。没有再读取或重演这些原证明。C105/C111 的真实辅助零控分支、简单核心根及限定物理残差修正仍已解决于旧范围。C109 是真实复前向逆；C120-D 是指定实际壳的高阶原 p 筛选；二者都不被本卡降级成空白。

R019 的辅助整个入射 nested CB 对和同原 plane、但共同远材料断开的对均保持原范围；本卡没有把后者屏蔽成一个中央源，也没有把前者当固定原 plane。C123 仅排其指定近球 blend；已接受 c9b870abbc056ca4、536348d713ad1b11、c20a00c4648e849b 仅按任务给定的强解析 sphere/prolate/oblate 全 fiber 范围保留，未用来否定任意远几何。

本轮未派 actor、未运行数学计算、未读工人私有记忆、未改主代理治理状态/覆盖账本/GM/truth/Goal/模型/账户/路线、未访问其它项目或 C158，未外发或发布。只下载公共原文并新增本卡、来源笔记和 helper 阅读账本。GM/fact 检索接口本轮各返回一次工具错误，故没有任何“已查完整图”或新增 native 结论；准确旧范围来自任务与已全读恢复卡。原题仍开放，本轮完成的是有原文支持的迁移边界筛查。
