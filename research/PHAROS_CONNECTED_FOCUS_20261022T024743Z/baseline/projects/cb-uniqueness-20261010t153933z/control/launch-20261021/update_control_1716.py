"""Administrative control-beat record, actual role and reading evidence only."""
from pathlib import Path
import json,re,hashlib
r=Path.cwd();p=r/'ROUTES.md';s=p.read_text().replace('更新：2026-10-21 17:10 UTC（双参考全源与单参考任意N竞争者两项capacity结果均已接受）','更新：2026-10-21 17:16 UTC（17:15控制完成；两个capacity事实及三个实际后继问题）')
s=s.replace('两项不同N首probe已实际交工人，均screening/untested；','两项初始N probe均已完成：capacity全源及其单参考后继已接受，signed完整候选已修正；新的全竞争体/弱节点后继仍screening/untested；',1)
a=s.index('同时最多6研究、');b=s.index('**分配判断：**',a)
s=s[:a]+'''同时最多6研究、main及最多1在途verifier总8。以下为17:16实际状态；当前3工人＋3原生助手，共6研究。n15完整171010Z报告、绑定与来源已由main全文读并自然释放，当前没有在途gate；后继须完整候选/自然报告与准确scope，不批量恢复旧worker。

| 角色 | 当前问题与历史依据 | 实际状态/边界 |
|---|---|---|
| stage11a round15 | 4cd完整一侧filled H1_0＋e069 X入口，检验同一参考条件的全竞争体capacity消费者 | 新TASK实际运行；0ba943现已接受可准确调用；无gate，不删hidden/另一侧场 |
| stage11b round7 | C139已审P1/P2到全频球弱节点片段排除 | 新完整作者候选GM5e542a632cd00031已发布，尚在自然收束，未接受；不预分配gate |
| stage11r2b round22，X | C046 local＋实际corridor传播/全尾合为一个完整原p排除消费者 | X21独立全文阅读无缺口，r22继续整合，独立A/局部几何前提保持；无gate |
| sub55 PID561728 | 对两capacity接受的真正进展及一般N剩余独立输入作有界独立评价 | 先前解析集一手来源已交付/全文综合；新helper_capacity_progress_assessment实际启动，不代a15/b7证明 |
| sub56 PID561747 | 未知内竞争体响应预算与C049/C068已有正面/失败机制的准确接口 | C139原件阅读已交付；新helper_inner_response_history_scope实际启动，只选一个真正相关原模块，不构造反例 |
| sub57 PID561791，X | C070既有相位/谱预算与当前X受控类的正面机制比较 | C043补读已完成；helper_c070_budget_comparison实际启动，先复用旧core，不重复r22证明 |

**未用容量：当前0。** 6研究角色均为当前完整问题；n15已完成不计在途，空出的角色配给已启动的独立助手，不把闲置worker壳当额外容量。已有gate终止，下一槽待完整自然交付按数学价值选择；不用常规小引理填槽。

'''+s[b:]
s=s.replace('X local观察的完整候选已付准确接口，传播消费者在做；','X local及global完整候选均已自然交付且独立阅读无缺口，完整物理消费者在整合；',1)
s+='''
## 17:15:31控制（17:16 UTC完成）：已验消费者、独立后继与历史反检验

main重读PROBLEM/current GUIDANCE与全部portfolio判断，使用最新1711完整checkpoint，核当前GM、native新fact、各实际TASK/状态与最新完成报告。n15完整171010Z报告全文读，保原stagea13作者归属；run17:02:51–17:08:36、source4d5cc07997a1335f/verificationf0d31aba93261e1a、gateS/P/request精确绑定、native仅末LF差及CHHMB唯一externalref均核。它已自然结束，验证槽释放，不因status LAST_FACT显示一次scope查询e069而否定真实0ba943接受。monitor正常、当前api_errors8，未把老max/r2a等行当新数学故障。

X21完整独立reading已全文综合：所有三球/导数/全trace/all-degree DtN、Green全尾、常beta轴向长路径及原p阈值均无内部缺口；条件A/包围球/真实corridor/near-C046仍外给。r22继续一次完整整合，不另派条件预算复述或提前拆gate。后续核同一P/Q/物理坐标/W、sqrt18双场H1因子、常beta和A→L→theta→delta次序即可，不重复原P。

b7新完整作者GM5e542a632cd00031声称球外子午共零集离散、三维局部有限圈/轴点、全非零集路径连通，排除weak fragment；这是尚未验证候选，继续其自然收束，之后只必要完整独立阅读。sub55解析集一手笔记全文已读：C139/C138局部分支已含奇点；Engelking1.8.19完整原文及Szpilrajn Theorem2可用，不把真实零集维数预先假定。新一手来源GM3351f05d1ad56764已共享。

main独立判断：较大/非包含竞争体可尝试已知一侧actual-field紧性，不必先控未知另一场；较小竞争体仍来自未知内场，撤第二谱条件需要不同独立输入，不能从同farfield有界推全内部响应有界。故a15与b7分别保持原任务，sub56先核已知历史强响应/退化限制的准确前件；这是研究问题，不预判不可能。sub55独立评估原参考假设是否仍含主要难度；sub57核C070积极既有预算避免新X复述旧成果。完整P/filter及全部parked返回条件保持，human-closed不变。

逐worker决定：a15继续完整full-fiber probe；b7完成当前whole候选并自然报告；r22继续完整整合；n15已完成不以旧TASK重启；其他旧worker不批量恢复。当前6角色，四N/两X。两个accepted局部capacity结果为modest but real progress；三个后继未验，不升级一般N/X。没有相较1711的新接受或中央改变，故本控制不重复checkpoint。下次17:45:31、macro18:15:31 UTC，原锚点保持。
'''
p.write_text(s)
p=r/'control/launch-20261021/CLOCK_STATE.json';j=json.loads(p.read_text());j.update(last_control_boundary_utc='2026-10-21T17:15:31Z',last_control_completed_utc='2026-10-21T17:16:00Z',next_control_utc='2026-10-21T17:45:31Z');p.write_text(json.dumps(j,indent=2)+'\n')
# Only the two already-read IDs gain reader-specific proof excerpts; no whole-C credit.
p=r/'C001_C151_READ_COVERAGE.json';j=json.loads(p.read_text());assert j['assembled_at_utc']=='2026-10-21 17:08 UTC'
rows={x['continuation']:x for x in j['rows']};key='ANALSEP';path='literature/notes/N_analytic_set_nonseparation_sources_20261021.md'
j['evidence_catalog'][key]={'path':path,'sha256':hashlib.sha256((r/path).read_bytes()).hexdigest(),'scope':'main全文笔记；sub55历史指定P段/一手书文精确范围，不转授main'}
ref={'key':key,'locator':'局部接口与精确source ledger','purpose':'reading_record'}
for c,desc in [('C138','fixedda9c4f9 C138 final002 PROOF_PACKET_002：承重110–130完整；实际读取窗口105–151，180–290只定位输出不计完整段。原S/review未新读。'),('C139','fixed7cc51ec C139原P承重88–94、实际窗口76–103；另读168–184，D1–69全文。原review未重读，沿既有sub56实际范围。')]:
 x=rows[c];x['helper_reading'].append({'reader':'sub55','level':'original_proof_selected_sections','detail':desc,'evidence':[ref]});x['coverage_flags']['helper_direct_original_proof']=True;x['main_reading']['detail']+=' 17:16 main全文读ANALSEP笔记；原P指定段归sub55，不归main。';x['evidence'].append(ref)
rows['C138']['source_identity']['module']='T_sph原S/RESULT；另原P110–130局部解析分支指定模块'
rows['C138']['still_unread_or_unknown']='C138原P只有sub55指定110–130及窗口105–151，长球级数/增长完整证明与原review仍未读；C139重建不等同C138全原件。main仅卡/笔记。'
rows['C138']['source_identity']['sources'].append({'commit':'da9c4f9a6f8d3da072ef7416aa756a0926451809','path':'research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_138/activations/20261015T045235Z/publication/archives/final_002/files/math/PROOF_PACKET_002.md','read_scope':'sub55承重110–130，窗口105–151','sha256':None})
k='ids_with_helper_direct_original_proof_reading';j['count_rows'][k]=[x['continuation'] for x in j['rows'] if x['coverage_flags']['helper_direct_original_proof']];j['counts'][k]=len(j['count_rows'][k]);assert j['counts'][k]==33
j['assembled_at_utc']='2026-10-21 17:16 UTC';j['evidence_cutoff_note']+='；17:16 sub55 C138/C139原局部分支读取与一手非分割笔记合账，仅C138原P计数新增。';j['ongoing_not_credited']=['sub55进展评价、sub56未知内体response历史接口、sub57 C070预算比较在途，不预支原件读取；a15/b7/r22报告未终结的新读不预计。']
m=(r/'C001_C151_READ_COVERAGE.md').read_text().replace('截至2026-10-21 17:08 UTC','截至2026-10-21 17:16 UTC').replace('**32个编号**有助手','**33个编号**有助手').replace('助手直接原证明：指定全文或指定段 | 23 | 32','助手直接原证明：指定全文或指定段 | 23 | 33')
for c in ['C138','C139']:
 x=rows[c];cells=[c,x['source_identity']['module'],x['main_reading']['detail'],'；'.join(h['reader']+'：'+h['detail'] for h in x['helper_reading']),x['original_review']['detail'],x['current_use'],x['still_unread_or_unknown'],'[NWEAK139] [ANALSEP]'];line='| '+' | '.join(str(v).replace('|','\\|').replace('\n',' ') for v in cells)+' |';m='\n'.join(line if ln.startswith('| '+c+' |') else ln for ln in m.splitlines())+'\n'
m+='\n17:16更新：sub55新原C138局部解析分支P110–130（窗口105–151），C139指定P/D回读；C138原review仍未读。当前54/33/31/97；main仅笔记，不新增本人原P；151全部理解仍未知。\n\n[ANALSEP]: '+str(r/path)+'\n'
assert len(re.findall(r'^\| C\d{3} \|',m,re.M))==151
p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n');(r/'C001_C151_READ_COVERAGE.md').write_text(m)
ack=r/'N_PRIORITY_C043_C137_ACK_20261021.md';ack.write_text(ack.read_text()+'''
17:16 UTC控制：n15完整绑定/171010Z报告已读并自然释放，0ba943真实接受；当前a15/b7/r22三工人＋sub55进展评价/sub56未知内场历史接口/sub57 C070正面预算三助手，共6研究、四N两X。前两助手的source与X review均自然完成，非仍占名额；新任务已native启动，余容量0。所有新probe/整合仍未验，单gate目前空，按成熟完整对象再分配，不提前续旧任务。
''')
print('17:15 control completed;next17:45:31;macro18:15 unchanged;6 actual roles;coverage54/33/31/97.')
