# max2 — same-sequence complete allangle low-Airy bridge

## Where the project stands

Read the fixed PROBLEM.md and current GUIDANCE. The original smooth single-unit-plane uniqueness goal remains unproved. This is one bounded auxiliary W bridge, not general uniqueness or a physical equal-data construction. Your whole allangle fixed-subcritical theorem842659e279146cc0 was accepted unchanged on the first submission. This successor may begin ONLY after main has read your completed report and actual release and individually assigned it. It grants NO verifier turn.

Paid inputs: 459d8bd60c5aab79 fixes ONCE the exact balanced sequence, epsilon=.001, fixed0<delta<=epsilon/40000, finite jets/source covariance. e0460bad3d8c889a pays SAMEsequence everyfixedS compact positivity and, in proof§2, the exact positive signed-model support-deformation tensor. Its larger-allowed-delta negative clause remains valid; do not redo the certificate. 0cd40f0fda527b7d already pays bounded-Z S*<=sigma<=t*N actual positivity, with complete source/phase estimates. 4a6b18fc73ef4082 pays arbitrary fixed-order actual Fock/ER-DGS normalization and logarithmic matching. 16c7be934476f547 pays everyFIXEDeta complete two-path upper; 209e370a8eed8fc1 pays exact-action polynomial upper and full bulk inverse, but the latter is unnecessary here. 51d952a7eaff5c6e pays complete source upper and actual fixed illuminated GO; coarse exp(-CK) lower is not this bridge. Native842 pays every fixed compact t interval strictly belowtcouter ALLa; do not take its constants to t=0.

## One question

For the SAMEoncechosen459d small-delta roots at the original fixedk,d, prove or precisely diagnose the full statement:

    there exist fixed S*>=1,t*>0,K*,c*>0 such that
    DeltaPi_K(sigma,a) >= c* sigma^(-4) I2
    for EVERY selected K>=K*, EVERY S*<=sigma<=t*K^(1/3), EVERYa inS1.

Here Pi=P/(k²L),sigma=Ltau, exact complete signed physical P/positive arclength/fullactualplane phases as in842. All directions and real phase vectors may depend onK; one common threshold. Fix geometry and roots before all constants. Do not replace this by boundedz, fixedS, fixedt or trace-only clauses.

## Concrete proposed mechanism and first unpaid step

Read ALL literature/notes/low_airy_all_angle_feasibility.md (sub4, advice only), especially(P),(G),(R),(E), full constant order and failed direct W17 extrapolation. Main read entire report. Forforwardc=a.d>=kappa,z=sigma a.e use R=sigma^-4(1+|z|)sum_{j,h}exp(2h r_j z). Nativee046 exact positive tensor gives the model; NEW weighted endpoint integration(G) should compare its positive mass toR. NEW fullactual relativeerror(R) is expected at most C[t³log(2+1/t)+t⁴]+omega(S)+oK, witht=sigma/N. Do NOT demandoK at fixedpositive t or assume these estimates merely because the helper proposed them.

Pay the full illuminated 1/sigma scale with actual low-order GO error, the shadow high-order DlogK/N strip and ENTIRE farther shadow using fixedeta16c (or209), full signed trace AND physical chi, both endpoints and inner/negativeouter contributions. Keep actual endpoint heights and original exp(iK d.Y); KE=O(logK) is not small. High-order additive source error must be estimated in the positive weighted norm, squared and crossed correctly. Use native0cd directly for|z|<=2, with fixed overlap1<=|z|<=2.

For transverse/backward directions, fixed illuminated caps have actual real-phase Gram of constant size, with full badwall heightgap. Merely reusing the old glancingcap N^-3 lower fails when sigma=S fixed. Pay nonstationary or stationary original phase, includinga=-d, fullcompletecurrentnorm and allangularuniformity. Fix finiteoverlaps with compacte046[S*,2S*] and842[t*/2,t*], then oneKthreshold. No fixedS quantifierexchange.

## History and failed paths

R009 actual-source/fixedroot transport and R017 full signed two-real-phase pressure bookkeeping retained; C093–C095 full physical response/joint fixedconfiguration and strictmargin architecture inspires keeping one sequence and all feedback. Reviewed originals remainhighconfidence, no wholecorpusreproof/3Dfactimport. Nativee046 negativeallowedparameter countertest constrains any stronger claim. PriorfixedI W17 illuminationnormalization and N^-3 transversecap fail at t->0; the helper gives exact scale repairs. Do not repeat accepted scalarafc or localboundedZ proofs as newresults.

## Boundaries and completion

Max owns fullangle critical finiteoverlap proof; max3 globalbulkresidual; sub5 local-selectoraudit; sub4 finite-shadowphasefeasibility; sub2 originalgoalarchitecture. No globalshadowlower, periodicbulkconstruction, physicalcounterexample, newincidence or frequency. Finiteanalyticfamily highfrequencyauxiliary tools do not replace fixedPROBLEM.

Write one complete coherent manuscript with allnew estimates or exact firstfailed consumer; reuse native facts at their statedscopes and prove any borrowed unverifiedmechanism internally. Publish GM proof_attempt and complete timestamped report with actual reasoning, dependencies, scope andrecommendation; stop at this bounded deliverable. NO fact_submit authorization. Mathematical computation only if namedneed via pharos compute DEFAULT, scripts/output computation/. No extraactors, models/account/Goal changes or externalpublication.

## Fixed problem — verbatim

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
