"""Assemble the root's C101 delivery only after actual, reviewed closeout.

This is a stage-specific input to the existing additive archive finalizer.
It sends no model, Goal, Git or network requests. Runtime and byte bindings
are independently checked again by finalize_root.py and curate_stage.py.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T006'
E = A / 'runtime/native_execution_001'
BASE = '31e2f8d81b27c189c7e67a2755442c879aa2b6de'

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load(path):
    return json.loads(path.read_bytes())

assert (P / 'FINAL_READY.json').exists()
assert load(E / 'PROCESS_EXIT.json')['exit_code'] == 0
assert not (H / 'FINALIZATION_INPUT.json').exists()
review = load(A / 'runtime/ROOT_FINAL_REVIEW_READ.json')
assert review['reviewed_by'] == 'root_adjudicator'
assert review['complete_actual_return_read'] is True
assert review['complete_final_native_documents_read'] is True
assert review['original_targets'] == {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'}
reports = [
    {'path': 'reviews/R1/REPORT.md', 'sha256': 'ba8f9891488d1861cd35cd6a4a1f9e422c2b26858b39dfa46f84e560c0cf17ef'},
    {'path': 'reviews/R2/REPORT.md', 'sha256': '57522af673ca695af9e9f10d508b269959c7875f25cd138138696751dcb77e4d'},
]
packet_pins = {
    'submission01/STATEMENT.md': 'a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518',
    'submission01/PROOF.md': '3cb5e977e341f56b6f0f4065f07dfd2ffc75738646d34520a35c2e4054d98c23',
    'submission01/DEPENDENCIES.json': '0458330cae1b2ee50378cc1d082a1de2de0b69a9f92ae74f37a057e1ed38d137',
    'submission01/FREEZE_BINDING.json': 'f857e9b89a59bd59f0bf219a1d18aacf79666f614c66cfd8f1df30bed24b9d40',
}
for row in reports + review['reviewed_native_files']:
    assert digest(P / row['path']) == row['sha256'], row['path']
for name, expected in packet_pins.items():
    assert digest(P / name) == expected, 'Frozen statement/proof changed: ' + name
assert review['reviewed_reports'] == reports
bindings = review['actual_service_bindings']
assert len(bindings) >= 1
verdicts = []
for row in bindings:
    file = A / 'runtime' / row['file']
    assert digest(file) == row['sha256']
    binding = load(file)
    assert binding['actual_input_exact_packet_match'] is True
    assert binding['actual_content_and_structuredContent_exact_archive_match'] is True
    verdicts.append(binding['actual_verdict'])
fresh_status = review['actual_fresh_status']
fresh_verdict = review['actual_fresh_verdict']
assert verdicts[-1] == fresh_verdict

roles = [
    {'kind': 'AUTHOR', 'id': '01a0fe0d-9d9b-7be0-8a8d-9f3d0f1d9223', 'role': 'A'},
    {'kind': 'AUTHOR', 'id': '01a0fe0d-9e65-7f12-ad79-13640b8c412a', 'role': 'B'},
    {'kind': 'AUTHOR', 'id': '01a0fe0d-9f39-7ae0-a2a6-681744d43d1a', 'role': 'C'},
    {'kind': 'NONAUTHOR', 'id': '01a0fe4a-4f08-77b2-b4f3-d05879903056', 'role': 'R1'},
    {'kind': 'NONAUTHOR', 'id': '01a0fe4a-4faf-7380-85d7-e01da6f4b4c3', 'role': 'R2'},
]

result = r'''# C101 — 定心真实强迫、解析代价与有限内壁返回的范围

**CB / SC 均为 UNRESOLVED。主要目标等级：NO_NEW_TERMINAL_BRIDGE。**
本轮没有证明旧局部截面之外的真实仿射强迫能由真实实几何以可累计代价承担，也没有证明所有此类返回不可能。没有原单位平面波下的合法不同球状障碍对，没有一般连通边界或单连通唯一性证明。

实际起点为 C100 `31e2f8d81b27c189c7e67a2755442c879aa2b6de`；复用 C095 v003 精确非恒相位 l=0,3 辅助双球种子的公式和 C100 的完整定心链式接口。辅助入射 q0 不是原 p。原固定 k、d 和单位系数未改变。完整新限定陈述见 [STATEMENT](STATEMENT.md)，独立可读证明见 [PROOF](PROOF.md)；两者与提交包字节一致。

## 新的限定物理排除

对每个固定有限 N，令内材料为半径 a 球的实法向图，其图函数属于完整实球谐空间 V_N（所有 0≤l≤N 及全部 m）；外试验壁允许任意 C∞ 实法向图，**不作有限角模限制**。实际入射取

g = (1−t)(q_z(λ)+c1 Q1,z(λ)+c2 Q2,z(λ)) + t p，

其中 z,c1,c2 为实数、λ=(u,χ) 属于冻结声明的紧参数类。存在依赖 N 的正 δ_N，在 t∈(0,δ_N)、两壁 C² 位移及 |z|+|c1|+|c2| 均处于规定小邻域时，实际内材料的完整外域总场不可能在整个外壁为零。材料均为严格分离、合法且不同的球状材料；结论不是截断散射模型，不依赖配点或有限尾。

新增承重步骤是：利用实际前向散射和完整外壁实根方程，将任意外壁消去；对所得有限参数精确零集使用实解析弧选择；再由真实单侧流体 Taylor 递推证明，原 p 首次进入前的全部场项和被恢复外壁项均是有限角模。在首个原 p 阶，外壁实运动只能消去一相；完整 p 响应的另一相具有无限非零角尾，不能被所有先前有限角模项消去。证明保留全部 m、全部外壁、移动几何与出射场；不是只计算有限阶系数。

δ_N 不对 N 一致。这项限定排除**没有**覆盖无限角模内壁、非局部壁形、离开旧参数图的精确状态、t=1 或一般 CB/SC。它说明固定有限内壁方案不能靠扩大外壁自由度和有限源控制完成这段局部精确返回；不排除使用真实无限内壁或非局部机制。

## 主线的实际尝试与失败边界

1. 定心链式方程保留实际壁速度、源中心、λ 和 Q1,Q2 的全部列；中心速度 s 必须同步积分为 ż=s/(1−t)。大中心的正负两个方向展开保留了实际平面波曲率项 M V_+，不能把这个剩余项删去。有限源列能够取消指定主项，但没有给出该完整剩余项在截面外的真实实值域或上界。出现的参数代价下界只约束源参数；未晋升为几何代价发散。

2. 完整球背景的实际入射 Green 伴随与正确解析权重被显式计算。所选高角模近消灭子在归一化后存在非零对偶缺陷，而原平面波强迫在这些方向衰减更快：它**不**证明该强迫代价失控。第二个精确辅助双球状态也未把这个检验变成阻断。向真实非球形正 t 状态传播时，法向、拉回和参数列的完整估计仍缺失。没有把抽象或未实现伴随当作物理反例。

3. 主控独立测试了有限源的远中心图退出和幅度补偿。离开固定圆球图后没有新的前向/反向成本估计；保持非零辅助入射的代数幅度补偿违反原 p 端点条件。真实旋转二阶式保留因子 i 和全部混合导数，实值域不能按复线性处理。这些是已实际推导的方案边界，未写成全部路径不可能。

以上主线记录为 AUTHOR_RESEARCH，不继承下述限定命题的接受。

## 第一条仍未证箭头与唯一决定

在一个**真实、截面之外的正 t 精确状态**，完整定心源强迫能否由无限实内壁、实外壁及合法有限参数承担，并具有可累计的解析/高正则几何代价？本文没有给出这个状态的可控实现或阻断。即使逐点方程可解，正则选解、累计位移、正解析宽度、分离/不同性、拓扑和全部辅助源端点消失仍要证明。一般 CB/SC 没有归约到这个嵌套返回方案。

唯一推荐决定：后续若获授权，**停止固定有限内壁的局部返回，直接把真实无限内壁对完整平面波相位尾的控制作为选路门槛**；先取得实际源特定的尾部修正与几何代价证据，再决定能否延续，不再用有限矩、源有界或坐标定心替代它。本轮不自动启动 C102。

## 证据与安全收尾

两位 fork_context=false 独立非作者均支持上述精确限定命题，且没有承重修补：[R1](topology_T006/reviews/R1/REPORT.md)、[R2](topology_T006/reviews/R2/REPORT.md)。R2 原报告写在工作区根 reviews/R2；原件保留，T006 副本字节一致，路径错误单列。两份审查不重新认证 C095 历史有限证书、环面实现或整个旧截面。实际 fresh 状态与范围列于 REVIEW_COVERAGE.md；真实返回和原生请求绑定完整归档，不以审查一致、上传或 CI 宣布原题解决。NOT_FORMALIZED。

新增浮点散射、MFS、配点、优化、扫描和大型区间穷尽均为0。有限精确多项式检查只支持对应恒等式；Python 未执行、PowerShell 检查脚本初次变量碰撞及其修正均保留，不算数学拒绝。原生收尾脚本第一次误读关闭回执的 response/return 字段，exit1；未写 readiness 或改变状态，保留原脚本后按真实回执修正，正常完成。这也是工具错误，不是数学修补。公共来源的标识、哈希和自主推导保留，完整公共论文与私人原生转录不发布。

同一拓扑 Goal 经实际接口暂停；旧 Goal 内容不变且继续 paused。三名作者、两名非作者均实际关闭；同一主控回合 completed，客户端 exit0。实际结束 {{EXIT_TIME}}，最终本地核对 {{FINAL_OBSERVATION}}。隐藏后端及全局队列 UNKNOWN。C064、本地分叉/index、旧证据、canonical、C095 冻结原件保持；PR91 不合并。归档仅为私有追加。
'''

documents = {
    'TARGET_CONTRACT.md': r'''# C101 exact target and finite stage boundary

USER_TASK.md preserves the authorized attachment bytes. CB requires connected material and entire connected boundary; SC additionally requires simply connected material with connected exterior. Original fixed k>0, fixed d and coefficient-one p=exp(ik d.x), every sound-soft wall, actual outgoing scattered field and full complex far field remain unchanged. No restriction on all candidate obstacles is added by studying a strictly nested auxiliary scheme. Neither target is solved.

Same topology Goal/native 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611; no new Goal or lead. Old Goal 01a080e3-282a-72b1-9b37-66bc1ef76205 and old native remain paused/frozen. Baseline 31e2f8d81b27c189c7e67a2755442c879aa2b6de; frozen C095 v003 d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5 retains its prior status, not newly certified here.

T0=2026-10-02T19:09:53.072971Z. The 90min decision was actually saved before its boundary; 4h gate was not used to prolong a branch with no new input. Stop discoveries by T0+9h and hard end T0+12h with at least three hours closeout reserve; these are maxima, not target durations. Three authors and two independent nonauthors were used; native peak four including the lead. Existing requested Astra/ultra retained; hidden runtime/backend is UNKNOWN. No model test, purchase/reset card, installation, restart, DB/configuration change, public release, expert contact, canonical update or automatic C102.

Only the exact additive private continuation_101 archive and existing PR91/Issue89 concentrated report are authorized. Preserve C064, divergent local HEAD/index, old evidence, old Goal and C095. Publication is not mathematical promotion.
''',
    'RESULT.md': result,
    'RESUME.md': r'''# C101 saved resume — same Goal safely paused

CB/SC UNRESOLVED; main grade NO_NEW_TERMINAL_BRIDGE. Begin with RESULT.md, the byte-exact STATEMENT/PROOF, REVIEW_COVERAGE.md and both actual reports. The accepted scope, if supported by the actual service return, is only the fixed finite-inner/unrestricted smooth outer local exclusion. Author cost/adjoint/large-center applications are not included in that verdict.

Same topology Goal/native 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611 is actually paused; same native turn completed, helper exit0 at {{EXIT_TIME}}. Old Goal unchanged/paused; five children closed. Exact service count/returns/pending state is in FINAL_CONTROL_STATE.json. Upstream hidden queues and runtime identity UNKNOWN. Supported status-only calls preserve objective, creation time and cumulative counters; stage scope is separately registered.

Only recommended next decision with new human authorization: stop fixed finite-inner local return and require real infinite-inner control of the complete actual plane-wave phase tail, with a source-specific analytic/geometric cost estimate. No positive-t off-chart controlled state, cumulative repair or legal original-p endpoint was constructed. Do not infer general uniqueness from the limited theorem or cost failure from the chosen failed adjoint test. No automatic C102.

Frozen submission01 statement SHA256=a9937bea9d6dec995ecf2d9203a8b1ddbe53533672681d1b5eb17e7817c6a518; proof SHA256=3cb5e977e341f56b6f0f4065f07dfd2ffc75738646d34520a35c2e4054d98c23. Independent reports, revisions, scope limits and actual fresh binding accompany them. NOT_FORMALIZED. Archive parent is 31e2f8d81b27c189c7e67a2755442c879aa2b6de; actual commit and immutable remote readback are later local receipts runtime/publication/PREPARED.json, PUBLISHED.json and REMOTE_READBACK.json. No old frozen source overwritten or background notification promised.
''',
    'PAUSE_HANDOFF.md': r'''# C101 safe pause handoff

Actual save point {{EXIT_TIME}}; supported topology Goal paused, same native turn completed and client exit0. Three authors and two nonauthors completed/closed. FINAL_CONTROL_STATE.json binds exact status reads, actual close receipts and all owned fresh calls with zero pending. Old Goal equals the before-stage readback and remains paused; old native never resumed. Invisible upstream queue UNKNOWN.

Main outcome NO_NEW_TERMINAL_BRIDGE, not a full CB/SC result. Exact auxiliary source family, centered full equations, real curvature/adjoint tests, finite-source chart exit and the new finite-inner/all-outer local exclusion are preserved. The latter is the only reviewed/submitted carrying claim. δ_N depends on N; no unrestricted-inner, nonlocal or t=1 conclusion. Keep the distinction between source-coordinate and physical geometry costs, real range versus complex range, and auxiliary actual states versus original p states.

All author assembly versions and operation failures remain; there was no mathematical repair disguised as editing. R2 path exception is documented with byte-exact preservation. Frozen sources, old Goal, C064, C095, local HEAD/index/divergence and canonical remain unchanged. Private archive is separate from proof validity. No scheduler or C102 is started.
''',
    'ROUTE_SELF_REVIEW.md': r'''# C101 route assessment and one next decision

The same native lead actually compared three purposes: full centered source forcing/cost, physical weighted radiating near-adjoint attack, and nonlinear finite-inner/all-outer exclusion. The source/cost and adjoint approaches were pushed beyond their first identities and met specific failures: retained plane-wave curvature term without real inverse, parameter rather than geometry cost, nonzero normalized adjoint defect with factorially small true forcing, and unproved deformed transfer. Neither provides the requested off-chart exact-range bound or a strict general obstruction.

The independent nonlinear competitor eliminates the outer wall before analytic curve selection and tracks every pre-plane jet through the actual scattering problem. It adds a precise restriction beyond a finite-moment or first-derivative test, but stays in a local finite-inner class. The proof keeps all outer modes, not an approximation. An actual full plane response first generates an infinite transverse phase tail which every finite inner/source predecessor cannot cancel. There is no uniform-N radius; unrestricted inner motion is not excluded.

Main gate remains unsatisfied: no controlled actual positive-t state outside the old chart with source-specific repair and cumulative legal geometry. A local theorem passing independent review/fresh does not provide that gate. Discovery therefore stopped after substantive competing calculations, without filling the 12h maximum or adding standard lemmas for labels.

One recommended decision: abandon fixed finite-inner local return and require actual infinite-inner control/cost for the complete p phase tail before another continuation commitment. This is a scheme-specific research decision, not a reduction of all CB/SC geometry or a prediction of a counterexample. No automatic next stage.
''',
    'ARCHIVE_GUIDE.md': r'''# C101 private archive guide

Begin with RESULT.md and REVIEW_COVERAGE.md. Root STATEMENT.md/PROOF.md are byte-exact copies of topology_T006/submission01/, with the finite-inner/all-outer local statement only. All author source/cost/adjoint calculations, failed tests, pre-review revisions and the full current role/evidence files are under topology_T006/. Authors' later applications do not inherit the submission verdict.

The two independent reports and their bindings/precise algebra checks are under topology_T006/reviews/R1 and R2. The original R2 mislocated files remain local; topology_T006/evidence/R2_PATH_PRESERVATION.json binds each byte-identical copy. verification01/ holds the actual service request/return and scope. execution_evidence/ adds an independent binding against actual native events, supported Goal reads, process completion and old/frozen boundary audit. Full native events/private transcripts/configurations and public paper corpus remain local; exact source identifiers and hashes are retained.

ROOT_ADJUDICATION.json records exact reviewed files and separates main NO_NEW_TERMINAL_BRIDGE from the limited mathematical verdict. FINAL_CONTROL_STATE.json records actual pause/completion/closed roles and owned requests. No Lean: NOT_FORMALIZED. New floating scattering/optimization/scans0.

Publication follows the existing single-writer additive private flow: sole-parent commit based on 31e2f8d81b27c189c7e67a2755442c879aa2b6de, alternate index, exact allowlist, no local branch/index reset, no C064 ancestor push, no canonical or PR91 merge. PREPARED/PUBLISHED/REMOTE_READBACK/CI receipts are post-freeze local files, not self-referential additions to their own commit. All immutable remote archive bytes are verified; CI is not mathematical acceptance.
''',
}

native_copies = ('ACTUAL_STATE_DOMAIN.md', 'SOURCE_SPECIFIC_ESTIMATE.md',
    'GEOMETRY_VS_GAUGE_COST.md', 'INCIDENT_CONTROL_ENDPOINT.md', 'DEPENDENCY_SCOPE.md',
    'ATTEMPTS_AND_FAILURES.md', 'REVIEW_COVERAGE.md', 'COMPUTATION_ACCOUNT.md', 'REUSE_MAP.md')
for name in native_copies:
    assert any(row['path'] == name for row in review['reviewed_native_files']), name
    documents[name] = ('# Root reading copy\n\nDetailed native-relative links in this document resolve '
        'from `topology_T006/`; the complete original and referenced dependencies are preserved there.\n\n'
        + (P / name).read_text(encoding='utf-8'))
for name in ('STATEMENT.md', 'PROOF.md'):
    documents[name] = (P / 'submission01' / name).read_text(encoding='utf-8')
documents['REVIEW_COVERAGE.md'] += '\n\n## Root actual-service binding\n\n' + review['fresh_scope_paragraph'] + '\n'
documents['RESULT.md'] += '\nActual fresh evidence: ' + review['fresh_scope_paragraph'] + '\n'

issue = '''<!-- A01-C101-T -->
C101 completed: **CB/SC UNRESOLVED; main NO_NEW_TERMINAL_BRIDGE**.

New precisely limited physical restriction: for every fixed finite inner harmonic space V_N, near the exact nonconstant-phase auxiliary double-sphere seed, no small positive original-plane admixture admits a complete second zero wall even with an unrestricted smooth real outer wall and real centered/finite source controls. The radius depends on N. Complete actual scattering, nonlinear outer-wall elimination, finite-parameter analytic curve selection and the infinite plane-wave transverse phase tail are all retained. This does not exclude unrestricted inner or nonlocal geometry and does not reach t=1 or solve general CB/SC.

The main centered-forcing and physical weighted adjoint attempts were actually pushed through second tests: they did not establish a source-specific off-chart real inverse/cost or a general obstruction. Parameter drift costs were not relabeled as geometry costs; the tested near-adjoint forcing ratio did not diverge. Those records remain AUTHOR_RESEARCH.

Two independent nonauthors support only the exact frozen local theorem, without carrying repair. R2's write-path exception is preserved with byte-identical archived copies. Actual service evidence: FRESH_SCOPE_PLACEHOLDER. NOT_FORMALIZED; new floating scattering/MFS/collocation/optimization/scans/large interval sweeps0. No historical C095 torus/certificate acceptance is silently inherited.

First open arrow: actual infinite-inner or nonlocal positive-t state with complete phase-tail repair, cumulative legal geometry and all auxiliary controls vanishing. One recommended decision: stop fixed finite-inner local return and require a source-specific infinite-inner tail/cost analysis before committing to another continuation. No automatic C102.

Same topology Goal actually paused, native turn completed, three authors/two independent reviewers closed, all owned service requests returned; old Goal unchanged/paused. Hidden global queues/backend UNKNOWN. Exact archive commit `{{HEAD}}`, sole parent `31e2f8d81b27c189c7e67a2755442c879aa2b6de`.
[Result](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_101/RESULT.md)
 · [Complete statement](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_101/STATEMENT.md)
 · [Complete proof](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_101/PROOF.md)
 · [Actual evidence scope](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_101/REVIEW_COVERAGE.md).

Private additive archive only. C064, local divergence/index, old evidence, C095 and canonical preserved; PR91 draft/open/unmerged. Publication/CI do not promote mathematics.
'''.replace('FRESH_SCOPE_PLACEHOLDER', review['fresh_scope_paragraph'])

value = {
    'reviewed_by': 'root_adjudicator', 'grade': 'NO_NEW_TERMINAL_BRIDGE',
    'complete_derivations_and_failures_read': True, 'both_independent_reports_read': True,
    'source_privacy_reviewed': True, 'scope_and_prior_contribution_corrections_read': True,
    'reviewed_native_files': review['reviewed_native_files'], 'reviewed_reports': reports,
    'actual_role_rows': roles, 'actual_service_bindings': bindings,
    'actual_fresh_status': fresh_status, 'actual_fresh_verdict': fresh_verdict,
    'fresh_review_meaning': review['fresh_scope_paragraph'],
    'independent_review_scope': 'Both complete NONE nonauthor reconstructions support the exact fixed-finite-inner/unrestricted-smooth-outer local exclusion, without carrying repair. No actual off-chart forcing cost, unrestricted-inner, nonlocal/t=1 or general CB/SC conclusion; no historical C095 interval/torus recertification.',
    'terminal_gap': 'Source-specific exact real range and cumulative analytic/geometric repair at an actual positive-t state outside the old local chart, with complete p phase-tail control and legal distinct endpoint and vanishing auxiliary controls.',
    'documents': documents, 'issue_comment': issue,
    'byte_exact_documents': {'STATEMENT.md': 'submission01/STATEMENT.md', 'PROOF.md': 'submission01/PROOF.md'},
}
(H / 'FINALIZATION_INPUT.json').write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n',
    encoding='utf-8', newline='\n')
print(json.dumps({'assembled': True, 'documents': len(documents), 'reviewed_reports': len(reports),
    'actual_service_bindings': len(bindings), 'actual_fresh_verdict': fresh_verdict,
    'Git_Goal_network_actions': 0}))
