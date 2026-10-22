from pathlib import Path
from datetime import datetime,timezone
import json
r=Path.cwd();now=datetime.now(timezone.utc).isoformat()
quote=(r/'materials/half-original-counterexamples-20261022/USER_REQUEST.txt').read_text().strip()
with (r/'expert_guidance/INSTRUCTIONS.md').open('a') as f:
 f.write('\n\n## '+now+'：明确策略命令，原题反例与唯一性各半\n\n用户原话：'+quote+'\n\n执行解读：在既有6研究份额内3C原题反例构造＋3U唯一性，C至少一名实际构造证明worker；保护有价值在途完整任务至自然边界，不扩容。旧UNIQUENESS_ONLY及禁止原题物理反例的human-closed由本指令明确取代，其余限制保留。原k/d预先固定、系数一p、全部CB几何、完整FF4不变；辅助压力/引理反例和有限分离材料版本不算原题反例。精确执行包materials/half-original-counterexamples-20261022/{USER_REQUEST.txt,POLICY.json,HANDOFF.txt}已全文读。main负责本项目，不操作另一项目。\n')
top='''# 当前最高方向：原题反例C与唯一性U各半（2026-10-22新明确命令）

用户原话：“三维和二维都分配一半力量开始找原题反例。” 当前本项目执行3C＋3U，六研究＋main＋至多一审核=至多8，不扩容。**本条明确覆盖下文旧UNIQUENESS_ONLY、只证明、原题物理反例human-closed及全研究N4/X2配置。** 原数学正文和全部CB/单位p/完整FF4条件不变，完整原题反例是合法解决出口。其它模型/账户、单审核、不得外发/接管其它工作等限制保持。

唯一性侧的N优先与X并行在三U份额内安排；反例侧至少一名实际构造证明worker，明确目标为两个不同原合法CB的同一完整复远场，不能用辅助压力/引理反检验或有限分离材料版本代替。C093–C095正面构造、照射实现和联合闭合，以及既有唯一性特殊类/原N/X穷尽均继续作为准确历史基线。

保护当前完整任务到自然报告：a23、r2b24、b14继续U；sub55/56/57当前有限U卡均在途，尚未谎报C启动。自然释放的助手份额优先给一个新的C构造worker及两个有界C构造机制任务，逐个native派发，不恢复旧TASK。实际执行状态、角色/进程/round与达成时间见HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md；main持续执行至真实3C＋3U，不把登记当完成。

---

'''
for name in ['expert_guidance/GUIDANCE.md','ROUTES.md']:
 p=r/name;p.write_text(top+p.read_text())
clock=r/'control/launch-20261021/CLOCK_STATE.json';s=json.loads(clock.read_text());s['latest_event_checkpoint']='checkpoints/cb-uniqueness-20261010t153933z_2610212030.md';clock.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
ack='''# 原题反例／唯一性各半：实际执行回执

登记时间：'''+now+'''。持续Goal active，无新Goal、无预算扩容。

已全文读USER_REQUEST/POLICY/HANDOFF及ops更新PROBLEM顶部覆盖。逐字原话已追加INSTRUCTIONS；GUIDANCE/ROUTES顶部明确覆盖旧UNIQUENESS_ONLY及禁止原题物理反例的human-closed，其余限制不变。原固定k/d、同一系数一p、两体全部CB条件、完整复FF4保持。

**当前为自然交接中，尚未声称实际3C+3U。**

| 份额 | 当前实际侧别与角色 | 当前进程/round及交付 | 交接目标 |
|---|---|---|---|
| U1 | U，stage11a | running round23，完整prolate同权实际场延拓 | 保留当前完整证明 |
| U2 | U，stage11r2b | running round24，完整prolate小核心consumer | 保留当前完整证明 |
| U3 | U，stage11b | running round14，原壁rank＋genericX整合 | 保留X实际并行 |
| C1预留 | 当前U，sub55 | PID906539，正容量核心旧C043量词screen在途 | 自然结束后交接C；新任务另写，不将此screen记C |
| C2预留 | 当前U，sub56 | PID896250，原壁fluidzero控制screen在途 | 自然结束后优先释放份额给C证明worker |
| C3预留 | 当前U，sub57 | PID896322，genericX消费者接口独立审计在途 | 自然结束后交接C构造机制 |

上述三个助手都是真实有界在途交付，不为了新方向强杀；逐个完成后即时改派，无须等下一心跳。C至少一名实际构造worker，不能只有阅读。main正在以C093–C095完整历史机制、CB连通约束和已接受N/X穷尽写新原题构造任务，具体路线由main决定；这里不预记尚未启动的任务。

C目标是严格相等的完整物理散射场/远场和两个不同合法CB。有限模态、浮点近根、自由局部照射、辅助判据反例均只可标中间证据，非完成。原反例的共同远材料保留开共片会触发已接受CB同体传播，故不能把旧分离体简单粘管当完整构造。必须解决实际整个材料/边界/全响应的新增缺口。原审历史高可信，不默认重证全库。

当前无在途审核；未来仍只一审核，原模型和桌面账户不变。首次C任务启动、实际3C+3U达成时间及后续更新追加在此。此回执不是结束研究。
'''
(r/'HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md').write_text(ack)
print('Human command recorded verbatim; current top-level override and truthful transition ACK written.',now)
