"""Main-owned administrative reading update; no historical proof edits."""
import json,hashlib
from pathlib import Path
from datetime import datetime,timezone
p=Path('C001_C151_READ_COVERAGE.json');s=json.loads(p.read_text());before=json.loads(p.read_text())
now=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')
card=Path('control/launch-20261021/C054_REMAINING_STABILITY_SCOPE.md');key='C54TAIL'
assert key not in s['evidence_catalog']
s['evidence_catalog'][key]={'path':str(card),'sha256':hashlib.sha256(card.read_bytes()).hexdigest(),'reader':'sub55','reader_role':'helper','scope':'P105–193/§7复核及§§8–11/AppendixF全文；R1–25/78–157，补136–145；S1–15及verification.json全文','main_reading_basis':'main全文读完成卡，未读原P/review；完整模块通过sub55分次阅读累积，不是整C全读'}
r=s['rows'][53];assert r['continuation']=='C054'
ev={'key':key,'locator':'完整来源、正面机制、读取账本及四Git blob/SHA256表','purpose':'reading_record'}
r['helper_reading'].append({'reader':'sub55','reader_role':'helper','level':'original_named_proof_complete_by_cumulative_reading','detail':'本轮P105–193，前轮P1–116，合计指定req1 P全193行；原review本轮1–25/78–157与旧1–135/146–157合计全157行。新读§8同拓扑Baire NA壁输入及AppendixF完整外逆。未新读req1完整请求/resp1/bindings/ATTACK，不覆盖C054整轮。','proof_scope':'full named P across documented turns','precise_source_ranges':{'original_proof':[[105,193]],'original_review':[[1,25],[78,157]],'statement':[[1,15]]},'evidence':[ev]})
r['source_identity']['module']='phase044/native_phase_044 req1 S(A–C)全15行；sub55分次原P全193行及原review全157行；实际返回/绑定按各回执；ATTACK仍另列AUTHOR_ONLY'
for q in r['source_identity']['sources']:
    if q['path'].endswith('/native_phase_044/P.md') or q['path'].endswith('/verification_001/RESULT.md'):
        q['reading_before_1907']=q['read_scope']
        q['read_scope']='FULL named P L1–193 by cumulative sub55 reads' if q['path'].endswith('/P.md') else 'FULL named original review L1–157 by cumulative sub55 reads'
        q.setdefault('identity_evidence',[]).append(ev)
r['original_review']['detail']+='；C54TAIL现补全136–145，整个指定RESULT1–157通过同一sub55分次读齐，原correct范围不变，不是新审查；完整review不意味着整C全部原件已读。'
r['original_review']['evidence'].append(ev)
r['main_reading']['detail']+='；'+now+' main全文读C54TAIL完成卡，不新增个人原件信用。'
r['main_reading']['evidence'].append(ev)
r['current_use']+='；C54TAIL补齐§8：任意固定光滑完整壁的同拓扑ambient小扰动可取得无解析开片，作为当前N消费者NA点的旧正面输入；consumer仅需W(A0)，无需先证明W(D)开放。§7强横截稳定/F完整正向逆保留，均不提供弱W开放或全壁非零collar；不新增density/genericitygate。'
r['still_unread_or_unknown']='main本人原S/P/review仍未知；指定req1 P193及原review157现已由sub55分次全文覆盖，不等于C054整轮理解。req1完整请求正文仍未确认，其他原成果/未列模块未知。ATTACK仅旧AUTHOR_ONLY，不继承req1接受；本次未重读它、resp1或三bindings。'
r['evidence'].append(ev)
s['main_publication_provenance']['update_1907_C054']={'at':now,'changed_ids':['C054'],'card':str(card),'counts_unchanged':True,'original_credit_main_unchanged':True}
s['evidence_cutoff_note']+='；'+now+'仅追加C054新完成尾段/原审阅读，计数不变；其余18:31后新完成读者回执待下一定向增补，不预记未核字段。'
assert len(s['rows'])==151 and s['counts']==before['counts']
assert all(x==y for i,(x,y) in enumerate(zip(s['rows'],before['rows'])) if i!=53)
assert r['coverage_flags']==before['rows'][53]['coverage_flags']
for k in ['original_statement','original_load_bearing_proof','original_erratum']:assert r['main_reading'][k]==before['rows'][53]['main_reading'][k]
p.write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
p=Path('C001_C151_READ_COVERAGE.md');md=p.read_text();old=next(x for x in md.splitlines() if x.startswith('| C054 |'))
line='| C054 | req1 S15行；P193行和原review157行已由sub55分次读齐；ATTACK另列 | main已读XIMG/C54RANK/C54TAIL完整卡；个人原S/P/review未新增 | sub55先P1–116，本轮P105–193，覆盖§§1–11及AppendixF；原review补136–145，指定模块全文齐。req1完整请求未读，其他reader不获信用 | 原run20260917T234708Z_4fd6c40cb31f correct/0/0范围(A–C)；此次只补原审阅读，不是新验证；ATTACK包外 | §8同拓扑NA壁输入可接当前N；§7强横截稳定与F全外逆保留原范围。不推出弱W开放/整壁非零collar，不新增泛型gate | main原件未知；整C理解未确认；req1完整请求及其余未列成果仍未知 | [XIMG] [C54RANK] [C54TAIL]；JSON完整reader和hash |'
md=md.replace(old,line,1)
md+='\n\n### '+now+' C054定向补读采用\n\n仅C054指定原模块原P/原审现通过sub55分次全读；main只读完成卡。所有151行保留，54模块/35助手原证明/32实际原审/97未知和个人原件信用均不变。其余最新完成阅读回执尚待下一定向reader增补，不能预授未来读取。\n\n[C54TAIL]: /home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/'+str(card)+'\n'
p.write_text(md)
print('C054-only adoption complete; unchanged counts and 150 other rows verified.')
