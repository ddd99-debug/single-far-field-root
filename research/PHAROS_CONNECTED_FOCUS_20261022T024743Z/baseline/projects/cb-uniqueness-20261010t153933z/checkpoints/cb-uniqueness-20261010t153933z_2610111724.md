# Stage04 opening macro audit and checkpoint
Timestamp: 2026-10-11 17:24 UTC
Trigger: whole interior theorem accepted with independent main binding; first original-pair source-sign screen and complete joint-map first reduced row; substantive1720 control beat.

## 1. Fixed goal, quoted verbatim

# PHAROS_CB_UNIQUENESS_01 固定目标


固定任意给定的 $k>0$ 和 $d\in\mathbb S^2$，二者在选取两障碍之前确定。唯一入射为
$$
p(x)=e^{ikd\cdot x},
$$
系数严格为 $1$。

每个障碍 $D\subset\mathbb R^3$ 是非空有界开集，具有光滑一侧嵌入的完整 $C^\infty$ 边界 $\Gamma_D$，自身完整外域
$$
G_D=\mathbb R^3\setminus\overline D
$$
连通。CB 另要求材料路径连通、整个边界连通，允许柄及一般满足上述条件的嵌入；不能额外假定它是球、handlebody、凸体、星形体、解析壁或无共振体。

令 $U_D=p+s_D$，满足
$$
(\Delta+k^2)U_D=0\quad\text{于完整 }G_D,\qquad
U_D|_{\Gamma_D}=0,
$$
且 $s_D$ 为出射散射场。统一采用 FF4：
$$
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}).
$$

**主目标：对全部这样的 CB 对，**
$$
F_{D_1}(\theta;d,k)=F_{D_2}(\theta;d,k)\quad
\forall\theta\in\mathbb S^2
\quad\Longrightarrow\quad D_1=D_2.
$$

SC 保留为推论目标：材料路径连通且 $\pi_1(D)=0$，自身外域仍连通。在本光滑嵌入类中，用 C096 的实际拓扑证明落实 SC $\subset$ CB；不能用 $H_1=0$ 代替单连通。一般 CB 定理覆盖 SC，但 SC 特例不覆盖一般 CB。

不得新增入射方向、频率、近场或 Cauchy 测量。证明中可对已知场施加微分算子或使用数学测试函数；它们不构成额外物理入射数据。不得从一个入射列取得未给出的入射角导数或完整 Green 核。


## 操作者持续约束（执行包原文）


你在用户已经安装的 Pharos 环境中执行本文件。用户的方向原话是：

> 现在在攻克猜想的连通边界版本，并且我希望直接尝试证明它的正确性而不是找反例。

最新归档进一步明确：

> DECISION.json 已登记 SWITCH_TO_UNIQUENESS。后续只推荐一般 CB 唯一性证明，不再补开构造试验。

只有操作者明确要求“读取并执行本文件”时，才开始下面的一个有限研究阶段。届时，按该执行请求及当前会话判断已有授权，不为已具体给出的同一目标反复索取通用确认。仅收到链接、阅读请求或文件上传不算启动命令。

本轮活动方向固定为 **UNIQUENESS_ONLY**。这约束 main、worker、helper、reviewer，以及 worker 完成 TASK 后的自主工作：

- 推进一般 CB 的正向证明；允许发现候选引理错误、证明循环或缺少假设，并据此修正路线。
- 原固定族、二阶匹配、新半径、新模态、新供体、环面/材料管改造、近根搜寻和以目标反例为交付物的路线均由操作者关闭。在 `ROUTES.md` 中记为 `human-closed` 并引用本节；不得因空闲、任务结束、Goal 恢复、默认技能建议或某条证明路线失败而重开。
- 对候选引理作最小逻辑反检验属于证明审查；不得扩展为新的物理反例构造项目。选择证明方向不等于预先认定命题成立。
- 保留固定单位平面波、完整散射响应、全部原壁、全部真实流体分支和全部共振内核。不得把有限模态、辅助入射或自由指定密度当作原问题。
- 本轮运行写入明确归属的 Pharos 项目目录；Git 归档只向新建的本轮研究目录和独立分支写结果；C064、原分叉及其 index、旧作者分支、`control/**`、canonical、PR91 和不属于本轮的 Goal 均保持原状态。不得 merge、强推或自动开启下一阶段；不得发送 issue/PR 评论、邮件、Slack 或联系专家。
- 用户明确升级到 Pharos。因此旧 RH 工作流只作为历史，不伪造 `RH_MODE`、旧 Rethlas UUID 或不存在的 Pharos API。结果写 `execution_backend: PHAROS`，另记实际安装版本和真实调用证据。


## 固定来源

完整执行细则：materials/task_packet/TASK.md；先读 RESEARCH_REVIEW.md 和 SOURCE_MAP.json。数学输入固定为 5afeef3da02a27edf671e3b35f90083fd504ec03，任务包固定为 3cef8efa54115b3bfcade59d865b98e7bcd4f0f9。材料索引：materials/INDEX.md；哈希与原始路径：materials/INPUT_MANIFEST.json。


Current authorized stage20261011T164627Z; Goal3712c2c3-7ab1-4a24-b48a-c9389dbb0bdf;
main/thread01a1267c-131b-7d33-9e53-147512812cca. T0=2026-10-11T16:50:15.982444UTC;
reserve20:47:15.982444UTC; hardstop20:50:15.982444UTC. Old stage03 timing is historical.

## 2. Verdict and architecture

N OPEN; X OPEN; CB OPEN; SC OPEN. The fixed general theorem is not proved.
There are16 accepted scoped facts:15 unchanged entry facts plus184062570f94c998.
The new whole interior classification is useful verified foundations, not a
physical-wall/global exhaustion or original-pair exclusion. The central absence
remains a genuinely new actual-source implication. X needs a complete signed
column estimate followed by a lawful actual relation/source/general-geometry
consumer. N now has an explicit source-sign consumer, with its decisive physical
inequality still unproved.

X is primary under the stage04 human direction. The joint map has a full author
proof with a positive complete first right-reduced row estimate and an all-gap
obstruction to the natural RAW-row envelope. All of these new X assertions are
UNVERIFIED. N's sole unchanged whole retry is terminal accepted and its turn
released; its author continues the fixed-original-pair mechanism. No new Goal,
model, account, main or project was created. No expired stage03 deadline applies.

## 3. Key theorems — all established scopes and expected targets

Established, unchanged baseline:

- 4438cebb4584682f: conditional-positive polynomial functionals on the sphere admit drift/diffusion/off-point-measure representation. Bounded detectors do not remove an atom or bound drift. Abstract representation supplies no shell realization. Its initially empty external_refs has a preserved separate exact standard-source audit.
- b94bf5a4f5a56f58: the actual full-shell incidence map is injective; common-rigid-symmetry direction-orbit modules embed in the full eigenspace when the fixed plane belongs to its image. Infinite or deficient sectors exclude equality under the stated symmetry. Common symmetry is an additional hypothesis, not general CB geometry.
- e134fee5ad2d6fa8: orthogonal exposed closed-loop leading jets obey exact twist transport, including every admissible order and specified zero-twist/simple-zero alternatives. Its scoped exclusions do not cover arbitrary nonorthogonal or compatible X.
- 9f9202935386ed39: aligned planar third-angle matched jets under the stated curvature, Sturm and sign hypotheses exclude both physical real phases at all orders. No general geometry conclusion.
- f240adcc527d81d1: unmatched planar third-angle geometry has the undivided first-resonance identity. Positive principal coefficient, zero drift period and signed potential conditions give a degree-dependent periodic transformation and all-order exclusion. The realized original-geometry neighborhood is included; arbitrary X is not.
- 2abf707933a28273: actual nested relative factorization retains the physical exceptional zero mode. Strict finite-codimension coercivity can block source approximation; the weaker angular nonnegative space admits the source with its zero mode. No automatic source-preserving coercive transfer or general uniqueness follows.

Established in stage03, retained unchanged:

- 9186596065d1c965: in the specified circular third-angle geometry, exact fourth-to-seventh wall jets yield the first resonance, fifth-wall degree n+4 term and full next resonant equation at n+6, retaining zero-denominator forcing and free kernels. A printed nonrotational diagnostic leaves the old sparse Fourier set. If infinitely many complete formal jets exist for FIXED walls, one closed coefficient space cannot be a compact perturbation of that sparse space. Actual slice consequences require genuine germs and a uniform fluid sector. No convergence or arbitrary-X claim.
- ccec61f8b1a236b2: for the original strictly nested matching CB pair and its actual unit-plane response, the complete real L2/smooth/distributional A/B controls have exact adjoints and range closures. Smooth matching requires real division through ALL outer zeros and is equivalent to equality of full first shape derivatives, not a path. Physical constant annihilator, weighted balance, translations and axial rotations are retained. Every open inner patch controls complex backscatter and gives generic fluid rank two, not prescribed whole-wall rank. Full nonradiating adjoint sectors are classified in the entire shell eigenspace and have real dimension<=m-1; the m=2 conclusion is conditional. The full weighted radiation pairing and collar defect are explicit, not shown to vanish. Three actual structured standard sources and precise hypothesis checks are in the proof. The separate AppendixA.3 locator note corrects the bibliographic A.4 label without changing accepted bytes.
- c3b12ad171482057, predecessor9186596065d1c965: for exact walls f1=a1 t^4 and f2=a2 t^4+epsilon cos(r theta)t^5, negative D=a2-eta a1, and the printed strict slope condition mu'(x)>=r/3+delta above a separated integral leading resonance, there are unique normalized formal seeds in the stated Fourier cones. Every later periodic kernel remains, and the full formal solution space above that degree is the coefficientwise product of its two signed seeds at each allowed resonance. Coefficients satisfy [C_tau(n+1)^2]^s s! in the stated norms. This is Gevrey1, not an ordinary analytic radius. Infinitely many allowed resonances give a divergent formal combination and pay9186's conditional formal premise. This proves neither divergence nor convergence of each normalized seed and no physical pair or general-X theorem.

All fifteen IDs in this checkpoint have current native statement/proof/predecessor readbacks freshly at stage04 entry16:51UTC. Exact accepted proof/receipt/log bindings are preserved for all nine stage facts. Storage-normalization exceptions remain explicitly documented; no accepted proof is silently rewritten. Acceptance proves neither novelty, general coverage nor fresh final reconstruction.

Expected targets, retained explicitly: N genuine complete-source/geometry exclusion of a hypothetical original pair; full adjoint radiation cancellation or a different source-sensitive necessity; exact physical divisibility at all degenerate normal-trace zeros. The same-natural-functional zero-limit target is RETIRED because the checked representation tends to-M. X actual convergent relation or all-kernel elimination that yields a fixed restriction space, lawful continuation through actual fluid, and a prescribed-source contradiction. Main's compact-deformation consumer, transport/amplitude profile and analytic-lift arguments remain UNVERIFIED supporting mechanisms. No general target is replaced by the newly proved formal or local theorems.


Additional established intermediate: **f86e3c9327b099ee**, predecessors=[] and external_refs=[]. For the explicitly defined two-line-zero canonical polynomial complement G and angular J=k^2+kappa^2(partial_theta^2+1/4), a specified analytic periodic input F=a(theta)P4 has a formal inverse (I+GJ)^(-1)F with no positive joint analytic radius. The complete residual recurrence proves6^j(j!)^3<=(-1)^j v_j<=11^j(j!)^3; Fourier signs and one-frequency lower bounds force divergence of its residual. This is a rigorous limitation of THAT projected inverse on arbitrary analytic data. It proves neither divergence of complete normalized PDE seeds, failure of other inverses, a physical counterpair nor general uniqueness. Main read the exact full proof and independently bound accepted receipt, current full fact_get strings, graph metadata and complete61477-byte log. Native storage removes exactly TWO trailing LFs from each submitted string and no other character. This replaces the earlier unverified label for the method test only.

Established **acf7acdfa8c9fb8b**, predecessors9186596065d1c965/c3b12ad171482057: WHOLE Goursat v2 gives formal uniqueness from pure data, all-frequency analytic synthesis with strip loss, both complete bounded wall maps, reachable bandwidth and improved radius loss, quantitative short-arc and positive-measure lifting, and full-circle/measure-zero pointwise pure-convergence dichotomy. All later kernels remain. The factor2 correction is preserved. It is NOT normalized-seed convergence, fixed L2 restriction, a general smooth-X statement or a physical data producer. Native accepted response/no write_error and exact frozen payload/full119153-byte log match; only TWO finalLF are removed from S/P by storage. Main control/FACT_BINDING_acf7acdfa8c9fb8b_MAIN.json supplies the complete source/verifier/byte binding. The separate X12 cyclic actual-field consumer obtains local vanishing of absent-residue projections directly by finite boundary order and does NOT require analytic Taylor convergence. Its global source contradiction still needs proper residue support and lawful actual-fluid access. MAIN16 provides an exposed conditional scalar-character/common-patch alternative, not a general relation producer. No new accepted fact is inferred from any of these author proofs.

Established complete N source-domain theorem: **9777c4cd61c4e2fd** is now accepted, sole predecessor ccec61f8b1a236b2. It proves the whole previously frozen N8 actual-source analytic lifting, all-jet/primitive-divisor tests, and proper-support strict radiation proposition. It derives the analytic outer-wall premise in strict N and keeps H0 versus kerA, M versus M2 and the entire shell separate. It does not force all phase-compatible controls to lift, eliminate radiating adjoints or exclude the original pair. Native accepted=true/nonempty ID/no write_error, unchanged statement/proof except exactly ONE terminal LF removed from each by storage, exact references and full log binding independently checked by main. Run20261011T101025Z_958fb82ef56f; session01a12a71-3c75-7f43-a4dd-30f483b20bbf; full log710668 bytes, SHAd6820c48f0e21903d89511bb4f8c45e0e27b79b396b4c9538e6fc2d6a6b66be6. Verdict correct, errors/gaps empty. Original author UNVERIFIED/no-turn headers remain unchanged as historical submitted text; this later receipt governs status. No second correctness verdict, novelty, KEY bridge or fresh reconstruction is inferred.


Established new regular-divisor method theorem: **0432438feecbf0d8**, predecessors9777c4cd61c4e2fd andccec61f8b1a236b2, external_refs=[]. On an ACTUAL regular order-m analytic divisor r=e t^m r0 with nonzero units, the full qP source gives a uniform source-ball scaling limit of ||partial_t^m E_epsilon||² and a strong-norm criterion for its lower real divisor moments. The complete differentiated metric/Green/Rellich calculation retains both transpose terms. Its signed volume limit repeats the same boundary source quadratic; an ACTUAL matched translation has divergent absolute bulk energy although its boundary error decays. Divisor-distribution tests, true normal-source moments and the failure of boundary-phase-to-collar-phase propagation are proved with the actual translations. Every shell mode, H0 versus H, analytic factor and separate global consumer is retained. It proves neither M_j perpendicular to H0 nor general lifting/exclusion. Native readback is EXACTLY the submitted statement/proof strings; accepted=true, nonempty ID and no write_error. Main full binding is control/FACT_BINDING_0432438feecbf0d8_MAIN.json, run20261011T120358Z_b204d68b648e, session01a12ad9-34d0-7a91-883a-e9b58effdaa0; full262231-byte log SHAb2e482377d6318f828a117c565a4a801a2519763a1abfea377ad6263523ba25a. Its empty new references import only the two already accepted predecessors, not undeclared standard theorem calls. The historical4438 external-source supplement remains separately intact.



Established **e1a550f65eb9c368**, predecessors ccec61f8b1a236b2,9777c4cd61c4e2fd,0432438feecbf0d8. On an ACTUAL simple regular outer divisor with nonzero phase-root coefficient, the complete imaginary quotient energy and signed current have the SAME tau^(-1/3)Q_psi(h) leading coefficient uniformly on the L2 actual source ball, with full normal/unit/metric/regulator errors and both walls. Actual matched rigid controls are checked. This is Q=Q, not source annihilation. Separately EVERY nonzero component of the bounded double-Dirichlet actual shell has nontrivial integer phase period; a |U| cutoff and connected exterior/unit-plane argument require no nodal-boundary regularity. Every fixed-loop actual-source differential is exact before imposing Ah=0 and adds no real moment. No H0=H, automatic divisibility or general N. Run20261011T131703Z_6aa4b4de12be; session01a12b1c-1b26-7e71-88b7-8d17310a153e; full322066-byte log SHAfd7bf80b3452095bee49c4626b97532d50a1b1fb4f931104f099ca3b8adb5291. One terminal LF removed from each S/P by native readback, all else exactly bound. New N14 phase variation is outside this fact.

Established **652aba28e912217b**, predecessors9186596065d1c965,c3b12ad171482057. For the printed exact quartic/fifth-cosine model and strict cone, whole first-wall synthesis and inverse coordinate bounds, TWO actual residual blocks with ALL lower state and C+beta R, source-aware right reduction/coordinate conjugacy and cubic cancellation, exact unaveraged second-wall trace, full forced three-character Schur, all-order raw-row growth and finite-order-operator limitation, and equivalence of the complete canonical-column estimate to both pure/full analytic reconstruction after fixed losses. Every kernel sign and later origin remains. The estimate's validity, canonical convergence/divergence, reduced-row bounds, fixed L2 restriction and physical/general-X producer remain unproved. Run20261011T133644Z_fd42d244b739; session01a12b2e-1dde-74d2-b835-05bcd459aa51; full245901-byte log SHAec226f1b94be0c5372deca2db4898fa9ae90f2c755151273fbc7decab346d58c. One terminal LF readback normalization; exact whole frozen payloadd4ab6fcd22d83d3c2cc68be621249cb5e036c5c333ba6a3e469f40d1cd16ff7b. Post-freeze parameter/Bessel supplements are excluded and remain unverified.

New established stage04 fact **184062570f94c998**, predecessors
ccec61f8b1a236b2 and9777c4cd61c4e2fd: for the fixed actual nested CB pair and the
complete real L2 source family v_h=-integral h q P, the actual compact-interior
zero set splits into regular real sheets and an H2-null exceptional set.
The sheets have locally finite area; the off-zero phase derivatives are locally
L1. The exact phase-weighted flux has its full regular-sheet source measure and
no remaining exceptional distribution. All individual nonzero components retain
their own included sides. The complete epsilon family converges weakly against
fixed continuous compact tests uniformly on the real source unit ball. Its
smooth kernels keep the whole qP; cosine/sine defects characterize all phase
defects and the corresponding Hcal_0 orthogonality condition. R may be empty.
No automatic orthogonality, physical-wall limit or uniqueness is asserted.

The unchanged frozen payload has nonempty original BM88 references with exact
definitions, proposition/corollary and theorem locations/hypotheses. The single
new review returned accepted=true, correct, no errors/gaps or write_error.
Main independently fetched the full graph proof and bound S/P/predecessors,
glossary and references. Native storage removes exactly2 terminal LF from S,
1 from P and nothing else. Run20261011T165927Z_110af7f800d2;
session01a12be7-b874-7020-94bf-750f48ea0fd4. Full303422-byte verifier log
SHA5a5b6681dd2a0eb4c17d341b2f072ac867e6279f8a22c8dde579f329373a8769.
Evidence: stage04 control/FACT_BINDING_184062570f94c998_MAIN.json and results/max/round17/.
The old interrupted call remains a timeout without verdict, not a rejection.

## 4. Complete current route board

# Live route board — stage04, 2026-10-11T17:22UTC

Same project/main/Goal; NEW authorized stage20261011T164627Z. Fixed general CB
problem unchanged. N/X/CB/SC separately OPEN. This board supersedes expired
stage03 allocations and timing; the exact former board is preserved in this
stage control/ROUTES_STAGE03_ENTRY.md. All historical route families below remain.

## X — primary, expert-recommended; current stage04 human priority
Mechanism: original-wall all-order compatibility, every resonant kernel,
correlated analytic reconstruction/restriction, then an actual-source relation
with lawful common-fluid propagation. The exact circular one-third-angle model
is a technical probe, not arbitrary CB geometry.
History: baseline e134/9f92/f240 cover orthogonal and planar signed subclasses.
Stage03 max2_7 accepted9186 finite fifth-wall coupling;9--10 acceptedc3b whole
formal product/Gevrey control;11 acceptedf86 failure of one arbitrary-input
complement inverse;15 acceptedacf7 whole Goursat and slice-convergence mechanism;
16 accepted652aba complete signed residuals, source covariance, raw-row limitation
and first-wall reconstruction. Recovery17 produced an UNVERIFIED complete
logarithmic audit retaining both forcing characters. No fact beyond652aba arose.
Stage04 max2_18 is the one current assignment. JOINT_NORMALIZATION.md now derives,
without submission, both-sign first-row cancellation and an actual joint map
and inverse with fixed losses. Its complete UNVERIFIED full-system companion now proves an all-gap
fixed-frequency obstruction to a quadratic envelope for the natural transformed
Schur rows. This is not a compatible-column divergence assertion.
Frontier: prove the FULL signed canonical-column norm at a fixed positive radius,
including all gaps, both signs, all lower state and later kernels. Audit exact
joint conjugation of PDE/J/source and reconstruction. The original raw quadratic
all-gap estimate is refuted; do not revive it. A useful restriction/relation and
actual-source/general-geometry consumer remain separate.
Allocation: existing max2_18, no submission turn. Prioritize the joint analytic
normalization; choose complete logarithmic transport or actual bad-character
kernel only if the new complete system justifies it. Main checks general geometry
and propagation. Redirect only after the natural report and a concrete obstruction.
New section6a of X18 FULL_SYSTEM also derives O(p+1) for the COMPLETE first
right-reduced row on the whole cone, retaining the earlier quotient and source;
its nearest-neighbor path has exp(c rho^3) control. Main read the full new sections.
Grade: modest but real candidate-level progress; complete all-gap reduced rows
and full signed columns remain unproved. The next natural report can support
one whole native review, then a compatible all-order closure task.

## N — secondary but actively maintained, expert-recommended
Mechanism: actual full-shell/source-sensitive physical two-wall analysis of a
fixed ORIGINAL nested pair. Complete real controls and adjoints, all-zero analytic
lifting and nodal defects are tools, not a substitute for original-pair exclusion.
History:4438/b94b abstract measure/common symmetry;2abf exact zero-mode limitation.
Stage03 max6--7 acceptedccec real controls/full-shell deficit;8--9 accepted9777
all-factor actual lifting/radiation;11--12 accepted0432 divisor/Rellich method
limits;13 acceptede1a critical signed balance and old component-period necessity.
15 completed whole actual interior nodal-flux theorem.16's one native call timed
out without terminal verdict or fact; the old partial log is preserved. It was
not a mathematical rejection. New stage04's ONE unchanged whole retry is now
ACCEPTED as184062570f94c998, with independent main native proof/ref/log binding.
It proves only the whole compact-interior classification; no physical-wall
exhaustion or original-pair exclusion. The author has released that sole turn.
Frontier: fixed ORIGINAL pair => an exact necessary P, and a NEW physical estimate
from both complete walls/unit-plane/outgoing data => not P. First60--90minutes
must identify and test that step. R may be empty. No assumed nonrigid h or path.
The accepted phase-period condition is an existing P; CB topology does not kill
its loops. Whole interior classification does not imply source annihilation.
Allocation: existing max17 owns the sole whole N16 review and then the fixed-pair
mechanism. Main does N architecture while review runs. Both physical-wall addenda
remain outside the frozen interior candidate. No duplicate review, fragment
submission or hidden scope change. Original-source/full qP hypotheses remain.
The current fixed-pair screen gives an exact necessary source ray crossing and
I_C=-(1/(2k))||grad(Re(L_minus/p)-1)_+||^2<0 on every nonzero component. A new
physical inequality I_C>=0 on one such component would contradict the pair;
that inequality remains OPEN. Maximum principle, coupled energy, full common
radiation and first-order universal intertwiners did not pay it. R may be empty.
Grade: modest but real accepted interior foundations and concrete consumer
clarification; no new physical estimate has reduced the general N difficulty.
Continue max17 to natural report; no additional N call is authorized.

## Supporting consumers — active main synthesis, conditional
MAIN01--02 compact-space/response consumer needs an actual space and
response-commutator transfer; incident derivative closure alone fails.
MAIN13--16 finite cyclic projection/local scalar-character propagation
keeps full residue support, finite boundary order and actual fluid.
C076 short-arc sparse closed restriction/safe-box access and C084 finite
annihilator/resultant/phase-root escape have additional hypotheses, not
consequences of CB. X12 cyclic local proof is unverified and global
unbounded fluid access remains unpaid. MAIN19 actual own-wall analytic
regularity applies only to the exact analytic model, not arbitrary CB.
MAIN25's cone/analytic concentration test shows those two properties
alone do not supply bounded-below L2 restriction; it is not a physical
counterpair. N period necessity forces nontrivial winding on each
nonzero component, but no general topology/source hypothesis kills it.
Revisit when an actual relation or period constraint is produced.

## Parked source/geometry alternatives and concrete revisit conditions
C029 no-zero/second-eigenvalue tools require the actual shell sign or
spectral input, not a reference ball substitution. C043 capacity/source
mechanisms require an actual equal-data sequence/geometric input, not
an invented deformation. C054 full Green rank feeds N but open-fluid
rank2 does not imply whole outer-wall rank2. C125 complete-wall
localization has positive commutator cost; use only to test a concrete
gluing proposal. C020 smooth radial scope and C087 separate REQ3 radical
versus REQ4 packets remain distinct. C088/C095 revisions override older
positive labels; C111 approval denial and C121/WEB are not accepted facts.
No alternative is declared exhausted merely because these inputs lack.

## Other historical mechanisms, statuses and revisit conditions


| Mechanism / origin | Probe or evidence | Status and condition for meaningful reuse |
|---|---|---|
| N all-order atom/measure test; expert packet | 4438cebb4584682f | Abstract mechanism classified. Need independently proved actual-shell property; detector boundedness alone is insufficient |
| N common rigid symmetries; author classical covariance/Schiffer | b94bf5a4f5a56f58 | Scoped mechanism complete. Further sector examples alone do not address arbitrary CB |
| N positive scalar weights; Ikehata 1912.05139v1 | ALTERNATIVE_SOURCE_PROBE.md, exact spectral restriction | Adaptation fails in the needed resonant regime; reconsider only with a genuinely source-sensitive sign |
| N angular phase-current Green tests; author | ANGULAR_PHASE_TEST_CANDIDATE.md | Identities retain phase but transfer unchanged between walls. Need a new independent two-wall estimate |
| N full-operator monotonicity; Albicker–Griesmaier 2020 and Xu–Zhang–Zhang 1709.07878v1 | Two helper/source probes and 2abf707933a28273 | Automatic projection transfer complete as a limitation. New geometry/source input required to control the zero mode |
| N inside–outside spectral duality; Eckmann–Pillet chao-dyn/9405001v1 | sub6 exact scope reading | 2D single-obstacle and L2 angular assumptions do not give relative distributional-plane regularity; no transfer theorem identified |
| X full Cauchy transport; expert packet/C088 | Initial author scope tests | A pre-existing physical field closes tautologically; no bounded arbitrary continuation or finite-dimensional full-germ space |
| X hidden finite-perimeter aggregation; 2610.12206v1 | Opening helper scope reading | Untried source-sign interface; known result is 2D and uses pair-dependent data. C033 does not supply finite hidden-cell geometry |
| X curved nodal escape; corrected Alessandrini–Rondi math/0307004 + math/0601406 | Opening survey | Flat polyhedral reflection does not transfer automatically to smooth curved walls; a new lawful continuation mechanism is required |
| X analytic-extension obstruction; Honda–Nakamura–Sini | Helper checked nowhere-analytic subclass | Generic C-infinity walls can have analytic patches; no general extension supplied |
| X nonlocal reflection; Savina 1009.1262v1 | Opening scope probe | Planar analytic mechanism; need a valid smooth 3D transfer |
| X nodal quotient; Logunov–Malinnikova 1506.08041v3 | Opening scope probe | Requires common ambient solution and complete nodal-set equality, not merely two actual one-sided walls |
| Rational-angle and generic-data results; 1711.05520v2, Cao–Diao–Liu–Zou, 2408.10132v1 | Scope probes | Full ambient extension, extra incidence or fixed-pair/random-data quantifiers are not given; no automatic general exclusion |
| SC topology; source C096 | Supplied literature proof, not yet needed as graph predecessor | Apply actual pi_1=0 topology only after the carrying CB result; not a substitute for CB |

These are mechanisms with stated transfer barriers, not a claim that all alternative mathematics has been exhausted. A named idea is not a standing author allocation until a concrete probe is framed.


## Human-closed / method-specific failures
User fixed UNIQUENESS_ONLY closes target counterpair construction,
new radii/modes/donors, fixed-family optimization, torus/material-tube
repairs and near-root search. No reopening without human instruction.
Method claims retired: same natural detector tends to zero (it tends
-M); automatic zero-mode-removing coercive transfer; arbitrary-input
projected complement analytic inverse (f86); taking unsigned X paths as
actual seed lower bounds; real boundary phase propagating into a collar
(0432 translations refute it). None kills the entire N or X route.

## Current control and evidence
Fifteen entry facts have fresh native statement/proof/predecessor bindings in
stage baseline/MAIN_FACT_BINDINGS_ENTRY.json. New184062570f94c998 is fully bound
by main in control/FACT_BINDING_184062570f94c998_MAIN.json; current total16.
One N16 whole call started16:59:23UTC and accepted17:08:57UTC; the turn is released. Existing max17 and max2_18 have finite absolute round
caps17/18. Main plus two authors plus at most one verifier; no helpers.
Acceptance is not novelty, KEY bridge, general coverage or fresh final review.
Main's MAIN_01–03 record original-pair geometry, distinct source consumers,
and a compatible-scale PDE phase probe. All are advice, not extra facts.
Opening macro catch-up is recorded in checkpoint1706. Next anchored
control beat17:50:15.982444UTC, then every30minutes. Beat1720 is substantive and complete. T0=16:50:15.982444UTC;
no new long round after20:35:15.982444UTC; reserve20:47:15.982444UTC;
absolute stop20:50:15.982444UTC. Existing independent native deadline guarantee
remains authoritative. No early stop from lack of a bridge and no next stage.

## 5. Progress since checkpoint1706, graded

The opening checkpoint's N decision produced the ONE whole accepted interior
fact184062570f94c998. This pays the full candidate's correctness gate at its
unchanged compact-interior scope. Its original-source and full-source-ball
claims are now reusable there; global wall passage and source annihilation
remain unproved. N17 also wrote a fixed-actual-pair source consumer early:
Psi=L_minus/p, T=(Re Psi-1)_+ is nonzero on EVERY actual nonzero component C,
and I_C=integral T partial_d Im Psi=-(1/(2k))||grad T||^2<0. A physical estimate
I_C>=0 on ONE C would contradict it. That estimate is OPEN. Direct maximum
principle, coupled energy, full radiation and first-order intertwiner screens
do not pay it. N: modest but real verified foundations/consumer clarification;
no substantive reduction of the general physical sign difficulty yet.

The X decision produced a whole candidate-level joint normalization with a
true analytic inverse, exact full forced conjugacy, both-sign origin cancellation,
and an all-gap raw-row obstruction invariant under higher cubic-compatible
analytic maps. Added section6a now right-divides the ENTIRE first row and proves
O(p+1) on every cone input, retaining the previous equation's quotient and source.
This gives uniform exponential control of the nearest-neighbor path only.
All reduced gaps and full nonresonant reconstruction remain unpaid. No native X
submission or acceptance yet. X: modest but real technical progress, with a
specific compatible-reduction target; neither raw growth nor first-strip control
settles the complete signed column norm.

Main read the precise C075 general recurrence, C081 whole arbitrary-defect proof,
C076 whole new propagation proof/AppendixII, C084 complete moduleI, and full
MATH003/004, with exact limits in MAIN_READING_1720.json. MAIN_01–03 keep general
geometry separate, distinguish the two conditional source consumers, and derive
a compatible-scale eikonal test from the exact PDE. The latter is a proposed
organization, not an assumed phase representation. Main's reading is not a new
fact. Project: modest but real foundations/technical progress; no mature general
CB bridge. No prior route or human-closed alternative is silently dropped.

## 6. Dangerous inferences

No accepted fact is a novelty or general-coverage certificate. Fifteen facts
do not mean fifteen wholly new theorems. No KEY bridge, dual fresh independent
reconstruction, formalization or expert-final result is present. The two old
built-in helper exceptions remain documented advice and cannot count as review.

N: R may be empty. Compact interior stratification is not global physical-wall
integrability, source-moment annihilation, Hcal_0=ker A, a nonrigid matching
control, an equal-data path, or an original-pair exclusion. A signed current
equal to the same positive energy is not coercivity. Phase-period necessity
already exists in C006/e1a; varying a fixed loop gives an exact differential,
not a new source constraint. All qP terms and both walls remain.

X: a topological closed contact curve is not a round circle. Rational angle
does not give pi/3, analytic walls, a full ambient solution, quartic/fifth jets
or the strict slope. Both seed signs, all later kernels, J, the PDE, both forcing
characters and full lower state must survive every transformation. The raw
Schur quadratic all-gap claim is refuted; a bounded joint coordinate map and
first-gap cancellation do not establish complete column bounds. The particular
arbitrary-input inverse failure does not imply canonical-column divergence.
Derivative closure of an incident space does not remove physical response
commutators. Sparse restriction and phase-root escape require their own actual
geometry/source hypotheses.

## 7. Missing bridges stated for work

X: for the exact model and all existing origins q and both signs, establish the
complete signed canonical-column estimate at one fixed positive radius/strip,
with the prescribed weighted input norm and all cutoffs uniformly controlled.
Audit h'=T h, E'=T E T^{-1}, f'=T f, W=S T^{-1}h' and physical inverse coordinates.
If adapted rows are used, prove their whole all-gap bound, not just the first
gap. Then exhibit a useful actual relation/restriction and prove it propagates
through the required common fluid with every physical normal source retained.
The general-geometry transfer is a separate unpaid arrow.

N: for the fixed ORIGINAL strictly nested pair, specify a necessary property P
of its actual fields/components and derive a contradictory physical estimate
from both whole walls and the fixed incident/outgoing field. A concrete existing
P is nonzero phase homomorphism on EVERY nonzero shell component (e1a); a NEW
proof of zero phase homomorphism on ONE component would contradict it, but is
not supplied by CB topology or N16. Alternative P is permitted if equally
precise. The first60–90minute assignment must reveal the exact new step and
its evidence, including R empty. The whole N16 theorem is now accepted at its compact-interior scope; this does
not supply the new physical inequality or a condition for pursuing the task.

## 8. Current thought and remaining stage plan

The q-independent joint coordinate map has now passed the author audit and
produced a positive first reduced-row bound, though it remains unverified: it attacks the actual q-sized drift
on both characteristics at once. Its analytic inverse is essential. Nevertheless
all-order residual algebra may retain an obstruction, and a first-order normal
form is not a full-column theorem. The complete system is now exposed. Its natural raw rows retain the obstruction;
the positive reduced row justifies testing a compatible all-gap reduction or
a direct signed transport estimate. The exact logarithmic backup still needs
a proved analytic generator and reconstruction, not a formal label.

For N, the important test is whether an estimate uses the ORIGINAL physical
pair more strongly than Green's identity does. A classification of all interior
defects is useful, but classifying a defect and forcing it to vanish are different
steps. Main will read exact consumer proofs and compare their required field
relations with what X actually produces. The C044/C055 distinction is retained:
no-transverse CB gives the original nested pair; transverse CB gives only the
general smooth rational-angle configuration.

Existing max17 and max2_18 retain their distinct tasks. N16 review is terminal
and released; reserve the free verifier turn for a useful whole X candidate
after its natural report and explicit main assignment. Natural reports
must be read before subsequent assignments. Reassess at the anchored half-hour
beats next at17:50:15.982444UTC after completed1720, and on substantive returns. No new long round
after20:35:15.982444UTC. At20:47:15.982444UTC save and stop research for the native
shutdown reserve; absolute stop20:50:15.982444UTC. No automatic later stage.

## 9. Parked for the operator

No permission or account/model change is required. Ops owns the new stage04
branch publication, exact remote-byte readback, existing independent watchdog,
and final control audit. Main supplies full public mathematics and the actual
candidate/verifier/fact bindings; it does not use publication delay as a reason
to wait. General N/X/CB/SC remain separate OPEN statuses. The existing Goal is
not marked complete or blocked because a bounded stage ends.

Old evidence, external-source audits and all immutable checkpoints remain.
The historical4438 empty external_refs has its separate exact spectral theorem,
Radon–Nikodym and density source/hypothesis audit in the frozen dependency packet.
No historical bytes are silently corrected or relabeled by this checkpoint.
