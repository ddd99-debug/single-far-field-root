"""Assemble root's reviewed C100 delivery after actual supported closeout.

No model, Goal, Git, configuration or network actions. The independent reports
and reviewed packet are hash-pinned; finalization separately validates runtime.
"""
from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A / 'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T005'
E = A / 'runtime/native_execution_001'
BASE = '560a46045a1b415a566534b27744262057a8646d'

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def md(name):
    return (P / name).read_text(encoding='utf-8')

assert (P / 'FINAL_READY.json').exists()
assert json.loads((E / 'PROCESS_EXIT.json').read_bytes())['exit_code'] == 0
assert not (H / 'FINALIZATION_INPUT.json').exists()
reports = [
    {'path': 'reviews/R1/REPORT.md', 'sha256': '9576c4a4dbe9785bf582c8bad10c65ec83d619fd24ffd9a4112cc723b69bfe46'},
    {'path': 'reviews/R2/REPORT.md', 'sha256': '5325ddcebdd0d5b0170efc8201f38735d401e0abbd807319f8784c0412b62206'},
]
for row in reports:
    assert digest(P / row['path']) == row['sha256'], 'Report changed: re-read exact increment.'
packet_pins = {
    'STATEMENT.md': '09ee8b97df7f2cdbc1d4dd13445212147c4bbde75ae7490d28f070113c48ef47',
    'GLOBAL_RETURN_OR_OBSTRUCTION.md': '450ea1c2132c1d7e980c97530fd5f7bdf48f73a5dcd51b42759e6664b1216160',
    'PROOF.md': '309bb326bf76677bbe4083c267d1b967e7fa84c05b1ccc1b98d385a7fd71153e',
}
for name, value in packet_pins.items():
    assert digest(P / name) == value and digest(P / 'review_packet01' / name) == value

names = [
    'RESULT.md', 'STATEMENT.md', 'PROOF.md', 'GLOBAL_RETURN_OR_OBSTRUCTION.md',
    'REUSE_MAP.md', 'DEPENDENCY_SCOPE.md', 'ATTEMPTS_AND_FAILURES.md',
    'COMPUTATION_ACCOUNT.md', 'REVIEW_COVERAGE.md', 'RESUME.md', 'PAUSE_HANDOFF.md',
    'FINAL_SCOPE_AND_PROVENANCE_NOTE.md',
    'ROLE_REGISTRY.md', 'ROLE_EXPOSURE.md',
    'authors/A/GLOBAL_RETURN_OR_OBSTRUCTION.md', 'authors/A/PROOF.md',
    'authors/A/FINAL_SCOPE_ADDENDUM03.md', 'authors/A/PROVENANCE_AND_SCOPE_002.md',
    'authors/A/CENTERING_ACTUAL_RANGE_CHECK.md',
    'authors/A/EARLY_PLANE_ACTIVATION_AND_ENDPOINT_RANGE.md',
    'authors/A/ATTEMPTS_AND_FAILURES.md', 'authors/B/PROOF.md',
    'authors/B/BENT_NECK_RESONANT_LOAD_ATTACK.md',
    'authors/B/PROVENANCE_AND_SCOPE_CORRECTION_01.md',
    'authors/B/ATTEMPTS_AND_FAILURES.md', 'authors/C/PROOF.md',
    'authors/C/NODAL_UNIQUENESS_ATTACK.md', 'authors/C/INCOMING_AND_ALTERNATIVE.md',
    'authors/C/ENDPOINT_UNIQUENESS_SCOPE.md', 'authors/C/RADIATING_ADJOINT_PAIRING.md',
    'authors/C/RADIATING_MOMENT_COUNTERTEST_ADDENDUM.md',
    'authors/C/SCOPE_CORRECTION_001.md', 'authors/C/SCOPE_CORRECTION_002_CENTERED_RANGE.md',
    'authors/C/ATTEMPTS_AND_FAILURES.md',
]
reviewed = [{'path': name, 'sha256': digest(P / name)} for name in names]
roles = [
    {'kind': 'AUTHOR', 'id': '01a0fda3-9623-7e83-8477-1f154cd8eaa6', 'role': 'A'},
    {'kind': 'AUTHOR', 'id': '01a0fda3-96c0-7063-852d-30c21effa05c', 'role': 'B'},
    {'kind': 'AUTHOR', 'id': '01a0fda3-9776-7200-a661-fb2d11c55ea1', 'role': 'C'},
    {'kind': 'NONAUTHOR', 'id': '01a0fdc7-5134-78c1-aae9-ff85eb7008fa', 'role': 'R1'},
    {'kind': 'NONAUTHOR', 'id': '01a0fdc7-51df-7660-aff4-2e2cbfd5779d', 'role': 'R2'},
]

result = r'''# C100 — 解析截面返回：本轮结果与准确边界

CB：UNRESOLVED。SC：UNRESOLVED。本轮没有得到原单位平面波下的拓扑合法同数据障碍对，也没有证明两个完整类别的唯一性。成果等级是 **NO_NEW_TERMINAL_BRIDGE / 经两名独立非作者重建的研究检查点**，不是 fresh 接受的新终端定理。

实际起点是 C099 提交 `560a46045a1b415a566534b27744262057a8646d`。复用 C095 v003 的非恒相位 l=0,3 精确辅助双球种子及原局部截面；两件材料为严格嵌套球，属于 SC，但入射 q0 不是原 p。完整实际场、入射与出射分解及每一步函数空间条件见 [主推导](GLOBAL_RETURN_OR_OBSTRUCTION.md)。本轮未把旧小参数截面延伸到 t=1。

## 实际新增分析

1. **原平面波端点附近的真实退化与定心。** 沿实际精确仿射状态，完整实两壁算子满足 L(a_tr,b_tr)=(1-t)MR；含非零兼容控制时保留其全部附加项。在固定正解析宽度和所列算子上界下，这给出未定心逆的必要成本下界。共同平移核已有 C099 前件，本轮新分析是实际仿射退化率、完整定心分解及其代回返回方程。在假设存在的原平面波精确端点，定心前后**精确值域相同**，无需假定 Fredholm、闭值域或有限余核。去掉核方向不自动取得真实路径强迫的可解性。

2. **纠正一个可能的错误退出条件。** 对仿射入射，任意实中心 z 下，e^(-iz)q0(x+ze3) 在每个固定 X_L 中一致有界；乘以 1-t 后趋零。因此完整定心入射仍趋于 p，即使中心漂移无界。这个源范数问题已经处理；它不提供形状紧性、正解析宽度、逆估计或合法端点。两者必须分开。

3. **完整值域检验超出有限矩。** 完整壳特征场对所有整入射变化的复正交关系是自动的，不是新增物理矛盾。对真正强迫，仍需控制辐射伴随和近消灭子；仅消灭精确伴随核只给值域闭包。显示的 P0-P6 角函数反检验了指定有限矩推断，但没有实现成实际边界伴随，不能当作物理反例。

4. **实际尝试替代返回，而非停在平移公式。** 一个完整两模重调路径保持精确双球，却穿过共同相位点；此时全模实逆出现紧算子退化，有限定心和有限源列不能修复满射。路径本身仍存在，所以这不是不可延拓定理。提前加入完整平面波可避开精确共同相位，但所得只是前向估计和逆成本下界，没有上界。全角 Poisson 平滑路径在固定坐标有正确端点，却在明确无界定心下趋零而非 p；这是该输入方案的反检验，不是假称已有几何路径。

5. **原生连通物理实现与刚性竞争。** 对正厚度树状连接的明确几何，保留流体点的分隔球给出不随管径消失的真实壁迹误差下界，排除“接管同时保持旧中央场”的这一方案。直通盲腔只在其解析零柱面确实沿流体延伸到无穷时被原平面波排除；弯管避开该具体条件，但完整耦合方程仍把复模态系数固定为真实平面波载荷的响应，没有自由复加载，也未取得第二完整零壁。旧 C072/C073 Schur/泄漏方法和旧解析逃逸思想明确记作渊源。

6. **独立唯一性反攻击。** 辅助种子壳内有三条精确正则零曲线。单连通不提供无零相位提升；平面波入射密度的 L2 发散也不推出局部解析场失控。均未形成 CB/SC 一般排除。

## 真正剩余的第一条箭头

必须在实际精确变几何状态上，证明**完整定心真实路径强迫**属于完整实修正算子的精确值域，并给出足以累计的解析修正成本；同时保持正解析宽度、分离/不同性、嵌入与外域通道、完整零壁关系，并使所有额外入射控制在端点消失。本文没有证明这些条件，也没有证明它们必然失败。无接触、非嵌套等原题分支没有归约到本路线。

唯一推荐决定：后续若获授权，先集中解决上述**实际强迫的定心解析值域—成本问题**，而不是继续输入平滑、自由模态调谐或数值下降。这个推荐是所选返回路线的关口，不是一般 CB/SC 化归；本轮不自动启动 C101。

## 证据与运行

两名独立非作者审查同一冻结包，逐项核对完整推导和所有64项清单绑定，均给出 CHECKPOINT。其报告为 [R1](topology_T005/reviews/R1/REPORT.md) 与 [R2](topology_T005/reviews/R2/REPORT.md)。两人没有重新认证 C095 历史有限区间证书或实际环面实现，不能把本轮一致意见当作那两项的重新验收。有限脚本只支持所列精确代数，打印注释、恒等式检查和全模文本证明分别记录。

fresh 实际调用0、返回0、在途0；NOT_SUBMITTED。没有新承重原题返回可提交，不为获得 correct 标签送审。NOT_FORMALIZED。新增浮点散射、MFS/配点、优化、扫描、大型区间穷尽均为0。旧失败和本轮修正保留。

同一拓扑 Goal 经实际支持接口回读为 paused；旧多组件 Goal 保持 paused 且内容不变。三名作者、两名非作者均实际关闭；同一主控回合 completed，客户端进程 exit0。实际结束时间 {{EXIT_TIME}}；最终本地核对 {{FINAL_OBSERVATION}}。后台全局队列 UNKNOWN，不承诺断线后观察。C064、本地分叉/index、旧证据、canonical 不改；PR91 不合并。归档和 CI 不提高数学证据等级。
'''

documents = {
    'TARGET_CONTRACT.md': r'''# C100 exact target and stage boundary

Read USER_TASK.md for the byte-preserved authorized task. Fixed k>0, fixed d and coefficient-one p=exp(ik d.x); full complex far field, every original sound-soft wall, actual outgoing scattered field, smooth bounded material and connected exterior. CB requires connected material and complete connected boundary; SC requires path-connected simply connected material with connected exterior. A smooth embedded ball is a valid special SC certificate; H1=0 alone is not a pi1 certificate. Neither target is solved here.

Same topology Goal/native 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611; no new Goal or lead. Old Goal 01a080e3-282a-72b1-9b37-66bc1ef76205 and old native remain frozen. Fixed baseline 560a46045a1b415a566534b27744262057a8646d; C095 v003 d7f9ef175a4f5cb9b2b5474d73e645a9c8bf7dd5 retains its prior internal nonformal candidate status.

T0=2026-10-02T17:17:34Z. Stop new discovery by T0+9h; hard end T0+12h, with independent-review and closeout reserve. These are maxima, not required duration. Three authors and two independent nonauthors actually used; native peak four including the lead. Existing requested mathematics Astra/ultra preserved; hidden backend UNKNOWN. No model test, install, configuration/DB update, restart, Device B, purchase, reset card, public release, expert contact or automatic C101.

Only additive private C100 archive and existing PR91/Issue89 reporting are authorized. Preserve C064, local divergent HEAD/index, canonical and frozen evidence. Publication is not mathematical promotion.
''',
    'RESULT.md': result,
    'RESUME.md': r'''# C100 saved resume — safely paused

CB/SC UNRESOLVED. Grade NO_NEW_TERMINAL_BRIDGE. Start from RESULT.md, GLOBAL_RETURN_OR_OBSTRUCTION.md, STATEMENT.md, PROOF.md and both exact independent reports. Do not restart history or infer an original-plane pair from the auxiliary seed.

Same Goal/native 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611 is actually paused; same native turn completed and helper exited0 at {{EXIT_TIME}}. Old Goal unchanged/paused. All five actual children closed. Fresh0; hidden upstream queue UNKNOWN. Actual requests and reads are preserved in FINAL_CONTROL_STATE.json and execution_evidence/. Stage scope is separate from the unchanged Goal objective and cumulative counters.

The unique next decision, only with further authorization, is source-specific centered analytic exact range and cumulative cost for the actual full forcing. Do not recycle uncentered translation, generic IFT/degree, density smoothing, finite moment freedom, connector thinning or C099 floating search as a terminal bridge. Keep all q-zero/divisibility, complete source, fixed p, geometry and endpoint-control obligations.

Frozen mathematical review packet CHECKSUMS.sha256=ff35cc0d06d03f1bd5ae08b668416e1113d2b7bf8ba54cd1a9156f8ca42fec3c. Main proof bytes are unchanged from independent review. Scope corrections and failed attempts accompany the packet; no inherited fresh acceptance. The independent reports do not re-certify historical C095 interval certificates or torus machinery.

Archive source parent is 560a46045a1b415a566534b27744262057a8646d. Actual new publication commit and immutable remote readback are recorded by runtime/publication/{PREPARED,PUBLISHED,REMOTE_READBACK}.json after publication. No automatic C101 or background monitoring promise.
''',
    'PAUSE_HANDOFF.md': r'''# C100 safe handoff

Save point: {{EXIT_TIME}}. Supported Goal readback is paused, same native turn completed, client process exit0; three author and two reviewer contexts completed and closed. Owned fresh requests: started0/returned0/pending0. Invisible service queues UNKNOWN. See FINAL_CONTROL_STATE.json for exact identities and actual receipts. Old Goal equals its pre-stage snapshot; old native was not resumed.

Research outcome: no original-p legal pair, no full CB/SC uniqueness, no new terminal bridge. Exact auxiliary double-wall analysis, full centering/source estimates, physically scoped competitor tests and two independent reports are saved. The first unresolved arrow is actual centered forcing exact-range/cost and a legal endpoint with vanished extra source controls. Do not equate inverse blowup to nonexistence or a finite moment countertest to a realized adjoint.

Preserve all original/frozen files, failed commands, signs and provenance corrections. Publication uses only an allowlisted additive C100 commit on the remote baseline, never the retained local C064 ancestor. Native and old Goal controls are distinct from Git publication status. C101 is not started and no scheduler is authorized here.
''',
    'ROUTE_SELF_REVIEW.md': r'''# C100 route assessment

The affine auxiliary-to-plane path was investigated beyond the old translation observation: full and reduced signs, barycenter quotient, actual centered source under unbounded shifts, all shell source compatibilities, radiating and near-adjoint tests, and possible extra controls were derived. The complete original forcing remains unproved in the analytic exact range. Centering removes a redundant coordinate but cannot supply attainable targets by itself.

An exact resonant retuning was followed to its common-phase degeneration and then tested against early full-plane activation; only lower inverse costs resulted. The exact path through a singular inverse demonstrates why one may not infer path nonexistence. A full Poisson-filter alternative was tested and rejected as a claimed drift-uniform repair. These are actual mechanism tests, not solely route names.

The connected implementation competitor compared separator-crossing positive connectors, straight blind indentations, and a bent finite neck with complete actual loading. The first two yield only their stated physical restrictions; the bent model has no freely assignable complex modal field and no second complete zero wall. Standard Schur/escape ingredients have historical antecedents. The independent uniqueness competitor found the seed's exact vortices and invalidated a blanket incoming-density cost argument; neither supplies general rigidity.

Decision: no terminal bridge was obtained. Do not spend another stage polishing the same source-coordinate or modal formulas. If continued by the user, the only recommended task is the actual source-specific centered analytic range/cost problem, with complete geometric margins and endpoint control disappearance. A proof of merely abstract Fredholmness, finite moment feasibility or closure-of-range orthogonality would not suffice. This is a route gate, not a claimed reduction of all CB/SC pairs.

Two independent reviews reconstruct the scoped research and qualify evidence; fresh and Lean were not used. The 12h maximum does not require unproductive iteration after these concrete boundaries are reached. No new stage is automatically dispatched.
''',
    'ARCHIVE_GUIDE.md': r'''# C100 private archive guide

Begin with RESULT.md. GLOBAL_RETURN_OR_OBSTRUCTION.md, STATEMENT.md and PROOF.md provide the complete scoped mathematical delivery; their detailed author dependencies, corrections, exact scripts and actual outputs are under topology_T005/. The immutable independent input is topology_T005/review_packet01/ and each nonauthor report, exposure, byte binding and reproduction is in topology_T005/reviews/R1/ or R2/. Read append-only scope/sign/provenance corrections with preserved drafts.

ROOT_ADJUDICATION.json records exact files read and the limited evidence grade. FINAL_CONTROL_STATE.json and execution_evidence/ contain actual supported status reads and role closures; raw native events, private transcripts and complete configurations remain local. Public full papers/downloads are not included; identifiers and file hashes document noncarrying retrieval. Mathematical outputs are retained under byte-exact text aliases where necessary, not silently discarded as logs.

The private publication helper uses a sole-parent commit based on 560a46045a1b415a566534b27744262057a8646d, an alternate index and a content allowlist. It does not rewrite the local branch/index, include the C064 ancestor, edit canonical or merge PR91. PREPARED.json/PUBLISHED.json/REMOTE_READBACK.json are post-freeze local receipts rather than self-referential entries in their own commit. Full immutable remote bytes are checked before final reporting. CI and publication have no mathematical acceptance meaning.
''',
}
for name in ('REUSE_MAP.md', 'GLOBAL_RETURN_OR_OBSTRUCTION.md', 'STATEMENT.md',
             'PROOF.md', 'ATTEMPTS_AND_FAILURES.md', 'REVIEW_COVERAGE.md',
             'COMPUTATION_ACCOUNT.md', 'DEPENDENCY_SCOPE.md'):
    # All relative detailed links belong to the byte-exact native subtree.
    documents[name] = ('# Root reading copy\n\nDetailed native-relative links in this document resolve '
        'from `topology_T005/`. The original bytes and all referenced dependencies are preserved there.\n\n'
        + md(name))

issue = '''<!-- A01-C100-T -->
C100 completed as a researched analytic boundary: **CB/SC UNRESOLVED; NO_NEW_TERMINAL_BRIDGE**.

From the exact nonconstant-phase auxiliary double-sphere family, this stage derived the actual affine translation degeneration, exact centered endpoint range equality and the complete affine source's convergence to the original plane under arbitrary real recentering. Centering does not prove source-specific range or cumulative inverse cost. A resonant-first alternative, early full-plane activation, full Poisson smoothing, and connected finite-neck implementations were actually tested; their complete proofs, countertests, signs and prior-contribution limits are preserved. No original-plane pair or general uniqueness theorem is claimed.

Two independent nonauthor reports reconstruct the same exact frozen packet and qualify their CHECKPOINT scope. They do not newly certify C095's historical finite certificate or torus realization. Actual fresh calls0; NOT_FORMALIZED. New floating scattering, MFS, optimization, scans and large interval enumeration0.

First open arrow and unique recommended next task: exact centered analytic range/cost for the actual complete path forcing, together with legal distinct endpoint geometry and vanishing extra controls. No automatic C101. Same topology Goal actually paused, same native turn completed, five children closed, client exit0; old Goal remains unchanged/paused. Hidden backend/queue UNKNOWN.

Exact archive commit: `{{HEAD}}` (sole parent `560a46045a1b415a566534b27744262057a8646d`).
[Result](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_100/RESULT.md)
 · [Full derivation](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_100/topology_T005/GLOBAL_RETURN_OR_OBSTRUCTION.md)
 · [Review R1](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_100/topology_T005/reviews/R1/REPORT.md)
 · [Review R2](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_100/topology_T005/reviews/R2/REPORT.md).

Private additive archival only; C064, the intentional local divergence/index, old evidence and canonical preserved. PR91 remains draft/open/unmerged. Publication and CI are not mathematical promotion.
'''
value = {
    'reviewed_by': 'root_adjudicator', 'grade': 'NO_NEW_TERMINAL_BRIDGE',
    'complete_derivations_and_failures_read': True, 'both_independent_reports_read': True,
    'source_privacy_reviewed': True, 'scope_and_prior_contribution_corrections_read': True,
    'reviewed_native_files': reviewed, 'reviewed_reports': reports, 'actual_role_rows': roles,
    'independent_review_scope': 'Both complete independent nonauthor packet reconstructions returned CHECKPOINT with source-specific qualifications; no new historical finite certificate/torus certification, no original-plane terminal theorem, no service verdict or formalization.',
    'terminal_gap': 'Actual centered full forcing exact-range/analytic cost beyond the old local chart, cumulative legal distinct geometry and vanishing endpoint source controls. No claim that failure of a uniform inverse prevents every exact branch.',
    'documents': documents, 'issue_comment': issue,
}
(H / 'FINALIZATION_INPUT.json').write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
(A / 'runtime/ROOT_FINAL_REVIEW_READ.json').write_text(json.dumps({
    'observed_utc': datetime.now(timezone.utc).isoformat(), 'reviewed_reports': reports,
    'reviewed_native_files': reviewed, 'original_targets': {'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED'},
    'scope': value['independent_review_scope'], 'formalization': 'NOT_FORMALIZED',
}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
print(json.dumps({'assembled': True, 'documents': len(documents), 'reviewed_reports': len(reports), 'Git_Goal_network_actions': 0}))
