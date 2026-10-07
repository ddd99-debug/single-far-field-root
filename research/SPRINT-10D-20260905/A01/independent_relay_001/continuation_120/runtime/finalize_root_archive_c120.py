"""C120 exact root closeout. No model, Goal, Git, or network mutation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

A = Path(__file__).resolve().parents[1]
H = A / 'runtime/publication'
G = Path(json.loads((A/'BOUNDARY.json').read_bytes())['native_workspace'])
P = G / 'results/c018_topology/T025'
E = A / 'runtime/native_execution_001'
BASE = '841dce2218deab3d83c0e605de682776b49066a4'
sha = lambda b: hashlib.sha256(b).hexdigest()
load = lambda f: json.loads(f.read_bytes())
now = datetime.now(timezone.utc).isoformat()

def write(name, value):
    f = A / name
    assert not f.exists(), str(f)
    f.parent.mkdir(parents=True, exist_ok=True)
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False, indent=2) + '\n'
    f.write_text(value.rstrip()+'\n', encoding='utf-8', newline='\n')

done = load(A/'ROOT_NATIVE_STAGE_COMPLETION.json')
preserve = load(A/'runtime/PRESERVATION_FINAL002.json')
ready = load(P/'FINAL_READY.json')
assert done['latest_mathematical_turn_status'] == 'completed'
assert done['actual_owner_process_exit_code'] == 0
assert done['all_C120_owned_roles_closed'] and done['owned_authors'] == 3 and done['owned_reviewers'] == 2
assert done['actual_goal_status'] == 'paused' and done['old_goal_unchanged_paused']
assert all(preserve[k] for k in ('HEAD_preserved','branch_preserved','index_preserved'))
assert not preserve['prior_native_mismatches'] and not preserve['configuration_mismatches']
assert ready['safe_to_pause'] is True
packet = P/'review_packet005'
binding_sha = sha((packet/'BINDING.json').read_bytes())
assert binding_sha == '3e3247b3a9731deef8e2eec43ee03a1d09a36443db21f9a2992819c516660d5c'
for row in load(packet/'BINDING.json')['files']:
    b = (packet/row['name']).read_bytes()
    assert len(b) == row['bytes'] and sha(b) == row['sha256']
report_shas = {}
for role, expected in {
    'R1': 'df513c92951fc63dec16193a85c55eac086e70a65e65c150f73b9c7817fef21c',
    'R2': 'e93d323c46deff2141b6913eae198cd4639880200270d5645339a35d01dc4cf2'
}.items():
    f = P/'reviews'/role/'REPORT_PACKET005.md'
    assert sha(f.read_bytes()) == expected
    report_shas[role] = expected
erratum_sha = sha((P/'ERRATA_AND_FINAL_QUALIFICATIONS.md').read_bytes())
assert erratum_sha == '79e79e58957ef20ff8806d09e819ca960b545aef91e567b36a9581837c68b798'
user_bytes = (A/'USER_TASK.md').read_bytes()
assert len(user_bytes) == 14287 and sha(user_bytes) == 'db7f2a66f4a30f27b17a7f2c26f4f8f6da548ee0fd4579484ee4ba5d4a03e926'
assert user_bytes == (A/'prompt_lineage/WEB_TASK_ORIGINAL.md').read_bytes()

write('RESULT.md', r'''C120 已执行；CB 与 SC 都保持 UNRESOLVED。本轮没有同一原单位平面波下的精确非对角同数据对、受控近根或新的受保护匹配范围。

固定原 k>0、d 和系数一入射 p(x)=exp(ik d.x)，归一化 y=k O^T x、Oe3=d。准确结果 A：对同一固定轴上的严格长旋转椭球

    D(z,f,a)={rho^2/[f^2(a^2-1)]+(y3-z)^2/[f^2 a^2]<1}, f>0, a>1,

完整复远场相等强制 z、f、a 全部相等。中心、焦距和大小均可变化，不要求小尺度、共焦、初始嵌套或简单特征值。证明的新部分是将每件材料自己的完整真实平面波响应实现为焦线段上的 L2 密度，支付任意指数阶角尾及两端对数可积性，再证明密度在开线段解析且非恒零，故其完整本质支撑确定焦段。相同焦段后的大小识别复用并重建旧共焦高阶能量论证。球极限 f=0、不同轴、共同外部材料以及一般 CB/SC 均不在该结论内。相对于定向读到的共焦前件有增量；全库首次与世界首次 UNKNOWN。

构造侧 B 使用完整真实壳，而非自由复加载。旧 0/3 共振圆壳经 r_A=a+sigma(epsilon)+epsilon mu、r_B=b+sigma(epsilon)+eta(epsilon)P3(mu) 及公共尺度 sqrt(lambda) 成为精确非球形、严格分离、球状的两件材料。完整质量/能量拉回、谱投影和真实法向给出完整轴对称两维特征空间的实基 u_epsilon,z_epsilon；原圆壳的全三维重数为八，未偷换为二。选定复特征场的一阶通量矩阵正定，因此单独这一正定判据不能完成物理匹配。

新增 C/D 将旧多项式平面波消去/出射通量接口代入这同一个实际壳族。对所选场，一个固定有限阶算子有负通量；进一步选全局偶多项式，使算子实系数，得到对整个物理轴对称特征空间的两项精确有符号关系：

    M_xx(partial_nu(Au+Bz))=Im(conjugate(A) B) S(epsilon), S<0;
    G_R(Au+Bz)=Im(conjugate(A) B) L_R(epsilon), L_R>0.

原单位平面波的实际响应必须同时满足 M_xx>0 与 G_R>=0，因而整个轴对称空间都不能成为真实外壁法向数据。这里保留全部壁、有限阶 Cauchy 迹、出射项、实际正质量和面积；即使系数相位依赖 epsilon 或趋于零，亦不作相位除法。由此排除该同一实际嵌套球状族的同远场。该小几何邻域原已由旧正问题连续性排除；新增的是物理符号机制，不是新的几何覆盖、更大保护范围或反例构造。

终端联系：A 限制一个完整 CB/SC 子类；B-C-D 说明在真实全空间匹配中，一阶正矩阵可以通过、但另一完整物理测试仍阻断。没有闭合原目标的第二零壁箭头。第一条仍未证步骤是：从一件材料的完整实际原平面波响应得到第二张不同、光滑闭合、非旋转椭球形的真实复零壁，并同时满足完整 Cauchy、出射、拓扑与正几何余量。

证据：三个作者及两个真正独立非作者已实际完成并正常关闭。两位审查者完整重建不可变 review_packet005 的 A/B/C/D，在声明的标准 PDE/谱论依赖层级没有发现承重缺口；这是独立非形式化审查。服务 NOT_SUBMITTED，Lean NOT_FORMALIZED。读证明时必须同时读单列 ERRATA_AND_FINAL_QUALIFICATIONS：D 第 28 行的非承重措辞过宽；任意多项式经减 R(e3) 都消去平面波，全局偶性另外保证实微分系数。两份实际返回已经分析该限定，原字节与旧拒绝均保留，未伪称替换证明获得审查。

唯一推荐决定：冻结当前有限源/长椭球生成器及被测试近圆壳族的自动延伸；今后另获授权的发现任务直接处理实际原平面波响应的完整非旋转椭球形第二零壁，而不要求探索前已存在逆或近根。本批不启动 C121。C119 的策略停止不是数学不可能。

运行终态：同一数学主控回合 completed，owner 正常退出 0，3 作者和 2 审查者实际正常关闭；同一拓扑 Goal 经支持接口设 paused 并回读，旧 Goal paused 对象未改，历史计数未重置。最后该接口观察见 ROOT_NATIVE_STAGE_COMPLETION.json。隐藏后端全局队列及旧句柄 34478 为 UNKNOWN，不承诺离线监控。

完整准确声明、证明和绑定：topology_T025/review_packet005/；真实返回：topology_T025/reviews/R1/REPORT_PACKET005.md 与 reviews/R2/REPORT_PACKET005.md；勘误：topology_T025/ERRATA_AND_FINAL_QUALIFICATIONS.md。归档及 CI 不提升数学等级。
''')
write('README.md', '''Read RESULT.md first, then topology_T025/review_packet005/STATEMENT.md and its full A-D proof/dependency files. Read topology_T025/ERRATA_AND_FINAL_QUALIFICATIONS.md together with the immutable packet. Two actual independent reports are in topology_T025/reviews/R1 and R2. VERIFICATION_STATUS.md binds them. ROOT_NATIVE_STAGE_COMPLETION.json and execution_evidence hold actual lifecycle receipts. This is private additive C120 only; CB/SC UNRESOLVED; no canonical or original-Goal promotion.''')
write('PAUSE_HANDOFF.md', f'''C120 SAFE PAUSE — CB/SC UNRESOLVED

Actual mathematical native turn {done['latest_mathematical_turn_id']} completed; owner exited 0. Same native lead/topology Goal {done['native_thread_id']} was set paused and read back at {done['actual_last_goal_observation_utc']}. Old Goal remains byte-equivalent paused. All three owned authors and two nonauthor reviewers have normal close receipts; owned pending is zero. Global backend queues, execution backend and legacy34478 UNKNOWN and untouched.

T0=2026-10-06T11:35:32Z; deadline=2026-10-06T23:35:32Z. Work stopped at mature math/review boundaries without filling time. No automatic C121. Preserve the original frozen history, C095, C064, canonical, local HEAD/index/fork and PR91 unmerged. C119 dynamic/second-predictor extensions remain frozen as strategy, not mathematical impossibility.

Recover from RESULT.md, immutable topology_T025/review_packet005, its separate erratum, two actual independent final reports, and ROOT_NATIVE_STAGE_COMPLETION.json. Auxiliary cap/Gram/translation/pole follow-through remains AUTHOR_RESEARCH. No original-plane exact pair, nearroot or new protected range. Any future work requires new explicit task authorization and should confront the complete second-wall gap directly.
''')
write('ROUTE_SELF_REVIEW.md', '''Discovery compared two purposes on fixed original-plane objects. Construction: full single-prolate focal representation, then finite-cap and second-zero-wall attempts. Rigidity: actual spectrally retuned shell and its complete physical normal data. No artificial auxiliary homotopy reachability was imposed.

The complete one-wall focal response enables a scoped injectivity theorem, but it does not supply an arbitrary closed second zero surface. Finite cap interpolation and growth estimates do not give full-wall matching. The shell realizes actual full eigenfields; selected first flux matrices pass, but a complete higher test defeats that selected field. Research continued after this intermediate result: a globally even test yields exactly opposed forms on the entire physical axial space, with no phase division. It was independently reviewed as a new object after earlier reports froze.

This clarifies a physical mechanism but does not create a new matching state or new geometric exclusion neighborhood, which old forward continuity already supplied. Stop extending this tested generator/shell merely to accumulate lemmas. One next decision: freeze automatic continuation here; future authorized discovery must directly address a complete nonspheroidal real complex-zero second wall for a known actual fixed-plane response with full source/topology/geometry control. UNKNOWN is not impossibility. No C121 dispatch.
''')
write('CONTRIBUTION_CORRECTION.md', '''Correctness, novelty and terminal contribution are separate.

A: relative to inspected exact C097/C106 confocal predecessors, the new carrying input is full original-plane focal density, complete endpoint/tail estimates and essential support identification when center/focus/size all vary. The confocal size step, separation theory and forward PDE are reuse/standard. C048 all-m/common-C confocal scope is different and is not blanket-subsumed. No corpus-wide/world-first claim.

B: old complete 0/3 seed, spectral correction and projection are reused/preparatory. The actual normal strict signed moment and selected positive first matrix form a concrete mechanism countertest; an eigenfield is not an independently assignable physical boundary load.

C/D: plane-annihilating polynomial flux and complete jet gluing have C087/standard antecedents. The new step substitutes the same actual perturbed shell field, then constructs one finite globally even test giving opposed exact signs on the entire axial space. This is not new geometric coverage beyond old forward continuity, not all full 3D eigenmodes or all positivity methods, and not a new protected range.

Packet002 scope defects and later repairs are retained with their original independent first reports. Final packet005 is separately byte-bound. Its PROOF_D line28 qualification is noncarrying, separately bound, and explicitly discussed in BOTH final reports: subtracting R(e3) kills the plane for arbitrary R; global evenness gives real differential coefficients. The installed Python path came from ROOT coordination, not new human approval. Auxiliary author records receive no A-D verdict. Services NOT_SUBMITTED; NOT_FORMALIZED; CB/SC UNRESOLVED.
''')
write('DEPENDENCY_COVERAGE.md', '''| Step | Status | Exact role and limit |
|---|---|---|
| Same fixed unit-plane wellposedness, Rellich, smooth traces, spectral projection | Standard/reconstructed | Complete actual exterior, not source freedom |
| C097/C106 confocal high-degree proof | Direct reuse | Size step after focal segment identified; inspected source scopes in ROOT_READ_SCOPE |
| C048 common-C/all-m confocal proof | Compared antecedent | Different scope, not claimed subsumed |
| Complete focal density and support | New A carrying step | All angular orders, endpoint integrability; no arbitrary second wall |
| C104 section1 exact 0/3 resonance seed | Direct reuse | Full seed E dimension8, axial dimension2, tail analytical |
| Real spectral/mass retuning | Standard/preparation | Same actual geometry and full fields, not free physical loading |
| Actual perturbed normal signed moment | New B mechanism | Selected field passes first positive matrix |
| C087 polynomial/jet radiation tests | Reuse/rederived interface | No omitted directed sources, full finite Cauchy gluing |
| Actual higher negative flux | New C mechanism | Selected scalar multiples physically excluded |
| Even finite test and whole axial factorization | New D mechanism | All complex coefficients, exact opposite signs, no new geometric neighborhood |
| Cap/Gram/translation/pole follow-through | AUTHOR_RESEARCH | Not covered by A-D independent reports |
| Original CB/SC terminal pair/nearroot | NOT ACHIEVED | Complete second real zero wall and legal full matching remain |

All carrying final files and source bindings are in topology_T025/review_packet005. Old verdicts are not proof premises. Historical byte copies establish provenance, not semantic reading or acceptance transfer. F040 is not silently inserted.
''')
write('ROOT_READ_SCOPE.md', '''Root read the complete web task, rh-workflow, applicable repository instructions, original Goal binding, C119 recovery/increment and current accurate statements and proofs. Final mathematical root read covers the entire bound packet005, prior packet repairs, both first independent reports (one truncated middle was explicitly recovered), both packet003 addenda, both packet004 and both packet005 reports, the final separate erratum and lifecycle records. Each read/source binding remains recorded natively.

Directed history: FULL C097 confocal proof and statement; C106 statement FULL at root, its complete proof FULL by independent author C (not relabeled root FULL); C048 A common-C proof FULL, the larger P2c combined read PARTIAL only; C087 HIGHER_ORDER_FOLLOWTHROUGH FULL; C104 section1 exact seed FULL (later material not carrying here); C014 whole relevant proof and C081 exact B4 scope FULL. Metadata/hash indexes and the 6100-file preservation census are byte guards, not mathematical reading or corpus novelty checks. Existing C107 aliases are used for directed lookup, not re-enumerated semantic audit.

Complete private role transcripts, configuration/account contents, raw source-read output, global event streams and cached corpora remain LOCAL_ONLY. Archive includes actual visible task/prompts/revisions, typed research/proof/evidence artifacts and bound read-scope records. Backend model identity and hidden queues remain UNKNOWN. Public primary Borges-Lai source is used only for the exact nonaxial literature distinction; no worldwide novelty audit was conducted.
''')
write('TOOL_AND_MATHEMATICAL_FAILURES.md', '''Runtime/tool failures are distinct from mathematical rejection. Existing fresh/search/memory permission denials were not retried or bypassed; no current verifier-service request was submitted. Original denial/error evidence and every earlier inaccurate scope/repair remain frozen.

Finite exact checks only: B's failed Python/SymPy entry (exit1) is preserved, followed by exact integer recurrence/angular checking; R1's unqualified Python failed9009, then successful exact BigInt JS; R2's unqualified entry failed1, then successful exact JS and installed bundled Python at 2026-10-06T12:39:06.66Z exit0. These check finite identities, not the analytic infinite tail. No new floating scattering, optimization, scan or numerical continuation.

Root archival generator's initial giant PowerShell here-string failed before process launch with Windows error206 (command/file name too long); no file or remote mutation occurred. The generator was subsequently created with the existing apply_patch tool, without permission/configuration changes. Ordinary absent-path/parser reads and truncated combined outputs are preserved as read/execution issues; full reads are only claimed after actual recovery.

Mathematical limits: finite cap interpolation is not full-wall realization; passing first flux matrices is not physical normal matching; auxiliary author applications do not inherit independent report scope. Packet002 overbroad symmetry/round-shell/positivity prose was narrowed in separately bound later packets, with original first reports retained. Packet005 D line28 has an explicit separately bound noncarrying qualification. These issues are not an original-conjecture impossibility proof.
''')
write('PUBLIC_LITERATURE_SCOPE.md', '''Directed primary-source comparison only: Borges–Lai 2020, arXiv:2005.01541, Theorem3.1 uses nonaxial incidence in its axisymmetric uniqueness setting. It is not imported as the axial theorem A nor a world-first certificate. Primary page: https://arxiv.org/html/2005.01541v1 . Existing spheroidal separation/coordinate literature is standard background, not current original-plane boundary matching. No private proof was uploaded to public search and no complete worldwide literature census was performed. World and whole-corpus novelty UNKNOWN.
''')
write('VERIFICATION_STATUS.md', f'''Selected immutable object: topology_T025/review_packet005; BINDING SHA256 {binding_sha}.

Two actual separate nonauthor native threads, fork=false, requested gpt-6-astra/ultra, reconstructed full A-D without peer verdict premises. R1 report SHA256 {report_shas['R1']}; R2 {report_shas['R2']}. Both report scoped informal correctness, with the already analyzed noncarrying D line28 qualification. Final erratum SHA256 {erratum_sha}. Original packets/reports/bytes remain unchanged; no replacement proof inherits review. Root adjudication accepts only this accurately limited informal object.

Fresh proof service: NOT_SUBMITTED (requests0), no denied-tool retry. Lean: NOT_FORMALIZED. Backend execution identity UNKNOWN; request configurations are not backend proof. Exact finite arithmetic checks do not certify infinite numerical tails; those are proved analytically. Archive policy/CI is not mathematical acceptance. CB/SC UNRESOLVED; original terminal pair, nearroot and new protected matching range NOT ACHIEVED.
''')
for f in ('RESULT.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','CONTRIBUTION_CORRECTION.md','DEPENDENCY_COVERAGE.md','ROOT_READ_SCOPE.md','TOOL_AND_MATHEMATICAL_FAILURES.md','PUBLIC_LITERATURE_SCOPE.md','VERIFICATION_STATUS.md'):
    assert (A/f).is_file()
original_resume = (A/'RESUME.md').read_bytes()
assert not (A/'RESUME_BOOTSTRAP_INITIAL.md').exists()
(A/'RESUME_BOOTSTRAP_INITIAL.md').write_bytes(original_resume)
(A/'RESUME.md').write_text('C120 mature closeout; CB/SC UNRESOLVED. Same native turn completed and topology Goal actually paused; old Goal unchanged. Read RESULT.md, PAUSE_HANDOFF.md, ROOT_NATIVE_STAGE_COMPLETION.json, immutable topology_T025/review_packet005 plus its separate erratum and two independent final reports. No automatic C121. Current private publication/readback receipts are runtime/publication; a commit is only claimed after real remote receipt.\n',encoding='utf-8',newline='\n')
write('ROOT_MATHEMATICAL_ACCEPTANCE.json', {
    'schema':'c120-root-mathematical-adjudication-v1','utc':now,'reviewed_by':'root_adjudicator',
    'decision':'SCOPED_INFORMAL_CORRECT_WITH_EXPLICIT_NONCARRYING_QUALIFICATION',
    'packet':'topology_T025/review_packet005','binding_sha256':binding_sha,
    'files':load(packet/'BINDING.json')['files'],'independent_final_report_sha256':report_shas,
    'separate_erratum_sha256':erratum_sha,'immutable_packet_changed':False,
    'service':'NOT_SUBMITTED','formalization':'NOT_FORMALIZED','CB':'UNRESOLVED','SC':'UNRESOLVED',
    'new_original_plane_pair':False,'controlled_nearroot':False,'new_protected_range':False,
    'new_D_geometric_coverage':False,'whole_corpus_firstness':'UNKNOWN','world_novelty':'UNKNOWN',
    'canonical_write':False,'Goal_complete':False,'automatic_C121':False})
write('STATE_DELTA.json', {'schema':'c120-state-delta-v1','baseline':BASE,'utc':now,
    'new_actual_single_wall_response_representation':True,'new_actual_shell_eigenfield_test':True,
    'new_original_plane_matching_pair':False,'controlled_nearroot':False,'new_protected_matching_range':0,
    'new_D_geometric_neighborhood':False,'CB':'UNRESOLVED','SC':'UNRESOLVED',
    'topology_goal_actual_status':'paused','old_goal_unchanged':True,'historical_counters_reset':False,
    'all_owned_roles_closed':True,'canonical_changed':False,'automatic_C121':False})
write('ROOT_ADJUDICATION.json', {'schema':'c120-root-final-archive-review-v1','utc':now,
    'reviewed_by':'root_adjudicator','baseline':BASE,'canonical_write':False,
    'source_privacy_reviewed':True,'complete_evidence_and_failure_history_reviewed':True,
    'minimal_historical_dependencies_reviewed':True,'scope_and_prior_contribution_corrections_read':True,
    'privacy_scope':'Typed research/proof/evidence and actual visible task lineage only; raw private transcripts/configuration/API snapshots/cached corpora excluded.',
    'mathematical_adjudication':'ROOT_MATHEMATICAL_ACCEPTANCE.json',
    'lifecycle':'ROOT_NATIVE_STAGE_COMPLETION.json','preservation':'runtime/PRESERVATION_FINAL002.json',
    'immutable_old_evidence_modified':False,'world_firstness_claim':False,'Goal_complete':False})

# Amendments are the actual visible ROOT coordination texts, not hidden instructions.
amendments=[]
for ret in sorted(E.glob('CONTROL_RETURN_*.json')):
    source = E/'control'/ret.name.replace('CONTROL_RETURN_','CONTROL_')
    if not source.exists():
        candidates = list((E/'control').glob('*'+ret.stem[len('CONTROL_RETURN_'):]+'.json'))
        if len(candidates)==1: source=candidates[0]
    assert source.exists(), str(source)
    amendments.append({'actual_source':str(source.relative_to(A)),
        'source_sha256':sha(source.read_bytes()),'actual_revision':load(source),
        'return':str(ret.relative_to(A)),'return_sha256':sha(ret.read_bytes()),
        'return_record':load(ret),'origin':'ROOT coordinator/author; not new human task or independent review'})
write('prompt_lineage/AMENDMENTS_FINAL.json', {'schema':'c120-actual-root-amendments-v1','amendments':amendments,
    'hidden_instructions_included':False,'acknowledgement_id':'NOT_CAPTURED_BY_WRAPPER; original actual request/return metadata retained'})
write('prompt_lineage/TASK_TO_RESULT.md', '''Actual same native lead T025 -> final packet005 A-D, separate erratum and final safe-ready. Three actual independent author requests -> A physical focal/static construction, B real perturbed shell/full-normal test, C directed antecedent/physics attack; complete actual visible prompts and returns are natively frozen. All were normally closed before nonauthor spawning. ROOT007 authored the selected higher flux extension; ROOT009 authored the full axial opposite-sign proposal; lead rebuilt each into separately frozen carrying proofs. These are authorship, not independent acceptance.

Independent R1 and R2 fork=false requests -> first report, separately bound packet003 repair addendum, packet004 C report, final packet005 D report. Each later new packet was sent after both earlier reports froze. No peer-verdict exposure was used as a proof premise. Both final returns explicitly cover the noncarrying line28 distinction. Exact actual args/returns, hashes and read-scope records are in topology_T025/prompt_lineage and reviews. ROOT coordination path support is not a new human authorization. No service verdict or Lean proof is fabricated.

Owner visible finite-entry/start/steer/Goal-get/set requests -> native completion, actual pause readback, normal owner exit and all-role close receipt. Actual owner RPC bytes are separately frozen; raw native resume transcript is LOCAL_ONLY with metadata/hash. Main/web task originals and revisions stay byte-bound. No new Goal/controller, old-counter reset or C121.
''')
lineage=[]
for f in sorted((A/'prompt_lineage').rglob('*')):
    if f.is_file(): lineage.append({'path':f.relative_to(A).as_posix(),'bytes':f.stat().st_size,'sha256':sha(f.read_bytes())})
write('prompt_lineage/SOURCE_MANIFEST_FINAL.json', {'schema':'c120-final-visible-prompt-lineage-v1',
    'utc':now,'baseline':BASE,'visible_root_lineage':lineage,
    'native_child_originals':'topology_T025/prompt_lineage, copied byte-exact by curation',
    'hidden_instructions_or_private_transcripts':False})

root_documents = [
 'USER_TASK.md','USER_AUTHORIZATION.md','NATIVE_STAGE_PROMPT.md','CURRENT_GOAL_OBJECTIVE.md',
 'BOUNDARY.json','INPUT_MANIFEST.json','CURRENT_STAGE_REGISTRATION.md','ROOT_NATIVE_STAGE_COMPLETION.json',
 'README.md','RESULT.md','PAUSE_HANDOFF.md','ROUTE_SELF_REVIEW.md','CONTRIBUTION_CORRECTION.md',
 'DEPENDENCY_COVERAGE.md','ROOT_READ_SCOPE.md','TOOL_AND_MATHEMATICAL_FAILURES.md','PUBLIC_LITERATURE_SCOPE.md',
 'VERIFICATION_STATUS.md','ROOT_MATHEMATICAL_ACCEPTANCE.json','STATE_DELTA.json','ROOT_ADJUDICATION.json',
 'RESUME.md','RESUME_BOOTSTRAP_INITIAL.md']
publication_sources = [
 'runtime/initialize_stage.py','runtime/read_native_state.py','runtime/launch_native.py',
 'runtime/snapshot_remote.py','runtime/check_preservation.py','runtime/capture_completed_native_receipts.py',
 'runtime/prepare_lifecycle_capture_c120.py','runtime/prepare_selected_dependencies.py',
 'runtime/finalize_root_archive_c120.py','runtime/prepare_archive_entries_c120.py',
 'runtime/publication/publish_stage.py','runtime/publication/c120_contract.py','runtime/publication/curate_stage.py']
runtime_receipts = [
 'T0_INPUT_RECEIPT.json','INPUT_SETUP_RECEIPT.json','ENTRY_ADAPTATION.json',
 'UNCHANGED_NATIVE_CONFIG_SOURCES.json','LIFECYCLE_CAPTURE_ENTRY_ADAPTATION.json',
 'PRESERVATION_INTERIM001.json','PRESERVATION_FINAL002.json',
 'native_execution_001/SUPPORTED_LIFECYCLE_BINDING.json','publication/SNAPSHOT_RECEIPT.json',
 'publication/ARCHIVE_ENTRY_ADAPTATION_C120.json']
for name in root_documents + publication_sources:
    assert (A/name).is_file(), name
for name in runtime_receipts:
    assert (A/'runtime'/name).is_file(), name
write('runtime/publication/ROOT_FINAL_MANIFEST.json', {'schema':'c120-root-final-manifest-v1',
    'baseline':BASE,'root_documents':root_documents,'publication_sources':publication_sources,
    'runtime_receipts':runtime_receipts,'old_evidence_or_C064_included_as_new_changes':False})
write('runtime/publication/PR_ADDITION_TEMPLATE.md', '<!-- A01-C120-T -->\nC120: #89; CB/SC UNRESOLVED.')
prefix='research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_120'
url='https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/'+prefix
write('runtime/publication/ISSUE_COMMENT_TEMPLATE.md', f'''<!-- A01-C120-T -->
C120 finite fixed-plane static matching stage. CB and SC remain UNRESOLVED; no exact distinct same-data pair, controlled nearroot or new protected matching range.

A proves complete original-unit-plane farfield injectivity for SAME-axis strictly prolate materials parallel to d, allowing center, focal length and size all to vary. The new targeted increment is the complete actual focal density, endpoint/all-order estimates and full essential-support identification; the confocal size step is reused. Spheres, different axes, common external materials and general CB/SC are not claimed. Whole-corpus/world novelty UNKNOWN.

B realizes one exact perturbed round shell and its full axial eigenfields with a positive first flux matrix. C/D substitute that same actual object into higher radiation tests; one fixed globally even plane-annihilating operator gives an exact form opposite to the physical positive xx moment on the ENTIRE axial eigenspace. Hence this actual nested ball-like family cannot match the original plane. This is a physical mechanism test, not new geometric coverage: old forward continuity already excludes a small neighborhood of the round limit. No arbitrary physical loading, finite-mode match or auxiliary-plane return is claimed.

Two actual independent nonauthor reports reconstructed immutable packet005 A-D at the declared standard PDE/spectral level. Both explicitly analyzed the noncarrying PROOF_D line28 qualification, separately bound without replacing the original bytes. Fresh service NOT_SUBMITTED; Lean NOT_FORMALIZED. Auxiliary author follow-through and old reports retain their original scopes. Archive/CI does not promote mathematics.

First original gap remains a complete distinct smoothly closed nonspheroidal REAL complex-zero wall of a known own-wall actual original-plane response, with full Cauchy/outgoing/topology/positive-geometry compatibility. One next decision: freeze automatic current focal-generator/tested-shell extensions; future expressly authorized discovery directly targets this complete second wall. No C121.

Same native mathematical lead completed normally, all 3 authors and 2 reviewers normally closed. Same topology Goal actually set/read paused; old Goal paused unchanged, counters preserved. Hidden queues/legacy34478 UNKNOWN and untouched. C064, local fork/HEAD/index, frozen history and canonical preserved; PR91 remains draft/open/unmerged.

Private additive commit: `{{{{HEAD}}}}`. [Root result]({url}/RESULT.md); [complete accurate packet]({url}/topology_T025/review_packet005/STATEMENT.md); [separate erratum]({url}/topology_T025/ERRATA_AND_FINAL_QUALIFICATIONS.md); [actual review status]({url}/VERIFICATION_STATUS.md).
''')
print(json.dumps({'status':'ROOT_CLOSEOUT_FROZEN','root_document_count':len(root_documents),
    'mathematical_object':'review_packet005 plus separately bound erratum','CB':'UNRESOLVED','SC':'UNRESOLVED',
    'actual_goal_status':'paused','remote_mutations':0,'Git_mutations':0}))
