from publication import *
import re
tag='FINAL_STOP_006';C=R/'resumption_001'
def read(p):return json.loads(p.read_text(encoding='utf-8-sig'))
gate=read(C/'DEADLINE_GATE_READBACK.json');pause=read(C/'DEADLINE_GOAL_PAUSE_READBACK.json');done=read(C/'WATCHDOG_FINISHED.json');process=read(C/'FINAL_OWNED_PROCESS_AUDIT_006.json');app=read(C/'APP_GOAL_FINAL_PAUSED_006.json')
goal=app['response']['goal']
rpc_stop=read(C/'production_goal_rpc/STOP.json')
assert rpc_stop['only_owned_stdio_client'] and rpc_stop['returncode'] is not None
assert gate['status']=='CLOSED' and done['goal_status']=='paused'
assert pause['identity_preserved'] and pause['readback']['goal']['status']=='paused'
assert process['own_path_matches_remaining']==0
assert goal['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b' and goal['status']=='paused' and goal['createdAt']==1792119497
clock=read(R/'RUN_CLOCK.json');math=read(D/'FINAL_MATH_005_PUBLICATION.json')
elapsed=(datetime.datetime.fromisoformat(gate['at_utc'])-datetime.datetime.fromisoformat(clock['t0_utc'])).total_seconds()
close=ROOT/'CONTROL_CLOSURE.md';assert not close.exists()
close.write_text(f'''# R008 真实收尾

独立控制器已执行 early_delivery_close。原唯一 T0 与 2026-10-19T07:20:24.343136Z 截止不变；没有延长或重置窗口。

- 数学交付固定提交：`{math['commit']}`，同提交全部文件的远端逐字节回读已保存。
- 关闭派发真实时间：`{gate['at_utc']}`；gate 回读为 CLOSED。
- 同一 Goal 暂停及读回真实时间：`{pause['at_utc']}`；`identity_preserved=true`。
- 外层 app get_goal 再读：`{app['observed_at_utc']}`；同一 threadId、原 createdAt，status=paused。
- 原 T0 到关闭派发的墙钟时长：{elapsed:.3f} 秒，包含误停与恢复；这不是模型运行时长或额度用量。
- 本轮路径的实际本机进程复核：`{process['at_utc']}`，剩余匹配数 0。自有注册任务的逐项停止/已退出凭据在 DEADLINE_OWNED_STOP；原生各 turn 的正常完成与历史中断另有 lifecycle。

原 Goal 未标 complete，M/N2/X2/原题仍未证明。没有自动 R009、没有新 main/Goal，也未恢复三维或 Pharos。

MAIN005 最后裁决的 native memory_append 仍无成功回执：自动审批以所选模型容量不足拒绝。完整文件与实际拒绝记录已交付；没有改模型或绕过，也不因这项持久化缺口自动续研。

独立收尾不依赖数学 main 的最后回复。控制器 STOP 返回与 WATCHDOG_FINISHED 一同归档；当前未出现需要续研的许可。任何 provider 取消没有真实原生回执时仍为 UNKNOWN，本机进程消失不冒充 provider 取消成功。

证据目录：runtime/resumption_001/。本文件、暂停/自有任务凭据、实际 app Goal 返回及前一数学固定提交的回读一同进入 FINAL_STOP_006；该次固定提交后的新回读另存 delivery/FINAL_STOP_006_REMOTE_READBACK*.json。回读收据产生于其所验证提交之后，不声称收据包含在它验证的同一提交自身。
''',encoding='utf-8')
files=[close]
files += [p for p in C.rglob('*') if p.is_file() and p.name!='DISPATCH.lock' and '__pycache__' not in p.parts]
files += [p for p in D.iterdir() if p.is_file()]
files += [p for p in R.iterdir() if p.is_file() and p.suffix in {'.py','.json'}]
files=sorted(set(files));assert all(p.is_relative_to(ROOT) for p in files)
secret=re.compile(rb'(?:ghp_|github_pat_|sk-proj-)[A-Za-z0-9_-]{20,}')
assert not [str(p) for p in files if secret.search(p.read_bytes())]
put(R/f'{tag}_SELECTION.json',{'at_utc':now(),'paths':[p.relative_to(REPO).as_posix() for p in files],'same_goal_paused':True,'no_R009':True,'scope':'Incremental final independent control and exact prior publication readback; only R008'})
print(json.dumps({'tag':tag,'files':len(files),'same_goal_status':goal['status'],'elapsed_seconds_until_gate_close':elapsed}))
