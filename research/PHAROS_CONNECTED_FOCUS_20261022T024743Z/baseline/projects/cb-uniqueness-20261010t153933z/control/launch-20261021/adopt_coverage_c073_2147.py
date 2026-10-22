"""Administrative adoption of completed sub58 historical reading, no math compute."""
from pathlib import Path
from datetime import datetime,timezone
import ast,copy,json,hashlib,re
r=Path.cwd();jp=r/'C001_C151_READ_COVERAGE.json';mp=r/'C001_C151_READ_COVERAGE.md';base=json.loads(jp.read_text());out=copy.deepcopy(base);rr={q['continuation']:q for q in out['rows']};now=datetime.now(timezone.utc).isoformat()
folder=r/'control/launch-20261021/coverage_delta_c073_2147';folder.mkdir(exist_ok=True)
for p in [jp,mp]:(folder/('BASE_'+p.name)).write_bytes(p.read_bytes())
key='X_UNDERUSED2147';path='control/launch-20261021/U_EXCEPTIONAL_X_HISTORICAL_NEW_INPUT.md'
out['evidence_catalog'][key]={'path':path,'sha256':hashlib.sha256((r/path).read_bytes()).hexdigest(),'scope':'sub58完成卡main全文读；具体历史原件及实际原审仅归sub58；不转授main。'}
ev={'key':key,'locator':'全文机制与末实际来源表','purpose':'completed_actor_reading_receipt'}
items={
'C073':('phase067最终A–D，专用D完整可延拓空间','S1–94全；P164–200（完整§7及§8），其余P623行未全读；actualresp1完整report/verdict/returnS与rootbinding/disposition/RESULT全读；S/P=request字段精确SHA核。','S e8bd0b295c7c59c82fab3851fd9c9ea2629bf0b55fb9b80b71691df02410c7bb；P e935c5d2026b1879b3fb3e5b2d5c122e26cee4a53f7befe918e62f27a36ce513。',True,'完整extendible空间/共同collar/实际正高度零壁禁区正面机制恢复；X没有独立完整延拓与相对间距预算，不直接迁移。'),
'C076':('phase070最终旋转几何短弧结果','S全70；P1–181及AppendixII336–371，AppendixI182–335未全读；actualresp1全report/returnS、两绑定/rootbinding/ERRATA/SOURCES全读；指定作者followups全读，不继承verdict。','S57b5b114f0db026f913bb7df09c85548826f983d4634896eb2e17e88eadeb8c9；Pfb5896c32a9b9c28fa7b926adf886c782599e5f99a4e136fe35fe9e24510feeb。',True,'完整旋转源/短弧机制保留；后继24e75b775030b033在其精确非旋转前提对同一实际germ样本空间反检验，避免重派旧失败。'),
'C077':('phase071最终有限特征类/mean regeneration','S全61；P1–66和130–147，其余P338行未全读；actualresp1报告及RETURN_BINDING全文，correct0/0；仅核Gitblob及原绑定，未新全hash。','Sblob608ff02c69d79642f6cead593192805d0fa158e5；Pbloba2fc78519d74fbfade696186b20e9b9d1e6a9ed3。',True,'有限特征类仍含零频通道并需旋转外域可达；未给一般X源排除。'),
'C082':('原RESULT指定摘要','RESULT全文；完整原S/P/实际原审未在此卡声明阅读；精确原路径/行界未回报，保未知。','仅source-map定位，不能以路径当证明。',False,'去除“仿射速度导数即孤立匹配排除”的误读；仅摘要使用。'),
'C083':('原RESULT指定摘要','RESULT全文；完整原S/P/实际原审未在此卡声明阅读；精确原路径/行界未回报，保未知。','仅source-map定位，不能以路径当证明。',False,'去除“附加合法分离壁即已有X矛盾”的误读；仅摘要使用。')}
for c,(module,detail,binding,proof,use) in items.items():
 q=rr[c];assert not q['coverage_flags']['specific_module_read_record'];q['source_identity']['module']=module;q['source_identity']['identity_note']+='；sub58此次固定5afeef3da02a27edf671e3b35f90083fd504ec03的具体阅读范围见新回执；不扩整轮。'
 q['helper_reading'].append({'reader':'sub58','level':'original_statement_and_proof_selected_sections' if proof else 'original_result_summary_full','detail':detail+' '+binding,'evidence':[ev]})
 q['main_reading']['summary']='confirmed_mechanism_or_result_summary';q['main_reading']['detail']+='；2147 main全文读已完成卡，仅摘要信用，无原件亲读。';q['main_reading']['evidence'].append(ev)
 q['coverage_flags']['specific_module_read_record']=True;q['coverage_flags']['helper_direct_original_proof']=proof;q['current_use']=use;q['prior_unread_or_unknown_2147']=q['still_unread_or_unknown'];q['still_unread_or_unknown']='只确认本行所列模块/精确段；main原件、全部未列段、其它原C模块及整轮理解未知。'+('主P其它段和独立私有审查过程未读。' if proof else '原数学陈述/承重证明/实际原审全部未知。');q['evidence'].append(ev)
 if proof:q['original_review']={'status':'actual_review_read_partial_continuation','readers':['sub58'],'detail':'本次指定最终提交actualresponse报告完整读，correct/0/0；不等于全C原审或重新验证；sourceS/P/返回绑定按卡区别。','evidence':[ev]}
tree=ast.parse((r/'control/launch-20261021/coverage_delta_c140_final59/stage_delta.py').read_text());functions=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['count_sets','supplemental']];env={'BASE':base};exec(compile(ast.Module(body=functions,type_ignores=[]),'<admin-counts>','exec'),env)
sets=env['count_sets'](out['rows']);counts={k:len(v) for k,v in sets.items()};out['counts']=counts;out['count_rows']=sets;supp=env['supplemental'](out['rows']);out['supplementary_reader_counts_2147']=supp
out['status']='MAIN_ADOPTED_2147_C073_C076_C077_RESULT_SCOPES; no mathematical reclassification';out['assembled_at_utc']=now;out['main_adoption_2147']={'at_utc':now,'affected_ids':list(items),'card':path,'main_original_credit_added':False,'new_actors_or_gate':False,'scope':'仅完成回执；当前sub58新单plane参数任务不预记。'}
assert counts['row_count']==151 and counts['whole_continuation_understanding_confirmed']==0 and counts['mathematical_results_reclassified']==0
for b,a in zip(base['rows'],out['rows']):
 for field in ['original_statement','original_load_bearing_proof','original_erratum']:assert b['main_reading'][field]==a['main_reading'][field]
lines=mp.read_text().splitlines();tree=ast.parse((r/'control/launch-20261021/adopt_coverage_2140.py').read_text());labels=next(ast.literal_eval(x.value) for x in tree.body if isinstance(x,ast.Assign) and any(isinstance(y,ast.Name) and y.id=='labels' for y in x.targets));seen=set()
for i,line in enumerate(lines):
 if line.startswith('**不能说 C001'):lines[i]=f"**不能说 C001—C151 的全部结果都已了解。** 当前逐151行重算：具体模块{counts['ids_with_specific_module_read_record']}、助手原证明指定范围{counts['ids_with_helper_direct_original_proof_reading']}、实际原审正文{counts['ids_with_actual_original_review_read_full_or_partial']}、未知{counts['ids_without_specific_module_read_record']}；main原承重证明仍1个指定模块，整C完备理解0。任一reader原proof/criterion并集{supp['any_reader_direct_original_proof_or_criterion']['count']}，工人11。均非完整C轮数。"
 for label,k in labels.items():
  if line.startswith('| '+label+' |'):
   cc=line.split('|');cc[-2]=' '+str(counts[k])+' ';lines[i]='|'.join(cc)
 m=re.match(r'^\| (C\d{3}) \|',line)
 if m and m[1] in items and len(line.split(' | '))==8:
  c=m[1];v=items[c];seen.add(c);lines[i]=' | '.join(['| '+c,v[0],'main完整卡；非原件','sub58 '+v[1],'actual原response完整报告correct0/0；仅本指定模块' if v[3] else '未知',v[4],rr[c]['still_unread_or_unknown'],'['+key+'] |'])
assert seen==set(items)
md='# C001—C151 实际阅读覆盖：2147已完成X历史回执采用\n\n当前新增C073-D/C076/C077指定proof/actualreview及C082/C083仅RESULT摘要，main原件信用不变。此前2140及更早计数属于沿革；以下当前总数/逐C表已重算。无整库重证、无新角色/审核。\n\n'+'\n'.join(lines[1:])+'\n\n- ['+key+']: `'+path+'`，sub58实际原件范围、原审绑定；main读全卡。\n'
out['evidence_cutoff_note']+='；2147再纳入已完成X历史卡的五个新C指定范围；新的single-plane参数调查不预记。'
(folder/'COUNTS_AND_CHECKS.json').write_text(json.dumps({'before':base['counts'],'after':counts,'after_supplement':supp,'at_utc':now,'main_original_unchanged':True,'all151_unique':True},ensure_ascii=False,indent=2)+'\n')
jp.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');mp.write_text(md)
print(json.dumps({'specific':counts['ids_with_specific_module_read_record'],'helper_proof':counts['ids_with_helper_direct_original_proof_reading'],'review':counts['ids_with_actual_original_review_read_full_or_partial'],'unknown':counts['ids_without_specific_module_read_record'],'main_proof':counts['ids_with_main_original_load_bearing_proof_confirmed'],'wholeC':counts['whole_continuation_understanding_confirmed']},ensure_ascii=False))
