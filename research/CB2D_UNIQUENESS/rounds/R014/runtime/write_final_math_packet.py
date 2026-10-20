"""Create final R014 summaries after actual MAIN006 delivery and coordinator reading."""
from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name,text):
 with (ROOT/name).open('x',encoding='utf-8',newline='\n') as f:f.write(text.rstrip()+'\n')
clock=json.loads((ROOT/'runtime/RUN_CLOCK.json').read_text())
main=ROOT/'results/frozen/MAIN_006/FINAL_MATHEMATICAL_DISPOSITION_006.md'
assert main.is_file() and (ROOT/'runtime/COORDINATOR_FINAL_READ_RECEIPT.json').is_file()
assert 'CHECKPOINT' in main.read_text(encoding='utf-8')
completed=json.loads((ROOT/'runtime/dispatches/MAIN_006/COMPLETION.json').read_text())
assert completed['exit_code']==0 and completed['final_exists']
stamp=datetime.datetime.now(datetime.timezone.utc).isoformat()
binding=f"""Recorded {stamp}; activation `{clock['activation_id']}`.
T0 `{clock['t0_utc']}`; unchanged hard end `{clock['hard_end_utc']}`.
Original main final proof SHA256 `{sha(main)}`.
This is the completed mathematical disposition. Publication and actual Goal/process
closure have separate receipts; this file does not claim those future operations.
"""
status=r"""| Grade / original branch | R014 disposition |
|---|---|
| U — complete CB2D uniqueness | NOT ESTABLISHED |
| B — exact original-plane equal-data pair | NOT ESTABLISHED; no second legal equal-data material |
| N — certified, continuable, non-diagonal near-root | NOT ESTABLISHED |
| P — complete general branch / new reduction of the original obligations | No general promotion claimed |
| D | Fixed-seed complete linear Newton exclusion; scoped phase/method results and failed routes |
| General N2 / X2 / X0 / M | All remain OPEN |
| Original CB2D | OPEN; original truth value not settled |
| FINITE_FIBER (C023 / R013) | Prior exact scope unchanged; not injectivity |
| R005 C; R007/R008 etc. | Prior same-source/S/original-mu and review boundaries unchanged |
| Full original physical equal-data class newly excluded | None claimed by the fixed-seed Newton theorem |
| Rethlas whole-target verification / Lean | NOT SUBMITTED / NOT PROVED |
"""
decision=r"""**单一下一决定：DROP 并冻结半径 \(2/k,6/k\) 这个种子的完整 Newton
启动，以及从它直接外推非线性排除的未经证明步骤。** 不自动改半径扫描、
恢复已算清的标量抵消链或启动 R015。保留该精确线性方法结论和完整证据；
这不宣称所有未来方法已穷尽，也不排除另一有新依据的非线性机制。
"""
report=r"""# CB2D-R014 数学结论

**CHECKPOINT，D 级。没有获得完整唯一性、精确反例或认证近根。**
最强完成结果是原单位平面波下一个指定非根种子的完整实线性 Newton
方程不相容。它已有一位参与本轮、但非该证明作者的完整重建及实际全证书复算；
不等于两位新冷审的终端验收，不等于非线性原题排除。

## 原对象与本轮最强关系

在明确旋转、尺度换元后的 \(k=1,d=e_1\) 坐标，取两个圆盘半径 2、6。
所有源均为这两个原单位平面波散射问题的实际法向源，保留全部整数模。
以 \(H_n=H_n^{(1)}\)，有
\[
q_{r,n}=-\frac{2i\,i^n}{\pi rH_n(r)},\quad
E_n=\frac{H_n(6)}{H_n(2)},\quad T=p_6-Ep_2=U_2|_{r=6}.
\]
真实两场的完整 Newton 方程为
\[
E(q_2h)-q_6g=T,\qquad h,g\in L^2(\mathbb S^1;\mathbb R).
\]
令 \(P_n=3^{-|n|}\)，并在全函数层面先取虚部，
\[
Lh=P^{-1}\Im(\bar q_6 E(q_2h)),\qquad f=P^{-1}\Im(\bar q_6T).
\]
这一步没有除以可能为零的法向源；实际右端为偶函数，实偶、实奇扇区分离。
任意全实解的偶部必须解同一个 \(Lh_e=f\)。

C003 的完整原源对偶证书给出
\[
\|w\|<1,\quad \langle w,f\rangle<-71,\quad
\|L^*w\|<1/32,\quad \|f\|<800.
\]
因此任何解须满足 \(\|h_e\|>2272\)。
C004 的低频有理矩阵与高频完整 Laurent 构造给出
\[
\|S\|<1.343039,\qquad \|SL-I\|<0.277878,\qquad
\|h_e\|\le1.86\|Lh_e\|.
\]
这强迫同一解满足 \(\|h_e\|<1488\)，矛盾；原稿采用的 \(1600\)
是同一估计的较松上界，原稿保持不动。
低块包含全部跨列至 680；高块、源尾、转移差、反射的另一 Fourier
符号及正交拼接均被保留。它不是仅由有限矩阵、指标或维数给出的结论。
物理半径为 \(2/k,6/k\)，归一化形变量恢复为物理长度时除以 \(k\)。

进一步的精确余核向量
\[
G=(SL)^{-1}S,\quad v=w-G^*L^*w,\quad L^*v=0
\]
满足
\[
\|v-w\|<93/1600,\quad\|v\|<1693/1600,\quad
\langle v,f\rangle<-24.5,\quad
\inf_{h\ {\rm real}}\|f-Lh\|\ge39200/1693>23.15.
\]
这里的距离在明确的反平滑相位范数中，不能换成无权远场距离。
完整证明见 C003/C004，非作者全链见 P005，实际执行完成见 P006；
准确路径及 hash 见 PROOF_INVENTORY 和 REVIEW_SCOPE。

## 主控亲自推进的非线性连接及第一未证步骤

MAIN005 将同一对象接到完整两场远场余项 \(N_F\)。若原图形邻域内
真的存在完整同数据端点，则在这个假设根上
\[
\Psi=P^{-1}\Im(\bar q_6\mathcal B_6^{-1}N_F)=Lh-f,\qquad
\langle v,\Psi\rangle>24.5,\quad\|\Psi\|>23.15.
\]
根上的定义由完整方程保证；不把参考圆位于材料内时的系数反算解释为
物理流体迹，也不假定 \(\mathcal B_6^{-1}\) 或 \(P^{-1}v\) 对任意光滑
输入都合法。这是必要代价，尚无矛盾。

主控新增的完整实际源计算给出
\[
[\Im(\bar q_6q'_6)]_1=i\beta,\quad2.36762<\beta<2.36763.
\]
对实方向 \(g_N=\cos N\theta\) 的完整二阶外壁源 \(Z_N\)，
\[
[\Im(\bar q_6Z_N)]_{2N+1}\longrightarrow-\beta/12,\qquad
\|P^{-1}\Im(\bar q_6Z_N)\|\ge(\beta/24)3^{2N+1}
\]
（充分大 \(N\)）。因此普通有限光滑范数的通用二阶余项控制不能直接
跨越此相位反平滑步骤。该范数增长并不证明标量 \(v\) 配对增长，
也不证明 \(v\) 的某种加权正则性不成立。
实加速度产生的 \(-La\) 被同一个精确余核配对消去；这同样不给缺失上界。

**第一未证箭头仍是完整非线性余项的合法上界或另一真正的全局排除机制。**
例如 MAIN005 (5.6) 的具体上界未得。固定种子线性无解不能排除非线性
不同几何的精确根。MAIN005 新推导是作者工作，P005/P006 不覆盖它。
MAIN006 单独澄清：有限 \(C^{m+2}\) 是分析/完备化空间；原合法端点
仍须 \(C^\infty\)，实际三角测试方向确为 \(C^\infty\)。

## 已实际进行的不同攻击

P 从完整复零壁的相位、零集与有界 Dirichlet 胞腔出发，证明零相位周期
条件下的限定排除，未消除一般非零周期。C 从同一原平面波的双壁实现、
实际移动迹与两实际场的不同线性化出发；极小圆盘构造给出的可解线性
方程没有产生非线性同数据对。共同核心的两个明确点源机制也受到完整
零壁反攻击，其范围未推广至一般源。

随后 main 实际展开了非根光学关系、实联合修正、完整 Hessian、
正辐射与高频源分析。光学残差可被完整交叉项抵消，正辐射不能提供
所需无权控制范数 coercivity。P004 的全远场纯频带二阶抵消保留其
作者新增范围；它不支付此处反平滑范数。最终 C003/C004 的实际右端
与全算子界闭合为上述线性排除，MAIN005 又实际计算了非线性接合的
精确代价及通用估计失败。具体公式、首报、失败和依赖均保留。

## 审查与停止依据

P005 完整核对 C003/C004 的实际源、两相、完整实扇区、全部矩阵跨列、
高频拼接、解析尾项和精确余核，没有承重修补。其两次 Node wrapper
在证书执行前 EPERM，原因 UNKNOWN；没有证据称自动审批拒绝。
P006 在同一原生角色、同一权限及普通支持接口运行两份不变程序，
32 项检查通过，完整输出逐字节相同。失败记录和首报不改写。

R005 只审 C003；P005/P006 给完整 C003+C004 的参与式非作者重建。
P004、R004 的新增证明及 MAIN005 新连接不继承各自旧检查的验收。
没有完整 U/B 候选，因此未派两名新终端审查者，也未提交整题验证。

本轮提前 CHECKPOINT 的依据是这些不同实际攻击、原 main 多次合流、
非主导挑战及当前明确的非线性断点，且未得到可执行的新终端输入。
没有把作者返回、没有修补、时长或额度单独作为结束原因。
六小时是上限，不强行制造新小题；不宣称所有未来研究均不可能。

""" + decision + r"""
## 状态与保存

""" + status + r"""

原固定 \(k,d\)、系数一平面波、完整二维复远场、任意原合法光滑 Jordan
材料、两相、全部原壁、正常零点、完整源余项、共振核和隐藏流体均保留。
本轮 TERMINAL_DUAL_TRACK 获准构造，但没有增加真实物理入射或用自由密度
替换实际 \(q\)。有限纤维不升格为单射；R009/R012 默认抵消路线不换名重开。

沿用同一二维 problem/main/Goal。旧 memory/search 拒绝和缺项保持，不
补造原生持久化、服务、Lean 或历史首报。仅新增 R014 和独立分支
`root/cb2d-r014-20261020`。固定输入 MANIFEST 保持原字节；最终输出另有
内容清单。远端回读及独立暂停请见 delivery 与 CONTROL_STOP 的真实凭据。
"""
write('REPORT.md',report+'\n'+binding)
write('RESULT.md',r"""# R014 结果

**CHECKPOINT，D 级；U/B/N 未得，一般 N2/X2/X0/M 与原题仍开放。**
原固定单位平面波一直保留，未构造第二件合法同数据材料。

已完成的最强限定结果：在实际单位平面波散射的半径 \(2/k,6/k\) 圆盘
种子上，完整实线性 Newton 方程无解。同一个假设解将同时满足
\[
\|h_e\|>2272,\qquad\|h_e\|\le1.86\|f\|<1488
\]
（归一化形变量）。精确余核还给出反平滑相位距离
\(\inf_h\|f-Lh\|\ge39200/1693>23.15\)。
P005 完整非作者重建、P006 32 项实际复算和全输出字节一致均支持这个
范围；它不是非线性原题排除或新冷审终端验收。

主控新关系：若图形邻域内存在完整同数据端点，完整非线性余项必须支付
\(\langle v,\Psi\rangle>24.5\)。实际源高频计算表明普通有限光滑范数的
通用二阶估计不能直接支付所需相位上界。此新推导尚未独立审查。
第一未证步骤是合法的非线性余项控制或另一完整全局机制。

""" + decision + r"""
完整范围、其他攻击与失败见 REPORT.md；实际审查边界见 REVIEW_SCOPE.md。
原 native main 的最终个人裁决见
results/frozen/MAIN_006/FINAL_MATHEMATICAL_DISPOSITION_006.md。
""" + '\n'+status+'\n'+binding)
write('STATUS_TABLE.md','# R014 final mathematical status\n\n'+status+'\n'+binding)
write('MAIN_SYNTHESIS.md',r"""# Original-main synthesis and exact final join

The original native main remained `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`.
Its completed primary statements are:

- MAIN001/002: original source/interface and optical/correction analysis.
- MAIN003: full actual-source Hessian, including its failure of a data-only
  quadratic remainder estimate.
- MAIN004: complete radiation identity, cross cancellation and actual
  high-frequency failure of unweighted shape coercivity.
- MAIN005: exact root-conditional nonlinear projection and actual-source
  high-band obstruction to a generic finite-smoothness phase estimate.
- MAIN006: final personal adjudication after P005/P006, not a proxy summary
  substituted for the main's work.

The exact final chain is:

    original two-actual-field Newton equation
      -> same full L, f and real even sector
      -> C003: dual cost >2272
      +  C004: complete left bound <1.86 and ||f||<800
      -> no real full Newton solution at this seed
      -> exact adjoint v and phase range gap
      --/--> nonlinear or general equal-data exclusion.

P005/P006 reconstruct and reproduce the middle linear chain.
MAIN005's separate root-conditional `Psi=Lh-f`, `<v,Psi> >24.5`,
and actual high-band growth are author results. No already reviewed
finite-dimensional, optical, index or far-field cancellation statement
closes the last arrow.

The full current primary disposition is
[FINAL_MATHEMATICAL_DISPOSITION_006](results/frozen/MAIN_006/FINAL_MATHEMATICAL_DISPOSITION_006.md).
No publication, Goal or control action is attributed to that mathematical role.
""" + '\n'+binding)
write('NONLEAD_CHALLENGE.md',r"""# Actual nonlead challenges

R was a separate newly created R014 context. P later reconstructed C's
specific certificates as a nonauthor of that chain; it was not a fresh
terminal reviewer. Every actual first report remains frozen before later
correction/confluence.

R002 checked the zero-period cutoff at its exact scope, without importing
unread complete comparison geometry. R003 challenged both explicit
two-source zero-wall mechanisms and MAIN002. P003 checked C002 and
separately recorded its physical-units clarification. R004 reconstructed
the full-symbol/index calculation, with the separate radius-scope erratum;
its added exact endpoint audit is R author work. P004 reconstructed MAIN003,
then supplied a separately labelled new pure-band cancellation theorem.
R005 reconstructed the C003 actual-RHS lower bound and replayed its certificate.

P005 then reconstructed the entire C003/C004 real-source, full-tail chain,
including all matrix cross columns and the full high parametrix. It
contributed no carrying mathematical or code repair. Its failed wrappers
remain failures, cause UNKNOWN. P006 completed the unchanged programs
through the ordinary supported exec interface under the same permissions.
All 32 predicates and both complete output comparisons passed.

The failures, successful actual receipts and first-report boundary are
different dated events, not a corrected historical narrative. There is no
evidence of an automatic-approval rejection in the failed wrapper records.
No outside or more privileged replay was used to clear P005's open execution.

See REVIEW_SCOPE.md for exact acceptance limits. There was no complete
original U/B candidate and no two-fresh-nonauthor terminal adjudication.
""" + '\n'+binding)
review=r"""# R014 review boundaries

No result below is a whole-problem service verification or Lean theorem.
The adopted native evidence label is AUDIT_FINDING_ONLY, not
RETHLAS_VERIFIED or HORIZON_LEAN_VERIFIED.
“Nonauthor” means nonauthor of the named target, not necessarily a fresh
context with no participation in the round. First reports and their
timestamps/hashes remain in the immutable packages.

| Target | Actual checker / packet | Scope and excluded promotion |
|---|---|---|
| P001 zero-period cutoff | R002 CROSS_CHALLENGE_002 | Scoped cutoff; comparison applications requiring R001 geometry remain conditional where not delivered |
| Explicit coordinator007/008 two-source zero walls; MAIN002 | R003 TARGETED_CHALLENGE_003 | Specified poles/orientations and complete tested walls only; no general source theorem |
| C002 normalized moving-trace obstruction and different true-Newton inverse | P003 C002_RECONSTRUCTION_003 | Normalized statements checked; separate physical-k clarification is P's addition |
| Coordinator010/012 full source symbol/index | R004 SYMBOL_CERTIFICATE_CHALLENGE_004 | Actual radii 2,6; separate erratum narrows loose r<=6 wording; extra exact endpoint audit is R author work |
| MAIN003 four Hessian claims | P004 MAIN003_RECONSTRUCTION_004 | Scoped pure-band calculations; NEW_AUTHOR_WORK_004 is not covered by its own review |
| C003 actual-source dual bound | R005 ACTUAL_RHS_CHALLENGE_005 | Complete lower-bound chain and replay, no C004 acceptance |
| C003+C004 complete real Newton exclusion and exact adjoint | P005 C003_C004_RECONSTRUCTION_005 + P006 REPLAY_COMPLETION_006 | Full mathematical/code reconstruction, then actual identical replay; no carrying repair; fixed linear seed only |
| MAIN005 root projection, beta and high-band norm failure | Original main only | AUTHOR_ONLY; P005/P006 do not cover this addition |
| P004 full analytic far-field pure-band cancellation | P's later author proof | AUTHOR_ONLY, no inverse-phase estimate or arbitrary mixed correction |
| Coordinator015 transfer factor | Coordinator author proof | Unused coarser method note, no independent acceptance |
| MAIN006 final synthesis | Original main | Current author/controller adjudication, not another independent reviewer |

P005 FIRST_REPORT_005 SHA256:
`0cf36248a482cc0c2a4f1588e025d38e4538074be28922a29213db14ff99b08d`.
Full reconstruction SHA256:
`daaaa7060fba07150b24f007488a790bbb6fb9c4a1353193885b83a25c239af9`.
P006 completion SHA256:
`ce93cf0db8a3aef130bda1c533e88d5bbd8c99db889971070941f7a6d54ba4d2`.

C003 output: `ed73877a0a1b8bd67c389b38bc4c5b27dec36bb1fcfc5d9e481cad0d028cb8de`,
12 predicates. C004 output:
`3aaffbf8eb56202f681d845b19a9da56fbf977c58bb53b505ad56dab1fa0f105`,
20 predicates. The full outputs match, not merely displayed rounded values.
Arithmetic reproduction complements the analytic tail/space proof; it does
not turn a finite matrix calculation into a whole-operator theorem by itself.

The P005 wrappers failed before certificate execution. Cause UNKNOWN.
P006 used the existing same-role policy without escalation, environment
replacement or approval bypass. All old first reports, failures and prior
content were preserved. No success is backdated to P005.

No two-new-nonauthor full-branch gate was passed or required by a mature
terminal object in this round: none was obtained. Main's additional
proofs are not independently accepted by this table.
"""
write('REVIEW_SCOPE.md',review+'\n'+binding)
write('DEPENDENCIES.md',r"""# R014 dependencies and unpaid arrows

## Fixed input

Task `bdab0cf4d407aebe9eff449d4c689aa923d6c6d5`;
mathematical baseline `1a841a0ca7cee92917f34a6644e4f88534e65fd4`.
Input MANIFEST, TASK, MATHEMATICAL_TARGETS and SOURCE_MAP were checked
as exact Git blobs and fixed-commit remote bytes. Their original status
text is historical input, not a current run-status file.

The physical problem remains `cb2d/CB2D-R001-20261016`, SHA256
`6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`.
This round's explicit TERMINAL_DUAL_TRACK changes only the permitted
research direction. It does not change original k,d, unit amplitude,
Jordan topology, complete 2D far field, walls, sources or outgoing law.

## Current carrying graph

1. Actual disk solution and Hankel/Wronskian identities with complete
   integer-order tails -> C003's original q2, q6, T, L and f.
2. Same real-even Hilbert space -> exact rational dual w and all input
   adjoint tails -> lower norm 2272.
3. Same L -> rational low block including cross columns through 680,
   complete high parametrix, discrete-transfer commutator and all source
   tails -> S with ||SL-I||<.277878 and inverse bound <1.86.
4. 1–3 -> fixed-seed full real Newton equation impossible.
5. Same S,L,w -> convergent exact adjoint correction -> phase range gap.
6. P005 complete reconstruction + P006 exact ordinary-interface replay
   -> scoped participating nonauthor support for 1–5.
7. MAIN005: conditional original nonlinear root -> exact Psi=Lh-f ->
   positive required v-pairing. This new connection is AUTHOR_ONLY.
8. MAIN005 actual q6 high-band calculation -> no generic finite-smoothness
   C2 estimate into that desmoothed phase norm. AUTHOR_ONLY.

The first terminal arrow after 7 is unpaid: a legitimate complete
nonlinear upper bound that contradicts the cost, or a different direct
original-source/global mechanism. Norm growth in 8 does not decide
scalar v regularity. No fixed-seed stability radius or nonlinear
neighborhood exclusion is claimed.

Index -12, optical cross cancellation, positive outgoing radiation,
finite-dimensional moments and P004's forward far-field cancellation
do not substitute for this missing arrow. C004 did not rely on
coordinator015's coarser bound or R004's new endpoint computation.

## Historical use

Exact old finite-fiber, comparison-geometry, source and scoped phase
facts are read as needed using SOURCE_MAP and the actual per-role
READ_LEDGER/READ_METADATA records. Neither old “correct” labels nor
three-dimensional slicing imply new planar acceptance. C023/R013
finiteness was not reproved or upgraded. C093/C095 supplied limited
mechanism inspiration; their separated three-dimensional geometry
was not transplanted into legal planar CB material.

R005 C remains about the same original source, S and mu, with its
old review scope; the new phase norm is not that measure. R007/R008
continuation, R010/R011 violation classes and R013 finite-fiber facts
retain their exact boundaries. R009/R012 default compensation routes
stay frozen. No new native memory/search success is asserted.

Full exact proof, code and numerical-input hashes are indexed in
PROOF_INVENTORY.md and immutable FROZEN_MANIFEST files. Large rational
inputs were parsed and reproduced; that is not a claim that every
entry was manually read.
""" + '\n'+binding)
write('RESUME.md',r"""# R014 resume boundary — no automatic continuation

Mathematical status: CHECKPOINT/D. Original U/B/N and general
N2/X2/X0/M/CB2D remain open. No second legal equal-data material and
no certified continuable non-diagonal near-root exists in this packet.

Read REPORT.md, REVIEW_SCOPE.md and the original main's frozen
FINAL_MATHEMATICAL_DISPOSITION_006.md first. For the strongest theorem,
read C003 PERSONAL_CONSTRUCTION_003, C004 PERSONAL_RANGE_ATTACK_004,
P005 C003_C004_RECONSTRUCTION_005 and P006 REPLAY_COMPLETION_006 in full.
Do not infer nonlinear exclusion from the 2/6 complete linear range gap.
For the exact unpaid extension, read MAIN005 PERSONAL_CONFLUENCE_005
and MAIN006's finite-smoothness scope clarification.

The one current decision is to freeze/drop this exact Newton launch
and its unsupported generic nonlinear extrapolation. No automatic
radius sweep, R015, old-window resume, new main/Goal or three-dimensional/
Pharos activation is authorized by this file.

The fixed six-hour hard end remains 2026-10-20T21:03:52Z. Actual
early closure, Goal pause/readback, owned-process stop and publication
are recorded separately in CONTROL_STOP.md and delivery receipts.
If a later reader finds a PAUSE_PENDING record without resolution,
only complete pause/readback; never grant make-up research time.

Original native main: 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf.
Original Goal: 01a142a2-c65a-7932-8fcb-cc05c5f7674b.
Same problem: cb2d/CB2D-R001-20261016.
Branch: root/cb2d-r014-20261020.
Old objective/createdAt remain unchanged. Goal is not completed.

Old missing plaintext, memory/search refusals and P005 EPERM failures
remain real historical boundaries. P006 success is a new same-policy
event, not an explanation of the old failure. No verifier or Lean
acceptance is available.

Only a new human instruction may authorize further research.
""" + '\n'+binding)
rows=[]
for folder in sorted((ROOT/'results/frozen').iterdir()):
 if not folder.is_dir():continue
 manifest=folder/'FROZEN_MANIFEST.json'
 if not manifest.is_file():continue
 m=json.loads(manifest.read_text(encoding='utf-8'));stage=folder.name
 for e in m['files']:
  n=e['path'];base=Path(n).name
  # Current stage's statements/review bodies, not repeated old files or read logs.
  suff=stage.rsplit('_',1)[-1]+'.md'
  if not base.endswith(suff) or not base.startswith(('PERSONAL_','FINAL_MATHEMATICAL','TARGETED_','CROSS_','SYMBOL_','ACTUAL_RHS_','C002_RECONSTRUCTION','C003_C004_RECONSTRUCTION','MAIN003_RECONSTRUCTION','NEW_AUTHOR_WORK','PHYSICAL_UNITS','REPLAY_COMPLETION','FIRST_REPORT')):continue
  rows.append((stage,n,e['bytes'],e['sha256']))
inv='# R014 proof inventory\n\n'+binding+r"""

Each listed file is an immutable complete body, not a summary-only claim.
Review status is determined by REVIEW_SCOPE.md, not by its filename or
the author's verdict. FIRST_REPORT files preserve actual initial checks.
Every full package, including code, exact rational inputs, results,
reading metadata, failures and per-file hashes, has FROZEN_MANIFEST.json.
The list below is an index, not a new acceptance.

Local freezes include byte-identical earlier-stage files. Remote
publication avoids duplicating them and gives exact canonical paths
and hashes in delivery/*DEDUPLICATED_FREEZE_FILES.json. A missing
duplicate remote path is resolved through that map, not fabricated.

| Stage | Complete body | Bytes | SHA256 |
|---|---|---:|---|
"""
for stage,n,size,h in rows:
 inv+=f'| {stage} | [{n}](results/frozen/{stage}/{n}) | {size} | `{h}` |\n'
inv+=r"""

The strongest chain is C_003 + C_004, reconstructed by P_005 and
actually replayed by P_006. MAIN_005's new mathematics is not covered
by that reconstruction. MAIN_006 is original-main adjudication.

Coordinator derivations are separately retained under results/:
001–005 actual interfaces/optical identities; 006/009 unvalidated
floating probes; 007/008 explicit two-source mechanisms; 010/012
full-source symbol certificate with 011's failed script preserved;
014 separate scope erratum; 015 unused coarse transfer-factor note.
The respective read receipts and original reviewer packets determine
which of these have a scoped nonauthor check.

Exact dispatches are in evidence; original prompt bytes and hashes are
in input/prompts and dispatch manifests. Full public call envelopes
are kept locally with an archive index. Private reasoning is not exported.
"""
write('PROOF_INVENTORY.md',inv)
print(json.dumps({'at_utc':stamp,'files':9,'main006_sha256':sha(main),'inventory_bodies':len(rows)},ensure_ascii=False))
