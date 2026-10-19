from pathlib import Path
import json,datetime,hashlib
ROOT=Path(__file__).resolve().parents[1];RT=ROOT/'runtime'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def dt(s):return datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
stop=read(ROOT/'delivery/STOP_EVIDENCE.json');pause=read(RT/'DEADLINE_GOAL_PAUSE_READBACK.json');gate=read(RT/'DEADLINE_GATE_READBACK.json');clock=read(RT/'RUN_CLOCK.json')
goal=read(RT/'FINAL_GOAL_SUPPORTED_READBACK.json')['actual_tool_return']['goal']
assert goal['status']=='paused' and goal['threadId']=='01a142a2-c65a-7932-8fcb-cc05c5f7674b'
assert stop['normal_completed_all_roles'] and stop['no_remaining_owned_processes']
elapsed=(dt(pause['at_utc'])-dt(clock['t0_utc'])).total_seconds()
text=f'''# R010 真实停止证据

状态：**同一二维 Goal 已真实 paused，关闭新派发，自有原生模型任务均正常结束，无剩余自有模型/服务进程。** 这是基于实际接口与本机观察的本轮回执，不是数学 main 的最后回复代替控制。

| 事项 | 实际时间/凭据 |
|---|---|
| 唯一激活 | {clock['activation_id']} |
| T0（含准备） | {clock['t0_utc']}；香港15:44:08 |
| 六小时硬截止 | {clock['hard_end_utc']}；香港21:44:08；没有重置 |
| 最后原生数学阶段正常完成 | {read(RT/'dispatches/MAIN_003/COMPLETION.json')['at_utc']} |
| 数学固定提交/远端逐字节回读完成 | c58691fdc77d899f06bf4c2dc19214b37fb47d9a；74个变更文件PASS |
| 独立关闭派发 | {gate['at_utc']}；DISPATCH_GATE=CLOSED，已读回 |
| 同一Goal暂停并原生读回 | {pause['at_utc']}；首次请求成功，identity_preserved=true |
| 外层独立工具再次读回 | 2026-10-19 09:09:39 UTC；tools.get_goal返回同一Goal paused |
| 本机自有进程核对 | {stop['at_utc']}；剩余自有模型/工作流进程0，检查器自身单独标注 |
| 从T0到实际暂停 | {elapsed:.3f}秒，约85分28秒；非用满六小时 |

原生main `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`，problem `cb2d/CB2D-R001-20261016`，Goal `01a142a2-c65a-7932-8fcb-cc05c5f7674b` 未替换；Goal createdAt与原目标文本保持。新时间窗在RUN_CLOCK/ACTIVATION_BINDING中单独记录，不继承R009时钟或额度目标。

关闭原因：TASK允许在真实两阶段攻击、原main亲自合流和新非作者挑战后作有界CHECKPOINT。九个派发阶段均有exit_code=0、真实turn.completed和最终输出；独立控制器逐一观察注册自有PID已不存在，因此无需取消仍在工作的模型。没有虚构provider取消确认，正常完成与“取消UNKNOWN”分别留据。未停止其他项目进程或共享服务。

独立收尾不依赖数学main最后回复：production_watchdog早已单独运行，此次由EARLY_CLOSE_REQUEST触发相同路径，分别保存关闭门、逐项自有PID观察、status-only暂停及读回。原生stdio控制客户端亦已正常退出。没有PAUSE_PENDING、没有补时、没有自动R011。

原始凭据：runtime/EARLY_CLOSE_REQUEST.json；runtime/DEADLINE_GATE_READBACK.json；runtime/DEADLINE_OWNED_STOP.json；runtime/DEADLINE_GOAL_PAUSE_READBACK.json；runtime/FINAL_GOAL_SUPPORTED_READBACK.json；runtime/FINAL_OWNED_PROCESS_OBSERVATION.json；runtime/WATCHDOG_FINISHED.json；runtime/production_goal_rpc/RPC.jsonl和STOP.json；delivery/STOP_EVIDENCE.json。

数学研究已停止。随后仅增量归档这些控制凭据、固定提交和远端回读，不重新派研究/审查，不为归档重开Goal。数学状态仍CHECKPOINT：限定S接受，M/N2/X2/原题均未证明。
'''
with (ROOT/'STOP_EVIDENCE.md').open('x',encoding='utf-8',newline='\n') as f:f.write(text)
record={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'stop_document_sha256':hashlib.sha256((ROOT/'STOP_EVIDENCE.md').read_bytes()).hexdigest(),'elapsed_t0_to_pause_seconds':elapsed,'same_goal_paused':True,'control_archive_only_after_pause':True}
with (ROOT/'delivery/STOP_DOCUMENT_BINDING.json').open('x',encoding='utf-8') as f:json.dump(record,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps(record))
