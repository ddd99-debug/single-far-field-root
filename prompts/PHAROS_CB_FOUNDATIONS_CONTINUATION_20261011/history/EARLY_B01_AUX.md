# 早期、B01 与 aux：全仓历史基础核读备忘录

本轮的目的仍是继续研究一般 CB 唯一性。早期和未合并分支含有大量正面基础；近期某一个构造族的二阶不可行、某一桥接阶段没有成熟候选，都不能升级为“停止唯一性研究”。下文把定理、完整候选、条件接口、模型反证与审查状态分别列出。本文本身没有新增 native fact、没有恢复 Goal、没有远端写入。

## 1. 覆盖和证据口径

Root 已盘点 59 个分支 tip、23 个不同 research 根树；本审读者进一步完整取得 MATH001–005、B01、aux、WEB 的指定子树。完整树清单只证明目录覆盖，不证明逐文件通读。

| 范围 | 固定 ref / 树 | 本次数学读取 |
|---|---|---|
| R000 | 35219379611d7b9d278a77239e939e99072511fc | 历史敌意审计与根裁决、72条 ledger；G001–004 修订承重证明与自审 |
| MATH001–004 | main dfe8aca4e31a26fcec01e2a7ee17e499f373e384；各10文件 | 全部承重数学主文、lane、敌意自审；部分 prior-art 文字仅查范围，不冒称全文 |
| MATH005 | 713112cfdd1e10a43d65e220145da3926eee9d27；11文件 | 全部承重证明、修订算子细节、自审与 theorem cards；尚无最新头独立重审 PASS |
| B01 | 7a0e1423a4ee468bb715884724e70793f1a06f0c；592 blobs | 13 primary +12 secondary 的完整数学证明正文和25份实际 verdict；joint v2 完整证明；选定哈希/Lean证据 |
| aux | 93ad228529a89571689aadefdd9a25ebfd21b37d；37 blobs | 全部原件已取；N_circulation、M11、BATCH02 完整数学证明已读；candidate002修复由root核读 |
| WEB | 16b48132594517fd2cd3d4f18fc67760993db118；3279 blobs | 本人仅入口5文件、树与SHA去重；数学 RESULT 正文由root负责 |

精确原文位于 fullhistory_ops_sources001.json 至012.json；每条都有 repository/ref/path/content/git_blob_sha。共250条、248个不同 Git blob；全部以原始UTF8字节（保留CRLF）重算 Git blob SHA 一致。B01已取得的36个冻结输入哈希全部吻合；范围是确实取得的 statement/proof/选定证书，不把未下载的 request/runtime 文件算作已独立比对。J14_v2、J15_v2 的独立 proof.md 与此前全文阅读的 joint RESULT 内嵌证明逐字包含一致。

完整机器记录在 FULLHISTORY_EARLY_AND_BRANCHES_CLAIMS.json，保留每个命题的确切原 statement（有独立 statement 文件时）、假设、数学结论、证明机制、复用接口、未付箭头、审查来源、固定ref/path/Git SHA/SHA256和读级。fullhistory_r000_ledger_records.json 原样保留72条历史裁决，不擅自批量升格。

## 2. 必须纠正的历史状态

R000 当时的 Rellich/UCP 权威证据和不规则域 H01 近似缺口，已被后续 G001、G002–004 修复并经实际固定头审查接受。引用旧 R000 的 BLOCKED 不能把已修复基础重新判成未证。相反，其他 R000 行不能因为邻近链修复就自动整批 promoted：应沿后来实际证明逐项绑定。

MATH001–004 的 PR7/11/14/79 已审查并合并，但接受的是它们各自的 scoped 结果、路线定位或输入修正。MATH005 的 PR82 仍 open/unmerged；旧头因解析链缺口获 CHANGES_REQUESTED，713112... 已把修复全文写出，本轮也完整阅读，但在已取 PR reviews 和 issue84 中没有最终数学重审 PASS。故应保留“完整修订候选，待重审”，不能称验收定理，也不能假称修订仍只有一句口号。

B01 的25份 scoped proof 均有实际 verdict=correct、critical_errors=[]、gaps=[]，根 verification-map 把它们标为 exact-input accepted；这是历史 native scoped 验收，PR92没有可见正式 GitHub 审查且尚未合并。J14_v1 曾实际 wrong：它把有限 gauge 错写成任意连续函数；J14_v2 限定连续实线性泛函后 actual correct。后续引用必须使用 v2，不能抹掉 v1 的修订缘由。

aux 中 N_circulation 和 M11 的旧 proof header 含 AUTHOR/UNVERIFIED，但旁边实际 verification.json 已 correct；应以确切后续 verdict 覆盖过时头注，仍保留其一障碍/必要条件等范围。与之相反，BATCH02 新提交两次均是工具执行错误，0事实接受、0数学拒绝；不能把参考包的 correct 搬给它，也不能把工具错误称成数学驳回。

全库并非“没有 Lean”。B01 有明确 KERNEL_ONLY 指数多项式内核：五个源定理、实际成功 target build、五个 exact type 和公理输出，以及数学与验证完整性两份 satisfactory 审查。它不形式化代数芽、零曲面、散射或一般唯一性；本轮没有重跑 Lean。当前工具可以读到这些归档日志，并不意味着独立看见了当时本地执行。

## 3. 可直接推进一般唯一性的基础

最坚固的起点是 G001–004：相同远场先确定 G_infinity 上的真实场，然后每个非空差异域是全边界点值为零的弱 Dirichlet 特征域，其真实场实虚部独立，故重数至少二。这条链对不规则差异边界仍有效；不应为了方便退回假设每个差异域光滑。

B01进一步给出每个分量的谱与体积成本、有限分量数、可数纤维、固定边界分量数下有限纤维、可见角量化、相切局部重合及嵌套CB严格分离。这些都是实际正面基础。全仓后续 A01 C023 可能已经加强到整个纤维有限，应该用其实际最新证明升级总目录，不能把 B01 的较弱版本误当全库终点。

相位方向也已有真实内容：N_circulation 给出物理有界非零分支必须有非零整数周期、逐个切片的零通量，以及除至多可数活跃切片外的双符号回流。它还给出“若某成员所有有界非零分支周期均零，则它包含全部同数据成员”的极大元准则。尚需把这种最大性或有限组合结构压到唯一成员；有限纤维不自动等于单点，最大元也不自动排除严格较小成员。

M11 已构造真正单位平面波声软场的局部涡线。因此“物理场没有涡”是已被否定的泛化目标。仍可以探索的是第二个同数据CB障碍、全闭零壁、比较域或可见界面施加的额外全局约束；M11没有这些条件。

算子方向已有类型正确的靶标：MATH004 区分 q^+=partial_nu U_(D_+) 与内障碍场在外墙导数，只有前者直接满足 S_Omega q^+=U_(D_-)|Gamma_+。MATH003 给出闭图商空间与反入射 -d 的伴随分离子等价式。下一个正面 producer 可以是实际单平面波附加约束、真实范围分离或依赖整个比较几何的估计；不能把“尚无该 producer”设成禁止探索的入口门。

## 4. 构造旧史对新证明提示词的精确作用

B01 C7–C10 不是“完全没有成功”：它们分别支付了一阶真实全尾解、兼容性横截性、所有阶形式匹配和真实散射误差的全阶平坦化。但这些对象仍有辅助入射，且 formal/flat 都不等于非零参数精确碰撞。它们的价值是阻止新证明用有限jet、全部jet或超代数小残差推出相等。

C12 的实际平移球说明“每个Taylor系数角向entire”并不迫使非零参数物理场在固定中心entire。C13/J14排除的是指定固定解析宽度与连续线性gauge类别中的有界逆；J15允许移动尺度，但又展示任意小的独立解析外图可以使实际纯平面波残差不落在预定传递范围。J15_G3并未处理由实际 real-root 方程选择的外图。因此应保留这些限制为候选审查条件，不把它们扩大成“所有几何适配方法已死”。

有限多极、有限实点源、复距离单源等闭壁 no-go 都是精确限定的 ansatz 排除；它们不覆盖无限模式边界密度。Herglotz球/环面、抽象解析幺正算子、局部点源涡线提供逻辑压力测试，各自缺掉了目标问题的一条物理或几何条件，不能作为CB反例，也不能重开为构造任务。

## 5. 逐项命题目录

下面每项的“审查”是原历史包可见状态；本轮的数学阅读不是一次新 native acceptance。所有精确 source/hash 见同名机器记录。


### G001 — 相同远场只先推出无界共同外域上的场相等

**假设。** k>0 and unit d fixed; p_d=exp(ik d·x) with coefficient exactly one; bounded regular-open obstacles with one-sided smooth embedded boundaries and connected physical exteriors; complete complex far field and outgoing scattered part.

**结论。** Equal far fields imply U_1=U_2 on the unique unbounded component G_infinity of the common exterior. No equality on bounded common-exterior components is asserted.

**证明机制。** Self-contained spherical harmonic/finite-Hankel Rellich proof followed by harmonic-lift analyticity and UCP on connected open sets.

**可复用。** Use as the initial exact-data-to-field bridge in every CB comparison.

**范围与未付部分。** A path or source-free continuation crossing an obstacle wall is not supplied. R000's earlier missing Rellich authority has been repaired and must not be reported as a current gap.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [G001_EXACT_STATEMENT.md](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/G001_EXACT_STATEMENT.md) · [G001_RELLICH_COMPONENT.md](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/G001_RELLICH_COMPONENT.md) · [G001_UCP_COMPONENT.md](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/G001_UCP_COMPONENT.md) · [G001_HOSTILE_SELF_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g001/account_B_candidate/G001_HOSTILE_SELF_AUDIT.md)


### G002 — 不规则差异域的全边界零迹与 H01 特征场

**假设。** k>0 and unit d fixed; p_d=exp(ik d·x) with coefficient exactly one; bounded regular-open obstacles with one-sided smooth embedded boundaries and connected physical exteriors; complete complex far field and outgoing scattered part. Equal far fields. K=R^3\G_infinity; A_i=int(K)\closure(D_i).

**结论。** Every nonempty connected component G of A_i is bounded; U_i is not identically zero in G, is zero at every point of its entire boundary, belongs to H_0^1(G), and satisfies the weak Dirichlet eigenvalue equation at k^2.

**证明机制。** Topological classification of every boundary point, physical continuity, globally Lipschitz zero extension, distance cutoffs with a shrinking boundary layer, then mollification; no regularity of the difference boundary.

**可复用。** A valid weak eigenpocket including touching, singular, and positive-boundary-measure cases.

**范围与未付部分。** Do not assume the difference boundary is Lipschitz, has measure zero, or carries a classical Neumann trace. Do not replace the all-point zero condition by a loose almost-everywhere condition.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [G002_EIGENDOMAIN_CHAIN.md](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/G002_EIGENDOMAIN_CHAIN.md) · [G002_H01_APPROXIMATION_LEMMA.md](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/G002_H01_APPROXIMATION_LEMMA.md) · [HOSTILE_SELF_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/HOSTILE_SELF_AUDIT.md)


### G003 — 真实单平面波场的实虚部独立

**假设。** k>0 and unit d fixed; p_d=exp(ik d·x) with coefficient exactly one; bounded regular-open obstacles with one-sided smooth embedded boundaries and connected physical exteriors; complete complex far field and outgoing scattered part. Restrict U_i to any nonempty open subset of its connected physical exterior.

**结论。** Re U_i and Im U_i are real-linearly independent. In particular this holds on every disagreement component from G002.

**证明机制。** A constant real-linear relation propagates by UCP; far-away sequences with prescribed incident phase and decaying scattered part contradict it.

**可复用。** The physical field contributes two genuinely independent real Dirichlet eigenfunctions.

**范围与未付部分。** This is coefficient-one plane-wave information. It does not make arbitrary complex Helmholtz eigenfields physically realizable.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [G003_G004_MULTIPLICITY_CHAIN.md](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/G003_G004_MULTIPLICITY_CHAIN.md)


### G004 — 碰撞差异域的谱重数至少二

**假设。** G002 and G003 hypotheses.

**结论。** The Dirichlet eigenspace at k^2 on each nonempty disagreement component has real and complex dimension at least two.

**证明机制。** Place the two independent real parts in the real eigenspace, then complexify.

**可复用。** Spectral gap, volume, nodal-domain, finite-fiber and local uniqueness consumers may start here.

**范围与未付部分。** Not exact multiplicity two, not global nesting, and not universal atomic trace separation.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [G003_G004_MULTIPLICITY_CHAIN.md](https://github.com/ddd99-debug/single-far-field-root/blob/35219379611d7b9d278a77239e939e99072511fc/rounds/R000/p0_g002_g004/account_B_candidate/G003_G004_MULTIPLICITY_CHAIN.md)


### M001_D1 — 正则内部零曲面上的法向导数不能局部固定相位

**假设。** k>0 and unit d fixed; p_d=exp(ik d·x) with coefficient exactly one; bounded regular-open obstacles with one-sided smooth embedded boundaries and connected physical exteriors; complete complex far field and outgoing scattered part. A nonempty regular C^2 zero surface patch Sigma lies compactly in the physical exterior.

**结论。** The normal derivative q on Sigma cannot take values in one fixed real complex line on any open patch.

**证明机制。** Rotate q to make one component's Cauchy traces both zero; same-wall UCP and G003 contradict physical incidence.

**可复用。** Use to reject a local constant-phase Neumann ansatz on a genuine physical zero wall.

**范围与未付部分。** Does not impose monotonicity, sign, a global phase lift, or scalar positive coercivity. Classified as a scope extension of the earlier collision-wall result.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_D_ANALYTIC_FREE_BOUNDARY.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/LANE_D_ANALYTIC_FREE_BOUNDARY.md) · [MASTER_DERIVATION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/MASTER_DERIVATION.md) · [HOSTILE_SELF_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/HOSTILE_SELF_AUDIT.md)


### M001_B1 — 零延拓守恒流的超平面零通量与回流

**假设。** A bounded connected Dirichlet Helmholtz pocket G with u in H_0^1(G); for the physical backflow conclusion u is a restriction of the fixed plane-wave sound-soft total field.

**结论。** J=1_G Im(conj(u) grad u) is distributionally divergence-free. Every fixed-direction hyperplane flux is zero for almost every slice; physical incident-direction active slices require both current signs except the explicitly possible zero-slice cases, and pockets lie in a solution-dependent finite slab.

**证明机制。** Weak zero extension and Fourier/coarea conservation, combined with G003 and far-field plane-wave dominance.

**可复用。** Input for exact slice jet inequalities and phase-period investigations; later N_circulation strengthens physical slice quantifiers.

**范围与未付部分。** Zero flux is not a pointwise sign, phase triviality, or a no-pocket proof.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_B_CURRENT_BACKFLOW.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/LANE_B_CURRENT_BACKFLOW.md) · [MASTER_DERIVATION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/MASTER_DERIVATION.md)


### M001_SOURCE — 全复特征二次曲面上的零源变换及离壳信息

**假设。** W is the zero extension of a compactly contained bounded Dirichlet Helmholtz eigenpocket; mu=(Delta+k^2)W as a compactly supported distribution.

**结论。** mu_hat(zeta)=(k^2-zeta·zeta)W_hat(zeta), hence vanishes on the full complex characteristic quadric; the outgoing potential equals -W. A frequency derivative identity detects the interior norm, but it is off-shell information.

**证明机制。** Distributional differentiation, entire Fourier transform and Green representation; exact Bessel eigenpockets show on-shell invisibility is compatible with nonzero mu.

**可复用。** The boundary source must be retained in any Fourier/complex-direction argument.

**范围与未付部分。** One fixed k does not supply the frequency derivative or the full off-shell transform; on-shell vanishing alone does not rule out a pocket.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_A_ATOMICITY.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/LANE_A_ATOMICITY.md) · [MASTER_DERIVATION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/MASTER_DERIVATION.md)


### M001_FILL_IN — 紧嵌零曲面的填充构造接口

**假设。** k>0 and unit d fixed; p_d=exp(ik d·x) with coefficient exactly one; bounded regular-open obstacles with one-sided smooth embedded boundaries and connected physical exteriors; complete complex far field and outgoing scattered part. Connected compact embedded C-infinity zero surface Sigma compactly contained in the physical exterior, with its bounded side.

**结论。** Adding the bounded side of Sigma to the old obstacle gives a distinct admissible obstacle with connected physical exterior and the same exterior field/far field.

**证明机制。** Jordan separation, path detours for exterior connectedness, and exact reuse of the physical zero trace.

**可复用。** Explains why an actual closed physical zero wall can be consumed as a finite-component collision.

**范围与未付部分。** The new obstacle may gain boundary components. This does not automatically preserve CB and does not turn every weak H01 pocket into a smooth admissible fill-in.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_C_EXACT_CONSTRUCTION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/LANE_C_EXACT_CONSTRUCTION.md) · [MASTER_DERIVATION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/MASTER_DERIVATION.md)


### M001_CONCENTRIC — 真实平面波的同心球唯一性

**假设。** Two concentric sound-soft balls, fixed k>0 and the same unit plane wave.

**结论。** Their complete far fields cannot agree unless the radii agree; no second concentric spherical zero wall exists for the true inner-ball field.

**证明机制。** All spherical partial waves and their exact high-order ratios, not a finite-mode computation.

**可复用。** A fully physical benchmark; compare with auxiliary radial/Bessel seeds.

**范围与未付部分。** Not arbitrary star-shaped, deformed, nonconcentric, or general CB obstacles.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_C_EXACT_CONSTRUCTION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-001-UA-GLOBAL/LANE_C_EXACT_CONSTRUCTION.md)


### M002_RADON — 全部法向 Radon 零数据等价于散度零

**假设。** Compactly supported L1 vector field K; all directions e and all offsets in the distributional/Fourier-slice sense.

**结论。** R_e(e·K)=0 for every e iff e·K_hat(sigma e)=0 iff div K=0. For the localized physical current, cutting by 1_G convolves/smears the incident Fourier atom.

**证明机制。** Exact Fourier-slice identity with the correct conjugate reflection for complex real/imaginary parts.

**可复用。** Rules out claiming new singleton information from a mere reformulation of current conservation.

**范围与未付部分。** Richer measurements or an additional physical affine range condition remain possible; this does not refute the entire Radon or uniqueness program.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_B_CROSSWALL_RADON.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/LANE_B_CROSSWALL_RADON.md) · [MASTER_DERIVATION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/MASTER_DERIVATION.md) · [HOSTILE_SELF_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/HOSTILE_SELF_AUDIT.md)


### M002_SLICES — 保留源项的切片与应力恒等式

**假设。** U=1_G u in H1 with bounded Dirichlet pocket G; slice along a fixed direction. Classical boundary traction formulas additionally require the displayed smoothness.

**结论。** For M=integral_slice |U|^2 and Q=integral_slice conj(U) partial_t U, M'=2 Re Q, Q'=E_parallel+E_perp-k^2 M, Im Q=0; M in W2,1 and Q in W1,1. The stress H=E_parallel-E_perp+k^2 M obeys H'=tau_e, with tau_e an actual boundary source.

**证明机制。** Fixed-space weak differentiation, Fubini, coarea and source work pairings.

**可复用。** Any proposed monotonicity must pay the unknown traction and slice geometry terms.

**范围与未付部分。** Source work zero does not mean source zero. M'' need not have one sign. Smooth traction depends on |q|^2 and loses the D1 phase information.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_A_SLICE_EVOLUTION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/LANE_A_SLICE_EVOLUTION.md) · [HOSTILE_SELF_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/HOSTILE_SELF_AUDIT.md)


### M002_C1_C4 — 切片散射强度及解依赖小量唯一性准则

**假设。** A physical disagreement pocket with incident direction d; for the geometric estimates D lies in B_a(c), Q=||q||L1, beta=kQ/(4pi). Frozen spectral volume/width bounds are explicit dependencies.

**结论。** The sharp zero-current slice-jet bound is integral(|s|^2+k^-2|partial_d s|^2)>=slice area. Thus |G|<=E_d(s;G). Writing zeta^2=beta^2+beta sqrt(beta^2+1), every pocket lies in |d·(x-c)|<=a+zeta/k and ka+zeta<=pi/2 excludes it. For three orthonormal directions with e_j·d=1/sqrt3, zeta_3^2=3beta^2+sqrt3 beta sqrt(3beta^2+1); 8(a+zeta_3/k)^3 bounds pocket volume, yielding the stated threshold against 8pi^4/(3k^3).

**证明机制。** Exact Hilbert null-cone distance, full kernel estimates and a.e.-slice to open-interval contradiction; strict volume/width input is historical, not proved in this file.

**可复用。** Quantitative conditional uniqueness can use an independently proved bound on the actual Q or near-field energy.

**范围与未付部分。** No universal Q bound is proved. Sharpness is at the level of B1 jets; the standing-wave attainer is not an outgoing physical field. Corollaries were intentionally not promoted as new global theorems.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_C_QUANTITATIVE_CANCELLATION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/LANE_C_QUANTITATIVE_CANCELLATION.md) · [HOSTILE_SELF_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/HOSTILE_SELF_AUDIT.md)


### M002_C5 — 带角阶权重的远场到近场能量恒等式

**假设。** A full outgoing spherical expansion outside a source-containing ball; an actual pocket lies in a known source-free annulus b<r<R.

**结论。** The annular energy integral(|s|^2+k^-2|grad s|^2)=sum_lm W_l(b,R)|f_lm|^2 with W_l=integral_b^R[k^2r^2(|h_l|^2+|h_l'|^2)+l(l+1)|h_l|^2]dr. The pocket forces this energy above the frozen volume threshold; an exact angular bandlimit yields explicit L2 far-field and forward optical lower bounds.

**证明机制。** Parseval and exact all-mode Hankel radial factors.

**可复用。** Preserve the weights in any observable estimate; an additional physical angular-tail estimate could be a new producer.

**范围与未付部分。** Ordinary far-field L2 norm has no uniform near-field bound for arbitrary outgoing fields; the high-multipole pressure model is not a physical obstacle collision.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_C_QUANTITATIVE_CANCELLATION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/LANE_C_QUANTITATIVE_CANCELLATION.md) · [LANE_D_COUNTERMODELS.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/LANE_D_COUNTERMODELS.md)


### M002_HERGLOTZ — 广义入射反模型精确限定已排除路线

**假设。** Complex spherical-harmonic Herglotz incidence on a ball/annulus at consecutive Bessel zeros, including m nonzero.

**结论。** An exact nonzero Dirichlet eigenfield with azimuthal phase/current and zero outgoing correction satisfies the homogeneous source/kernel/Radon system.

**证明机制。** Full spherical expansion and exact zero radii.

**可复用。** Current conservation plus the homogeneous Fredholm kernel and phase data cannot encode singleton incidence.

**范围与未付部分。** It obeys Vq=0 and has an L2 angular density, not Vq=p_d with delta_d. Therefore it is not a counterexample to the original fixed-plane-wave problem; singleton-aware affine work remains open.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_D_COUNTERMODELS.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/LANE_D_COUNTERMODELS.md) · [HOSTILE_SELF_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-002-RADON-CROSSWALL/HOSTILE_SELF_AUDIT.md)


### M003_TRANSLATION — 消去平面波只重现平移 Ward/辐射 Gramian

**假设。** k>0 and unit d fixed; p_d=exp(ik d·x) with coefficient exactly one; bounded regular-open obstacles with one-sided smooth embedded boundaries and connected physical exteriors; complete complex far field and outgoing scattered part. D_b=b·grad-ik b·d.

**结论。** D_b U is outgoing with far field ik b·(xhat-d)f. Its full-aperture quadratic Gramian is positive for b nonzero and equals the known translation/force identity.

**证明机制。** Exact plane-wave annihilation, far-field derivative, outgoing flux.

**可复用。** A legitimate quadratic identity available as input to a new argument.

**范围与未付部分。** Quadratic positivity does not furnish a linear affine separator or a particular anti-incident far-field sample.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_A_ANNIHILATOR_FARFIELD.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/LANE_A_ANNIHILATOR_FARFIELD.md) · [HOSTILE_SELF_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/HOSTILE_SELF_AUDIT.md)


### M003_WALL — 零曲面上的完整边界 jet 与拓扑正确的通量

**假设。** A regular C2 zero wall with physical U, q=partial_nu U; a closed isolated pocket is compactly contained in the physical exterior, or a strict-nested outer wall encloses the original obstacle.

**结论。** D_b U=(b·nu)q; partial_nu D_b U=b_T·grad_Sigma q-H(b·nu)q-ik(b·d)q. The imaginary flux includes (b·nu)b_T·Im(conj(q)grad q)-k(b·d)(b·nu)|q|^2. An isolated pocket has zero integrated flux; a nested outer wall has the positive original obstacle flux.

**证明机制。** Differentiate U=0 twice, retain phase current, apply Green identity on the correct domain with all boundary components.

**可复用。** A wall identity that may constrain a new physical argument without deleting the phase term.

**范围与未付部分。** Convexity signs a real boundary expression, while the interior Helmholtz energy is indefinite. The nested outer flux cannot be set to zero by forgetting the inner wall.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_B_BOUNDARY_JETS.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/LANE_B_BOUNDARY_JETS.md) · [HOSTILE_SELF_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/HOSTILE_SELF_AUDIT.md)


### M003_DUALITY — 系数一双曲面仿射问题的严格分离子等价式

**假设。** Separated closed regular walls Gamma and Sigma; outgoing single-layer V on Gamma, cross trace T, and N=ker V.

**结论。** T N=0, so the two-wall range is the closed graph of K=Tbar Vbar^-1 on Ran V. For target (f,g), r=g-Kf, squared distance equals <r,(I+KK*)^-1 r>. Target nonmembership is equivalent to an adjoint combined-potential kernel element with nonzero anti-incident sample at -d.

**证明机制。** Quotient Fredholm graph and Hahn-Banach; correct incoming/outgoing adjoint signs and 4pi sampling normalization.

**可复用。** The missing producer is a physically instantiated adjoint separator with nonzero pairing, or an independent coercivity theorem.

**范围与未付部分。** Constructing a separator using the unknown residual is circular. D_b U is not automatically an adjoint-kernel element; correcting its trace cancels the whole outgoing field. The optical theorem controls d rather than -d.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [LANE_C_AFFINE_DUALITY.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/LANE_C_AFFINE_DUALITY.md) · [LANE_D_PRESSURE_MODELS.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/LANE_D_PRESSURE_MODELS.md) · [HOSTILE_SELF_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-003-PLANEWAVE-ANNIHILATOR/HOSTILE_SELF_AUDIT.md)


### M004_TRACE — 外障碍真物理迹与内障碍场在外壁导数必须区分

**假设。** Smooth separated strict-nested D_- inside D_+; E is the shell Dirichlet eigenspace, K=T_+E=ker S_Omega. q^+=partial_nu+ U_(D_+) and q_tilde=partial_nu+ U_(D_-) on Gamma_+; f=U_(D_-)|Gamma_+.

**结论。** S_Omega q^+=f, so true physical q^+ membership is equivalent to collision. q_tilde-q^+=Lambda_ext,+ f, and S_Omega q_tilde=(I+S_Omega Lambda_ext,+)f. Literal q_tilde membership gives only a mixed inner-Dirichlet/outer-Neumann remainder, not f=0.

**证明机制。** Exact trace transfer and an explicit mixed shell mode h(r)=sin(k(r-a))/r with a=(tan xi-xi)/k, b=tan xi/k, 0<xi<pi/2.

**可复用。** All later distance/projector/CO1 claims must use the true outer-obstacle q^+. A physical theorem excluding the particular mixed remainder would be a separate producer.

**范围与未付部分。** The exact mixed model is not PRE-N2 or a physical collision; it refutes a proof shortcut. INPUT_INVALID applied to Issue78's literal datum, not to OPEN-18.2 or general uniqueness.

**审查与读级。** SCOPED_ACCEPTED_HISTORICAL；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [MASTER_DERIVATION.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/MASTER_DERIVATION.md) · [PREN2_MEMBERSHIP_AUDIT.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/PREN2_MEMBERSHIP_AUDIT.md) · [PRIMARY_MECHANISM.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/PRIMARY_MECHANISM.md) · [CONSTRUCTION_OR_COUNTERMODEL.md](https://github.com/ddd99-debug/single-far-field-root/blob/dfe8aca4e31a26fcec01e2a7ee17e499f373e384/research/MATH-004-OPEN18_2-CO1-FIRST-EXIT/CONSTRUCTION_OR_COUNTERMODEL.md)


### M005_LOCAL_NONCOLLISION — 固定双重谱、无共同对称且真物理迹保持正距的解析环面族

**假设。** Any fixed k>0 and unit d. Exact ring-torus seed and sufficiently small nonzero real parameter; inner solid torus fixed, outer real-analytic normal graph.

**结论。** The repaired manuscript constructs a nonconstant local strict-nested CB family with connected exteriors, exact isolated complex shell multiplicity two at k^2, trivial common Euclidean stabilizer for t nonzero, and dist_L2(q^+_(+,d)(t),T_+E_k(Omega_t))>=c>0. Hence this is a family of noncollisions.

**证明机制。** Thin meridian-annulus minmax separates all angular sectors except ±n; scale to k. Exact Hadamard controls 1,cos2n theta,sin2n theta span Sym2 with determinant pi^3 C_+^3/2. Free height (2+sin alpha)cos theta+sin((2n+1)theta) has zero first Feshbach derivative; analytic IFT solves M=k²I. Finite frequencies prove trivial stabilizer. Fixed-domain H2 resolvent and exact sphere-DtN Fredholm/gluing make eigentrace projector and true physical Neumann trace analytic; seed angular orthogonality gives positive distance.

**可复用。** A detailed non-vacuity and local separation template for exact m=2 and symmetry-neutral geometry. Its operator-continuity arguments are useful candidates to reuse after resolving audit status.

**范围与未付部分。** PR82 remains open and unmerged at 713112...; earlier CHANGES_REQUESTED identified five analytic gaps. The full repair is now written and has been read here, but no final nonauthor mathematical PASS was found in the fetched re-audit. This is not accepted as a global CB theorem and not a counterexample.

**审查与读级。** COMPLETE_REPAIRED_CANDIDATE_REAUDIT_PENDING；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [MASTER_DERIVATION.md](https://github.com/ddd99-debug/single-far-field-root/blob/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/MASTER_DERIVATION.md) · [BASE_TOROIDAL_SEED.md](https://github.com/ddd99-debug/single-far-field-root/blob/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/BASE_TOROIDAL_SEED.md) · [HADAMARD_FESHBACH_SURJECTIVITY.md](https://github.com/ddd99-debug/single-far-field-root/blob/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/HADAMARD_FESHBACH_SURJECTIVITY.md) · [ANALYTIC_IFT_AND_SPECTRAL_GAP.md](https://github.com/ddd99-debug/single-far-field-root/blob/713112cfdd1e10a43d65e220145da3926eee9d27/research/MATH-005-FESHBACH-PREN2-MARGIN/ANALYTIC_IFT_AND_SPECTRAL_GAP.md)


### B01_C1 — 弱差异域谱界、体积下界与薄夹层唯一性

**假设。** Fixed physical equal-data pair; each nonempty bounded disagreement component V, with no boundary regularity assumption.

**结论。** lambda_1(V)<k², lambda_3(V)<=k², |V|>=8pi^4/(3k³), and only finitely many disagreement components. If both obstacles lie in a common strict compact geometric bracket whose shell volume is below this threshold, they coincide.

**证明机制。** G001–004 rebuilt with the arbitrary-open variational spectrum and Brasco–Pratelli Hong–Krahn–Szego inequality; regular openness supplies a component if obstacles differ.

**可复用。** A universal positive volume cost per difference pocket and an exact local geometric uniqueness interface.

**范围与未付部分。** Not global uniqueness; this record states >=, while some earlier frozen corollaries use a separately justified strict bound.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C1_spectral_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C1_spectral_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C1_spectral_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C1_spectral_v1/post_verification_hashes.json)


### B01_C2 — 单中心有限多极物理零壁不可能

**假设。** p_d plus an outgoing algebraic-amplitude finite multipole expression at one real source center, decaying at infinity.

**结论。** No compact C1 embedded boundaryless zero surface away from the center exists; in particular no such field is a sound-soft physical obstacle total field.

**证明机制。** Modulus polynomial places a regular patch on a real algebraic surface; nonconstant algebraic phase would make an exponential polynomial identically zero; constant d·x-r phase confines the wall to a noncompact paraboloid/ray.

**可复用。** Exact exclusion of all finite single-center outgoing multipole ansatzes.

**范围与未付部分。** No conclusion for infinite multipoles or general obstacle fields. The Lean component covers only the exponential-polynomial kernel.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C2_multipoles_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C2_multipoles_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C2_multipoles_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C2_multipoles_v1/post_verification_hashes.json)


### B01_C3 — 同远场纤维可数

**假设。** All admissible smooth fixed-plane-wave obstacles producing the same complete far field.

**结论。** The fiber is at most countable.

**证明机制。** Countable rational-cube compact brackets with connected outer complement and shell volume below C1; a least-index bracket identifies at most one obstacle.

**可复用。** An early global discreteness/cardinality foundation.

**范围与未付部分。** Not finiteness or uniqueness. Compare later A01 C023, which the other reviewer is auditing for a stronger whole-fiber conclusion.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C3_countable_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C3_countable_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C3_countable_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C3_countable_v1/post_verification_hashes.json)


### B01_C4 — 可见相交角量化与统一有限消失阶

**假设。** A fixed smooth obstacle D and an equal-data obstacle; transverse visible boundary intersections.

**结论。** A finite uniform boundary vanishing-order bound M_D exists. Every visible transverse angle is a rational multiple of pi with denominator at most the applicable order bound, and is constant on a connected transverse curve.

**证明机制。** Boundary flattening and odd reflection of the four-dimensional harmonic lift give Lipschitz elliptic SUCP; leading harmonic polynomial and two-reflection rotation quantize the angle.

**可复用。** Local geometry of visible collision interfaces has a finite angular alphabet.

**范围与未付部分。** No claim about arbitrary hidden intersections or a uniform M independent of D.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C4_angles_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C4_angles_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C4_angles_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C4_angles_v1/post_verification_hashes.json)


### B01_C5 — 精确球壳种子上的实形状算子指数负三

**假设。** The explicit k=1 degree-0/3 resonant annulus with a=-pi+sqrt(pi²+P), b=a+2pi, P=(-15+sqrt(160pi²-375))/4, rho=a/b; exact auxiliary U0=f0+i f3 P3.

**结论。** The shell has precisely degree0 and3 resonances, total real dimension8. The weighted real shape operator is Fredholm of index -3; one constant compatibility condition is automatic for finite entire forcing, leaving at least two genuine compatibility conditions.

**证明机制。** All-mode Sturm/phase exclusion, exponentially weighted band-6 operator and dominant shift3 factorization.

**可复用。** Exact finite-codimension linear interface for the historical auxiliary construction.

**范围与未付部分。** The seed incidence is auxiliary, not p_d; index alone neither supplies compatibility nor a nonlinear physical solution.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C5_range_index_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C5_range_index_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C5_range_index_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C5_range_index_v1/post_verification_hashes.json)


### B01_C6 — 原未调相种子的纯平面波一阶方向失败

**假设。** The fixed unphased C5 seed and forcing p_d-q0; smooth real two-wall shape velocities and outgoing response, including nonaxisymmetric candidates.

**结论。** The first linear boundary equations have no solution.

**证明机制。** Rotation averaging reduces the full problem; a finite exact Gram separation with certified tail bounds excludes the infinite-mode forcing, not only a truncation.

**可复用。** A precisely scoped failed seed-direction combination.

**范围与未付部分。** C7 changes amplitude and phase and repairs the first-order direction, so this must not be generalized to all seeds or to universal CB uniqueness.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C6_plane_range_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C6_plane_range_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C6_plane_range_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C6_plane_range_v1/post_verification_hashes.json)


### B01_C7 — 振幅与相位调节修复真实全模式一阶匹配

**假设。** The C5 degree0/3 auxiliary seed family with amplitude v and unit phase gamma.

**结论。** There is v_star in (5.8658,5.8660) and unit gamma for which the actual first-order forcing p_d-gamma q_(0,v_star) has real-analytic two-wall velocities and an outgoing all-mode solution.

**证明机制。** A 62-by-62 finite Schur determinant sign crossing plus certified N=60 infinite-tail inverse (<0.01), shape injectivity and exact full-tail bounds.

**可复用。** A real accepted first-order solvability producer for C8–C10; not an empty formal index statement.

**范围与未付部分。** Does not give nonzero-parameter exact walls, remove auxiliary incidence, or prove endpoint continuation. Certificate artifacts were read but not reexecuted in this synthesis.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C7_seed_repair_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C7_seed_repair_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C7_seed_repair_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C7_seed_repair_v1/post_verification_hashes.json)


### B01_C8 — 全模式兼容性根的简单性与横截性

**假设。** The exact infinite compatibility matrix and the amplitude/phase family on the certified C7 interval.

**结论。** The compatibility determinant has a unique simple root v_star, rank one there; the amplitude-phase Jacobian is invertible, giving an exact codimension-two compatibility chart.

**证明机制。** Differentiate the infinite Schur complement with certified finite derivative >3e10 and total derivative error <1e7, retaining high-mode tails.

**可复用。** Pays the two missing linear cokernel coordinates for formal jets.

**范围与未付部分。** Not a uniform inverse on a nonlinear analytic scale or global branch continuation.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C8_transversality_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C8_transversality_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C8_transversality_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C8_transversality_v1/post_verification_hashes.json)


### B01_C9 — 带原物理响应的任意阶形式匹配

**假设。** Fixed repaired auxiliary seed and phase/parameter normalization; mixed incidence (1-t)e^{i theta}q_(0,v)+t p_d.

**结论。** All orders of the two real boundary graphs and the actual outgoing response can be solved formally; coefficients are entire in angular variables and each finite-order truncation is a genuine admissible finite-order object.

**证明机制。** Exact flux identity removes one automatic condition; C7 index/injectivity and C8 amplitude-phase controls make the reduced linear system bijective at each order.

**可复用。** A complete formal producer, with a clean ledger of what convergence must additionally prove.

**范围与未付部分。** Formal power series need not converge; at nonzero t the incident field still includes the auxiliary component.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C9_formal_jets_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C9_formal_jets_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C9_formal_jets_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C9_formal_jets_v1/post_verification_hashes.json)


### B01_C10 — 所有阶平坦的真实散射误差仍不等于精确碰撞

**假设。** The C9 formal data; sufficiently small real t, same mixed incidence.

**结论。** A smooth parameter family of actual admissible obstacles and actual outgoing physical responses has complete far-field difference O(t^N) for every N. The raw two-wall residual is likewise flat in every finite C^m norm.

**证明机制。** Cutoff Borel realization in the entire-angular Frechet space, followed by actual exterior Dirichlet correction with a uniform exact transparent boundary inverse.

**可复用。** Provides an exact stress test of any claim that all jets or superalgebraic smallness forces equality.

**范围与未付部分。** No equality at nonzero t and no pure incident endpoint. An explicit divergent formal composition model in the proof shows why the missing convergence arrow cannot be assumed.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C10_flat_family_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C10_flat_family_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C10_flat_family_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C10_flat_family_v1/post_verification_hashes.json)


### B01_C11 — 兼容一阶形状速度必有巨大双符号振幅

**假设。** Any compatible first derivative in the certified amplitude interval and unit phase, including nonaxisymmetric solutions; arbitrary k restored by scaling.

**结论。** The inner displacement has normalized L2 norm >5e13/k, |mean|<2e6/k, max>5e11/k and min<-5e11/k.

**证明机制。** Exact banded rows40/41, a certified finite singular value bound and full-mode projection/rotation control.

**可复用。** A quantitative conditioning warning about this fixed first derivative.

**范围与未付部分。** A large derivative alone does not bound how far any nonlinear branch can exist and is not a proof of global infeasibility.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C11_shape_size_v2/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C11_shape_size_v2/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C11_shape_size_v2/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C11_shape_size_v2/post_verification_hashes.json)


### B01_C12 — 全角 entire 类非物理必要；二阶相位几何精确恒等式

**假设。** First, actual translated sound-soft ball fields; second, a zero wall with nonvanishing complex polynomial normal trace g and real displacement h.

**结论。** A translated physical sphere yields an analytic parameter family whose every Taylor coefficient is angular-entire, while each nonzero translated field is not entire about the old center. C_g h=Im(T(gh)/g) is order zero on Sobolev/analytic scales by finite-band commutators. A corrected real second displacement absorbs the order-one amplitude term, leaving the exact order-zero phase source.

**证明机制。** An outgoing singularity cannot be removed by hypothetical entire continuation; exact DtN commutator plus full second shape derivative.

**可复用。** Work in geometry-adapted finite-width spaces; retain the physical phase derivative and amplitude correction.

**范围与未付部分。** The entire-space obstruction is not a physical nonexistence theorem. A second-order coordinate identity is not yet an all-order nonlinear tame inverse.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C12_phase_geometry_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C12_phase_geometry_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C12_phase_geometry_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C12_phase_geometry_v1/post_verification_hashes.json)


### B01_C13 — 真实根相位图与固定宽度逆的限定障碍

**假设。** Near the actual auxiliary field with a simple real zero root; for material identities, an actual smooth family of exact zero walls with nonvanishing g; for the inverse no-go, fixed analytic widths with gain below log(b/a) and finitely many continuous linear gauges.

**结论。** Real roots eliminate the real boundary equation and an exact Green relation removes one compatibility coordinate. Material phase/weighted-normal formulas retain the full current term. The fixed-width phase derivative is compact and has singular sequences, so no bounded left inverse or differentiable inverse exists in those norms.

**证明机制。** Holomorphic root IFT without angular loss; exact variation of g, Jacobian and weighted velocity; high-mode exponential transfer.

**可复用。** Exact phase equations and a clear need for moving or geometry-adapted scales.

**范围与未付部分。** Threshold-width and geometry-adapted methods remain open; gauge restrictions are linear. No pure physical starting solution or global CB no-go is established.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C13_phase_chart_obstruction_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C13_phase_chart_obstruction_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C13_phase_chart_obstruction_v1/verification.json) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/primary/C13_phase_chart_obstruction_v1/post_verification_hashes.json)


### B01_ANGULAR — 解析互易幺正算子仍可在分布入射上有核

**假设。** Abstract spherical scattering-operator models with superdecaying polynomial spectral basis; fixed ±p.

**结论。** Positive compact analytic T is injective on L2 but ker in distributions equals span(delta_p,delta_-p). Distinct reciprocal unitary S1=e^{iT}, S2=e^{2iT} share that distributional collision kernel.

**证明机制。** Basis polynomials vanish at ±p; superdecay yields analytic kernels while the distributional annihilator is explicit.

**可复用。** L2 injectivity/analyticity/reciprocity/unitarity do not by themselves control delta_d.

**范围与未付部分。** These operators are not shown to arise from Euclidean obstacles.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_angular_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_angular_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_angular_v1/verification.json)


### B01_COMPLEX_SOURCE — 复距离源模型的零壁排除及共同外域边界压力测试

**假设。** A unit plane wave plus one aligned complex-distance source with R²=r²-a²-2iaz on the indicated branches.

**结论。** No compact C1 nodal wall exists. An explicit pair of branch-cut enclosures gives equal outgoing far fields in the unbounded common exterior but unequal fields on a bounded common-exterior component.

**证明机制。** Exact phase/modulus Jacobian contradiction; explicit analytic branches and enclosures.

**可复用。** Shows precisely why G001 only identifies G_infinity before a boundary argument.

**范围与未付部分。** The enclosures fail the sound-soft zero boundary condition; not an obstacle collision.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_complex_source_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_complex_source_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_complex_source_v1/verification.json)


### B01_CONTACT — 可见相切刚性及嵌套 CB 墙的严格分离

**假设。** Equal-data smooth obstacles; visible boundary contact as specified in the proof, with the finite vanishing-order bound.

**结论。** Visible tangency forces local same-side coincidence, and a shared component propagates globally. Visible intersections consist of finitely many shared components and closed transverse curves. Distinct nested CB obstacles have disjoint compact boundaries and therefore positive separation.

**证明机制。** Leading harmonic polynomial cannot have the repeated tangential factor forced by a genuine noncoincident tangency; angle quantization controls remaining intersections.

**可复用。** A bridge from nested CB geometry to legitimate separated-wall operator methods.

**范围与未付部分。** Not every pair is globally nested; hidden interfaces are not automatically covered.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_contact_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_contact_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_contact_v1/verification.json)


### B01_CYLINDER — 平直圆柱环面模型的全子午模式一阶解

**假设。** The flat product metric dr²+r²dtheta²+R²dphi² and longitudinal sectors0,m,2m with their effective wavenumbers.

**结论。** The exact transfer difference A=T_(2m)-conj(T_0) has no zero Fourier multiplier and |A_l|>=c(a/b)^|l|/(1+|l|); it solves the actual full-meridian first variation with real shape velocities and outgoing response.

**证明机制。** Wronskian positivity below annular ground state, simple zero-mode crossing and all-mode Bessel tail bounds.

**可复用。** A resolved linear model showing that finite-mode intuition can sometimes be replaced by an exact all-mode argument.

**范围与未付部分。** The metric is not Euclidean torus scattering and the nonlinear problem is not solved.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_cylindrical_linear_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_cylindrical_linear_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_cylindrical_linear_v1/verification.json)


### B01_FINITE_FIBER — 固定边界分量数下的纤维有限性

**假设。** Fixed physical far field; restrict admissible obstacles to at most m boundary components.

**结论。** The restricted equal-data fiber is finite. All its obstacles lie in one ball; inclusion chains have a spectral-count length bound; the family of supersets of a fixed member is finite.

**证明机制。** Far-field domination gives a common outer ball; eigenfunctions on disjoint increments bound chains. Re U0 has finitely many nodal chambers inside a suitable sphere. A difference set is encoded by chamber subsets; induction over shared boundary components gives bounded-m finiteness.

**可复用。** A positive finite combinatorial structure for uniqueness research.

**范围与未付部分。** Do not stop at countability. Also do not market this as the strongest repository theorem: later A01 C023 may remove the boundary-count restriction.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_fiber_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_fiber_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_fiber_v1/verification.json)


### B01_FINITE_SOURCES — 有限实点源的任意有限阶多极都不能形成物理闭零壁

**假设。** Fixed plane wave plus arbitrary finite Cartesian outgoing multipoles at finitely many real centers.

**结论。** No compact smooth embedded zero surface away from the centers exists.

**证明机制。** Complex analytic continuation to a multiquadratic distance cover, Ax-type exponential transcendence and a regular analytic containment theorem; a collinear rank-two exception is handled by rotational reduction.

**可复用。** Excludes the complete finite real point-source ansatz, not merely monopoles or one center.

**范围与未付部分。** No conclusion for complex centers, infinite sources, or genuine continuous boundary densities beyond the separate scoped results; cited Ax/analytic-containment hypotheses are part of the proof.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_sources_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_sources_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_finite_sources_v1/verification.json)


### B01_MULTICENTER — 有限实中心单极源闭零壁排除

**假设。** A plane wave plus finitely many outgoing monopoles at real centers.

**结论。** No compact smooth embedded boundaryless zero surface exists away from the centers.

**证明机制。** The distance cover and two Laurent relations from the field and its real conjugate force algebraicity; exponential-algebraic rigidity then forces a noncompact constant-phase locus.

**可复用。** An intermediate exact finite-source no-go, extended by B01_FINITE_SOURCES.

**范围与未付部分。** Not a universal scattering uniqueness result.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multicenter_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multicenter_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multicenter_v1/verification.json)


### B01_MULTIPOLE_SECONDARY — 单中心多极排除的独立支线版本

**假设。** The exact one-center finite-multipole class stated in this secondary manuscript.

**结论。** No compact C1 nodal wall can be realized by p_d plus that finite outgoing multipole sum.

**证明机制。** Algebraic phase and exponential-polynomial contradiction, retaining the all-direction plane wave.

**可复用。** A second mathematical proof packet for the same finite-ansatz obstruction as C2.

**范围与未付部分。** Scope is finite, one-center; no all-obstacle extension.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multipole_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multipole_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_multipole_v1/verification.json)


### B01_PHASE — 有界全零壁分支上的实相位提升强迫恒相位

**假设。** A bounded component of a Helmholtz field with whole-boundary zero values and the finite-energy/regularity assumptions explicitly used; a continuous real phase lift on its nonzero component.

**结论。** The phase lift must be constant. Hence physical bounded nonzero components have a nonzero integral period and cannot be simply connected; a simply connected pocket must contain zeros if it carries a physical nonconstant-phase field.

**证明机制。** Bounded arctan phase test with amplitude/distance cutoffs, retaining the full zero boundary requirement.

**可复用。** A topological necessary condition for a physical comparison pocket.

**范围与未付部分。** Simple connectedness of the original pocket does not imply simple connectedness after deleting the field zero set; no general physical no-vortex theorem follows.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_phase_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_phase_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_phase_v1/verification.json)


### B01_SHELL — 近 pi 与 2pi 球壳的精确条件唯一性

**假设。** Obstacles trapped in the epsilon=0.01 radius bands around pi/k and2pi/k; the exact stated mixed incidence q_t=(1-t)j0+t p_d with t>0.

**结论。** The two far fields cannot coincide; an exact annular second-eigenvalue lower bound is larger than k².

**证明机制。** Full annular radial/angular spectral comparison versus the two independent real physical/mixed fields.

**可复用。** A nearby-geometry separation theorem with an explicit spectral margin.

**范围与未付部分。** At t=0 the auxiliary radial seed behaves differently. This does not solve arbitrary large or distant geometry.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_shell_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_shell_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_shell_v1/verification.json)


### B01_TOROIDAL_AUDIT — 环面二阶范围与真实远程反馈的精确剩余项

**假设。** The historical toroidal/cylindrical bridge and its second-order zero longitudinal sector.

**结论。** The mean compatibility of the actual second-order forcing is automatic by flux, not an obstruction. A generic entire mean-zero forcing can fail to be in the distributional range because of factorial smoothing. For the actual Euclidean torus, diametric Green feedback has leading order -(m²/sqrt(pi))(kR)^(-3/2) exp(i(2kR-3pi/4)), larger than the naive local R^-2 term.

**证明机制。** Exact flux projection, high-mode Bessel multipliers, and stationary-phase evaluation of the actual distant geometric contribution.

**可复用。** Any torus limit must retain full nonlocal response and check actual forcing membership.

**范围与未付部分。** Generic forcing nonmembership is not proved for the actual forcing; the leading feedback is not the entire transfer and cancellations are not ruled out.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_bridge_audit_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_bridge_audit_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_bridge_audit_v1/verification.json)


### B01_TOROIDAL_SEED — 广义入射下的真实解析双环面零壁

**假设。** A smooth analytic Herglotz density, winding m nonzero, and sufficiently large major radius R.

**结论。** An exact Helmholtz Herglotz field has nested analytic solid-torus zero walls, nonzero normal derivative, a zero-free annular region and phase winding m; the annular ground eigenvalue is below k².

**证明机制。** The exact Bessel integral converges in C1 meridian coordinates to J0 of the local radial distance; simple consecutive zeros persist as analytic curves.

**可复用。** A genuine Euclidean geometry/eigenfield seed and pressure model for phase arguments.

**范围与未付部分。** The incidence is a Herglotz superposition, not the prescribed single plane wave.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_seed_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_seed_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/proofs/secondary/candidate_toroidal_seed_v1/verification.json)


### B01_J14 — 实际径向移动下固定宽度收益不相容

**假设。** The actual outgoing radial perturbation gives real roots A_delta=a+delta, B_delta=b+delta; eta_delta=log(B_delta/A_delta). Finite gauges are continuous real-linear functionals.

**结论。** Exact transfer is an analytic-width isomorphism with gain eta_delta. A smaller fixed gain gives a compact phase map and no bounded left inverse; a larger gain gives unboundedness. No single fixed gain works on a two-sided delta-neighborhood. The fixed corrector defect grows without bound for delta>0 and tends to1 in high modes for delta<0.

**证明机制。** Exact Hankel multiplier ratios and a high-frequency block after finitely many linear constraints; eta_delta is strictly decreasing.

**可复用。** A precise motivation for a moving scale rather than a fixed analytic norm.

**范围与未付部分。** v1 was actually wrong because it allowed arbitrary continuous nonlinear gauges; v2 narrows to real-linear gauges and is correct. Real roots here need not be simultaneous complex zero walls and incidence remains auxiliary.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J14_moving_width_v2/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J14_moving_width_v2/proof.md) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J14_moving_width_v2/post_verification_hashes.json) · [verification-map.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/evidence/verification-map.json)


### B01_J15 — 移动尺度、真实碰撞残差及纯入射边界

**假设。** The exact joint v2 statements, including auxiliary moving radial seeds, true inner-obstacle physical residuals and separate explicitly constructed analytic geometries.

**结论。** Moving target spaces can normalize the transfer into a bounded analytic isomorphism. The pure physical collision residual is R(D_-,Gamma_+)=U_(D_-),p|Gamma_+, with derivative -P(g_-h_-)+g_+h_+. A spherical Cauchy functional measures regular incoming coefficients: a fixed auxiliary seed with absent degree1 cannot approach pure unit incidence in full Cauchy norm closer than an explicit positive gap; a shrinking seam must pay a norm blowup.

**证明机制。** Exact multiplier normalization, shape differentiation of the actual physical field, Hankel-Wronskian extraction and orthogonality of the missing incoming mode.

**可复用。** Defines the actual pure physical target and a bounded local producer chain without pretending the auxiliary seed already reaches it.

**范围与未付部分。** Moving-space transfer inversion is not inversion of the coupled nonlinear real-wall problem. The incoming gap is tied to the fixed auxiliary collar, not every possible uniqueness proof.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v2/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v2/proof.md) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v2/post_verification_hashes.json) · [verification-map.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/evidence/verification-map.json)


### B01_J15_G3 — 任意小解析外图可使真实残差不落在移动传递范围

**假设。** An actual pure inner-ball field; choose sigma>0, sigma<beta<sigma+log(b/a), z0=cosh beta, H(mu)=1/(z0-mu), and small positive epsilon with outer graph r=b+epsilon H(mu).

**结论。** These are genuine nearby nested admissible analytic geometries, but the actual residual R_epsilon is not P_epsilon(H^s_sigma), and both R_epsilon and R_epsilon-R_0 are outside H^t_(sigma+log(b/a)) for every t. At the concentric base and purely radial motions the forcing does belong to all finite-width transfer ranges.

**证明机制。** Hypothetical preimages allow holomorphic continuation along mu toward z0, sending r to infinity; a unit incident wave cannot equal outgoing O(1/r) fields. Two subsequences show a nonremovable singularity. Full angular series estimates use the strict beta margin.

**可复用。** The simultaneous source/domain geometry must be paid in any moving-range theorem.

**范围与未付部分。** This concerns independently selected rational outer graphs, not outer graphs selected by the actual real-root equation. It does not prohibit a geometry-adapted physical uniqueness proof or all analytic shapes.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v2/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v2/proof.md) · [post_verification_hashes.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/candidates/J15_integrated_v2/post_verification_hashes.json) · [verification-map.json](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/joint_epoch_001/evidence/verification-map.json)


### B01_LEAN_KERNEL — 五个指数多项式定理的有限 Lean 内核

**假设。** k is any nonzero real number, m any natural number, p_j complex polynomials for j=0..m with p_m nonzero, and U a nonempty complex open set.

**结论。** The exponential polynomial sum_j p_j(z) exp(ikjz) cannot vanish throughout U. Four helper declarations prove polynomial exponential decay, polynomial ray nondecay, global contradiction and analytic continuation.

**证明机制。** The full Lean source uses the ray (i k)^-1=-i/k, positive exponential domination and Mathlib analytic uniqueness. Archived target build and exact five type/axiom outputs succeed; all transitive axiom lists are propext, Classical.choice, Quot.sound.

**可复用。** A genuinely formalized load-bearing analytic kernel for C2, already with mathematical and verification-integrity review.

**范围与未付部分。** KERNEL_ONLY. Local algebraic inversion, algebraic-extension transitivity, nodal surface geometry and physical scattering remain informal. This synthesis did not rerun Lean. The archived LSP lane failed; the successful native target build used pinned dependency caches. Review role configuration is visible, but separate provider-internal model routing is not.

**审查与读级。** KERNEL_ONLY_FORMALIZED_WITH_ARCHIVED_REVIEWS；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [RHKernel.lean](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/lean/RHKernel.lean) · [KernelAxioms.lean](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/lean/KernelAxioms.lean) · [final-target-build.log](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/evidence/final-target-build.log) · [final-types-axioms.log](https://github.com/ddd99-debug/single-far-field-root/blob/7a0e1423a4ee468bb715884724e70793f1a06f0c/research/SPRINT-10D-20260905/B01/formalization/evidence/final-types-axioms.log)


### AUX_N_CIRCULATION — 物理有界非零分支的周期、逐平面通量及极大元准则

**假设。** k>0 and unit d fixed; p_d=exp(ik d·x) with coefficient exactly one; bounded regular-open obstacles with one-sided smooth embedded boundaries and connected physical exteriors; complete complex far field and outgoing scattered part. A bounded connected component Omega of {U_D!=0}, with whole-boundary zero and finite energy supplied by the actual physical field.

**结论。** No real phase lift exists: some closed loop has period 2pi n with n nonzero. The zero-extended current is continuous, compactly supported and divergence-free, all incident-direction plane fluxes vanish for every real offset, and all but countably many active offsets have both current signs. Any equal-data obstacle that excludes any part of the old physical exterior traps an entire bounded nonzero component. If every bounded component of U_D has zero periods, then every same-data obstacle is contained in D; two members with this property coincide.

**证明机制。** Amplitude cutoff times arctan phase, dominated energy exhaustion; analytic one-dimensional slices give the countable exceptional set; comparison topology transports entire nonzero components.

**可复用。** A strong physical topological and current foundation, and a maximality/conditional uniqueness interface.

**范围与未付部分。** A maximum member alone does not imply the entire fiber is a singleton. CB topology has not been shown to force trivial periods; chamber simple connectedness before deleting zeros is insufficient.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/N_circulation_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/N_circulation_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/N_circulation_v1/verification.json)


### AUX_M11_PHYSICAL_VORTEX — 真实声软单障碍的局部涡线存在

**假设。** Any fixed k>0 and unit d; one smooth admissible obstacle with connected physical exterior and the true coefficient-one plane wave.

**结论。** There exists such an obstacle whose total field has a regular complex zero curve with rank2 real differential and a nearby loop with phase circulation +2pi.

**证明机制。** A sphere with two small windows: exact interface B_k=Lambda_int-Lambda_ext and a fractional-energy epsilon^3 transmission limit; near an isolated l=1 interior pole two independent physical phases generate a transverse zero. Explicit smooth thickening has connected exterior, Mosco convergence and uniformly bounded exact transparent scattering inverse; the vortex survives sequentially chosen radius, window and thickness limits.

**可复用。** Decisively rejects a blanket theorem that physical sound-soft single-plane-wave fields cannot have vortices.

**范围与未付部分。** Only one obstacle and a local vortex. It neither constructs a closed second zero wall, nor equal data for two CB obstacles, nor a bounded nonzero component. It leaves pair-specific global phase/geometry arguments available.

**审查与读级。** SCOPED_NATIVE_CORRECT_ARCHIVED；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [statement.md](https://github.com/ddd99-debug/single-far-field-root/blob/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/M11_physical_sound_soft_vortex_v1/statement.md) · [proof.md](https://github.com/ddd99-debug/single-far-field-root/blob/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/M11_physical_sound_soft_vortex_v1/proof.md) · [verification.json](https://github.com/ddd99-debug/single-far-field-root/blob/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/references/M11_physical_sound_soft_vortex_v1/verification.json)


### AUX_BATCH02_DRAFT — 相位截止与幅度阈值的未验收草稿

**假设。** The draft explicitly assumes classical whole-boundary physical continuity, finite H1 truncations, the uniform outgoing far-field expansion, and equality on G_infinity where used; its abstract cutoff lemma assumes bounded Omega, u in C2(Omega)∩C(closure Omega)∩H1, and u=0 at every boundary point.

**结论。** The full draft proves a real phase lift on any nonzero component is constant. Under its explicit scattering hypotheses, each genuine comparison component has a nonzero-period loop and every such loop meets |u^s|>1. If |u_1^s|<=1 throughout G_1 then D_2⊂D_1; imposing the bound in both directions gives equality. It also gives exact auxiliary ball-vortex and unit-plane-wave-plus-monopole zero-flux vortex stress tests.

**证明机制。** Self-contained harmonic-lift analyticity and a moment-energy zero-far-field lemma, followed by amplitude cutoff. The amplitude consequence uses that the nonzero disk |z-1|<=1 is in Re z>0 and thus has a principal argument.

**可复用。** A proof draft and precise conditional amplitude criterion; later work may import already accepted N_circulation instead of re-proving it.

**范围与未付部分。** Both fact_submit calls returned tool errors, so this batch created 0 accepted facts and 0 mathematical rejection verdicts. Forward existence/regularity and Sommerfeld-to-uniform-expansion are explicit unproved setup in this package. No universal amplitude bound or pair-specific period exclusion is proved. Do not call it failed mathematics.

**审查与读级。** AUTHOR_DRAFT_TECHNICAL_SUBMISSION_ERRORS；完整承重数学正文已读；未重跑计算或 native verifier。

**固定来源。** [COMPLETE_PROOFS.md](https://github.com/ddd99-debug/single-far-field-root/blob/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/COMPLETE_PROOFS.md) · [PHASE_VERDICT_V1.json](https://github.com/ddd99-debug/single-far-field-root/blob/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/PHASE_VERDICT_V1.json) · [PHASE_VERDICT_RETRY.json](https://github.com/ddd99-debug/single-far-field-root/blob/93ad228529a89571689aadefdd9a25ebfd21b37d/research/sff_aux_20260918/BATCH-02_20260920_checkpoint/batch02-originals/PHASE_VERDICT_RETRY.json)


## 6. 后续提示词需要保留的最少工作约定

继续一般唯一性研究，先消化总历史claims目录再选一至两个具体的新推理出口。入口允许探索尚无成熟桥、尚无逆估计、尚无近根的路线；要求写明当前能证明什么及下一条待证箭头即可。只有完整候选稿成熟时才启动两份非作者独立重建；未完成的阶段诚实归档为CHECKPOINT，不因此撤销一般唯一性目标。

任何后续消费都保留 exact physical field、完整出射响应、实际几何类别、参数和源项。对旧事实默认复用已接受版本，只有新的消费者真正需要加强某条假设、或发现具体冲突时才重审相应依赖锥；不要为了形式完整重跑所有旧历史。预算截止是停止当轮运行和保全可续研究状态的动作，不能让FINAL_READY或专家终审成为停机前提。

本次只是编写、核读及上传文档的准备；未启动Pharos、未恢复任何Goal、未更改main/PR91/canonical/control。Pharos实际合同由root后续TASK结合本地能力回读填写，不能把历史RH字段机械映射成不存在的Goal或agent API。
