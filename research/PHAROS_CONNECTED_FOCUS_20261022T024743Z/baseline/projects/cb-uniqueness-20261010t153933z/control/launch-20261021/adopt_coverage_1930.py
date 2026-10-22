"""Main adoption of documented reader records; administrative identity work only."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,os
p=Path('control/launch-20261021/coverage_delta_1930')
v=json.loads((p/'VALIDATION.json').read_text());assert all(v['checks'].values())
sha=lambda x:hashlib.sha256(Path(x).read_bytes()).hexdigest()
for name,meta in v['input_files'].items():
 assert sha(name)==meta['sha256'],name
 assert sha(p/'inputs'/name)==meta['sha256'],name
base=json.loads(Path('C001_C151_READ_COVERAGE.json').read_text()); new=json.loads((p/'C001_C151_READ_COVERAGE.json').read_text())
a={x['continuation']:x for x in base['rows']}; b={x['continuation']:x for x in new['rows']}
assert list(a)==list(b)==[f'C{i:03}' for i in range(1,152)]
changed=[k for k in a if a[k]!=b[k]];assert changed==v['changed_ids']
for k in a:
 assert a[k]['source_identity']==b[k]['source_identity']
 assert a[k]['coverage_flags']==b[k]['coverage_flags']
 for q in ['original_statement','original_load_bearing_proof','original_erratum']:
  assert a[k]['main_reading'].get(q)==b[k]['main_reading'].get(q)
for k in v['unchanged_unknown_ids']:assert a[k]==b[k]
assert base['counts']==new['counts']==v['staged_counts_recomputed']
assert new['counts']['whole_continuation_understanding_confirmed']==0
for k in ['C054','C055','C070','C093','C094']:assert a[k]==b[k]
now=datetime.now(timezone.utc).isoformat()
rec={'adopted_by':'main','adopted_at_utc':now,'source_directory':str(p),'changed_ids':changed,'checks':'Main independently rechecked all input hashes, 151 row IDs, seven changes, 144 unchanged rows, unchanged97unknown, all source IDs/flags and all main-original fields. Read full DIFF and specific C095/C140 changes; did not claim full111981byte literal JSON diff reading.','root_counts_unchanged':True,'supplementary_any_reader_original_proof_or_criterion':36,'supplementary_worker_original_proof_or_criterion':7,'later_readers_not_precredited':'r2b23, sub56 FC full review, sub59 consumer full review and other after-cutoff actual reading remain pending future precise merge.'}
new['status']='MAIN_ADOPTED_1930_DOCUMENTED_READING_DELTA; no mathematical reclassification'
new['main_adoption_1930']=rec
md=(p/'C001_C151_READ_COVERAGE.md').read_text()
md=md.replace('# C001—C151 实际阅读覆盖：1930暂存增补，待main采用','# C001—C151 实际阅读覆盖：main采用1930实际阅读增量',1)
old=md.split('\n\n',2)[1]
md=md.replace(old,'**MAIN_ADOPTED。** main于'+now+'核对并采用sub55完成的七行实际reader增量；151行身份、所有原覆盖标记、97个未知行及main原proof信用不变。原暂存版及其验证文件保留在control/launch-20261021/coverage_delta_1930/。此版截止范围以该证据包为准，后续在途/刚完成的阅读不预记。',1)
md+='\n\nmain采用记录：七行 C043/C046/C095/C137/C139/C140/C142；完整DIFF及C095/C140具体新字段已读，全部输入哈希和行不变量独立复核。主口径54/35/32/97、main原proof指定模块1、整C全面理解0均不变。补充口径worker原proof/criterion7、任一reader并集36（均非全文数）；新增仅C140的worker指定段。较新r2b23及两份当前独立读另待精确归并。\n'
for name,data in [('C001_C151_READ_COVERAGE.json',json.dumps(new,ensure_ascii=False,indent=2)+'\n'),('C001_C151_READ_COVERAGE.md',md)]:
 tmp=Path(name+'.main-adoption.tmp');tmp.write_text(data);os.replace(tmp,name)
Path('control/launch-20261021/COVERAGE_1930_MAIN_ADOPTION.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
print('Adopted at',now,changed,'counts54/35/32/97; main-original1; wholeC0; any-reader36, worker7 supplementary.')
