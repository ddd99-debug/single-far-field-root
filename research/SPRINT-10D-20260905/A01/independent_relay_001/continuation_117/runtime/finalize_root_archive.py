"""Freeze root's C117 closeout from real completed receipts; no RPC or remote write."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib
import json

A = Path(__file__).resolve().parents[1]
H = A / 'runtime/publication'
E = A / 'runtime/native_execution_001'
BASE = '2958c1110f73ee3bc1afc0edc7f8f4a035d5c5b6'
load = lambda p: json.loads(p.read_bytes())
sha = lambda b: hashlib.sha256(b).hexdigest()
now = datetime.now(timezone.utc).isoformat()
completion = load(A / 'ROOT_NATIVE_STAGE_COMPLETION.json')
preservation = load(A / 'runtime/PRESERVATION_FINAL002.json')
assert completion['latest_mathematical_turn_status'] == 'completed'
assert completion['all_C117_owned_roles_closed'] is True
assert completion['owned_authors'] == 3 and completion['owned_reviewers'] == 0
assert load(E / 'PROCESS_EXIT.json')['exit_code'] == 0
assert load(E / 'TOPOLOGY_GOAL_FINAL_READBACK.json')['goal']['status'] == 'paused'
assert load(E / 'OLD_GOAL_FINAL_READBACK.json') == load(E / 'OLD_GOAL_BEFORE.json')
assert preservation['prior_native_mismatches'] == []
assert preservation['configuration_mismatches'] == []
assert all(preservation[k] for k in ('HEAD_preserved', 'branch_preserved', 'index_preserved'))

def write(name, text):
    p = A / name
    assert not p.exists(), str(p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text.strip() + '\n', encoding='utf-8', newline='\n')

def save(name, value):
    write(name, json.dumps(value, ensure_ascii=False, indent=2))

write('RESULT.md', r'''
# C117：有限研究结果与真实收尾

**没有新增几何或增广状态；没有新增零控状态；没有超出全部旧保证范围的新完整保护区间；辅助入射没有消失。CB 与 SC 分别仍为 UNRESOLVED。**

本轮实际续用了同一拓扑主控和三个独立原生作者上下文。研究对象是旧截面在 t_b=tau_old/4 的已证真实正状态、固定初始标签及自然控制漂移，不规定 c_s=-c、c_s=0 或显式平面波列消失。

完整入射始终是 I=(1-t)q0+t p+c_1Q_1+c_2Q_2；两个完整球状材料严格嵌套，保留全部无限模、源、真实壁响应与离零运输。仅 U-I 出射。这是选定的 SC/CB 子类，不是一般目标的化归。

本轮主检验得到实际正锚点上的完整分解：

    R_*=Lw+R_red,
    X_*=-w+X(R_red),    k_*=ell(R_red).

控制提取器消去 Lw 时，完整几何响应仍返回 -w。故单独较小的控制交换子估计不能支付壁运动或累计几何代价。全部推导见 [A009](topology_T022/authors/A/009_ACTUAL_ANCHOR_FULL_RESPONSE_TEST.md) 及 [自然漂移](topology_T022/NATURAL_CONTROL_DRIFT.md)。

实际对偶与有限反馈检验保留变形误差、出射 DtN 虚部、两项 Q 的高模返回、两套面积、正锚点初始漂移及完整无限对偶缺陷。已有可支付估计仍限于旧域，没有建立足以进入新区域的改善。这是指定估计捷径的失败，不是所有增广延拓失败。

支持性结果是在指定实标签、有限控制预算与明确定义的球面前向扰动管内，完整源的加权常数通量有正下界。球面上的准确下界为 beta_round>17181/71000（0<=t<=1/2）；带全部源和离零误差后的守卫见 [前向常数](topology_T022/lead/007_SPHERICAL_FORWARD_CONSTANTS.md)。它不证明匹配族到达 t=1/2，不控制完整实逆或双低行，也不是控制漂移符号。常数仅由固定实际数据定义，没有数值评估或新匹配状态。

**证据等级：AUTHOR_RESEARCH。** 主控与外层数学重建不是非作者接受。新非作者审查0；新 fresh 请求0，NOT_SUBMITTED；NOT_FORMALIZED。没有成熟的新主承重对象，因此没有为标准等式或单标量守卫发仪式性审查。旧审查只按其原范围保留。

正确性限于写明条件的推导；全库首次性未判定；新实际覆盖增量0；尚无新的原题端点可达证据。源归一化、漂移和度数框架是复用，不登记为新机制。

**第一条未证箭头：** 对同一真实 R_red 和两项 Q 返回，取得完整 -w+X(R_red) 的有用几何/控制响应及非线性解析尺度估计，构造并保护一个超出全部旧充分保证范围的实际增广族。高低行、通量、正确重心、两极、离零运输、宽度、间隙和 reach 等累计预算都仍须支付。

**唯一推荐下一决定：** 下一次另行授权的有限探索，应集中在上述完整几何响应与全部 Q/对偶缺陷；停止单独优化控制交换子或标量通量，不要求探索前已有已验证逆或近根。

主回合实际 completed/error=null，所有三个自有作者均完成并有关闭返回；支持接口已暂停并回读同一拓扑 Goal，旧 Goal 完全不变且 paused。历史句柄34478、隐藏后端及全局队列仍 UNKNOWN。没有启动 C118。暂停、过程与字节保留分别见 ROOT_NATIVE_STAGE_COMPLETION、PAUSE_HANDOFF 和 execution_evidence。私有归档不改变数学等级或 canonical。
''')

write('ROOT_MATHEMATICAL_ADJUDICATION.md', r'''
# 外层数学裁决：限定实际范围

本文件是作者侧重建，不是 fresh verdict。C116 的特定反馈阻断及勘误原样保留；它们没有排除一般自由控制漂移。C105 全复参数、前向、状态及截面域均是旧覆盖，不能将实 u=.09 或 tau_old 当作整个旧边界。

在已取得的 S_b 上，D=U-U0、u_i=U0|wall_i、v_i=h_i nu_i+T_i。自身外域的精确式为 partial_n D=t N_iV-Lambda_i u_i，grad_tan D=-grad_tan u_i。将 u_i=a_i h_i-r_i 代入，得到 R_*=Lw+R_red，其中 w 含真实实 DtN、切向运输与 t_b h_i/(1-t_b)。R_red 保留实际 p 与 d_b.Q、出射虚部、曲面系数/面积、种子 Hessian、h Lambda r 和 T.grad r。绝不能仅因总场为零便删除非零分源的切向导数。

完整实响应因此给 X_*=-w+X(R_red)，k_*=ell(R_red)。控制配对消去形状值域，不代表完整形状响应变小。A009 的两源 P_b=p+d_b.Q 与 P_t=p+[c_b+(1-t)c'_b].Q 也不同；c 和 c' 均由同一个完整状态决定。

A010 的有限试验乘子包含实际相位、投影倒数、归一化和面积，E 的转置包含两壁面积。它的双交换子保留 all-degree 种子界及变形 epsilon_b H^(1/2) 误差，不推断有利符号。B007 保留 C(R)=Chat(R)+D h_R、K=Khat+D H_Q。只有独立支付 Khat 逆才可使用与 xhat 的比较；K 可逆不推出 Khat 可逆。完整对偶缺陷和两列高模返回不能由种子有限支持删除。

正锚点积分同时需要初始导数和已取得的整段：

    n_b.d(t)=|d_b|+t_b(1-t_b/t)n_b.d_t(t_b)
               + integral_tb^t (1-s/t)n_b.c''(s) ds.

目前没有新的整段或有符号边界证书。单独的交换子、种子二阶配对、通量守卫及有限控制范数均未补上这一点。

标量守卫使用自己的完整出射前向问题与全源（含 c.Q），真实材料法向/面积以及离零残差。C004、C013 与 lead007 只在明确的实管内给条件性正下界。没有证明该新定义保守半径涵盖 S_b，更没有证明超出全旧域或到达 t=1/2。其数据常数有限但未给定数值新半径。

数学身份式、支持性估计、已实际状态、保护增量和原 p 端点分开记录。本轮没有成熟 NEW 主承重对象，故不提交 fresh；不是宣布推导为假或原目标不可能。确切原稿、工具失败、有限算术输出、读回范围及旧依赖一并私有保存。
''')

write('VERIFICATION_DISPOSITION.md', '''
# 真实验证安排

新非作者0；新服务调用0；服务状态 NOT_SUBMITTED；形式化 NOT_FORMALIZED。
没有选择符合本轮主目标的成熟 NEW 主承重对象。有限支持性估计未产生新完整状态/域，因此依任务第10节不为其安排仪式性 fresh。
三作者交叉阅读、主控重建及外层数学核对均是作者侧工作。C116 FIRST_REPORT 和绑定只保留历史准确范围，不继承为 C117 verdict。
A 的十二项固定 BigInt 有理比较实际全为真；原 Python exit=1、空输出、原因 UNKNOWN，与随后 JS 源和实际返回分别保留。外层读了这些源和返回，未重跑。它们不是无限尾或完整正问题证书。无新增浮点散射、优化、扫描、数值继续或大型区间穷尽。
旧审批拒绝没有重试或绕过；没有伪造服务接受。字节验证、数学正确性、首次性、实际状态增量、端点贡献和发布检查严格分开。
''')

write('ROOT_READ_SCOPE.md', '''
# 外层真实阅读范围

FULL（当前回合实际分批读取，早先被截断的关键段另行补读）：用户任务；C116 要求的八项最短前件、两份 FIRST_REPORT/READ_SCOPE、实际 R1/R2 请求及输入绑定验证；C111 完整证明；C105 主数学正文1–1442行；C095 central 与 infinite_inverse；C112 off-zero；当前 lead001–007、A001/A003–006/A009/A010/A013、B001–008、C001–006/C010–013/C016、主合并数学/结果/恢复/复盘、当前作用域和实际关闭收据；A 的固定精确算术源/输出及失败记录。当前原生作者和 lead 的逐文件 FULL/PARTIAL/UNREAD 记录另存于 topology_T022。

PARTIAL：C105 追加可执行/字面 corpus 段未重审；C095 foundations 的整个旧文件未由外层在本轮独立重审，按原生准确读取与旧前提复用；C110 center 修复按当前依赖与作者全文记录使用。若某个宽泛批量读取的工具输出被截断，只把后续实际补读的部分计 FULL。

HASH/COPY_ONLY：970个输入别名、5616个旧原生文件与4个配置来源的字节冻结不等于语义阅读；依赖复制计划的旧声明、证书代码、输出及全部支持文件没有在本轮一律重跑/重证。不可从文件存在、hash相等或旧 correct 推出新命题接受。

UNREAD/LOCAL_ONLY：未调用的旧 corpus、C105 主数学正文后的附加 corpus，以及原生 raw source-read streams、LOCAL_MEMORY、完整私人会话、隐藏推理、原始配置、远端原始快照、账户/凭据及日志缓冲不进入数学接受或私有归档。UNKNOWN：实际服务端模型、历史34478和隐藏全局队列。

发布入口的当前 curator/contract、旧 publisher、适配及依赖计划已读；旧 C116 大型 finalizer 的读取截断，未直接复用，改用本轮独立收尾脚本。ROOT_ADJUDICATION 的 review 布尔项仅确认已选择归档证据、失败、隐私及依赖作用域，绝不表示全文库或所有证明获接受。
''')

write('PAUSE_HANDOFF.md', f'''
# C117 安全暂停恢复点

记录时间 {now}。统一 T0=2026-10-06T03:25:26Z；数学主回合 completedAt=1791260413，实际进程退出0。全部3作者关闭返回完成，当前自有在途0；非作者与 fresh 均0。
同一拓扑原生 UUID=01a0fb2c-a632-7ac3-bb69-45d6ec7d9611，主回合01a10f4a-3ffd-7bf2-805e-feabe79a4538；有限 turn 与 Goal 控制状态分别记录。Goal 无 resume 接口，未模拟激活；最终支持 thread/goal/set paused 并 get 读回。历史 Goal 01a080e3-282a-72b1-9b37-66bc1ef76205 完全不变，仍 paused。
最近数学/暂停真实读回在04:20:13 UTC，字节保留检查在04:23:53 UTC；不据此承诺后台持续观察。UNKNOWN 句柄34478和隐藏全局队列未探测、未关闭宣称、未强杀。
CB/SC UNRESOLVED；无新状态、新零控、新保护增量或原 p 端点。恢复时读 RESULT、ROOT_MATHEMATICAL_ADJUDICATION、完整原生 A009/A010/B007/lead007、作用域及旧依赖；不要从支持性通量界跳到匹配族存在。
唯一推荐研究决定是完整 -w+X(R_red) 与两项Q/对偶缺陷的实际代价；仅推荐，不构成下一阶段授权。不自动启动 C118，不重建 Goal/主控，不更改 canonical/冻结旧证据/本地分叉，不合并 PR91。
''')

write('ROUTE_SELF_REVIEW.md', '''
# C117 路线复盘

1. 自由漂移/完整归一化为复用或准备；本轮实际代入正锚点并检验控制与几何差异，未指定反馈律。
2. 有限对偶双交换子合法，但源列反馈和 deformed 缺陷加回后，旧可支付界未提供所需改善；不能只看有限低行。
3. 完整源的常数通量守卫完成了条件性估计，未接上完整实响应、非线性恢复或新状态。继续单独强化它不能取代主问题。
4. 本轮具体尝试已到可保存边界，无成熟 NEW 主承重对象；准确收尾而非消耗剩余时长，不将此变成一般不可能性结论。
5. 唯一下一决定：若另行授权，集中实际完整几何响应和 Q/对偶缺陷的估计及其真实非线性代价，不要求先有被验证的逆才允许发现研究。
''')

save('STATE_DELTA.json', {
    'stage': 'C117', 'baseline': BASE, 'new_augmented_states': False,
    'new_zero_control_states': False, 'new_protected_range': False,
    'whole_auxiliary_incidence_removed': False, 'CB': 'UNRESOLVED', 'SC': 'UNRESOLVED',
    'new_coverage_increment': 0, 'independent_acceptance': 'NONE_CURRENT',
    'fresh': 'NOT_SUBMITTED', 'formalization': 'NOT_FORMALIZED',
    'corpus_novelty': 'UNKNOWN_NOT_CLAIMED', 'canonical_write': False,
    'terminal_reachability_evidence': 'NO_NEW', 'automatic_C118': False})

write('RESUME_FINAL_003.md', '''
# C117 最终恢复点

有限研究已实际完成，同一拓扑 Goal 已通过支持接口暂停并回读；旧 Goal 完全不变 paused。无当前自有角色/服务在途；历史34478及全局队列 UNKNOWN。
CB/SC UNRESOLVED。新增状态/零控/保护增量均无，辅助入射未消失。原生主控及历史计数保留，未模拟 Goal resume 或修改数据库。
当前依据：RESULT、ROOT_MATHEMATICAL_ADJUDICATION、topology_T022 的精确原稿及 READ_SCOPE、execution_evidence 的实际返回。第一条未证箭头是实际完整 -w+X(R_red)、全部 Q/对偶缺陷和非线性/几何预算超出全旧覆盖。
只有用户另行授权才进行新一批；本轮不启动 C118。私有归档与检查不改变数学接受状态。
''')
(A / 'runtime/RESUME_ACTIVE_BEFORE_FINAL.md').write_bytes((A / 'RESUME.md').read_bytes())
(A / 'RESUME.md').write_bytes((A / 'RESUME_FINAL_003.md').read_bytes())

# Copies of original visible, pre-dispatch requests, not reconstructed prompts.
lineage = []
for i in range(8, 12):
    for kind in ('REQUEST', 'RESPONSE'):
        src = E / f'{kind}_{i:03d}.json'
        dest = A / 'prompt_lineage' / f'ROOT_ACTUAL_STEER_{i:03d}_{kind}.json'
        assert not dest.exists()
        dest.write_bytes(src.read_bytes())
        lineage.append({'source': str(src), 'archive': dest.relative_to(A).as_posix(),
                        'sha256': sha(dest.read_bytes()), 'bytes': len(dest.read_bytes())})
save('prompt_lineage/FINAL_ORIGINAL_COPY_BINDINGS.json', {
    'created_utc': now, 'copies_of_preexisting_actual_requests': lineage,
    'reconstructed_prompts': 0,
    'second_desktop_attempt_arguments': 'No separate pre-execution argv file; the same first argument object was reused. Its actual failure return is retained. No missing historic prompt invented.',
    'steer_returns': 'Stored metadata-only responses expose method/id/result keys, not full private context. They do not assert additional hidden model requests.'})

write('TASK_TO_RESULT.md', '''
# 实际任务—结果与提示词谱系

用户原件 USER_TASK.md（与000_USER_TASK及原下载字节绑定）、批准可见文字 USER_AUTHORIZATION、NATIVE_STAGE_PROMPT、ROOT_NATIVE_FINITE_DISPATCH_ACTUAL_REQUEST 和四份实际 STEER 请求是已保存原件；没有隐藏系统指令或私人推理。用户批准文字是保存的可见 UTF-8 文本，不声称聊天传输原字节。

主控实际 accepted turn01a10f4a-3ffd-7bf2-805e-feabe79a4538，原生三作者 fork_context=false；请求模型 gpt-6-astra、ultra，后端身份 UNKNOWN。当前总主控仍为原 UUID，角色数不等于隐藏请求数。

|任务|实际返回位置|准确作用|
|---|---|---|
|A：完整自由漂移、尾及几何|authors/A 编号原稿，尤其009/010/013|实际正锚点分解及限定对偶估计；无新覆盖|
|B：完整源与边界控制|authors/B，尤其007/008|保留两源高返回、有限配对完整缺陷与初始导数；无有利新有符号证书|
|C：独立作者反攻击与预算|authors/C，尤其004/013/016|全源/离零通量、前向管及几何差异；不是非作者审查|
|主控与外层实际补充|lead001–007、实际四STEER与合并记录|符号、运输、正锚点反馈、全旧范围比较和准确出口选择|

子派发、19次 send、4次 wait 与3次 close 的可见实际参数/返回在 topology_T022/prompt_lineage；主控报告数量依其字面记录，不推断隐藏请求。关闭返回另与 ROOT_NATIVE_STAGE_COMPLETION 绑定。两个 desktop thread-not-found 失败保留；随后既有合法 finite entry 的 accepted turn 实际完成。不存在伪造失败前的第二 argv 原件。
不重建历史提示词，不从结果倒写当时派发，不把作者交叉核对当独立接受。实际 return 元数据省略部分私人上下文，明确在 FINAL_ORIGINAL_COPY_BINDINGS 中标明。
''')

save('ROOT_ADJUDICATION.json', {
    'schema': 'c117-root-scope-adjudication-v1', 'reviewed_by': 'root_adjudicator',
    'observed_utc': now, 'baseline': BASE, 'canonical_write': False,
    'source_privacy_reviewed': True, 'complete_evidence_and_failure_history_reviewed': True,
    'minimal_historical_dependencies_reviewed': True,
    'scope_and_prior_contribution_corrections_read': True,
    'review_scope': 'Selected actual current mathematical/closeout/failure evidence and minimal dependency scope as FULL/PARTIAL/HASH/UNREAD in ROOT_READ_SCOPE; not full-corpus mathematical acceptance.',
    'verdict': 'AUTHOR_RESEARCH_CHECKPOINT_NO_NEW_STATE', 'fresh': 'NOT_SUBMITTED',
    'historical_verdict_promotion': False, 'all_proofs_independently_verified': False})

write('runtime/publication/PR_ADDITION_TEMPLATE.md', '''
<!-- A01-C117-T -->
C117: #89; CB/SC UNRESOLVED.
''')
write('runtime/publication/ISSUE_COMMENT_TEMPLATE.md', '''
<!-- A01-C117-T -->
C117 私有追加归档：没有新增几何/增广状态、零控状态或超出全部旧覆盖的新完整保护区间；辅助入射未消失，CB/SC 分别 UNRESOLVED。

实际正锚点的完整检验保留 R_*=Lw+R_red、X_*=-w+X(R_red)：控制提取器消去的主项仍计入完整壁运动。有限对偶反馈保留两项Q与变形无限缺陷；条件性全源常数通量界不证明到达 t=1/2，也不替代完整实逆。证据为 AUTHOR_RESEARCH；新非作者0、fresh NOT_SUBMITTED、NOT_FORMALIZED，没有新端点可达证据。

第一条未证箭头是完整真实几何/控制响应与非线性保护超出全部旧充分范围。唯一推荐未来决定是集中该完整响应，停止孤立控制交换子或标量通量强化。本轮主回合完成、三作者关闭、同一拓扑Goal已实际 paused并读回；旧Goal不变。历史句柄34478、隐藏后端/队列 UNKNOWN。没有启动C118。

[结果](https://github.com/ddd99-debug/single-far-field-root/blob/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/RESULT.md) · [完整原稿及范围](https://github.com/ddd99-debug/single-far-field-root/tree/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/topology_T022) · [真实暂停/返回](https://github.com/ddd99-debug/single-far-field-root/tree/{{HEAD}}/research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_117/execution_evidence)

C116阻断/勘误、全部旧接受/拒绝、C095、C064、本地分叉及canonical保持原样；PR91不合并、不公开。归档与CI不是数学晋升。
''')

root_documents = [
    'USER_TASK.md', 'USER_AUTHORIZATION.md', 'NATIVE_STAGE_PROMPT.md',
    'CURRENT_GOAL_OBJECTIVE.md', 'CURRENT_STAGE_REGISTRATION.md', 'BOUNDARY.json',
    'GOAL_BINDING.json', 'INPUT_MANIFEST.json', 'ROOT_MATHEMATICAL_CHECKPOINT_001.md',
    'ROOT_NATIVE_STAGE_COMPLETION.json', 'RESUME_INITIAL_001.md', 'RESUME_002_ACTIVE.md',
    'RESUME_FINAL_003.md', 'RESUME.md', 'RESULT.md', 'ROOT_MATHEMATICAL_ADJUDICATION.md',
    'VERIFICATION_DISPOSITION.md', 'ROOT_READ_SCOPE.md', 'TASK_TO_RESULT.md',
    'PAUSE_HANDOFF.md', 'ROUTE_SELF_REVIEW.md', 'STATE_DELTA.json', 'ROOT_ADJUDICATION.json']
runtime_receipts = [
    'ENTRY_ADAPTATION.json', 'INPUT_SETUP_RECEIPT.json', 'NATIVE_FINITE_ENTRY_ADAPTATION.json',
    'NATIVE_INITIAL_SNAPSHOT_METADATA_ONLY.json', 'OWNER_VS_DESKTOP_OBSERVATION_001.json',
    'PRESERVATION_INTERIM001.json', 'PRESERVATION_FINAL002.json',
    'T0_INPUT_RECEIPT.json', 'UNCHANGED_NATIVE_CONFIG_SOURCES.json',
    'REMOTE_READONLY_ADAPTATION.json', 'RESUME_ACTIVE_BEFORE_FINAL.md',
    'readonly_native_001/READONLY_RECEIPT.json', 'readonly_native_001/PROCESS_EXIT.json',
    'native_execution_001/SUPPORTED_LIFECYCLE_BINDING.json',
    'publication/ARCHIVE_ENTRY_ADAPTATION_C117.json', 'publication/SNAPSHOT_RECEIPT.json']
runtime_receipts += [p.relative_to(A/'runtime').as_posix()
                     for p in sorted(E.glob('CONTROL_RETURN_*.json'))]
publication_sources = [
    'runtime/initialize_stage.py', 'runtime/launch_native.py', 'runtime/read_native_state.py',
    'runtime/check_preservation.py', 'runtime/capture_completed_native_receipts.py',
    'runtime/snapshot_remote.py', 'runtime/prepare_existing_archive_entry.py',
    'runtime/prepare_c117_archive_plan.py', 'runtime/finalize_root_archive.py',
    'runtime/publication/publish_stage.py', 'runtime/publication/c117_contract.py',
    'runtime/publication/curate_stage.py']
for name in root_documents + publication_sources:
    assert (A / name).is_file(), name
for name in runtime_receipts:
    assert (A / 'runtime' / name).is_file(), name
save('runtime/publication/ROOT_FINAL_MANIFEST.json', {
    'schema': 'c117-root-final-manifest-v1', 'baseline': BASE,
    'root_documents': root_documents, 'runtime_receipts': runtime_receipts,
    'publication_sources': publication_sources,
    'private_snapshots_transcripts_configuration_excluded': True,
    'scope': 'Exact C117-only additive archive and selected necessary old dependencies; no C064 ancestor push.'})
print(json.dumps({'stage': 'C117', 'root_finalized_utc': now,
                  'same_goal': 'actually paused', 'mathematical_acceptance': 'NONE_NEW',
                  'remote_mutations': 0, 'new_stage': False}, ensure_ascii=False))
