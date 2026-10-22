"""Administrative records only: actual native handoffs and completed reader receipts."""
from pathlib import Path
from datetime import datetime, timezone
import json, copy, hashlib, ast, re

r=Path.cwd(); now=datetime.now(timezone.utc).isoformat()
archive=r/'control/launch-20261021/coverage_delta_2238'; archive.mkdir(exist_ok=True)
names=['ROUTES.md','expert_guidance/GUIDANCE.md','HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md']
c3='| C3 | sub57，PID1155277 | 有限正宽、含双传播相位的连接体原题构造；先核完整旧neck/C100–102源，目标actual整壁根 | 22:34:23UTC原生新TASK生效；有限点源任务自然结束/main全文卡与来源账本已读，无新seed |'
u3='| U3 | sub58，PID1160340 | 全暴露交圈的曲壁延拓/monodromy能否给独立原源限制；完整域与hidden保留 | 22:36:55UTC新原生TASK生效；C078–80完整机制卡/reader附录main已读，不重复formal行或sphere扫描 |'
for name in names:
 p=r/name; text=p.read_text(); lines=text.splitlines(); done=set()
 for i,line in enumerate(lines):
  for side,new in [('C3',c3),('U3',u3)]:
   if side not in done and line.startswith('| '+side+' |'):
    lines[i]=new;done.add(side)
 assert done=={'C3','U3'}
 text='\n'.join(lines)+'\n'
 text=text.replace('当前22:26:39UTC核实六份研究','当前22:37UTC核实六份研究',1)
 text=text.replace('C3另找globalexactseed。','C3有限源无新seed，已转有限正宽连接体；其两个子类排除仅advice。',1)
 p.write_text(text)
note='''
## 22:37UTC自然交接：实际3C＋3U继续

C3旧有限点源助手自然结束，main全文读卡/来源账本后，22:34:23UTC（香港06:34:23）启动sub57 PID1155277：有限正宽、双传播相位连接体的原题完整构造接口。旧单中心/横向双单极排除未验，未推到一般多中心；无新原题seed。不同于n27小孔真实调谐及sub56完整leading外壁。新计划untested，不以派工计数学进展。GM790b14db3fa12651。

U3旧C078–80定向恢复自然结束，main全机制卡和精确reader附录已读；其完整原物理收缩/路径改善/出射表示保留高可信原审范围，尚无generalX新输入。22:36:55UTC（香港06:36:55）sub58 PID1160340转全暴露交圈的曲壁延拓/monodromy与独立原源约束，先核实际物理域/原文献，不再抄写形式递推。GM16174f7628ab02b7。

其余C1=n27、C2=sub56、U1=r2b27、U2=sub55保持有价值在途。当前六研究、main一、0在途gate，总7；未启动审核容量保留完整对象与独立审读完成。首C启动04:35:13香港、首次3C3U04:38:10的事实不变。下一control22:45:31UTC/macro02:15:31UTC原锚不变，持续Goal不结束。
'''
for name in ['ROUTES.md','HALF_ORIGINAL_COUNTEREXAMPLES_ACK_20261022.md']:
 with (r/name).open('a') as f:f.write(note)
p=r/'control/launch-20261021/HALF_SPLIT_CURRENT_STATE.json'; state=json.loads(p.read_text())
state['observed_at_utc']=now
state['C'][2]={'role':'sub57','pid':1155277,'start_utc':'2026-10-21T22:34:23Z','task':'helper_c_propagating_neck_original_construction.md','previous_task':'helper_c_finite_outgoing_two_wall_seed.md','previous_task_naturally_completed':True,'main_read_whole_return':True}
state['U'][2]={'role':'sub58','pid':1160340,'start_utc':'2026-10-21T22:36:55Z','task':'helper_u_x_global_continuation_source_screen.md','previous_task_naturally_completed':True,'main_read_whole_return':True}
state['actual_research']=6;p.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')

jp=r/'C001_C151_READ_COVERAGE.json';mp=r/'C001_C151_READ_COVERAGE.md'
for p in [jp,mp]:(archive/('BASE_'+p.name)).write_bytes(p.read_bytes())
base=json.loads(jp.read_text());out=copy.deepcopy(base);rows={q['continuation']:q for q in out['rows']}
key='X_C078_C080_2238'; card='control/launch-20261021/U_X_C078_C080_POSITIVE_INPUT_SCREEN.md'; appendix='control/launch-20261021/U_X_C078_C080_READER_APPENDIX.md'
ev={'key':key,'locator':'complete mechanism card and exact reader appendix','purpose':'completed_actor_reading_receipt'}
out['evidence_catalog'][key]={'path':appendix,'sha256':hashlib.sha256((r/appendix).read_bytes()).hexdigest(),'mechanism_card':card,'scope':'main全卡/附录，仅sub58原S/P/actualreview范围；不重证、不转个人信用。'}
details={
 'C078':('phase072 REQ1 A–D及REQ2 E1–E2','RESULT1–54/SCOPE1–15/ARCHIVE1–9全，REQ1 S1–56/REQ2 S1–18全；REQ2 P1–268全文含E及完整嵌入A–D，SHA256 c75883d47037bf9ed5f887d623a722c510acf5bbb1618e0061527c97501f3705，S/P与actualrequest字段逐字绑定；两actualreturn/binding完整读。','完整原入射强迫、incident-subtracted全角紧性、真实核方向解析紧化；TOTAL字符非零不转双响应差，不付例外X独立源排除。'),
 'C079':('phase073最终REQ3 A–E','RESULT1–28/SCOPE1–25/ARCHIVE1–7全，最终REQ3 S1–87全文、实际REQ3 return/binding全；P/代码/证书未读。原REQ1/2拒绝仅最终记录，不称本人原拒绝全文。','保留原完整响应1/4收缩、protected-similarity正下界、图控制阈值、分离闭包导数排除；非全部X，分离前件不适用原相交对。'),
 'C080':('phase074 REQ2 A–D及REQ4 E1–E3/F','RESULT1–38/SCOPE1–15/ARCHIVE1–7全，REQ2 S1–45/REQ4 S1–30全；两actualreturn/binding全。P/证书/程序未读未运行；REQ1/3拒绝仅最终记录。','保留两不同有限响应改善路径、完整角尾/误差与指定全路径正下界；不能拼为迭代或推任意CB源限制。')
}
for c,(module,detail,use) in details.items():
 q=rows[c];assert not q['coverage_flags']['specific_module_read_record']
 q['source_identity'].update({'status':'exact_named_module_reader_receipt','module':module,'identity_note':'sub58固定5afeef3da02a27edf671e3b35f90083fd504ec03，精确路径/Gitblob/SHA见26项manifest；不宣称整C读取。'})
 q['main_reading']['summary']='confirmed_mechanism_or_result_summary';q['main_reading']['detail']='main全文读完成机制卡及来源附录，未新增原S/P/原review本人读取。';q['main_reading']['evidence'].append(ev)
 q['helper_reading'].append({'reader':'sub58','level':'original_statement_and_proof_named_scope' if c=='C078' else 'original_statement_and_actual_review_only','detail':detail,'evidence':[ev]})
 q['original_review']={'status':'actual_review_read_partial_continuation','readers':['sub58'],'detail':'指定最终actualreturn与RETURN_BINDING完整读，correct/空errors/gaps；S echo逐字cmp；仅C078REQ2另核request S/P，不冒称其余原P或私有审查过程。','evidence':[ev]}
 q['prior_unread_or_unknown_2238']=q['still_unread_or_unknown'];q['current_use']=use
 q['still_unread_or_unknown']='main原件、该C未列模块及整轮理解未知；'+('REQ2指定完整P已读，作者后续REAL_CONTROL_RETURN_TEST未读、不继承fresh。' if c=='C078' else '原承重P/证书/代码仍未读；不能以原review概述代本人原证阅读。')
 q['coverage_flags']['specific_module_read_record']=True;q['coverage_flags']['helper_direct_original_proof']=c=='C078';q['evidence'].append(ev)
tree=ast.parse((r/'control/launch-20261021/coverage_delta_c140_final59/stage_delta.py').read_text());fns=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['count_sets','supplemental']];env={'BASE':base};exec(compile(ast.Module(body=fns,type_ignores=[]),'<admin counts>','exec'),env)
sets=env['count_sets'](out['rows']);counts={k:len(v) for k,v in sets.items()};supp=env['supplemental'](out['rows'])
assert [counts[k] for k in ['ids_with_specific_module_read_record','ids_with_helper_direct_original_proof_reading','ids_with_actual_original_review_read_full_or_partial','ids_without_specific_module_read_record']]==[63,43,42,88]
for a,b in zip(base['rows'],out['rows']):
 if a['continuation'] not in details:assert a==b
 assert a['main_reading']['original_load_bearing_proof']==b['main_reading']['original_load_bearing_proof']
out.update({'counts':counts,'count_rows':sets,'supplementary_reader_counts_2238':supp,'status':'MAIN_ADOPTED_2238_C078_C080_SCOPED_READS','assembled_at_utc':now})
out['evidence_cutoff_note']+='；2238仅合入main全读完成C078–80卡与附录，原证明只新增C078REQ2，三项actualreview；当前新任务不预记。'
lines=mp.read_text().splitlines();tree=ast.parse((r/'control/launch-20261021/adopt_coverage_2140.py').read_text());labels=next(ast.literal_eval(x.value) for x in tree.body if isinstance(x,ast.Assign) and any(isinstance(y,ast.Name) and y.id=='labels' for y in x.targets))
for i,line in enumerate(lines):
 if line.startswith('**不能说 C001'):lines[i]='**不能说 C001—C151 的全部结果都已了解。** 逐151行重算：具体模块63、助手原证明指定范围43、实际原审正文42、未知88；main原承重证明仍1个指定模块，整C完备理解0。以上均非整轮覆盖数。'
 for label,k in labels.items():
  if line.startswith('| '+label+' |'):
   cc=line.split('|');cc[-2]=' '+str(counts[k])+' ';lines[i]='|'.join(cc)
 m=re.match(r'^\| (C\d{3}) \|',line)
 if m and m[1] in details and len(line.split(' | '))==8:
  c=m[1];q=rows[c];cc=line.split(' | ');cc[1]=details[c][0];cc[2]='main仅全卡/reader附录；原件未读';cc[3]='sub58：'+details[c][1];cc[4]='sub58指定actualreturn/binding全文，原correct/0/0保留；非本次重证';cc[5]=q['current_use'];cc[6]=q['still_unread_or_unknown'];cc[7]='[X_C078_C080_2238] |';lines[i]=' | '.join(cc)
lines[0]='# C001—C151 实际阅读覆盖：2238完成C078–C080范围卡采用'
lines.insert(2,'当前口径 **63/43/42/88**：有具体模块记录/助手指定原证明/实际原审/仍未知。新增三C仅按sub58实际回执，main仅卡与附录；未读原件不变。以下旧时点计数与暂存措辞属于沿革，非当前状态。\n')
lines.append('- [X_C078_C080_2238]：`'+appendix+'`；对应完整机制卡 `'+card+'`。')
(archive/'COUNTS_AND_CHECKS.json').write_text(json.dumps({'at_utc':now,'before':base['counts'],'after':counts,'other148_unchanged':True,'main_original_proof_unchanged':True,'no_math_reclassification':True},ensure_ascii=False,indent=2)+'\n')
jp.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');mp.write_text('\n'.join(lines)+'\n')
print('Actual6 roles updated; scoped coverage63/43/42/88; main original proof unchanged.')
