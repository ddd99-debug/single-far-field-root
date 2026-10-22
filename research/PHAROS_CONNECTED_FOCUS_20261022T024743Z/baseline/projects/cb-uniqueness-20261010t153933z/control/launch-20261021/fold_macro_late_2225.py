from pathlib import Path
from datetime import datetime,timezone
import json,re
r=Path.cwd();now=datetime.now(timezone.utc).isoformat()
u2='| U2 | sub55，PID1141318 | a26完整1043行actual oblate全m前向/全physicaldomain/双面稳定独立审读，核与r2b27消费者接口 | 22:25:05UTC前新原生启动；a26完整222040Z报告/S/RESULT已main读，作者成功非接受 |'
u3='| U3 | sub58，PID1138368 | 定向恢复C078–C080尚未读清的原审positive源机制，寻找exceptionalX独立输入 | 22:23:44UTC新原生任务；b16完整222050Z失败报告main读，fixedD方向捷径不再standingallocation |'
for name in ['ROUTES.md','expert_guidance/GUIDANCE.md','HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md']:
 p=r/name;s=p.read_text();head,rest=(s.split('\n---\n',1) if name!='HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md' else (s,''))
 lines=head.splitlines()
 for i,line in enumerate(lines):
  if line.startswith('| U2 |'):lines[i]=u2
  elif line.startswith('| U3 |'):lines[i]=u3
 head='\n'.join(lines).replace('当前22:19UTC核实六份研究','当前22:25UTC核实六份研究')+'\n'
 p.write_text(head+('\n---\n'+rest if rest else ''))
note='''
## 22:25宏审结束前晚到完整返回

a26完整actualoblate前向作者稿GMc8afab7059f0d46d已自然交付，main全S161/RESULT/222040Zreport读，未全P1043。S/P哈希40753679059552014477dccbf6281bc60a7a96f21bd77cc8c7a3ed757b464600/8664636928513447f96397b8af5567adaf71c6ca322958a5a9737c15dc7b49fe；fullGM72887chars。claims wholeR3\\K physicalcomplexdomain/globalC||g||、allmthroughxi0、两physicalsheet统一到zeroheight、internalwholeoddloadjump。未验，sub55本人完整独立读新任务已实际启动；r2b27完整consumer仍进行，不重派forward。

b16 wholeGM792884b5dfae89d6/deadendaa441aed3362097d完整boundedprobe自然结束，main全RESULT/report读：fullHankeltail与导数内证、monopole/commonphase失败具体，未有physicalzero或全频无零，无motivatedrectangle不计算。fixedD/genericdirection入口仍未证未反驳，停止standing/intervalscan。U3新sub58按仍unknown的C078–80 statement/review先筛至多一承重P，寻找positiveactualsource机制，非全库重读或以未知判假。两新任务在自然释放份额启动，不额外扩容；3C3U未变。宏审grade无新增接受fact，authorforward为modest but real，其全B消费者未付。
'''
with (r/'ROUTES.md').open('a') as f:f.write(note)
statep=r/'control/launch-20261021/HALF_SPLIT_CURRENT_STATE.json';st=json.loads(statep.read_text());st['observed_at_utc']=now;st['U'][1]={'role':'sub55','pid':1141318,'started_before_utc':'2026-10-21T22:25:05Z','task':'helper_u_oblate_forward_whole_review.md'};st['U'][2]={'role':'sub58','pid':1138368,'start_utc':'2026-10-21T22:23:44Z','task':'helper_u_x_unread_source_mechanisms_078_080.md'};statep.write_text(json.dumps(st,ensure_ascii=False,indent=2)+'\n')
p=r/'.checkpoint-drafts/current.md';s=p.read_text()
s=s.replace('a26 actualoblate全mforward，r2b27完整positivecapacity consumer，b16对fixedshape方向入口的实际全球conormal物理检验','sub55完整a26 forward独立读，r2b27完整positivecapacity consumer，sub58恢复C078–80原source机制')
s=s.replace('a26独立证明扰动的全m实际前向/两面误差；','a26已完整作者证明扰动的全m实际前向/两面误差，sub55全文独立审读；')
s=s.replace('b16做其完整actual球conormal零/无零boundedprobe，不是原题C；','b16完整actual球conormalboundedprobe已自然失败，精确零/全频无零仍未知，fulltails保留，非原题C；sub58接续C078–80positivehistory筛查；')
idx=s.index('## 4. 当前完整路线板');s=s[:idx]+note+'\n'+s[idx:]
a=s.index('## 4. 当前完整路线板');b=s.index('## 5. ',a);s=s[:a]+'## 4. 当前完整路线板\n\n'+(r/'ROUTES.md').read_text()+'\n'+s[b:]
s=s.replace('r2b27完整consumer、a26actualforward是当前N最小独立分工；sub55完整独立review已进入来源记录。','r2b27完整consumer、sub55新actualforward整稿审读是当前N最小独立分工；a26作者前向已交，Z/O两稿旧whole审读已进入来源记录。')
s=s.replace('U-X：actualsphere的完整conormal B_z(t)是否有严格零，或是否有全模态无零机制，先检验fixedD泛型方向入口的必要前件；若无新全模态输入就返回gap，不制造特例序列。','U-X：fixedD方向入口已由b16明确返回gap，只有全尾和两个失败机制，无physicalzero/全频lower；不制造特例序列。新sub58先恢复C078–80的准确positive机制，筛最多一承重原稿；首新箭头必须独立actualsource输入，否则不派等价形式。')
assert len(re.findall(r'^## [1-9]\.',s,re.M))==9
p.write_text(s)
print('Late complete returns folded; actual six roles recorded; macro ready for atomic publication.')
