from pathlib import Path
from datetime import datetime,timezone
import json,os,subprocess,re
now=datetime.now(timezone.utc).isoformat()
top='''# 08:34自然交接：两个完整正面候选与定量修复

N44完整082446自然报告已main全文读，R16 wrong/1critical/0gaps终态全部绑定；无接受片段。R2B34完整S及sub62整个独立意见已main读，无实质缺口仅advice。唯一下一gate由n45承担整个原4dff1543e6c01f2d exposedseed，不重复be009，不缩小结论。a44任务完整修复R16范数和全部运输预算；其首执行round44因模型capacity在数学工作前退出，原生同模型自动恢复为实际round45，TASK未改，无旧数学重演或私有修改。只在新round确认后请求自然报告边界停止。原N41修订f8f418c363835203暂存待后续完整判断，不挤占当前正面物理输入的唯一gate。

当前有用六份为stage11a round45(R16整稿修复)、stage11n round45(整个exposedseed唯一gate)、r2a18(movingbase全响应)、r2b35(局部同步调谐全非线性预算)、sub61(整个R17独立读)、sub63(实际强target供应接口)。sub62已完成不计live。全部报告先读、新TASK单assign/cmp/start；没有为状态问答额外gate，门禁依据是完整新承重候选及全独立阅读。

R17固定base全小epsilon是作者级modest but real单步进展，未native；R16的critical转换错误在后继内证中须单独排查。A42整篇无gap意见仍非fact，其普通暴露q只有统一上界/有限极限，不是处处非零。R2B34同体exposedzero虽有全阅读支持仍非fact，没有廉价控制或第二整壁。首独立缺口仍是同一actualtarget的有费用实内外控制，再是共同误差/几何/余项预算和收敛终点。原题lack of progress不因模块/角色数量改变，原历史信用不减。

08:15控制已完成，下一08:45:31UTC、macro10:15:31UTC及所有原止损保持；2D停止。精确进程和gate阶段只看STATE。'''
for name in ['ROUTES.md','expert_guidance/GUIDANCE.md']:
 p=Path(name);p.write_text(top+'\n\n---\n\n'+p.read_text())
p=Path('control/replenish6-20261022/STATE.json');s=json.loads(p.read_text())
rows=[('stage11a','worker',1723227,45,'A44_R2A16_COMPLETE_NORM_REPAIR.md','R16完整范数/运输预算修复；round44容量错后原生同任务恢复'),('stage11n','worker',1725446,45,'N45_WHOLE_EXPOSED_SEED_GATE.md','整个同体暴露seed唯一门禁'),('stage11r2a','worker',1719435,18,'R2A18_MOVING_GEVREY_PRESCRIBED_RESPONSE.md','独立movingbase球统一指定幅度完整响应'),('stage11r2b','worker',1712968,35,'R2B35_LOCALIZED_RETUNED_NONLINEAR_RESPONSE.md','局部同步调谐的完整h一致非线性预算'),('sub61','native_helper',1717848,None,'HELPER_R2A17_WHOLE_ORDER_LOSS_READ.md','整个R17独立阅读'),('sub63','native_helper',1709794,None,'HELPER_ACTUAL_STRONG_TARGET_GEVREY_SUPPLY.md','实际强target/Gevrey供应接口')]
active=[];env=dict(os.environ,TZ='UTC')
for name,typ,pid,rnd,task,q in rows:
 ch=subprocess.run(['pgrep','-P',str(pid)],capture_output=True,text=True).stdout.split()
 cs=[int(c) for c in ch if 'codex' in subprocess.run(['ps','-p',c,'-o','args='],capture_output=True,text=True).stdout]
 if cs:
  st=subprocess.run(['ps','-p',str(pid),'-o','lstart='],capture_output=True,text=True,env=env).stdout.strip()
  active.append(dict(role=name,type=typ,pid=pid,model_child_pids=cs,alive=True,round=rnd,task='tasks/focus-review-1200-20261022/'+task,question=q,started_utc=datetime.strptime(st,'%a %b %d %H:%M:%S %Y').replace(tzinfo=timezone.utc).isoformat(),native_assign_cmp_confirmed=typ=='worker'))
s.update(observed_at_utc=now,actual_running_research_count=len(active),active_roles=active,active_verifier_count=None,active_verifier_pids=[],verifier_status='N44 R16 wrong1critical0gaps fully bound and released. N45 alone owns whole exposedseed gate, preparation not an accepted result; actual verifier liveness not inferred.',sole_gate_run=None,variation_reason='R16 whole rejection and exposedseed whole advice consumed. A44 task now actualround45 after one native same-model capacity retry; N45 new whole exposedseed gate. Six meaningful tasks, no old-report recovery.')
s['completed_since_initial_dispatch'] += [dict(role='n44',report='worker_report/stage11n/20261022T082446Z.md',status='whole R16 wrong1critical0gaps, main complete terminal/report read, no fact'),dict(role='sub62 R2B34',status='complete whole no-substantive-gap advice, main complete card/S/report read; no longer live')]
p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
table='\n| 实际角色 | 问题 | round |\n|---|---|---|\n'+''.join('| '+x['role']+' | '+x['question']+' | '+str(x['round'] or 'native sub')+' |\n' for x in active)
p=Path('human_report/HIGH_INTENSITY_ACK_20261022.md');p.write_text('# 当前实际接续 · '+now+'\n\n实际'+str(len(active))+'个研究角色。N45唯一exposedseed gate未预记接受；R16完整拒绝保持。'+table+'\n下一08:45:31控制/10:15:31宏审及原止损保持。\n\n---\n\n'+p.read_text())
p=Path('human_report/EXPOSED_WALL_COST_PROGRESS_20261022_1539.md');r=p.read_text().replace('香港16:24','香港16:34')
r=r.replace('当前r2a18变化基体统一步骤、sub61整读R17继续；n44收束R16拒绝绑定，无重送；A42整读已完成，仍仅作者稿；','当前r2a18变化基体统一步骤、sub61整读R17继续；R16拒绝已自然收束，stage11a正在整稿修复；A42整读已完成，仍仅作者稿；')
r=r.replace('正由sub62整读，尚无成本或终点结论。','sub62整篇独立读已完成、未见实质缺口，但仍无原生接受或成本／终点结论；n45现在承担该完整新种子的唯一门禁。')
r=r.replace('暴露处 `q_h` 为正常量级','暴露处 `q_h` 有不被泄漏因子压低的有限极限与统一上界（并非处处非零下界）')
r=re.sub(r'\n实态核对UTC .*?\n$','\n实态核对UTC '+now+'：'+str(len(active))+'个实际研究角色；分工见STATE。R16终态拒绝，N45唯一exposedseed门禁尚无结论。下一香港16:45:31控制、18:15:31宏审，关键返回提前处理。\n',r,flags=re.S)
p.write_text(r)

# A new immutable event snapshot follows the genuinely new rejection/response frontier.
old=Path('checkpoints/cb-uniqueness-20261010t153933z_2610220814.md').read_text()
d=old.replace('Timestamp: 2026-10-22 08:14 UTC','Timestamp: DRAFT',1)
d=re.sub(r'触发：.*?\n','触发：R16实际全对象拒绝与完整定量修复、R17指定幅度新作者返回、A42及暴露seed整读、08:15全路线控制后新的真实分配。固定原题逐字保持，非状态问答额外审计。\n',d,count=1)
i=d.index('## 2.');j=d.index('## 3.',i)
d=d[:i]+'''## 2. Verdict与当前全局架构

原题未证明、严格反例未构成；已确立34项全部继承，无新接受事实。A36closure/N37固定profile响应/be009同体seed有效。R16whole门禁因P14遗漏输出分量因子而wrong1critical0gaps，整体局部PDE候选尚未accepted；a44任务整稿修复，实际round45。R17新固定解析base全小epsilon两阶物理步骤是作者级推进，sub61整读；r2a18 movingbase统一性另探。R2B34同体exposedzero候选whole无gap，n45整个必要gate未接受；A42whole无gap仍候选，固定外目标支持障碍及realouter限制准确保持。

首缺仍是同一actualtarget的有费用实内外控制，再是共同几何/正则性/全余项预算和精确零壁。r2b35局部同步调谐完整h一致非线性预算与sub63实际strongtarget供给是不同未试成机制，不能按派工算进展。旧受限消费者已止损，原Rethlas正面及N/X/强解析信用完整保留，二维停止。

'''+d[j:]
i=d.index('### 当前期待与明确状态');j=d.index('## 4.',i)
d=d[:i]+'''### 当前期待与明确状态（覆盖历史pending）

- R16旧完整候选58d459已native wrong1critical0gaps；P14向量转换及全部显式预算待a44整稿修复，不抹去定性正面也不假定修复正确。
- R17作者07019全小epsilon固定解析base响应，sub61整篇读；无movingbase/huniform/控制供应/迭代。r2a18独立movingGevrey球完整统一响应在途，须付真实calculus余项。
- R2B34作者4dff同体exposedzero整读无gap，n45唯一wholegate；尚未接受。r2b35 localizedretuned nonlinearbudget新probe，未付actualtarget可达。
- A42作者cb0e whole无gap，只普通暴露导数/固定支持fixedouter障碍；真实inner+outer联合条件与费用仍未知，不沿用cap正tail。
- N41原拒绝wrong0critical3gaps；a43完整依赖修订f8f已交未gate，保条件I1–I3和全部cost范围，暂存待后续整体判断。
- relative scalar R2B33 whole无gap仍AUTHOR/O(e)非收缩；outerB不用innerh²但full物理逆成本未消除。
- torus延拓与jointdesign来源筛查结束，前者无actualbarrier证书、后者无可用共同rate，都是限定unknown而非不可能。sub63现核actualstrongtarget/Gevrey供应同域同设计常数，不做新proof。

'''+d[j:]
i=d.index('## 4.');j=d.index('## 5.',i)
d=d[:i]+'## 4. 完整当前路线板\n\n当前ROUTES完整复制；旧日期记录为历史，顶端覆盖过期分工/状态。\n\n'+Path('ROUTES.md').read_text()+'\n\n'+d[j:]
i=d.index('## 5.')
d=d[:i]+'''## 5. 自0814事件以来与近两小时的进展评价

相对0814，R17完整作者回报被main消费：固定解析base从N37序列变为every-small-prescribed-epsilon，整形变Gevrey-s_plus正宽趋零；modest but real作者单步推进，未native，变化base及实际control仍未付。A42和R2B34全独立意见完成无gap，增加可靠性但不是接受或新的数学结论；暴露source仍modest作者输入。

R16whole门禁识别具体向量范数错误，原定量输入未成立，不能按此前advice计已证；修复是新完整author任务，未有结果。原N41修订未gate。当前原pair终点仍lack of progress，无同一设计的实际target费用和精确收敛。新movingbase/retuned nonlinear/strongtarget桥均untested，不以actor数量评近。

0653以来seed已接受的modest but real进展仍保留，不因最新局部拒绝抹除。所有原N/X/参考类/历史机制和已执行具体止损保持。用户15:39是状态问题，不改变方向，原话已入INSTRUCTIONS。

## 6. 危险边界

whole独立no-gap不是native接受；R16明确反例说明显式预算不能把漏维数称作无关常数。sup(sum)与sum(sup)不同；修复必须传播全逆/运输预算。R17独立proof需按自身实际范数核，不能由R16错误自动判全稿错或对。固定解析base不等独立movingGevrey球，任何finiteorder/固定body伪微分估计不自动uniform。

seed不是exactwall，fixedm Q不随h消失，h0非法。R2B34暴露zero不继承埋藏cap t^-1幅度，也不保证廉价response；A42order-one只有限极限/上界。A42固定outer支持障碍不能推jointouter否定。scalarO(e)不含收缩，outer几何不用innerh²不意味着fullinverse/余项免费。N41原稿及修订均未native。所有R019/历史正面credit与151阅读未知保持。

## 7. 最小未付桥

1. 同一actual finitebody的全target，用真实内形变/六实调谐/实外壁，给actualsource/相位/零点可除性相容及范数预算；closure与有限列条件不够。
2. 真实seed误差与该设计控制费/局部geometry/qchart/fullforward余项共同可行，不能独立选e,m,h。localizedretuned map如果成功只支付一个物理预算，仍不付targetselection。
3. R16整稿正确定量输入；R17每个epsilon后，在独立movingGevrey球上的完整uniformcalculus、宽度和实际Taylor条件；ordergap严重退化须记账。
4. 最终可累计正宽度/正gap/合法C∞全壁与全部连通，精确第二零壁及原单位p完整FF4相等；或独立globaldegree/noncollapse存在机制。目前没有。
5. 一般N/X独立原源限制按人类focus保留停放，不改为数学死亡。

## 8. 当前思考与下一周期

继续物理response/actualsource两条有新输入的挑战，保护唯一whole exposedseed gate和完整R16修复；不把拒绝后的repair hints当truth。sub61核整个R17、sub63核strongtarget接口。R2A18不借uniform口号重复R14，R2B35不借局部几何重复已失败fixedtargetinverse。若仍只有conditionalequations而无actual预算，按现有stoploss停止具体拼接，不无限加模块/腔/口。

08:15控制完成，下一08:45:31UTC、macro10:15:31UTC原锚；自然完整返回提前消费。所有新任务先读完整旧报告，再单assign/cmp/start；capacity一次原生同模型恢复属基础设施瞬态，不是数学失败。当前模型账号/Goal/二维停止不变，无上传。

## 9. 留给操作者的决定

无待批准事项。严格原题未解决，Goal active不complete/blocked。最新公开报告human_report/EXPOSED_WALL_COST_PROGRESS_20261022_1539.md及STATE保持接受/作者/意见/拒绝的区别。已有自主研究继续，不因状态答复改变配置或恢复二维。
'''
Path('.checkpoint-drafts/current.md').write_text(d)
pat=r'(?m)^([0-9]+)\. \*\*([^\n]*)'
assert re.findall(pat,old.split('### 原有期待')[0])==re.findall(pat,d.split('### 原有期待')[0])
assert 'Timestamp: DRAFT' in d and all('## '+str(x)+'.' in d for x in range(1,10))
print(json.dumps({'time':now,'actual_research':len(active),'draft':'ready','key_entries':34},ensure_ascii=False))
