from pathlib import Path
from datetime import datetime,timezone
import json
r=Path.cwd();now=datetime.now(timezone.utc).isoformat()
replacements={
'U1':'| U1 | stage11a，实际running round27 | 完整强解析oblate full-fiber整合：actual F全证＋Z/O完整模块＋任意B消费者；正容量核心退出 | 22:41:30UTC前确认新round27；r2b27完整223614Z报告已读自然结束，a26完整报告已读后assign/cmp |',
'U2':'| U2 | sub55，PID1168515 | r2b27完整1935行消费者及整合接口独立读；原Z/O全文信用按实际字节复用 | 22:41:17UTC原生新TASK；旧actualforward全文审读自然结束，main全卡已读，ADVICE无所见gap非接受 |'
}
for name in ['ROUTES.md','expert_guidance/GUIDANCE.md','HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md']:
 p=r/name;lines=p.read_text().splitlines();done=set()
 for i,line in enumerate(lines):
  for side,row in replacements.items():
   if side not in done and line.startswith('| '+side+' |'):lines[i]=row;done.add(side)
 assert done==set(replacements)
 t='\n'.join(lines)+'\n';t=t.replace('当前22:37UTC核实六份研究','当前22:42UTC核实六份研究',1);p.write_text(t)
note='''
22:42UTC U-N自然交接：r2b27完整消费者自然结束，main全文读其223614Z报告并核与packet报告字节相同，完整S_CONSUMER已读；sub55实际forward全S161/P1043/承重原来源独立读无所见gap，main全卡/reader附录已读。两对象仍AUTHOR_UNVERIFIED。新a27完整F＋C整合任务nativeassign/cmp成功；首次start后立即graceful发生启动竞态，未开始round即停，未冒记研究。main重start，实际running27确认后才graceful至当前自然报告；新task真正生效。sub55旧进程自然结束后22:41:17UTC接完整消费者审读。无gate。GM66d3a9f791d0409a。

源预算机制仍不是一般CB：已知体需指定强解析oblate邻域、全actual延拓和完整参考共同零集控制；未知B无附加限制。新正容量核心利用全H1预算与两物理面的非零jump，不能将xi=0常微分方程正则误认为物理盘可去。总3C3U/0gate，下一控制22:45:31UTC不重置。
'''
for name in ['ROUTES.md','HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md']:
 with (r/name).open('a') as f:f.write('\n'+note)
p=r/'control/launch-20261021/HALF_SPLIT_CURRENT_STATE.json';s=json.loads(p.read_text());s['observed_at_utc']=now
s['U'][0]={'role':'stage11a','round':27,'started_before_utc':'2026-10-21T22:41:30Z','task':'U_OBLATE_COMPLETE_FULL_FIBER_INTEGRATION.md','actual_round_running_confirmed':True,'previous_worker':'stage11r2b','previous_report':'20261021T223614Z.md','previous_natural_report_main_read':True}
s['U'][1]={'role':'sub55','pid':1168515,'start_utc':'2026-10-21T22:41:17Z','task':'helper_u_oblate_consumer_whole_review.md','previous_task_naturally_completed':True,'main_read_whole_return':True}
p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n');print('Two actual U-N handoffs recorded; six total research shares.')
