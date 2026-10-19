from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';D=ROOT/'delivery';REPO=ROOT.parents[3]
def read(p):return json.loads(p.read_text(encoding='utf-8'))
clock=read(R/'RUN_CLOCK.json');gate=read(R/'DEADLINE_GATE_READBACK.json');pause=read(R/'DEADLINE_GOAL_PAUSE_READBACK.json');stop=read(R/'DEADLINE_OWNED_STOP.json');done=read(R/'WATCHDOG_FINISHED.json')
life=read(D/'FINAL_NATIVE_LIFECYCLE_AUDIT.json');math_base=read(D/'FINAL_MATH_REMOTE_READBACK.json');math=read(D/'FINAL_MATH_CORRECTION_REMOTE_READBACK.json');supported=read(R/'GOAL_FINAL_SUPPORTED_READBACK.json')
assert math_base['all_equal']
client_stop=read(R/'production_goal_rpc/STOP.json')
assert client_stop['only_owned_stdio_client']
native_processes=read(R/'NATIVE_PROCESS_POST_CLOSE.json');assert not native_processes['any_matched_native_process']
assert gate['status']=='CLOSED' and done['goal_status']=='paused' and done['gate_status']=='CLOSED'
assert pause['identity_preserved'] and pause['readback']['goal']['status']=='paused'
assert supported['return']['goal']['status']=='paused'
assert supported['return']['goal']['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
assert supported['return']['goal']['createdAt']==pause['readback']['goal']['createdAt']==1792119497
assert supported['return']['goal']['objective']==pause['readback']['goal']['objective']
assert life['all_completed'] and math['all_equal']
for x in stop['receipts']:
 if x['action']=='already_absent':assert not x['observation']['present']
 elif x['action']=='taskkill_owned_tree':assert not x['readback']['present']
 elif x['action']=='REFUSED_IDENTITY_MISMATCH':pass
 else:raise AssertionError(x)
def dt(s):return datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
assert dt(life['last_native_completion_utc'])<dt(gate['at_utc'])<=dt(pause['at_utc'])<dt(clock['hard_end_utc'])
elapsed=(dt(pause['at_utc'])-dt(clock['t0_utc'])).total_seconds()
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
counts={}
for x in stop['receipts']:counts[x['action']]=counts.get(x['action'],0)+1
record={'recorded_at_utc':now,'activation_id':clock['activation_id'],'t0_utc':clock['t0_utc'],'original_hard_end_utc':clock['hard_end_utc'],'last_native_completion_utc':life['last_native_completion_utc'],'gate_closed_utc':gate['at_utc'],'goal_pause_readback_utc':pause['at_utc'],'elapsed_seconds_t0_to_pause_readback':elapsed,'close_reason':done['reason'],'mathematical_result':'CHECKPOINT / D; zero newly excluded actual arrival classes; M/N2/X2/original unproved','goal_status':'paused','same_identity_objective_created_at':True,'native_stages_all_completed':True,'owned_stop_actions':counts,'mathematical_fixed_commit':math['commit'],'mathematical_exact_remote_readback_all_equal':True,'post_close_model_work':False,'next_round_started':False,'provider_interruption_receipt':'not asserted; all dispatched native turns had already completed','protected_other_project_targets':[]}
with (D/'FINAL_CONTROL_SUMMARY.json').open('x',encoding='utf-8') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
text=f'''# R009 实际控制收尾

2026-10-19，独立收尾已完成：同一二维 Goal **paused**，派发门 CLOSED；原 main/problem/Goal 未替换，Goal 的 objective 和 createdAt 保持原值。数学状态为 CHECKPOINT / D，未证明 M/N2/X2/原题，不把暂停记作 Goal complete。

| 事件 | 实际 UTC |
|---|---|
| 本轮 T0 | {clock['t0_utc']} |
| 原 HARD_END，未重置 | {clock['hard_end_utc']} |
| 最后一次原生模型任务完成 | {life['last_native_completion_utc']} |
| 关闭派发并读回 | {gate['at_utc']} |
| 自有注册进程检查完成 | {stop['at_utc']} |
| 同一 Goal 暂停并读回 | {pause['at_utc']} |
| 独立控制进程结束记录 | {done['at_utc']} |

本轮按 TASK 允许的实质再攻击后 CHECKPOINT 收束，原因 `{done['reason']}`。从唯一 T0 到 Goal 暂停读回为 {elapsed/60:.2f} 分钟；六小时是总上限，未继承或用满旧时窗。数学交付先固定到 `{math['commit']}` 并逐文件远端原字节回读一致，然后才请求关闭。后续为非模型归档，不追加数学时间。

全部 {len(life['native_stages'])} 次已派原生阶段都有真实 turn.completed、退出码 0 和 final 文件。注册进程收尾结果：`{json.dumps(counts,ensure_ascii=False)}`。已经正常完成的原生任务不伪记为强制取消；底层供应端取消回执未断言。自有 PID 身份按注册创建时间和本轮路径核查，不操作他项进程。随后只读筛查本轮 native 路径下的原生模型/服务进程，无匹配在途进程；私有 stdio app-server 的关闭凭据单列保留。

证据分开存放：`runtime/DEADLINE_GATE_READBACK.json`、`runtime/DEADLINE_OWNED_STOP.json`、`runtime/DEADLINE_GOAL_PAUSE_READBACK.json`、`runtime/WATCHDOG_FINISHED.json`、`runtime/GOAL_FINAL_SUPPORTED_READBACK.json`。外层受支持 get_goal 再读同一 Goal 为 paused；没有仅凭本机日志代替远端状态。

保护范围以真实 R009 入口为基准核查，原有 missing recovery helper 保持原状，未恢复旧文件。没有三维/Pharos、C064、分叉、canonical/control、PR91 或他项服务操作。最终增量提交的范围与远端回读见 `delivery/FINAL_CLOSEOUT_*`；其最后回读回执本地保留，不为归档自身递归制造提交。

不自动 R010，不重置时钟，不派新研究或审查。R008 native memory 缺项与本轮真实审批拒绝保持原记录，没有绕过审批。
'''
with (ROOT/'CONTROL_CLOSEOUT.md').open('x',encoding='utf-8',newline='\n') as f:f.write(text)
files=[ROOT/'CONTROL_CLOSEOUT.md',D/'FINAL_CONTROL_SUMMARY.json']
files.extend(D.glob('FINAL_MATH_*'))
for pattern in ['FINAL_MATH_*.json','FINAL_MATH_PATHS.txt','FINAL_MATH_LAUNCH.json','GOAL_FINAL_SUPPORTED_READBACK.json','EARLY_CLOSE_REQUEST.json','DEADLINE_*.json','WATCHDOG_FINISHED.json','PAUSE_*.json']:
 files.extend(R.glob(pattern))
for name in ['DISPATCH_GATE.json','prepare_control_closeout.py','NATIVE_PROCESS_POST_CLOSE.json','observe_native_processes.py','request_delivery_close.py']:
 p=R/name
 if p.is_file():files.append(p)
for folder in ['production_goal_rpc']:
 files.extend((R/folder).glob('*'))
for folder in R.glob('pause_retry_*'):
 if folder.is_dir():files.extend(folder.glob('*'))
paths=sorted(set(p.relative_to(REPO).as_posix() for p in files if p.is_file()))
with (R/'FINAL_CLOSEOUT_SELECTION.json').open('x',encoding='utf-8') as f:json.dump({'at_utc':now,'paths':paths},f,indent=2);f.write('\n')
print(json.dumps({'goal':'paused','close_reason':done['reason'],'elapsed_minutes':elapsed/60,'files':len(paths),'owned_stop_actions':counts}))
