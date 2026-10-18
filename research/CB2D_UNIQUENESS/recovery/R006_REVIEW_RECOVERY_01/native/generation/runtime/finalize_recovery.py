from pathlib import Path
from datetime import datetime, timezone
import hashlib, json

root = Path.cwd().resolve()
expected = Path(r'G:\CB2D-R001-20261016\research\CB2D_UNIQUENESS\recovery\R006_REVIEW_RECOVERY_01\native\generation').resolve()
assert root == expected, (str(root), str(expected))
out = root / 'results/cb2d/CB2D-R001-20261016/recovery/R006_REVIEW_RECOVERY_01'
refs = 'data/cb2d/CB2D-R001-20261016.refs/'
now = datetime.now(timezone.utc).isoformat()

def info(rel):
    p = root / rel
    assert p.resolve().is_relative_to(root)
    b = p.read_bytes()
    return {'path': rel, 'sha256': hashlib.sha256(b).hexdigest(), 'utf8_bytes': len(b),
            'line_count': len(b.decode('utf-8-sig').splitlines())}

files = [
('input/USER_REQUEST.md', '完整当前有限事后授权，覆盖旧无限研究指令。'),
('input/CONTROL_EVENT_REVIEW.md', '控制事件的已提供证据范围；不声称重读工作区外原日志。'),
('input/RUN_CLOCK.json', '唯一恢复截止，旧 R006 窗口不重启。'),
('runtime/RECOVERY_BINDING.json', '同 main/problem 和外层 activation；预置 native NOT_STARTED 字段不作为后到执行回执。'),
('runtime/NATIVE_MODEL_ACTUAL_RETURN.json', '实际当前 native turn_context、gpt-6-astra/ultra、边界配置；非权重 attestation。'),
('AGENTS.md', '本地原生与仓库契约，服从最新有限任务覆盖。'),
('data/cb2d/CB2D-R001-20261016.md', '完整原题及不可替换的量词、对象与归一化。'),
('.agents/skills/query-memory/SKILL.md', '本次使用的原生记忆检索技能，已作用户说明。'),
(refs+'R006/results/PROOF_INVENTORY.json', '七稿固定版本和原 hash；不是阅读或接受的替代品。'),
(refs+'R006/results/math/M_SAME_MEASURE_ENTRANCE_001.md', '全稿；同源同 S 同原 mu 的可测正质量入口，复用性质。'),
(refs+'R006/results/lanes/A/RATIO_TRANSFER_AND_FORCED_JET_001.md', '全稿；h、非齐次 V_h、图喷流、物理失配条件、测度范围。'),
(refs+'R006/results/lanes/A/GLOBAL_SOURCE_GREEN_CORRELATION_002.md', '全稿；cutoff Green、光学常数、全核余项与失败正性。'),
(refs+'R006/results/lanes/B/B001_ACTUAL_CONTINUATION_AND_OVAL_SCREEN.md', '全稿；实际继续、有限局部根、物理 oval 与紧填充范围。'),
(refs+'R006/results/lanes/B/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md', '全稿；齐次测试、全部源周期、原函数、连续迹及新颖性核对。'),
(refs+'R006/results/lanes/C/C001_PLANE_RADIATION_MATRIX.md', '全稿；矩阵常数和符号、同数据双壁、混合拉回及抽象诊断。'),
(refs+'R006/results/lanes/C/C002_PHASE_ENERGY_AND_ZERO_SET.md', '全稿；流函数、严格正能量、零集轮廓、绕数与条件简式。'),
(refs+'R005/results/lanes/A/FULL_SOURCE_PRODUCT_AND_CYCLE_004.md', '全文，含再次重读；实际承重比较为第4-5节点态全源核配对及非互易残余。未借此次阅读接受其余新定理。'),
(refs+'R005/results/lanes/A/PHASE_AND_CURRENT_PROBE_002.md', '全稿；核对非齐次比值式的历史复用、相位/电流、完整源与退化诊断范围。'),
(refs+'R005/results/reviews/corner_scope/ROOT_ADJUDICATION.md', '全稿；只保留旧 C 的精确审查范围，不重新审全部十九前件。'),
(refs+'R002/results/lanes/I/INTERFACE_CHECK.md', '全稿；实际产品域、源正规性、外壁入口及临界点范围；未将全部内容推广。'),
(refs+'R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md', '全稿；原 q,p、完整 K/E/J、共轭相、对数覆盖和远场常数。'),
(refs+'R002/results/math/M_GLOBAL_LOG_LIFT_004.md', '全稿；同一实际归一化 S、规范 R、反对合与合法投影范围。'),
(refs+'R003/results/math/M_MIXED_COLLAR_004.md', '全稿；实际正规混合图、单侧光滑、固定实际局部整数。'),
(refs+'R004/results/lanes/B/LOCALIZED_ANGULAR_ACTION_003.md', '全稿；只使用原角测度的正质量定位条款，不重新接受其中完整 action 链。'),
(refs+'R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md', '全稿；全部混合源积分、两相、移动端点与实际整圈数。'),
(refs+'R005/results/lanes/A/MIXED_FINITE_FIBERS_003.md', '全稿；混合紧图的有限纤维及原平面源非恒零；不推广 global properness。'),
(refs+'R005/results/lanes/B/M006_MIXED_HIGH_SHEET_COMPACTNESS.md', '全稿；紧混合图实际层界，不用来断言全局有限层。'),
(refs+'R001/results/math/B/BOUNDARY_JET_PROOF_001.md', '全稿；原法向零点/相位与边界喷流的已有限定基础。'),
(refs+'R003/results/math/M_ANGULAR_ARRIVALS_001.md', '全稿；原 disk angular mu、到达与边界唯一性条件；不代表重新接受 C 全链。'),
(refs+'R004/results/lanes/R004_A_SOURCE_CONSTANT/LOCAL_SOURCE_CHART_003.md', '全稿；只用真实单侧产品短路径、完整源一阶迹、有限参考层原函数界。'),
(refs+'R004/results/lanes/B/MIXED_CAUCHY_REMAINDER_002.md', '全稿；完整 Cauchy 加正则/对数余项，以及光滑不推出两侧解析。')
]
entries=[]
for rel,use in files:
    r=info(rel)
    r.update(reading='FULL', range={'first_line':1,'last_line':r['line_count']}, actual_use=use,
             evidence='本次可见工具完整文件输出；无以目录取得或摘要替代全文。',
             recorded_at_utc=now)
    entries.append(r)

expected7={
'R006/results/math/M_SAME_MEASURE_ENTRANCE_001.md':'0db8eb7dd51de969a72df821f46646c57816dffa45e930f20f4b95ae90d6f6f5',
'R006/results/lanes/A/RATIO_TRANSFER_AND_FORCED_JET_001.md':'c9fc62529c1a16a1f777344f452a852975bd87ad3577c15db840fb9c03e738c9',
'R006/results/lanes/A/GLOBAL_SOURCE_GREEN_CORRELATION_002.md':'5ae60002dd55cbf32a236c6c259665213801124191366f3dba719e99240ddbbb',
'R006/results/lanes/B/B001_ACTUAL_CONTINUATION_AND_OVAL_SCREEN.md':'6a20cecb6c091f0da55888d0199a1b084c6c0d0b10627beb6beb9723f7c36d09',
'R006/results/lanes/B/B002_SOURCE_PERIOD_PRIMITIVES_AND_COLLISIONS.md':'eea1559ad07a7b88bac49d900297897a7131b33a3be8672a6b862eccbd7f4fe7',
'R006/results/lanes/C/C001_PLANE_RADIATION_MATRIX.md':'572da6a1319fe5dda31215b6f93b1051fd5347df86996f0ff1f604a734d6bab0',
'R006/results/lanes/C/C002_PHASE_ENERGY_AND_ZERO_SET.md':'7f4c040bb3b528bf6e9fdde3a632417634704e4eded48ce38ad30a3c4b0b71a5'}
for rel,sha in expected7.items():
    assert info(refs+rel)['sha256']==sha, rel
assert info('data/cb2d/CB2D-R001-20261016.md')['sha256']=='6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876'

ledger={'task':'CB2D-R006-REVIEW-RECOVERY-01','recorded_at_utc':now,
        'note':'记录时间不是伪造的逐文件阅读起止时间。所有 FULL 项在此记录前已全文读。',
        'full_reads':entries,'partial_reads':[],
        'excluded_from_full_read_attestation':[
        'R005 PROOF.md 与 C 全部十九项链未在本次重新全读/审查；仅保留已有准确审查范围。',
        'memory_search 真实 JSON 已保存；用于命中定位，不对返回的全部历史正文作全文阅读声明。',
        '目录列表/索引路径不是原文阅读；源中引用的外部论文未因读到引用而视为全文读过。',
        '一次 LOCAL_SOURCE_CHART 的错误缩写路径读取失败，随后以正确 R004_A_SOURCE_CONSTANT 路径全文成功读取。',
        '工作区中未提供的 WATCHDOG_ARMED.json 未读；不声称检查工作区外原件。']}
(out/'READ_LEDGER.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# Normalize accidental doubled inline-math delimiters; no proof content change.
p=out/'POSTHOC_INTEGRATION.md'
s=p.read_text(encoding='utf-8').replace('\\\\(', '\\(').replace('\\\\)', '\\)')
p.write_text(s,encoding='utf-8')
p=out/'CLAIM_TABLE.md'
s=p.read_text(encoding='utf-8').replace('∫(θ−d)⊗²|F|²', '∫(θ−d)⊗² abs(F)²')
p.write_text(s,encoding='utf-8')

state={'task':'CB2D-R006-REVIEW-RECOVERY-01','at_utc':now,
       'RUN_ID':'01a142a8-a0ec-7a13-bc4a-d08725f2f8cf','problem_id':'cb2d/CB2D-R001-20261016',
       'native_execution_turn_id':'01a14f34-cb21-7e13-ade6-252abdecab79',
       'configuration_evidence':'runtime/NATIVE_MODEL_ACTUAL_RETURN.json',
       'model':'gpt-6-astra','effort':'ultra','backend_weights_attestation':'UNKNOWN',
       'verdict':'CHECKPOINT','proof_status':'AUTHOR_POSTHOC_AUDIT',
       'C':'PRESERVED_PRIOR_SCOPED_AUDIT_FINDING_ONLY_NOT_REAUDITED',
       'M':'UNPROVED','N2':'UNPROVED','X2':'NOT_COVERED','original_problem':'UNPROVED',
       'whole_verifier':'NOT_COVERED_NOT_INVOKED','Horizon':'NOT_COVERED_NOT_INVOKED',
       'fresh_independent_checker':'PENDING_COORDINATOR',
       'goal_actions_by_native_main':[],'spawned_roles':[],
       'historical_R006_restarted':False,'new_project_or_problem_created':False,
       'first_open_arrow':'完整原固定单位平面波源排除同 q、S、原 mu 上 C 强制的正质量混合见证，保留全部强迫、端值、源余项和零集/绕数。',
       'new_information':['T=ph 的非齐次跨稿平衡与合法域限制明确核算。','旧 A004 点态核配对在受控 C0 标签下已合法；B002 的表示不支付新的循环覆盖。','C001 正辐射矩阵的双壁相等及 C002 零集/绕数贡献被保留。'],
       'control_scope':'Goal 保持暂停是当前授权；主控未操作 Goal。协调者负责实际外层关闭/发布。'}
(out/'STATE_DELTA.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
status=dict(state)
status.update(phase='POSTHOC_INTEGRATION_WRITTEN_PENDING_FINAL_QA_AND_MEMORY',
              hard_end_utc='2026-10-18T14:52:59.159091Z',active_native_roles=['main'],
              current_formula='L(ph)=4 eta p hprime; retained cutoff Green volume balance',
              next_action='Finish exact-memory persistence and hand frozen packet to coordinator checker.')
(root/'runtime/STATUS.json').write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'at_utc':now,'full_read_count':len(entries),'fixed_seven_hashes_match':True,
                  'original_problem_hash_match':True,'output_dir':str(out)},ensure_ascii=False))
