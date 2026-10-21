"""Build the final research inventory after all R017 native work has completed."""
from pathlib import Path
import datetime, hashlib, json

root = Path(__file__).resolve().parents[1]
runtime = root / 'runtime'
clock = json.loads((runtime / 'RUN_CLOCK.json').read_text())
binding = json.loads((root / 'INPUT_BINDING.json').read_text())
audit = json.loads((root / 'delivery/FINAL_MATH_006_FROZEN_AND_PROMPT_AUDIT.json').read_text())
assert audit['frozen_all_equal'] and audit['prompt_all_equal']
assert (root / 'results/COORDINATOR_READ_LEDGER_007.json').is_file()
stages = []
for p in sorted((runtime / 'dispatches').glob('*/DISPATCH.json')):
    comp = json.loads((p.parent / 'COMPLETION.json').read_text())
    obs = json.loads((p.parent / 'PUBLIC_OBSERVATION.json').read_text())
    assert comp['exit_code'] == 0 and comp['final_exists']
    assert any(x['type'] == 'turn.completed' for x in obs['lifecycle'])
    stages.append({'stage': p.parent.name, 'completion_at_utc': comp['at_utc'],
                   'thread_ids': obs['thread_ids'], 'natural_turn_completed': True})
assert len(stages) == 9, 'Reassess inventory if another real stage was authorized'

items = [
    ('MAIN001', 'results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md',
     '原两壁源、有限真实尺度变化、光学闭合', 'AUTHOR；仅 R003 指定范围获一份限定重建'),
    ('P001', 'results/frozen/P_001/P001/PERSONAL_DERIVATION.md',
     '有限平移、接触源、离圆符号及完整壳层反检验', 'AUTHOR；R003 表列前件限定检查，壳层源非原物理源'),
    ('C001', 'results/frozen/C_001/C001/PERSONAL_DERIVATION.md',
     '移植/共同振幅失败、有限非对称合法几何及原响应方程', 'R003 指定分析范围检查；不含数值独立执行'),
    ('C001 evidence', 'results/frozen/C_001/C001/NUMERICAL_EVIDENCE.md',
     '同一固定步的原响应近似重算与误差缺口', 'AUTHOR_DISCOVERY；无连续误差或近根认证'),
    ('R001', 'results/frozen/R_001/R001/PERSONAL_DERIVATION.md',
     'GL2 标准接口、完整时间反演、非物理算子诊断', 'AUTHOR；没有第二材料，不继承自身后续审查'),
    ('Antipodal screen', 'results/COORDINATOR_ANTIPODAL_SCREEN_001.md',
     '共同实际等距反转 d 的 N2[2] 子类排除', '一份 R002 限定非作者重建；不是完整 N2[2]'),
    ('Fixed first operator', 'results/COORDINATOR_FIXED_OUTER_DIAGNOSTIC_002.md',
     '保留第一完整算子的非物理反检验', 'AUTHOR；没有第二障碍，非终端输入'),
    ('R002 review', 'results/frozen/R_002/R002/TARGETED_REVIEW.md',
     '反向对称筛查的限定重建', 'SCOPED_REVIEW；不计作终端或整题审查'),
    ('MAIN002', 'results/frozen/MAIN_002/MAIN002/PERSONAL_DERIVATION.md',
     '平移源片/内壁补偿及两实际源更新的跨稿合流', '一份 R003 表列限定重建，无承重修补'),
    ('P002', 'results/frozen/P_002/P002/PERSONAL_DERIVATION.md',
     '空间共轭平方、有限权重、源零及完整无穷远项', '一份 R003 指定分析重建；无新实际类排除'),
    ('R003 challenge', 'results/frozen/R_003/R003/CHALLENGE.md',
     '第二阶段非主导挑战和精确 NO-GO 范围', 'SCOPED_REVIEW；非数学穷尽'),
    ('R003 addition', 'results/frozen/R_003/R003/AUTHOR_ADDENDUM.md',
     '同一原障碍已产生的平移反对称相关式', 'NEW_AUTHOR；不在 R003 自身 PASS 内'),
    ('MAIN003', 'results/frozen/MAIN_003/MAIN003/PERSONAL_ADJUDICATION.md',
     '新附录重建、完整离根余项与单一分配裁决', 'MAIN_AUTHOR_RECONSTRUCTION；无新独立验收'),
]
rows = []
for label, rel, scope, status in items:
    b = (root / rel).read_bytes()
    sha = hashlib.sha256(b).hexdigest()
    rows.append({'id': label, 'path': rel, 'bytes': len(b), 'sha256': sha, 'scope': scope, 'status': status})
assert rows[-1]['sha256'] == 'c4c1de500b38025697143e8551df24a8ea351fdb0dcbcb02855ea82edea1fa35'

def exclusive(rel, data):
    p = root / rel
    with p.open('x', encoding='utf-8') as f:
        f.write(data)

inventory = ['# R017 证明与证据清单', '',
             '下列为承重正文、限定审查和诊断的索引，不以文件数计成果。每个冻结阶段另有 FROZEN_MANIFEST，逐文件绑定其提示词、推导、来源、失败和原始输出。后续阶段保留先前作者文件的副本，不重计为新证明。', '',
             '| 对象 | 正文 | SHA256 | 作用与状态 |', '|---|---|---|---|']
for x in rows:
    inventory.append(f"| {x['id']} | [正文]({x['path']}) | `{x['sha256']}` | {x['scope']}；{x['status']} |")
inventory += ['', '九次原生阶段均有实际 turn.completed、返回与提示词逐字节核对；这只证明阶段交付，不证明命题为真。具体数学覆盖以 [REVIEW_SCOPE](REVIEW_SCOPE.md) 和检查者的逐条表为准。', '',
              '主控实际全文/部分读取保存在 COORDINATOR_READ_LEDGER_001 至 007；角色读取见各冻结包的 READ_LEDGER。新 MAIN003 已全文读取。旧 R001–R016 的原字节和裁决未被该索引改写。', '',
              'C 的代码/数组位于其冻结包，NUMERICAL_EVIDENCE 明确连续误差缺项；SOURCE_VERSION_HISTORY 标明早期重建源码。源零点旧 EPERM、可选检查失败、memory/search 缺失继续保留。', '']
exclusive('PROOF_INVENTORY.md', '\n'.join(inventory))

residual = {
    'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'activation_id': clock['activation_id'], 'mode': 'TERMINAL_DUAL_TRACK',
    'sources': 'Both source equations are those of the original coefficient-one plane on each actual material. Discrete solves remain approximations to these equations.',
    'C001': {
        'evidence': 'results/frozen/C_001/C001/NUMERICAL_EVIDENCE.md',
        'fixed_endpoint_reevaluated': [512, 1024, 2048],
        'N2048_original_response_difference_approx_before': '32.309189092496304',
        'N2048_original_response_difference_approx_after': '32.04225156039576',
        'status': 'AUTHOR_DISCOVERY', 'rigorous_continuum_decrease': False,
        'actual_density_error': 'UNKNOWN', 'continuous_inverse_bound': 'UNKNOWN',
        'full_surface_kernel_arithmetic_error': 'UNKNOWN',
        'complete_annular_real_kernel_dimension': 'UNKNOWN',
        'complete_source_normal_image_distance': 'UNKNOWN',
        'normal_pair_zero_and_winding_certificate': 'NONE',
        'angular_tail': 'Only the finite approximate output; R003 checked its logical scope, not the raw numerical constant.',
        'finite_geometry': 'Analytical positive separation/reach, common core and distinctness; R003 scoped check.',
        'controlled_nonlinear_continuation': 'NONE', 'certified_near_root': False,
        'exact_equal_data_pair': 'NOT_CONSTRUCTED',
        'early_source_versions': 'Reconstructed, not contemporaneous snapshots; missing old hashes not supplied.'},
    'symbolic_relations': 'Translation, dilation and pressure identities are conditional/structural mathematics, not numerical certificates of a matched pair.',
    'new_SOURCE_zero_evaluator_replay': False,
    'new_mature_terminal_candidate': False,
}
exclusive('results/SOURCE_AND_PHYSICAL_RESIDUAL_LEDGER.json', json.dumps(residual, ensure_ascii=False, indent=2) + '\n')

resume = '''# R017 准确断点

**CHECKPOINT；不自动继续研究，不自动 R018。** 固定当前平移秩、冻结源尺度变化、删去加权无穷远项及仅凭 C001 当前下降继续认证的分配。此决定经过原 main 的实际合流、不同第二攻击、非主导挑战与个人裁决，不代表数学穷尽。

优先读取 REPORT、REVIEW_SCOPE、PROOF_INVENTORY，再全文读取 MAIN003/PERSONAL_ADJUDICATION.md。需要核对时读 R003/CHALLENGE、其独立首报与新增作者附录，再按真实依赖读 MAIN002/P002；不让所有角色重读全部旧轮。

完整 N2[2]、一般 N2/X2/X0/M、原题 U 仍 OPEN；B 未构造，近根未认证。仅保留共同实际反向对称的 N2[2] 子类排除及一份限定审查。有限权重仍是条件测试；只证明大权重对任意嵌套原源最终相容，不能声称所有有限权重无用。新的单障碍附录与主控离根余项展开仍为作者级。

首个未证终端箭头是完整实际源的整壁排除或严格实现，而非再建立 GL2 接口、另一矩/绕数或有限维愿望。C001 的有限近似下降没有连续源误差、完整谱和可继续性；不凭它自动投入大规模证书工作。

原 main 为 01a142a8-a0ec-7a13-bc4a-d08725f2f8cf，problem 为 cb2d/CB2D-R001-20261016，Goal 为 01a142a2-c65a-7932-8fcb-cc05c5f7674b。R017 唯一 T0 为 2026-10-21 07:38:20 UTC，硬截止 13:38:20 UTC，已授权提前 CHECKPOINT。最终暂停和自有任务停止以 CONTROL_AND_DELIVERY 最终附记及真实回执为准，不由本数学断点推断接口成功。

本轮不计划任何新模型研究或审查。若未来用户另行授权，只能重新核验同一身份和新授权；不恢复本轮或旧轮剩余时窗。所有保护项、memory/search 拒绝、旧 EPERM 和未独立验收状态保留，不绕过审批。无完整原题 blueprint 不提交整题验证。
'''
exclusive('RESUME.md', resume)

freeze = {
    'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'activation_id': clock['activation_id'], 'binding': binding,
    'decision': 'CHECKPOINT', 'terminal_target_achieved': False,
    'new_model_research_or_reviews_planned': False,
    'decision_basis': 'Original main actual cross-draft synthesis, substantive distinct second attack, R003 nonleading frozen challenge and original-main MAIN003 personal adjudication, all fully read by coordinator.',
    'not_a_claim_of_exhaustion': True,
    'branch_status': {'N2[2]': 'OPEN', 'N2': 'OPEN', 'X2': 'OPEN', 'X0': 'OPEN', 'M': 'OPEN', 'U': 'OPEN', 'B': 'NOT_CONSTRUCTED', 'certified_near_root': 'NONE'},
    'stages': stages, 'carrying_objects': rows,
    'prompt_and_frozen_audit': 'delivery/FINAL_MATH_006_FROZEN_AND_PROMPT_AUDIT.json',
    'review_limits': 'REVIEW_SCOPE.md', 'residual_limits': 'results/SOURCE_AND_PHYSICAL_RESIDUAL_LEDGER.json',
    'control_not_predicted': 'Separate fixed remote readback, independent early-close request, actual Goal pause/readback and owned-process evidence are still required.',
    'whole_problem_verifier': 'NOT_SUBMITTED; no complete original blueprint',
    'formal_or_Lean_acceptance': 'NONE', 'R018_authorized': False,
}
exclusive('results/FINAL_MATHEMATICAL_FREEZE.json', json.dumps(freeze, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'decision': freeze['decision'], 'stages': len(stages), 'carrying_objects': len(rows), 'new_model_work_planned': False}))
