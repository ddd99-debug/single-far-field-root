"""Append only actual completed R017 control evidence after mathematical work stops."""
from pathlib import Path
import datetime, hashlib, json
root = Path(__file__).resolve().parents[1]
r = root / 'runtime'
def read(path): return json.loads((root / path).read_text(encoding='utf-8'))
binding = read('INPUT_BINDING.json')
freeze = read('results/FINAL_MATHEMATICAL_FREEZE.json')
gate = read('runtime/DEADLINE_GATE_READBACK.json')
pause = read('runtime/DEADLINE_GOAL_PAUSE_READBACK.json')
tool = read('runtime/GOAL_TOOL_FINAL_READBACK.json')
life = read('runtime/MODEL_LIFECYCLE_CLOSURE.json')
stop = read('runtime/DEADLINE_OWNED_STOP.json')
math_remote = read('delivery/FINAL_MATH_006_REMOTE_READBACK.json')
assert freeze['decision'] == 'CHECKPOINT' and not freeze['new_model_research_or_reviews_planned']
assert gate['status'] == 'CLOSED' and pause['identity_preserved']
assert pause['readback']['goal']['threadId'] == binding['goal_thread_id']
assert pause['readback']['goal']['status'] == 'paused'
assert tool['response']['goal']['threadId'] == binding['goal_thread_id']
assert tool['response']['goal']['status'] == 'paused'
assert life['all_native_stages_naturally_completed']
assert life['all_exact_model_and_runner_pids_absent'] and life['all_exact_controller_pids_absent']
assert len(stop['receipts']) == 9 and all(x['action'] == 'already_absent' for x in stop['receipts'])
assert not stop['other_project_targets'] and math_remote['all_equal']
scoped = life['remaining_R017_path_processes']
if isinstance(scoped, dict): scoped = [scoped]
assert all('Get-CimInstance Win32_Process' in x['CommandLine'] and '$scope=' in x['CommandLine'] for x in scoped), 'Inspect unexpected remaining process before claiming closure'
preserved = []
for x in freeze['carrying_objects']:
    b = (root / x['path']).read_bytes()
    assert hashlib.sha256(b).hexdigest() == x['sha256']
    preserved.append({'path': x['path'], 'sha256': x['sha256'], 'unchanged': True})
doc_audit = read('delivery/FINAL_MATH_006_LINK_AUDIT.json')
for x in doc_audit['documents']:
    assert hashlib.sha256((root / x['document']).read_bytes()).hexdigest() == x['sha256']
t0 = datetime.datetime.fromisoformat(binding['T0_utc'])
paused = datetime.datetime.fromisoformat(pause['at_utc'])
deadline = datetime.datetime.fromisoformat(binding['HARD_END_utc'])
assert paused < deadline
elapsed = (paused - t0).total_seconds()
summary = {
    'at_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'activation_id': binding['activation_id'], 'decision': 'CHECKPOINT',
    'mathematical_commit': math_remote['commit'], 'mathematical_remote_files': math_remote['file_count'],
    'mathematical_remote_all_equal': True, 'mathematical_objects_unchanged': preserved,
    'last_native_model_completion_at_utc': max(x['completion']['at_utc'] for x in life['stages']),
    'mathematical_freeze_at_utc': freeze['at_utc'],
    'dispatch_closed_at_utc': gate['at_utc'], 'owned_stop_observation_at_utc': stop['at_utc'],
    'goal_pause_readback_at_utc': pause['at_utc'], 'independent_goal_tool_readback_at_utc': tool['at_utc'],
    'goal_thread_id': binding['goal_thread_id'], 'goal_status': 'paused', 'goal_identity_preserved': True,
    'T0_utc': binding['T0_utc'], 'hard_end_utc_unchanged': binding['HARD_END_utc'],
    'elapsed_to_pause_readback_seconds': elapsed, 'all_9_native_stages_naturally_completed': True,
    'all_model_runner_and_controller_pids_absent': True,
    'remaining_path_matches': 'Only the read-only CIM observation shell; no model/controller orphan observed.',
    'provider_forced_cancellation': 'UNKNOWN; not needed or claimed because native stages naturally completed.',
    'other_project_targets': [], 'new_model_work': False, 'R018_started': False,
    'post_pause_work': 'Archival/control evidence and fixed publication/readback only; no mathematical research or model review.'
}
dest = root / 'delivery/FINAL_CONTROL_007_SUMMARY.json'
assert not dest.exists()
doc = root / 'CONTROL_AND_DELIVERY.md'
assert '## 最终实际收尾附记' not in doc.read_text(encoding='utf-8')
append = f'''

## 最终实际收尾附记

数学正文固定于 `{math_remote['commit']}`，{math_remote['file_count']} 个增量文件远端 all_equal。数学冻结时间为 `{freeze['at_utc']}`，最后一个原生阶段实际完成于 `{summary['last_native_model_completion_at_utc']}`；此后没有新数学模型派发。

| 独立事件 | 实际 UTC 回执时间 / 结果 |
|---|---|
| 关闭派发门 | `{gate['at_utc']}`，CLOSED |
| 自有任务观察 | `{stop['at_utc']}`，9 个登记包装器均已不存在 |
| 同一 Goal 暂停及接口读回 | `{pause['at_utc']}`，第 1 次请求成功，paused，身份与 objective/createdAt 保持 |
| 支持的 get_goal 独立读回 | `{tool['at_utc']}`，原 Goal 再次为 paused |
| 完整生命周期/PID 核查 | `{life['at_utc']}`，9 个原生阶段自然完成，模型/包装器/控制器的精确 PID 全部不存在 |

暂停读回距唯一 T0 为 `{elapsed:.6f}` 秒（约 2 小时 10 分钟）；六小时硬截止 `{binding['HARD_END_utc']}` 未重置。此次是数学合流、非主导挑战与固定回读后的提前 CHECKPOINT，不是到点耗尽，也不是原题完成。

实际回执：[派发门](runtime/DEADLINE_GATE_READBACK.json)、[自有任务](runtime/DEADLINE_OWNED_STOP.json)、[暂停和读回](runtime/DEADLINE_GOAL_PAUSE_READBACK.json)、[独立 Goal 读回](runtime/GOAL_TOOL_FINAL_READBACK.json)、[生命周期](runtime/MODEL_LIFECYCLE_CLOSURE.json)、[控制摘要](delivery/FINAL_CONTROL_007_SUMMARY.json)。路径观察仅匹配当次只读 CIM 查询壳，没有模型或控制器遗留。未声称强制取消提供方后台任务；自然完成有真实 turn.completed 和进程证据。

全部 13 个承重对象与数学冻结哈希一致。旧结果/保护项在数学发布前的 37,712 文件隔离核查中全部保持开轮状态，控制发布仍执行同一核查。暂停后的操作限于控制证据增量归档和固定回读，不续研，不创建 Goal，不启动 R018；三维、Pharos 和其他项目未成为操作目标。
'''
with dest.open('x', encoding='utf-8') as f:
    json.dump(summary, f, ensure_ascii=False, indent=2); f.write('\n')
with doc.open('a', encoding='utf-8') as f: f.write(append)
print(json.dumps({'goal_status': 'paused', 'elapsed_to_pause_seconds': elapsed,
                  'math_objects_unchanged': len(preserved), 'native_stages_completed': 9,
                  'all_model_runner_controller_pids_absent': True}))
