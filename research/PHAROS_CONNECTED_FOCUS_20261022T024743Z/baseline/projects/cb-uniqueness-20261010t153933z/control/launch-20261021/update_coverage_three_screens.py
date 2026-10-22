"""Administrative reading coverage only. No mathematical computation/review."""
import json,re,hashlib
from pathlib import Path
r=Path.cwd();p=r/'C001_C151_READ_COVERAGE.json';j=json.loads(p.read_text())
assert j['assembled_at_utc']=='2026-10-21 15:47 UTC'
old=json.loads(json.dumps(j['rows']));rows={x['continuation']:x for x in j['rows']}
groups=[('HX45','sub58','control/launch-20261021/HISTORY_X_C045_C050_SCREEN.md',range(45,51)),('HS67','sub56','control/launch-20261021/HISTORY_SOURCE_C067_C072_SCREEN.md',range(67,73)),('HC98','sub57','control/launch-20261021/HISTORY_CB_C098_C103_SCREEN.md',range(98,104))]
oid_values={45:'ffe9697e71d4ae60c7fa70de03d54cfc7375f3d8',46:'2ba5101ff71006d41e47c35fbb2340fc10056dd6',47:'2b3febe92877ad78f71d662a05de84398e0c38b4',48:'296882f7fd2cb7a73a63dcbee6c44f95b7e0c26e',49:'891adba1bd8fc80e132ab88823da42030bf765d6',50:'cb67a2f41af431b47ad1ebce3a561a6f4d23f9eb',67:'9b98c04ba5f9ae07c032fc6595628a2b7b7a477b',68:'d90db3c357dba4903cda2eb40b6406adfe25553f',69:'ce914d4b2b0476d7bea336aa365c8310657c15b9',70:'7ef09cc6f836e8c53c4e28a99e93dbeb0eb0e93c',71:'24222473eccfa891ea86510f6b329384d7af19dd',72:'5b9e417764b77a8ec9a669a6c544fb8c8ae3bf21',98:'4069417cd89ae1ac8686e67a3dd52df16fa7d901',99:'e29471221ffcbe500f20ded4deef968e839db988',100:'273f885eccc3ed6e3357f6fb0635abd14d1b021c',101:'25454db3241691b83a66a2fd8a075b04d73f4e7b',102:'9439f5f8b579251829bc4f211102283c21c10f22',103:'595b60984385ecf4f612fe8f83c9776b581a8adb'}
uses={
45:'实际两球障碍有闭合临界边界圈，但该圈附近完整零集仍只是原球面；临界圈本身不排除，不能冒充CB匹配对。',
46:'完整指定球面带导出实际有限角支撑/逐模态相位，再对原U施旋转微分并沿真实外域传播排除；不由一般有限维性推出。phase036实际残差下降与同心整球终点排除仅摘要保留。',
47:'实际原p屏蔽序列同远场/完整源强极限与全核质量控制已付；极限外域失连通、壳质量消失，不是合法不同匹配端点。',
48:'完整共焦双壁排除及指定固定窄通道设计的全共振簇实际衰减；不推出一般源无法激发。',
49:'真实共振激发M发散、J/M趋零及指定C1目标邻域排除；J自身极限未付，原归一化未移植为FF4数值。',
50:'完整实际两相多模态控制与近球仿射目标排除并存；有限入射列不强迫全实际场单相位。',
67:'真实二阶响应实张成/有限投影稠密、条件Hessian下降及指定流体输运排除；不能把张成或局部下降当非线性可达/精确零。',
68:'两背景exact-M控制；实际J趋零而完整T正、场有界的闭口极限反检验已付，源与失连通极限保留。',
69:'完整T下降及指定近环壳全阶角度/收敛延拓覆盖共同支撑后的合法源抵消；不是任意局部germ可穿壁。',
70:'完整破缺双重谱的收敛延拓/全Cauchy源匹配，以及固定模板/分离/形变预算内的实际相位裕量与谱误差下界；一般CB尚无这些独立输入。',
71:'真实有限一步范数收缩、指定簇下残差屏障及三球完整二阶下降；无累计可承受成本或一般零端点。',
72:'固定质量下实际有限强T响应、完整Schur/原p载荷与通道制备代价；完整逆不一致，第二背景J_B未控。',
98:'固定40/k球完整实际数学内延拓的赤道符号屏障，排除包原点内体完整零壁；不是一般参考形状或尺寸。',
99:'实际DtN实控制单射和条件Newton链仅限定研究/边界审查；无受控逆或合法近根，最终scope纠正保留。',
100:'完整定心值域相同及辅助源局部范数控制已付研究接口；源趋p不提供形状紧性、精确可达或累计逆成本。',
101:'有限内壁几何全球谐空间下，保全部实际响应尾并排除小正t完整外零壁；delta_N不统一，非一般CB。',
102:'AUTHOR_RESEARCH完整仿射源/Gram及尾项前件明确；没有实际原独立审查或fresh，不能将作者方向升级接受。',
103:'指定近参考轴向+镜面对称全壁的实际奇偶谱上界、完整CFIE连续性、两中心逃逸方向和全源矩闭合排除；t=1含原p，完整三维参考核8维未删。'}
selected={
46:('phase035最终S(A–C)、P88–233/§§1–7及原审','原S全文；P仅88–233（§§1–7），未读finite-boundary-order完整基础、§8/源码附录。SCOPE/ACCEPT及实际resp1_body/原verifier RESULT全文。','原run20260917T170524Z_e73f5c11d6f8，actual correct/0/0；完整公开RESULT及resp1_body已读，不把未读的17条逐项审查/子审/证书算入。'),
70:('phase064最终REQ1 A–D的S、P core1–214及实际原审','S全文；P第1–214行core §§1–10，215行起旧依赖只定位未通读；resp1_structured、ACCEPT_REQ1、ERRATA全文。','2026-09-21 05:55:17原REQ1 actual correct/0/0，公开verification_report全文；未提交unsuffixed版本/REQ2不继承，原绑定hash仅记录读取未重算。'),
103:('T008 submission02最终S、P数学正文1–418及两原审/服务数学返回','S1–75全文，P1–418全部数学正文；419–739源码/输出附录未读未运行。R1 REPORT1–254/R2 REPORT1–208全文、EXPOSURE/绑定/覆盖全文。','两原始非作者REPORT全文PROVED，SERVICE01实际structured statement/verdict/report/repair_hints/isError完整数学字段已读；原2026-10-03 08:51:31–09:01:45 correct/0/0；重复content未通读，不冒称私有流已读。')}
fixed='5afeef3da02a27edf671e3b35f90083fd504ec03';base='research/SPRINT-10D-20260905/A01/independent_relay_001/'
for key,reader,path,nums in groups:
 card=(r/path).read_text()
 j['evidence_catalog'][key]={'path':path,'sha256':hashlib.sha256((r/path).read_bytes()).hexdigest(),'scope':'main全文读此机制卡；列明助手读取六份RESULT，唯一selected模块原S/P/review按卡限定，未转授本人原件信用。'}
 for n in nums:
  c=f'C{n:03d}';x=rows[c];assert not x['coverage_flags']['specific_module_read_record'],c
  assert oid_values[n] in card,(c,'missing source OID in actual card')
  ref={'key':key,'locator':c+' 来源表/范围/实际阅读段','purpose':'reading_record'}
  x['source_identity'].update(status='identified_read_module' if n in selected else 'identified_read_summary_only',module=selected[n][0] if n in selected else '固定最终RESULT.md全文；原S/P/review未读',sources=[{'commit':fixed,'path':base+f'continuation_{n:03d}/RESULT.md','git_blob':oid_values[n],'read_scope':'助手全文读原最终RESULT；main仅全文机制卡'}],identity_note='来源OID来自已读卡的固定树定位，不是数学审核；不作整轮理解确认。')
  x['main_reading'].update(summary='confirmed_mechanism_or_result_summary',detail='main全文读'+path+'；本人未新读此C原RESULT/S/P/review，不将助手原件信用转授本人。',evidence=[ref])
  x['helper_reading']=[{'reader':reader,'level':'original_statement_and_proof_selected_named_module' if n in selected else 'original_result_summary_full','detail':selected[n][1] if n in selected else '仅原最终RESULT全文；原S/P/实际原审正文未打开。','evidence':[ref]}]
  if n in selected:
   x['original_review']={'status':'actual_review_read_full_named_scope','readers':[reader],'detail':selected[n][2],'evidence':[ref]}
  elif n in [99,100]:
   x['original_review']={'status':'reported_nonaccepting_reviews_only','readers':[reader],'detail':'原RESULT报告两独立限定boundary review或CHECKPOINT，fresh NOT_SUBMITTED；本人未读原报告，不归reported acceptance。'+('另读FINAL_SCOPE_AND_PROVENANCE_NOTE全文，后改scope没有新审查。' if n==99 else ''),'evidence':[ref]}
  elif n==102:
   x['original_review']={'status':'reported_no_original_review','readers':[reader],'detail':'原RESULT明确AUTHOR_RESEARCH，独立审查0/fresh0；这是原报告状态，不是本账新数学否定；本人未读任何不存在于本次输入的原审正文。','evidence':[ref]}
  else:
   x['original_review']={'status':'reported_acceptance_only','readers':[reader],'detail':'仅从已读最终RESULT获知对应最终模块原correct/限定接受，未亲读实际原review；草稿、作者ATTACK、已修拒绝等范围按卡分别保留。','evidence':[ref]}
  x['current_use']=uses[n]
  x['still_unread_or_unknown']='main本人原S/P/review未读；整C全部结果未确认。'+('唯一selected之外的模块/附录按卡仍未知，不重放证书。' if n in selected else '原承重S/P/review仍未读，不能由摘要、索引或相邻模块替代。')
  if n==99:x['still_unread_or_unknown']+=' 原最终scope已由sub57读，原报告仍未读。'
  x['evidence'].append(ref)
  x['coverage_flags'].update(specific_module_read_record=True,helper_direct_original_proof=n in selected)

preds={
 'ids_with_specific_module_read_record':lambda x:x['coverage_flags']['specific_module_read_record'],
 'ids_without_specific_module_read_record':lambda x:not x['coverage_flags']['specific_module_read_record'],
 'ids_with_main_confirmed_summary_reading':lambda x:x['main_reading']['summary']=='confirmed_mechanism_or_result_summary',
 'ids_with_helper_direct_original_proof_reading':lambda x:x['coverage_flags']['helper_direct_original_proof'],
 'ids_with_actual_original_review_read_full_or_partial':lambda x:x['original_review']['status'].startswith('actual_review_read'),
 'ids_with_reported_acceptance_only':lambda x:x['original_review']['status']=='reported_acceptance_only',
 'ids_with_no_confirmed_original_review_read':lambda x:not x['original_review']['status'].startswith('actual_review_read'),
 'ids_with_review_status_not_checked_in_audited_records':lambda x:x['original_review']['status']=='not_checked_in_audited_records',
 'ids_with_reported_nonaccepting_reviews_only':lambda x:x['original_review']['status']=='reported_nonaccepting_reviews_only',
 'ids_with_reported_no_original_review':lambda x:x['original_review']['status']=='reported_no_original_review',
}
j['count_definitions']['ids_with_reported_nonaccepting_reviews_only']='仅读原RESULT报告存在限定boundary/CHECKPOINT原审，未读正文，不归接受/实际原审阅读。'
j['count_definitions']['ids_with_reported_no_original_review']='原RESULT明确独立原审及fresh为0；本账仅记录来源所述状态，不新裁数学有效性。'
for key,pred in preds.items():
 j['count_rows'][key]=[x['continuation'] for x in j['rows'] if pred(x)];j['counts'][key]=len(j['count_rows'][key])
assert [j['counts'][k] for k in ['ids_with_specific_module_read_record','ids_with_helper_direct_original_proof_reading','ids_with_actual_original_review_read_full_or_partial','ids_without_specific_module_read_record']]==[54,31,29,97]
assert len([x for x,y in zip(j['rows'],old) if x!=y])==18
for key,ids in j['count_rows'].items():assert len(ids)==j['counts'][key],key
j['assembled_at_utc']='2026-10-21 16:06 UTC'
j['evidence_cutoff_note']+='；16:06只合入三组已完成screen18个RESULT及C046/C070/C103指定原模块，main全文读卡。'
j['ongoing_not_credited']=['sub56补C137基础/真实原审，sub55非空参考capacity论文，sub57新N架构，sub58新X机制尚未交付；均不预支阅读。']
j['scope']['method']+='；16:06按3份已完成卡更新18个原未知ID，只选C046/C070/C103原模块；C099/C100仅报告限定原审，C102报告无审，另设互斥状态。'
j['main_publication_provenance']['update_1606']={'cards':[x[2] for x in groups],'new_ids':[f'C{n:03d}' for n in oid_values],'original_proof_review_selected_ids':['C046','C070','C103'],'no_new_mathematical_gate':True}
m=(r/'C001_C151_READ_COVERAGE.md').read_text()
m=m.replace('# C001—C151 实际阅读覆盖：含C043/C066正面机制原件回执','# C001—C151 实际阅读覆盖：含三组有界历史筛查')
m=m.replace('截至2026-10-21 15:47 UTC','截至2026-10-21 16:06 UTC').replace('**36个编号中的至少一个具体模块**','**54个编号中的至少一个具体模块**').replace('**28个编号**有助手','**31个编号**有助手').replace('**115个编号**尚不能','**97个编号**尚不能').replace('“36轮已全部理解”或“115轮从未读过”','“54轮已全部理解”或“97轮从未读过”')
for a,b in [('有具体模块阅读证据 | 31 | 36','有具体模块阅读证据 | 31 | 54'),('助手直接原证明：指定全文或指定段 | 23 | 28','助手直接原证明：指定全文或指定段 | 23 | 31'),('main已读摘要/完整机制卡 | 29 | 34','main已读摘要/完整机制卡 | 29 | 52'),('实际原review/response已读：含指定段 | 21 | 26','实际原review/response已读：含指定段 | 21 | 29'),('只确认报告转述接受 | 2 | 2','只确认报告转述接受 | 2 | 14'),('未确认原review正文：含sidecar/report-only | 130 | 125','未确认原review正文：含sidecar/report-only | 130 | 122'),('未确认具体模块阅读 | 120 | 115','未确认具体模块阅读 | 120 | 97'),('互斥原审状态not_checked（不含sidecar/report-only） | 124 | 119','互斥原审状态not_checked（不含sidecar/report-only） | 124 | 101')]:m=m.replace(a,b)
m=m.replace('| 仅确认后继packet依赖审查，原C原审仍未知 | 0 | 1 |','| 仅确认后继packet依赖审查，原C原审仍未知 | 0 | 1 |\n| 仅RESULT报告限定非接受审查，原正文未读 | 0 | 2 |\n| 仅RESULT明确原独立审查与fresh均0 | 0 | 1 |')
for n in oid_values:
 c=f'C{n:03d}';x=rows[c];helpers='；'.join(h['reader']+'：'+h['detail'] for h in x['helper_reading'])
 cells=[c,x['source_identity']['module'],x['main_reading']['detail'],helpers,x['original_review']['detail'],x['current_use'],x['still_unread_or_unknown'],'['+x['evidence'][-1]['key']+']']
 line='| '+' | '.join(str(z).replace('|','\\|').replace('\n',' ') for z in cells)+' |'
 m='\n'.join(line if y.startswith('| '+c+' |') else y for y in m.splitlines())+'\n'
m+='\n16:06正式增补三组已完成screen：18份原RESULT由sub58/sub56/sub57分别全文读，唯一深入模块为C046 phase035(P88–233)、C070 REQ1(core1–214)、C103 submission02(数学正文1–418)，原审阅读范围见各行。main全文读3张卡，本人原件计数不变。当前54/31/29/97；原review正文未知补集122=4 sidecar+14 reported acceptance+101 not_checked+2 reported limited reviews+1 reported no review。旧15:34/15:47叙述保留历史时点。新阅读不等于整轮理解，不更改数学有效性。\n'
for key,reader,path,nums in groups:m+='\n['+key+']: '+str(r/path)+'\n'
assert len(re.findall(r'^\| C\d{3} \|',m,re.M))==151
assert [x['continuation'] for x in j['rows']]==[f'C{i:03d}' for i in range(1,152)]
for path,body in [(p,json.dumps(j,ensure_ascii=False,indent=2)+'\n'),(r/'C001_C151_READ_COVERAGE.md',m)]:
 t=path.with_suffix(path.suffix+'.tmp');t.write_text(body);t.replace(path)
print('18 rows updated; 54 module IDs,31 helper original-P,29 actual-review,97 unknown;151 unique rows;0 validity reclassifications.')
