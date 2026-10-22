import json
from pathlib import Path
p=Path('C001_C151_READ_COVERAGE.json');j=json.loads(p.read_text());rr={r['continuation']:r for r in j['rows']}
key='C20C29';card='control/launch-20261021/C020_C029_POSITIVE_SCOPE_INTERFACE.md'
j['evidence_catalog'][key]={'path':card,'scope':'§7精确阅读账：C020 S2/P2全部127行、S3/P3全部152行及原resp2/3绑定；C029 P5全部485行、S5及原resp5绑定，早期P仅1–115/180–228；恢复容量中断的公开已读证据，无计算重放'}
ref={'key':key,'locator':'§§2–7及精确绑定','purpose':'reading_record'}
groot='research/SPRINT-10D-20260905/A01/independent_relay_001/';commit='5afeef3da02a27edf671e3b35f90083fd504ec03'
for c,module,files,helper,review,use,unknown in [
('C020','完整源空间分类与指定全核排除：req2/req3；req1构造未通读', ['native_phase_005/S2.md','native_phase_005/P2.md','native_phase_005/S3.md','native_phase_005/P3.md'],
 'sub56：S2/P2全127行、S3/P3全152行及真实resp2/resp3/执行绑定；req1 S全文但P/F-core未通读；RESULT、DEPS及比较更正全文。',
 'resp2/resp3实际S及verification_report全文，correct/0/0；req1只据ACCEPT/DEPS定位，未通读resp1。stationary-flat jet与canonical非零plane tangent不混同。',
 '全E实际入射A+iA与全部矩判据；指定flat-patch、三维极限矩阵及外部偶极奇点全核排除。全入射条件是精确判据，不能自行变成任意CB的原p排除。',
 '六控制构造P、canonical F/core、C010/M62原证明未通读；main只读机制卡。指定radial/谱/外部奇点条件不扩成全CB。'),
('C029','最终S5/P5：非球非解析参考邻域对任意竞争体；早期条件角流分开', ['native_phase_015/S5.md','native_phase_015/P5.md','native_phase_015/resp5.json'],
 'sub56：最终S4/S5、P5全485行（含P4、整数程序与输出，只读未执行）；实际resp5/请求返回绑定全文。早期S全文、P1–115与180–228；116–179未读。Ikehata本地原文347行及page3图已读。',
 '最终resp5原完整S/report与执行绑定，correct/0/0，原审记载重放，不冒称本次执行；早期resp1完整verification_report；resp3/4只定位状态。',
 '实际全外域无零点先迫包含，再以两独立实差域场和lambda2严格界排除。已证C3近B_(4/k)的光滑非球/非解析参考类对所有合法竞争体，不限邻近对；无同数据形变外推。',
 '早期P116–179、独立S3/P3及未嵌入旧STAB/代码未全读；main只读机制卡；一般CB无零点/第二谱界未付；C043不在本次读范围。')]:
 r=rr[c];r['source_identity'].update(status='identified_read_module',module=module,sources=[{'commit':commit,'path':groot+f'continuation_{c[1:]}/'+f,'module':f} for f in files],identity_note='仅明确已读模块；整轮全部结果未确认')
 r['main_reading'].update(summary='confirmed_mechanism_or_result_summary',original_statement='unknown',original_load_bearing_proof='unknown',detail='main于15:05全文读C20C29机制/原审绑定/实际读取范围卡；不冒称本人原S/P/review通读。',evidence=[ref])
 r['helper_reading']=[{'reader':'sub56','level':'original_statement_and_proof_full_named_module','detail':helper,'evidence':[ref]}]
 r['original_review']={'status':'actual_review_read_partial_continuation','readers':['sub56'],'detail':review,'evidence':[ref]}
 r['current_use']=use;r['still_unread_or_unknown']=unknown;r['evidence'].append(ref)
 r['coverage_flags'].update(specific_module_read_record=True,helper_direct_original_proof=True,descendant_proof_only=False,main_original_proof_confirmed=False,whole_continuation_understanding_confirmed=False)
j['rows']=list(rr.values());j['assembled_at_utc']='2026-10-21 15:07 UTC';j['evidence_cutoff_note']+='；15:05 main全文读已交付C020/C029卡，新增两ID指定证明/原审范围。此前容量中断已在同home同model恢复，无重证。';j['ongoing_not_credited']=['sub55 C054与新X sourceimage审计','sub58 C087 REQ3/REQ4','sub57 C131/T036混合排除范围']
c=j['counts'];c['ids_with_specific_module_read_record']=31;c['ids_without_specific_module_read_record']=120;c['ids_with_helper_direct_original_proof_reading']=23;c['ids_with_main_confirmed_summary_reading']=29;c['ids_with_actual_original_review_read_full_or_partial']=21;c['ids_with_no_confirmed_original_review_read']=124
p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
m=Path('C001_C151_READ_COVERAGE.md');s=m.read_text()
s=s.replace('截至2026-10-21 14:54 UTC','截至2026-10-21 15:07 UTC',1).replace('**29个编号中的至少一个具体模块**','**31个编号中的至少一个具体模块**',1).replace('**21个编号**有助手','**23个编号**有助手',1).replace('**122个编号**尚不能','**120个编号**尚不能',1).replace('“29轮已全部理解”或“122轮从未读过”','“31轮已全部理解”或“120轮从未读过”',1)
for before,after in [('有具体模块阅读证据 | 29','有具体模块阅读证据 | 31'),('助手直接原证明：指定全文或指定段 | 21','助手直接原证明：指定全文或指定段 | 23'),('main已读摘要/机制卡（原先明确确认） | 27','main已读摘要/机制卡（原先明确确认） | 29'),('实际原review/response已读：含指定段 | 19','实际原review/response已读：含指定段 | 21'),('未确认具体模块阅读 | 122','未确认具体模块阅读 | 120')]:s=s.replace(before,after,1)
for c0 in ['C020','C029']:
 r=rr[c0];cells=[c0,r['source_identity']['module'],r['main_reading']['detail'],r['helper_reading'][0]['detail'],r['original_review']['detail'],r['current_use'],r['still_unread_or_unknown'],'[C20C29] §§2–7']
 line='| '+' | '.join(str(z).replace('|','\\|').replace('\n',' ') for z in cells)+' |'
 s='\n'.join(line if z.startswith('| '+c0+' |') else z for z in s.splitlines())+'\n'
s=s.replace('正在进行的C020/C029只属原停放机制的有界恢复，不预先计入本版。','C020/C029已自然交付并由main读卡，15:07版纳入；C054、C087、C131在途不预先计读。',1)
s+='\n15:07增补：C020/C029在同一助手会话容量恢复后交付。C029已证真实非球、非解析参考邻域对所有原合法竞争体；C020全源空间分类及指定全核排除按原范围恢复。此处新增阅读证据，不是新数学gate。14:54快照的29/21/19/122计数是当时状态。\n\n[C20C29]: '+str(Path.cwd()/card)+'\n'
m.write_text(s)
assert len(j['rows'])==151
assert sum(x['coverage_flags']['specific_module_read_record'] for x in j['rows'])==31
assert sum(x['coverage_flags']['helper_direct_original_proof'] for x in j['rows'])==23
print('Updated C020/C029 actual coverage: 31 module IDs,23 proof IDs,21 original-review IDs,120 unconfirmed.')
