from pathlib import Path
from datetime import datetime,timezone
import re,json
r=Path.cwd();now=datetime.now(timezone.utc).isoformat()
oldtop=(r/'ROUTES.md').read_text().split('\n---\n',1)[0]
top=oldtop.replace('当前22:07:51UTC核实六份新/保留研究','当前22:19UTC核实六份研究；22:15宏审与控制已逐路线评估')
changes={
'| C1 |':'| C1 | stage11n，running round27 | 不等正端口＋六真实affine腔壁调谐：完整相对辐射列、actual ReZ精确root、原load/Gram及整外壁入口 | 22:18:25UTC前完整TASK assign/cmp/start；n26完整221545Z自然报告已读，不再扫描C4旧band |',
'| C2 |':'| C2 | sub56，PID1089950自然收束中 | 不等端口完整卡已main全读；新任务已备：物理关联领先全场是否有完整outer零壁，尚未启动 | 旧C任务仍在完成最终文字/读取收束，不假记新任务；自然结束即续同一份额 |',
'| C3 |':'| C3 | sub57，PID1128199 | 原单位plane＋有限自由空间outgoingmultipoles的精确全局双闭零壁seed；不同于C2球Poisson模型 | 22:16:11UTC新原生任务；奇nonaffine完整sqrt(g)失败卡已读，不重复该scale |',
'| U1 |':'| U1 | stage11r2b，running round27 | 完整perturbedoblate正容量核心消费者：两未验整证内部保留，支付任意B限域及fixed-height矛盾 | 22:12:50UTC前完整TASK assign/cmp/start；sub55两完整稿/来源全读无所见gap仅advice，main全卡已读 |'}
lines=top.splitlines()
for i,line in enumerate(lines):
 for prefix,value in changes.items():
  if line.startswith(prefix):lines[i]=value
top='\n'.join(lines)+'\n'
top=top.replace('C侧n25确认原C050体本身是合法genus5 CB，所选对称族却有整偶外源间隙；sub56固定厚度有限反射体侧帽不能闭零壁；sub57恢复C050真实非仿射谱成功与C081实际单体入口，但均未提供双壁根。新三任务针对不同新增物理缺口，当前仍无原题反例。全部旧完成报告均在main读后才新派，不把恢复旧报告计新路线。','C侧n26一次26秒defaultcompute没有credible完整返回，1782/2048采样纤维无signchange且partialroot第二相位仍大；未付actual误差，非严格排除；shiftedgrid是原grid子集，报告已纠正。sub57新ADVICE排所选|delta|≤K sqrt(g*)奇形变整壁匹配；sub56相对孔径O(h)机制与固定闭腔实失谐分开。新n27恢复原C050六真实调谐，C2检验leading fullwall，C3另找globalexactseed。没有原题反例，全部新派工先读自然报告。')
top=top.replace('22:00事件分配已复核全局路线及进展，原21:45控制完成；下次control与macro仍22:15:31UTC。','22:15:31到期宏审/控制在自然工具边界执行，当前完成全局评估及个别分配；下次control22:45:31、macro2026-10-22 02:15:31UTC，原锚不重置。')
for name in ['ROUTES.md','expert_guidance/GUIDANCE.md']:
 p=r/name;s=p.read_text();assert s.startswith('# 当前最高方向');p.write_text(top+'\n---\n'+s.split('\n---\n',1)[1])
p=r/'HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md';s=p.read_text();marker='## 初次达成与自然交接记录（原时点保留）';p.write_text(top+'\n当前研究6=3C3U；C2仍是实际C任务自然收束，不假记其新任务已生效。唯一审核空闲因新完整对象尚在作者证明，无待审批、无额外角色。本文继续滚动更新，不结束研究。\n\n'+marker+s.split(marker,1)[1])
entry='''
## 22:15:31四小时宏审与控制决策

固定PROBLEM/当前GUIDANCE、全59项既有事实/最新536完整S/verdict、最近两小时完整报告与已完成助手卡、原survey机制和实际worker/task状态均纳入。唯一审核已终结，不因服务up误记inflight；旧max/max2仅死元数据不恢复。

N-reference路线：c9与536完整stronganalytic族已接受，支付独立all-mode实际forward、共同零集稳定和ALL-B消费者；相对历史C139/C140exact结果的增量是稳定家族及其新接口。评modest but real progress，不声称一般N大幅变易。正容量零体积core的uniformbudget＋actualoblatejump完整作者稿和sub55全审都存在，fixedheight顺序严格；r2b27全B消费者/a26actualforward两份继续。选择此机制因它替换“小cap”限制，而非只增加第三个椭球实例。若完成后没有可移植一般输入，不继续按参考家族表刷实例。

N-general source/谱返回：P完整真实谱帧、atomregularization和原有fullsource代价均保留，purep independentupper/leakage仍未付；两小时未有新中央输入，lack of progress。signeddirection只有已知范围，无重复gate；unitary positivity已被严格反例杀死，不能以更强统一比较复活。参考预算方法优先符合人类N指令，但不替代这个普适缺口。

X-generic：9c完整原壁rank/强迹/finiteSard排全部X竞争体，modest but real progress；两N留存。X-exceptional：C073/76/77真实旧机制恢复，fixedD/d参数只两旋转控制，joint singular投影无独立预算，lack of progress于一般排除。b16 bounded真实球conormal必要检验用于决定这一入口可信性；不是重证已解球唯一性，不给standing特例序列。原P=0、simple-C/regular-C、otherq全源上界/几何入口保持parked与准确返回条件，未因generic进展被删。

C整体：三个旧probe实质坏箭头已明确，modest but real mechanism understanding；无完整双壁source/root，原题构造lack of progress。原reviewedR019局部双壁/真实far照射/联合degree高可信，当前connected转移仍未付。diluteactive、fixedtorusbranch、C4该band、有限reflectorfixedcaps、oddshape sqrt(g)不重复；不是全原题不可能。n27将不等ports和原C050真实六affine调谐结合，source与outerroot分工；sub57globalfinite-source精确seed保不同机制。新计划全部untested。C2的polynomialreal detuning说明固定closedcavity限制必须显式放开，不撤销历史实际共振成功。

其它portfolio：neck/positiveports需要actualopenmoduleload/fullinverse/gap；globalhomotopy需要非微扰analytic chart与controlboundary；reflection远端roots需要完整globalroot，普通smoothbranch无核；wholeoperator monotonicity/factorization缺singlecolumnsource；nodalreflection/ATD缺一般curved同算子传输；CGO/hidden aggregation缺合法originalsource gluing；SC仍等CB主链。所有原板来源/失败/返回条件保留，未新增无输入worker。

角色：C1 n27，C2 sub56完成旧C卡并待自然续task，C3 sub57新的exactfiniteoutgoing；U1r2b27，U2a26，U3b16。遵人类强制3C3U，不按技能“不可均分”覆盖人类。现有新全对象自然给时间，不因控制beat强改；自然报告全读才assign。主代理跨路线highlevel建议83a4d6df984cdf90与独立sub55一致：先定budget/jump/height/core再选actualforwardwidth/shape，较强diskface极限非最小必要前提。无新gate。下次22:45:31control，02:15:31macro。
'''
with (r/'ROUTES.md').open('a') as f:f.write(entry)
statep=r/'control/launch-20261021/HALF_SPLIT_CURRENT_STATE.json';state=json.loads(statep.read_text());state['observed_at_utc']=now;state['C'][0]={'role':'stage11n','round':27,'started_before_utc':'2026-10-21T22:18:25Z','task':'C_TUNED_UNEQUAL_PORT_ORIGINAL_FIELD_PROBE.md'};state['C'][1]['handoff']='old C source card finalizing; new full outer-wall task prepared, NOT launched';state['C'][2]={'role':'sub57','pid':1128199,'start_utc':'2026-10-21T22:16:11Z','task':'helper_c_finite_outgoing_two_wall_seed.md'};state['U'][0]={'role':'stage11r2b','round':27,'started_before_utc':'2026-10-21T22:12:50Z','task':'U_OBLATE_POSITIVE_CAPACITY_FULL_CONSUMER.md'};statep.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
prev=(r/'checkpoints/cb-uniqueness-20261010t153933z_2610212208.md').read_text()
header=prev.split('## 1. 固定目标与触发',1)[0];s=prev.replace(header,'# 三维CB：22:15四小时全局审计与原题3C＋3U持续攻坚\nTimestamp: DRAFT\n\n',1)
a=s.index('事件审计：');b=s.index('下录固定PROBLEM全文：',a)
s=s[:a]+'触发：22:15:31UTC到期四小时宏审暨30分钟控制，在自然工具边界处理刚完成的三个C/两个U交接报告。完整保留59事实与所有parked路线；按最近两小时实际数学而非角色/文档数判断。人类3C3U与原目标不变。'+s[b:]
s=s.replace('a26 actualoblate全mforward，sub55完整uniformbudget/jump审读，b16对fixedshape方向入口的实际全球conormal物理检验','a26 actualoblate全mforward，r2b27完整positivecapacity consumer，b16对fixedshape方向入口的实际全球conormal物理检验')
s=s.replace('n26finiteC081outwardreturn，56unequalports，57oddinternalwall','n27实际unequalports加精确real-Schur调谐，56全leadingfield outerwall检验待自然续派，57globalfiniteoutgoing exactseed')
# Preserve every inherited key statement; override only current unfinished status.
s=s.replace('sub55当前全审。','sub55现已全S/P/承重原source独立审完，无所见gap仅advice；main全卡读。')
s=s.replace('sub55全审在途。','sub55已完成全S/P/承重原source独立审读，仅两标点问题，无所见数学gap但未接受。')
s=s.replace('n26以其为inner做真正wholeoutwardreturn/全剩余phase诊断；task有限b<3窗口仅是具体probe子族','n26已完成唯一defaultcompute的wholeoutward诊断：多数samplefiber无return，partialroots还有大imag，无actualcert；不继续小形变或第二scan。task有限b<3窗口仅是具体probe子族')
s=s.replace('根账本当前60个C指定模块有证据、41helper原proof范围、39actualreview范围、91unknown','根账本当前60个C指定模块有证据、42helper原proof范围、39actualreview范围、91unknown')
s=s.replace('新C081 helper全C4 P126/C050 NONAFFINE17及r2b26 C142指定段已有完成报告，尚待根账本精确增补，不提前改总数。','新C081 helper全C4 P126/C050 NONAFFINE17已按2210完成卡纳入；r2b26/sub55新C142指定段及C2/C3最新reader仍待精确增补，不提前改总数。')
newexpect='''
**本宏审新收束的C完整返回与后继。** n26GM7999a53af4496fe1/350fb0b5659e5d39整报告自然完成：一次26秒compute，1782/2048samplefiber无scalarcross，partialuprootsimag仍大；样本误差≠actualresponse，32x16shiftgrid实为原64x32子集，报告已纠正。只排继续本band小形变的研究价值，不当严格allfamily数学排除。sub57全oddnonaffine卡给advice：uniformcompletecomplement导数o(1)，actualGram下界从fulltrace约束alpha，|delta|≤Ksqrt(g*)下even修正o(1)，整tracegap保留；更大scale相对operator未付。sub56全unequalport卡给完整smooth六管几何与fulltransverseDtN，O(h²)半径差的finiteactionweight，所有Poisson核/linkedload/Gram；相对o(t_h)和actualrealroot未付，固定closedcavity预期negativeO(h³)shift而loss指数小。新n27明确允许六realcavityaffine EXACT调谐而不要求closed谱不变，整source模型及actualouter入口同一probe；C2新helperfullleadingzero wall任务已备待旧C进程自然结束。C3sub57已转finitefree-space outgoingmultipoles加originalplane的精确双closedwallseed，不同于球Poissonleadingmodel。均未得到原题反例。

**本宏审新U整合。** sub55完整Z452/O549及实际承重原稿独立读无所见gap，r2b27内部保留两完整未验对象并做ALL-B localization＋fixedheightenergyconsumer；a26actualforward保持独立。关键budget/jump→height→compatiblecore/path→actualforwarderror顺序由main及独立审读一致提出，尚未成为完整fact。允许只fixedheight控制，不强迫不必要的perturbedphysicaldiskface极限。任何generalreference推广仍需自己的W/commonzero/actualcontinuation，不以thirdfamily数量计推进。

'''
idx=s.index('## 4. 当前完整路线板');s=s[:idx]+newexpect+s[idx:]
a=s.index('## 4. 当前完整路线板');b=s.index('## 5. ',a);s=s[:a]+'## 4. 当前完整路线板\n\n'+(r/'ROUTES.md').read_text()+'\n'+s[b:]
a=s.index('## 5. ');b=s.index('## 6. ',a)
s=s[:a]+'''## 5. 自2208快照与最近两小时的真实进展

自2208没有新接受fact。该快照的sub55全审已完成，fixedheight接口更精确，r2b27完整consumer接续；n26/C2/C3交付scope失败/候选，已按具体坏箭头改派，未把新计划计进展。新增读取账本只补指定模块，非数学结论。

最近两小时U-N的c9/536整stronganalytic fullfiber、U-X的9c泛型全X排除均为modest but real progress，理由是独立actualsource/forward接口及全B消费者有实际新证明；exact历史球/椭球唯一性不重复报功。一般N的independentupper/W/analytic延拓与exceptionalX源控制仍lack of progress。新positivecapacity uniform逆/jump属于modest but real作者机制进展、未验；forward/全consumer仍untested。不给第三几何家族本身加分。

C数个specificsource failures使错误近根/奇偶/实失谐解释更准确，modest but real understanding；完整原题双壁可达性仍lack of progress。新actualtunedports/outermodel/globalexactseed是有明确独立问题的untested计划，下一评价看fullactual误差或exactseed是否改善，不看输出数量。全项目generalCB与originalcounterexample均未闭，继续各半符合人类命令且无真假预判。

'''+s[b:]
s=s.replace('sub55审uniformbudget/jump、a26forward两面是当前N最小独立分工。','r2b27完整consumer、a26actualforward是当前N最小独立分工；sub55完整独立review已进入来源记录。')
s=s.replace('nextcontrol及macro均22:15:31UTC，原walltime锚不重置。此次eventcheckpoint不替代该宏审。','本次完成22:15:31UTC宏审和控制；nextcontrol22:45:31UTC、nextmacro2026-10-22 02:15:31UTC，原walltime锚不重置。')
assert len(re.findall(r'^## [1-9]\.',s,re.M))==9
factids={p.stem for p in (r/'fact_graph/facts').glob('*.md')};assert len(factids)==59 and factids.issubset(set(re.findall(r'\b[0-9a-f]{16}\b',s)))
d=r/'.checkpoint-drafts/current.md';d.parent.mkdir(exist_ok=True);d.write_text(s)
(r/'control/launch-20261021/MACRO_2215_ADMIN_CHECKS.json').write_text(json.dumps({'at_utc':now,'all59_carried':True,'nine_sections':True,'prior28_key_groups_preserved':True,'new_gates':0,'C2_new_task_not_precredited':True},indent=2)+'\n')
print('Macro draft and current roles updated; 59facts; C2 natural finalization accurately retained.')
