"""Main adoption of actual reading receipts, administrative text/hash work."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,os
p=Path('control/launch-20261021/coverage_delta_after1930')
v=json.loads((p/'VALIDATION.json').read_text())
assert all(v['checks'].values())
sha=lambda path:hashlib.sha256(Path(path).read_bytes()).hexdigest()
manifest=json.loads((p/'INPUT_MANIFEST.json').read_text())
for name,meta in manifest['inputs'].items():
 assert sha(name)==meta['sha256'],name
 assert sha(p/'inputs'/name)==meta['sha256'],name
base=json.loads(Path('C001_C151_READ_COVERAGE.json').read_text())
new=json.loads((p/'C001_C151_READ_COVERAGE.json').read_text())
a={r['continuation']:r for r in base['rows']};b={r['continuation']:r for r in new['rows']}
assert list(a)==list(b)==[f'C{i:03}' for i in range(1,152)]
changed=[k for k in a if a[k]!=b[k]]
assert changed==v['changed_ids']==['C043','C054','C125','C137','C139']
for k in a:
 assert a[k]['source_identity']==b[k]['source_identity']
 assert a[k]['coverage_flags']==b[k]['coverage_flags']
 for q in ['original_statement','original_load_bearing_proof','original_erratum']:
  assert a[k]['main_reading'].get(q)==b[k]['main_reading'].get(q)
for k in v['unchanged_unknown_ids']:assert a[k]==b[k]
assert a['C140']==b['C140'] and a['C095']==b['C095']
assert base['counts']==new['counts']
assert new['counts']['whole_continuation_understanding_confirmed']==0
now=datetime.now(timezone.utc).isoformat()
rec={'adopted_by':'main','adopted_at_utc':now,'source_directory':str(p),'changed_ids':changed,'input_count':len(manifest['inputs']),'main_checks':'Full concise DIFF and source cards/reports read. Independently checked every live/frozen input hash, all151 rows, exact5changed/146unchanged,97unknown identical, alloriginal source/coverageflags/mainoriginalfields unchanged. Did not claim full longliteralJSONdiff reading.','counts_unchanged':'54specificmodule/35helperoriginalproof/32actualoriginalreview/97unknown; mainoriginalproof1,wholeC0; supplementaryworker7,anyreader36','still_separate':'New completed sub58 C140 originalreview and finalsub59 integration source-reading increments remain pending; no precredit.'}
new['status']='MAIN_ADOPTED_AFTER1930_DOCUMENTED_READING_DELTA; no mathematical reclassification'
new['main_adoption_after1930']=rec
md=(p/'C001_C151_READ_COVERAGE.md').read_text()
lines=md.splitlines()
lines[0]='# C001—C151 实际阅读覆盖：main采用1930之后实际阅读增量'
md='\n'.join(lines)+'\n'
md+='\n\n**main已采用本增量，时间'+now+'。** 仅五行C043/C054/C125/C137/C139，11条actor-specific原读回执；所有151身份、146未变行、97未知及main原proof信用独立复核。54/35/32/97不变，整C全面理解0。原暂存措辞和旧回执作为历史保留；较晚C140实际原审与sub59最终阅读单列待补，不预记。采用记录见control/launch-20261021/COVERAGE_AFTER1930_MAIN_ADOPTION.json。\n'
for name,data in [('C001_C151_READ_COVERAGE.json',json.dumps(new,ensure_ascii=False,indent=2)+'\n'),('C001_C151_READ_COVERAGE.md',md)]:
 tmp=Path(name+'.main-adoption.tmp');tmp.write_text(data);os.replace(tmp,name)
Path('control/launch-20261021/COVERAGE_AFTER1930_MAIN_ADOPTION.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(rec,ensure_ascii=False))
