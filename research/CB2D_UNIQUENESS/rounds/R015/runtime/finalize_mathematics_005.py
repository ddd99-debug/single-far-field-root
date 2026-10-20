"""Run only after the coordinator has read both completed final frozen proofs."""
from pathlib import Path
import datetime,hashlib,json
root=Path(__file__).resolve().parents[1]
for stage in ['MAIN_004','R_005']:
 c=json.loads((root/'runtime/dispatches'/stage/'COMPLETION.json').read_text(encoding='utf-8'))
 assert c['exit_code']==0 and c['final_exists']
 assert (root/'results/frozen'/stage/'FROZEN_MANIFEST.json').is_file()
assert (root/'runtime/COORDINATOR_READ_ADDENDUM_008.json').is_file(),'Actual complete final reads required'
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
def put(name,text):
 p=root/name;assert not p.exists(),name
 p.write_text(text.rstrip()+'\n',encoding='utf-8')
def h(name):return hashlib.sha256((root/name).read_bytes()).hexdigest()
nodes=[
 ('MAIN_001','PERSONAL_DERIVATION_001.md','Original translated-disk finite nonlinear calibration and a positive orbit floor; author-only, no near-root.'),
 ('P_001','PERSONAL_DERIVATION_001.md','Independent general dilation/two-phase/source attacks; necessary identities, no sign closure or complete branch.'),
 ('C_001','PERSONAL_CONSTRUCTION_001.md','Two actual reflected obstacles: complete-response finite decrease, targeted R002 reconstruction/replay. Entire chart subsequently excluded by the radial-band argument.'),
 ('R_001','TARGETED_CHALLENGE_001.md','Complete spectral-complement and physical Cauchy interface; reviewer-authored predecessor, not self-accepted.'),
 ('MAIN_002','PERSONAL_CONFLUENCE_002.md','Stronger radial estimate and qualitative compact-chart floor; author-only beyond the weaker R003-reviewed band proof.'),
 ('R_002','TARGETED_REVIEW_002.md','One participating nonauthor C001 review with two actual certificate executions. Not a C003 review or terminal acceptance.'),
 ('R_003','TARGETED_REVIEW_003.md','One nonauthor reconstruction of the coordinator radial-band obstruction, retaining contacts and components; no repair.'),
 ('C_003','PERSONAL_CONSTRUCTION_003.md','New two-actual-field nonlinear shell experiment and author full-response bounds. New numerical chain remains independently unaccepted; phase gain is discovery-only.'),
 ('P_002','PERSONAL_DERIVATION_002.md','Finite incoming Gram, complete-source physical criterion, finite witness/body/tail. R004 reconstructed scope; no strict universal positive defect.'),
 ('MAIN_003','PERSONAL_CONFLUENCE_003.md','Nested source/trace relation, both actual-wall plane moments, complete-mode resonance jump. Targeted participating R005 check only.'),
 ('R_004','TARGETED_REVIEW_004.md','P002 targeted reconstruction and prospective late-source coverage. Failed optional replay preserved; reviewer probe countertest author-only.'),
 ('R_004','REVIEWER_COUNTERTEST_004.md','Shrinking only the mathematical probe can shrink relative defect; reviewer-authored diagnostic, not independently accepted.'),
 ('R_005','TARGETED_REVIEW_005.md','MAIN003 targeted participating reconstruction and allocation challenge; no current MAIN004 review and no terminal acceptance.'),
 ('MAIN_004','PERSONAL_CONFLUENCE_004.md','Executed joint off-root spectral/source closure, complete body/conormal compensation and actual-source collar diagnostic. Author-only; no paid real shape step or terminal obstruction.')
]
rows=[]
for stage,name,scope in nodes:
 p=root/'results/frozen'/stage/name;assert p.is_file(),str(p)
 rows.append({'stage':stage,'path':p.relative_to(root).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'scope':scope})
put('PROOF_INVENTORY.json',json.dumps({'frozen_at_utc':stamp,'nodes':rows,'interrupted_stage':'results/frozen/C_002_INTERRUPTED/FROZEN_MANIFEST.json','duplicate_snapshot_rule':'Later snapshots include unchanged earlier artifacts for preservation; those are not additional results or reviews.','terminal_blueprint':False},ensure_ascii=False,indent=2))
lines=['# CB2D-R015 proof inventory / claim scope','','Frozen at '+stamp+'. These are exact carrying versions, not a count of independent successes.','','| Stage | Carrying proof | Status and scope |','|---|---|---|']
for x in rows:lines.append('| '+x['stage']+' | ['+Path(x['path']).name+']('+x['path']+') | '+x['scope']+' |')
lines+=['','Exact bytes and SHA256 values are in [PROOF_INVENTORY.json](PROOF_INVENTORY.json). C002 is an interrupted snapshot, without a completed physical certificate or author final. Its native provider cancellation is UNKNOWN.','','Coordinator carrying additions: [radial-band proof](results/COORDINATOR_RADIAL_LOBE_BARRIER_004.md), reviewed only at R003\'s stated scope; [kernel-jump diagnostic](results/COORDINATOR_KERNEL_JUMP_005.md), author-only. Earlier source/forward-error/geometry notes remain chronological evidence, not additional terminal claims.','','U, B, certified near-root, general N2/X2/X0/M: UNRESOLVED. No Rethlas verifier or Lean acceptance is asserted.']
put('PROOF_INVENTORY.md','\n'.join(lines))
put('REPORT.md',r'''# CB2D-R015 — 原非线性与完整源的实际攻坚记录

本轮未完成完整唯一性证明 U，也未构造原题精确反例 B；没有认证近根，一般 N2、X2、X0、M 均未解决。已有实际非线性下降和限定排除，但没有新的完整一般分支。下面分别报告证据等级，不以字节回读或参与者一致代替数学验收。

## 原身份、原时钟和输入

继续原二维 main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`、problem `cb2d/CB2D-R001-20261016`、Goal `01a142a2-c65a-7932-8fcb-cc05c5f7674b`。实际接口返回、原 problem 哈希和同一身份在 [INPUT_BINDING.json](INPUT_BINDING.json) 与 `runtime/` 中保存。没有替代 main/Goal，也没有恢复三维或 Pharos。

ACTIVATION_ID 为 `CB2D-R015-20261020T191423Z-96ce6c64`。唯一 T0 为 2026-10-20 19:14:23 UTC（香港 10 月 21 日 03:14:23）；六小时硬截止为 2026-10-21 01:14:23 UTC（香港 09:14:23），包含准备。旧窗口未恢复，没有额度消耗目标。数学冻结及真实控制停止时间分别见 `results/MATHEMATICAL_DISPOSITION_005.json` 和 [CONTROL_STOP.md](CONTROL_STOP.md)；这份数学报告本身不声称暂停接口已经成功。

任务提交 `585b8da843ec9b702c3760c7229fbe5dd40b9aa6` 的四个原文件已逐字节、清单及固定远端回读核验。封存基线 `b1bb28a9d9bcae9f32976e2000d57723f83753e2`，数学子提交 `145d97576dbc5b9e1818a5c9064ff46a0acf7b87`。任务 MANIFEST 保持输入原件；交付内容清单另存 `delivery/*CONTENT_MANIFEST.json`。

本轮按新授权执行 TERMINAL_DUAL_TRACK。旧 PROBLEM 的物理量词不变：预固定同一 k,d、系数一平面波、合法 C∞ Jordan 材料、两实相、全部原壁、完整二维复远场、全部源余项和共振核。授权的方向变更没有改写旧文件或裁决。

## 实际非线性工作及其限度

C001 在明确的合法非对角反射几何图上重算原响应，并给出完整 L²(dθ) 远场残差区间

\[
(9.5289,9.6659)\longrightarrow(0.3768,3.4120).
\]

全壁缺陷、完整出射尾、原场误差、reach 与不同性均付入该限定证书；R002 作了一份参与式非作者重建，并实际执行原证书与加仪器版本，均正常结束。它证明有限实际下降，不是近根或收敛。后续完整径向带证明排除了该整个图的不同同数据端点：共同中心、全部半径在 `[2.45/k,4.55/k]` 内的两件不同光滑径向材料不能同数据。关键 lobe 能量与完整环域界为

\[
k^2\|u\|^2=\|\nabla u\|^2\ge k^2\frac{100\pi^2}{819}\|u\|^2>k^2\|u\|^2.
\]

接触点、全部分支和弱 H¹ 零延拓均保留。R003 独立重建的是此较弱限定证明；main 的更强谱界与紧图正下界仍是作者补充。这是标准小谱机制的具体应用，不能晋升一般 N2/X2。

发现上述阻断后，C002 自有进程树被停止，其部分结果原样封存，没有补造最终证书。之后 C003 改用两套分别重算的原实际场及正分离壳图，得到作者侧完整响应区间

\[
[20.4106078194,20.5885166460]\longrightarrow
[19.5457935811,19.7234297206].
\]

这套新尾项和数值证书未继承 R002 验收；很小的相位方向收益只在有限拟合层面成立，低于已付物理误差界。两处终点都远非已认证根。壳图作为当前终端主线冻结，理由是没有足够的非线性闭合证据，并非已经证明该图无根。P 保持独立一般研究，没有连续改派为该种子的审查者。

## 原 main 与 P 的数学合流

P 先实际推导一般两相 dilation/源约束，再检验完整入射角谱。有限截断的 Gram 必须保留光学余项；减去平面波原子后，极限矩阵的特征值是 `±|F(-d)|/16`，不提供所需正性。原入射原子没有改为 L² 密度。

P002 的全核源判据在准确比较几何上为

\[
\delta=\operatorname{dist}_{L^2(B)}(p,HK_{\mathbb C})^2
=\pi\rho^2-b^*G^{-1}b\ge0.
\]

零缺陷与完整物理实现相接，正的有限行见证可排除指定几何；但没有证明所有不同原对的缺陷严格为正。R004 重建了这些新接口，并在实际收到、全文读取两份旧几何证明后，补足了其最初的覆盖依赖缺项。首报缺件历史未被修改。完整源判据及有限维正定 Gram 本身不是新的正源估计。

main 继而把这一判据接回同一严格嵌套原场，保留完整内壁和 adjoint 体强迫，得到

\[
\delta_N=\int_\Gamma\overline{q_D}v_N
=\int_\Sigma\overline{q_\Omega}v_N,
\qquad (\Delta+k^2)v_N=-1_Br_N.
\]

两张实际壁即使离根也提供相同平面波矩；删除内壁项会制造假矛盾。另一项完整模态检验表明，精确共振核缺陷可在合法几何变化中跳变，而两原场的完整远场连续。R005 对这些 MAIN003 新关系作了限定的参与式非作者重建；它不是整题或 MAIN004 的审查。

## 最后执行的联合攻击与第一缺口

MAIN004 没有停在提出联合方程。它在保留全补空间的固定几何图上实际算出，谱残差产生壳域体源 f，全外壁实际法向差为 e，且

\[
F_D-F_\Omega=-\mathcal R_D^{\mathrm{vol},\infty}f
 +\mathcal R_D^{\mathrm{surf},\infty}e.
\]

用固定变量写为 `K_V E_V(a)=R(V)`，则表示系数的整列满足 `K_V A_V=0`。所以固定几何时只改变 a 会在体源与法向差之间精确补偿，原实际远场不动。真实有限形变还必须保留

\[
R(V')-R(V)=K_{V'}[E_{V'}(a')-E_V(a)]
 +(K_{V'}-K_V)E_V(a).
\]

作者还用原实际 q_Ω 构造全源拟合成立、体源却非零的完整 collar 反检验，并写出全补空间修正重新引入的法向误差。它是原源接口的离根诊断，不是物理反例；MAIN004 新推导保持作者等级。

所选严格嵌套联合路线的第一未证步骤是：在合法、不同且保持分离的实几何上，严格实现或排除 `M_V a=0, b_V a=Q_V`。若通过非精确步推进，仍须付清谱体源、完整法向相容、离根传输余项和原完整输出误差。严格存在性也可以直接闭合，不要求每个非根点精确 Newton 可解或所有方法都经过统一收缩。固定图的条件前向估计、联合系统光滑、更多表示系数或探针内残差下降均未补上联合可行性；其他直接 U/B 或一般分支机制也未被这些诊断排除。

## 单一下一决定

冻结本轮已执行的候选和联合表示路线，保存上述断点，不自动续研。依据是两条实际构造路线、P 的独立一般攻击、main 的源/共振及联合体源合流，以及非主导去留挑战均已执行，而仍无可支付的新实几何输入；不是因为作者返回、审查结束、缺少网页公式或必须消耗时长。六小时是上限，本轮不为用满时间追加 D 级认证。

| 项目 | 本轮结论 |
|---|---|
| 完整 U / 精确 B | UNRESOLVED，均无完整 blueprint |
| 一般 N2 / X2 / X0 | UNRESOLVED；限定径向带排除不替代它们 |
| M 与 R005 C | M 未解决；R005 C 的原同源、同 S、同 μ 条件及旧审查范围保持 |
| 认证近根 | 无；有限下降不承担收敛或严格存在性 |
| 受控有限推进 | C001 有一份限定重建与实际复算；C003 新链作者侧 |
| 完整终端双重重建 | 未触发；没有成熟完整终端或一般分支候选 |
| Rethlas / Lean | 未提交整题验证；无服务或 Lean 成功声明 |

## 证据与运行边界

确切版本、提示词、首报、失败和审查范围见 [PROOF_INVENTORY.md](PROOF_INVENTORY.md)、[REVIEW_SCOPE.md](REVIEW_SCOPE.md)、[DEPENDENCIES.md](DEPENDENCIES.md) 与 [RESUME.md](RESUME.md)。R004 可选代数复跑未产生结果，启动器没有保留子进程错误原因，原因记 UNKNOWN；没有把它改写成审批拒绝或成功复跑。其公式支持来自实际解析重建。审查者新加的探针缩小诊断不自授独立验收。

全部实质派发先保存可见原文与哈希，实际可见传输逐一核对；后端权重不可见，记 UNKNOWN。请求和实际公开上下文均为本机已有 `gpt-6-astra/ultra`，最大同时四个本轮身份。原 memory/search 拒绝与缺项继续保留，没有换入口补造。原生栈实际版本和漂移保存于 `runtime/ENVIRONMENT_READONLY.json`；Rethlas 本地有旧修改，Horizon 本地落后上游，均未更新。verifier 8092 健康检查连接拒绝，Horizon doctor 失败，未改服务。

只在 R015 和分支 `root/cb2d-r015-20261021` 增量固定发布。原 R001–R014/recovery 的实际入场 31965 文件哈希基线在每次发布核对，旧脏状态保留。三维、Pharos、C064、分叉、canonical/control、PR91 和他项服务未操作。公开归档保留可见提示词、证明、必要运行回执及哈希；完整本机运行证据留存，不公开私人推理流或整份第三方材料。最终固定远端原字节回读与真实停止凭据分别见 `delivery/` 及 [CONTROL_STOP.md](CONTROL_STOP.md)。
''')
put('REVIEW_SCOPE.md',r'''# R015 actual review scope

All native reports are CHECKPOINT / targeted research evidence, not RETHLAS_VERIFIED, COUNTEREXAMPLE_VERIFIED or HORIZON_LEAN_VERIFIED.

| Reviewer stage | Exact object | What is supported | Excluded coverage |
|---|---|---|---|
| R001 | Initial P/C interfaces | Active challenge and authored spectral/Cauchy method | Its new proof is not independently self-accepted |
| R002 | Frozen C001 | One nonauthor reconstruction, complete-wall/tail/geometry calculation and two actual certificate executions | C003, all roots, convergence and terminal B |
| R003 | Coordinator radial band 004 | Weaker complete band exclusion, including arbitrary contacts, no repair | MAIN002 stronger bound and compactness floor; general N2/X2 |
| R004 | Frozen P002 | Finite incoming Gram, full-kernel source criterion, body/tail and stated geometry; late complete dependency reads resolved initial coverage qualification | Shared R001 predecessor, reviewer probe addition, universal positive defect and C003 |
| R005 | Frozen MAIN003 | Nested source/trace relation, retained inner datum, same original-plane moments and full-mode jump/physical continuity | MAIN004, C003 numerical replay, whole problem and fresh terminal review |

R is one continuing participating role. Different R stages are not different independent people. R002's plain/instrumented runs are executions, not two new reviewers; arithmetic predicate counts are not counts of mathematical results. No two fresh nonauthors were dispatched because no complete U/B/general-branch candidate emerged.

R004 FIRST_REPORT was actually frozen before the late geometry files arrived. Its initial absence finding is preserved. A later read and LATE_INPUT_RECONSTRUCTION resolve the input limitation prospectively. R005 rechecks exact bytes and dependency scope; this is not a reconstruction of a nonexistent earlier read. R004's optional P algebra replay failed with absent output and unrecorded child error; cause UNKNOWN, no retry and no success claim. Direct analytic reconstruction is separately documented.

R004 reviewer-authored probe countertest remains author-only. R001 shared spectral work is not independently accepted by its author's later reviews. Coordinator independent jump derivation and MAIN004 are also author-level. Root reading/synthesis is not another fresh terminal review.

Exact first reports, subsequent proofs, chronology, read scopes and SHA256 values are preserved in each frozen stage. [PROOF_INVENTORY.json](PROOF_INVENTORY.json) identifies carrying versions. Every later stage snapshot includes unchanged previous files only as preservation evidence.
''')
put('DEPENDENCIES.md',r'''# R015 carrying dependencies

Input identity: fixed task 585b8da843ec9b702c3760c7229fbe5dd40b9aa6; sealed baseline b1bb28a9d9bcae9f32976e2000d57723f83753e2; R014 mathematical commit 145d97576dbc5b9e1818a5c9064ff46a0acf7b87. The original problem bytes and binding are unchanged.

- C001 physical bounds use the unchanged 2D Hankel normalization, a complete continuous-wall defect certificate, the stated star-shaped multiplier estimate, full outgoing errors and explicit geometry. R002 independently reconstructs and executes this chain. The primary multiplier text was read locally at its carrying lemmas; it is not republished wholesale. C003 changes the numerical certificate and geometry, so it does not inherit R002 acceptance.
- The coordinator radial-band exclusion uses the actual lobe solution, a distance-cutoff H1_0 argument retaining all contacts/components, and a full-annulus spectral lower bound. Its exterior uniqueness and actual zero traces are essential. R003 checks exactly this chain.
- P002 uses R001 fixed source foundations, complete comparison geometry, boundary finite order and active-cell topology. Exact source blobs are indexed in runtime/FIXED_HISTORY_MANIFEST.json. R004 initially lacked two actual files; late delivery/read records preserve the distinction. The criterion retains both hidden-fluid fields and every resonant kernel mode. Positive Gram does not prove positive prescribed-plane defect.
- MAIN003 uses full-kernel Poisson compatibility on an arbitrary fixed strict nested smooth annulus; actual outgoing/incoming exterior maps; the nonzero inner trace of the adjoint test; and complete Bessel/Hankel expansions for the diagnostic. The test's global body source is retained. R005's targeted new-proof reconstruction covers these statements only.
- MAIN004 uses the exact R001 spectral complement under its stated chart gap, P002's full source density including the surface Jacobian, actual q_Omega, and standard exterior forced response. Its formula and collar stress test preserve every body term and both phases. No fixed chart assumption is imported into the general original problem, and no shape contraction or new physical endpoint is supplied.
- R014 MAIN005 remains author work; P005/P006 of R014 do not accept it. R014's 2/6 linear exclusion and old C023/R013 finiteness retain their original scopes. This round did not reprove finiteness or reopen the default frozen R009/R012 compensation routes as presumed successful mechanisms.
- R005 C and all earlier limited results are retained at the original source/S/mu and geometry scopes. None closes the present terminal gap by inheritance.

First missing terminal dependency: an actual real shape mechanism simultaneously closing the full spectral/body and original conormal/source conditions, with the physical error and non-diagonal geometry paid; or a universal original-source obstruction. The exact projection/source identities do not furnish that dependency.

Environment: Rethlas 887cc46427636bbdd235160a112f9a30ae81d040 (pre-existing dirty state) versus observed upstream e7e48a6d30e7f0ddf0ed1909a594a1f0cfe2c2b7; Horizon c8885e05f1d0dff40f727ec45d5238b3c80b6336 clean versus 50989563c6577356cd6fd5c916270d8a031fc2fb, version 0.1.5. Lean 4.34.0-rc2 / mathlib 85e3a25e006c35636f0e53b0e9296caca2685bc0 were read, not used to certify this proof. Verifier health and doctor failed; no service changes or formal verification. Models requested/observed gpt-6-astra, ultra; backend weights UNKNOWN. Full original returns are retained locally.
''')
put('RESUME.md',r'''# R015 accurate breakpoint — no automatic continuation

Decision: freeze the current round and its examined leads. No R016 is authorized or scheduled. The six-hour maximum is not a consumption goal. Actual mathematical disposition and control timestamps are separate records.

The same original main/problem/Goal must be used if a future user explicitly authorizes new work. Never resume this ended R015 window or invent an activation. First inspect CONTROL_STOP.md and actual supported Goal/control interfaces; old objective text is not a substitute for the current user's scoped authorization. Preserve every old file, refusal, missing memory record and protected service.

For a future authorized continuation, minimum carrying reads are this REPORT/PROOF_INVENTORY/REVIEW_SCOPE, frozen MAIN004 complete proof, and its exact R001/P002 dependencies if used. MAIN003 plus R005 carries the retained-inner-wall and resonance-discontinuity findings. C003's new numerical chain is author-only; C001's R002 acceptance does not cover it. A complete terminal/general-branch candidate would require two new nonauthor full-chain reconstructions before terminal verification.

Do not restart the eliminated common radial band as a root lead, claim a near-root from the two finite declines, optimize only the shrinking probe norm, delete the body term, or treat augmented coefficient motion at fixed geometry as physical motion. The joint method itself is not disproved, but its unpaid shape/source step remains exactly identified. No fresh radius sweep, fixed nonroot exact-Newton test, or further D certificate is a default continuation decision.

Nothing here is a proof that an exact counterpair exists or that all such pairs are impossible. General U/B, N2/X2/X0/M remain open. The preserved old R005 C remains conditional at its original scope.
''')
put('results/MATHEMATICAL_DISPOSITION_005.json',json.dumps({'at_utc':stamp,'activation_id':'CB2D-R015-20261020T191423Z-96ce6c64','decision':'FREEZE_CURRENT_EXECUTED_ROUTES_NO_AUTOMATIC_CONTINUATION','basis':['Two actual construction mechanisms, including recomputed original full fields and a complete eliminated band','P independent general attacks, never continuously reassigned to seed review','Original main actual source/resonance and augmented-body confluence, with exact unpaid terms','R004/R005 non-leading allocation challenges; no paid new real shape input'], 'goal_status_claim':'See actual subsequent control receipts; this mathematical decision is not a pause receipt','U':'UNRESOLVED','B':'UNRESOLVED','certified_near_root':False,'general_N2_X2_X0_M':'UNRESOLVED','next_round_started':False,'complete_blueprint':False,'whole_problem_verifier_submitted':False},ensure_ascii=False,indent=2))
print(json.dumps({'mathematical_freeze_at_utc':stamp,'proof_nodes':len(rows),'files_written':7,'control_pause_not_yet_claimed':True}))
