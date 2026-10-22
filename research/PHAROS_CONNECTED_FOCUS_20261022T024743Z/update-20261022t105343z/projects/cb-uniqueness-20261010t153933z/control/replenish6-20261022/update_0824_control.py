from pathlib import Path
from datetime import datetime,timezone
import json,os,subprocess,re
now=datetime.now(timezone.utc).isoformat()
top='''# 当前08:15控制与R16实际拒绝（08:24更新）

R16 whole run20261022T080054Z_4f01f5c85aea已WRONG/1critical/0gaps，main完整terminal已读，N44正在自然绑定/报告。P(14)从induced ell1 tensor pair到分量范数求和漏输出维数，反例v=((1+x)/2,(1-x)/2)有pair(1,1)而norm2+r；后续C_Z/transport预算未获支持。原no-gap意见不能覆盖原生拒绝，不否定定性Gevrey，不影响A36/N37/be009。准确公开note R2A16_ACTUAL_NATIVE_REJECTION_0821.md和GMd2220f57a869c98a；所有后继仍须在自身完整证明中支付实际范数，修复建议非接受。旧packet/意见不改写，无重复gate。

R17完整作者07019ccdd80a48a8及081122报告main全读：固定实际body/解析保护片、独立Gevrey-s profile球、s<s_plus，对EVERY sufficientlysmall epsilon以N约log(1/epsilon)^s、t=sqrt(epsilon N)实现全X指定双向响应，完整形变Gevrey-s_plus正宽范数<=C lambda epsilon^alpha(alpha<1/2)。新完整补偿及ordergap预算为AUTHOR modest but real单步推进，未native；不是movingbase/可迭代/费用已付。sub61 whole独立读，须核上述范数转换是否在其独立内证中出现，不能预判全稿错或对。新r2a18独立movingGevrey输入球的统一指定幅度完整物理步骤，必须付全radiative/calculus remainder，不把固定N37或R16候选直接当uniform。

A42 whole独立意见main全文已读，无实质gap仅advice。order-one q是有限极限/上界，不是逐点非零下界；所有原fixedsupport/fixedouter/paidretuning限定保留。R2B34暴露seed完整候选仍sub62 whole读；r2b35全局部同步调谐非线性budget新probe继续，sub63 actualstrongtarget供应接口继续。原N/X/强解析/原源预算及R019双壁inverse/同plane照射/jointdegree信用保留，人类反例focus不变。

全局：原题整壁仍lack of progress；R17单步与R2B34源输入最多作者modest but real，不能用更多模块替代actualtarget可达/成本和收敛。旧失败组合及固定外目标支撑方案止损保持，R16定量错误须完整修补而非假装局部regularity已accepted。当前n44/r2a18/r2b35/sub61/sub62/sub63；实际父模型进程见STATE。下一原control08:45:31UTC，macro10:15:31UTC，关键返回提前消费；模型账号/Goal/2D停止不变。
'''
for name in ['ROUTES.md','expert_guidance/GUIDANCE.md']:
 p=Path(name);p.write_text(top+'\n---\n\n'+p.read_text())
rows=[('stage11n','worker',1704689,44,'N44_WHOLE_LOCAL_GEVREY_GATE.md','R16完整拒绝的终态绑定及自然报告'),('stage11r2a','worker',1719435,18,'R2A18_MOVING_GEVREY_PRESCRIBED_RESPONSE.md','独立moving Gevrey球的统一指定幅度物理响应'),('stage11r2b','worker',1712968,35,'R2B35_LOCALIZED_RETUNED_NONLINEAR_RESPONSE.md','局部同步实调谐的完整h一致非线性预算'),('sub61','native_helper',1717848,None,'HELPER_R2A17_WHOLE_ORDER_LOSS_READ.md','R17整个两阶指定幅度候选独立读'),('sub62','native_helper',1714781,None,'HELPER_R2B34_WHOLE_EXPOSED_SEED_READ.md','R2B34整个同体暴露seed独立读'),('sub63','native_helper',1709794,None,'HELPER_ACTUAL_STRONG_TARGET_GEVREY_SUPPLY.md','实际强target与新Gevrey供应接口')]
active=[];env=dict(os.environ,TZ='UTC')
for name,typ,pid,rnd,task,q in rows:
 cs=subprocess.run(['pgrep','-P',str(pid)],capture_output=True,text=True).stdout.split()
 ms=[int(c) for c in cs if 'codex' in subprocess.run(['ps','-p',c,'-o','args='],capture_output=True,text=True).stdout]
 if ms:
  st=subprocess.run(['ps','-p',str(pid),'-o','lstart='],capture_output=True,text=True,env=env).stdout.strip()
  active.append(dict(role=name,type=typ,pid=pid,model_child_pids=ms,alive=True,round=rnd,task='tasks/focus-review-1200-20261022/'+task,question=q,started_utc=datetime.strptime(st,'%a %b %d %H:%M:%S %Y').replace(tzinfo=timezone.utc).isoformat(),native_assign_cmp_confirmed=typ=='worker'))
p=Path('control/replenish6-20261022/STATE.json');s=json.loads(p.read_text());s.update(observed_at_utc=now,active_roles=active,actual_running_research_count=len(active),active_verifier_count=0,active_verifier_pids=[],verifier_status='R16 sole run080054 terminal wrong1critical0gaps, no new fact; N44 natural binding/report in progress, no retry.',next_control_utc='2026-10-22T08:45:31Z',next_focused_review_utc='2026-10-22T08:45:31Z or earlier decisive return',variation_reason='R17 and A42 independent reading naturally completed and were consumed. New R18 moving-base proof and sub61 whole R17 reading actually active. R16 gate terminal rejection retained.')
s['completed_since_initial_dispatch'] += [dict(role='r2a17',report='worker_report/stage11r2a/20261022T081122Z.md',gm='07019ccdd80a48a8',status='AUTHOR complete fixedbody prescribed-epsilon two-order response; main whole report read, no native'),dict(role='sub61 A42',status='complete whole no-substantive-gap ADVICE, main whole card read, now R17 read')]
p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
table='\n| 当前实际角色 | 问题 | round |\n|---|---|---|\n'+''.join('| '+x['role']+' | '+x['question']+' | '+str(x['round'] or 'native sub')+' |\n' for x in active)
ack=Path('human_report/HIGH_INTENSITY_ACK_20261022.md');ack.write_text('# 08:15控制后的实际状态 · '+now+'\n\n实际'+str(len(active))+'研究角色，R16 whole gate已wrong/1critical/0gaps，active gate0；N44只完成终态绑定，不重送。'+table+'\n下一08:45:31控制/10:15:31宏审，原止损保持。角色接续非成果。\n\n---\n\n'+ack.read_text())
r=Path('human_report/EXPOSED_WALL_COST_PROGRESS_20261022_1539.md');t=r.read_text();t=re.sub(r'更新：2026-10-22 香港[0-9:]+。','更新：2026-10-22 香港16:24。',t,count=1)
t=t.replace('尚无原生接受。','已获整篇独立“未见实质缺口”意见，仍无原生接受。',1)
a=t.index('**局部Gevrey推进到哪里？**');b=t.index('**最先剩下的独立箭头**',a)
t=t[:a]+'''**局部Gevrey有新推进，也有明确拒绝。** R2A16实际门禁run080054刚返回 **wrong／1 critical／0 gaps**：P(14)把张量范数转为各分量范数之和时漏了输出维数因子，后续显式逆坐标／运输常数未获支持。独立整读此前未发现这一点，不能覆盖原生结果。拒绝不反驳定性Gevrey结论，但整个候选仍不能作接受前提。

R2A17另已交完整作者稿07019ccdd80a48a8：在一个固定实际体、解析保护片上，利用不同Gevrey阶，声称对每个充分小的指定幅度实现完整物理响应，并使整张实形变的较弱阶Gevrey范数按epsilon的正幂趋零。它比N37的特选幅度序列更强，是有具体内容的作者级单步推进；尚未独立读完或原生接受，也不覆盖一步后的变化基体。当前sub61整读这份完整稿，r2a18检验独立变化基体球上的统一版本；同类范数转换必须逐项核实，不能预记正确。

'''+t[b:]
t=t.replace('当前R2A17两阶物理单步、n44整个R16门禁、sub61整读A42继续；','当前r2a18变化基体统一步骤、sub61整读R17继续；n44收束R16拒绝绑定，无重送；A42整读已完成，仍仅作者稿；')
t=re.sub(r'\n实态核对UTC .*?\n$','\n实态核对UTC '+now+'：'+str(len(active))+'个实际研究角色；完整分工见STATE。R16已终态拒绝，当前无在途gate。下一香港16:45:31控制、18:15:31宏审，关键返回提前处理。\n',t,flags=re.S)
r.write_text(t)
beat='''# 08:15:31 UTC全路线控制

固定原题/currentGUIDANCE和最新0814完整checkpoint、原有全路线及返回条件已复核；实际worker/helper任务/父模型进程、monitor新采样、公开完整R17报告/A42整读和fresh R16 terminal已消费。无当前基础设施故障证据，不把历史API计数当新故障，旧deadmetadata不恢复。

新判断：R17固定body/解析patch的全小epsilon候选确实比序列响应强，modest but real作者输入；仍不付movingbase或actualtarget费用。R16原生critical定量范数错误覆盖先前no-gap意见；整个候选未接受，完整修复需要传播所有维数因子，不能只口头称常数无关紧要。A42完整独立无gap保原支持/外壁限制，不升级fact。R2B34作者暴露零点仍sub62整读，不声称费用。

逐份决策：n44保护自然终态/报告，不retry；r2a17完整交后新r2a18单assign/cmp/start、round18确认，处理独立movingbase全物理响应，明确旧P5/均匀性反检验及R16实际verdict；sub61 A42完整读后转整个R17，sub62整个暴露seed、sub63实际强target供应、r2b35局部同步调谐非线性均保留。每项真正新缺口/兄弟边界写TASK，不按数量计进展。精确native拒绝已发布GMd222和公开note，未改在途TASK或作者包。

原N/X、强解析参考、C043/C137和R019准确正面信用及全部停放条件保留。人类原题反例focus继续；冻结cap、弱传播、高CS、固定outer支持消费者仍停放，未变成global impossibility。原pair仍lack of progress：同一实际target控制费及可行完整非线性终点尚缺。下一控制08:45:31UTC、macro10:15:31UTC原锚不动；自然重要返回先判。2D/模型账号/Goal不变，无上传。
'''
Path('control/launch-20261021/CONTROL_BEAT_0815.md').write_text(beat)
p=Path('control/launch-20261021/CLOCK_STATE.json');c=json.loads(p.read_text());c.update(last_control_boundary_utc='2026-10-22T08:15:31Z',last_control_completed_utc=now,last_control_record='control/launch-20261021/CONTROL_BEAT_0815.md',next_control_utc='2026-10-22T08:45:31Z',next_focus_review_utc='2026-10-22T08:45:31Z');p.write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'at_utc':now,'actual_research':len(active),'roles':[x['role'] for x in active],'R16':'wrong/1critical/0gaps','next_control':'08:45:31UTC'},ensure_ascii=False))
