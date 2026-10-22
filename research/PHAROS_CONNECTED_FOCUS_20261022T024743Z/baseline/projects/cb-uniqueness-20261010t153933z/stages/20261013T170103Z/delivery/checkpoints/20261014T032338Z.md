# Stage11 mathematical checkpoint

Timestamp: 2026-10-14T03:23:38.649800+00:00
Trigger: one substantive same-stage recovery/macro catch-up, not a restarted authorization. The missed21:01,23:01,01:01,03:01 audits were not performed; this record does not backfill them. Original hardstop2026-10-14T05:01:03.796838UTC.

## 1. Header and fixed goal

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


## 2. Verdict and global architecture

GENERAL CB is not proved. N, unrestricted X and SC remain separately OPEN. The missing ingredient is an actual original-source/geometry restriction excluding the two independent real phases in every remaining N/X branch. The architecture remains original equal complex far fields -> actual common field and precise historical C044 N/X division -> complete N and every X exclusion -> equality of original domains. C044 is a fully read historical carrying proof, not automatically a current native fact. A new scoped branch theorem does not exhaust the global division.

The strongest new complete candidate is A05's entire D0/P-nonzero exclusion, currently in its sole native review. Its full second-period collapse is materially stronger than a matrix definition or degree reduction. If accepted, it removes the nonsymmetric nonzero-P multiple-origin issue at its exact nowhere-zero-twist closed orthogonal scope. P identically zero, all other X geometries and general N still require independent arguments. B's full Q3 pole structure and N's complete distorted-source transfer clarify the remaining interfaces but do not close them.

## 3. Key theorems — inherited, established, expected

There are35 accepted graph facts: the unchanged32 entry facts and three Stage11 additions. Fresh recovery fact_get S/P/predecessors for all three Stage11 facts match prior main bindings exactly. Acceptance is the correctness gate for the stated objects, not novelty or general coverage.

**Actual phase entrance and full orthogonal rows, established at their printed scope.** e134fee5ad2d6fa8 and2c98210dc59fde04 supply exposed common one-sided jets, finite full boundary order of nonzero constant real phases and the actual two-phase independence. 5c672a0e2a039ba2 supplies the complete first forced row and nowhere-zero-twist periodic obstruction. 49bf9327e2f93d1d, directly based on5c, supplies the full second row on D0, old-constant invariance and its degree<=8 polynomial. No auxiliary formal solution is asserted to be physically realized.

**A complete formal classification, established.** aa913544e84338bb proves the propagated third row and all-degree formal kernel J_form≅ker M on nonzero P, with conditional nullity<=1 exclusion. It does not itself prove adequate rank or P-zero rigidity. Source d8716724bcdb1131 and full241487-byte verifier log are independently bound. The prior checkpoint's pending label was a disclosed terminal-filename error, corrected separately; no fact was resubmitted.

**Finite-order twist-zero restrictions, established.** 352e15c5acb74e86 gives exact order/parity/rational entrance and the whole Q=1 successor residue pair, retaining divisibility and flatness limits. Source4edfde110f063d16 and full267583-byte log bind. Other odd denominators and simultaneous-flat zero sets are not thereby excluded.

**One full Q3 finite-jet original-pair exclusion, established.** 2978768bbff6e4fe evaluates the ENTIRE delayed source
C_n=S/(P kappa0²)[-6D5+18k²xi/((n+1)(n+7))]
and transfers it through exact jet orderP+13. Under its printed S!=0 and (xi,D5)!=(0,0), the two actual origins are impossible. All preceding forced states and low origins are included. Source66d218bbbd5f0e5e and full322233-byte log bind. This exact finite-jet condition is not an open perturbation theorem or general Q3 coverage.

**Nested original-source tools, established only at their precise scopes.** ccec61f8b1a236b2 and9777c4cd61c4e2fd supply actual real-control/adjoint and analytic-source/radiation interfaces; 2abf707933a28273 keeps the matching source zero mode in the full operator framework. 4cd51a75ed22d09d already contains the mean-momentum identity. a47c11bc04d476f2 supplies the complete amplitude/nodal/wall measure at its hypotheses; edce6d1507222d53 supplies the complete one-obstacle current/force identity. No one of these proves a reverse whole-source bound. The cap/rim, modulation, current and source-cost facts in the preserved baseline remain tools and method limits, not general uniqueness.

**Other inherited tools/limits.** 24e75b775030b033 rules out the old all-finite-sum short-arc lower bound in its exact model. 4438cebb4584682f is an abstract classification with no paid physical transfer; its precise standard external-theorem source audit remains required if it is used in a final chain. b94bf5a4f5a56f58 supplies actual common-rigid-symmetry consequences only when that symmetry exists. 9f9202935386ed39 and f240adcc527d81d1 retain their third-angle/planar restrictions. The source-derived C096 SC-to-CB topology must use pi1, not merely H1.

**Expected objects, not established.** A05's complete period-collapse exclusion is under review. Its P-zero pole/current test retains a signed fifth-wall sum and primitive pairing. A03's complete actual common-input classification and two-input logical angular test remain unverified, though their formal predecessor is now accepted. B's separate complete cubic14-jet candidate has a full proof but no native acceptance; its general-Q3 smaller denominator/pole proof remains developing. N04's whole shell/adjoint-kernel isomorphism had favorable exposed nonauthor advice but no native review; N05 rederives the needed interface in its whole phase/load proof and does not inherit advice as truth. N02's proposed zero-radiation implication remains unpaid; its quotient/spectral tests were superseded as implementations by exact source calculations, not proved or silently forgotten. GENERAL N/X/CB/SC remain the expected target theorems with the central source/geometry arrows unpaid.

## 4. Complete live route board

# Stage11 live route board — same-stage recovery 2026-10-14

General N/X/CB/SC remain OPEN.35 accepted facts; sole A05 native review pending. Original ALLSTOP05:01:03.796838UTC unchanged. Expert A/B/N remain primary; full decisions and evidence follow.

## A — priority complete branch review, then actual P-zero source

Accepted aa913544e84338bb carries the whole formal classification only. A04/A05 has gone further: full signed Green pairing and high-coefficient total derivatives yield F(n)=C0+Cminus/((n+1)(n+5)). Two distinct actual positive even zeros would force F identically zero. This excludes the whole D0/P-nonzero branch if accepted, rather than assuming generic rank. Fresh exposed nonauthor sub42 has completed its full reconstruction. It found a k normalization error only in the separate source companion, corrected transparently in A05. Main has read the full correction and independently bound the assembled source/payload. One native whole review is actually inflight from03:17:25UTC. No acceptance yet.

P-zero still retains the complete signed fifth-wall sum, primitive pairing and negative complementary-wall current. A05's continuing question uses the two actual transported columns to test a correlated source relation; it does not add another formal degree as its endpoint. Alternatives considered: return to abstract angular identities (already realizes the two-input algebra and gives no third input); repeat high-coefficient squares (actual coefficients are total derivatives); broaden to unchecked all-X (unjustified). Keep A primary. Grade: modest but real established progress; potentially substantial new scoped branch reduction pending the sole native review. The new assignment has no general proof result yet.

## B — retain arbitrary-Q3 structure and actual coefficient consumer

Accepted352e15c5acb74e86 and2978768bbff6e4fe give exact finite-order/Q1 and one finite-jet Q3 exclusion. The complete nonlinear cubic14-jet candidate remains unaccepted, not repeated for a fact count. B04 now proves a developing smaller denominator through full two-state elimination and moving-wall Green current: C(n)=P(lambda)+C9/(lambda-9)+C1/(lambda-1), lambda=(n+4)^2. The polynomial part's positive-degree cancellation is not proved. Even constancy leaves a genuine source-correlation gap.

MAIN19 supplies its exact actual-origin consumer: for two distinct allowed roots, either every coefficient vanishes or C9*C1<0 and 1<-C1/C9<=1001/729. This is a necessary constraint conditional on the constant polynomial part, never an assumption or a new physical source. B resumes the same interrupted full-source calculation, targeting these complete correlated residues. No additional model checker or submission. Grade: modest real structural progress; arbitrary Q3 and general X remain open. A full coefficient/source estimate is more useful than another reference family, so do not redirect to sample optimization.

## N — full transfer paid, phase-specific restriction still unpaid

The complete N04 shell/source interface and N05 full functional transfer are unaccepted whole manuscripts. N05 now pays q=P†r+aK†F, B*r=aDF, TD F=-S_-*A_F, h_+=-J Mhat_- D F, preserving every wall and real-frequency kernel. It identifies the exact source-domain issue: phase modes have full H^-1 norm of order1/|m| while both boundary images are O(m^-2); radial volume forcings have exactly zero images while converging to a nonzero complete wall measure. Positive angular or radial Gram does not become physical-source coercivity.

The canonical separator still has Fsep(p)=delta_A²>0 but Fsep(s)=-delta_A². Its complete outgoing identity is delta_A²=<t_Fsep,p>+i alpha(A_Fsep,F_far). The imaginary radiation sign controls a different quadratic quantity. The explicit fixed-collar logical test shows compatible loads can have zero D image and positive free-plane pairing. It does not satisfy the separator's extra phase-specific constraints and is not a physical counterpair.

Decision: resume N's same source question but use the untouched phase-fiber annihilation Fsep(T_phase)=0 against the complete nonradiating/inner-source equation. Repeating arbitrary compatible-load or positive-inverse identities is not progress. Grade: modest real interface/method-limit understanding, lack of progress on the central GENERAL N contradiction. The protected first-six-hour seat elapsed during downtime; nevertheless one N author remains justified because this precise additional information has not been consumed, and general CB still requires N. No new native review allocated to N.


## Retained secondary and parked mechanisms

| Route and origin | Inherited paid mechanism / current barrier | Status and revisit input |
|---|---|---|
| Other rational angles, expert X | Accepted9f920/f240 only at their exact third-angle/planar hypotheses; old B1 is unverified | Secondary within B's wider portfolio; switch only after a concrete all-source nonplanar or new-angle probe is framed |
| N abstract angular generator/atom test, expert |4438cebb4584682f classifies the abstract positive functional; physical boundedness/transfer unproved | Parked until an actual same-e estimate pays those hypotheses; external-source audit still required if used in final chain |
| Common rigid symmetry, classical covariance |b94bf5a4f5a56f58 gives exact orbit/representation exclusions | Scoped complete; revisit for an actual geometry implication, not more sector examples |
| Full-operator monotonicity, Albicker–Griesmaier / Xu–Zhang–Zhang |2abf707933a28273 preserves the matching source in the zero-mode defect | Parked absent a new source-sensitive spectral restriction; strict-coercivity projection cannot preserve the given plane |
| Inside–outside spectral duality, Eckmann–Pillet | Earlier source reading is2D/single obstacle/L2 angular | Parked pending exact relative distributional-plane transfer |
| N phase/load positive gaps and full conormal | Source14 N37 and earlier accepted method results retain a nonzero complete source | Available to N, not a second source residual by naming; need a proved map between the two spaces |
| Complete cap/filled-domain/full-source budgets | Accepted cap/rim, modulation and source-cost facts retain resonance/current/compensation | Parked until an independent opposite full-source estimate; no far-cutoff replay |
| N scalar sign / second-eigenvalue / capacity | C029/Ikehata and C043 need actual spectral or geometric inputs | Parked; do not substitute a reference ball or invent a same-data deformation |
| Whole Green rank and localization | C054 local/open-fluid rank does not give full-wall rank; C125 localization has fixed positive commutator cost | Revisit only for a concrete actual trace or gluing estimate |
| X Cauchy/analytic continuation | Physical uniqueness of an already existing field is not a bounded arbitrary-input inverse | Parked until exact actual trace class and radius/loss are proved |
| Curved nodal escape/reflection | Alessandrini–Rondi flat reflection and Savina planar analytic transfer do not cover general smooth3D walls | Parked pending lawful smooth curved-wall mechanism |
| Nodal quotient / nowhere-analytic subclass | Logunov–Malinnikova requires common ambient nodal equality; analytic-extension obstructions cover only stated subclasses | Parked until those hypotheses follow for actual walls |
| Hidden finite-perimeter aggregation | Earlier literature is2D/pair-dependent; hidden fluid not automatically connected | Parked pending correct original own-fluid/full-source gluing |
| SC topology | C096 actual pi1=0 implication, not H1=0 substitution | Use only after a carrying general CB theorem; SC does not replace CB |

All historical versions and detailed probe history remain in the dated root ROUTES and prior checkpoints. C020 radial-ball scope, separate C087 REQ3/REQ4 packets, revised C088/C095, C111 approval denial and unaccepted C121/WEB labels remain binding source cautions.

## Human-closed and precise retired inferences

Physical counterpair construction, new roots/radii/modes/donors, material-tube repairs and fixed-family optimization remain human-closed under PROBLEM.md UNIQUENESS_ONLY. No idle slot reopens them. Retired method claims include automatic zero-mode-removing source transfer, arbitrary-input analytic inverse, unrestricted finite-sum short-arc lower bounds in the accepted24e75 model, and propagation of real boundary phase into a collar (actual translation test0432). New N01 support-only characteristic growth lower bound is refuted as an auxiliary inference; the whole N route is not.


## 5. Progress against the previous checkpoint, graded

The previous immutable checkpoint is20261013T190625Z. Its decisions were to complete the A formal review, pursue B's whole Q3 and general comparison, and change N to actual incoming/outgoing source structure. A02 had actually already passed native review; the later exact binding corrected that snapshot's status without altering its mathematics. B03 subsequently passed its whole native review. N paid a complete kernel correspondence and then a real phase-load/source map, but no contradiction.

A moved from the conditional finite formal kernel and a possible rank-deficient physical image to the candidate F(n)=C0+Cminus/((n+1)(n+5)). Its full signed Green identity, high wall/bulk cancellation and exact actual two-root consumer survived fresh exposed reconstruction, with one separate source normalization corrected. This is potentially substantial scoped reduction, pending native acceptance. At established GENERAL-CB level the grade remains modest but real progress; no general source closure has appeared. The P-zero current retains its entire negative complementary wall, so it does not furnish the next exclusion.

B moved from a scoped accepted finite-order residue and unverified reference Q3 to accepted2978768bbff6e4fe, a separate full nonlinear cubic exclusion candidate, and explicit cancellation of repeated/even parameter poles in the developing arbitrary-Q3 load. The exact two forced inverses remain. The next polynomial-part and residue-correlation questions are concrete and smaller than the former many-coefficient test, but still unproved. Grade: modest but real progress; the general geometry-to-source sign is not paid.

N now identifies D and K† on the correct full load domain and computes the physical outgoing response, not just an operator name. It proves in its unaccepted manuscript that positive angular Gram can coexist with O(m^-2) boundary images of O(m^-1) full loads, and that the full radial forcing images vanish exactly while a nonzero complete wall measure remains. The canonical positive free-plane separator is compensated by its actual scattered pairing. These are useful, precise method limitations; the general N contradiction has not advanced. Grade: modest real source-interface understanding, lack of progress on the decisive N exclusion. The next phase-specific covariance test is untested, not counted as an achieved result.

Main personally derived the full phase-load adjoint and outgoing radiation interpretation, the A two-term actual consumer, the B two-pole ratio requirement, and the new phase-covariance equation. These remain unverified advice with overlaps disclosed. Overall: modest but real progress toward the fixed general target, with a potentially stronger complete scoped A theorem now under review. No activity, fact count or recovered process is counted as mathematical success.

## 6. Dangerous inferences

Do not promote a native scoped theorem into general CB, infer novelty from acceptance, or omit the full carrying proof. A's negative even Laurent column is a mathematical test; its odd pole n=-1 is algebraic only. Coefficients at n=infinity are not Taylor coefficients at zero. The correct source companion is -k²Fgap when Fgap=k/(16pi²) integral[1-(d·omega)²]|F|². The correction is real for arbitrary fixed k and must stay in all embedded versions.

Do not count non-root formal rows as new geometric obstructions when they solve earlier constants. P-zero is not ruled out by a zero polynomial. In B, a smaller rational span may still have two admissible roots; finite-jet equality is not arbitrary perturbative control, and a reference coefficient does not force the general source sign. The full moving-wall Green primitive differs from a periodic cancellation and must be proved on the local Laurent domain.

N's phase-space norm and full source norm are different. The full-space extension includes actual wall action and cannot be replaced by an interior H^-1 representative. Positive inverse, angular Gram or imaginary radiation sign does not sign the complete real inner-return/cross-radiation expression. The distorted adjoint gives -U, not -p. The source separator annihilates phase-only pullbacks, not their product with rho; its actual covariance remains. A phase-only spatial test h(theta) need not be H1 near zeros. An auxiliary fixed-collar compatible load is not a physical counterpair or a canonical separator.

Keep all original own-fluid domains, both q/r, full resonant kernels, unit incidence and fixed k,d. No hidden-fluid equality, second bare plane, automatic far-field commutation or arbitrary-input inverse is available. Historical C020 radial scope; separate C087REQ3/REQ4; C088/C095 revisions; C111 approval denial; unaccepted C121/WEB status remain. Material connectedness does not justify every proposed fluid connectivity. No source from another project is imported.

## 7. Smallest current missing bridges

A: complete the exact whole native check of A05. On the surviving P-zero geometry, derive a new relation from the two ACTUAL transported columns and their original sources that controls the signed fifth-wall/primitive expression, retaining all complementary-wall current. A sign cannot be inferred from a periodic derivative or imposed on independently chosen jets.

B: for the complete Q3 load with both unique inverses, prove or correct cancellation of the positive-degree part in C(n)=P(lambda)+C9/(lambda-9)+C1/(lambda-1). Then derive an actual correlation of C9,C1 incompatible with two origins; conditional on constant P, MAIN19 shows the necessary opposite-sign ratio1<-C1/C9<=1001/729. Neither this ratio nor its failure is assumed. Other odd Q, flat/accumulating zeros and other rational angles still need their own full-source mechanisms.

N: use Fsep=psi w_phase and conditional phase annihilation to constrain the SAME complete expression Re[<t_Fsep,p>+i alpha(A_Fsep,F_far)]=delta_A². N05 has computed that full expression and shown why arbitrary compatible loads and radial/high-mode positive correlations do not reverse it. MAIN20 yields -(b+b'')=c on the odd phase sector, c=a Cov(rho,psi|theta), with resonant±1 and transverse response retained. The missing physical restriction concerns this actual covariance/response, not the definition of D.

Global: verify the carrying original-pair N/X entrance and exhaust all resulting classes with correct own-fluid/source hypotheses, then perform a fresh whole-chain nonauthor reconstruction before a GENERAL CB claim. SC needs the actual topological implication and does not replace CB.

## 8. Current reasoning and bounded continuation

The full two-term A mechanism is the strongest complete new object because it couples a global Green symmetry to the complete high-coefficient cancellation and a physical two-origin consumer. It deserves the sole native review now. If it fails, retain the exact objection and complete body; do not repeat a submission without a separately justified bounded allocation. If it passes, move only its exact nonzero-P branch to established and keep P-zero open.

B's complete pole pair is now a sharper target than a long list of high-sign assumptions. The actual discrete-origin ratio gives a concrete consumer for a future correlated-residue estimate. N's entire map is explicit enough to identify which extra property of its canonical separator is still unused; the phase-covariance test avoids the false replacement of a total field by its incident plane. Main continues these comparisons while the authors work. An author return is evaluated on its actual complete result, not its liveness.

The remaining authorization ends at05:01:03.796838UTC; there is no fresh twelve-hour period. No new long reviewer after03:31UTC. Current A/B/N assignments continue with zero calls for B/N and exactly one allocated A call. A complete stop-ready packet is maintained before04:31, with final scope/checkpoint updates for actual results only. The next short control is03:31, then04:01/04:31, anchored to original T0. No theorem, review or upload delays shutdown.

## 9. Operator decisions and archival boundary

No further permission is needed for this same-stage continuation. No deviation from UNIQUENESS_ONLY, protected sources, models/account or physical inputs is proposed. Ops owns publication and the independent absolute stop; the present mathematical snapshot is not a readiness condition for ending or extending research. Old evidence and the historical Goal UUID/counter incident remain preserved; recovery did not create another Goal or restore elapsed time. The provider/host interruption is recorded separately, not represented as a mathematical rejection or a performed audit.

Only actual publication receipts support remote claims. The latest observed payload before this snapshot is648f2cb47754aa8eae921e2830a1eeb140bd5f55 at progress_20261014T031746Z,17 paths read back, receipt e338ae1a8c6fba5951134b59217e5a325a36df5c. This newly composed checkpoint is not yet claimed remote. Pending reviews remain pending at cutoff, and postdeadline archival is mechanical only. No automatic next stage is authorized.
