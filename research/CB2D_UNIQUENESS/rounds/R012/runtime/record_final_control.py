"""Record actual R012 closure. Read receipts only; no Goal mutation or process kill."""
from pathlib import Path
import json,datetime,subprocess,os
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';D=ROOT/'delivery'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def put(p,o):
 with Path(p).open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
clock=load(R/'RUN_CLOCK.json');bind=load(R/'ACTIVATION_BINDING.json')
gate=load(R/'DEADLINE_GATE_READBACK.json');pause=load(R/'DEADLINE_GOAL_PAUSE_READBACK.json')
outer=load(R/'GOAL_TOOL_FINAL_READBACK.json');finished=load(R/'WATCHDOG_FINISHED.json')
stops=load(R/'DEADLINE_OWNED_STOP.json');rpcstop=load(R/'production_goal_rpc/STOP.json')
assert gate['status']=='CLOSED' and finished['goal_status']=='paused'
assert pause['identity_preserved'] and pause['readback']['goal']['status']==outer['goal']['status']=='paused'
assert pause['readback']['goal']['threadId']==outer['goal']['threadId']==bind['goal_thread_id']
before=load(R/'GOAL_TOOL_ACTIVE_READBACK.json')['goal']
assert before['createdAt']==outer['goal']['createdAt']==1792119497
assert before['objective']==outer['goal']['objective']==pause['readback']['goal']['objective']
assert all(x['action']=='already_absent' and not x['observation']['present'] for x in stops['receipts'])
assert rpcstop['returncode']==0
ledger=load(ROOT/'DISPATCH_LEDGER.json');assert ledger['all_ended']
pub=load(D/'MATH_FINAL_004_PUBLICATION.json');rb=load(D/'MATH_FINAL_004_REMOTE_READBACK.json')
assert rb['all_equal'] and rb['commit']==pub['commit']

ids=[load(R/'WATCHDOG_LAUNCH.json')['pid'],load(R/'WATCHDOG_ARMED.json')['pid'],load(R/'production_goal_rpc/PROCESS.json')['pid']]
native=str(ROOT/'native').lower();runner=str(R/'run_native.py').lower()
ps="""$ids=@(%s); $needles=@('%s','%s','%s','%s'); $own=@(); $controllers=@(); Get-CimInstance Win32_Process | ForEach-Object { if($ids -contains $_.ProcessId){$controllers += [pscustomobject]@{pid=$_.ProcessId;name=$_.Name;created_utc=$_.CreationDate.ToUniversalTime().ToString('o');command=$_.CommandLine}}; if($_.CommandLine -and $_.Name -in @('codex.exe','python.exe','pythonw.exe','node.exe') -and $_.ProcessId -notin @(%s)){ $c=$_.CommandLine.ToLowerInvariant(); foreach($needle in $needles){if($c.Contains($needle)){$own += [pscustomobject]@{pid=$_.ProcessId;name=$_.Name;created_utc=$_.CreationDate.ToUniversalTime().ToString('o');command=$_.CommandLine};break}} } }; [pscustomobject]@{checked_controller_pids=$ids;controller_pids_present=$controllers;native_or_runner_processes=$own} | ConvertTo-Json -Depth 5 -Compress"""%(','.join(map(str,ids)),native,native.replace('\\','/'),runner,runner.replace('\\','/'),','.join(map(str,[os.getpid(),os.getppid()])))
raw=subprocess.check_output(['powershell','-NoProfile','-Command',ps]);snapshot=json.loads(raw.decode('utf-8-sig'))
put(R/'FINAL_OWNED_PROCESS_READBACK.json',{'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'read_only':True,'scope':'Named isolated controller PIDs and exact R012 native/runner paths, both slash forms; no other process operations','snapshot':snapshot})
assert not snapshot['controller_pids_present'] and not snapshot['native_or_runner_processes']
elapsed=(datetime.datetime.fromisoformat(pause['at_utc'])-datetime.datetime.fromisoformat(clock['t0_utc'])).total_seconds()
completed=[x for x in ledger['stages'] if x['status']=='COMPLETED']
interrupted=[x for x in ledger['stages'] if x['status']=='LOCALLY_INTERRUPTED_NOT_COMPLETED']
state={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'binding':bind,'mathematical_status':'CHECKPOINT; complete X0/X2/N2/M/original theorem UNPROVED; no new actual configuration exclusion','fixed_math_commit':pub['commit'],'fixed_math_changed_files':rb['file_count'],'fixed_math_remote_bytes_equal':True,'gate':gate,'same_goal_pause_readback_at_utc':pause['at_utc'],'goal_status':'paused','same_goal_createdAt':outer['goal']['createdAt'],'same_goal_objective_unchanged':True,'independent_goal_tool_readback':'runtime/GOAL_TOOL_FINAL_READBACK.json','early_close':gate['reason']=='early_delivery_close','elapsed_seconds_t0_to_pause':elapsed,'hard_end_unchanged':clock['hard_end_utc'],'native_stages_completed':len(completed),'native_stages_interrupted':len(interrupted),'all_native_stages_ended':True,'all_registered_own_processes_absent':True,'registered_owned_entries':len(stops['receipts']),'controller_self_exit_and_stdio_stop_verified':True,'provider_cancellation':'UNKNOWN; B001/C001 were locally terminated with process-absence receipts, no provider cancellation acknowledgement. Other completed turns are not cancellation receipts.','pause_pending':(R/'PAUSE_PENDING.json').exists() and not (R/'PAUSE_PENDING_RESOLVED.json').exists(),'research_after_pause':False,'remaining_work':'Incremental archival and fixed-commit readback only','next_round_authorized':False,'new_main_or_goal_created':False,'other_project_targets':[]}
put(ROOT/'CONTROL_STATE.json',state)
early=load(R/'EARLY_CLOSE_REQUEST.json')
text=f'''# R012 实际收尾与交付

同一二维 Goal 已由支持接口暂停并读回，当前聊天 `get_goal` 再次确认 **paused**。这是本轮有界冻结，不是原题完成。暂停后只作增量归档与固定提交回读，不继续数学推导、模型审查或 R013。

| 事件 | 实际证据 |
|---|---|
| 唯一 T0（含准备） | {clock['t0_utc']} |
| 不变六小时 hard end | {clock['hard_end_utc']}（香港时间 2026-10-20 03:25:42） |
| 原 main 最后完成 | {load(R/'dispatches/MAIN_003/COMPLETION.json')['at_utc']} |
| 数学固定提交 | `{pub['commit']}`；{rb['file_count']} 个变更文件远端原字节全部相同 |
| 请求既有独立收尾 | {early['at_utc']} |
| 关闭派发并读回 | {gate['at_utc']}；{gate['status']} / {gate['reason']} |
| 自有任务核对 | {stops['at_utc']}；{len(stops['receipts'])} 项均已不存在 |
| 同一 Goal 暂停并读回 | {pause['at_utc']}；第 {pause['attempt']} 次尝试 |
| 自有 stdio 客户端退出 | {rpcstop['at_utc']}；returncode 0 |

T0 至真实暂停约 {elapsed/60:.2f} 分钟。{len(completed)} 次 native 阶段实际完成，{len(interrupted)} 次保持“本机中断而非完成”。B001/C001 公开方向触及 TASK §1 冻结的辅助返回路线，13:41 左右已按实际自有进程标识停止；随后用同一 B/C 身份执行纠正后的 002 阶段。中断请求、taskkill 返回、PID 创建时间及读回均保留。供应商取消确认 **UNKNOWN**，没有以本机进程消失补造远端取消回执，也没有把中断稿称作完整证明。

独立收尾在数学 main 最后回复之前已经启动，使用原支持接口的隔离 stdio 包装。所有本轮模型 wrapper 都以绝对 R012 脚本路径启动并登记实际子 Python PID；保留 launcher 与 child 的区别。最终只读进程检查覆盖两个斜杠形式的精确 R012 native/runner 路径、watchdog launcher/child 和自有 stdio 客户端，均不存在。没有对其他项目实施停止动作。

Goal threadId `{bind['goal_thread_id']}`、createdAt `1792119497`、原 objective 不变；main `{bind['RUN_ID']}`、problem `{bind['problem_id']}` 亦未替换。旧目标文案中的历史时窗没有复用，本轮由唯一 RUN_CLOCK 控制。支持接口只改既有 Goal 的 status；无数据库、共享服务、权限配置或旧任务修改。

完整链见 `runtime/DEADLINE_GATE_READBACK.json`、`DEADLINE_OWNED_STOP.json`、`DEADLINE_GOAL_PAUSE_READBACK.json`、`WATCHDOG_FINISHED.json`、`FINAL_OWNED_PROCESS_READBACK.json`、`production_goal_rpc/` 和 `GOAL_TOOL_FINAL_READBACK.json`。断网不补时；若曾出现 pending，其原记录保留并由后续回读说明，不以日志缺失猜原因。

输入、首波、第二波和最终数学分别固定于 delivery 下相应 PUBLICATION/REMOTE_READBACK 文件。`CONTROL_SEAL_005` 只追加本次真实控制收尾与此前回读回执。其最后后验回读保存在本地，不虚构一个包含自身后验回读的提交。每步仅提交 R012，旧 R001–R011/recovery 按实际入口快照逐字节核查；预存删除不恢复、不提交。全部其他保护项不作为操作目标，无 PR、merge、force push 或服务重启。

原 memory/search 拒绝、缺失及 durable rollout 投影警告按实际日志保留，原因 UNKNOWN；没有补造持久化成功。当前 verifier 入口不可达且没有完整 blueprint，未提交整题验证。控制与回读成功不提升数学或审查等级；完整 X0/X2/N2/M/原题仍未证明。
'''
with (ROOT/'CONTROL_AND_DELIVERY.md').open('x',encoding='utf-8') as f:f.write(text)
print(json.dumps({'goal_status':'paused','elapsed_minutes':elapsed/60,'native_completed':len(completed),'native_interrupted':len(interrupted),'all_owned_absent':True,'archive_only':True}))
