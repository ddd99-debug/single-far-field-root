from pathlib import Path
from datetime import datetime,timezone
import json,re,subprocess,os
now=datetime.now(timezone.utc).isoformat()
top='''# 当前：暴露同体种子已接受，真实目标与同步调谐消费者接续

09:15控制／事件综合。人类原题反例、高强度动态约六、单gate、原模型账号及二维停止均不变；本次状态问答不新增方向。完整暴露seed0344a2af43a272ae已原生correct0critical0gaps，实际run084200，main完整S/terminal/N45自然085411报告读，完整S/P与提交仅单末LF差异绑定。原34关键条目全部继承，新第35项；A36closure、N37fixedbody/profile、be009buriedseed及全部Rethlas正面信用保持。不存在第二整壁或原题pair。

新事实解决的是同一实际合法有限体上强小残差与EXPOSED横截qzero/相位annulus同时存在；先选有限设计再取同一小positiveh，λ/r/路线常数依赖design。源beta条件与曲壁全核、真实同根trace传递已付，不是选自由入射；没有jointdesign残差/成本率。fixeddesign源输入为substantial progress，原题终点仍lack of progress，不能按新增节点判断近乎完成。

R35完整AUTHOR3b40def940d3f9b1及085715自然报告已main全读：一冻结设计/分离普通暴露支撑的h-independent C2球，真实六调谐差和3导数O(t_h²)、完整sameY C3及cubic余项，gapδ/2；全Schur/完整complement/源/receiver自洽保留。其作者级新机制是两次传输相抵消完整resonant放大，modest but real候选推进，不是targetinverse。sub61整篇独立读，未gate。
R18完整AUTHOR1d0f5a6336c952f0及085843自然报告已main全读：独立movingGevrey-s base/profile球上所有小指定epsilon的完整双向响应、common s_plus正宽与geometry；实际有限参数calculus/R40Lambda及全部范数修正内部支付的声称。modest but real作者候选，sub62 whole读；无accepteduniform、更无output回原inputorder。R16实际wrong1critical/0gaps和R17wholegap保持，不能摘未批评部分为真。

sub63强target卡全文吸收：整个内域对接和M<=CB e在AUTHOR范围有用，不再借旧弱迹插值否定；incoming/Gevrey价格支路依赖已拒绝R16，GM99b80d0cead15814明确纠正，B_G<=C_(m,h,kappa)e仍是条件证书。sub61升阶卡全文吸收：同域范数reset有真实factorial-sup价格，须分付physicalordergap与resetgap；实际epsilon=theta*B、完整混合/新目标/正域/累计几何未付，不是Newton或globalimpossibility。

实际新分工的数学理由：N46在新accepted exposed输入上核fixeddesign h-limit ACTUAL scalarcorrectedtarget的全反馈相容和uniformselectionprice，不再普通dense；R2B36直接核ACTUAL retuned map的完整signedphase/finitecolumns，不能把R35便宜budget装在N37unretuned方向上。sub61读R35全包、sub62读R18全包；sub63新筛查跨精度design的beta/phasegradient/chartreserve，区别N46 fixedm。A44修复任务的round45遇真实modelcapacity中断、无新自然报告；原生SAME TASK继续round46，非新派工/报告门禁绕过，不更换modelaccount。r2a18自然完成后由whole阅读承接，不重跑旧数学。新派工untested，不计进展；无新gate。

首独立缺口仍为同一actualtarget的有费用真实inner+outer控制，含相位/零点可除性/源反馈。其后是同design残差与controlwidth/geometry/fullTaylor共同可行，再是下一ACTUAL强目标和收敛全壁。旧球目标、弱插值传播拼接、高CS selfmap、fixedouter bounded supportinverse具体止损保持；一般N/X独立源限制按人类focus停放而非数学死亡，返回需新独立source，不重演旧模块。

下一原control09:45:31UTC，macro10:15:31UTC；完整返回/承重失败提前比较。原12:00和14:15止损已执行，不因作者候选重置。准确liveness见STATE，不以路线分工代活进程。以下旧pending/分工均历史，被本节覆盖。
'''
for nm in ('ROUTES.md','expert_guidance/GUIDANCE.md'):
 p=Path(nm);p.write_text(top+'\n---\n\n'+p.read_text())
rows=[('stage11a','worker','A44_R2A16_COMPLETE_NORM_REPAIR.md','中断后同任务完整R16修复'),('stage11n','worker','N46_EXPOSED_LIMIT_ACTUAL_TARGET_SELECTION.md','实际暴露极限目标相容和选择费用'),('stage11r2b','worker','R2B36_RETUNED_SIGNED_PHASE_CONSUMER.md','真实同步调谐映射完整signedphase响应'),('sub61','native_helper','HELPER_R2B35_WHOLE_READ.md','整个R35非线性forward独立读'),('sub62','native_helper','HELPER_R2A18_WHOLE_READ.md','整个R18movingGevrey独立读'),('sub63','native_helper','HELPER_EXPOSED_SOURCE_MARGIN_DESIGN.md','跨设计实际暴露源余量来源筛查')]
active=[]
for name,typ,task,q in rows:
 if typ=='worker':
  st=json.loads(Path('workers',name,'.status.json').read_text());pid=st.get('pid');rnd=st['round']
 else:
  found=subprocess.run(['pgrep','-af','pharos sub cb-uniqueness-20261010t153933z/'+name+' '],text=True,capture_output=True).stdout.splitlines();found=[l for l in found if 'python' in l and '/bin/pharos sub' in l];pid=int(found[0].split()[0]) if found else None;rnd=None
 if not pid:continue
 children=subprocess.run(['pgrep','-P',str(pid)],capture_output=True,text=True).stdout.split()
 cs=[int(c) for c in children if 'codex' in subprocess.run(['ps','-p',c,'-o','args='],capture_output=True,text=True).stdout]
 if not cs:continue
 started=subprocess.run(['ps','-p',str(pid),'-o','lstart='],capture_output=True,text=True,env=dict(os.environ,TZ='UTC')).stdout.strip()
 active.append(dict(role=name,type=typ,pid=pid,model_child_pids=cs,alive=True,round=rnd,task='tasks/focus-review-1200-20261022/'+task,question=q,started_utc=datetime.strptime(started,'%a %b %d %H:%M:%S %Y').replace(tzinfo=timezone.utc).isoformat(),native_assign_cmp_confirmed=(typ=='worker' and name!='stage11a'),same_task_recovery=(name=='stage11a')))
p=Path('control/replenish6-20261022/STATE.json');state=json.loads(p.read_text());state.update(observed_at_utc=now,actual_running_research_count=len(active),active_roles=active,active_verifier_count=0,active_verifier_pids=[],verifier_status='Whole exposedseed0344 accepted correct0/0, full binding/report consumed. No active or newly authorized gate.',sole_gate_run=None,latest_accepted_fact='0344a2af43a272ae',next_control_utc='2026-10-22T09:45:31Z',next_macro_utc='2026-10-22T10:15:31Z',next_focused_review_utc='2026-10-22T09:45:31Z or earlier decisive return',variation_reason='N45/R35/R18 and both helper returns fully consumed; three distinct new tasks plus two whole reads and same-task interrupted R16 repair. No report-gate bypass or duplicate mathematics.')
state['completed_since_initial_dispatch'] += [dict(role='n45',report='worker_report/stage11n/20261022T085411Z.md',status='wholeaccepted0344 correct0/0; complete main report and S/terminal read, native S/P bound'),dict(role='r2b35',report='worker_report/stage11r2b/20261022T085715Z.md',gm='3b40def940d3f9b1',status='complete AUTHOR h-uniform localizedretuned C3, notaccepted'),dict(role='r2a18',report='worker_report/stage11r2a/20261022T085843Z.md',gm='1d0f5a6336c952f0',status='complete AUTHOR independentmovingbase response, notaccepted'),dict(role='sub61/sub63',status='full order-width and strongtarget interface cards mainread; no iteration/costfact')]
p.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
table='\n| 实际角色 | 问题 | round |\n|---|---|---|\n'+''.join('| '+x['role']+' | '+x['question']+' | '+str(x['round'] or 'native sub')+' |\n' for x in active)
p=Path('human_report/HIGH_INTENSITY_ACK_20261022.md');p.write_text('# 当前接续 '+now+'\n\n实际'+str(len(active))+'研究角色，activegate0；0344已整包接受。A44任务只因模型capacity中断作同任务继续，不是旧报告恢复或新派工。'+table+'\n下一09:45:31control／10:15:31macro，旧stoploss保持。\n\n---\n\n'+p.read_text())
p=Path('human_report/EXPOSED_WALL_COST_PROGRESS_20261022_1539.md');r=p.read_text().replace('香港17:10','香港17:15').replace('A44任务、实际round45正在整稿修复。','A44任务round45遇模型capacity中断，已按原任务恢复round46；尚无完整修订回报。')
r=r.replace('**现在第一条独立缺口**','**刚返回的两项作者候选。** R2B35（3b40def940d3f9b1）给出一冻结设计、分离暴露支撑上的h-independent C²形变球，真实六调谐增量／前三导数为O(t_h²)，完整同一观察范数的C³及三次余项预算；保留固定δ/2间隙。它声称通过两次传输抵消全共振放大，可能去掉该通道的指数前向损失，但不提供目标逆。R2A18（1d0f5a6336c952f0）给出独立moving-Gevrey基体／profile球上的统一指定幅度响应，内部重做有限参数全DtN余项并修正范数因子。两份完整自然报告已main读，均正在整篇独立阅读，**尚未native接受**；后者仍损失Gevrey阶，不能直接迭代。[R35回报](../worker_report/stage11r2b/20261022T085715Z.md)、[R18回报](../worker_report/stage11r2a/20261022T085843Z.md)\n\n**现在第一条独立缺口**')
a=r.index('**止损与实际后继。**');r=r[:a]+'''**止损与实际后继。** 12:00／14:15及后续复盘已经停放旧球目标、弱误差插值与传播费用拼接、直接高阶球自映射、固定外目标的局部有界支撑逆；没有用新候选重置它们。N45、R35、R18均自然完成并被吸收。当前实际新任务为N46核暴露极限的实际目标相容／控制费用，R2B36核同步调谐映射真正的双向相位响应；sub61整读R35、sub62整读R18、sub63核精度提高时暴露源／图册余量是否退化。A44任务恢复完整R16修复。派工本身不是数学进展，模型capacity中断也不是数学失败。

'''+table+'\n实态核对UTC '+now+'：'+str(len(active))+'''个实际研究角色，activegate0；[STATE](../control/replenish6-20261022/STATE.json)保留进程和TASK绑定。下一原控制／复盘香港17:45:31，宏审18:15:31；关键失败提前处理。新种子与新forward候选值得继续有界检验，但目前仍不能说整张零边界已经精确闭合。
''';p.write_text(r)
# A complete event checkpoint; every established old entry is carried unchanged.
old=Path('checkpoints/cb-uniqueness-20261010t153933z_2610220836.md').read_text()
prefix=old.split('## 2. Verdict')[0].replace('Timestamp: 2026-10-22 08:36 UTC','Timestamp: DRAFT')
prefix=re.sub(r'触发：[^\n]+','触发：0344整个同体暴露种子新接受、完整R35/R18作者返回及实际目标/费用接口综合；既定09:15控制。',prefix)
keys=old.split('## 3. 关键定理：全部继承及当前期待\n',1)[1].split('## 4. 完整当前路线板',1)[0]
newkey='''35. **同一有限CB种子的暴露横截零点与完整强逼近。** 0344a2af43a272ae，直接前件be009316fe50f7a8/710f3a7e2925744b/2c98210dc59fde04。固定原k,d/unitp、同torusB/C和全complexcollar/FF4 Y；∀ε>0先选足够细有限设计，替换恰一已有行和outerendpoint，无新增腔/口/模态，冻结最终design后∀充分小positiveh同一legalCB D_h有Y误差<ε、gapδ、全shell连通；全部3mode/原load/fullGram/realA及同u_h=O(h³)root保留。实际EXPOSED q有两个oppositeindex横截零点、固定orientationchart内唯一positivezero；导数minsing≥λ/2、环带|q|≥λr/4、angularphase≥1/2。源beta0非零/phasegradient非零由原unitplane和localizedCauchy证明，coupled rho(zeta)zeta=-2pi e³beta_zeta(y)与全部反馈同解；完整曲壁Poisson核实principal1/(2pi r³)、实O(r^-2)余项及radiativeimag平滑，实际aperturemass/TV给exposedC1模量。误差Q_new+E_new(h)，Q_new<ε/2,E_new→0；geometry管径≥c_newh/k、reach≥c_newh²/k。所有λ/r/constants依赖所选design，不能任意frozen粗design实现任意ε；无残差/reach率、cheapcontrol/uniforminverse/secondzero-wall。实际一次run084200Z_564619882447，085024返回correct0/0；nativeS/P与完整提交只单末LF差异，Ssha564619882447a9ba002043a51a1c2bda722ea54f1d47a4f65568b13dd0e7f52f/Psha8ced296ba172fc839f931159112fb62e41f277f897bc5cffc27ed1303bc719ca。main完整nativeS、actualterminal、author和085411报告/wholeadvice已读并绑定，未申领全部新P亲读；冻结AUTHOR页眉仅旧provenance。\n\n'''
keys=keys.replace('### 原有期待、精确历史正面机制和停放返回条件',newkey+'### 原有期待、精确历史正面机制和停放返回条件',1)
keys=keys.split('### 当前期待与明确状态（覆盖历史pending）')[0]+'''### 当前期待与明确状态（覆盖全部历史pending）

- 暴露seed原期待已兑现，移入第35项；旧4dff源仍unverifiedmetadata不改变accepted0344。
- R35完整作者3b40def940d3f9b1 h-independent localizedretuned C3预算待whole读；其fixeddesign/δ/2/完整三mode/无inverse限制保持。R36探同map完整signedphase新箭头，未试成。
- R18完整作者1d0f5a6336c952f0独立movingbase/profile球指定幅度全响应待whole读；内部修norm/finitecalculus不是native接受，outputorder仍loss。
- R16旧wholewrong1critical0gaps，A44完整修复中；R17wholegap P1.4非native否定、仍未accepted。不能靠qualitativebelief免费支付显式预算。
- A42whole no-gap AUTHOR仅普通exposed导数和fixedouter supported消费者障碍。N41wrong0critical3gaps；A43完整修订f8f作者未gate。保两稿全部条件，不推globalimpossibility。
- R2B33relative scalar wholeadvice仍AUTHOR，M=O(e)强目标域对接有用但不是contraction；incomingGevrey支路须完整修R16。N46 fixeddesignlimit的actualtarget相容/cost与sub63 acrossdesignsource margins均未付。
- 升阶宽度reset仅同域weightednorm价格；actualepsilon=theta*B及ordergap两笔费用/actualnextstrongdomain/cumulativegeometry尚缺，不写conditionalloop冒充进展。全部原N/X、known-side和Rethlas期待/准确范围如上继承。

'''
d=prefix+'''## 2. Verdict与当前全局架构

原题未证明、严格反例未构成。35个关键条目完整承接；新0344把完整小残差与EXPOSED真实相位入口放入同一合法体。首缺不是再找一个seed，而是actual全目标的有费用实内外控制、同design误差与物理域共同可行、实际下一强目标与精确整壁收敛。R35/R18是完整未审作者进展，不能当这些接口已自动接通。

## 3. 关键定理：全部继承及当前期待
'''+keys+'## 4. 完整当前路线板\n\n'+Path('ROUTES.md').read_text()+'''
## 5. 自0836事件以来与近两小时的进展评价

- 上次暴露seed wholegate已付：0344 accepted，真实原p/完整samebody/exposed源机制构成种子子路线substantial progress；成本与原题pair仍未付。不是重新证明be009。
- 上次localizedretuned probe交完整R35，作者层面modest but real：独立形变球/完整C3是非平凡新机制，whole读尚未返回；不能按dispatch/gate准备计接受。
- 上次movingbase probe交完整R18，作者层面modest but real：实际有限参数calculus+修norm+全response，whole读尚未返回；output回输入/orderwidth未闭。
- 实际强target和widthreset两卡：modest but real接口认识，整个M=O(e)域匹配区别旧插值；normreset不是domainreset且有实际费用。R16被拒意味着卡的部分供应仍条件，未有actualcost进展。
- R16修复中断属于modelcapacity，完整结果暂无；本数学支路无新接受，不能把基础设施当反例。N41修订暂存，成本定理仍缺。
- N46/R36及source-margin新的distinctprobes是untested，保留有界失败条件。一般N/X现停放，已有wholeN/X、knownbody及历史成果保留，不由当前C焦点抹去。
- 原题终点：lack of progress，未给同一actualtarget可支付的完整修正或收敛pair；此结论不抹掉新seed和作者forward实质模块。

## 6. 危险边界

任意ε的seed先选design，不准先冻结便宜constants再任意调小实际误差。q_ext有限极限/上界不是点点非零或跨design余量。A42fixedouter障碍不适用全部realouter类；N41wrong不是下界fact。R35 retunedforward预算必须配同一retuned一二阶方向，不能贴在N37unretunedphase上。R18完整候选不自动accepted，不自映射同Gevrey阶；R16componentnorm错误须全传播。M=O(e)只付域和目标大小，不付C_(m,h,kappa)e进入该design物理球；normreset不扩大真实延拓域。所有先前原源/完整核/hiddenfluid/完整FF4/历史scope警戒保持。

## 7. 最小未付桥

1. N46：ONE fixed新exposeddesign的实际scalarcorrectedtarget在fullsingularlimit算子下兼容并能以h-uniform有费用真实控制近似，完整endpoint/3feedback/originalsource不删。
2. R36：同一ACTUALretunedmap完整高频signedphase及其实际有限列漂移/真实允许补偿，与R35的forward预算对齐。
3. Acrossdesign：实际residual和beta/phase/qchart/selectionprice、geometry/fullTaylor能共同可行；source存在不等统一reserve。
4. 完整正确movingbase输入、actualnextstrongtarget的整个域和误差、twoorder/reset成本/累计合法C∞几何正gap，给收敛第二零壁或独立globalexistence。未有。
5. 一般N/X独立unitplane源限制仍是parked研究出口，精确known-side/历史输入不自动补一般缺口。

## 8. 当前思考与下一周期

保持原counterexamplefocus，优先把新exposedsource转为actualtargetselection与真实retunedresponse的同设计联系；whole读R35/R18用于检验是否真付两个物理接口。source-margin筛查只针对新0344量词，不重复旧quadraturegrid。完整R16修复继续原任务，能力错误不换账号模型。若返回仍只是相容方程或conditionals而无actualconsumer，按原stoploss停具体拼接，不堆模式/ports/重复小例子。
原09:15控制本周期完成，下一09:45:31UTC；原macro10:15:31UTC不重置，关键返回提前消费。当前无新nativegate或上传。原12:00与14:15具体止损已执行，不宣称原题不可能。

## 9. 留给操作者的决定

无待批准事项。严格原题未解，原Goalactive，二维停止。最新人类报告EXPOSED_WALL_COST_PROGRESS_20261022_1539.md分开accepted/author/advice/rejection；当前任务根据已有自主授权接续，无状态问答额外gate。模型账号不变。
'''
Path('.checkpoint-drafts').mkdir(exist_ok=True);Path('.checkpoint-drafts/current.md').write_text(d)
pattern=r'(?m)^([0-9]+)\. \*\*([^\n]*)'
a=re.findall(pattern,old.split('### 原有期待')[0]);b=re.findall(pattern,d.split('### 原有期待')[0]);assert len(a)==34 and b[:34]==a and len(b)==35
assert all('## '+str(i)+'.' in d for i in range(1,10));assert 'Timestamp: DRAFT' in d
print(json.dumps({'now':now,'active_count':len(active),'active':[(x['role'],x['pid'],x['round']) for x in active],'draft_key_entries':len(b)},ensure_ascii=False))
