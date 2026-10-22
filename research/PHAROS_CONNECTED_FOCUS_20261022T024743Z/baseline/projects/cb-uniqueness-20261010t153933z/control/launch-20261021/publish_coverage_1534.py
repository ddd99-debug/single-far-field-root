import json,re,hashlib
from pathlib import Path

r=Path.cwd();src=r/'control/launch-20261021/C001_C151_COVERAGE_THREE_RETURNS.json'
j=json.loads(src.read_text());m=(src.with_suffix('.md')).read_text()
old=json.loads((r/'C001_C151_READ_COVERAGE.json').read_text())
assert [x['continuation'] for x in j['rows']]==[f'C{i:03d}' for i in range(1,152)]
changed=[x['continuation'] for x,y in zip(j['rows'],old['rows']) if x!=y]
assert changed==['C033','C054','C087','C131'],changed
for card in j['update_provenance']['cards']:
 assert hashlib.sha256((r/card['path']).read_bytes()).hexdigest()==card['sha256']

# The native helper received main's task as a user-role message. This was not
# a new reading confirmation from the human operator; correct attribution.
raw=json.dumps(j,ensure_ascii=False)
for a,b in [('explicit_user_reading_receipt','main_task_reading_receipt'),('explicitly confirmed by user','explicitly confirmed by main in its helper task'),('本次用户任务','main本次给助手的任务'),('本次用户另明确确认','main在本次助手任务明确确认')]:raw=raw.replace(a,b)
j=json.loads(raw)
j['author']='main';j['status']='MAIN_CONFIRMED_READING_LEDGER; no mathematical reclassification';j['title']='C001–C151 actual reading coverage';j['assembled_at_utc']='2026-10-21 15:34 UTC'
j['scope']['shared_main_owned_records_modified']=True
j['scope']['shared_main_owned_records_modified_detail']='main复核4行原scope/来源与3卡hash后发布根JSON/Markdown，原助手草稿保留。'
j['evidence_catalog']['MAIN3'].update(path='tasks/launch-20261021/helper_coverage_three_returns.md',scope='main亲读三卡的确认在本次给sub55的完整任务中；不是人类新增指令，不给main原件信用。')
receipt=json.loads((r/'control/launch-20261021/MAIN_READING_CONFIRMATIONS_1532.json').read_text())
j['evidence_catalog']['MAINRESULT']={'path':'control/launch-20261021/MAIN_READING_CONFIRMATIONS_1532.json','scope':'main约15:22全文读C043/C066原RESULT，仅结论/范围说明；原S/P/review均未读。'}
j['evidence_catalog']['OLDMAIN87']={'gm_id':'7d26b5136dda47e7','path':None,'scope':'2026-10-11旧main公开阅读回执全文由本次main回读；只写fixed352193...，不把它绑定为当前5afeef全文。'}
rows={x['continuation']:x for x in j['rows']}
uses={
'C043':'原RESULT报告phase031真实未重归一双壁场对单位p的定量H1距离及固定包围球内小容量参考体对任意竞争者排除；phase032报告正容量零体积极限的完整两非零源保留。当前只恢复这些正面范围线索，尚未以作者摘要作新承重调用。',
'C066':'原RESULT报告指定轴对称严格嵌套A/B加一个分离偏轴球时，原单位p下完整trace非零，覆盖轴向入射和任意核重数；机制是全角annihilator和实际场穿球传递后去掉球源。定向补原证明/原审在途，不预支为已读。'}
for item in receipt['new_result_only_reads']:
 c=item['continuation'];x=rows[c];ref={'key':'MAINRESULT','locator':c+' full RESULT only','purpose':'reading_record'}
 x['source_identity'].update(status='identified_read_summary_only',module='固定原RESULT.md全文；承重S/P/review尚未确认',sources=[item],identity_note='全文仅指结果报告，不是原数学证明。')
 x['main_reading'].update(summary='confirmed_mechanism_or_result_summary',original_statement='unknown',original_load_bearing_proof='unknown',detail='main约15:22全文读固定原RESULT；原S/P/review尚未读，不由作者报告声称自身掌握证明。',evidence=[ref])
 x['original_review']={'status':'reported_acceptance_only','readers':['main'],'detail':'只从已读原RESULT获知原fresh correct/0/0的作者转述；本次没有读到实际返回/原审查正文，不作为actual_review计数。','evidence':[ref]}
 x['current_use']=uses[c];x['still_unread_or_unknown']='main原数学S/P/review及整轮其它结果均未知；'+('sub56正补phase060完整证明/原审，未来阅读不计入本版。' if c=='C066' else 'phase031/032承重证明与真实审查待定向核读；ATTACK包外作者推导不继承原接受。')
 x['evidence'].append(ref);x['coverage_flags']['specific_module_read_record']=True

x=rows['C087'];x['prior_main_public_reading_receipts']=[receipt['prior_main_receipt']]
x['main_reading']['detail']+=' 另保留2026-10-11旧main GM7d26b5136dda47e7：读REQ4原S及P I–IV，其余未重读；所记fixed352193...尚未核成当前版本，非本会话个人原件阅读。'
x['evidence'].append({'key':'OLDMAIN87','locator':'full gm receipt2026-10-11','purpose':'prior_main_reading_record_version_unresolved'})
j['evidence_cutoff_note']+='；main复核三卡新增4行，纠正任务来源归属，并加入C043/C066仅原RESULT阅读、C087旧main不同版本阅读回执。'
j['ongoing_not_credited']=['sub56 C066原S/P/实际review定向读，尚未按交付计数']
j['main_publication_provenance']={'helper_draft_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'reviewed_changed_ids':changed,'main_result_only_ids':['C043','C066'],'old_main_receipt_preserved':'7d26b5136dda47e7','no_new_mathematical_gate':True}

# All changed counts are recomputed from the actual 151 rows.
cr=j['count_rows'];rr=j['rows']
preds={
'ids_with_specific_module_read_record':lambda x:x['coverage_flags']['specific_module_read_record'],
'ids_without_specific_module_read_record':lambda x:not x['coverage_flags']['specific_module_read_record'],
'ids_with_main_confirmed_summary_reading':lambda x:x['main_reading']['summary']=='confirmed_mechanism_or_result_summary',
'ids_with_helper_direct_original_proof_reading':lambda x:x['coverage_flags']['helper_direct_original_proof'],
'ids_with_actual_original_review_read_full_or_partial':lambda x:x['original_review']['status'].startswith('actual_review_read'),
'ids_with_reported_acceptance_only':lambda x:x['original_review']['status']=='reported_acceptance_only',
'ids_with_no_confirmed_original_review_read':lambda x:not x['original_review']['status'].startswith('actual_review_read'),
'ids_with_review_status_not_checked_in_audited_records':lambda x:x['original_review']['status']=='not_checked_in_audited_records',
}
for key,pred in preds.items():cr[key]=[x['continuation'] for x in rr if pred(x)];j['counts'][key]=len(cr[key])
assert (j['counts']['ids_with_specific_module_read_record'],j['counts']['ids_with_helper_direct_original_proof_reading'],j['counts']['ids_with_actual_original_review_read_full_or_partial'],j['counts']['ids_without_specific_module_read_record'])==(36,26,24,115)
for key,ids in cr.items():
 if key in j['counts']:assert len(ids)==j['counts'][key],key

for a,b in [('本次用户任务','main本次给助手的任务'),('本次用户另确认','main在本次助手任务确认'),('截至2026-10-21 15:29:45 UTC','截至2026-10-21 15:34 UTC'),('**34个编号中的至少一个具体模块**','**36个编号中的至少一个具体模块**'),('**117个编号**','**115个编号**'),('“34轮已全部理解”或“117轮从未读过”','“36轮已全部理解”或“115轮从未读过”'),('本副本按行重算','本版按行重算'),('[C001_C151_COVERAGE_THREE_RETURNS.json](C001_C151_COVERAGE_THREE_RETURNS.json)','[C001_C151_READ_COVERAGE.json](C001_C151_READ_COVERAGE.json)')]:m=m.replace(a,b)
m=m.replace('此副本由sub55准备，供main审阅和决定发布。基线为15:07根账本；仅更新C033/C054/C087/C131及按行派生的计数，其余147行（含C020/C029）完整保留。只写本Markdown及配套JSON，未改根账本。','本版由main复核sub55三份完成卡增补后发布；保留C020/C029，新增C033依赖副本及C054/C087/C131精确范围，并补记main对C043/C066仅原RESULT阅读。C066原证明正在补读，尚不计入证明数。')
for a,b in [('有具体模块阅读证据 | 31 | 34','有具体模块阅读证据 | 31 | 36'),('main已读摘要/完整机制卡 | 29 | 32','main已读摘要/完整机制卡 | 29 | 34'),('只确认报告转述接受 | 2 | 2','只确认报告转述接受 | 2 | 4'),('未确认具体模块阅读 | 120 | 117','未确认具体模块阅读 | 120 | 115'),('互斥原审状态not_checked（不含sidecar/report-only） | 124 | 121','互斥原审状态not_checked（不含sidecar/report-only） | 124 | 119'),('其中4个仅sidecar、2个仅报告转述、121个原审状态未查。新增显式互斥状态计数121','其中4个仅sidecar、4个仅报告转述、119个原审状态未查。新增显式互斥状态计数119')]:m=m.replace(a,b)
for c in ['C043','C066']:
 x=rows[c];cells=[c,x['source_identity']['module'],x['main_reading']['detail'],'未确认',x['original_review']['detail'],x['current_use'],x['still_unread_or_unknown'],'[MAINRESULT] '+c]
 line='| '+' | '.join(str(z).replace('|','\\|').replace('\n',' ') for z in cells)+' |'
 m='\n'.join(line if y.startswith('| '+c+' |') else y for y in m.splitlines())+'\n'
m+='\n15:34 main发布复核：四个更新条目与完整卡一致；助手草稿保留。C043/C066新增只属于原结果摘要，不能加到26个原证明或24个原审中。C087另找到2026-10-11旧main公开GM回执7d26b5136dda47e7，记载fixed352193...的REQ4 S及P I–IV阅读，余部未重读；当前版本字节对应未核，不冒称本会话本人原件覆盖。\n\n[MAINRESULT]: '+str(r/'control/launch-20261021/MAIN_READING_CONFIRMATIONS_1532.json')+'\n'
assert len(re.findall(r'^\| C\d{3} \|',m,re.M))==151
assert not any(x['coverage_flags']['whole_continuation_understanding_confirmed'] for x in rr)
(r/'C001_C151_READ_COVERAGE.json').write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
(r/'C001_C151_READ_COVERAGE.md').write_text(m)
print(json.dumps(j['counts'],ensure_ascii=False))
