"""Administrative merge of completed, personally read source-reading receipts."""
from pathlib import Path
from datetime import datetime,timezone
import ast,copy,hashlib,json,re
r=Path.cwd(); now=datetime.now(timezone.utc).isoformat()
jp=r/'C001_C151_READ_COVERAGE.json';mp=r/'C001_C151_READ_COVERAGE.md'
base=json.loads(jp.read_text()); out=copy.deepcopy(base);rows={x['continuation']:x for x in out['rows']}
folder=r/'control/launch-20261021/coverage_delta_2140';folder.mkdir(exist_ok=True)
for p in [jp,mp]:(folder/('BASE_'+p.name)).write_bytes(p.read_bytes())
sources={
'PROLATE_FINAL2140':'control/launch-20261021/N_PROLATE_FULL_FIBER_WHOLE_INDEPENDENT_REVIEW.md',
'PROLATE_DELTA2140':'control/launch-20261021/N_PROLATE_FULL_REVIEW_READER_DELTA.json',
'C_MULTIPHASE2140':'control/launch-20261021/C_X_ACTUAL_MULTIMODE_SEED_REUSE.md',
'C_REFLECT2140':'control/launch-20261021/C_X_REFLECTION_PAIR_CONSTRUCTION_SCREEN.md',
'N24_REPORT2140':'worker_report/stage11n/20261021T212452Z.md',
'N24_SCOPE2140':'workers/stage11n/results/launch-20261021/C_FINITE_CURVATURE_TOROIDAL_SEED/SOURCE_SCOPE.md',
'R2B25_REPORT2140':'worker_report/stage11r2b/20261021T212424Z.md',
'B15_REPORT2140':'worker_report/stage11b/20261021T211800Z.md'}
for k,v in sources.items():
 out['evidence_catalog'][k]={'path':v,'sha256':hashlib.sha256((r/v).read_bytes()).hexdigest(),'scope':'完成回执；main已读所引完整卡/报告；N24_SCOPE仅1–90行个人读。原件信用只归回执署名reader，不归main。'}
def ev(k,loc='完成卡的精确来源/个人阅读账本'):
 return {'key':k,'locator':loc,'purpose':'completed_actor_reading_receipt'}
changed=set(); notes={}
def add(c,reader,detail,key,worker=False,review=False,scope=None):
 row=rows[c]; changed.add(c)
 record={'reader':reader,'level':'original_statement_and_proof_named_scope','detail':detail,'evidence':[ev(key)]}
 if scope:record['source_scope']=scope
 row.setdefault('worker_reading' if worker else 'helper_reading',[]).append(record)
 row['coverage_flags']['specific_module_read_record']=True
 if not worker:row['coverage_flags']['helper_direct_original_proof']=True
 row['main_reading']['summary']='confirmed_mechanism_or_result_summary'
 row['main_reading']['detail']+='；2140 main读完成卡/报告，只增加摘要信用；新增原件读取属'+reader+'，不转授main。'
 row['main_reading']['evidence'].append(ev(key,'main完整卡/报告阅读；非历史原件'))
 row['evidence'].append(ev(key)); row.setdefault('prior_unread_or_unknown_2140',row['still_unread_or_unknown'])
 row['still_unread_or_unknown']+=' 本次2140增补仅限新增reader条目；已确认段不再未知，其余/整C覆盖未知。'
 if review:
  row.setdefault('prior_original_review_2140',copy.deepcopy(row['original_review']))
  old=row['original_review']; readers=old.get('readers',[])
  if reader not in readers:readers.append(reader)
  if not old['status'].startswith('actual_review_read_'):
   old['status']='actual_review_read_full_named_scope';old['detail']='旧只读摘要/转述的状态保存在prior_original_review_2140；新增实际原审范围严格按本次完成回执。'
  old['readers']=readers;old['detail']+='；2140 '+reader+'已读该指定模块实际原review/response，范围见'+key+'；不转为整C原审覆盖。';old.setdefault('evidence',[]).append(ev(key))
 notes.setdefault(c,[]).append((reader,detail,key,worker,review))

delta=json.loads((r/sources['PROLATE_DELTA2140']).read_text())
for x in delta['C']:
 c=x['id'];s=x['sub55'];detail='；'.join(k+': '+str(v) for k,v in s.items())
 add(c,'sub55',detail,'PROLATE_FINAL2140',review=True,scope=x['source'])
 add(c,'stage11a', 'a24公开作者阅读回执：'+json.dumps(x['stage11a_a24'],ensure_ascii=False), 'PROLATE_DELTA2140',worker=True,review=True,scope=x['source'])
 rows[c]['current_use']+='；2140 prolate最终整合原source用途：'+x['use']+'；新整包尚在单gate，旧源原审有效性不变。'

add('C049','sub57','最终req2 S2全29行；P2仅27–117、339–378；原完整RESULT53行/actualcorrect0/0 report/ACCEPT/BIND、请求S/P与返回statement逐字核对。未读P2其它段、独立子审/长日志。','C_MULTIPHASE2140',review=True,scope={'commit':'5afeef3da02a27edf671e3b35f90083fd504ec03','path':'research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_049/phase039/native_phase_039/','S_sha256':'0fcd193400483507c982a4f8fbef1f279efea37a0c1dea892799decbd2682d3a','P_sha256':'458868be5711cc99df68bcf837ff954ff784116fd44eb2bdf6d3c0b4964f26d7'})
add('C050','sub57','最终req2 S2全32行/P2全312行，A–D/F/算术文本/E；只读代码不运行。RESULT30行、actualcorrect0/0完整report/ACCEPT/BIND；请求S/P与返回statement逐字核对。未读NONAFFINE及未列原件。','C_MULTIPHASE2140',review=True,scope={'commit':'5afeef3da02a27edf671e3b35f90083fd504ec03','path':'research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_050/phase040/native_phase_040/','S_sha256':'2ea35fab932a57b9a103aa8477c8d84ac7443f20122d8e115c9d890dbec64998','P_sha256':'4c4d304375834803e432d9c0e8a40a09fa17a2242dc1246c6492c5be016944b3'})
rows['C049']['current_use']+='；C侧复用实际原p共振/完整响应及固定非圆目标排除；不以旧材料admissible充CB。'
rows['C050']['current_use']+='；C侧完整真实Schur/辐射Gram/两相是已解输入；三模态偶极共零不供完整X双墙，C1原p腔source探针定向复用；新probe未预记阅读。'
add('C097','sub57','topology_T002最终S全文；P103–131、156–276(R2–R4/五阶jet推论)；ACTUAL_RETURN/ACCEPTANCE_BINDING全文，actual2026-10-02T10:35:53Z correct0/0；未读其余D0/后附Cauchy/证书，未运行。未提交unshifted S全文，不继承最终verdict。','C_REFLECT2140',review=True)
add('C125','sub57','CB_NEXT_03/topology_T030/authors/C/005_B001_ACTUAL_SOURCE_REFLECTION_OBSTRUCTION.md全文；明确AUTHOR_RESEARCH，未原件重读B001几何依赖，不称此模块已审。','C_REFLECT2140',review=False)
add('C081','stage11n','原RESULT全60行、phase075/tasks/C4 RESULT68/P126/FAILED_ATTEMPTS16/EXACT_NEXT_TEST19及root ROOT_FINAL_SCOPE_REVIEW25行全读。C4是未审one-obstacle数值/局部模型诊断，未读/运行数值对象；原A–C接受不转授C4。','N24_REPORT2140',worker=True,review=False,scope={'commit':'5afeef3da02a27edf671e3b35f90083fd504ec03','path':'research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_081/phase075/tasks/C4/'})
rows['C081']['source_identity']['module']='C081 phase075 C4指定作者探索；原root总结；旧索引身份现按n24精确来源确认'
rows['C081']['source_identity']['identity_note']+='；2140 main只读n24完整报告及SOURCE_SCOPE1–90；worker原文件路径/版本如新scope，非main亲读。'
rows['C081']['current_use']='C finite-torus probe去重；旧normal-winding与azimuthal局部模型未获原p/wholewall证书，未重跑；后继C3候选恢复尚在途、不预记。'
rows['C081']['original_review']['status']='reported_no_original_review'
rows['C081']['original_review']['readers']=['stage11n']
rows['C081']['original_review']['detail']='C4无原accepting review；worker读ROOT_FINAL_SCOPE_REVIEW全文只确认A–C接受范围，不能计为C4实际数学原审。其它C081原审本次未知。'
rows['C081']['still_unread_or_unknown']='main/helper原件未读；仅worker指定C4作者P全读，未读数值/证书且未复算；C081 A–C完整原P/实际接受审查和其它模块仍未知。C4没有原接受身份，未改变历史有效性分类。'
add('C103','stage11n','submission02 P204–236完整Lemma4；R1/REPORT95–155指定实际非作者原审段，用parity-source机制，不读全部球谱/程序。','N24_REPORT2140',worker=True,review=True)
add('C054','stage11b','b15报告明确完整固定C054 P和实际原审全文读自bound saved originals；未新Git提取，精确旧模块身份继承Xgate SOURCES/原manifest。','B15_REPORT2140',worker=True,review=True)
add('C043','stage11r2b','round25完整phase032 S/P/实际独立RESULT/verdict/referencecheck及23statementchecks；run20260917T144309Z_bab5151a406b correct0/0。与phase031(B)分开记，不将其Mosco前件放松。','R2B25_REPORT2140',worker=True,review=True)
add('C142','stage11r2b','round25原数学S、Lemma5.1(5.2)–(5.3)实际continuation、全domainrecord、指定focalcoordinate/endpoint段及actualacceptance/response；run20261015T174455Z_bf98fee39a42 correct0/0。未找到non-H1证书，不称全P读。','R2B25_REPORT2140',worker=True,review=True)

# Reuse only the pure count functions from the prior checked merge; do not execute its script.
src=(r/'control/launch-20261021/coverage_delta_c140_final59/stage_delta.py').read_text();tree=ast.parse(src)
funcs=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['count_sets','supplemental']]
env={'BASE':base};exec(compile(ast.Module(body=funcs,type_ignores=[]),'<administrative-count-functions>','exec'),env)
bs=env['count_sets'](base['rows']);assert {k:len(v) for k,v in bs.items()}==base['counts']
ns=env['count_sets'](out['rows']);out['count_rows']=ns;out['counts']={k:len(v) for k,v in ns.items()}
supp=env['supplemental'](out['rows']);out['supplementary_reader_counts_2140']=supp
out['author']='main; exact completed actor receipts, no original-prose reading credit transferred'
out['status']='MAIN_ADOPTED_2140_COMPLETED_READER_DELTA; no mathematical reclassification'
out['assembled_at_utc']=now;out['evidence_cutoff_note']+='；2140仅已完成并main读卡/报告的prolate最终、C049/50、reflection、n24/r2b25/b15回执；n25/r2b26/sub56/57/58新任务不预记。'
out['main_adoption_2140']={'at_utc':now,'affected_ids':sorted(changed),'base_hashes':{p.name:hashlib.sha256((folder/('BASE_'+p.name)).read_bytes()).hexdigest() for p in [jp,mp]},'input_paths':sources,'main_original_credit_added':False,'wholeC_understanding_added':False,'validity_reclassification':False,'actor_or_goal_or_gate_created':False,'scope':'按指定模块/具体行段补覆盖，不重新审数学。'}
out['ongoing_not_credited']=['n25共振腔、r2b26oblate证书、sub56有限反射体、sub57新seed综合、sub58新X历史卡尚未完成；本增补一律不预记。','main只获完成卡/报告摘要信用，不继承任何helper/worker的原件阅读。','未列C模块仍未知；任何整C理解覆盖仍0；旧来源信用不因未登记降低。']
assert len(out['rows'])==151 and len(set(x['continuation'] for x in out['rows']))==151
for before,after in zip(base['rows'],out['rows']):
 for field in ['original_statement','original_load_bearing_proof','original_erratum']:
  assert before['main_reading'][field]==after['main_reading'][field]
 assert not after['coverage_flags']['whole_continuation_understanding_confirmed']
 assert not after['mathematical_result_reclassified']

md=mp.read_text();lines=md.splitlines();nc=out['counts']
labels={
'有具体模块阅读证据':'ids_with_specific_module_read_record','助手直接原证明：指定全文或指定段':'ids_with_helper_direct_original_proof_reading','main已读摘要/完整机制卡':'ids_with_main_confirmed_summary_reading','实际原review/response已读：含指定段':'ids_with_actual_original_review_read_full_or_partial','只确认报告转述接受':'ids_with_reported_acceptance_only','未确认原review正文：含sidecar/report-only':'ids_with_no_confirmed_original_review_read','未确认具体模块阅读':'ids_without_specific_module_read_record','互斥原审状态not_checked（不含sidecar/report-only）':'ids_with_review_status_not_checked_in_audited_records','仅RESULT明确原独立审查与fresh均0':'ids_with_reported_no_original_review'}
updated_md_rows=set()
for i,line in enumerate(lines):
 if line.startswith('**不能说 C001'):
  lines[i]=f"**不能说 C001—C151 的全部结果都已了解。** 当前逐151行重算：具体模块{nc['ids_with_specific_module_read_record']}、助手原证明指定范围{nc['ids_with_helper_direct_original_proof_reading']}、实际原审正文{nc['ids_with_actual_original_review_read_full_or_partial']}、未知{nc['ids_without_specific_module_read_record']}；main原承重证明仍1个指定模块，整C完备理解确认0。任一reader原proof/criterion并集{supp['any_reader_direct_original_proof_or_criterion']['count']}，工人{supp['worker_direct_original_proof_or_criterion']['count']}。这些均不是完整C轮数。"
 for label,key in labels.items():
  if line.startswith('| '+label+' |'):
   cells=line.split('|');cells[-2]=' '+str(nc[key])+' ';lines[i]='|'.join(cells)
 m=re.match(r'^\| (C\d{3}) \|',line)
 if m and m[1] in changed:
  c=m[1];cells=line.split(' | ')
  if len(cells)!=8:continue
  updated_md_rows.add(c)
  cells[2]+='；2140 main全读新增卡/报告，非原件'
  helpers=[x[0]+': '+x[1] for x in notes[c] if not x[3]]; workers=[x[0]+': '+x[1] for x in notes[c] if x[3]]
  if c=='C081':cells[1]='phase075 C4指定作者探索，原RESULT及准确来源由n24恢复';cells[3]='helper原件未知；worker stage11n全读C4 P126/RESULT/FAILED/EXACT_NEXT/root scope';cells[4]='C4无原acceptingreview；root scope不转授A–C verdict';cells[5]=rows[c]['current_use'];cells[6]=rows[c]['still_unread_or_unknown']
  else:
   if helpers:cells[3]+='；2140 '+ '；'.join(helpers)
   if workers:cells[3]+='；worker另记：'+'；'.join(workers)
   if any(x[4] for x in notes[c]):cells[4]+='；2140实际原审新增读取按新回执指定模块（旧only-summary为历史，不覆盖新记录）'
   cells[6]+='；2140已补指定段，未列范围继续未知；完整细目JSON'
  cells[7]=cells[7].rstrip(' |')+'；'+','.join('['+x[2]+']' for x in notes[c])+' |';lines[i]=' | '.join(cells)
assert changed<=updated_md_rows,changed-updated_md_rows
banner=f'''# C001—C151 实际阅读覆盖：2140完成回执已由main采用

本次更新于{now}，仅合入已完成并由main读过的具体回执：prolate最终整合所用6个C模块、C049/C050实际源卡、反射卡的C097/C125、n24的C081/C103、r2b25与b15精确原件阅读。main没有新原proof阅读；当前证明/助手在途工作不预记。以下旧暂存/采用措辞属于沿革，当前计数及151行已按本次JSON派生。C081新的是指定未审作者C4模块，不是将原A–C接受转授它。

'''
md=banner+'\n'.join(lines[1:])+'\n\n## 2140新增证据键（实际读者按逐C行）\n\n'+'\n'.join(f'- [{k}]: `{v}`' for k,v in sources.items())+'\n'
(folder/'COUNTS_AND_CHECKS.json').write_text(json.dumps({'before':base['counts'],'after':nc,'after_supplement':supp,'affected_ids':sorted(changed),'all151_unique':True,'main_original_fields_unchanged':True,'no_wholeC_or_validity_change':True,'at_utc':now},ensure_ascii=False,indent=2)+'\n')
# Both outputs are prepared before replacing the main-owned pair.
(folder/'C001_C151_READ_COVERAGE.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');(folder/'C001_C151_READ_COVERAGE.md').write_text(md)
jp.write_bytes((folder/'C001_C151_READ_COVERAGE.json').read_bytes());mp.write_bytes((folder/'C001_C151_READ_COVERAGE.md').read_bytes())
print(json.dumps({'counts':nc,'supplement':supp,'changed':sorted(changed)},ensure_ascii=False))
