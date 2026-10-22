from pathlib import Path
from datetime import datetime, timezone
import json, re, subprocess, os, hashlib

now=datetime.now(timezone.utc).isoformat()
base=Path('control/focus-review-1200-20261022')
fresh=json.loads((base/'R35_ACCEPTED_FRESH_MAIN.json').read_text())['structuredContent']['result']
source=Path('workers/stage11r2b/results/launch-20261022/C_LOCALIZED_RETUNED_NONLINEAR')
checks={}
for key,fn in [('statement','S.md'),('proof','P.md')]:
    a=(source/fn).read_text(); b=fresh[key]
    checks[key]={'exact':a==b,'one_terminal_lf_only':a==b+'\n','source_sha256':hashlib.sha256(a.encode()).hexdigest()}
    assert a==b or a==b+'\n'
assert fresh['fact_id']=='edd0edcc980e8fcc'
(base/'R35_ACCEPTED_MAIN_BINDING.json').write_text(json.dumps({'observed_at_utc':now,'fact_id':fresh['fact_id'],'checks':checks,'reading_scope':'Main whole statement, natural report, terminal and whole independent opinion; entire proof fetched and bound, not claimed personally reread.'},ensure_ascii=False,indent=2)+'\n')

top='''# 当前：R35完整同步调谐预算已接受；实际目标的域／映射接口仍未闭合

09:45原控制在自然工具边界收束。人类原题反例、高强度动态约六、单gate、原模型账号、二维停止均不变；状态问答不改变策略。新完整事实edd0edcc980e8fcc（R35，run094059，correct0critical0gaps）与0344暴露seed均保留准确范围。main完整自然095309报告、native S、terminal及whole意见已读，fresh整个S/P只单末LF差异绑定；不继承作者/助手全部P阅读。

**前向预算子路线：substantial progress。** R35在一冻结be009设计、远离全部嘴/管/腔/调谐支撑的暴露片上，给h-independent C2形变球，真实六调谐增量和前三导数O(t_h²)，完整原O_eta/FF4的C3和cubic余项，gapδ/2。精确两侧Schur配对两个局部O(t_h)因子，完整complement/原p/Gram/receiver都保留。它真正去掉该局部通道的通用指数前向损失；不付targetinverse、retuned signedphase、跨design费用、zero persistence或第二整壁。

**实际目标子路线：modest but real作者认识，原fullY任务bounded failure。** N46完整093304报告main全读。294985fb2b6600fd以完整三列与原load建立UNRETUNED singularlimit的endpointadjoint、H1/2迹annihilator，并内部证明实际canonical scalarcorrectedtarget满足该迹相容；非零极限目标有fixeddesign/h-independent平滑控制选择。零目标分支只有absolute o(1)。但R2B33真实延拓只到小collar，原seedY向内δ/4，不能免费升级；auxiliary pointsource只否定genericupgrade，非实际pair。旧fullY消费者在这个接口停止，未宣布actualcontinuationfalse。

明确选择N47的辅助范数：在ACTUALtarget有延拓的区域内先固定一个正complex工作collar和更内观察面，保完整FF4，要求内部支付目标延拓/相容/控制/强域传递。这是新有界consumer，不是N46原Y成功或改变PROBLEM；若仍只条件性延拓便结束，不自动第三次缩norm。retuned与unretunedmap尚不能混用，R36独立承担完整actualretuned phase响应。跨设计的实际atomic source/phase/chart余量由R19承担，不能用正Gram或连续q_W替代。

R18整篇独立意见main全读：完整movingbase/profile球上全小指定epsilon物理响应，内部finitecalculus/R40Lambda及norm修正未见实质gap，仍AUTHOR1d0f5a6336c952f0。R16整修0bb5939a0c9f7a2b也获whole无gap ADVICE，main全卡读；旧R16wrong与R17gap不变。A48承担完整R18首次门禁，区别R16孤立修补、无重复gate；不另审R16以堆模块。Gevrey子路线目前modest but real作者推进，outputorder/width/reset价格和actualnexttarget没有闭合。

当前分配：N47实际目标workingcollar；R36同步调谐signedphase；R19atomic source跨设计余量；A48整个movingGevrey首次门禁；sub62整个N46正面及failure独立读；sub63为原18:15宏审独立比较四个映射的同设计相容和具体止损（非新证明）。sub61完整R16阅读已结束。任务先完整报告/卡读后单独native启动，不恢复旧数学，不把dispatch计进展。

原题终点仍lack of progress：尚无同一actualfulltarget的可支付实内外修正或精确收敛pair；新前向预算值得使用但不使缺口成为例行估计。原N/X与known-side、C043/C137及全部Rethlas信用保持，人类focus停放而非数学死亡。C093–095的真实双壁逆、原plane有限远照射和jointdegree/实际二次残差律为正面基线；当前尚未付CB里的对应闭合。

旧球目标、弱插值/三球费用拼接、高阶直接selfmap、fixedouter bounded-supportinverse及N46旧Y升级均保留明确止损。下一原control及macro同为10:15:31UTC（香港18:15:31），不重置。决定证据是同一实际映射与target/domain/cost相接，或证明当前具体组合失败；候选/新派工/待门禁都不是收敛证书。准确活进程仅见STATE。
'''
for name in ['ROUTES.md','expert_guidance/GUIDANCE.md']:
    p=Path(name); p.write_text(top+'\n---\n\n'+p.read_text())

rows=[('stage11a','worker','A48_WHOLE_MOVING_GEVREY_GATE.md','整个移动Gevrey物理响应首次门禁'),('stage11n','worker','N47_ACTUAL_TARGET_WORKING_COLLAR.md','实际目标正工作collar与完整FF4控制'),('stage11r2a','worker','R2A19_ATOMIC_EXPOSED_SOURCE_MARGIN.md','实际原子源跨设计相位与图册余量'),('stage11r2b','worker','R2B36_RETUNED_SIGNED_PHASE_CONSUMER.md','完整同步调谐映射的真实双向响应'),('sub62','native_helper','HELPER_N46_WHOLE_LIMIT_READ.md','N46整个迹正面与原Y失败独立阅读'),('sub63','native_helper','HELPER_1815_ARCHITECTURE_DECISION.md','既定宏审的同设计架构与止损独立意见')]
active=[]
for name,typ,task,q in rows:
    if typ=='worker':
        st=json.loads(Path('workers',name,'.status.json').read_text());pid=st.get('pid');rnd=st['round']
    else:
        lines=subprocess.run(['pgrep','-af','pharos sub cb-uniqueness-20261010t153933z/'+name+' '],capture_output=True,text=True).stdout.splitlines()
        lines=[x for x in lines if 'python' in x and '/bin/pharos sub' in x]
        pid=int(lines[0].split()[0]) if lines else None; rnd=None
    if not pid:continue
    children=subprocess.run(['pgrep','-P',str(pid)],capture_output=True,text=True).stdout.split()
    cs=[int(c) for c in children if 'codex' in subprocess.run(['ps','-p',c,'-o','args='],capture_output=True,text=True).stdout]
    if not cs:continue
    started=subprocess.run(['ps','-p',str(pid),'-o','lstart='],capture_output=True,text=True,env=dict(os.environ,TZ='UTC')).stdout.strip()
    active.append(dict(role=name,type=typ,pid=pid,model_child_pids=cs,alive=True,round=rnd,task='tasks/focus-review-1200-20261022/'+task,question=q,started_utc=datetime.strptime(started,'%a %b %d %H:%M:%S %Y').replace(tzinfo=timezone.utc).isoformat(),native_assign_cmp_confirmed=typ=='worker',same_task_recovery=False))
statepath=Path('control/replenish6-20261022/STATE.json');state=json.loads(statepath.read_text())
state.update(observed_at_utc=now,actual_running_research_count=len(active),active_roles=active,active_verifier_count=0,active_verifier_pids=[],verifier_status='R35 whole accepted correct0/0; A48 authorized first whole R18 gate, presently preflight, no active run observed.',sole_gate_run=None,sole_gate_owner='stage11a round48',latest_accepted_fact='edd0edcc980e8fcc',next_control_utc='2026-10-22T10:15:31Z',next_macro_utc='2026-10-22T10:15:31Z',next_focused_review_utc='2026-10-22T10:15:31Z or earlier decisive return',variation_reason='Natural complete reports and whole read cards consumed; actual task handoffs now four workers plus two native helpers. R35 accepted; whole R18 is distinct first gate. N46 old fullY failure preserved; N47 deliberately changes auxiliary working collar, not original problem.',latest_mathematical_report='human_report/ON_TRACK_PROGRESS_20261022_1728.md')
state['completed_since_initial_dispatch'] += [dict(role='a46',report='worker_report/stage11a/20261022T092500Z.md',status='whole R16 revision author0bb5939a0c9f7a2b; complete whole no-gap advice, notaccepted'),dict(role='n46',report='worker_report/stage11n/20261022T093304Z.md',status='author294985fb2b6600fd TRACE positive; old fullY bounded failure'),dict(role='a47',report='worker_report/stage11a/20261022T095309Z.md',status='whole R35 accepted edd0edcc980e8fcc correct0/0'),dict(role='sub61/sub62/sub63 completed reads',status='R16revision/R18 whole no-gap opinions and exposedsource margin card fully consumed by main; opinions not acceptance')]
statepath.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
table='\n| 实际角色 | 当前问题 | round |\n|---|---|---|\n'+''.join('| '+x['role']+' | '+x['question']+' | '+str(x['round'] or 'native sub')+' |\n' for x in active)
p=Path('human_report/HIGH_INTENSITY_ACK_20261022.md');p.write_text('# 当前执行 '+now+'\n\nR35整包已接受。09:30观察中的三份在途和随后自然返回均已吸收；当前实际'+str(len(active))+'份，以下按父进程及模型子进程核对，派工不是数学进展。A48为新完整R18首次门禁preflight，单gate不变。'+table+'\n原香港18:15:31控制／宏审与全部止损保持，2D停止。\n\n---\n\n'+p.read_text())
control='''# 09:45:31UTC control, completed at next safe tool boundary

PROBLEM/currentGUIDANCE/ROUTES/latest0918checkpoint reviewed; nativeGoal active, fixed original conditions unchanged. Entire reports092500/093304/095309 and complete R35/R18/R16revision/source-margin opinions consumed. R35 actualterminal correct0/0, freshnative wholeS personally read and fullS/P exactbinding; mainGMbe37ed0d7bdcbe87. N46failure GMefdbad671c2e8659 and explicit N47planf9222933485ae20b retained. No worker-private memory.

Whole portfolio decision and mathematical grades:
'''+top+'''
Operational check: monitor up. No infrastructure error inferred from unfinished mathematics. Oldmax/max2 remain dead historic metadata. Actual roster observed at '''+now+table+'''
All useful current tasks continue with explicit nonduplicate boundaries. Complete A47 report preceded A48 native assign/cmp/start; newround48 confirmed then graceful stop requested. N47 newround47 confirmed and naturalstop requested. R19/R36 existing useful work preserved. Sub63 natural source-margin return consumed before new architecture advice; sub61 R16 read complete, not countedlive. Solegate preflight A48, priorR35 terminal. No upload or 2D operation. This overdue control is one substantive catchup; next original boundary10:15:31, macro10:15:31 unchanged.
'''
Path('control/launch-20261021/CONTROL_BEAT_0945.md').write_text(control)
clockpath=Path('control/launch-20261021/CLOCK_STATE.json');clock=json.loads(clockpath.read_text())
clock.update(last_control_boundary_utc='2026-10-22T09:45:31Z',last_control_completed_utc=now,last_control_record='control/launch-20261021/CONTROL_BEAT_0945.md',next_control_utc='2026-10-22T10:15:31Z',next_focus_review_utc='2026-10-22T10:15:31Z')
clockpath.write_text(json.dumps(clock,ensure_ascii=False,indent=2)+'\n')

old=Path('checkpoints/cb-uniqueness-20261010t153933z_2610220918.md').read_text()
header=old.split('## 2. Verdict')[0].replace('Timestamp: 2026-10-22 09:18 UTC','Timestamp: DRAFT')
header=re.sub(r'触发：[^\n]+','触发：R35完整接受；N46原Y消费者失败及显式新辅助工作域决定；既定09:45控制。',header)
keys=old.split('## 3. 关键定理：全部继承及当前期待\n',1)[1].split('## 4. 完整当前路线板',1)[0]
key36='''36. **局部暴露壁形变的完整同步调谐前向预算。** edd0edcc980e8fcc；直接前件be009316fe50f7a8/9c6765dbbdd8695f/edce6d1507222d53。一冻结有限seed设计、完整三模/补空间/原unitp和原complexO_eta/fullFF4，支撑与全部mouth/routes/cavity/tuning正分离。存在独立h的r_m,h_m,C_m，所有真实C2小图f有六实branch ReZ=t_h²A_m、u_h(0)=u_h、差O(t_h²||f||C2)、D^j u_h=O(t_h²), j=1,2,3。完整原场观察map C3及全二阶Taylor后的cubic余项C_m||f||³，关于较小球各base同样成立；wholelegalCB/连通shell/δ/2gap保留。以u=u_h+t_h²s，完整complement一致，localliftsO(t_h)，exact two-sidedSchur支付normalized预算后才inverse；fullapertureTV变化和三导数O(h^1.5||f||)及O(h^1.5)，原b=4πF_lift(-d)、全Gram与cross terms、t_h^-2G正margin保留。大cavityamplitude1/t_h由真实receiver t_h相抵，所有load/background/retuning导数包含。只该localizedforwardchannel，常数依赖design；无targetcontrollability、retuned signedphase、realouterinverse、跨designprice、zero persistence或pair。0344不作前件，需消费者另行同设计核对。run20261022T094059Z_a126db017c2e，09:47:55correct0/0，完整原S/P未改；Ssha a126db017c2e4daa80ba0bfdeb5d2b1cbc4c06896b5480fc090b46356ac94fdc，Psha6faa35c8fb4f3cc90caf4c57c549c02d80bf46f222b6398778c48b816cfb8901。main完整S/terminal/自然095309报告/whole意见读；整个freshS/P只末LF差异绑定，不申领全部P亲读。\n\n'''
keys=keys.replace('### 原有期待、精确历史正面机制和停放返回条件',key36+'### 原有期待、精确历史正面机制和停放返回条件',1)
keys=keys.split('### 当前期待与明确状态（覆盖全部历史pending）')[0]+'''### 当前期待与明确状态（覆盖全部历史pending）

- R35兑现为第36项；0344第35项维持，全部旧历史条目/范围保留。
- R18 whole no-gap意见仍AUTHOR，A48 firstwhole gate。R16整修whole no-gap仍AUTHOR；原R16wrong/R17gap不改。固定h/完整inverse与orderloss限制明确。
- N46正面TRACE目标相容和h-independent选择AUTHOR；原Y升级bounded failure。N47独立完整workingcollar/innertrace消费者未试成，原Y失败不改写。
- R36 ACTUALretuned phase、R19 atomic source余量均未完成。四个物理/目标/正则性映射的接口不得免费相认。
- A42wholeadvice、R2B33relative scalar、N41修订都不作accepted前件；旧gate拒绝范围及所有历史正面信用保留。无actualtarget可支付修正或exactpair。

'''
draft=header+'''## 2. Verdict与当前全局架构

原题未证明，严格反例未构成。36个关键条目完整承接。0344付同体暴露相位入口，R35付局部同步调谐完整前向预算；首缺是同一个实际target在同一真实调谐map下的可支付实控制，及其后实际残差更新/正域/几何可求和。N46给较窄trace作者正面却在原Y失败。显式正工作域probe不能冒充原Y成功或改变完整FF4原题。

## 3. 关键定理：全部继承及当前期待
'''+keys+'## 4. 完整当前路线板\n\n'+Path('ROUTES.md').read_text()+'''
## 5. 自0918事件及近两小时的进展评价

- 0344源入口：substantial progress已验，当前未增加跨design成本；原量词保留。
- R35前向预算：从完整AUTHOR到整个acceptededd0，substantial progress在该实际localized通道。物理两侧传输支付旧指数inverse损失，不是新参数例子；targetinverse没有随之减少到例行估计。
- N46目标：完整原source/endpointadjoint及actualtracecompatibility，modest but real作者机制；原fullY消费者bounded failure，诊断反驳genericupgrade而非actualpair。N47新辅助域计划untested。
- R18及R16修订：两whole意见无gap，modest but real作者认识，尚无新acceptedregularity。原错误未被意见覆盖。A48首gate尚非结果。
- acrossdesignsource：完成定向来源卡找到原atomic核可测接口，R19probeuntested；仅派工lackofprogress。R36真实retunedconsumer仍未完成，不判失败。
- 原N/X及knownside保持完整历史信用，按humanfocus停放，无新源输入不重演。
- 原题终点lack of progress：没有可支付actualfulltarget修正、收敛第二整壁或strictpair。并行/模块量不改变此判断；上述两个非平凡前置进展仍成立。

## 6. 危险边界

UNRETUNED N46trace选择、RETUNED R35forward、fixedbody R18movingGevrey和actualnextoutertarget是四个不同map。便宜forward不能免费替换signeddirection；traceclosure不付内向analyticcontinuation；同域Gevrey升阶重置不恢复真实域且价格巨大。0344先选design后smallh，不能先定廉价常数再任意调残差。正Gram不等源phase/chart余量，连续q_W不是原子beta。原wholewrong与AUTHOR意见均保留准确身份。原源、hiddenfluid、completekernel、FF4和拓扑不得删。

## 7. 最小未付桥

1. N47：实际canonical Z_h/Z_*在预先固定正工作complexcollar上延拓/收敛，内观察面实际source相容与fullFF4强范数控制选择；不是oldY，不是conditionalcontinuation。
2. R36：完整ACTUALretunedmap的一二阶signedphase与所有有限列/调谐/Gram漂移，能由同一realordinary/phase控制实现；不得引用unretuned公式代替。
3. 同design：actualresidual乘完整targetselectionprice进入其物理shape/phase/regularity/geometry预算；R19只付atomic源余量的一个输入。
4. 下一actual全目标的强域残差更新律与Gevrey阶数/宽度、累计C∞几何/正间隙，足以收敛整零壁，或新的独立globalexistence。尚无。
5. 一般N/X独立原单位plane源限制保持parked返回口；精确历史定理不自动付一般范围。

## 8. 当前思考与下一周期

R35的新真实预算使继续有界同设计consumer合理；N46域失败要求显式工作域而非藏换norm。N47只一次完整probe，若仍条件性则停止该拼接，不自动再缩domain。R36与R19继续其真正新接口；完整R18首次gate检验物理步骤，暂不另gate独立R16重复输入。sub62 wholeN46检查正负范围，sub63为既有宏审独立评价四map接口和stoploss。其他旧已停消费者不以新模块重启。下一控制与macro均原10:15:31UTC；决定看actual同设计连接，不看新fact数。新作者返回/拒绝在自然边界提前处理。

## 9. 留给操作者的决定

无待批准事项。人类状态问答不改变策略/配置，Goalactive原题开放，2D停止。原授权自主接续不为问答另做重复证明/gate/upload。公开ON_TRACK报告给有据继续但无收敛证书的判断；全部旧止损与历史信用维持。
'''
Path('.checkpoint-drafts/current.md').write_text(draft)
pat=r'(?m)^([0-9]+)\. \*\*([^\n]*)'
a=re.findall(pat,old.split('### 原有期待')[0]); b=re.findall(pat,draft.split('### 原有期待')[0]); assert len(a)==35 and b[:35]==a and len(b)==36
print(json.dumps({'observed_at_utc':now,'actual_research':len(active),'roles':[(x['role'],x['round'],x['pid']) for x in active],'draft_keys':len(b),'binding':checks},ensure_ascii=False))
