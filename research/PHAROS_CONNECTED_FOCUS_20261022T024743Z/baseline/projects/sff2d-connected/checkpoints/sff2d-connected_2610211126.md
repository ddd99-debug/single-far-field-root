# Trusted historical mechanisms and continuing planar probes — sff2d-connected
Timestamp: 2026-10-21 11:26 UTC
Trigger: operator11:18UTC instruction on preserving high-confidence historical results and positive C093–C095 mechanism reuse. This is an event strategy audit; the anchored macro deadline remains14:15:51 UTC.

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

UNPROVED. The first native fact is f6548348a72fbee7, a complete stress/source identity for a bounded auxiliary question. No source exclusion, C_W decision, or uniqueness theorem follows yet. The central missing input remains an independent restriction from the actual preselected coefficient-one plane wave which forbids a second full material zero wall, with every comparison cell and all eigenvalue multiplicities retained.

The high-confidence historically reviewed skeleton is: R001 supplies full Jordan comparison geometry, including hidden fluid; strictly nested pairs require the actual source to lie in a complete annular normal image, while crossing pairs produce complete comparison cells with two real eigenphases. R013 supplies a finite actual isofield fiber, not a singleton. These are research baselines, not conclusions to discard or re-prove merely because they are not registered here. W probes independent restrictions in finite exponential-weight pressure after its exact zero-weight rows. M uses the same source, normalization surface and original disk-cover measure; its positive Mixed-mass theorem is established historically, while the needed zero-mass theorem remains open. Only an actual new proof invocation triggers its necessary native dependency gate.

M's finite endpoint trace/composition interface is already historically paid. Its real obstruction is nonlocal two-phase source incompatibility, plus original-measure integrability if an integral proof is attempted. Ordinary Cauchy jumps or Privalov uniqueness cannot be reissued as if they paid that obstruction. P currently examines a distinct real-plane current/phase mechanism. The operator's new instruction places C093–C095 positive mechanism extraction first at the next naturally free helper role. Its reviewed three-dimensional local-input inverse, finite original-plane illumination and joint self-consistency are concrete architectural resources and countertest benchmarks, not simply an out-of-scope label. No primary global route is selected.

## 3. Key theorems, historical inputs and expected statements

### Native established result

**Exact pressure reduction, fact f6548348a72fbee7, no predecessors.** Main fetched its full statement and proof. Fix the original k,d,p and an actual strictly nested pair cl(D) subset Omega. Write q_j=partial_nu U_j, Q_j=(Re q_j,Im q_j)^T, c_k=exp(i*pi/4)/sqrt(8*pi*k), M_j=int_(S1)(d-theta)|F_j(theta)|^2 dtheta. Let P_j(tau,a)=int_(boundary j)exp(2tau a.x)(a.nu_j)Q_j Q_j^T ds, and chi(B)=B11-B22+2iB12 for symmetric real B. Then

- tr P_j(0,a)=-2k^2 a.M_j and chi P_j(0,a)=-2ik(a.d)F_j(-d)/c_k. Thus all zero-weight matrices match exactly when the complex backscatter values and two real momentum components match. No claim of existence or impossibility of such nested pairs is included.
- On A=Omega minus cl(D), set H=(Re U_D,Im U_D)^T; on Sigma=boundary Omega set T=H, N=partial_nu H, Q=Q_Omega, S=partial_s T, xi=a.x, alpha=a.nu, beta=a.ell. Put S_a=2H_a H_a^T-sum_m H_m H_m^T+k^2 HH^T and E_a=alpha(NN^T-QQ^T-SS^T+k^2TT^T)+beta(NS^T+SN^T). Then DeltaP=2tau int_A exp(2tau xi)S_a-int_Sigma exp(2tau xi)E_a. All actual response and cross terms remain.
- Under zero-weight matching, DeltaP=2tau K(a)+O(tau^2), where K is the difference of first spatial pressure moments, equivalently int_A S_a-int_Sigma xi E_a. All-positive-weight positive definiteness requires tr K>=|chi K|; strict reversal gives a negative real phase for every sufficiently small positive weight. Strict forward inequality gives small-weight positivity only.
- The stronger full zero trace T=0 gives DeltaP=4tau int_A partial_a(exp(tau xi)H)partial_a(exp(tau xi)H)^T, strictly positive definite. The four zero-weight equalities do not establish T=0 or the sign of K.

This result formalizes an exact auxiliary discriminator; it has not crossed the historical source-compensation obstacle.

### Historical carrying statements retained from the previous snapshot

All evidence grades below refer to actual supplied historical reconstructions. Complete reviewed results are high-confidence research baselines; absence of a current project fact_id is not mathematical doubt. Exact commits, files, hashes and scopes: literature/notes/history_r017_interfaces.md; refined M audit: literature/notes/m_boundary_control_audit.md. Specific proof use may require a necessary native gate, not wholesale re-verification.

1. **Full planar comparison geometry, R001 H2.** With E the unbounded common exterior, equal data identifies fields only in E. Exposed wall intersections are finite and transverse, with no exposed tangency/common arc. No exposed intersection gives strict nesting. Otherwise Q_j=G_j minus cl(E) are finite unions of simply connected Lipschitz Jordan cells; each actual field has two independent real Dirichlet eigenphases there. Hidden bounded common fluid remains in Q1 intersect Q2, and its two fields are not identified. This is paid historical geometry, not a new research gap.
2. **Complete normal-image interface.** In a strictly nested annulus A, matching is equivalent to the actual outer source belonging to the complexification of the complete real Dirichlet-kernel normal image. The normal map is injective by open-arc Cauchy uniqueness, not pointwise nonzero. Only when the complete real kernel dimension is two does an entire-wall constant GL(2,R) relation apply; higher multiplicity keeps the full coefficient matrix. Actual-source exclusion remains missing.
3. **Common reversing-isometry exclusion, R017 H1.** With a common actual isometry sending d to -d, a matching nested pair needs at least four real annular phases. This excludes the complete-rank-two subclass only, not arbitrary multiplicity, no-symmetry pairs or crossing geometry.
4. **Conditional winding/C4 exclusions.** Full rank-two plus nonvanishing hypotheses give winding exclusions on the stated connected branch; a specified R016 C4 family is excluded by a missing excited character. No general normal nonvanishing or arbitrary-shape consequence follows.
5. **Finite actual isofield fiber, R013 MAIN002 sections2-7 H2.** At fixed complete F and original k,d,p, the set of legal materials is finite, has an inclusion-minimal member, and is controlled by a finite nodal-edge bound and area cost for descending annuli. Finite does not imply singleton. Its separate section9 says a legal enclosing zero loop already realizes full source identities; those identities cannot be counted again as an independent contradiction.
6. **Same-source positive Mixed mass and monodromy, refined source scope.** R005 H2 uses the actual inner source q, the irreducible determinant branch selected by the physical outer-wall germ, its connected normalization S, canonical log lift R, and original universal-cover angular pushforward mu. Under matching, mu(Mixed)>0. H2 already pays complete finite endpoint one-sided source traces, true sheet retention, and source marginal domination by harmonic measure; same-branch regular mixed collar has H1 support. The first missing arrow is full nonlocal two-phase mixed-source incompatibility, not finite trace existence. R001 radial monodromy is nonzero and tied to a negative far-field norm pairing; physical Jordan winding(+1,-1) differs from radial(+1,+1). No zero-mass theorem or global zero-germ return follows.
7. **Physical transformations and weighted identities, R017 scoped H1/A.** Matching gives positive finite-weight pressure; every actual strictly nested pair has eventual large-weight positivity. Translation shifts source sheets and leaves the fixed zero-trace kernel; physical scaling updates both sources. MAIN003's new off-root remainder had only author status, while the precise matrix stress identity above now has native proof. No all-weight redundancy or universal separator has been established.

8. **Finite separated original-plane physical counterpair and positive mechanism, three-dimensional C093–C095.** For already fixed k,d and coefficient-one p in R3, the historical construction gives distinct finite materials D1=A union C, D2=B union C with identical complete complex far field and connected own exteriors, where central A,B are nested analytic ball-like components and C is one common finite positively separated family of solid tori. It extends the full double-wall inverse to every small LOCAL analytic axisymmetric X_L input, realizes local illumination through actual finite-torus response to the original p while retaining feedback from the genuine outgoing w, and solves full input self-consistency jointly with zero controls through uniform compact tails and degree. At the exact root U=p+w+S_C[p+w] vanishes on every A/B/C wall. The complete original chain has two nonauthor reconstructions, actual fresh correct0/0 and precise returned-statement/proof binding; C094 records further complete carrying coverage. C095 corrects an overstrong product estimate with the full Leibniz sum and actual A_tau^(r+1/4) to A_tau^(r-3/4) spaces, with scoped nonauthor revision checks. Treat this as a trusted original-scope baseline. Main has read guides, ledger, correction, exact original statement and fresh return/binding; the full minimally corrected proof and detailed reviews are queued for mechanism extraction. Neither canonical-promotion status nor current registration erases that evidence. Two-dimensional use transfers method and must supply its own kernel, modes, radiation and topology; no three-dimensional counterpair is imported as a planar fact.

### Expected statements, unchanged or precisely restated

- H/T: rule out the actual source's full normal-image membership in each relevant annulus/comparison cell, without dropping high multiplicity or hidden fluid.
- W: C_W asks whether four exact zero-weight observables force all finite positive-weight matrices positive definite. A proof, exact actual-source countertest, or impossibility of the antecedent would decide this bounded probe. The current fact only gives the exact remaining functional.
- M, restated: on the SAME actual branch/cover/measure, exclude a regular Mixed collar with q nonzero and both complete source equations, or otherwise prove zero Mixed mass. If using integration, also establish the original-mu half-order other-coordinate moment or an adequate summable local-measure comparison. This latter interface alone does not close the source-correlation gap.
- I: a genuine additional mechanism forcing the finite actual isofield fiber to have at most one member; no equal-data path is assumed.
- O: a physical single-column restriction surviving distributional input and resonant exceptions. The proposed blanket equality of H^-s and L2 kernels is unsupported and under multi-plane-wave counterpressure, not a fact.
- A/S/Q/G: retain the precise missing hypotheses described on the board (zero-wall-preserving nonlocal reflection; independently supplied positive host; full real-zero inclusion/period control; original-field outer weighted estimate). None is promoted to a general theorem.
- P: first determine whether actual phase/current/index literature provides a new source-sensitive bridge beyond historical stream/winding identities. No precise proved or selected bridge yet.

## 4. Route board copied verbatim
# Route board — sff2d-connected

Updated 2026-10-21 11:24 UTC. Fixed goal: PROBLEM.md. Current guidance including the11:18 history supplement read. Native fact f6548348a72fbee7 supplies the exact W zero-weight and stress-moment reduction; it does not resolve C_W or the original target. Complete reviewed historical results are trusted research baselines at their original scopes; speculative mechanisms are labelled separately, and necessary new proof dependencies use native gates. max screens W; sub2 audits P real-plane phase/current mechanisms. The next helper role is reserved for the expert-directed C093–C095 positive-interface reading. No primary global proof route has yet earned selection.

User supplement11:18UTC governs all entries: complete historically reviewed results are a **high-confidence research baseline**, not discarded because they lack a local fact_id. Native gates are only for actual needed premises; no default whole-corpus reproof. Preserve the established planar R001–R017 results and use the three-dimensional C093–C095 finite-separated example as a benchmark for universal claims, with dimensions explicit. The positive reuse card literature/notes/C093_C095_MECHANISM_REUSE.md maps local-input SECTION, actual finite physical illumination and joint degree to current routes. Original words and exact instruction are in expert_guidance/INSTRUCTIONS.md; full receipt HISTORY_REUSE_ACK_20261021.md.

## H — Historical actual-source interface (expert-directed continuity, 2026-10-21)

Status: historical architecture recovered, no fresh worker probe on its general exclusion. Mechanism: retain the full physical two-phase normal matching problem for strict nesting and the complete real Dirichlet kernel at every multiplicity, then find a physical source constraint incompatible with a second wall. Origin: current guidance requires continuing from R017, not replaying earlier interfaces.

Frontier: identify an actual-source inequality or continuation input that rules out whole-wall matching for arbitrary smooth strictly nested obstacles at the original k,d. The standard GL(2,R) equivalence alone is not a useful new result. Historical R017 only excludes a common isometry reversing d in the complete rank-two subclass; arbitrary multiplicity and no-symmetry pairs survive.

History/allocation: zero worker rounds on H; sub1's audit completed at10:42 UTC with source ledger L1–L12. Complete source-image equivalence, outer zero-wall analyticity and conditional rank-two/winding results are historical, not new gaps. Grade: lack of new progress toward target. No standing worker allocation yet.

Expert-directed positive history continuation11:18: the first naturally free helper role after current P goes to tasks/helper_history_positive_reuse_next.md. It reads the complete corrected C095 proof and real C093/C095 reviews to extract usable general local-input inverse, finite original-plane physical illumination and joint compact degree. This is not a new counterexample route or automatic re-verification. Main has already read the guides, obligation ledger, correction and original fresh binding. These mechanisms are high-confidence original-scope inputs for strategic thought; a specific two-dimensional use will name its dimension-dependent obligations. Priority follows the user's request, without interrupting max or an in-flight verifier.

## T — Full planar comparison geometry and phase/nodal structure

Status: historical full geometry recovered; actual-source exclusion still open. Mechanism: exploit planar topology of both smooth Jordan boundaries and the actual common exterior field while accounting for hidden bounded fluid regions, contacts and crossings. Origin: R017 unresolved X2/X0 plus fixed planar problem; exact definitions are in the completed history ledger.

Frontier: a rigorous reduction covering every legal nonnested/touching pair to a usable comparison-domain obstruction, without assigning equality to fields in hidden components from Rellich alone. Potential phase/topological input remains speculative; no universal zero-period assumption permitted.

History/allocation: zero worker rounds. Completed sub1 audit confirms historical R001 H2 full decomposition: finite transverse exposed intersections and complete simply connected Lipschitz comparison cells with two independent eigenphases; hidden fluid is retained. Source ledger L1–L2 gives exact proofs/reviews. Do not rederive this as a new research gap. Grade: lack of new progress. X2/X0 still needs to exclude the actual source from at least one full cell's normal image.

## W — Finite-weight physical source separation

Status: screening by max, first probe; no standing primary allocation. Mechanism: retain R017 finite exponential-weight two-phase pressure identities and ask whether they contain independent actual-source information after the necessary zero-weight rows. Origin: R017 P002/MAIN003, sub1 audit, sharpened by main to avoid a mere force-mismatch example.

Frontier: supply a universal or structurally meaningful separating estimate on actual q_D,q_Omega that controls all trace/source terms. MAIN003 (3.6)–(3.7) retains T, J=Lambda_out T, T_s, cross terms and squares. At a hypothetical match the exact pressure difference is positive. At large weight the same sign is compatible with every strictly nested actual pair, so large-weight asymptotics alone do not separate.

History reuse: C093–C095 shows how a genuinely physical source-response map can be solved jointly with finite controls, rather than prescribing a density or a merely approximate local input. Its method informs the exact balancing obligation in W; its three-dimensional disconnected-material pair is not itself a counterexample to the present strictly nested C_W. Any future W degree argument must expose its own two-dimensional uniform source estimates and full parameter order, using the historical architecture rather than recreating it blindly.

Exact probe C_W: for distinct actual strictly nested D,Omega at the original k,d,p, suppose P_Omega(0,a)=P_D(0,a) as full symmetric two-phase matrices for every a. Does P_Omega(tau,a)-P_D(tau,a) remain positive definite for every tau>0,a? No equal-far-field assumption may be added. Prove it (or antecedent impossibility), give a rigorous actual-source countertest, or isolate the exact unpaid functional. A zeroth-order force difference alone does not answer it.

History/allocation: max assigned tasks/max_finite_weight_20261021.md and started10:44 UTC after sub1 naturally completed. Sole evidentiary worker; at most one in-flight verification. Any mathematically necessary computation uses pharos compute default tier only. Grade: lack of progress on the original target; the first accepted reduction and still-open probe are detailed below. A proof identifies redundancy under necessary rows; a countertest shows extra restrictions can be nonempty, neither automatically proves uniqueness. Give it real proof time; do not redirect at the next beat without evidence.

Native fact f6548348a72fbee7 (checked by main11:05, including proof) supersedes the10:52 draft. Full zero-weight rows are exactly complex backscatter equality and equality of the two real momentum components. The complete finite-weight mismatch includes the actual outer trace, its exterior response, tangential derivative and all cross terms. Under the four equalities the first coefficient is the matrix K(a); positivity for all positive weights requires tr K(a)>=|chi K(a)|. A strict reversed inequality gives an exact small-positive-weight failure. Zero full outer trace recovers the historical strict Gram positivity. No proof of C_W, no actual pair satisfying its antecedent, and no sign for K(a) from the four equalities is included. Grade: lack of progress on the route to the original target. The accepted auxiliary reduction gives useful precision, but has not crossed the historical compensation obstacle. max continues its first task, with a high-geometric-frequency convex-family discriminator only at screening stage (GM83eed93bf1b1d043). It must balance exact actual-source observables and control uniform asymptotic errors; approximation alone is not evidence for the implication's failure.

## M — Same-source complexification and logarithmic cover

Status: credible historical general-N2 architecture, open, targeted source audit completed in writing11:07; no new worker probe. Origin: supplied R005 frozen C_CORNER_EXCLUSION_CANDIDATE_004_v2 and R001 radial monodromy, exact commits/reviews in history ledger L9–L10 and m_boundary_control_audit.md. Mechanism: the same original-source irreducible branch, same connected normalization S and original disk-cover measure mu have positive mixed source-wall/true-exterior arrival mass.

Frontier: derive mu(Mixed)=0 for that same source,S,mu from the FULL nonlocal mixed-source system. The source audit corrects the first missing arrow: historical H2 already pays joint one-sided finite endpoint traces and harmonic-measure domination; a same-branch regular mixed collar is H1. At that collar, U_ie equals i/2 times the source-arc integral, not zero; its derivative jump includes both the local q term and the nonlocal arc derivative. Their uncompensated incompatibility has not been proved. A sufficient new theorem would exclude a regular mixed collar selected by the actual outer-wall germ with q nonzero; this is still the core difficulty, not ordinary Privalov uniqueness. For a global integral route, a separate unpaid interface is the half-order other-coordinate moment on the ORIGINAL mu, or a summable L^(4/3) density comparison from local disks; even that would not supply the missing source correlation. Historical local H2 bounds change the measure, and the original-measure transfer retains joint escape through artificial boundaries. Changing cover/measure, treating source-wall arrival as interior, or identifying physical Jordan winding (+1,-1) with radial deck winding(+1,+1) does not pay it. General X2 is not covered. Historical H2/H1 remain non-native.

Allocation/evaluation: sub1's10:52 source investigation completed11:14; its written audit was read by main11:07 and final summary11:14. Young2301.12287v1 and Choa–Kim–Shapiro1998 author manuscript clarify local jumps and Smirnov composition but supply no new physical constraint. Grade: lack of new mathematical progress compared with R005; the apparent new finite-trace gap was already paid. Keep M credible under main architectural attention, with no claim that all complex-source methods failed. Next worker probe requires a concrete original-measure estimate or genuinely new detector; do not reissue ordinary trace or local-to-global Hardy arguments unchanged.

History reuse11:18: C093's local-input realization and full source closure reinforce the need to keep all common-material contributions when judging a mixed-source relation. In a connected planar proof, explicitly inspect the global single-valued source logarithms based at one internal point, the actual full boundary and original cover; do not substitute only a central shell's source. This is a concrete topology/source interface to examine, not an assertion that the three-dimensional example transfers to M.

## P — Actual planar phase/current and global source ordering

Status: independent history/literature audit launched11:14UTC with sub2 after sub1's M job naturally completed; no worker or standing allocation. Origin: main's real-plane architectural question, historical R001 currents/stream and R013 finite-fiber structure, and the first survey's real nodal-division limits. Mechanism to assess: connect conserved current/phase/index or real-eigenfunction ratio structure to the fixed plane wave at infinity strongly enough to forbid a complete second zero wall, including all comparison cells and spectral multiplicities.

Frontier: identify an independent source-sensitive sign, index or ordering theorem beyond the historical winding and stream identities. No globally single-valued phase, absence of vortices, nonvanishing normal trace, zero-set inclusion, or path of equal-data obstacles is assumed. Finite isofield family alone permits isolated alternatives. tasks/helper_phase_current_next.md queues sub2 after sub1 naturally finishes; it must first recover history, then read apt primary literature, and return at most two bounded genuinely unpaid worker probes. This is an untested mechanism investigation, not a proof assignment. Grade: lack of progress, untried. Distinct pressure and complex-source approaches remain visible.

User-directed history benchmark11:18: the same global unit plane can have physically realized adjustable LOCAL illumination in the C093 separated class. A universal local phase/current impossibility needs an explicit connected/global-source input to distinguish that baseline; 'the incident plane is fixed' alone is not such an input. Preserve this test when evaluating P's return. On its natural completion, helper priority transfers to the full positive-mechanism reading above; no extra actor.

## I — Finite isofield family and common-germ structure

Status: historical general partial result; continuation architecture unprobed. Origin: R013 MAIN002 §§2–7 with two scoped independent historical reconstructions, source ledger L8. Mechanism: finite exterior nodal graph and area cost per descending annulus give finitely many legal obstacles at a fixed complete far field; the common-germ result uniquely completes a directed germ within its scope.

Frontier: force a second isolated member to create a forbidden repeated germ or another forbidden structure. Finiteness and local injectivity permit two isolated members. Any legal enclosing zero loop, if present, already realizes the full source identities (R013§9); repeating them cannot exclude it. Allocation: main review only. Grade: lack of new progress, no ceremonial reproof.

## L — Positive supersolutions / spectral domain and reflection methods

Status: opening literature umbrella, now resolved into source-screened A/S/Q/G entries below; not an additional live route. Origin: Ikehata arXiv:1912.05139 and Alessandrini–Rondi sound-soft polyhedral single-measurement uniqueness.

Frontier: identify which essential hypothesis (size/nonoscillation, flat boundary, analyticity or another constraint) could be supplied from the actual smooth single-wave problem, rather than silently added to it. General smooth target has none of these extra assumptions. Each materially transferable method will become its own route/probe after reading.

History/allocation: sub2 completed the primary-source survey; see SURVEY.md and per-paper notes. Zero worker rounds on these conditional tools. Grade: lack of central progress. No claim of novelty or published full solution.

## O — Scattering-operator monotonicity / inside-outside duality

Status: source investigation complete, no worker allocation. Origin: Albicker–Griesmaier, Inverse Problems 36 (2020) 085014; Eckmann–Pillet1995; Lechleiter–Peters2014. Mechanism audited: whether operator order or resonance structure implies a physical restriction on one fixed plane-wave column. Exact source findings remain literature, not native predecessors.

Frontier: an actual theorem applying to the distributional incoming direction and retaining all resonant exceptional spaces, without replacing a single column by full measured operators. sub2's10:51 source note finds no such theorem: AG pure-Dirichlet monotonicity retains finite-dimensional exceptions even while allowing resonance; EP is genuinely二维 but uses frequency-limit spectral flow and assumes L2 for its fixed transparent eigenvector theorem. Correct the initial seed author name to Lechleiter–Peters2014 (three-dimensional proof), not Kirsch–Lechleiter. Relative R-I smoothing yields automatic eigenvector regularity only away from eigenvalue1, not at the required value1.

The precise strong candidate R_s is ker_H^-s(F2-F1)=ker_L2(F2-F1) for strict nesting at arbitrary resonant k. No source proves it; it is stronger than the original target and under unverified multi-plane-wave counterpressure. A narrower no-delta-kernel statement merely restates nested uniqueness. History: sub2's actual source probe completed with exact spaces/versions in operator_methods_single_column.md; no worker probe or new fact. Grade: lack of central progress, useful exclusion of a false inference only. Retain as a possible method; do not grant standing allocation from finite-dimensionality.

## A — Analytic zero walls and curved reflection

Status: source-screened candidate, no worker probe yet. Origin: HNS2013 Thm2.12, Savina1009.1262v1 Thm3.1, Rondi2310.05581v1 A.3(c); details in SURVEY.md. Mechanism: obtain actual zero-wall regularity, then seek a zero-wall-preserving continuation operation enabling an escape argument.

Frontier: completed history audit confirms critical-zero outer-wall analyticity is already proved historically. Do not reassign it as new research. The real reflection interface retains Savina's nonlocal integral and requires a new constraint on the actual two-wall field; analyticity alone is insufficient. sub2's completed first source probe found the exact nonlocal remainder. Grade: lack of progress on matching, useful source clarification only. No discarded remainder, no new analytic-boundary hypothesis on the target.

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

Status: historical frozen, scoped source audit completed; no allocation. R017 MAIN003 explicitly diagnoses (i) translation-rank closure: translated fields have shifted source sheets and nonzero fixed-wall traces, hence are outside the fixed Dirichlet kernel; (ii) frozen-source physical detuning: both actual source updates compensate; (iii) deleting weighted outgoing caps: those caps grow and cancelling common exteriors leaves annular bulk; (iv) certifying C001 solely from a far-from-zero floating decrease. These are narrow failures, not exhaustion of all source-sensitive methods.

Revisit condition: a precise new estimate controlling the previously omitted terms, or a fundamentally new physical bridge. No new native proof of these diagnoses yet. sub1 audits relevant history; main has read MAIN003 in full. Grade: lack of new progress; avoiding a repeat is operational discipline.

## C — Physical counterexample construction

Status: human-closed per current GUIDANCE §8. Earlier exact source: supplied Git commit3cef8efa54115b3bfcade59d865b98e7bcd4f0f9, prompts/PHAROS_CB_UNIQUENESS_20261010/TASK.md §0, quoted in history ledger§5. User asked to try proving the connected-boundary conjecture rather than seeking counterexamples; execution text closes fixed-family/new-radius/mode/donor/tube/near-root and counterexample-deliverable routes. Current two-dimensional guidance retains the conduct restriction, not old three-dimensional mathematics. Historical TERMINAL_DUAL_TRACK/C001 descent do not reopen it. Minimal logical countertests of candidate lemmas remain allowed. Reopening original physical construction requires the operator.

## Allocation decision and review clock

Current research actors: max on C_W and sub2 on P phase/current source mechanisms. sub1's M job naturally completed11:14UTC and its final report is literature/notes/m_boundary_control_audit.md; main read it and corrected M's first missing arrow. The freed helper role was promptly refilled with sub2 via tasks/helper_phase_current_next.md. This supplies independent real-plane architectural pressure while M remains open under main attention. The current M record contains no new zero-mass estimate to justify a standing worker allocation. Other six workers remain registered but unstarted. Cap: two research actors, at most four model actors including main and a verifier; one in-flight verification, assigned to max only.

Event audit11:12: native f6548348a72fbee7 read with proof; current W assignment continues and no completed worker report permits reassignment. O/M source audits have narrowed invalid shortcuts but supplied no new physical exclusion. Grade each route against the original target as lack of progress; do not promote auxiliary precision into reduced core difficulty. H/T/I and A/S/Q/G remain visible at their stated scopes; P is an untested independent investigation. No primary selection, abandonment, or operator deviation. The next event checkpoint records the corrected M obstacle and the first native theorem; it does not reset the clock.

Control beat due10:45:51 UTC, performed10:46:33 after task/board edit: fixed problem and guidance reread; graph still empty; relevant GM and both completed helper outputs synthesized. max is running round1, task C_W just started and no completed report exists: explicitly continue, no reassignment. Other six registered workers remain intentionally unstarted under the two-role cap. sub2 is actively reading O primary sources, continue. Monitor API errors0, verifier8192 owned by this project, no infrastructure failure observed. Choice reviewed against M/I/T/H and local A/Q probes: W asks a still-unpaid actual-source question across multiplicities; the others remain visible, and already-paid geometry/analyticity are not re-proved as novelty. No new theorem or primary selection is claimed. Next control11:15:51 UTC; macro14:15:51 UTC unchanged. Event-driven checkpoint now records recovered M/I, completed survey/history, and first worker probe.

Latest scheduled control, due11:15:51 and completed11:16UTC: full record control/BEAT_20261021T1116.md. One native W fact, no decision of C_W or new source exclusion. Continue max's same first task; no completed report permits reassignment. Continue newly launched sub2 P. Other registered workers intentionally unstarted under the cap. All routes considered, no abandonment/primary selection. The1113 event checkpoint already contains the material changes; no unchanged heartbeat checkpoint. Next control11:45:51UTC; macro14:15:51UTC unchanged.

## 5. Progress since the1113 checkpoint, and allocation judgement

The1113 checkpoint already contained native fact f6548348a72fbee7: exact four-real antecedent, all source corrections, and the first-moment sign test. No additional W theorem, exact compatible pair or C_W decision has arrived since. W classification for the route to the target: **lack of progress** during this interval. Its high-geometric-frequency convex-family idea remains untested and requires exact balancing and uniform full-boundary errors; the new historical joint-root machinery is a method to inspect, not an already supplied two-dimensional estimate.

O's completed source-screening conclusion remains unchanged: Albicker–Griesmaier retains finite-dimensional exceptions; Eckmann–Pillet's relevant transparent eigenvector theorem assumes L2; smoothing at relative eigenvalue1 does not regularize a delta input. O classification: **lack of progress**. No worker allocation follows merely from finite-dimensionality.

M's audit naturally completed11:14, confirming the1113 written findings; its finite endpoint interface is historically paid and the complete nonlocal mixed-source incompatibility remains. Young and Choa–Kim–Shapiro supply no new physical estimate. M classification: **lack of progress** relative to R005. P was promptly launched at11:15:09 and is still in its source investigation, not a theorem result.

H/T/I retain their trusted historical general interfaces and finite fibers, with no new exclusion: **lack of new progress** for each. A/S/Q/G retain conditional tools and no new carrying hypothesis: **lack of progress** for each. P remains **untried/lack of progress**. F preserves narrow historical failed closures; no new abandonment. C remains human-closed. C093–C095's full inverse/physical illumination/joint-root mechanism is substantial existing historical mathematics at its original scope, not a new result of this project or interval.

Operator instruction11:18 explicitly strengthened history preservation and positive reuse. The full message and original quotation were saved verbatim; GUIDANCE, ROUTES, SURVEY and GM now implement it. Main read the new entry, C093 summary/exact statement/fresh binding and return, C094 guide/obligation ledger, C095 correction/summary and the evidence manifest. HISTORY_REUSE_ACK_20261021.md and the positive mechanism card are written. The first naturally free helper role is assigned in priority to the complete corrected proof and actual review interfaces; no extra role or new Goal. This is an operational/strategic correction, not a fresh theorem or a reason to re-prove the corpus.

Project classification: **lack of new progress on the central uniqueness difficulty**. The reviewable W auxiliary theorem and substantial trusted historical mathematics remain in the baseline. The new reuse plan is untested until it supplies a specific two-dimensional input; its existence is not itself counted as mathematical progress.

Allocation alternatives considered: max has a concrete active probe and no completed report permitting reassignment; its current work and any in-flight verification must continue. P began just before the operator supplement and can complete its bounded reading naturally. Launching the historical helper now would exceed the two-role cap, and restarting a whole proof audit would misread the user's instruction. Thus keep max and P, then use the first free helper role for tasks/helper_history_positive_reuse_next.md. It reads the full corrected proof to extract positive interfaces, not to default-rejudge the historical conclusion. M remains visible; no ordinary finite-trace reproof or generic operator regularity job is queued ahead of the user's historical mechanism request. No credible route is declared dead and no primary is selected.

## 6. What is dangerous

- Complete historically reviewed results are high-confidence research baselines. Lack of a local fact_id is not mathematical failure; canonical status or an old submitted-title label cannot erase later actual review. Distinguish author-only additions from complete reviewed claims and known corrections; gate only the exact premise actually needed in a new native proof. Do not default to whole-corpus reproof. The one native fact has exactly its stated scope; fact count is not progress.
- C093–C095 is a positive mechanism and countertest benchmark. The same global unit plane can create adjustable local illumination through genuine common material. Do not evaluate arbitrary local g remotely, discard common sources, or infer local-input rigidity just from fixed global incidence. A connected proof must identify where connectedness/full boundary is used. Its three-dimensional axisymmetric kernels, Legendre weights and finite tori need concrete dimension checks before any planar theorem use; do not import the counterexample or reopen its construction.
- Full rank-two is a restricted case; normal-map injectivity is not pointwise nonvanishing. Boundary zeros and vortices cannot be discarded.
- Rellich gives equality in E initially. Retain all hidden fluid and both full comparison domains; do not assign hidden traces without proof.
- Transforming a physical field moves source sheets/traces or changes actual densities. Do not leave out the compensating response, exterior cap, bulk or cross term. A derivative at a hypothetical zero does not exclude the zero.
- C_W needs exact zero-weight equality for actual strictly nested sources. Arbitrary force mismatch, approximate high-frequency matching, or negative moments of freely prescribed densities do not test it. Large-weight positivity is compatible with all nested pairs. A positive Gram formula at full matching remains conditional.
- M finite endpoint traces are already paid historically. A Mixed source endpoint is not a product-domain interior point. U_ie there is nonzero in general and is balanced by a source-arc term; its local q jump has nonlocal derivative compensation. A collar map defined on the exterior does not extend into material merely because one-sided traces are smooth.
- Local Hardy bounds use their own covering measures; normalizing a subset of the original mu destroys the full-disk mean identity. The original-measure comparison has artificial-boundary joint escape. Ordinary a.e. fixed-parameter null sets do not automatically survive diagonal composition, although the actual finite endpoint continuity and source-marginal domination do pay the stated historical cases.
- Privalov needs angular boundary zero values; existing phase functions are already identically zero on S and cannot be a new nonzero detector. CKS does not upgrade every Nevanlinna composition to Smirnov without its compactness condition.
- Finite isofield fibers may have isolated alternatives. No path of equal-data obstacles is supplied. General multi-plane-wave inputs differ from the original single complex plane wave.
- HNS uses nowhere-analytic walls; Savina retains a nonlocal integral; real nodal division needs full real-zero inclusion; CGO paper2610.12206 chooses its input after the pair. AR uses the math/0601406 corrigendum; GH1802.06264 uses its appended erratum. No unsupported theorem transfer.
- New F=c_k F_old, c_k=exp(i*pi/4)/sqrt(8*pi*k); physical scaling includes sqrt(rho). Two-dimensional logarithmic terms cannot be borrowed from three dimensions.
- All mathematical computation, if needed, belongs to evidentiary workers through pharos compute. No original physical counterexample/near-root project, other-project access, outward publication or new account/model is authorized.

## 7. Smallest unpaid bridges and their downstream role

W's ready assignment is tasks/max_finite_weight_20261021.md, now informed by f6548348a72fbee7. Under exact four-real equality, determine whether K(a) is forced positive semidefinite for every a, or construct an exact actual-source violation with full errors. A decision tells whether finite weights add restrictions after zero weight; it still does not itself prove uniqueness.

M's core sufficient bridge: for the actual inner density and original unit incident plane wave, on the determinant branch selected by the physical outer-wall germ, no exterior regular collar w=varphi(z) ending at a nonzero-source arc can satisfy both complete lifted zero-field equations on its actual fixed sheet. A weaker integral program must first obtain the half-order other-coordinate moment under the original mu (or the exact summable L4/3 transfer), then still prove an uncompensated source correlation. The detailed source definitions and historical attempted formulas are in m_boundary_control_audit.md; do not replace this with generic boundary uniqueness.

P's current deliverable is architectural, not a theorem: identify a source-sensitive current/phase/index statement which could forbid the second wall and was not already tried. Screen any proposed universal impossibility against the trusted C093 finite-separated physical example and identify the connected/global-source hypothesis that distinguishes it. That statement, if one emerges, must become a full worker task and pass verification before use.

Expert-priority history deliverable: read the full corrected C095 proof plus original C093 and revision reviews, and extract exact local-input SECTION, physical finite illumination and joint-degree interfaces. The positive reuse card already maps them to W/M/P/H/T/I. No claim is assigned for reproof merely to register old history. The next precise native gate will be chosen only once an actual two-dimensional proof needs a specific imported lemma or adapted estimate.

H/T/I and the conditional tools have no smaller demonstrated technical bridge than their board frontiers. This absence is recorded honestly rather than inventing a routine-looking lemma equivalent to the target.

## 8. Current thinking and next four hours

The common failure pattern is physical compensation: a local identity or transformed field exposes a term, while the actual source or a nonlocal contribution supplies the omitted balance. The trusted C093 construction adds positive understanding: such feedback can be physically realized and jointly closed, not just treated as an abstract obstruction. The next useful connected proof input must exploit the actual complete geometry/source to control that flexibility. W makes its first finite moment explicit; M locates its nonlocal balance; P tests real-plane source ordering. The priority source reading may show that an existing inverse, continuity or compactness mechanism is useful without recreating it.

Give max its current probe real time. Its convex-family idea has a plausible geometric-optics motivation, but no exact actual-source construction is established. Judge its completed report and verified statements, not task age or formula volume. Do not expand a bounded auxiliary countertest into an original equal-data search. If no new sign or exact compatibility result appears, reassess the benefit against M/P at a report boundary.

M remains credible but cannot be advanced by re-reading ordinary boundary traces. A possible future architectural question is whether the full joint escape of both complex coordinates can be controlled using actual-source growth/correlation, rather than separate local Hardy estimates; no theorem, task or new bound is asserted. P is active. On its natural completion, the helper role goes to the user's historical positive mechanism request; the exact prompt is prepared. Preserve all completed planar results while checking dimension-dependent transfers.

Persistent Goal01a15df5-877c-7f63-bc37-e4d60699fa36 remains active without a research stop deadline. Wall-time anchor10:15:51 UTC. Latest scheduled control11:15:51 completed11:16. Next scheduled control11:45:51 and macro14:15:51 remain anchored; the user's supplement and this event audit do not reset them. Only max may submit, one verification at a time. The fixed two-research-role cap is retained.

## 9. Parked for the operator

None. Current work is authorized. Original target remains unproved and Goal active. No permission request, goal rewrite, original physical construction, or outward action is pending.
