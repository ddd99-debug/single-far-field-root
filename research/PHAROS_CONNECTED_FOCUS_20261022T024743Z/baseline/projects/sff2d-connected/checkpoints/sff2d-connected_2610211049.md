# Source recovery and first physical-source probe — sff2d-connected
Timestamp: 2026-10-21 10:49 UTC
Trigger: major source/architecture recovery and first worker allocation; scheduled10:45:51 control beat performed10:46:33 UTC. Previous checkpoint: sff2d-connected_2610211021.md.

## 1. Fixed goal (verbatim PROBLEM.md)

# 用户已确认的固定二维目标 — 2026-10-21启动

以下原草案的数学陈述按用户本次指令冻结；其中起草时状态不再代表运行状态。授权及确认原话见materials/launch-20261021/USER_AUTHORIZATION.md。

# 二维连通光滑声软障碍：固定单平面波的完整复远场唯一性

状态：用户于 2026-10-21 确认几何与数据范围后整理的目标草案；尚未创建或启动二维 Pharos 项目。

固定任意给定的 \(k>0\) 和 \(d\in\mathbb S^1\)。二者在选取两障碍之前确定；唯一入射为系数严格等于一的同一个平面波
\[
p(x)=e^{ikd\cdot x}.
\]

每个可容许障碍 \(D\subset\mathbb R^2\) 为非空、有界、连通开集，具有光滑一侧嵌入的完整 \(C^\infty\) 边界；整个边界连通，完整外域
\[
G_D=\mathbb R^2\setminus\overline D
\]
连通。不另加凸性、星形性、解析边界、对称性、尺寸、频率或非共振条件。

令 \(U_D=p+s_D\) 为声软散射总场，满足
\[
(\Delta+k^2)U_D=0\quad\text{于 }G_D,\qquad
U_D|_{\partial D}=0,
\]
其中 \(s_D\) 满足二维 Sommerfeld 出射条件。固定二维远场约定
\[
F_D^{(2)}(\theta;d,k)
=\lim_{r\to\infty}\sqrt r\,e^{-ikr}s_D(r\theta),
\qquad \theta\in\mathbb S^1.
\]
改用文献中的非零固定归一化因子时，须明确记录换算；两障碍必须始终使用同一约定。

主目标：对上述任意一对障碍，
\[
F_{D_1}^{(2)}(\theta;d,k)=F_{D_2}^{(2)}(\theta;d,k)
\quad\forall\theta\in\mathbb S^1
\quad\Longrightarrow\quad D_1=D_2.
\]

以正向唯一性证明为主线；可以反检验候选引理，不能预先认定目标必真。若发现真实反例或矛盾，须如实报告完整构造和审查状态。

不得新增入射、频率、近场或 Cauchy 数据，不得使用目标中没有的入射角导数或完整 Green 核。不得用有限模态、局部或泛型结果代替一般目标。

三维历史材料不是二维事实。任何跨维数使用都须逐项重建二维基本解、辐射项、迹空间、法向约定、拓扑条件与依赖结论；不得把球面和三维多极公式逐字改成圆周公式。

完成标准：原量词下的完整证明及闭合依赖；局部引理或方法障碍只是研究进展，不等于主目标完成。

## 2. Verdict and global skeleton

UNPROVED. No native fact has yet been accepted; current searches returned an empty graph. Historical reconstruction and literature notes remain sources, not predecessors. The global obstacle remains an independent physical constraint excluding two legal material realizations of the same fixed-plane field, with full comparison domains and all spectral multiplicities retained.

The recovered historical skeleton is materially sharper than the first snapshot's incomplete map: R001 supplies full Jordan comparison cells (including hidden fluid) and separates strict nesting N2 from crossing X2; R013 supplies finitely many actual materials with fixed data, not at most one. The source-image condition in N2 and in each X2 cell remains unresolved. An independent general-N2 architecture M uses the same original source, same normalization surface S and original disk-cover measure mu; its historical partial theorem gives mu(Mixed)>0, while the needed actual-source boundary theorem mu(Mixed)=0 remains unpaid. None of these historical claims is native truth here yet.

No primary global route has earned selection. The first evidentiary task is a bounded physical-source discriminator W: whether full zero-weight pressure-matrix equality forces positive pressure difference at every positive finite weight. The second research role independently audits scattering-operator methods for one fixed plane-wave column. These do not replace the original target or claim that its remaining difficulty has become routine.

## 3. Key theorems — inherited, scope and expectations

### Established in this project's fact graph

None. No invented or imported three-dimensional fact_id is used.

### Historical carrying statements, not native facts

Exact proof/review commitments and evidence grades H2/H1/A are in literature/notes/history_r017_interfaces.md, not inferred from filenames or source counts.

1. **Full planar comparison geometry** (ledger L1–L2, historical R001, two scoped reconstructions). Let E be the unbounded common exterior. For a distinct equal-data pair, exposed intersection points on boundary(E) are finite and transverse; there are no exposed common arcs or tangencies. With Omega=R²\closure(E), Q_j=G_j\closure(E), no exposed intersections gives strict nesting; otherwise each Q_j is a finite union of simply connected Lipschitz Jordan cells whose actual fields have two independent real Dirichlet eigenphases. Hidden bounded common-fluid regions remain in Q1 intersect Q2 and their two fields are not identified. The opening checkpoint's prospective geometry gap is therefore restated as a **native implementation prerequisite already covered historically**, not a new mathematical research target.
2. **Full normal-image interface** (L3–L4). For strict nesting closure(D) subset Omega and A=Omega\closure(D), with complete real Dirichlet k²-kernel K_A, equal data is equivalent to the actual outer q_Omega belonging to the full complexified outer normal image. Normal trace map is injective, but this does not imply pointwise nonvanishing. When dim_R K_A=2, the endpoint is an entire-wall constant GL(2,R) match between actual real phases and a basis normal pair. Higher multiplicities use all modes. Still missing: physical exclusion of this match.
3. **Limited common-isometry exclusion** (L5, R017 H1). Under nesting and a common actual isometry reversing d, equal data forces at least four real annular phases, excluding the complete-rank-two subclass. No implication for arbitrary no-symmetry pairs, higher multiplicity, or X2. Retained from opening checkpoint at unchanged scope.
4. **Conditional winding and C4 exclusions** (L6–L7, H1). Complete rank-two/nonvanishing winding mismatch excludes its connected branch; a specified R016 C4 family is excluded by a missing excited character. Neither provides a general nonvanishing theorem or arbitrary-geometry exclusion. New whole-source normal-zero probe remains a possible later discriminator, not an active worker task.
5. **Finite actual isofield family** (L8, R013 MAIN002 §§2–7, H2). For each fixed complete F and original k,d,p, the admissible material fiber is finite. It has an inclusion-minimal member with a finite nodal-edge bound. The first unpaid arrow is finite -> singleton; two isolated members remain possible. A legal enclosing zero loop, if it exists, already satisfies complete source identities (independent §9), so repeating them is not an extra contradiction.
6. **Same-source positive mixed mass / monodromy** (L9–L10). R005's precise same irreducible branch, same connected normalization S and original disk-cover measure mu give positive mixed source-wall/true-exterior arrival mass under nested matching. R001 shows actual nonempty scatterers have nontrivial radial logarithmic monodromy tied to a negative far-field norm pairing. Neither yields zero mixed mass nor global zero-germ return under the radial deck. Physical Jordan winding (+1,-1) differs from radial(+1,+1).
7. **Complete physical response/finite-weight identities** (L11–L12; R017 P002/MAIN002 scoped H1). At matching, all finite positive weights give positive definite two-phase outer-minus-inner pressure. Arbitrary actual strict nesting gives eventual large-weight positivity at each direction. Actual translations and dilations retain source/trace compensation. MAIN003's new off-root remainder remains A-level. The opening expected finite-weight statement is retained as historical groundwork; no all-finite-weight redundancy or separator is established.

### Current precise expectations / missing statements

- W: C_W as in max's task: actual nested sources with P_Omega(0,a)=P_D(0,a) for every a imply (or do not imply) P_Omega(tau,a)-P_D(tau,a) positive definite for every tau>0,a. No equal-far-field assumption is allowed in this auxiliary test. Antecedent nonemptiness is itself to be justified; a zeroth-order force mismatch alone is not an answer.
- H/T: an actual-source incompatibility in the complete normal image of the annulus or at least one full comparison cell, without low-multiplicity or nonvanishing hypotheses.
- M: mu(Mixed)=0 on the exact same source/S/original mu as the historical positive-mass theorem, with all source-wall endpoints treated correctly.
- I: a new geometric/analytic mechanism forcing any second isolated fiber member into a historically forbidden structure.
- O: a published or newly framed constraint genuinely acting on the original distributional plane-wave direction, preserving resonant exceptional spaces and not assuming full measured operators.

No prospective theorem is presented as achieved.

## 4. Current complete route board

# Route board — sff2d-connected

Updated 2026-10-21 10:45 UTC. Fixed goal: PROBLEM.md. Current guidance read. No native fact has yet been accepted. Source findings and proposed mechanisms below are not facts. Opening SURVEY.md and history_r017_interfaces.md now exist. max screens W; sub2 investigates operator methods. No primary global proof route has yet earned selection.

## H — Historical actual-source interface (expert-directed continuity, 2026-10-21)

Status: untried in this project; source audit active. Mechanism: recover the full physical two-phase normal matching problem for strict nesting, preserving the complete real Dirichlet kernel at every multiplicity, then find a physical source constraint incompatible with a second wall. Origin: current guidance requires continuing from R017, not replaying earlier interfaces.

Frontier: identify an actual-source inequality or continuation input that rules out whole-wall matching for arbitrary smooth strictly nested obstacles at the original k,d. The standard GL(2,R) equivalence alone is not a useful new result. Historical R017 only excludes a common isometry reversing d in the complete rank-two subclass; arbitrary multiplicity and no-symmetry pairs survive.

History/allocation: zero worker rounds on H; sub1's audit completed at10:42 UTC with source ledger L1–L12. Complete source-image equivalence, outer zero-wall analyticity and conditional rank-two/winding results are historical, not new gaps. Grade: lack of new progress toward target. No standing worker allocation yet.

## T — Full planar comparison geometry and phase/nodal structure

Status: untried; interface audit active. Mechanism: exploit planar topology of both smooth Jordan boundaries and the actual common exterior field while accounting for hidden bounded fluid regions, contacts and crossings. Origin: R017 unresolved X2/X0 plus fixed planar problem; exact definitions to be recovered by sub1.

Frontier: a rigorous reduction covering every legal nonnested/touching pair to a usable comparison-domain obstruction, without assigning equality to fields in hidden components from Rellich alone. Potential phase/topological input remains speculative; no universal zero-period assumption permitted.

History/allocation: zero worker rounds. Completed sub1 audit confirms historical R001 H2 full decomposition: finite transverse exposed intersections and complete simply connected Lipschitz comparison cells with two independent eigenphases; hidden fluid is retained. Source ledger L1–L2 gives exact proofs/reviews. Do not rederive this as a new research gap. Grade: lack of new progress. X2/X0 still needs to exclude the actual source from at least one full cell's normal image.

## W — Finite-weight physical source separation

Status: screening by max, first probe; no standing primary allocation. Mechanism: retain R017 finite exponential-weight two-phase pressure identities and ask whether they contain independent actual-source information after the necessary zero-weight rows. Origin: R017 P002/MAIN003, sub1 audit, sharpened by main to avoid a mere force-mismatch example.

Frontier: supply a universal or structurally meaningful separating estimate on actual q_D,q_Omega that controls all trace/source terms. MAIN003 (3.6)–(3.7) retains T, J=Lambda_out T, T_s, cross terms and squares. At a hypothetical match the exact pressure difference is positive. At large weight the same sign is compatible with every strictly nested actual pair, so large-weight asymptotics alone do not separate.

Exact probe C_W: for distinct actual strictly nested D,Omega at the original k,d,p, suppose P_Omega(0,a)=P_D(0,a) as full symmetric two-phase matrices for every a. Does P_Omega(tau,a)-P_D(tau,a) remain positive definite for every tau>0,a? No equal-far-field assumption may be added. Prove it (or antecedent impossibility), give a rigorous actual-source countertest, or isolate the exact unpaid functional. A zeroth-order force difference alone does not answer it.

History/allocation: max assigned tasks/max_finite_weight_20261021.md and started10:44 UTC after sub1 naturally completed. Sole evidentiary worker; at most one in-flight verification. Any mathematically necessary computation uses pharos compute default tier only. Grade: lack of progress; task untested. A proof identifies redundancy under necessary rows; a countertest shows extra restrictions can be nonempty, neither automatically proves uniqueness. Give it real proof time; do not redirect at the next beat without evidence.

## M — Same-source complexification and logarithmic cover

Status: credible historical general-N2 architecture, open, no new worker probe. Origin: supplied R005 frozen C_CORNER_EXCLUSION_CANDIDATE_004_v2 and R001 radial monodromy, exact commits/reviews in history ledger L9–L10. Mechanism: the same original-source irreducible branch, same connected normalization S and original disk-cover measure mu have positive mixed source-wall/true-exterior arrival mass.

Frontier: derive mu(Mixed)=0 for that same source,S,mu from actual boundary control. Changing cover/measure, treating source-wall arrival as interior, or identifying physical Jordan winding (+1,-1) with radial deck winding (+1,+1) does not pay it. General X2 is not covered. Historical H2 is not a native predecessor. Allocation: main architecture review; next focused source review when a research role frees if no stronger input emerges. Grade: lack of new progress; scope recovered only. Retain beside real-source/spectral approaches.

## I — Finite isofield family and common-germ structure

Status: historical general partial result; continuation architecture unprobed. Origin: R013 MAIN002 §§2–7 with two scoped independent historical reconstructions, source ledger L8. Mechanism: finite exterior nodal graph and area cost per descending annulus give finitely many legal obstacles at a fixed complete far field; the common-germ result uniquely completes a directed germ within its scope.

Frontier: force a second isolated member to create a forbidden repeated germ or another forbidden structure. Finiteness and local injectivity permit two isolated members. Any legal enclosing zero loop, if present, already realizes the full source identities (R013§9); repeating them cannot exclude it. Allocation: main review only. Grade: lack of new progress, no ceremonial reproof.

## L — Positive supersolutions / spectral domain and reflection methods

Status: untried literature candidates, not selected routes. Origin: preliminary search leads include Ikehata arXiv:1912.05139 and Alessandrini–Rondi sound-soft polyhedral single-measurement uniqueness. Exact current versions and mechanisms are sub2's task.

Frontier: identify which essential hypothesis (size/nonoscillation, flat boundary, analyticity or another constraint) could be supplied from the actual smooth single-wave problem, rather than silently added to it. General smooth target has none of these extra assumptions. Each materially transferable method will become its own route/probe after reading.

History/allocation: zero worker rounds; sub2 reads primary papers, not merely abstracts. Broad theorem searches were weak/unrelated; fallback web found the positive-supersolution paper. Grade: lack of progress (untested; literature leads only). No claim of novelty or published full solution.

## O — Scattering-operator monotonicity / inside-outside duality

Status: untried, queued literature investigation; no worker allocation. Origin: public primary leads Albicker–Griesmaier, Inverse Problems 36 (2020) 085014; Kirsch–Lechleiter interior-eigenvalue duality. Mechanism to audit: whether operator order or resonance structure implies a physical restriction on one fixed plane-wave column. Exact proof has not yet been read; no source result is assumed.

Frontier: an actual theorem applying to the distributional incoming direction and retaining all resonant exceptional spaces, without replacing a single column by full measured operators. Equality of one column, standard unitarity, or finite kernel dimension alone is not yet a new bridge. History: broad theorem search weak, primary web leads found; sub2 completed the first literature assignment and was continued at 10:38 UTC on tasks/helper_operator_methods_next.md. Grade: lack of progress (untested). Its precise counterpressure question concerns whether any blanket angular-regularity claim survives multi-plane-wave nodal examples; these would test an auxiliary lemma, not construct an original-problem counterpair.

## A — Analytic zero walls and curved reflection

Status: source-screened candidate, no worker probe yet. Origin: HNS2013 Thm2.12, Savina1009.1262v1 Thm3.1, Rondi2310.05581v1 A.3(c); details in SURVEY.md. Mechanism: obtain actual zero-wall regularity, then seek a zero-wall-preserving continuation operation enabling an escape argument.

Frontier: first reconcile the proposed critical-zero analyticity strengthening with historical R002 (R017 already calls outer analyticity an inherited result). If it is already proved, do not reassign it as new research. The real reflection interface then retains Savina's nonlocal integral and requires a new constraint on the actual two-wall field; analyticity alone is insufficient. sub1 covers history; sub2's completed first source probe found the exact nonlocal remainder. Grade: lack of progress on matching, useful source clarification only. No discarded remainder, no new analytic-boundary hypothesis on the target.

## S — Positive supersolutions and full comparison-domain spectral control

Status: source-screened conditional tool; not a selected global route. Origin: Ikehata1912.05139v1 and Stefanov–Uhlmann2004. Mechanism: positive host transform or a comparison-volume bound excludes a nonzero Dirichlet field.

Frontier: justify full-component containment/zero traces and find an independent source of a positive supersolution or relevant geometric bound at arbitrary target k. Bounded-host positivity is itself a low-spectral condition; imposing it on the resonant annulus would rephrase the desired exclusion. sub2's first source probe complete; no worker yet. Grade: lack of progress on the central general resonance. Retain as a tool and do not silently impose smallness.

## Q — Real nodal division and phase transition control

Status: source-screened candidate, no worker probe yet. Origin: Logunov–Malinnikova1402.2888v2/1506.08041v3 and corrected nodal-domain ordering math/0601406v1. Mechanism: analytic division through critical nodes, if the full real-zero-set hypotheses hold, may control phase charts.

Frontier: specify actual numerator/denominator and prove complete local zero-set inclusion (equality for a nonvanishing quotient), plus global transition/period control. Sharing the physical wall or complex zeros does not suffice. sub2 read the division proof and returns no actual-source condition establishing those hypotheses. Grade: lack of progress toward target; no fresh worker allocation until such a precise condition is proposed.

## G — CGO/Carleman comparison geometry with the original field

Status: source-screened near-miss; no worker probe yet. Origin: Liimatainen–Lin–Ola2610.12206v1. Mechanism: compare obstacle-adapted harmonic weights, keeping full exterior traces. Published contradiction relies on a pair-dependent CGO input.

Frontier: obtain the needed outer weighted estimate for the original fixed-plane total field, without substituting specially selected measurements. Source probe found that the published polynomial bound depends on the chosen trace; no transfer is known. Finite-perimeter geometry remains a potential tool. Grade: lack of progress on the original source problem. This is not a proof that every finite-weight approach fails.

## F — Historical failed closures (kept visible; not newly declared dead)

Status: historical frozen, pending source audit; no allocation. R017 MAIN003 explicitly diagnoses (i) translation-rank closure: translated fields have shifted source sheets and nonzero fixed-wall traces, hence are outside the fixed Dirichlet kernel; (ii) frozen-source physical detuning: both actual source updates compensate; (iii) deleting weighted outgoing caps: those caps grow and cancelling common exteriors leaves annular bulk; (iv) certifying C001 solely from a far-from-zero floating decrease. These are narrow failures, not exhaustion of all source-sensitive methods.

Revisit condition: a precise new estimate controlling the previously omitted terms, or a fundamentally new physical bridge. No new native proof of these diagnoses yet. sub1 audits relevant history; main has read MAIN003 in full. Grade: lack of new progress; avoiding a repeat is operational discipline.

## C — Physical counterexample construction

Status: human-closed per current GUIDANCE §8. Earlier exact source: supplied Git commit3cef8efa54115b3bfcade59d865b98e7bcd4f0f9, prompts/PHAROS_CB_UNIQUENESS_20261010/TASK.md §0, quoted in history ledger§5. User asked to try proving the connected-boundary conjecture rather than seeking counterexamples; execution text closes fixed-family/new-radius/mode/donor/tube/near-root and counterexample-deliverable routes. Current two-dimensional guidance retains the conduct restriction, not old three-dimensional mathematics. Historical TERMINAL_DUAL_TRACK/C001 descent do not reopen it. Minimal logical countertests of candidate lemmas remain allowed. Reopening original physical construction requires the operator.

## Allocation decision and review clock

Current research actors: max on C_W and sub2 on operator methods. sub1 completed10:42 UTC and its role was promptly refilled by max. sub2 completed its first survey by10:38 and continued a distinct follow-up. Main has written SURVEY.md, recovered M/I, and removed already-paid geometry/analyticity from the list of new gaps. Other six workers remain registered but unstarted. Cap: two research actors, at most four model actors including main and a verifier; one in-flight verification, assigned to max only.

Control beat due10:45:51 UTC, performed10:46:33 after task/board edit: fixed problem and guidance reread; graph still empty; relevant GM and both completed helper outputs synthesized. max is running round1, task C_W just started and no completed report exists: explicitly continue, no reassignment. Other six registered workers remain intentionally unstarted under the two-role cap. sub2 is actively reading O primary sources, continue. Monitor API errors0, verifier8192 owned by this project, no infrastructure failure observed. Choice reviewed against M/I/T/H and local A/Q probes: W asks a still-unpaid actual-source question across multiplicities; the others remain visible, and already-paid geometry/analyticity are not re-proved as novelty. No new theorem or primary selection is claimed. Next control11:15:51 UTC; macro14:15:51 UTC unchanged. Event-driven checkpoint now records recovered M/I, completed survey/history, and first worker probe.

## 5. Progress since the opening snapshot and allocation judgement

Previous decisions and outputs:

- sub1 history audit completed after reading the exact supplied proofs and actual reviews. Its 163-line ledger restores full comparison-domain scope, finite fiber theorem, same-source complex-cover route, old/new normalization (including sqrt(rho) in the new far field under physical dilation), and exact human-closed provenance. This corrects our knowledge of what was already paid; it is not a new proof.
- sub2 opening survey completed: 11 principal texts including necessary corrigendum and earlier division paper, per-paper notes, explicit access gap for Gintides, 62-line digest, and version/search ledger. Main read decisive original passages for Ikehata, HNS and the new CGO preprint. No directly applicable global theorem or new physical constraint was found.
- The first snapshot's zero-wall analyticity question is already historical. It is not reissued. Broad source identity/positive-supersolution/quotient proposals lack their needed physical hypothesis; no standing allocation was granted merely because a formula exists.
- sub2's freed role was immediately refilled by a distinct O literature investigation in its same native home at10:38 UTC. sub1's freed role became max's first W evidentiary task at10:44 UTC. Exact prompt files are tasks/helper_operator_methods_next.md and tasks/max_finite_weight_20261021.md.

Grades under assessing-genuine-mathematical-progress: H,T,M,I,W,O,A,S,Q,G each have **lack of new mathematical progress** in this project; W is an untested probe, O ongoing, and the others are recovered architectures or screened tools. F contains preserved historical failed closures; C remains human-closed. Restoring R001/R013's genuine historical general progress does not count it again. R017's reverse-symmetry improvement was limited but real within its original scope and does not lower the unrestricted core difficulty. Project-wide: lack of new accepted progress; no claim of reduced global difficulty from increased source clarity.

Allocation alternatives considered: (i) re-proving outer analyticity/full cell geometry was rejected as a novelty task because history already covers it; (ii) common normal-zero in complete rank-two would test one winding assumption but misses arbitrary multiplicity; (iii) M deserves continued architectural attention but needs exact source-wall boundary input before a meaningful new worker task; (iv) W retains all multiplicities and original sources and had a concrete unresolved finite-parameter question, sharpened to avoid a trivial force mismatch; (v) O supplies independent literature pressure. Thus choose one bounded W worker plus one O helper, not a standing W monopoly. Neither route is guaranteed.

10:46 control decision: max running round1 with no completed report, continue unchanged; other six workers remain created under the two-role cap; sub2 continues O. No reassignment while a report is missing. Monitor API errors0; verifier owned on8192. No infrastructure excuse or mathematical blockage declared.

## 6. What is dangerous

All opening warnings persist:

- Only native fact_ids are reusable truth; H2/H1/A sources and GM plans are not facts. A reviewer cannot certify their own later addendum.
- Full rank-two is a special subcase, not the general annular problem. Open-arc Cauchy uniqueness does not imply nonzero normal vector at every point.
- Rellich equality is initially in E. Full hidden-fluid regions must be retained; neither their two fields nor hidden-wall zero traces may be identified without proof.
- Translation shifts source sheets and wall traces; physical scaling updates both densities; a derivative at a root does not exclude the root.
- Exponentially weighted outgoing caps do not vanish. Cancelling common exteriors also cancels their bulk and leaves annular energy.
- Finite pressure tests are not known redundant merely because large weights are compatible. Conversely a negative zero-weight force difference is too weak to answer the current conditioned probe.
- Full source identities are automatic once a genuine enclosing zero wall exists. Reformulations and finite fibers do not prove no second wall.
- Curved reflection keeps Savina's nonlocal integral; local continuation does not preserve another zero wall. HNS requires nowhere-analytic boundaries. Real nodal division requires full interior zero-set inclusion, not common wall zeros. The new CGO preprint chooses input after the pair and retains a crucial outer trace bound.
- The AR nodal-domain ordering requires math/0601406 corrigendum even with original v2. Gintides access-challenge HTML is not a read paper.
- The same-source logarithmic route cannot change S or mu, treat source-wall endpoints as interior, or substitute real Jordan winding for radial deck winding.
- New F=c_k F_old at fixed k, c_k=exp(i*pi/4)/sqrt(8*pi*k); new physical scaling includes sqrt(rho). Any norm/energy constant must be converted.
- Numerical descent, finite modes, generic/local/symmetric results, or a smaller proof count do not close the target. No physical counterexample/near-root construction, C158 duplication, other-project access, outward publication, model/account change is authorized.

## 7. Missing bridges ready for work or further framing

Active max C_W is fully specified in TASK.md, including current actual sources, complete symmetric matrices, zero-weight antecedent, positive finite weights, proof/countertest/open-functional outcomes, exclusions and sole verification slot. It does not assume equal far fields, which would make the test circular.

O source investigation must return exact theorem spaces/quantifiers and whether a restriction survives distributional plane-wave input and resonant exceptions. Blanket kernel smoothness is under counterpressure from possible multi-plane standing-wave zero curves; no such countertest is treated as proved yet.

M next review question: on R005's exact original S/mu, identify the local source-wall boundary behavior a zero-mass proof would need and whether any existing complex-analytic boundary theorem can supply it without replacing the physical source. This is not yet a worker theorem task.

H/T/I still need an original-field constraint that is stronger than the recovered equivalent interfaces and finite candidate structure. No unjustified step from finite to one, or from simple spectrum to general multiplicity, is proposed.

## 8. Current thinking and next four hours

The important source-recovery correction is that general topology and finite candidates already exist historically. A plausible future proof must do more than repackage them. M remains a materially different complex-analytic attack; W and O test actual-source/spectral inputs. Give max time for genuine analysis, assess its first completed report and verified submissions rather than output volume, and keep the helper lane replenished with the next meaningful source question.

Main will read decisive carrying parts only when a route needs them; long audits remain helper tasks. Current W outcome could justify sharpening toward a universal separator or shelving the pressure family with precise scope. A bare arbitrary-pair force mismatch would not justify expansion. O may quickly expose an unavailable-data or nonregularity assumption; that still helps prevent a false primary commitment. No route is marked dead on that basis without the abandonment criteria.

Persistent Goal thread01a15df5-877c-7f63-bc37-e4d60699fa36 remains active. UTC anchor10:15:51. Scheduled beat due10:45:51 performed10:46:33 after safe tool completion; next11:15:51. Four-hour macro remains14:15:51; this event checkpoint does not reset it. No fixed research deadline. Only max may submit, one candidate at a time; with main, max, sub2 and an active verifier at most four model roles. No numerical computation has been run in this session.

## 9. Parked for the operator

None. All current work is authorized. Exact historical closure source is ledger§5, carried by current GUIDANCE§8; no reopening or outward publication is requested. Original target still open, continued work required, Goal not complete.
