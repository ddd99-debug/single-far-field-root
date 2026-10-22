from pathlib import Path
import json, hashlib, re
root=Path.cwd()
src=root/'control/launch-20261021/C001_C151_COVERAGE_DRAFT.json'
raw=src.read_bytes();j=json.loads(raw)
j.update(author='main',status='MAIN_CONFIRMED_READING_LEDGER; no mathematical reclassification',assembled_at_utc='2026-10-21 14:54 UTC',draft_sha256=hashlib.sha256(raw).hexdigest())
j['evidence_cutoff_note']='继承sub55的14:48:54证据快照，main复核全部27个已记模块条目；补入sub58已完成且main全文读卡的C096/C097及C088新范围，纠正main个人C135 statement及C095指定证明模块。C020/C029正在定向读，不预计完成。'
j['evidence_catalog']['MAIN']={'path':'control/launch-20261021/MAIN_READING_CONFIRMATIONS_1442.json','scope':'main亲自确认的摘要/原陈述/原证明读取边界；与助手分开'}
j['evidence_catalog']['PORTS']={'path':'control/launch-20261021/C096_C097_TOPOLOGY_PORTS_INTERFACE.md','scope':'sub58 C096最终T/P/G/F S17行/P360行及两原审查/附录全文；C097 correction和指定sphere-port proof446–538、1322–1349、定向原审；精确绑定及未读列于卡末'}
j['evidence_catalog']['ROUTES']={'path':'ROUTES.md','scope':'11:52源接口分配段明确main已读R019 K/ModuleII原段；14:50之后接续见本账'}
rows={r['continuation']:r for r in j['rows']}
ref=lambda key,loc='':{'key':key,'locator':loc,'purpose':'reading_record'}
r=rows['C135'];r['main_reading']['original_statement']='confirmed_full_named_statement';r['main_reading']['detail']='main全文读final_002原STATEMENT并重核原子秩候选量词；已读N/affine机制卡；原PROOF没有个人全文读取确认。';r['main_reading']['evidence'].append(ref('MAIN'))
r=rows['C095'];r['main_reading']['original_load_bearing_proof']='confirmed_selected_module';r['main_reading']['detail']+=' main另于11:52定向读R019 K及Module II原段，记录支持该模块阅读，不支持整R019通读；无逐行精确范围时不补造。';r['main_reading']['evidence'] += [ref('MAIN'),ref('ROUTES','11:52源接口分配')];r['coverage_flags']['main_original_proof_confirmed']=True;r['still_unread_or_unknown']='main已读指定K/ModuleII原段但未全文读R019；LaTeX/PDF/ZIP及额外补件未全读；模块全文不代表C095全部产物。'
gitroot='research/SPRINT-10D-20260905/A01/independent_relay_001/'
commit='5afeef3da02a27edf671e3b35f90083fd504ec03'
for c,mod,detail,helperlevel,reviewstatus,reviewdetail,use,unknown in [
('C096','最终修订T/P/G/F：拓扑、共同壁刚性、完整port与有限几何',
 'sub58全文读STATEMENT17行、PROOF360行；RESULT/DEPENDENCY_SCOPE/ROOT_ADJUDICATION全文；R1 REPORT303行+ADDENDUM74行、R2 REPORT152行+TP_REVISED_ADDENDUM30行；实际submission03请求/返回及字节绑定。',
 'original_statement_and_proof_full_named_module','actual_review_read_full_named_scope',
 'sub58实际读submission03 ACTUAL/RAW返回correct、0critical/0gaps及请求绑定；两非作者原报告/修订附录全文。T/P/G/F与送审P内Component2/3均覆盖；SC cap/limit独立包不继承。',
 '真实pi1的SC⊊CB下游、任意柄范围；H00半阶edge迹、全核多值conormal和真实p仿射负载的完整gluing。空集结论另需nested共同开壁，不消除一般hidden。',
 'C096其余目录/独立SC cap-limit包及后续rank36诊断未全读；main只读完整机制卡，未亲读原S/P/原审查。'),
('C097','贡献归属更正及获审reflected radial族的完整球面port模块',
 'sub58全文读CONTRIBUTION_CORRECTION11行、RESULT120行、DEPENDENCY_SCOPE27行；submission02_shifted PROOF446–538及1322–1349，原返回完整S；R1/R2原审和v2附录仅卡中精确指定段。',
 'original_statement_and_proof_selected_sections','actual_review_read_partial_continuation',
 'sub58全文读该指定族verifier01实际返回/绑定；原R1/R2及v2附录定向段，不算全文。correct只属指定族/送审球面模块；correction不借另一族fresh转授。',
 '共同开壁刚性归属C033，C096独立证明仍有效；整球port保留全部核及单位p负载，不靠port定义推出一般X排除。',
 '原长PROOF有限jet/energy和计算部分未读；原审查中部未全读；A/B后续研究不继承该fresh；main只读机制卡。')]:
 r=rows[c];r['source_identity'].update(status='identified_read_module',module=mod,sources=[{'commit':commit,'path':gitroot+f'continuation_{c[1:]}/'+name,'module':name} for name in (['STATEMENT.md','PROOF.md'] if c=='C096' else ['CONTRIBUTION_CORRECTION.md','RESULT.md','topology_T002/evidence/submission02_shifted/PROOF.md'])],identity_note='只识别本卡精确模块，不声称整轮全部阅读')
 r['main_reading'].update(summary='confirmed_mechanism_or_result_summary',original_statement='unknown',original_load_bearing_proof='unknown',original_erratum='unknown',detail='main于14:50前后全文读PORTS机制及来源卡；原S/P/原review的亲自阅读未确认。',evidence=[ref('PORTS')])
 r['helper_reading']=[{'reader':'sub58','level':helperlevel,'detail':detail,'evidence':[ref('PORTS','精确来源与阅读账本')]}]
 r['original_review']={'status':reviewstatus,'readers':['sub58'],'detail':reviewdetail,'evidence':[ref('PORTS','原接受及author-addendum边界')]}
 r['current_use']=use;r['still_unread_or_unknown']=unknown;r['evidence'].append(ref('PORTS'))
 r['coverage_flags'].update(specific_module_read_record=True,helper_direct_original_proof=True,descendant_proof_only=False,main_original_proof_confirmed=False,whole_continuation_understanding_confirmed=False)
r=rows['C088'];r['helper_reading'].append({'reader':'sub58','level':'original_proof_full_named_module','detail':'PORTS后续实际全文读C088_R2_PROOF214行；不等于整个C088，未补查完整原审链。','evidence':[ref('PORTS','精确来源与阅读账本')]});r['evidence'].append(ref('PORTS'))
j['rows']=list(rows.values())
c=j['counts'];rr=j['rows']
c['ids_with_specific_module_read_record']=sum(x['coverage_flags']['specific_module_read_record'] for x in rr)
c['ids_without_specific_module_read_record']=151-c['ids_with_specific_module_read_record']
c['ids_with_helper_direct_original_proof_reading']=sum(x['coverage_flags']['helper_direct_original_proof'] for x in rr)
c['ids_with_main_original_load_bearing_proof_confirmed']=sum(x['coverage_flags']['main_original_proof_confirmed'] for x in rr)
c['ids_with_main_full_original_named_statement']=sum(x['main_reading']['original_statement']=='confirmed_full_named_statement' for x in rr)
c['ids_with_main_confirmed_summary_reading']=sum(x['main_reading']['summary']=='confirmed_mechanism_or_result_summary' for x in rr)
c['ids_with_actual_original_review_read_full_or_partial']=sum(x['original_review']['status'].startswith('actual_review_read') for x in rr)
c['ids_with_no_confirmed_original_review_read']=sum(x['original_review']['status']=='not_checked_in_audited_records' for x in rr)
j['scope']['main_correction']='main纠正C135原statement、C095原K/ModuleII指定段，并全文读sub58新C096/C097卡；未把读卡升级为本人原proof/review。'
j['ongoing_not_credited']=['sub56 C020/C029 positive mechanisms：14:50启动，未交付，仍未知']
assert [x['continuation'] for x in rr]==[f'C{i:03}' for i in range(1,152)]
assert not any(x['mathematical_result_reclassified'] for x in rr)
assert c['ids_with_specific_module_read_record']==29 and c['ids_with_helper_direct_original_proof_reading']==21
out=root/'C001_C151_READ_COVERAGE.json';out.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')

def clean(x): return str(x).replace('|','\\|').replace('\n',' ')
def refs(items):
 seen=[]
 for e in items:
  if e.get('purpose') in ('path_and_mention_hint_only','path_identity_only'): continue
  v='['+e['key']+']'+(' '+e['locator'] if e.get('locator') else '')
  if v not in seen:seen.append(v)
 return '；'.join(seen)
def source_cell(r):
 s=r['source_identity'];prefix=s.get('module') or '只定位候选路径'
 if s['status']!='identified_read_module':
  if r['continuation']=='C001':return '编号未确认：仅C126内嵌app_native_continuation_001命中'
  if r['continuation']=='C064':return '本次索引未定位；不等于不存在'
  return '直接目录候选；尚未核读模块'
 return prefix
parts=['''# C001—C151 实际阅读覆盖

**不能说 C001—C151 的全部结果都已了解。** 截至2026-10-21 14:54 UTC，现有公开记录可确认 **29个编号中的至少一个具体模块**有阅读记录，其中 **21个编号**有助手直接阅读原承重证明的全文或明确段落；其余 **122个编号**尚不能确认具体模块阅读。这些数字不是“29轮已全部理解”或“122轮从未读过”。

main本人主要负责阅读机制报告和综合；可确证的本人原件阅读包括C093原数学陈述/实际fresh返回、C135原陈述、C095的勘误/diff及K/ModuleII指定证明段。不能把助手全文阅读算成本人全文阅读。C084-R3已由sub58读完原件及直接原审链；C096最终T/P/G/F也已由sub58读完原件及相应原审/修订附录，C097仅指定模块和审查段。main已读它们的完整机制卡。

watch累计计时的完成状态来自运维回执，本账不冒称main另行验证了watch实现。用户本句是状态询问；此账落实原历史接续授权，不新增数学Goal、角色或整库重读/重证计划，没有中断验证。完整且有原审查的历史继续为高可信研究基线。**未读、未在本项目登记、数学不成立是三种不同状态。** 本账未重分类任何历史结果的数学有效性。

本表每C一行，明确区分结论摘要、承重证明、原审查、当前使用和待补读。未知是公开证据不足，不断言从未读过。全文只指指定模块；一个后继稿包含早期模块，不代表早期整轮全部被读。实际原审查、接受sidecar、报告转述分开记录。

''']
parts.append('| 计数口径（有交集，不相加） | 编号数 |\n|---|---:|\n')
for label,key in [('逐C唯一行数','row_count'),('有具体模块阅读证据','ids_with_specific_module_read_record'),('助手直接原证明：指定全文或指定段','ids_with_helper_direct_original_proof_reading'),('仅后继重建证明模块','ids_with_descendant_proof_only'),('main已读摘要/机制卡（原先明确确认）','ids_with_main_confirmed_summary_reading'),('main直接完整原数学陈述：指定模块','ids_with_main_full_original_named_statement'),('main直接指定原证明段：不代表全文','ids_with_main_original_load_bearing_proof_confirmed'),('实际原review/response已读：含指定段','ids_with_actual_original_review_read_full_or_partial'),('只确认读过ACCEPTANCE sidecar','ids_with_acceptance_sidecar_only'),('只确认报告转述接受','ids_with_reported_acceptance_only'),('未确认具体模块阅读','ids_without_specific_module_read_record')]:parts.append(f'| {label} | {c[key]} |\n')
parts.append('''
原索引有150个编号路径命中，直接continuation目录候选为149个：C001命中的是C126中的嵌套名称，不能认定为原C001；C064仅在本次扫描未定位。上述均不是阅读计数。43条继承事实、当前49条事实、49项保全输入和全refs接入也都不作阅读计数。

完整固定commit/path/hash、每位读者、证据段和结构化字段见[C001_C151_READ_COVERAGE.json](C001_C151_READ_COVERAGE.json)；它保存了151行的全部来源候选与实际阅读记录。下表的证据键在文末给出确切本地路径和读取段；索引行号为C序号+1。对未知行，结论摘要/原陈述/承重证明/原审查均未知，未以路径补记。

| C | 已定位模块或来源状态 | main：摘要/原件 | 助手：结论/证明范围 | 原审查读取 | 当前使用 | 待补读或未知 | 阅读证据 |
|---|---|---|---|---|---|---|---|
''')
for x in rr:
 known=x['coverage_flags']['specific_module_read_record']
 if known:
  helper='<br>'.join((h.get('reader') or '未署名旧助手')+'：'+h['detail'] for h in x['helper_reading'])
  cells=[x['continuation'],source_cell(x),x['main_reading']['detail'],helper,x['original_review']['detail'],x['current_use'],x['still_unread_or_unknown'],refs(x['evidence'])]
 else:
  n=int(x['continuation'][1:]); ongoing='C020/C029现有助手定向补读在途，不预计完成。' if x['continuation'] in ('C020','C029') else '摘要、证明、原审、版本及使用均待证据确认。'
  cells=[x['continuation'],source_cell(x),'未知','未知','未知','未确认',ongoing,f'[IDX] L{n+1}（仅线索）']
 parts.append('| '+' | '.join(clean(v) for v in cells)+' |\n')
parts.append('''
## 接续原则与已用位置

C093—C095的完整双壁逆、同一单位平面波下有限远材料照射和联合自洽/度数闭合，已进入HISTORY_REUSE_ACK、ROUTES及新任务的反检验条件。C033/C044用于原CB的N/X入口；C084用于完整真实场和源重组，当前单K不令hidden消失；C096/C097用于真正SC拓扑、全核端口和贡献更正。C136/C137/C142提供实际不变性、独立源预算及完整解析域的正面方法。C143—C151按具体分包保留已付的后来接触、完整周期与源域，不能回退成“只有首次接触”，也不外推未来域。

当前数学路线继续；补读按真正承重接口进行。正在进行的C020/C029只属原停放机制的有界恢复，不预先计入本版。没有“151轮全部理解”的完备确认；这也不等于已理解内容为零。后续更正应附确切证据，不能通过把未知改成否定简化账本。

## 证据入口与精确段

''')
for key,e in j['evidence_catalog'].items():
 parts.append(f"- **{key}**：[{e['path']}]({root/e['path']})；{e['scope']}。\n")
parts.append('\n')
for key,e in j['evidence_catalog'].items():parts.append(f"[{key}]: {root/e['path']}\n")
parts.append('\n本版以sub55草稿为证据整理，main逐项复核所有已确认模块条目并纠正本人读取范围。草稿SHA256：`'+j['draft_sha256']+'`。原草稿保留；本版不是原稿重审或本项目fact登记。\n')
(root/'C001_C151_READ_COVERAGE.md').write_text(''.join(parts))
print(json.dumps(c,ensure_ascii=False))
print('Markdown rows:',sum(line.startswith('| C') and re.match(r'\| C\d{3} \|',line) is not None for line in ''.join(parts).splitlines()))
print('files',out.name,(root/'C001_C151_READ_COVERAGE.md').stat().st_size)
