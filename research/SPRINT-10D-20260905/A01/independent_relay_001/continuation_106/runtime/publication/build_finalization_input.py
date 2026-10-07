"""Record C106 root's exact reviewed mathematical and publication scope.

This creates input for the already established additive archive finalizer. It
does not start mathematical work, change any Goal, or issue a remote write.
"""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

H = Path(__file__).resolve().parent
A = H.parents[1]
G = Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
P = G/'results/c018_topology/T011'
sha = lambda raw: hashlib.sha256(raw).hexdigest()
load = lambda path: json.loads(path.read_bytes())
def row(name):
    return {'path': name, 'sha256': sha((P/name).read_bytes())}
def write_json(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')

assert load(A/'runtime/native_execution_001/PROCESS_EXIT.json')['exit_code'] == 0
assert load(A/'runtime/FROZEN_BOUNDARY_READBACK.json')['all_exact']
assert load(A/'runtime/PRIVACY_PREFLIGHT.json')['all_clear']
assert load(A/'runtime/ACTUAL_C106_REQ1_BINDING.json')['actual_verdict'] == 'correct'
reports = [row('reviews/R1/REVISED_PACKET02_REPORT.md'), row('reviews/R2/REVISED_PACKET02_REPORT.md')]
names = ['packet02/STATEMENT.md','packet02/FULL_PROOF.md','packet02/PROOF_A.md',
    'packet02/PROOF_B.md','packet02/PROOF_C.md','packet02/dependencies/torus_operator.tex',
    'packet02/DEPENDENCY_SCOPE.md','packet02/BINDING.json','packet02/DIFF_AND_SCOPE.json',
    'verification01/ACTUAL_RETURN.json','verification01/ACTUAL_CALL_RETURN_BINDING.json',
    'verification01/ASSESSMENT.json','RESULT.md','RESUME.md','PHYSICAL_RETURN.md',
    'BRANCH_DELTA.md','ROUTE_COMPARISON.md','ROUTE_SELF_REVIEW.md','REVIEW_COVERAGE.md',
    'REUSE_MAP.md','REPRODUCTION.md','COMPUTATION_ACCOUNT.md','LITERATURE_ACCOUNT.md',
    'ATTEMPTS_AND_FAILURES.md','CONTRIBUTION_CORRECTION004.md','ROLE_EXPOSURE.md',
    'REQUEST_RECORD.json','PROCESS_STATE.json','FINAL_READY.json',
    'authors/A/ATTEMPTS_AND_FAILURES.md','authors/A/COUNTERTESTS_002.md',
    'authors/A/SOURCE_AND_EXPOSURE.md','authors/B/ATTEMPTS_AND_FAILURES.md',
    'authors/B/RESULT.md','authors/C/DERIVATION_001.md','authors/C/RESULT.md',
    'authors/C/ATTEMPTS_AND_FAILURES.md','authors/C/DEPENDENCY_SCOPE.md']
reviewed = [row(name) for name in names]
write_json(A/'runtime/ROOT_FINAL_REVIEW_READ.json', {
    'schema':'c106-final-root-read-v1','observed_utc':datetime.now(timezone.utc).isoformat(),
    'classification':'ROOT_AUTHOR_ADJUDICATION_NOT_NONAUTHOR_REVIEW',
    'reviewed_native_files':reviewed,'reviewed_reports':reports,
    'earlier_receipts':['ROOT_CARRYING_SOURCE_READ_RECEIPT002.json','ROOT_PACKET_BOUNDARY_READ.json','ROOT_REVIEWED_PACKET02_READ.json'],
    'read_method':'Complete mathematical contents and failures read in this continuing conversation; A/B/source unchanged equivalence and full assembly verified. Hashes record identity and are not a substitute for reading.',
    'frozen_sources_not_modified':True,'worldwide_novelty_asserted':False,
    'local_scope_and_terminal_contribution_distinguished':True})
write_json(A/'runtime/ROOT_OPERATIONAL_FAILURES.json', {
    'schema':'c106-root-operational-failure-account-v1','mathematical_rejections':0,
    'actual_service_errors':0,'preserve_native_role_failures':'topology_T011/ATTEMPTS_AND_FAILURES.md and each role account',
    'current_root_navigation_failures':[
        'Initial optional source paths omitted underscores; exact actual inventory resolved them (previous receipt).',
        'Root note003 first optional copy addressed data/T011 as a directory; it was not one. FileNotFound preserved in ROOT_NOTE_STAGING_ERROR003.json; exact T011.refs staging succeeded without modifying old inputs.',
        'Final optional reads for native CONTRIBUTION_MAP.md, DEPENDENCY_COVERAGE_TABLE.md and LOCAL_ONLY_INVENTORY.json failed because those files do not exist in T011. Actual files are REUSE_MAP.md, CONTRIBUTION_CORRECTION004.md and ARCHIVE_SCOPE_AND_ALIASES.json. No theorem or missing response was invented.',
        'An aggregate file inventory display was truncated; no proof claim depended on that inventory. Complete substantive failure/exposure files were subsequently read in bounded separate calls.'
    ],'new_environment_installation_or_configuration_change':False})

gap = ('A source-specific, attainable complete two-wall matching/correction mechanism for lawful connected materials, '
       'with the original coefficient-one plane, all wall responses and infinite tails, '
       'and positive cumulative geometry/source margins. No such P1 bridge, P2 endpoint or H1 range was proved.')
next_decision = ('Stop extending the tested thin Gaussian, fixed-tube large-radius torus and amplitude-normalization routes. '
    'Any separately authorized next stage should concentrate on one positive-thickness whole connected device, '
    'with no shared exposed wall, and derive its source-specific complete physical matching/feedback control '
    'before attempting to transfer a root or degree. This is a research decision, not an established inverse.')
result = '''# C106 结果与实际作用

CB：UNRESOLVED。SC：UNRESOLVED。本轮等级为 **NO_NEW_TERMINAL_BRIDGE**。
保留 C105 的 G1；没有取得 P1（新物理桥）、P2（终端）或 H1（新保护范围）。

研究从同一原单位平面波的真实完整响应出发，而非默认继续旧仿射同伦。
设 y=k O^T x、Oe3=d，e_delta=exp(-((omega3-c)/delta)^2)。
两个完整径向材料族分别取：

1. R1=b+H e_delta，R2=b+h+H e_delta，固定 b,H,h>0、0<c<1。
2. R1=b+H e_delta，R2=b+h+(H-h+delta)e_delta，固定 b,h>0、H>h、0<c<1，0<delta<1。

每个正 delta 给出完整光滑球状材料、连通的整个边界与外域，严格嵌套、彼此不同，故同时满足 SC 和 CB。
全部鼓包、过渡和原球壁均在真实声软问题中。固定上述参数后，证明存在 delta_*、epsilon_*>0，
使充分小的正 delta 上完整复远场差的 L2(S2) 范数至少为 epsilon_*。
阈值是存在性结论，没有给出数值，也没有证明随参数退化的统一界。

新增承重步骤是：在固定能量空间中保留连接片的双侧零迹，证明真实完整场的最终统一逆界、
强 H1 收敛和完整远场收敛。第一族由暴露的片尾与原平面波冲突。
第二族的外缘仅在极限中对齐，片尾论证失效；新证明从完整第二球壁零迹和圆锥侧零迹出发，
用完整球冠 Dirichlet 角谱严格消去全部高阶模，再在真实流体圆锥内传播有限剩余径向和。
该和沿射线为 O(1/r)，与原总场 exp(i r omega3)+O(1/r) 冲突。
极限片不是原题合法障碍；结论回到充分小但正厚度的光滑有限材料。

独立竞争的实心环面对（管半径 1、2，共同大主半径 R）是 CB 而非 SC。
完整真实响应的分离目标迹误差为 O(R^(-1/2))，其非零三阶子午系数排除同数据。
但这一大 R 排除已被薄壳能量机制覆盖：
lambda1 >= pi^2(R-2)/(2(R+2)) >= pi^2/6>1（R>=4）。
因此只保留为响应估计与方法校准，不登记为新的 CB 刚性；没有 R 统一远场范数下界。

H 作者使用实际 C105 分支状态 s0=s*/4。场振幅归一化造成的逆因子收益被真实强迫、
实壁速度、源中心及重心响应抵消；没有扩大旧 SECTION。
c_sec=0 仍留下 (1-t)q_z+t p，不是原平面波端点。
H 是作者研究反检验，未送 fresh，不继承本轮 A/B/C 接受。

准确声明及完整证明是 STATEMENT.md、PROOF.md，均与 packet02 字节相同。
两位独立非作者分别重建完整扩展对象；一次真实 fresh 于 2026-10-03 19:19:14Z 提交，
19:29:43Z 返回 correct，critical_errors=[]、gaps=[]。
实际请求及返回已与同一主控事件、精确声明和 90188 字节完整证明逐字节绑定。
这是非形式化数学审查，NOT_FORMALIZED；未运行 Lean。接受仅覆盖指定三项测试，不代表全类唯一性或构造成功。

第一条仍未证的箭头：''' + gap + '\n\n唯一下一决定：' + next_decision + '''

真实收尾：同一拓扑 Goal 经支持接口回读 paused；原生主控正常退出码 0（{{EXIT_TIME}}）；
三位作者、两位审查者均实际完成并关闭，一次验证已返回、所属请求 0 在途。
旧 Goal 字节相同且仍 paused，旧历史计数未清零。受保护的 2967 个旧文件与四份配置源保持不变。
没有模型测试、新浮点散射、优化、扫描、数值继续、大型区间穷尽、自动 C107 或 canonical 晋升。
私人归档及 CI 另记，不构成数学验收。
'''

docs = {
 'RESULT.md':result,
 'STATEMENT.md':'', 'PROOF.md':'',
 'DEPENDENCIES.md':(P/'packet02/DEPENDENCY_SCOPE.md').read_text(encoding='utf-8')+'''\n
## Contribution and execution boundary

ROOT_CONTRIBUTION_CORRECTION004.md and topology_T011/CONTRIBUTION_CORRECTION004.md qualify B as classical thin-shell calibration. They are noncarrying author contribution analysis, not a new service-reviewed proof. The unchanged packet02 source/proofs remain exact.
C105 G1 is reused only in the separate H diagnostic, not in A/B/C. C101 is ancestry only for C. The root's C proposal is root-authored research delivered to the lead, not a mathematical proposition supplied by the human user. Complete original records remain intact.
''',
 'ROUTE_COMPARISON.md':(P/'ROUTE_COMPARISON.md').read_text(encoding='utf-8')+ '\nRoot next decision: '+next_decision+'\n',
 'PHYSICAL_RETURN.md':(P/'PHYSICAL_RETURN.md').read_text(encoding='utf-8'),
 'BRANCH_DELTA.md':'''# Actual branch delta relative to C105

C105 G1 is preserved with its original complete infinite-tail, exact state and local branch scope. No H1 or G2 is claimed. The current H attempt used s0=s*/4 on the existing actual arc. Its complete scalar normalization/source test and exact rejected implication are in topology_T011/authors/C/DERIVATION_001.md and ATTEMPTS_AND_FAILURES.md. No new t interval, t=1/2, t=1, or graph-outside-SECTION state was established.

The original-p P lane was compared independently through whole ball-like radial materials and whole solid tori. It produced two scoped thin-web full-response exclusions and one response calibration, not a return mechanism. P1/P2/H1 remain false. No fourth author, second lead or new Goal was created.
''',
 'REVIEW_COVERAGE.md':(P/'REVIEW_COVERAGE.md').read_text(encoding='utf-8')+'''\n
## Root event-level binding

execution_evidence/ACTUAL_C106_REQ1_BINDING.json binds item exec-868107c3-be45-4a8a-a020-0ffc61d574e8 on the SAME native UUID/turn to packet02 STATEMENT and FULL_PROOF, with exact archived content AND structuredContent. The call started 19:19:14.121431Z and returned 19:29:43.212087Z. Issued1/returned1/pending0.
Two actual distinct nonauthor native contexts are observable. The service summary mentions three internal reviews, but their backend identities/counts are UNKNOWN; this is not a claim of three additional native reviewers. Root's own notes and reading are author/adjudicator work, never a third independent report.
All old first reports and packet01 remain unchanged. The required transformation metadata exposed removed author outcome strings, disclosed by both reviewers; do not describe this as perfectly blind review. No peer or service verdict was a mathematical premise.
''',
 'CONTRIBUTION_MAP.md':'''# Mathematical contribution and terminal coverage

| Item | Actual contribution | Reuse / ancestry | Terminal effect |
|---|---|---|---|
| A | Full fixed-domain zero-extended field/far-field convergence with screen traces; exposed ray prevents limit matching and gives a finite-width gap | Standard coercive/compact convergence ancestry; full specialized proof supplied | Excludes one fixed-parameter thin connected radial family; no P1/P2 |
| C | Changed coincident-limit-rim geometry; full sector traces, complete cap spectrum, forced high-mode elimination, actual-cone propagation and decay contradiction | A energy framework hypotheses rechecked; C101 not carrying | Excludes a second thin SC/CB family despite absent exposed tail; no general CB/SC rigidity |
| B | Full finite-R density response and separated-target O(R^-1/2) error with actual plane | Four exact C095 torus source blocks | Calibration: large-R unequal-data conclusion already thin-shell excluded; no new CB uniqueness |
| H | Exact scalar-normalization/source/center countertest at actual C105 state | C105 complete G1 at original local scope | No H1, no new protection; does not refute all continuation |
| Review/archive | Two independently reconstructed revised-object reports and one exact actual fresh return | No old verdict used as premise; originals preserved | Scoped informal acceptance only; NOT_FORMALIZED; archive/CI do not promote terminal status |

P1=false, P2=false, H1=false. CB=UNRESOLVED, SC=UNRESOLVED. C105 G1 preserved. No worldwide first-result assertion.
''',
 'REPRODUCTION.md':(P/'REPRODUCTION.md').read_text(encoding='utf-8'),
 'ROUTE_SELF_REVIEW.md':(P/'ROUTE_SELF_REVIEW.md').read_text(encoding='utf-8')+'''\n
## Root final contribution decision

The B mathematical proof is retained without demotion of its scoped review. Its unequal-data conclusion was already covered by the complete thin-shell Poincare argument, so its contribution is calibration. A/C do not supply a topology-compatible physical return; their positive gap precludes using these thin fixed-parameter regimes as approximate matching candidates. No inference rules out all geometries, all positive widths, varying parameters or all H paths. End now at NO_NEW_TERMINAL_BRIDGE rather than padding the batch with old local tools.
''',
 'PAUSE_HANDOFF.md':'''# Actual safe handoff — C106

Same topology Goal/native UUID: 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611.
Same completed native turn: 01a102f1-1ea1-7d73-b01f-ad23dcd39cbb.
The supported Goal pause/readback is in execution_evidence/native_execution_001; the native process exited normally with code0 at {{EXIT_TIME}}. Both independent reviews and the one service call returned before FINAL_READY; all five children closed. Owned mathematical/verifier requests pending0, hidden global queue UNKNOWN.

Old Goal 01a080e3-282a-72b1-9b37-66bc1ef76205 remains byte-equal and paused; old mathematical lead was never resumed. Original topology objective, creation identity and historical counters are preserved. Current stage registration is separate from the unchanged objective. No automatic C107 or scheduled continuation.

Read RESULT, STATEMENT/PROOF, DEPENDENCIES, REVIEW_COVERAGE, CONTRIBUTION_MAP, then only necessary actual author/failure records. packet01 and first reports are immutable; packet02 is the exact accepted scoped object. H and correction004 are author records, not new fresh scope. Raw native private streams/configuration and full public corpora are LOCAL_ONLY. The archive is additive continuation_106 only, excludes C064 and does not reset the fork, merge PR91, modify canonical or publicly release.

CB=UNRESOLVED; SC=UNRESOLVED; C105 G1 preserved; no P1/P2/H1. Next decision: '''+next_decision+'\n',
 'RESUME.md':'''# C106 saved recovery point

Status: finite stage safely finished; same topology Goal actually paused and native process exit0 at {{EXIT_TIME}}. Latest root closeout observation {{FINAL_OBSERVATION}}. Do not automatically launch C107.

Same topology UUID 01a0fb2c-a632-7ac3-bb69-45d6ec7d9611; no new Goal/native lead. Direct input baseline277867aac075f0a6a9f4a4e3110963e00f26f08a. Local HEAD and remote author-branch divergence are intentionally preserved. Native problem c018_topology/T011, stored in the existing continuation_097/native/generation workspace; exact current archive topology_T011.

CB and SC remain UNRESOLVED. This is NO_NEW_TERMINAL_BRIDGE, with two scoped original-plane thin radial-family exclusions, full torus response calibration, and no new protection of C105. Read RESULT, accurate STATEMENT and complete PROOF, DEPENDENCIES, REVIEW_COVERAGE and actual service binding/return. Accepted proof SHA25666fe4ae0b08686269e3e3ec97fd5b30260e601f55125352e06957c343e727291. Later author applications do not inherit that acceptance.

The next open arrow is '''+gap+'\n\nUnique next decision: '+next_decision+'\n'
}
prefix = 'research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_106'
url = 'https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/'+prefix
issue = '''<!-- A01-C106-T -->
C106 — fixed-plane whole connected-material response and branch comparison.

**CB=UNRESOLVED; SC=UNRESOLVED. NO_NEW_TERMINAL_BRIDGE.** C105 G1 is preserved; P1/P2/H1 were not obtained. Original k,d and coefficient-one plane unchanged.

Two complete ball-like SC/CB radial families were physically tested. With e_delta=exp(-((omega3-c)/delta)^2), the first radii are b+H e_delta and b+h+H e_delta; the second are b+H e_delta and b+h+(H-h+delta)e_delta, H>h. At fixed positive finite data the full complex far-field difference has a positive lower bound for sufficiently small positive delta. All old/new walls, sphere outgoing modes and physical sources remain. Limit screens are proof objects, not admissible endpoints; thresholds are existential and not uniform under parameter degeneration.

The new carrying step proves actual zero-extended full H1/far-field convergence with retained conical traces and eventual uniform inverse, not small-volume transparency. In the second family the outer rims coincide only in the limit: the exposed-tail contradiction fails. Complete second-sphere/cone-side traces and the full cap spectrum instead force finite radial angular support; propagation only inside actual fluid gives O(1/r) and conflicts with the unchanged plane. No finite-mode approximation or auxiliary incident control is used.

The whole solid-torus comparison retains complete physical area/normal, response density and a separated-target O(R^-1/2) estimate. These devices are CB, not SC. Its large-R exclusion is **classical thin-shell calibration**, since lambda1>=pi^2(R-2)/(2(R+2))>1 for R>=4; it is not new CB rigidity and gives no R-uniform far-field norm gap. Original proofs/reviews remain unchanged; separate correction004 fixes the contribution label.

H used the actual C105 s0=s*/4 state. The proposed amplitude inverse gain cancels in actual forcing, real wall/source-center motion and core feedback. No new protection, t=1/2 or original-p endpoint. c_sec=0 still leaves (1-t)q_z+t p. H remains AUTHOR_RESEARCH outside fresh scope.

Two distinct independent nonauthor contexts reconstructed all packet02 claims. One actual service call started2026-10-03 19:19:14Z and returned19:29:43Z: **correct, critical_errors=[], gaps=[]**, bound to exact statement SHA25633c80298592b2b733a296db831a53b494d01a8dad3dde3a0647667f73d0d7d60 and complete 90188-byte proof SHA25666fe4ae0b08686269e3e3ec97fd5b30260e601f55125352e06957c343e727291. Scope only these specified tests; NOT_FORMALIZED, no Lean. No worldwide novelty assertion. Service-internal identities/backend UNKNOWN.

First open arrow: '''+gap+'''\n
Unique next decision: '''+next_decision+'''\n
Same topology Goal actually paused through supported readback; same native turn normal exit0; all3 authors/2 reviewers closed and owned service pending0. Old Goal remains paused unchanged, historical counters and2967 old files/four configurations preserved. No automatic C107, new floating scattering, optimization, scans, numerical continuation, large interval sweeps, C064 push, fork reset, canonical change, public release or PR91 merge.

Private additive commit {{HEAD}}. [RESULT]('''+url+'''/RESULT.md), [exact statement]('''+url+'''/STATEMENT.md), [complete proof]('''+url+'''/PROOF.md), [dependencies]('''+url+'''/DEPENDENCIES.md), [actual fresh return]('''+url+'''/topology_T011/verification01/ACTUAL_RETURN.json), [event-level binding]('''+url+'''/execution_evidence/ACTUAL_C106_REQ1_BINDING.json), [review coverage]('''+url+'''/REVIEW_COVERAGE.md), [actual control state]('''+url+'''/FINAL_CONTROL_STATE.json). Archive/CI is separate from mathematical acceptance.
'''
service_name = 'ACTUAL_C106_REQ1_BINDING.json'
inp = {'reviewed_by':'root_adjudicator','grade':'NO_NEW_TERMINAL_BRIDGE',
    'complete_derivations_and_failures_read':True,'both_independent_reports_read':True,
    'source_privacy_reviewed':True,'scope_and_prior_contribution_corrections_read':True,
    'actual_service_bindings':[{'file':service_name,'sha256':sha((A/'runtime'/service_name).read_bytes())}],
    'actual_fresh_status':'RETURNED_CORRECT_SCOPED','actual_fresh_verdict':'correct',
    'actual_role_rows':[], 'reviewed_reports':reports,'reviewed_native_files':reviewed,
    'local_result_grade':'Scoped physical A/C exclusions and B full-response calibration; H author-level failed protection test',
    'fresh_review_meaning':'One exact actual request accepted packet02 A/B/C only; not P1/P2/H1 or full CB/SC. Not formalized.',
    'independent_review_scope':'Two distinct nonauthor contexts independently reconstructed the complete revised packet02; preserved first reports; disclosed process-label exposure; no carrying repair or peer/service premise.',
    'terminal_gap':gap,'documents':docs,
    'byte_exact_documents':{'STATEMENT.md':'packet02/STATEMENT.md','PROOF.md':'packet02/FULL_PROOF.md'},
    'issue_comment':issue}
write_json(H/'FINALIZATION_INPUT.json', inp)
print(json.dumps({'root_review_recorded':True,'documents':len(docs),'scoped_fresh':'correct',
    'CB':'UNRESOLVED','SC':'UNRESOLVED','Git_remote_Goal_model_actions':0}))
