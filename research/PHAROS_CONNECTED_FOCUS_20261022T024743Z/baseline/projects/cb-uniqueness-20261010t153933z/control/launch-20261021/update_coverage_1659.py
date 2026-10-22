"""Administrative reading ledger only; preserve role-specific original reading."""
import json,hashlib,re
from pathlib import Path
r=Path.cwd();p=r/'C001_C151_READ_COVERAGE.json';j=json.loads(p.read_text())
assert j['assembled_at_utc']=='2026-10-21 16:34 UTC'
old=json.loads(json.dumps(j));rows={x['continuation']:x for x in j['rows']}
rec=json.loads((r/'control/launch-20261021/COMPLETED_READING_RECEIPTS_1643.json').read_text())
for u in rec['row_updates']:
 x=rows[u['continuation']];x.setdefault('worker_reading',[]).extend(u['append_worker_reading'])
 src=u.get('append_source_identities')
 if isinstance(src,dict):
  for f in src['files']:x['source_identity']['sources'].append(dict(f,commit=src['commit'],path=src['path_prefix']+f['path'],identity_basis=src['identity_basis']))
 elif isinstance(src,list):
  for f in src:x['source_identity']['sources'].append(dict(f,commit=u['source_context']['commit'],path=u['source_context']['path_prefix']+f['path']))
 if 'replace_source_identity_module' in u:x['source_identity']['module']=u['replace_source_identity_module']
 if 'replace_still_unread_or_unknown' in u:x['still_unread_or_unknown']=u['replace_still_unread_or_unknown']
 for v in u.get('append_original_review_readers',[]):
  if v not in x['original_review']['readers']:x['original_review']['readers'].append(v)
 for v in u.get('refine_existing_helper_reading_no_duplicate_append',[]):
  matches=[h for h in x['helper_reading'] if h['reader']==v['reader'] and any(e['key']==v['match_evidence_key'] for e in h['evidence'])]
  assert len(matches)==1
  if 'replace_detail' in v:matches[0]['detail']=v['replace_detail']
  matches[0]['precise_source_ranges']={k:w for k,w in v.items() if k.startswith('original_')}
def evidence(key,locator='全文及精确ledger'):
 return {'key':key,'locator':locator,'purpose':'reading_record'}
for key,path,scope in [
 ('READ1643','control/launch-20261021/COMPLETED_READING_RECEIPTS_1643.md','sub56完成行政核对；main全文读，非原件信用'),
 ('C43P32','control/launch-20261021/C043_POSITIVE_CAPACITY_LIMIT_INTERFACE.md','sub57 phase032全部S/P及真实原审/绑定；main完整卡阅读'),
 ('N14REPORT','worker_report/stage11n/20261021T164826Z.md','main完整自然报告；原C137指定阅读归工人'),
 ('A13REPORT','worker_report/stage11a/20261021T164032Z.md','main完整自然报告；C029/C043原件指定段归工人')]:
 j['evidence_catalog'][key]={'path':path,'sha256':hashlib.sha256((r/path).read_bytes()).hexdigest(),'scope':scope}
x=rows['C043'];ref=evidence('C43P32')
x['source_identity']['module']='phase031最终全S/P/原审；phase032最终S1–30/P1–190/实际原审全文'
x['source_identity']['identity_note']='两个明确模块，非整C043；phase032接受只及A–C，不及ATTACK。'
base='research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_043/phase032/native_phase_032/'
for file,sha in [('S.md','bab5151a406b4bfef47b51522b1f73adb4d6e69584f7e1b95054b9c4e9cdc45b'),('P.md','0c77852d872c22e5b05504a6dbc0b3c11d158014ac1fe0e68e6aa34899138457'),('resp1.json','bff4e22d45084b4dff189c0e23f12c3589847f26fe877059a9c8c725fef4ab90')]:
 x['source_identity']['sources'].append({'commit':'5afeef3da02a27edf671e3b35f90083fd504ec03','path':base+file,'sha256':sha,'hash_basis':'原绑定所载；sub57比较实际request/response字符串；本次未重算历史hash'})
x['helper_reading'].append({'reader':'sub57','level':'original_statement_and_proof_full_named_module','detail':'phase032 S1–30、P1–190全文；resp1全文、原run20260917T144309Z_bab5151a406b RESULT1–43、23checks1–283、verification/referencecheck及作者/terminal绑定全文。ATTACK未读。','evidence':[ref]})
x['main_reading']['detail']+=' 16:59 main全文读C43P32机制卡；原S/P/review个人阅读未新增。';x['main_reading']['evidence'].append(ref)
x['original_review']['readers'].append('sub57');x['original_review']['detail']+=' 16:59新增sub57 phase032原run20260917T144309Z_bab5151a406b全部实际review/23checks/response；correct/0/0只及A–C，不及ATTACK。';x['original_review']['evidence'].append(ref)
x['current_use']+=' phase032正容量零体积极限保留原场、mass/mask/梯度、双非零源及无有界非零组件消费者；用于a13去重/正体积非单调容量适用性，不能把历史必要条件直接推广一般N。'
x['still_unread_or_unknown']='main本人原S/P/review未知；ATTACK及两个指定模块以外整轮成果未知。phase032 P/真实原审现已由sub57读完；phase031全部原件由sub55读过。'
x['evidence'].append(ref)
x['worker_reading'].append({'reader':'stage11a','reader_role':'worker','round':13,'original_proof':{'module':'phase031/P.md','ranges':[[1,54]]},'original_review_read_this_round':False,'evidence':[evidence('A13REPORT')]})
x=rows['C137'];x['worker_reading'].append({'reader':'stage11n','reader_role':'worker','round':14,'original_statement':{'file':'STATEMENT_PACKET_002.md','scope':'full'},'original_proof':{'file':'PROOF_PACKET_002.md','ranges':[[157,203]],'module':'whole Lemma3'},'original_review':{'file':'review_002/ACTUAL_RESPONSE.json','scope':'full'},'evidence':[evidence('N14REPORT')]})
if 'stage11n' not in x['original_review']['readers']:x['original_review']['readers'].append('stage11n')
x['original_review']['detail']+=' stage11n14另直接读原review002 ACTUAL_RESPONSE全文；其原P只157–203，不增加主体以外覆盖。'
rows['C029'].setdefault('worker_reading',[]).append({'reader':'stage11a','reader_role':'worker','round':13,'original_statement':{'file':'S5','scope':'full as recorded'},'original_proof':{'file':'P5','ranges':[[64,91]],'module':'criterion/two-real-directions'},'original_review':{'file':'resp5','scope':'full with specified bindings'},'evidence':[evidence('A13REPORT')]})
j['definitions']['worker_reading']='工人本人完成报告确认的原件读取；单独记录，不计助手或main个人阅读。'
j['assembled_at_utc']='2026-10-21 16:59 UTC';j['evidence_cutoff_note']+='；16:59合入四个工人reader–C回执与n14/a13新完成回执，补C043phase032全部原件，main仅卡。'
j['ongoing_not_credited']=['sub56新的reference弱nodal bridge、sub58新的filled-domain接口在途，不预支原件阅读；a13 gate中的新读亦待完整报告。']
j['count_reconciliation']['review_partition_historical_1534']=j['count_reconciliation'].pop('review_partition')
j['count_reconciliation']['review_partition']={'actual_original':30,'sidecar_only':3,'reported_only':14,'original_review_not_checked_status':101,'reported_limited_review_only':2,'reported_no_review':1}
j['count_reconciliation']['historical_note']='baseline_recomputed、baseline_stored_mismatches及旧changed_row_ids为15:34历史；当前counts/count_rows优先。'
j['main_publication_provenance']['update_1659']={'changed_ids':['C029','C043','C046','C137'],'counts_unchanged':True,'worker_helper_main_separate':True,'c043_phase032_original_reader':'sub57'}
assert j['counts']==old['counts'] and j['count_rows']==old['count_rows']
assert [x['continuation'] for x in j['rows']]==[f'C{i:03d}' for i in range(1,152)]
assert not any(x['mathematical_result_reclassified'] for x in j['rows'])
assert all(x['main_reading']['original_load_bearing_proof']==y['main_reading']['original_load_bearing_proof'] for x,y in zip(j['rows'],old['rows']))
m=(r/'C001_C151_READ_COVERAGE.md').read_text().replace('截至2026-10-21 16:34 UTC','截至2026-10-21 16:59 UTC')
m=m.replace('计数更正：旧JSON','历史计数更正（15:34快照，非本版现值）：旧JSON')
for c in ['C029','C043','C046','C137']:
 x=rows[c];helpers='；'.join(h['reader']+'：'+h['detail'] for h in x['helper_reading'])
 workers=' 工人独立回执：'+'；'.join(w['reader']+' round'+str(w['round'])+'原件范围见JSON worker_reading' for w in x.get('worker_reading',[]))
 cells=[c,x['source_identity']['module'],x['main_reading']['detail'],helpers+workers,x['original_review']['detail'],x['current_use'],x['still_unread_or_unknown'],'[READ1643]'+(' [C43P32]' if c=='C043' else '')+'；JSON各reader证据']
 line='| '+' | '.join(str(v).replace('|','\\|').replace('\n',' ') for v in cells)+' |'
 m='\n'.join(line if ln.startswith('| '+c+' |') else ln for ln in m.splitlines())+'\n'
m+='\n16:59正式更新：工人、助手、main分别登记；C043 phase032 S/P及真实原审已由sub57完整读，main仅卡；C046工人P1–233另至234不转授助手；C137主体集体1–457已覆盖、458–647仍未知，sub57的S实际为25–73与75–112。54/31/30/97不变，151轮全部理解仍不能确认。原审未知补集121=3sidecar+14reported+101not_checked+2limited+1no-review。当前JSON明确标出旧计数的历史时点；没有数学有效性重分类。\n'
for k in ['READ1643','C43P32','N14REPORT','A13REPORT']:m+='\n['+k+']: '+str(r/j['evidence_catalog'][k]['path'])+'\n'
assert len(re.findall(r'^\| C\d{3} \|',m,re.M))==151
for path,body in [(p,json.dumps(j,ensure_ascii=False,indent=2)+'\n'),(r/'C001_C151_READ_COVERAGE.md',m)]:
 t=path.with_suffix(path.suffix+'.tmp');t.write_text(body);t.replace(path)
print('4 existing IDs updated;151 unique rows;54/31/30/97 unchanged;0 mathematical reclassifications;personal reading kept separate.')
