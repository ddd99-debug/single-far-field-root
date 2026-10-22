from pathlib import Path
import os, json, subprocess, re
from datetime import datetime, timezone

now=datetime.now(timezone.utc).isoformat()
roles=[
('stage11n','worker',1704689,44,'N44_WHOLE_LOCAL_GEVREY_GATE.md','R16整个局部Gevrey输入唯一gate'),
('stage11r2a','worker',1694834,17,'R2A17_TWO_ORDER_GEVREY_PHYSICAL_STEP.md','两Gevrey阶指定幅度完整物理单步'),
('stage11r2b','worker',1712968,35,'R2B35_LOCALIZED_RETUNED_NONLINEAR_RESPONSE.md','局部暴露壁同步实调谐的h一致非线性费用'),
('sub61','native_helper',1702378,None,'HELPER_A42_WHOLE_RESPONSE_READ.md','A42整个实际暴露响应独立读'),
('sub62','native_helper',1714781,None,'HELPER_R2B34_WHOLE_EXPOSED_SEED_READ.md','R2B34整个同体暴露零点seed独立读'),
('sub63','native_helper',1709794,None,'HELPER_ACTUAL_STRONG_TARGET_GEVREY_SUPPLY.md','实际强target与新Gevrey控制供应接口')]
active=[]
env=dict(os.environ,TZ='UTC')
for name,typ,pid,rnd,task,q in roles:
 ch=subprocess.run(['pgrep','-P',str(pid)],capture_output=True,text=True).stdout.split()
 model=[int(c) for c in ch if 'codex' in subprocess.run(['ps','-p',c,'-o','args='],capture_output=True,text=True).stdout]
 if model:
  started=subprocess.run(['ps','-p',str(pid),'-o','lstart='],capture_output=True,text=True,env=env).stdout.strip()
  active.append(dict(role=name,type=typ,pid=pid,model_child_pids=model,alive=True,round=rnd,task='tasks/focus-review-1200-20261022/'+task,question=q,started_utc=datetime.strptime(started,'%a %b %d %H:%M:%S %Y').replace(tzinfo=timezone.utc).isoformat(),native_assign_cmp_confirmed=typ=='worker'))
p=Path('control/replenish6-20261022/STATE.json');s=json.loads(p.read_text())
s.update(observed_at_utc=now,active_roles=active,actual_running_research_count=len(active),variation_reason='A43 and R2B34 complete natural reports fully consumed; R2B35 new physical budget task and sub62 whole exposed-seed read actually launched. Sub63 torus source finished and moved to new actual strong-target interface. No old task restoration.',verifier_status='N44 sole R16 whole gate actual run20261022T080054Z_4f01f5c85aea in progress; no new accepted theorem.',sole_gate_run='20261022T080054Z_4f01f5c85aea')
s['completed_since_initial_dispatch'] += [dict(role='a43',report='worker_report/stage11a/20261022T080532Z.md',gm='f8f418c363835203',status='complete AUTHOR N41 full dependency revision, no gate, main whole report read'),dict(role='r2b34',report='worker_report/stage11r2b/20261022T080004Z.md',gm='4dff1543e6c01f2d',status='complete AUTHOR samebody exposed zero/strong seed, no gate, main whole report read'),dict(role='sub63 torus',status='complete source card, main whole read; actual torus obstruction unknown, no supported new proof probe')]
p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')

update='''# 08:13自然返回与实际接续（覆盖下方在途沿革）

main已完整读r2b34 080004自然报告与a43 080532自然报告。r2b34 GM4dff1543e6c01f2d为完整AUTHOR新正面：每个精度先选足够细初设计，替换一个已有行，完整原背景source条件/光学反馈/曲环面核及同根q收敛声称支付，使同一合法体兼有完整小残差和EXPOSED横截零点；不是任意粗设计可修，无已验成本/零壁。sub62已从完成的R16意见转整个新seed独立读。a43 GMf8f418c363835203完整修复N41正文依赖边界，保原I1–I3/所有target-cost结论及限制，仍AUTHOR；旧wrong保持，暂不新增gate或继续该负结果的派生模块。

sub63实际torus延拓来源卡全main读：未找到当前原场不可去性及当前腔道必然暴露的支持，不能猜焦环或套genus0。该筛查结束。新sub63只核accepted强seed/R2B33候选/R16候选/旧实际adjoint选择的同域、同设计常数接口：是否真付M=O(e)和incoming Gevrey供应；仍缺共同小量则如实停，不重做传播链或变成新proof。

新r2b35有界物理probe区别旧固定外目标失败：冻结accepted seed设计和远离口/管/调谐的普通暴露支撑，检验同步六实调谐能否把全非线性外响应做到h一致C³预算、u_h(f)-u_h=O(t_h²||f||)，避免通用全逆充分半径的过度损失。完整补空间/三模/原载荷/全部余项必须付；只是main新机制，尚无结果，不计进展，不假定target可达。r2a17泛固定体两阶carrier继续独立；sub61 wholeA42继续。n44唯一R16门禁实际run080054在途，尚非接受。

当前六份分配为n44/r2a17/r2b35/sub61/sub62/sub63；实际liveness以STATE逐进程为准。自然完整报告先读，r2b35单assign/cmp/start新round35确认，helper均native分开启动。a43不再计live。下一08:15:31控制、macro10:15:31原锚不动；所有原止损继续。最新两候选最多modest but real作者输入，原题精确整壁仍lack of progress。
'''
routes=Path('ROUTES.md');routes.write_text(update+'\n---\n\n'+routes.read_text())
guidance=Path('expert_guidance/GUIDANCE.md');guidance.write_text('''# 08:13自然返回状态覆盖

方向不变。A43完整N41依赖修补和R2B34同体暴露零点seed均AUTHOR自然完成；旧N41wrong保持，未新gate。当前n44唯一whole R16 gate、r2a17两阶物理步骤、r2b35新局部同步调谐非线性费用、sub61 wholeA42、sub62 wholeR2B34、sub63强target/Gevrey供应接口。torus延拓来源没有实际不可去性证书，已结束而非证明成功。原题/模型账号/单gate/二维停止保持。下一08:15:31控制、macro10:15:31；准确范围ROUTES顶，运行只看STATE。

---

'''+guidance.read_text())
table='\n| 实际角色 | 当前问题 | round |\n|---|---|---|\n'+''.join('| '+x['role']+' | '+x['question']+' | '+str(x['round'] or 'native sub')+' |\n' for x in active)
ack=Path('human_report/HIGH_INTENSITY_ACK_20261022.md')
ack.write_text('# 最新自然接续 · '+now+'\n\n实际'+str(len(active))+'研究角色；A43/R2B34/sub63旧任务均完整返回后消费，新任务已生效，不算数学成果。N44唯一R16 run080054在途，未接受。\n'+table+'\n下一08:15:31UTC控制、10:15:31UTC宏审，原止损和二维停止保持。\n\n---\n\n'+ack.read_text())
report=Path('human_report/EXPOSED_WALL_COST_PROGRESS_20261022_1539.md');r=report.read_text()
r=r.replace('香港15:55','香港16:13').replace('A43正在修补完整依赖边界，未重送审核。','A43已交完整依赖修订f8f418c363835203，仍是作者稿，未重送审核。')
old='当前保留A43完整依赖修补、R2A17两阶物理单步、R2B34同体暴露零点实际构造、n44整个R2A16门禁、sub63核环面实际延拓障碍、sub61整篇独立核对A42；sub62阅读已完成，不再计运行。'
new='A43完整依赖修订已返回未接受；R2B34也已交“同一小残差体具有暴露壁横截零点”的完整新作者稿，正由sub62整读，尚无成本或终点结论。当前R2A17两阶物理单步、n44整个R16门禁、sub61整读A42继续；R2B35新核局部暴露形变与同步实调谐的完整非线性成本，sub63核实际强目标与Gevrey控制供应的同域／同设计接口。环面延拓来源筛查未得实际障碍证书，已结束。'
r=r.replace(old,new)
r=re.sub(r'\n实态核对UTC .*?\n$', '\n实态核对UTC '+now+'：'+str(len(active))+'个实际研究角色；完整分工见STATE。唯一R16门禁run080054尚无结论。下一香港16:15:31控制、18:15:31宏审，关键返回提前处理。\n',r,flags=re.S)
# Use ordinary inline code for formulas in this concise public report.
for token in ['P','q_h','J','q/Q','e','h^2','s<s_+','D_h']:
 r=r.replace('('+token+')','`'+token+'`')
r=r.replace('(u_h=O(h^3))','`u_h=O(h^3)`').replace('(e=o(h^2))','`e=o(h²)`').replace('(C^2)','`C²`').replace('(O(e))','`O(e)`')
report.write_text(r)

dpath=Path('.checkpoint-drafts/current.md');d=dpath.read_text()
d=d.replace('r2b34实际exposedzero与sub63 actualtorus延拓反检验不同输入在途。','r2b34同体exposedzero已完整作者返回，sub62 whole读；torus来源无实际障碍证书已结束。新r2b35局部同步调谐全非线性预算、sub63强target供应接口在途。')
d=d.replace('完整依赖修补a43不预记正确。','完整依赖修补a43已返回f8f418c363835203，不预记正确或新增gate。')
d=d.replace('- N41完整对象已native拒绝，a43只修三处数学正文依赖；无成本fact、无自动gate。','- N41完整对象已native拒绝，a43完整依赖修订f8f418c363835203已交；无成本fact、无自动gate。')
d=d.replace('- r2b34同体小残差+实际EXPOSED qzero在途，原acceptedseed零点在埋藏片。没有新门口/腔体或自由复源。','- r2b34同体小残差+实际EXPOSED qzero作者4dff1543e6c01f2d已完整交付，sub62 whole独立读未返；原acceptedseed零点在埋藏片。没有新增口/腔/模式。新r2b35局部同步调谐全非线性预算是untested，不算改设计或target可达。')
d=d.replace('- sub63核actualtorus延拓历史来源，不预设focalcut或借genus0结果。联合m/h求积来源筛查自然结束，无可用同设计费用证书。','- sub63 actualtorus来源筛查完成，未找到实际原场不可去性及当前流体暴露证书；unknown，不是没有障碍。联合m/h求积筛查无可用共同费率。新任务核实际强target/Gevrey供应常数接口，非新proof。')
a=d.index('## 4.');b=d.index('## 5. 自0653',a)
d=d[:a]+'## 4. 当前完整路线板\n\n以下完整复制ROUTES，旧日期分工仅历史；当前以顶部为准。\n\n'+routes.read_text()+'\n\n'+d[b:]
d=d.replace('其两阶物理consumer、同体exposedzero、actualtorus延拓反检验均未试成，不计派工为成果。','其两阶物理consumer尚未交；同体exposedzero新作者4dff完整交付是modest but real候选输入，未接受或付费用；actualtorus来源无证书，该具体筛查结束。新localized retuned nonlinear budget/强target供应只是untested后继，不计派工成果。')
d=d.replace('A42全读保护停止范围，actualtorus延拓反检验保护目标是否可用；a43完整修补保护成本候选的依赖，n44全Gevrey门禁保护新PDE输入。','A42和R2B34全读分别保护响应范围与新同体暴露输入；torus来源暂无线索不继续同义搜索。a43完整修补已交未接受，n44全Gevrey门禁保护新PDE输入。r2b35直接检验局部同步调谐能否支付全非线性h一致预算，sub63核同一强target供给常数，均不预设成功。')
dpath.write_text(d)
old=Path('checkpoints/cb-uniqueness-20261010t153933z_2610220653.md').read_text()
pattern=r'(?m)^([0-9]+)\. \*\*([^\n]*)'
oldkeys=[x for x in re.findall(pattern,old.split('### 原有期待')[0])]
newkeys=[x for x in re.findall(pattern,d.split('### 原有期待')[0])]
assert oldkeys==newkeys[:len(oldkeys)], 'Inherited key theorem text changed'
assert len(newkeys)==34,(len(oldkeys),len(newkeys))
assert all('## '+str(i)+'.' in d for i in range(1,10))
assert 'Timestamp: DRAFT' in d
print(json.dumps({'snapshot_utc':now,'actual_research':len(active),'roles':[x['role'] for x in active],'inherited_keys_unchanged':len(oldkeys),'current_keys':len(newkeys),'next_control':'08:15:31UTC'},ensure_ascii=False))
