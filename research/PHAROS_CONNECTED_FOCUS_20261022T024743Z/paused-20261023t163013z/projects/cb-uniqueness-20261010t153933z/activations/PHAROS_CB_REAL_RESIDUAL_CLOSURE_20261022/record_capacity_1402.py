"""Administrative receipt update from observed native processes/activity."""
import json
from pathlib import Path
from pharos.execution.scaffold import atomic_write
r=Path(__file__).resolve().parents[2];a=r/'activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022'
ack=json.loads((r/'materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/replenish24-20261023T124005Z/MAIN_ACK.json').read_text())
print(json.dumps({'timestamp':ack['timestamp_utc'],'counts':ack['actual_counts'],'live_with_successful_tools':ack['live_roles_with_observed_research_activity'],'startup_only':[x['actor'] for x in ack['started_activity_pending']],'auth_failed':[x['actor'] for x in ack['failed_or_retrying']],'roles':[(x['actor'],x['task'],x.get('loop_pid',x.get('launcher_pid'))) for x in ack['running']]},ensure_ascii=False,indent=2))
roster=json.loads((a/'parallel24_roster.json').read_text())
next(x for x in roster['workers'] if x['actor']=='closuregate')['previous_main_receipt']='c46e26982fd60c2b'
atomic_write(a/'parallel24_roster.json',json.dumps(roster,ensure_ascii=False,indent=2)+'\n')
c=a/'PARALLEL24_COMMON.md'
head='Current14:02 sole-gate update: closuregate nativeR2 ONLY may preflight then submit ENTIRE adjointR4 AUTHOR0f7a52b8f864b0b5 once under ADJOINT4_GATE_RELEASE.json. R1deep5 consumedterminalaccepted60541, no reuse. All research roles NO fact_submit. Strong-X range/profile price remains conditional on actual optical tests and is not physical finite realization.\n\n'
if not c.read_text().startswith('Current14:02'):atomic_write(c,head+c.read_text())
routes=r/'ROUTES.md'
event='14:02 UTC allocation event: complete four-return/directledger receipt2f973271b33dd67b adds NEWinitial opticaldivisor candidate (different fullprofile, not oldac6/60541), actual finitecarrier positive-mean/moment interface, channelcut witness with unpaid observationinterface, and BudgetR3 linear-path/cone/kernel corrections. Distinct successors70newinitialouterpayer,77actualmomentimage,78cutobservationprice,85expandingballprice started afterreceipt. Existing healthywork retained. Only newgateclosuregateR2 ENTIREadjR4afterfullpreflight, source0f7a52b8f864b0b5; main wholeS read, independentwholeadvice+ledger0258 received. It is a load-bearing strong-X/conditionalprice theorem, not a claim rawfrozenquartererror or usefulphysicalstep. Native60541 unchanged; no newcheckpointforallocationonly. Nextcontrol14:04:10,macro14:34:10.\n\n'
if not routes.read_text().startswith('14:02 UTC'):atomic_write(routes,event+routes.read_text())
pp=a/'PROGRESS_20261023.md'
text='''14:02 UTC 实际补位回执：14:01:45实查为 **8名证明工人＋17名原生助手，共25名运行研究角色**，符合约24人的动态投入；单一核验消费者另列。成功工具活动和仅启动待确认项以[MAIN_ACK](../../materials/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/replenish24-20261023T124005Z/MAIN_ACK.json)逐角色记录。已发布[13:58完整检查点](../../checkpoints/cb-uniqueness-20261010t153933z_2610231358.md)，完整继承旧路线与定理，仅把实际共同深域族新增为已验事实。唯一后继核验现审完整adjointR4的强范围/条件价格，不预称其原始目标或物理预算已解决。同一长期Goal继续。

'''
if not pp.read_text().startswith('14:02 UTC'):atomic_write(pp,text+pp.read_text())
