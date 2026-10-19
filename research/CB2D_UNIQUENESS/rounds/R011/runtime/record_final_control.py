"""Read actual completed closure receipts; no model, Goal mutation or process kill."""
from pathlib import Path
import json,datetime,subprocess,os,hashlib
ROOT=Path(__file__).resolve().parents[1];R=ROOT/'runtime';D=ROOT/'delivery'
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def put(p,o):
 with Path(p).open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
clock=load(R/'RUN_CLOCK.json');bind=load(R/'ACTIVATION_BINDING.json')
gate=load(R/'DEADLINE_GATE_READBACK.json');pause=load(R/'DEADLINE_GOAL_PAUSE_READBACK.json')
outer=load(R/'GOAL_TOOL_FINAL_READBACK.json');finished=load(R/'WATCHDOG_FINISHED.json')
stops=load(R/'DEADLINE_OWNED_STOP.json');rpcstop=load(R/'production_goal_rpc/STOP.json')
assert gate['status']=='CLOSED' and finished['goal_status']=='paused'
assert pause['identity_preserved'] and pause['readback']['goal']['status']=='paused' and outer['goal']['status']=='paused'
assert pause['readback']['goal']['threadId']==outer['goal']['threadId']==bind['goal_thread_id']
before=load(R/'GOAL_TOOL_ACTIVE_READBACK.json')['goal']
assert before['createdAt']==outer['goal']['createdAt']==1792119497
assert before['objective']==outer['goal']['objective']==pause['readback']['goal']['objective']
assert all(x['action']=='already_absent' and not x['observation']['present'] for x in stops['receipts'])
assert rpcstop['returncode']==0
ledger=load(ROOT/'DISPATCH_LEDGER.json');assert ledger['all_completed']
pub=load(D/'MATH_FINAL_004_PUBLICATION.json');rb=load(D/'MATH_FINAL_004_REMOTE_READBACK.json')
assert rb['all_equal'] and rb['commit']==pub['commit']

# Read only named controller PIDs and command lines identifying this R011 native workspace.
controller_ids=[load(R/'WATCHDOG_LAUNCH.json')['pid'],load(R/'WATCHDOG_ARMED.json')['pid'],load(R/'production_goal_rpc/PROCESS.json')['pid']]
prefix=str(ROOT/'native').lower();slashprefix=prefix.replace('\\','/')
ps="""$ids=@(%s); $prefix='%s'; $slashprefix='%s'; $own=@(); $controllers=@(); Get-CimInstance Win32_Process | ForEach-Object { if($ids -contains $_.ProcessId){$controllers += [pscustomobject]@{pid=$_.ProcessId;name=$_.Name;created_utc=$_.CreationDate.ToUniversalTime().ToString('o')}}; if($_.CommandLine -and $_.Name -in @('codex.exe','python.exe','pythonw.exe','node.exe') -and $_.ProcessId -notin @(%s)){ $c=$_.CommandLine.ToLowerInvariant(); if($c.Contains($prefix) -or $c.Contains($slashprefix)){$own += [pscustomobject]@{pid=$_.ProcessId;name=$_.Name;created_utc=$_.CreationDate.ToUniversalTime().ToString('o');command=$_.CommandLine}} } }; [pscustomobject]@{checked_controller_pids=$ids;controller_pids_present=$controllers;native_workspace_processes=$own} | ConvertTo-Json -Depth 5 -Compress"""%(','.join(map(str,controller_ids)),prefix,slashprefix,','.join(map(str,[os.getpid(),os.getppid()])))
raw=subprocess.check_output(['powershell','-NoProfile','-Command',ps]);snapshot=json.loads(raw.decode('utf-8-sig'))
put(R/'FINAL_OWNED_PROCESS_READBACK.json',{'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'read_only':True,'scope':'Registered isolated controllers plus R011-native command paths; no unrelated process actions','snapshot':snapshot})
assert not snapshot['controller_pids_present'] and not snapshot['native_workspace_processes']
pause_time=datetime.datetime.fromisoformat(pause['at_utc']);t0=datetime.datetime.fromisoformat(clock['t0_utc'])
elapsed=(pause_time-t0).total_seconds()
state={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'binding':bind,'mathematical_status':'CHECKPOINT; complete X0/X2/N2/M/original theorem UNPROVED','fixed_math_commit':pub['commit'],'fixed_math_changed_files':rb['file_count'],'fixed_math_remote_bytes_equal':True,'gate':gate,'same_goal_pause_readback_at_utc':pause['at_utc'],'goal_status':'paused','same_goal_createdAt':outer['goal']['createdAt'],'same_goal_objective_unchanged':True,'independent_goal_tool_readback':'runtime/GOAL_TOOL_FINAL_READBACK.json','early_close':True,'elapsed_seconds_t0_to_pause':elapsed,'hard_end_unchanged':clock['hard_end_utc'],'native_stages_completed':len(ledger['stages']),'all_registered_own_processes_absent':True,'registered_owned_entries':len(stops['receipts']),'controller_self_exit_and_stdio_stop_verified':True,'provider_cancellation':stops['provider_cancellation'],'provider_cancellation_scope':'All eight turns had turn.completed and native exit 0 before closure. No claim of a separate provider-cancellation API receipt.','pause_pending':False,'research_after_pause':False,'remaining_work':'Incremental archival and fixed-commit readback only','next_round_authorized':False,'new_main_or_goal_created':False,'other_project_targets':[]}
put(ROOT/'CONTROL_STATE.json',state)
text=f'''# R011 真实收尾与交付

2026-10-19。同一二维 Goal 已 **paused**；关闭派发、任务核对和暂停读回都有真实凭据。此为提前有界冻结，不是六小时用满，不是原题完成。暂停后仅进行本轮收尾记录的增量归档与远端回读，没有继续数学研究或审查。

| 事件 | 实际时间/证据 |
|---|---|
| 唯一 T0，含准备 | {clock['t0_utc']} |
| 不变 hard end | {clock['hard_end_utc']}（北京时间次日 01:25:34） |
| 最后原生 main 完成 | {load(R/'dispatches/MAIN_003/COMPLETION.json')['at_utc']}；turn.completed、exit 0 |
| 最终数学正文固定提交 | `{pub['commit']}`；{rb['file_count']} 个变更文件远端原字节全部相等 |
| 请求既有独立收尾 | {load(R/'EARLY_CLOSE_REQUEST.json')['at_utc']} |
| 派发关闭并读回 | {gate['at_utc']}；CLOSED / early_delivery_close |
| 自有任务逐项核对完成 | {stops['at_utc']}；9 个登记项全部已不存在 |
| 同一 Goal 暂停并读回 | {pause['at_utc']}；第 1 次尝试成功 |
| 另一路 Goal 工具读回 | 2026-10-19 12:45:08 UTC 后时钟记录；实际返回 paused |
| 自有 stdio 控制客户端退出 | {rpcstop['at_utc']}；returncode 0 |

T0 至真实暂停约 {elapsed/60:.2f} 分钟。8 次原生派发均在收尾前完成，实际并发峰值 4（含 main）。9 个进程登记项包括 MAIN003 的额外已核实 native child，不表示派发了第九项任务。独立进程回读再次确认本轮 native 路径下无模型/服务进程，两个 watchdog 进程和自有 stdio 客户端均已退出。没有对其他项目发起停止动作。停止凭据中的 provider cancellation 为 UNKNOWN：本轮所有 native turn 已实际完成，没有另一次供应商取消接口凭据，不伪造该类回执。

Goal 的 threadId `{bind['goal_thread_id']}`、createdAt `1792119497` 和原 objective 保持不变。支持接口只对该既有 Goal 设置 status，再读取；随后当前聊天的 `get_goal` 也确认 paused。没有创建替代 Goal/main，没有修改数据库或共享服务。原 Goal 文案保留历史 R001 时窗；R011 的唯一时钟由本轮绑定记录控制，未继承旧窗口。

收尾路径在 main 最后回复之前已独立启动。本轮发现后续 launcher 使用了相对脚本参数，原 watchdog 的绝对 R011 路径保护会拒绝终止这些 wrapper；原件及此限制保留。发现时在途 MAIN003 的真实 native child 已核对 parent、创建时间和绝对 R011 命令并额外登记；没有修改共享服务、重启控制器或改变 deadline。已结束的早期阶段没有补造“提前具备此登记”的记录。本次实际关闭时全部任务已自然完成，9 项均返回 already_absent，没有依靠误杀或声称实测了未发生的强制取消。

`runtime/DEADLINE_GATE_READBACK.json`、`DEADLINE_OWNED_STOP.json`、`DEADLINE_GOAL_PAUSE_READBACK.json`、`WATCHDOG_FINISHED.json`、`FINAL_OWNED_PROCESS_READBACK.json` 和 `production_goal_rpc/` 保存完整链。`runtime/GOAL_TOOL_FINAL_READBACK.json` 是另一工具真实返回。无 PAUSE_PENDING；未补时、未自动 R012。

数学正文和输入先后固定：输入 `79dec955f01279bcd64cba53484ee8696015ff23`；第一波 `464d334acc4b936eb3763d18e2f6faf9b0abca8f`；第二波 `23d2823f043f364c707968f26414cbf83b5fb1a1`；最终数学 `{pub['commit']}`。每步只提交 R011 并按提交 SHA 回读变更文件原字节。最终控制凭据将作为 `CONTROL_SEAL_005` 增量提交；其真实提交及最后回读见 `delivery/CONTROL_SEAL_005_PUBLICATION.json` 与 `CONTROL_SEAL_005_REMOTE_READBACK.json`。最后回读回执本地保存，不虚构一个包含自身后验回读的提交。

旧 R001–R010 与 recovery 的入口快照有 23352 个文件；历次隔离检查均逐字节不变，原预存 recovery checker helper 删除未恢复或提交。最终隔离再查随 seal 记录。三维/Pharos/C064/分叉/canonical/control/PR91 没有被作为操作目标，也没有创建 PR。原 memory/search 拒绝、缺失及 native 历史投影警告保留；没有绕过原生审批或声称 memory 追加成功。verifier 8092 入口不可达且无完整 blueprint，未提交整题验证，也未重启服务。

完整 X0、X2、N2、M、原题均未证明。单一数学决定及第一未证步骤见 `DECISION.md` 和 `REPORT.md`；有限结果与审查范围不因控制成功而升级。
'''
with (ROOT/'CONTROL_AND_DELIVERY.md').open('x',encoding='utf-8') as f:f.write(text)
print(json.dumps({'goal_status':'paused','elapsed_minutes':elapsed/60,'all_registered_absent':True,'native_path_processes':0,'controller_pids_present':0,'archive_only':True}))
