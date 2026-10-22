"""Administrative adoption of two completed historical reading receipts."""
from pathlib import Path
from datetime import datetime,timezone
import json,copy,hashlib,ast,re
r=Path.cwd();jp=r/'C001_C151_READ_COVERAGE.json';mp=r/'C001_C151_READ_COVERAGE.md'
base=json.loads(jp.read_text());out=copy.deepcopy(base);rows={q['continuation']:q for q in out['rows']}
assert not rows['C081']['coverage_flags']['helper_direct_original_proof']
folder=r/'control/launch-20261021/coverage_delta_seed_2210';folder.mkdir(exist_ok=True)
for p in [jp,mp]:(folder/('BASE_'+p.name)).write_bytes(p.read_bytes())
key='C_SEED2210';path='control/launch-20261021/C_ORIGINAL_SEED_PORTFOLIO_SYNTHESIS.md';ev={'key':key,'locator':'full completed card, exact reading appendix','purpose':'completed_actor_reading_receipt'}
out['evidence_catalog'][key]={'path':path,'sha256':hashlib.sha256((r/path).read_bytes()).hexdigest(),'scope':'main全文读卡；仅sub57历史原件范围，未审C4/NONAFFINE身份不变。'}
details={
'C081':'sub57原RESULT全60行、phase075/tasks/C4 RESULT全68/P全126/FAILED全16/EXACT_NEXT全19，root ROOT_FINAL_SCOPE_REVIEW全25；C4 Pblob1db06035cfac73fd8d8a2c58cea8314f50eb08e7，SHA256 ca3388188ae136d406a8faeadbc9803607350cfb9228efc0b10e9062014afd00。C4无接受审，A–C原接受不转授；未读运行数值系数或程序。',
'C050':'sub57 phase040/native_phase_040/NONAFFINE.md全17行，ATTACK全19/FAIL全11/NEXT_ACTION全15/RESEARCH_MAP全16。NONAFFINE blobd47301f76a8111f7bec1cc71a882934d11da96d1，SHA25641a30a95a177ee527fea4029632f3c1aba56f94a54883d0f703afcc9ac0899bd；author-only，未包含邻近已接受请求，不继承req2原审。此前req2全文本人读取仅恒等复用，未重读。'}
uses={
'C081':'原C4实际单障碍与完整误差纠正式被复用为n26原题inner构造probe；宽度筛选只排outerN角色，旧q-winding不等第二零壁；新probe结果尚未交，不预记。',
'C050':'已审req2真实Schur/原载荷/Gram/two-phase信用保留；新读NONAFFINE完整闭谱但inversion-even，联合closed/outgoing首导数非独立、有限Green矩自动为零。C2不等端口/C3奇nonaffine均针对新实际源缺口，不继承未审附录正确性。'}
for c,detail in details.items():
 q=rows[c];q['helper_reading'].append({'reader':'sub57','level':'original_statement_and_proof_named_scope','detail':detail,'source_scope':{'commit':'5afeef3da02a27edf671e3b35f90083fd504ec03','status':'AUTHOR_ONLY named module, no new acceptance'},'evidence':[ev]})
 q['coverage_flags']['helper_direct_original_proof']=True;q['current_use']=uses[c];q['evidence'].append(ev)
 q['main_reading']['detail']+='；2210 main全文读完成seed卡，仅卡信用，不转原件。';q['main_reading']['evidence'].append(ev)
 q['still_unread_or_unknown']+='；本次已补上述sub57指定author模块；其它未列C模块、main原件及整轮理解仍未知。'
tree=ast.parse((r/'control/launch-20261021/coverage_delta_c140_final59/stage_delta.py').read_text());fns=[x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name in ['count_sets','supplemental']];env={'BASE':base};exec(compile(ast.Module(body=fns,type_ignores=[]),'<admin counts>','exec'),env)
sets=env['count_sets'](out['rows']);counts={k:len(v) for k,v in sets.items()};supp=env['supplemental'](out['rows']);out['counts']=counts;out['count_rows']=sets;out['supplementary_reader_counts_2210']=supp
assert counts['ids_with_specific_module_read_record']==60 and counts['ids_with_helper_direct_original_proof_reading']==42 and counts['ids_with_actual_original_review_read_full_or_partial']==39 and counts['ids_without_specific_module_read_record']==91
for b,a in zip(base['rows'],out['rows']):
 if b['continuation'] not in details:assert b==a
 for field in ['original_statement','original_load_bearing_proof','original_erratum']:assert b['main_reading'][field]==a['main_reading'][field]
now=datetime.now(timezone.utc).isoformat();out['status']='MAIN_ADOPTED_2210_SEED_READER; no mathematical reclassification';out['assembled_at_utc']=now;out['main_adoption_2210']={'at_utc':now,'affected_ids':list(details),'main_original_credit_added':False,'new_actors_or_gate':False};out['evidence_cutoff_note']+='；2210只纳入已完成seed卡C081/C050具体author模块，main原件信用不变，当前在途不预记。'
lines=mp.read_text().splitlines();tree=ast.parse((r/'control/launch-20261021/adopt_coverage_2140.py').read_text());labels=next(ast.literal_eval(x.value) for x in tree.body if isinstance(x,ast.Assign) and any(isinstance(y,ast.Name) and y.id=='labels' for y in x.targets));seen=set()
for i,line in enumerate(lines):
 if line.startswith('**不能说 C001'):lines[i]=f"**不能说 C001—C151 的全部结果都已了解。** 逐151行重算：具体模块60、助手原证明指定范围42、实际原审正文39、未知91；main原承重证明仍1个指定模块，整C完备理解0。任一reader原proof/criterion并集{supp['any_reader_direct_original_proof_or_criterion']['count']}，工人11。均非完整C轮数。"
 for label,k in labels.items():
  if line.startswith('| '+label+' |'):
   cc=line.split('|');cc[-2]=' '+str(counts[k])+' ';lines[i]='|'.join(cc)
 m=re.match(r'^\| (C\d{3}) \|',line)
 if m and m[1] in details and len(line.split(' | '))==8:
  c=m[1];seen.add(c);cc=line.split(' | ');cc[3]+='；'+details[c];cc[5]=uses[c];cc[-1]=cc[-1].replace('] |',']; '+key+' |');lines[i]=' | '.join(cc)
assert seen==set(details)
lines[0]='# C001—C151 实际阅读覆盖：2210完成seed来源卡采用'
lines.insert(2,'当前只新增C081/C050已完成指定作者模块的sub57原件读取；C4与NONAFFINE无原接受，原审数不增加。现行口径60/42/39/91；下方旧暂存/采用文字保留为沿革，非当前状态。main仅全卡阅读。\n')
md='\n'.join(lines)+'\n\n- ['+key+']: `'+path+'`，完整精确来源/本人范围附录。\n'
(folder/'COUNTS_AND_CHECKS.json').write_text(json.dumps({'at_utc':now,'before':base['counts'],'after':counts,'supplement':supp,'unchanged_other149':True,'main_original_credit_unchanged':True,'no_new_math':True},ensure_ascii=False,indent=2)+'\n')
jp.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');mp.write_text(md)
print('Ledger adopted: specific60/helper-original42/actual-review39/unknown91; main-original1/wholeC0.')
