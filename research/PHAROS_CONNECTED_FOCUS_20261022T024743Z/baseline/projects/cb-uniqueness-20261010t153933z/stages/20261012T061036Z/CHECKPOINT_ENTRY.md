# Stage05 initial mathematical audit and actual-kernel allocation

Timestamp: 2026-10-12 06:45 UTC

Trigger: explicit new human-authorized finite stage and changed primary proof architecture; same original Goal.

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


## 2. Verdict and current architecture

The general goal is not proved. General N/X/CB/SC remain separately OPEN. The central barrier is an actual original-field constraint that excludes the same-data pair, rather than another necessary identity or formal parametrization. X is primary on the actual full analytic kernel and an adequate physical consumer; N has one bounded independent phase-to-exterior/source-transfer probe. Twenty-two accepted facts are unchanged, and N25 remains unverified. No new accepted stage05 fact exists.

## 3. Key theorems — all established scopes and expected targets

All22 established statements below remain unchanged and independently identity-checked at stage05 entry. Dated source/log metadata refer to their historical acceptance, not current dispatch or current-stage reading. All expected general targets are retained; stage05 prioritizes actual-kernel consumers over independent-column convergence. The old maximum-three phase shorthand is explicitly restricted to UNROOTED phase trials; C006 rooted2nu-1/2nu+1 is preserved.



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

All fifteen entry IDs have native statement/proof/predecessor readbacks freshly at stage04 entry16:51UTC; the seven new stage04 IDs have separate independent main bindings. Exact accepted proof/receipt/log bindings are preserved for all carried stage facts. Storage-normalization exceptions remain explicitly documented; no accepted proof is silently rewritten. Acceptance proves neither novelty, general coverage nor fresh final reconstruction.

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

New established stage04 fact **11da2d95328e9c19**, predecessors
652aba28e912217b/c3b12ad171482057, is the WHOLE exact-model joint normalization
proposition. A q-independent periodic analytic angle/transverse substitution
and true inverse have fixed radius/strip losses; they preserve the exact
cones, three degree characters and both later kernel coordinates, and cancel
the leading first-gap response of BOTH signs. The full forced Schur system
conjugates with residual factor N T_P N^-1, preserving all PDE/J/source terms.
Every fixed analytic cubic-compatible coordinate correction retains the
fixed-frequency raw all-gap p^(h+2) leading coefficient; this is a raw-row
method obstruction, not divergence of a compatible column. For the actual
joint map the COMPLETE first right-reduced row has O(p+1) cone growth, with
all earlier quotients/forcing retained, and isolated neighbor paths have
exp(c rho^3) control. Full transformed canonical columns are equivalent,
with fixed losses, to the already accepted analytic criterion. Their uniform
bound itself is not proved. Exact circular angle pi/3 or2pi/3, quartic/fifth
cosine walls, D<0 and strict slope hypotheses remain; A_n need not be infinite.

The single native call was accepted with no write_error; verification correct,
critical_errors=[] and gaps=[]. Main independent native S/P/predecessor/log
binding: control/FACT_BINDING_11da2d95328e9c19_MAIN.json. Native strings remove
exactly one terminal LF each. Full log269939bytes,
SHA9225467a6845f11b234ece42c5ebfe3b939e3176756bbdf94820da60b480e574;
run20261011T173235Z_09fc267702e2, session01a12c06-0e20-7bf0-aea9-ace32f91946b.
External_refs=[] because elementary analytic/matrix steps are proved internally
and actual predecessors are explicit. The separate literature applicability
audit is not silently imported as a premise. Frozen candidate headers remain
historical exact bytes; the receipt controls current accepted status.

New established stage04 fact **d4f96bc7e23da36d**, predecessors
652aba28e912217b,c3b12ad171482057,11da2d95328e9c19: the complete triangular
noncommutative right reduction is unique under unit lower LEFT residual
operations; its full forcing is (I-Z)^(-1)N Pi_shift Gamma f, with bottom
compatibility and final three-degree delay retained. Both nonresonant characters
and all later kernels remain. State changes still require conjugacy.
In the stated a=0,alpha=2pi/3 existing-origin subfamily, arbitrary fixed k,kappa,
R'_(p+9,p)=-9 kappa^11 b^3(b-1)p^3/64+O(p^2); b=1 admits no origin. The generic
epsilon conclusion excludes at most TWO unclassified exceptions. A reachable
unsigned factorial path refutes that absolute majorant but proves no signed
column divergence. Complete scalar nonresonant degrees4/5 cancel the excessive
log8/9 coefficients. The exact full finite-q scalar Goursat-log PDE and second
wall equation hold. A uniform complete axis-log bound would imply the desired
column bound; that premise is not proved and is not asserted necessary.

Main binding control/FACT_BINDING_d4f96bc7e23da36d_MAIN.json is ALL PASS:
accepted=true/nonempty ID/no write_error, correct verdict, exact native S/P
with exactly one finalLF removed from each, exact graph/pred/glossary/refs,
complete341951-byte log SHA11be82ce63b1d1fc3c4fc3ba0c50f528553b7f6178cc1863ce2c3693a35baa53.
Run20261011T182449Z_20ac981c6ff9; session01a12c35-ded8-7963-8298-c212135fa3a0.
New external_refs=[] because the new proof is internal; inherited dependencies
retain their exact source audits. Main bound complete log bytes and payload
occurrences, not a claim of cognitive reading of every7122 log lines.

New established **d3f5f9ce49d040a2**, sole predecessor ccec61f8b1a236b2:
for the original nested pair and a regular complete outer cap above the inner
support, the full compact distribution retains the cap conormal, bottom trace
and normal derivative with no extra3D rim delta. Actual inner-source insertion
cancels by the exact Green identity. The sine evanescent cap moment is the
negative Fourier transform of the compact bottom trace, with the full bottom/rim
hierarchy and explicit source-gap-dependent polynomial upper bounds. The
uncut spectrum's evanescent exponential decay does not transfer across the
actual indicator restriction. Its angular mean has no positive exponential
L2 rate; the first globally nonzero normal rim jet m gives exactly H^s for
0<=s<m+1/2 and failure at the endpoint. The complete complex cap phase has no
real stationary point; repeated integration gives upper bounds, not growth
lower bounds. Every finite hierarchy retains all rim and original source terms.
No SP/TW sign, generic m=1 assumption, physical counterpair or general N follows.

Main independent binding: control/FACT_BINDING_d3f5f9ce49d040a2_MAIN.json.
Native S minus2LF/P minus1LF, exact predecessor/ref/graph, full203452-byte log
SHA14526a91570719f030ea6175bd7660382a0a0a02ff736148844b2e79c4e2e366,
run20261011T185501Z_33110f51af90/session01a12c51-8488-7b50-b63e-16b461907c5c.
Graph-copy SHA57cbc8c272c4508db9d3a7b055329909f09898ded5340395fe0168775730d443.
Initial19:07 actual_graph_copy=false was a filename search miss, not a byte
mismatch; exact ACTUAL_NATIVE_FACT.md now passes, with separate transparent
correction and the published historical false preserved. No repeat submission.

Expected targets remain general N/X and their original-field consumers. The angular supplied-data theorem is now accepted3a277 as recorded below. Main09--12 and MAIN08 rank consumer remain advice. The supplied-data theorem does not place the canonical zero in its input ball.



Established NEW whole angular supplied-data theorem **3a277d1db76a1842**, with
predecessors acf7acdfa8c9fb8b,652aba28e912217b,c3b12ad171482057,
11da2d95328e9c19,d4f96bc7e23da36d. At the exact circular third-angle model,
strict slope and existing origins, both general-a Goursat branches have exact
full finite-q angular/mixed log equations and complete wall/source covariance.
The delayed resonant log derivative has the full first-Schur diagonal and its
cone inverse bound. For SUPPLIED cone-axis logs in a fixed analytic ball a
single characteristic majorant gives common positive output radii/strips,
uniform in q, sign and cutoff. The paired full-boundary map is Banach analytic
with fixed losses. The canonical formal zero is NOT proved inside that ball;
no inverse, complete signed-column estimate or arbitrary-X coverage follows.
Main independent S/P/pred/ref/graph/full224282-byte log binding ALL PASS;
run20261011T192645Z_542195ea0aac, session01a12c6e-931d-7d01-bb09-113a345c7c09.
Exact storage removes1 terminal LF from S,2 from P, no other character.
The841line38498-byte source is unchanged and embedded exactly. Whole-log SHA
1ad1a1dc75868b502e35b6fbe8f259632f6b60f85ebb41dba66fa4b78e132145.

All21 accepted statements/predecessors were refreshed at20:20, and the current carrying scopes again for the final macro. N23/full amplitude theorem is accepted a47 below; the component extension N25 remains UNVERIFIED. X23 is now terminal accepted d293f2d5cf2747e2; N25 has zero calls.


New established stage04 a47c11bc04d476f2: the COMPLETE original nested-pair
positive-part/source and amplitude theorem. It retains all actual q/conjugate-q
loads, both walls, signed degenerate current and every resonance; gives full
positive measure classification with internal-sheet factor2 and no exceptional
or wall-critical extra mass; and proves the strict necessary amplitude balance
from the existing phase period. It supplies no reverse physical sign, path,
source annihilation or general uniqueness. Precise Hunter/Tao inputs and excluded
CPQ finite-perimeter comparison are audited. Independent main native binding
ALL PASS includes exact whole255900-byte log and actual graph; source S loses
2 finalLF and P1 only. The first comparison-format errors remain separately
preserved/corrected, not hidden by changing mathematical bytes.

Expected targets remain the fixed general CB goal. Complete-component extension
MAIN14/17/18 and the complete N25 component extension remain UNVERIFIED at this checkpoint; the whole X22 source/state theorem is now accepted d293f2d5cf2747e2. X23 has completed its ONE whole review and is accepted d293f2d5cf2747e2 as recorded below.


Final author frontiers: N25 whole COMPLETE_COMPONENT_AMPLITUDE_CONSUMER proves its proposed component localization/source/form consumer in one unverified manuscript. Main read all nine sections and its precise source audit. X23 whole off-solution theorem was accepted after its sole review begun20:30:24; complete statement15872/proof50794 bytes and all five accepted predecessors are bound.


New stage04 accepted fact **d293f2d5cf2747e2**, predecessors3a277d1db76a1842,d4f96bc7e23da36d,11da2d95328e9c19,652aba28e912217b,c3b12ad171482057: the WHOLE exact-model off-solution log/amplitude/source transport theorem, full finite-q changed angular resonant-log equation, fixed-gap/fixed-q/fixed-finite-offset asymptotics, scalar bounded gap6 versus linear gap9 compensation, formal arcsinh/source transform and its off-zero derivative, and exact same-state right/source invariance for the specified nonlinear averaged presentation. Bottom compatibility, final three-degree delay, both characters/signs, every later kernel, inherited residual and effective seed remain. The scalar diagnostic retains a=epsilon=0,alpha=2pi/3; it is not general geometry. The fixed positive-radius canonical full signed-column estimate, analytic inverse and general N/X/CB/SC remain unproved.

Main independent native S/P/predecessor/graph/full411715-byte8291-line verifier-log binding passes at20:40. Native removes exactly1 terminal LF each from S/P. PayloadSHA698c8dd6790ca3a2ae0cb91ef2c940da482a109af2b12dd0f6b1978105d91055; wholelogSHA9c69999dbf591c98f008d3ada570c7ab3aa419912e8e217dc5881e76aeac0bf4. Run20261011T203024Z_0c69f64259e9/session01a12ca8-d78a-75c3-be66-e7dbeec07ea3. external_refs=[] because new steps are internally proved finite algebra; all five accepted dependency scopes are retained. Whole source and independent supplement are embedded exactly, with only three transparently corrected index typos. The main checker initially expected wrapped predecessor JSON; that input-format exception is recorded separately. No mathematical bytes or submission changed.


## 4. Complete live route board

# Live route board — authorized stage05, 2026-10-12

Current authority: LIVE_STAGE.json, stage05 NEXT_TASK0f63 and priority ADDENDUM066d5e. SAME original project/main/Goal; new finite authorization only. T0=06:20:44.866909UTC, content decision07:40:44.866909, mature freeze09:20:44.866909, no-new-long10:05:44.866909, reserve10:17:44.866909, all-model stop10:20:44.866909. Stage04 CLOSED is preserved history. No automatic subsequent stage. The complete previous board is preserved at this stage control/ROUTES_STAGE04_ENTRY.md.

All22 accepted facts retain exactly their scopes and bytes; no new stage05 fact. N25 and X23 postreview load remain unverified. N/X/CB/SC separately OPEN. The task is not to consume four hours or increase a fact count. At80min, no new executable input permits early freeze; it does not trigger an automatic old S expansion.

## X — primary, expert-recommended actual-kernel relationship

Mechanism and origin: the human's stage05 addendum prioritizes a relationship on actual convergent full two-wall solutions, restored to physical coordinates, with a complete original-plane-wave consumer. The precise circular third-angle/quartic-fifth-cosine/strict-slope model remains a probe, not a general-X reduction.

History:9186 paid the first exact nonrotating coupling; c3b all formal origins/signs/later kernels and Gevrey1; f86 ruled out one arbitrary-input complement inverse; acf7 paid full Goursat and actual analytic wall-kernel interfaces;652aba full S, two residual blocks and all source/state reconstruction. Stage04 added11da joint analytic normalization/inverse, d4 right/source reduction and cubic-method obstruction,3a277 uniform analytic forward estimates for SUPPLIED axis logs, andd293 complete off-solution/state/source identities. The full signed independent-column norm is still OPEN. These are modest but real intermediate analytic/method achievements, not a physical uniqueness bridge.

Current frontier: for ACTUAL convergent kernel elements and actual fluid meridian points, prove a single effective relation after full S/inverse coordinates/physical multiplier. A common closed trace space M must have a bound on ALL finite sums ||sum T_bj h_j||circle <= C_I||sum T_bj h_j||I, independent of number of terms, seed choices and truncations, plus analytic recovery and actual-source separation; or another complete adequate finite physical-state consumer. Q/D estimates are optional sufficient tools, not the target itself.

New main probe (UNVERIFIED): the physical cylindrical Helmholtz equation may make the common actual trace hull a sum of |m|-blocks. MAIN01 proves the proposed reduction using meridian derivatives and an analytic cosine pairing. For such a hull, the finite-sum short-arc lower bound would itself pay analytic recovery by central differences even without full translation invariance. The ACTUAL nonrotating wall must still supply that lower bound and a source-separating condition. No formal seed convergence is assumed.

Allocation: existing max2 round24 tests actual analytic entrance and full wall-coupling consequences for this hull/common relation. Main handles physical propagation and precise scope synthesis. Native sub16 checks MAIN01 as bounded author-exposed advice, not a fresh final reconstruction. X24 has ZERO submissions and no helper. At80min continue only on a demonstrated executable input. No automatic fallback to old signed-load expansion, scalar epsilon0 columns, raw/right quadratic envelopes, unsigned paths or same-state left preprocessing. Revisit independent-column analysis only when a new actual relation/consumer or a real new estimate explains why it is needed.

## N — bounded secondary original-pair consumer, expert-recommended

Mechanism: a necessary P of the SAME hypothetical fixed nested pair must meet an independently proved incompatible constraint from its actual unit plane, full q/r, both complete walls and geometry. No nonrigid control or equal-data deformation is assumed.

History:ccec full actual controls/adjoints;9777 all-zero analytic lifting/source domain;0432 exact divisor/source limits;e1a signed-current equality plus every bounded nonzero component's nonzero period. Stage04 added1840 compact-interior nodal flux,d3 complete cap/rim method limits,a47 whole-shell amplitude/source necessity. N25 is a coherent complete component/source/form AUTHOR candidate, zero submission, lacking a contrary physical estimate. Last stage brought modest source understanding but lack of progress on the decisive reverse bound.

Current probe: actual v=U/p has a global phase far out. Can phase information on a complete bounded component be transported through REGULAR original zero sheets to that far region, and what precise wall-critical/interior nodal obstruction remains? Accepted e1a pays pair=>nonzero period; the second transfer/topological/source arrow is unpaid. Connected material/boundary do not make the nodal complement simply connected. All q/r, singly/doubly owned internal sheets, and components touching neither wall stay. No free-field or physical counterpair construction.

Source correction: old C006 rooted phase for subgroup2pi nu Z gives2nu-1 negative and2nu+1 nonpositive directions. Old MAIN18/round25's maximum3 belongs only to the unrooted family. Neither the old stronger budget nor its all-component sum gives a general CB spectral upper bound. B01 lambda1<k²/lambda3<=k² and C081 rough H01 are old sources, not new producers.

Allocation: existing max26 performs this one bounded transfer/independent-input feasibility probe. ZERO submissions; N25 review only if this specific new consumer needs its unaccepted scope. Return a whole positive/conditional/negative analysis with the exact remaining input. At80min reduce or end this stage's N allocation if no new executable input; this is permitted finite-stage control, not a declaration that N is mathematically false or dead.

## Supporting consumers — main synthesis, conditional

C076's full sparse-frequency lower restriction, analytic recovery, safe-fluid boxes and complete outgoing DtN contradiction remain the carrying template. The epsilon0 EXACT rotational entire collar is already excluded under its full actual side/exposure hypotheses. Nonrotating coupling does not inherit that spectrum. MAIN01 tests a real-PDE spectral-hull reduction and still owes short-arc observation and mean/source separation. C084 finite-annihilator/resultant/root escape needs an actual finite relation; none is assumed. Incident-only derivative closure still leaves physical response commutators. The earlier conormal-rank consumer requires actual whole-wall real rank and degenerate-point closure, not open-fluid rank alone. Full cyclic residue spaces fail short-arc restriction; actual support must be demonstrated before using that failure on the new kernel.

No general relation/geometry consumer has a newly accepted input. The current probes are untested. The original general goal, all historical alternatives below, and every human-closed construction remain intact.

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


## 5. Progress and decisions since the previous checkpoint

Baseline is the immutable stage04 checkpoint2610112041, not the mutable route board. That stage finished with22 accepted facts and unverified N25; all identities remain unchanged. Its final X23 review succeeded only at the whole formal/source scope. No general uniqueness, canonical analytic norm or contrary original-source estimate was added. Stage04 stopped; the human has now explicitly authorized a distinct bounded stage05 on the same Goal.

The new task/addendum changes the primary research unit from all independent canonical columns to ACTUAL kernel relations with physical consumers. This is an untested plan change, not credited progress. MAIN01 has produced a complete unverified physical trace-hull argument: even angular derivatives from the true PDE, |m| block recovery by angular analyticity, and conditional analytic recovery using central differences. If correct, it removes a separate recovery assumption once finite-sum observability is proved; it supplies no observability, mean exclusion or general geometry. Native advice is checking this exact step. X: no new accepted progress yet; a concrete conditional input is under scrutiny. Prior stage analytic achievements remain modest but real at their precise scope.

N's new bounded probe tests phase-to-exterior transfer rather than another Green/cosine identity. The source audit corrects the old unrooted index shorthand using C006's actual rooted proof. This correction preserves stronger old knowledge but is not a new contrary estimate. N: lack of new progress on the decisive original-pair contradiction so far; the new probe is untested. N25 is not submitted for paperwork.

General geometry, topology/SC, actual conormal/source rank and finite-annihilator consumers have no new established input. No credible route is abandoned and no human-closed construction reopened. Overall no new established decisive progress since the previous checkpoint. Research continues only within the authorized stage, with a content-based80min decision and possible early freeze, not a quota target.

## 6. Dangerous inferences

Actual interior analyticity on an open fluid set does not by itself prove a boundary Taylor/axis entrance or convergence of an independent formal seed. Supplied-data forward estimates are not inverse/containment results. A physical |m| block projection from a closed trace span need not itself satisfy the NONROTATING walls. Block invariance does not imply full rotation invariance. Properness and missing zero mode do not imply a short-arc lower bound. Bounds on single traces do not give a uniform bound on every finite sum. Auxiliary recovered angles in blocked regions are not physical values or source-free fields there.

All finite-q/old-source/nonresonant/later-kernel terms survive. Fixed-gap compensation is not a joint analytic norm. Same-state left preprocessing transforms the source and leaves the accepted right remainder unchanged. No automatic old S expansion is authorized on failure of the new probe. Exactly rotational true collars are already scoped C076 territory.

N amplitude positivity retains signed complex sources and a sign-changing cosine kernel. R may be empty. Component form nullity is not ambient operator nullity. Rooted phase gives2nu-1/2nu+1, whereas1/2/3 holds for the unrooted family only. Neither produces a uniform CB spectral cap. Connected walls do not erase nodal-complement loops. Far normalized phase need not reach a trapped component; crossing a regular zero sheet and crossing its critical vortex set are different operations.

Historical source revisions/denials, C020 radial scope, distinct C087REQ3/REQ4, unverified N25/WEB/C121, withdrawn Liu and4438 external-source supplement remain explicit. Acquired, retrieved, byte-bound, read and accepted are separate statuses. Exposed advice and old non-Pharos helper exceptions are not fresh final reviews. Publication/acceptance do not imply novelty or general coverage.

## 7. Smallest missing bridges

X current priority: establish a genuinely restrictive relationship for the full ACTUAL analytic kernel in original coordinates, together with the entire finite-sum short-arc lower bound and original-source separation (or a different fully proved sufficient physical consumer). The domain and actual physical entrance must be justified. MAIN01 suggests analytic recovery follows for the actual Helmholtz trace hull after observability; this is unverified and must be checked.

X retained conditional alternative: fixed positive radii/strip losses, every actual existing origin q and both signs, all cutoffs M and the FULL H' reconstruction must satisfy the complete signed-column bound. This remains open and is not the stage05 default. It would still need a useful actual-field relation and general-geometry transfer. Only a new executable input can justify renewed allocation.

N: from the same actual pair obtain a NEW independent condition contradicting accepted component periods or complete source/amplitude necessity. For the present probe, precisely identify a lawful phase/closed-form transfer through actual sheets and critical sets, and prove the extra topological/source condition on the actual CB geometry. Far-field phase information alone does not supply it. General CB needs both N and X exclusion; SC still additionally uses the actual C096 topology.

## 8. Current reasoning and finite-stage plan

X24 tests actual nonrotating coupling/entrance. Main checks the physical trace hull and global consumer while source-reading; sub16 advice scrutinizes the concrete MAIN01 functional argument. N26 tests original-pair phase transfer with all actual wall and nodal contributions. No native fact review is authorized in either round. Advice exposure is explicit, no duplicate author problem or helper child.

Next substantive beat06:50:44.866909UTC, then07:20:44.866909. At07:40:44.866909 record exactly what new actual information emerged, the next concrete inference and why continuation is more than an equivalent rewriting. Without a new executable input, early freeze is allowed. By09:20:44.866909 freeze the strongest mature whole object if any and prioritize targeted checking of supplied-input=>actual-kernel and local=>physical arrows. No ceremonial fragment/history reviews. No new long round after10:05:44.866909; reserve10:17:44.866909; ALL research/model review ends10:20:44.866909 regardless of proof, receipt or upload. No next stage.

## 9. Parked for the operator

No missing permission for this explicit finite authorization. Ops owns incremental fixed-branch publication/authenticated byte readback and independent native pause/scoped shutdown. Main owns mathematics, allocation and source scope. General target remains OPEN, never marked complete or blocked because the stage ends. Protected branches/C064/other projects, models and account stay unchanged. Any future stage needs a new human authorization.
