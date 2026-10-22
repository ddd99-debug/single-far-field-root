# Opening strategy audit — sff2d-connected
Timestamp: 2026-10-21 10:21 UTC
Trigger: project start; no prior checkpoint exists. Immediate control beat and macro audit.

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

## 2. Verdict and current proof skeleton

UNPROVED. Native fact graph is empty. The central global difficulty is excluding a second legal smooth zero wall for the actual unit-plane-wave scattering field while preserving all comparison components. Historical strict-nesting reductions make the unresolved interface concrete: whole-wall matching of the actual outer source to the full real Dirichlet eigenspace of the same annulus. They do not resolve it. Nonnested/touching cases retain their own hidden-fluid and continuation obligations.

No primary proof architecture is selected before the mandated source/literature audit. Current conditional skeleton: equal far fields -> common unbounded exterior field -> exact full comparison-domain formulation -> a new actual-source or planar continuation obstruction -> equality of obstacles. Each arrow must be verified within this project before becoming a reusable premise. Rellich does not by itself identify fields in hidden bounded fluid components. A rank-two annular subcase does not exhaust the problem.

## 3. Key theorems — inherited

Established: none in this project's native fact graph. MCP searches for uniqueness and Helmholtz returned no facts. No three-dimensional fact IDs have been imported.

Expected/under audit:

- Full planar comparison-domain interface for every admissible pair, including crossing/tangent boundaries and hidden bounded fluid. Exact inherited branch definitions and proofs are being audited by sub1; no theorem claimed yet.
- Strict nested actual-source exclusion: for every distinct admissible strictly nested pair, the actual outer two-phase normal source cannot be the normal trace of a two-phase field from the complete annular Dirichlet kernel at the same k. At multiplicity two the historical formulation uses a constant GL(2,R) matrix; arbitrary multiplicity retains all modes. This is an unresolved physical bridge, not a new theorem.
- Historical limited exclusion: common actual isometry reversing d forces at least four real annular phases under matching, so excludes only the complete-rank-two symmetric subclass. Its source/review scope is R017 COORDINATOR_ANTIPODAL_SCREEN_001 plus R002 TARGETED_REVIEW; it is not yet a native fact.
- Finite-weight pressure identity with complete off-root trace remainder: R017 P002 has a scoped reconstruction, MAIN003's additional remainder is author-level. Any use requires worker submission and precise external_refs. Neither the identity nor eventual large-weight compatibility proves source separation.

No entries from a previous checkpoint exist.

## 4. Route board — complete current copy

# Route board — sff2d-connected

Updated 2026-10-21 10:18 UTC. Fixed goal: PROBLEM.md. Current guidance read. No native fact has yet been accepted. Source findings and proposed mechanisms below are not facts. No primary proof route is selected before the opening literature/history audit.

## H — Historical actual-source interface (expert-directed continuity, 2026-10-21)

Status: untried in this project; source audit active. Mechanism: recover the full physical two-phase normal matching problem for strict nesting, preserving the complete real Dirichlet kernel at every multiplicity, then find a physical source constraint incompatible with a second wall. Origin: current guidance requires continuing from R017, not replaying earlier interfaces.

Frontier: identify an actual-source inequality or continuation input that rules out whole-wall matching for arbitrary smooth strictly nested obstacles at the original k,d. The standard GL(2,R) equivalence alone is not a useful new result. Historical R017 only excludes a common isometry reversing d in the complete rank-two subclass; arbitrary multiplicity and no-symmetry pairs survive.

History/allocation: zero worker rounds; sub1 reads full dependencies and exact reviews, returns a precise theorem ledger and proposed nonduplicative probe. Latest grade: lack of progress toward target (opening baseline; no new mathematics). Redirect only after the audit identifies a genuinely new bridge or establishes that a proposed input was already exhausted. No standing worker allocation yet.

## T — Full planar comparison geometry and phase/nodal structure

Status: untried; interface audit active. Mechanism: exploit planar topology of both smooth Jordan boundaries and the actual common exterior field while accounting for hidden bounded fluid regions, contacts and crossings. Origin: R017 unresolved X2/X0 plus fixed planar problem; exact definitions to be recovered by sub1.

Frontier: a rigorous reduction covering every legal nonnested/touching pair to a usable comparison-domain obstruction, without assigning equality to fields in hidden components from Rellich alone. Potential phase/topological input remains speculative; no universal zero-period assumption permitted.

History/allocation: zero worker rounds, sub1 audits topology interfaces; sub2 checks relevant published nodal/continuation mechanisms. Grade: lack of progress (unprobed). A proof probe will be chosen after exact historical coverage is known. The obstruction is global physical compatibility, not merely naming components.

## W — Finite-weight physical source separation

Status: untried successor candidate; no standing allocation. Mechanism: retain R017 finite exponential-weight two-phase pressure identities and ask whether a new physical estimate can give an opposite sign at some finite weight. Origin: R017 P002 and MAIN003, only scoped historical reconstruction / author extensions.

Frontier: supply a universal or structurally meaningful separating estimate on actual q_D,q_Omega that controls all trace/source terms. MAIN003 (3.6)–(3.7) retains T, J=Lambda_out T, T_s, cross terms and squares. At a hypothetical match the exact pressure difference is positive. At large weight the same sign is compatible with every strictly nested actual pair, so large-weight asymptotics alone do not separate.

History/allocation: inherited R017 failure mechanism read, no new worker rounds; main compares with sub2 literature. Grade: lack of progress. Finite weights are not declared impossible. First probe must identify a new input before allocation.

## L — Positive supersolutions / spectral domain and reflection methods

Status: untried literature candidates, not selected routes. Origin: preliminary search leads include Ikehata arXiv:1912.05139 and Alessandrini–Rondi sound-soft polyhedral single-measurement uniqueness. Exact current versions and mechanisms are sub2's task.

Frontier: identify which essential hypothesis (size/nonoscillation, flat boundary, analyticity or another constraint) could be supplied from the actual smooth single-wave problem, rather than silently added to it. General smooth target has none of these extra assumptions. Each materially transferable method will become its own route/probe after reading.

History/allocation: zero worker rounds; sub2 reads primary papers, not merely abstracts. Broad theorem searches were weak/unrelated; fallback web found the positive-supersolution paper. Grade: lack of progress (untested; literature leads only). No claim of novelty or published full solution.

## F — Historical failed closures (kept visible; not newly declared dead)

Status: historical frozen, pending source audit; no allocation. R017 MAIN003 explicitly diagnoses (i) translation-rank closure: translated fields have shifted source sheets and nonzero fixed-wall traces, hence are outside the fixed Dirichlet kernel; (ii) frozen-source physical detuning: both actual source updates compensate; (iii) deleting weighted outgoing caps: those caps grow and cancelling common exteriors leaves annular bulk; (iv) certifying C001 solely from a far-from-zero floating decrease. These are narrow failures, not exhaustion of all source-sensitive methods.

Revisit condition: a precise new estimate controlling the previously omitted terms, or a fundamentally new physical bridge. No new native proof of these diagnoses yet. sub1 audits relevant history; main has read MAIN003 in full. Grade: lack of new progress; avoiding a repeat is operational discipline.

## C — Physical counterexample construction

Status: human-closed per current GUIDANCE §8; exact original prohibition scope is being recovered by sub1. No assignment. Historical TERMINAL_DUAL_TRACK and C001 numerical descent do not reopen it. Counterpressure on candidate lemmas remains allowed; a genuine discovered contradiction must be reported. Reopening construction requires an operator instruction.

## Allocation decision and review clock

Initial two research actors are sub1 history and sub2 literature. main stays on global synthesis; verifier service is ready with no in-flight job. max/max2/max3/max4/xhigh/xhigh2/xhigh3 are registered but unstarted, not seven available concurrent slots. Once a helper completes, its useful next question may remain a helper investigation or become a precise worker probe; never exceed two research actors initially and four simultaneous model actors including main and a verifier. Single in-flight verification.

Initial control beat: problem/guidance, empty GM/facts, all worker states and source frontier inspected. No existing assignments to redirect or reports to read. Seven worker states created/round0 deliberately continue unstarted during source-first audit. Next control boundary 10:45:51 UTC; next macro boundary 14:15:51 UTC. Event-driven changes do not move these deadlines.

## 5. Progress and allocation assessment

Opening baseline: no previous checkpoint or decisions to evaluate. The project recovered R017's precise boundary and established two distinct audits, but has produced no new accepted mathematics. H, T, W and L each receive the classification **lack of progress** toward the fixed theorem at this initial baseline; all fresh mechanisms remain untested. F is a retained historical failure record, not a new obstruction proof. C remains human-closed by current guidance.

There has been useful operational/source recovery: full reads of the fixed problem, current launch authorization, guidance, R017 four entry documents, MAIN003 (424 lines), and MATH_TARGETS (87 lines). This identifies why repeating the old translation/detuning/cap arguments would be unproductive. Source recovery is not claimed as mathematical progress. Full history has not been read.

Independent difficulty assessments are requested from sub1 and sub2. Initial use of both research roles for orthogonal source/literature audits is justified by mandatory continuity and literature-first requirements. All seven registered workers are created/round0, without prior completed reports or mathematical assignments; no existing worker is reassigned. They remain unstarted under the explicit two-research-role configuration. When a helper completes, useful capacity will be refilled by a meaningful helper investigation or a precise worker probe. One verifier in flight maximum.

Current main-session instruction to read AGENTS.md and begin is transcribed verbatim in expert_guidance/INSTRUCTIONS.md and reflected in GUIDANCE.md. No route is newly killed or globally declared impossible.

## 6. What is dangerous

- Historical scoped PASS or an author's appendices are not native facts; a reviewer cannot independently certify their own later addition.
- The original complete two-dimensional kernel may have dimension greater than two. The GL2 subcase is not a global reduction.
- Rellich equality is initially on the unbounded common exterior, not every hidden fluid component.
- Translations shift source sheets and fixed-wall traces; a translated physical field cannot be assigned to the old zero-trace eigenspace without proof.
- Physical scaling updates both actual obstacle sources. A frozen-source Fourier symbol and a nonzero derivative at a hypothetical root do not exclude the root.
- Exponentially weighted outgoing cap terms can grow. Cancelling equal outer fields cancels outer bulk too and leaves annular energy, not zero.
- Large-weight compatibility is not universal finite-weight compatibility. Preserve finite-weight conditional tests and all unmatched trace terms T, J and T_s.
- Generic/local/symmetric/finite-mode or numerically sampled results do not establish the fixed goal. C001's far-from-zero descent is not a certified near-root.
- Historical two-dimensional F_old and the fixed limit F_new differ by exp(i*pi/4)/sqrt(8*pi*k). The equality is invariant; energy/Green constants require explicit conversion. sub1 is auditing the full Hankel convention.
- Old stage deadlines, TERMINAL_DUAL_TRACK, publication and actor instructions are historical. No other project, active C158 task, external publishing, or physical counterexample construction is authorized here.

## 7. Missing bridges and next possible worker questions

H: identify and test a new constraint on the actual full outer source that can exclude its entire-wall match with the complete annular kernel, with no nonvanishing or low-multiplicity assumption. A task merely re-proving the historical equivalence would not pay this bridge.

T: recover an exact comparison-domain statement valid for all smooth Jordan pairs, with field trace spaces and hidden-component obligations explicit; then choose the first interface not already secured historically. No task will silently assume the common exterior has no bounded components.

W: produce a physically justified finite-weight estimate controlling the retained complete source/trace terms, or a precise counterpressure result on that proposed estimate. The universal statement must be framed before any worker probes it.

L: identify a transferable published technique and the exact missing hypothesis it would need here. In particular positive supersolutions or reflection cannot be used by imposing a new size, flatness or analyticity condition.

These are architectural frontiers, not yet ready theorem submissions. Helpers return exact proposed probes; main will choose and write full worker TASK.md files after the audit and initial SURVEY.md.

## 8. What I am thinking now and control clock

The strict annular source interface is sharper than the whole geometric goal, but its remaining physical content may be nearly as hard. A new source identity which follows automatically from one obstacle would add no separation; this is the exact trap illustrated by R017 translation skew. The two current investigations therefore deliberately separate historical proof-interface auditing from published mechanisms that might provide an independent input.

sub1 prompt is tasks/helper_history_20261021.md; sub2 prompt is tasks/helper_literature_20261021.md. Both are native pharos sub homes with logs. They may not spawn actors or substitute for evidentiary workers. Any computation, if later framed, goes through a worker and pharos compute only.

Next four hours: finish opening history/literature reading; synthesize literature/SURVEY.md and GM technique leads; identify two materially distinct real probes; assign within current actor cap and verifier serialization; preserve historical failure conditions and recover exact human-closed source. Do not spend a worker round on ceremonial fact imports or another already-excluded symmetric parameter family.

Goal thread 01a15df5-877c-7f63-bc37-e4d60699fa36 is active. Anchor 2026-10-21 10:15:51 UTC; next control boundary 10:45:51 UTC, next macro boundary 14:15:51 UTC. This opening audit fulfills the immediate-start requirement; boundaries stay anchored. No fixed research stop. monitor and verifier are running; scoped MCP searches work when the redundant project argument is omitted.

## 9. Parked for the operator

None. The current work is authorized. No request to reopen a closed route or publish outward is made. The original general target remains open, and the project continues after this snapshot.
