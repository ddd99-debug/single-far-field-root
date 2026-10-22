from pathlib import Path
import json,re,datetime,os,subprocess
root=Path.cwd();out=Path('control/archive-pause-20261022t105343z'); now=datetime.datetime.now(datetime.timezone.utc).isoformat()
roles=[]
for name in ['stage11a','stage11n','stage11r2a','stage11r2b','stage11b','stage11r2n','max','max2']:
 p=root/'workers'/name/'.status.json'; s=json.loads(p.read_text()); pid=s.get('pid'); live=bool(pid and Path('/proc',str(pid)).exists()); task=(root/'workers'/name/'TASK.md');roles.append({'role':name,'kind':'worker','round':s.get('round'),'native_state':s.get('state'),'pid':pid,'alive':live,'latest_completed_report':s.get('latest_report'),'task':str(task.relative_to(root)),'stop_policy':'no new round; existing n48/r2a20 graceful stop requested; a49 preflight interrupted before gate'})
for name,pid,task,question in [('sub61',1795227,'HELPER_N47_R18_ACTUAL_PROFILE_INTERFACE.md','N47 actual profiles to acceptedR18 input; advice pending'),('sub62',1795275,'HELPER_R37_WHOLE_FIXED_KNOBS_READ.md','whole R37 independent reading pending'),('sub63',1795450,'HELPER_R36_POSITIVE_MOMENT_MECHANISM.md','R36 positive tensor moment mechanism advice pending')]:
 roles.append({'role':name,'kind':'native_helper','pid':pid,'alive':Path('/proc',str(pid)).exists(),'task':'tasks/focus-review-1200-20261022/'+task,'question':question,'stop_policy':'one existing return only; no automatic successor; ops stop after archive receipt if still active'})
services=[{'kind':'main','pid':484,'wrapper_pids':[470,471],'session':'pharos-v3-cb1010','stop_owner':'ops after verified upload and PAUSE_READY'},{'kind':'verify','pid':420,'port':8191,'name':'verify-cb-uniqueness-20261010t153933z','active_gate':False},{'kind':'index','pid':446,'port':9191,'name':'index-cb-uniqueness-20261010t153933z'},{'kind':'monitor','pid':452,'name':'monitor-cb-uniqueness-20261010t153933z'}]
state={'project':root.name,'phase':'DRAIN_WAITING_VERIFIED_UPLOAD','observed_at_utc':now,'authority':'materials/archive-pause-20261022t105343z/POLICY.json','goal_status':'active; drain only until verified upload receipt','goal_thread_id':'01a15df5-5e94-7571-ab35-f1ed87484f6c','no_new_tasks':True,'no_new_gates':True,'no_automatic_rounds':True,'archive_owner':'ops; main does not upload','upload_verified_receipt':None,'pause_ready':False,'two_dimensional_status':'already paused, untouched','roles':roles,'services':services,'active_research_count':sum(x['alive'] for x in roles),'active_gate_count':0,'computation':{'active_jobs':[],'basis':'no computation assigned in current portfolio; no matching project computation process observed'},'latest_accepted_facts':['aa9b6ba2ea9d515f','edd0edcc980e8fcc','0344a2af43a272ae'],'unverified_complete':['91e5f30f1a55af92 N47','aaf41e13aec2cb9c R36','11ee2863e7b94db7 R19','2ed460c7967b2a6c R37'],'interrupted':['stage11a round49 N47 preflight; no submission or new verifier run; no final round49 report'],'pending':['N48 actual full residual step','R2A20 positive weight rebalance','sub61 actual profile interface','sub62 whole R37 read','sub63 positive moment advice']}
(out/'DRAIN_STATE.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
p=Path('control/replenish6-20261022/STATE.json');s=json.loads(p.read_text());s.update({'phase':state['phase'],'observed_at_utc':now,'actual_running_research_count':state['active_research_count'],'active_roles':[x for x in roles if x['alive']],'active_verifier_pids':[],'sole_gate_owner':None,'sole_gate_run':None,'verifier_status':'no active gate; lastR18 accepted; a49 newN47preflight interrupted by humanDRAIN before submission','no_refill':True,'drain_state':str(out/'DRAIN_STATE.json'),'latest_mathematical_report':'human_report/ON_TRACK_PROGRESS_20261022_1838.md'});p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
summary='''# DRAIN：等待ops上传验证后暂停

人类明确要求全部成果更新仓库，完成后暂停所有任务。材料POLICY全文已读，原话已按human-interaction追加；GUIDANCE/ROUTES最高条款覆盖持续补接。main未自行上传，尚未收到上传验证完成回执，未提前宣称归档/暂停完成。

当前没有在途native gate。最后完整R18已接受aa9，完整自然报告104204已main全文读。A49在新指令前进入N47预检，尚无提交；为执行禁新gate已原生force停止，所有候选/公共读稿保留，不能伪造其round49自然报告或接受状态。N48/R2A20已原生请求本轮自然停止；三个helper已有一次返回后结束合同，不再续派。没有新计算或收尾修复。

观察时点及PID/父子角色/服务详见本目录DRAIN_STATE.json：当前两工人N48、R2A20及sub61/sub62/sub63可在上传过程中自然返回；其尚未完成部分仅未验/在途，上传完成仍未返回则按中断保留。stage11r2b37已经完整自然返回AUTHOR2ed460，无原生接受；sub62整读尚未回。旧max/max2是死元数据，不恢复。main、verify8191、index9191、monitor均归属本项目；当前没有数学计算进程。ops停止前应再次核PID/命令/属主以防PID重用。

待收束材料：N48实际双体强残差一步；R20同网格正权重消除删远行误差（新假设未出结果）；N47/R18真实输入接口意见；R37整包意见；R36正张量矩机制意见。已有N47/R36/R19整读均无所见实质缺口ADVICE，绝非接受。R35/R18/0344信用及旧R16/N41拒绝、R17阅读缺口全部保留。

原题无严格反例/完整证明。第一个独立缺口仍为同一实际全目标的有费用真实内外控制下降，其后是下一实际残差、阶数/宽度与累计合法几何。暂停是人类资源决定，不是数学判死或Goal完成。

恢复条件：明确人类恢复指令；先读最新完整checkpoint/GUIDANCE/本STATE和归档验证回执，再核native事实/完整自然报告。A49中断的报告门禁不得绕过；若获恢复授权，先按原生合同收束公开已有内容，不重跑旧数学或自动提交。所有新任务/门禁授权当前均关闭。

收到ops“上传已验证完成”后，main执行原生Goal PAUSED（不complete/blocked），保存读回并写PAUSE_READY，交ops安全停止全部本项目进程/服务。最终仓库位置以ops已验证固定提交回执为准，不把旧归档链接冒充本次更新。
'''
(out/'DRAIN_READY.md').write_text(summary)
Path('DRAIN_PREPARATION_ACK_20261022.md').write_text(summary+'\n完整执行清单：control/archive-pause-20261022t105343z/DRAIN_STATE.json。\n')
# Keep exact 37 key theorem entries and fixed goal; rewrite state/expectations, not accepted mathematics.
old=Path('checkpoints/cb-uniqueness-20261010t153933z_2610221039.md').read_text();header=old.split('## 2. Verdict')[0];header=re.sub(r'Timestamp: .*','Timestamp: DRAFT',header,count=1);header=re.sub(r'触发：[^\n]+','触发：人类明确要求当前全成果归档后暂停所有任务；进入DRAIN，所有未完成对象按真实状态保存。',header)
keys=old.split('## 3. 关键定理：全部继承及当前期待\n',1)[1].split('## 4. 完整当前路线板',1)[0];keys=keys.split('### 当前期待与明确状态（覆盖全部历史pending）')[0]
keys+='''### 当前期待与状态：human DRAIN覆盖历史在途措辞

37项既有关键定理原范围完整继承。R18 wholeaa9与R35wholeedd0已接受，R18自然104204报告现main完整读；第37项中“正在收束报告”只保留作为接受时历史措辞。无新增第38项。
N47作者91e5、R36作者aaf41、R19作者11ee的整个独立读均已main全文读，意见无所见实质缺口仅ADVICE；无native接受。R37新完整AUTHOR2ed460，main完整104510自然报告和全S读，固定原u_h完整前向C3/Taylor内部保变化ReM；整个独立读尚在途。没有因此取得实际target可支付修正。
N48实际强残差step在途；R2A20正权重重分配在途，只有新假设，不计进展；N47/R18profile接口、R37whole、R36moment三helper意见在途。A49新N47whole预检中断，尚无nativegate，禁止自动恢复。原题仍OPEN；全部路线因人类命令待归档后暂停，不数学判死。

'''
draft=header+'''## 2. Verdict与当前全局架构

原题未解，无严格原CB反例。已验37项关键输入保留；同体暴露seed0344、完整局部retuned预算R35和movingGevrey物理一步R18不自动组成整壁闭合。第一未付箭头为同一actualtarget、同一真实inner+outer物理map和可支付费用产生强残差下降；后续实际更新/宽度/累计几何与精确pair亦未付。当前唯一执行目标是人类要求的安全归档收尾与收到验证回执后的暂停，不新增数学计划。

## 3. 关键定理：全部继承及当前期待
'''+keys+'## 4. 完整当前路线板\n\n'+Path('ROUTES.md').read_text()+'''
## 5. 自1039事件快照的变化与两小时判断

N47/R36/R19整读完整返回，无所见实质缺口是ADVICE，未新增接受定理。R37作者完整前向map从同步调谐切到固定原旋钮，实际变化实Schur及全source重新构建，是modest but real作者级新接口，整个读未回。A48完整自然报告与原aa9接受绑定收束，不重复计作新定理。R20正权重机制只新派未试成，不计进展。N48仍在途，不因未回断言失败。近两小时0344/R35/R18各自输入子路线substantial progress，整体counterexample modest but real，精确全壁收敛仍lack of progress/no certificate。N/X和历史Rethlas原scope未改。
人类新命令覆盖动态六和持续派工：不补派、不新gate/续轮，ops归档验证后PAUSED。暂停出于人类命令，非数学失败决定；未完成范围明确封存。

## 6. 危险边界

N47强工作域不使旧N46宽域失败消失，零target极限只有absoluteo1。R35retunedmap与N37/N47unretuned不能混用；R36真实共同drift/H(K)=0是未解决约束，不是不可行性。R37wholeforward仍AUTHOR，不意味着signed/Gevrey/actualinverse。R18固定body/h，s_plus>s非同阶selfmap，完整actualGevreyprice尚未有。R19QnewO(s²)及s5/s9余量不支付物理s17/s20条件或joint h(n)；R20新权重只有假设。R16/N41旧native拒绝、R17gap与各修订状态不被洗白。所有原unitp、完整source/kernel/hiddenfluid、wholeFF4、三项连通及Rethlas维数/材料边界保留。

## 7. 待恢复的最小独立桥

1. 同一有限eligible设计/positiveh实际双体强残差的一次有费用下降，真实outer q_B与Q_h差、mixedTaylor、下一正工作域、零limitbranch齐全。
2. R37完整fixedu_h forward预算whole正确性及与N37/N47/R18的支持、面积、完整观察域、Gevreyinput/physicalamplitude对齐；不能把有限smoothselectionprice读作target-relative全阶价格。
3. retuned替代中positiveK的div(KJ)=±r且H(K)=0，或直接完整linkedoperator的actualtarget可达性；未有可解/不可解结论。
4. 同一设计source/实际target/正则性/geometry/root/原残差共同预算；R19给部分显式率，R20尝试改变删行损失，不自动给全预算。
5. 真实下一残差律、阶数/宽度更新和可求和C∞合法几何，或独立globalexistence；没有精确pair。

## 8. 当前思考与恢复路径

人类已决定暂停，当前不启动上列任何新工作。在途允许自然返回的全部角色/任务见control/archive-pause-20261022t105343z/DRAIN_STATE.json。收到ops验证回执后使用原生Goal paused并保存读回，交ops停止，不使用complete/blocked。回执未到前只收尾不研究扩张。原18:45控制在收尾边界完成；原下一19:15control/22:15macro仅作为恢复前历史锚，DRAIN不触发研究补接，正式暂停后停止定时研究。
未来只有人类明确恢复才重新评估，先完整checkpoint/指导/报告/事实核对，保护所有accepted历史，未native不等数学不成立。中断A49要遵守原报告门禁，先收束已有公开材料，不擅自重启gate或重复研究。已有算法/源码/日志全部保留，不写私有worker记忆。

## 9. 留给操作者的决定

本次上传及暂停均已明确授权，非待批准事项。ops是上传和最终进程停止所有者；main等待其“上传已验证完成”回执来执行Goal暂停并写PAUSE_READY。最终固定仓库位置以该回执为准。当前无新gate、无外部发布由main执行、无模型账号变化、二维保持停止。原题仍未完成。
'''
pat=r'(?m)^([0-9]+)\. \*\*([^\n]*)';a=re.findall(pat,old.split('### 原有期待')[0]);b=re.findall(pat,draft.split('### 原有期待')[0]);assert len(a)==37 and a==b
Path('.checkpoint-drafts/current.md').write_text(draft)
print(json.dumps({'time':now,'live_research':state['active_research_count'],'checkpoint_keys_preserved':len(b),'draft_ready':True},ensure_ascii=False))
