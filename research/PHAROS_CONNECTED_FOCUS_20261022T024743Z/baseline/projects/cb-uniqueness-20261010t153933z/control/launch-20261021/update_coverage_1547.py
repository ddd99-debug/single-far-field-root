"""Administrative reading-record update only; no mathematical computation."""
import json, re, hashlib
from pathlib import Path

r = Path.cwd()
p = r / 'C001_C151_READ_COVERAGE.json'
j = json.loads(p.read_text())
assert j['assembled_at_utc'] == '2026-10-21 15:34 UTC'
old_rows = json.loads(json.dumps(j['rows']))
rows = {x['continuation']: x for x in j['rows']}
fixed = '5afeef3da02a27edf671e3b35f90083fd504ec03'
base = 'research/SPRINT-10D-20260905/A01/independent_relay_001/'
cards = {
 'C43CARD': 'control/launch-20261021/C043_PLANE_DISTANCE_SOURCE_BUDGET.md',
 'C66CARD': 'control/launch-20261021/C066_FULL_FIELD_TRANSPORT_INTERFACE.md',
}
for key, path in cards.items():
 j['evidence_catalog'][key] = {'path': path, 'sha256': hashlib.sha256((r/path).read_bytes()).hexdigest(), 'scope': 'main已全文读卡；原件实际阅读归属卡内署名助手，不能转授给main。'}

x = rows['C043']; ref = {'key':'C43CARD','locator':'全文及精确阅读ledger','purpose':'reading_record'}
x['source_identity'].update(status='identified_read_module', module='phase031最终A–C全部S/P及原审；phase032仅S/RESULT', identity_note='原phase031已读不等于整C043；phase032证明及ATTACK未读。')
for name, sha in [('S.md','e71f20396b473af76e3746a56731432ee69bf923d782a3261ce3db7f6a795893'),('P.md','cc1ea1d57db4e4084991b2a22a4d719a35e466b7d20b68ad7fed699bec4bb9f5')]:
 x['source_identity']['sources'].append({'commit':fixed,'path':base+'continuation_043/phase031/native_phase_031/'+name,'sha256':sha,'hash_basis':'原BIND所载；助手直接比较req1语义字符串与S/P相同，未冒称本次重算hash'})
x['main_reading']['detail'] += ' 15:46 main全文读C43CARD，新增信用仅机制卡；本人原S/P/review未读。'
x['main_reading']['evidence'].append(ref)
x['helper_reading'].append({'reader':'sub55','level':'original_statement_and_proof_full_named_module','detail':'phase031最终S(A–C)及P全部180行，含F/§§1–7/重复S；原RESULT、ACCEPT/AUDIT/REPAIR/FAIL/NEXT_ACTION/DEPS/BIND及执行绑定全文。phase032仅S/RESULT。','evidence':[ref]})
x['original_review'] = {'status':'actual_review_read_full_named_scope','readers':['sub55'],'detail':'原req1两个输入与最终S/P逐字相同；resp1两个实际返回表示、run20260917T140050Z_e71f20396b47 RESULT22节、verification及公开statement_checks全部25条/reference_checks/failed_checks全文；correct/0/0。包外ATTACK不继承，未读phase032原审。','evidence':[ref]}
x['current_use'] = '容量无关的实际未重归一u_A到系数一p距离下界；完整容量恢复/resolvent上界、远部收拢任意竞争者、真包含换锚已证明小容量参考类对全部合法竞争者唯一。N/X缺同一原场的独立相反预算；P/filter近似不代付。'
x['still_unread_or_unknown'] = 'main原数学S/P/review未知；phase032 P/原审、ATTACK、整轮其它结果未确认。原审者论文阅读不转授给sub55；固定公开验证导出不是现役工人私有记忆。'
x['evidence'].append(ref); x['coverage_flags']['helper_direct_original_proof'] = True

x = rows['C066']; ref66 = {'key':'C66CARD','locator':'全文及精确阅读分工','purpose':'reading_record'}
x['source_identity'].update(status='identified_read_module',module='phase060最终完整S/P334行含phase059附录；实际req1/resp1及绑定',identity_note='全模块阅读不等于整C066；内嵌phase059不在未核C身份时新算C065。')
for name,sha in [('SUBMITTED_STATEMENT.md','8ad7d8e23d44a689f4297295645b861b13283936a6a02cc04061cf8b540c4b95'),('SUBMITTED_PROOF.md','8606d66fbbb09d287c09faa6f762a3c05425f1dda40545d90a452a792eb811f7')]:
 x['source_identity']['sources'].append({'commit':fixed,'path':base+'continuation_066/phase060/'+name,'sha256':sha,'hash_basis':'sub56本轮实际绑定，main读卡确认其报告'})
x['main_reading']['detail'] += ' 15:38已全文读C66CARD，恢复后15:44重读；新增信用仅机制卡，main未亲读原S/P/review。'
x['main_reading']['evidence'].append(ref66)
x['helper_reading'].append({'reader':'sub56','level':'original_statement_and_proof_full_named_module','detail':'phase060 S全文/P全部334行含完整phase059 S/P/F；req1/resp1实际语义内容及ERRATA/ACCEPT/调用/输入返回绑定等全文。','evidence':[ref66]})
x['original_review'] = {'status':'actual_review_read_full_named_scope','readers':['sub56'],'detail':'resp1_structured和RETURNED_REPORT全文、resp1外层及text/structured相等；原fresh2026-09-19 21:37:33–21:48:42 correct/0/0。这是全部公开review summary，无另外已公开长审查可冒称阅读；S返回相同，proof无返回echo。','evidence':[ref66]}
x['current_use'] = '精确全E角向消去在实际完整外域传播；安全截面/全部实际圆弧、横向PDE、轴正则和完整Cauchy相合后合法抵消单偏轴球源，再识别U_A并扫出开零集。含轴向/全重数，指定旋转A/B加分离球，非当前CB材料类。一般X有限维性不提供该物理作用与全分支匹配。'
x['still_unread_or_unknown'] = 'main原S/P/review未知，整轮全部成果未确认；phase059同字附录已读但未另补原C身份。无新论文全文或原证书执行。'
x['evidence'].append(ref66); x['coverage_flags']['helper_direct_original_proof'] = True

x = rows['C136']
x['helper_reading'].append({'reader':'sub56','level':'original_statement_full_and_proof_selected_sections','detail':'固定57502bb80d840f137bd51ef540066b5e5cbd50a4 candidate_001 STATEMENT_PACKET_001全文；P30–222(§§3–7A)、225–265内嵌陈述；F/§§1–2及实际response未重读，不扩原接受到后加§§8A–D。','evidence':[ref66]})
x['evidence'].append(ref66)
x['current_use'] += ' 原§7A还可在实际场直接传播完整annihilator，容许任意分离共同外材料；无连续旋转不等于无已证高阶算子实例。'

preds = {
 'ids_with_helper_direct_original_proof_reading': lambda x:x['coverage_flags']['helper_direct_original_proof'],
 'ids_with_actual_original_review_read_full_or_partial': lambda x:x['original_review']['status'].startswith('actual_review_read'),
 'ids_with_reported_acceptance_only': lambda x:x['original_review']['status']=='reported_acceptance_only',
 'ids_with_no_confirmed_original_review_read': lambda x:not x['original_review']['status'].startswith('actual_review_read'),
}
for key,pred in preds.items():
 ids = [x['continuation'] for x in j['rows'] if pred(x)]
 j['count_rows'][key]=ids; j['counts'][key]=len(ids)
assert [x['continuation'] for x in j['rows']] == [f'C{i:03d}' for i in range(1,152)]
assert [x['continuation'] for x,y in zip(j['rows'],old_rows) if x!=y] == ['C043','C066','C136']
assert [j['counts'][k] for k in ['ids_with_specific_module_read_record','ids_with_helper_direct_original_proof_reading','ids_with_actual_original_review_read_full_or_partial','ids_without_specific_module_read_record']] == [36,28,26,115]
for key, ids in j['count_rows'].items(): assert len(ids)==j['counts'][key],key
j['assembled_at_utc']='2026-10-21 15:47 UTC'
j['evidence_cutoff_note'] += '；15:47纳入main已全文读的C043/C066完整机制卡，原证明/原审归属sub55/sub56，另补C136原§§3–7A读者。'
j['ongoing_not_credited']=['既有sub58 C045–C050、sub56 C067–C072、sub57 C098–C103有界screen尚未交付，不预支覆盖。']
j['scope']['method'] += '；15:47仅改C043/C066/C136三行与派生计数，main未新读这些原证明。'
j['main_publication_provenance']['update_1547']={'cards':cards,'changed_ids':['C043','C066','C136'],'no_new_mathematical_gate':True}
m=(r/'C001_C151_READ_COVERAGE.md').read_text()
m=m.replace('# C001—C151 实际阅读覆盖：三份完成回执增补','# C001—C151 实际阅读覆盖：含C043/C066正面机制原件回执')
m=m.replace('C066原证明正在补读，尚不计入证明数。','15:47已纳入C043/C066完整承重模块与实际原审回执；main只增读机制卡，原件读者分别sub55/sub56。')
m=m.replace('截至2026-10-21 15:34 UTC','截至2026-10-21 15:47 UTC').replace('**26个编号**有助手','**28个编号**有助手')
for a,b in [('助手直接原证明：指定全文或指定段 | 23 | 26','助手直接原证明：指定全文或指定段 | 23 | 28'),('实际原review/response已读：含指定段 | 21 | 24','实际原review/response已读：含指定段 | 21 | 26'),('只确认报告转述接受 | 2 | 4','只确认报告转述接受 | 2 | 2'),('未确认原review正文：含sidecar/report-only | 130 | 127','未确认原review正文：含sidecar/report-only | 130 | 125')]:m=m.replace(a,b)
for c in ['C043','C066','C136']:
 x=rows[c]
 helpers='；'.join(h['reader']+'：'+h['detail'] for h in x['helper_reading'])
 cells=[c,x['source_identity']['module'],x['main_reading']['detail'],helpers,x['original_review']['detail'],x['current_use'],x['still_unread_or_unknown'],'[C43CARD]' if c=='C043' else '[C66CARD]']
 line='| '+' | '.join(str(z).replace('|','\\|').replace('\n',' ') for z in cells)+' |'
 m='\n'.join(line if y.startswith('| '+c+' |') else y for y in m.splitlines())+'\n'
m+='\n15:47增补：C043 phase031与C066 phase060原P/原审完成，派生计数36/28/26/115；原审正文未知补集125，其中4个sidecar、2个报告转述、119个not_checked。上文15:34及更早数字保留其历史时点。main仍未亲读这两份原P；C136只新增指定原段的sub56读者，不增ID数；不对内嵌phase059猜测C065信用。\n'
for key,path in cards.items():m+='\n['+key+']: '+str(r/path)+'\n'
assert len(re.findall(r'^\| C\d{3} \|',m,re.M))==151
for path,body in [(p,json.dumps(j,ensure_ascii=False,indent=2)+'\n'),(r/'C001_C151_READ_COVERAGE.md',m)]:
 temp=path.with_suffix(path.suffix+'.tmp');temp.write_text(body);temp.replace(path)
print('Updated C043/C066/C136 only; counts 36/28/26/115; 151 unique rows; no validity reclassification.')
