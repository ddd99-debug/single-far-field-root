from publication_support import *
old=json.loads((D/'FINAL_ARCHIVE_REMOTE_READBACK.json').read_text(encoding='utf-8'))
retry=json.loads((D/'FINAL_ARCHIVE_REMOTE_READBACK_RETRY_01.json').read_text(encoding='utf-8'))
assert retry['complete'] and retry['all_retried_equal']
reconciled=D/'FINAL_ARCHIVE_REMOTE_READBACK_RECONCILED.json'
prior=reconciled.read_bytes();(D/'FINAL_ARCHIVE_REMOTE_READBACK_RECONCILED_BEFORE_CLASSIFICATION.json').write_bytes(prior)
m=json.loads(prior)
m.pop('initial_failure_cause',None)
m['initial_failure_evidence']=[{'path':e['path'],'code':e['code'],'stderr':e['stderr']} for e in old['files'] if not e['byte_equal']]
m['initial_failure_classification']='The single first failure returned gh HTTP 502. Its upstream cause is UNKNOWN; the sequential retry matched exact committed bytes.'
m['classification_corrected_at_utc']=now()
m['previous_derived_receipt_preserved']='FINAL_ARCHIVE_REMOTE_READBACK_RECONCILED_BEFORE_CLASSIFICATION.json'
put(reconciled,m)
assert m['all_equal'] and m['commit']=='5ea45e991a02be87fd988b27598e414ecc31a7ad'
assert json.loads((D/'CHECKPOINT_02_REMOTE_READBACK.json').read_text(encoding='utf-8'))['all_equal']
status={'at_utc':now(),'task':'CB2D-R006-REVIEW-RECOVERY-01','fixed_mathematical_and_control_archive':m['commit'],'final_archive_readback_files':m['total_files'],'all_final_archive_files_equal':True,'actual_close_utc':'2026-10-18T14:17:11.207285+00:00','goal_thread':'01a142a2-c65a-7932-8fcb-cc05c5f7674b','goal_status':'paused','dispatch_gate':'CLOSED','all_three_native_executions_completed':True,'no_remaining_registered_or_path_matching_recovery_models':True,'R005_C':'prior_scoped_AUDIT_FINDING_ONLY','M':'UNPROVED','N2':'UNPROVED','X2':'NOT_COVERED','original_CB2D':'UNPROVED','author_erratum':'AUTHOR_RESPONSE_NOT_RECHECKED','next_decision':'Freeze and stop the finite recovery; no automatic R007 or new M work.'}
put(D/'CLOSURE_STATUS.json',status)
(D/'CLOSURE.md').write_text('''# 有限事后复核封存

2026-10-18。数学与控制正文固定在提交 `5ea45e991a02be87fd988b27598e414ecc31a7ad`。56 个本次变更文件的远端原字节均与固定提交一致；首轮单个 HTTP 502 原返回和成功重试分别保存，不误写成远端内容损坏。

本封存增量记录该回读、归档范围校验及实际停止状态，不开展新数学。七稿整合、非主导首报、作者固定切点勘误和各自接受边界见 REPORT.md 与 READING_ORDER.md。勘误仍未再独立复核。

独立控制路径已在 14:17:11 UTC 关闭派发、确认自有角色退出、暂停并读回同一 Goal，控制客户端亦已退出。Goal 始终 paused。R001–R006 的 6,246 文件及路径集合未变；没有启动 R007 或他项任务。

单一决定：冻结这份 CHECKPOINT 并停止。保留 R005 C 原限定范围；M、一般 N2、原题未证；一般 X2 本次未覆盖。没有整题验证或新的大规模 M 授权。

封存提交自身的推送及固定字节回读会产生最后的本地回执；不会为把该回执再装入自身而无限新增提交。
''',encoding='utf-8')
print(json.dumps(status,ensure_ascii=True))
