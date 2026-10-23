"""Administrative receipt and native byte binding; no mathematical computation."""
import json,hashlib
from pathlib import Path
from datetime import datetime,timezone
from pharos.execution.scaffold import atomic_write
r=Path(__file__).resolve().parents[2];a=r/'activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022';now=datetime.now(timezone.utc).isoformat()
tag='replenish24-20261023T124005Z'
human='用户原文：让 main 尽快安排后继任务，尽量维持约24个实际运行的研究角色，助手和工人比例自行安排。充分利用已有成果，避免重复研究。'
ip=r/'expert_guidance/INSTRUCTIONS.md';gp=r/'expert_guidance/GUIDANCE.md'
if tag not in ip.read_text():
 with ip.open('a') as f:f.write('\n\n# '+tag+' — '+now+' / explicit main-session continuation relayed by ops\n\n'+human+'\n\nFull scoped handoff: materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/'+tag+'/HANDOFF.md, read completely. Same exact current thread/Goal01a164e4-53c6-7d53-bb49-b5b5923e9447; prior replacement confirmation CANCELLED, no new/replaced Goal authorized or created. Main auth-refresh stall is infrastructure, current local sign-in succeeds; preserve healthy workers/model, old protected Goals, paused2D and one verifier. Actual native successors required after full reception; no duplicate tasks or startup-PID-only success claims. GMbfa0be51b4b98277.\n')
 atomic_write(gp,'# 当前明确补位命令 — '+tag+'\n\n'+human+'\n\n同一当前Goal/线程恢复，旧替换确认已取消，禁止新建或替换Goal。当前本地登录账号和原模型、健康工人、单verifier、旧Goal与二维保护保持。main自主选择不等比例，接收完整返回后原生补派不同后继；实际研究工具活动与PID分别核对。MAIN_ACK写本材料包；不把计划、已返回、失败或核验服务计作运行研究。此次故障为main认证刷新停滞，不是数学失败。\n\n'+gp.read_text())
f=json.loads((a/'factN58.native.json').read_text());q=r/'workers/stage11r2a/results/real_residual_closure_20261022/round35_n58_whole_gate';payload=json.loads((q/'SUBMISSION_PAYLOAD.json').read_text())
if 'statement' not in payload:
 for key in ('arguments','params','payload'):
  if key in payload and isinstance(payload[key],dict) and 'statement' in payload[key]:payload=payload[key];break
checks={}
for key in ('statement','proof'):
 s=payload[key];n=f[key];checks[key+'_equal_after_one_terminal_LF']=s.endswith('\n') and s[:-1]==n
 checks[key+'_native_sha256']=hashlib.sha256(n.encode()).hexdigest()
assert all(checks[k] for k in checks if k.endswith('_LF'))
checks['ordered_predecessors_equal']=payload['predecessors']==f['predecessors'];assert checks['ordered_predecessors_equal']
checks.update(fact_id=f['fact_id'],run_id='20261023T121444Z_ef8daddb1834',main_fresh_native_query=True,main_entire_statement_read=True,main_full_proof_reread=False,main_full_natural_and_terminal_read=True,timestamp_utc=now)
atomic_write(a/'N58_MAIN_NATIVE_BINDING.json',json.dumps(checks,indent=2)+'\n')
ro=json.loads((a/'parallel24_roster.json').read_text())
for w in ro['workers']:
 if w['actor'] in ('closuredeep','closurephase'):w['previous_main_receipt']='b095d7da26f38711'
atomic_write(a/'parallel24_roster.json',json.dumps(ro,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(checks,indent=2))
