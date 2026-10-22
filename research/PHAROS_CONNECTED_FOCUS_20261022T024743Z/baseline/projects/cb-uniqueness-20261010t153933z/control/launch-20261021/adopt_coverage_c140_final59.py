"""Administrative adoption of documented reading only; no mathematical evaluation."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib,os
p=Path('control/launch-20261021/coverage_delta_c140_final59')
v=json.loads((p/'VALIDATION.json').read_text());assert all(v['checks'].values())
sha=lambda f:hashlib.sha256(Path(f).read_bytes()).hexdigest()
inputs=json.loads((p/'INPUT_MANIFEST.json').read_text())['inputs']
for name,meta in inputs.items():
 assert sha(name)==meta['sha256'],name
 assert sha(p/'inputs'/name)==meta['sha256'],name
index=json.loads((p/'SOURCE_INDEX.json').read_text())
for item in index['C140_new_precise_identities']:
 data=Path(item['restored_copy']).read_bytes()
 assert hashlib.sha256(data).hexdigest()==item['sha256']
 assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==item['git_blob_sha1']
base=json.loads(Path('C001_C151_READ_COVERAGE.json').read_text())
new=json.loads((p/'C001_C151_READ_COVERAGE.json').read_text())
a={r['continuation']:r for r in base['rows']};b={r['continuation']:r for r in new['rows']}
assert list(a)==list(b)==[f'C{i:03}' for i in range(1,152)]
changed=[k for k in a if a[k]!=b[k]]
assert changed==v['changed_ids']==['C043','C137','C139','C140']
for k in a:
 oldmain=a[k]['main_reading'];newmain=b[k]['main_reading']
 for field in set(oldmain)|set(newmain):
  if field not in {'detail','evidence'}:assert oldmain.get(field)==newmain.get(field),(k,field)
 assert newmain.get('detail','').startswith(oldmain.get('detail',''))
 for item in oldmain.get('evidence',[]):assert item in newmain.get('evidence',[])
 if k!='C140':
  assert a[k]['source_identity']==b[k]['source_identity']
  assert a[k]['coverage_flags']==b[k]['coverage_flags']
for k in v['unchanged_unknown_ids']:assert a[k]==b[k]
assert a['C095']==b['C095']
flagmap={'ids_with_specific_module_read_record':'specific_module_read_record','ids_with_helper_direct_original_proof_reading':'helper_direct_original_proof','ids_with_main_original_load_bearing_proof_confirmed':'main_original_proof_confirmed','whole_continuation_understanding_confirmed':'whole_continuation_understanding_confirmed'}
for ck,fk in flagmap.items():assert new['counts'][ck]==sum(bool(r['coverage_flags'][fk]) for r in b.values())
allowed={'ids_with_helper_direct_original_proof_reading':1,'ids_with_actual_original_review_read_full_or_partial':1,'ids_with_acceptance_sidecar_only':-1,'ids_with_no_confirmed_original_review_read':-1}
for k,c in new['counts'].items():assert c==base['counts'][k]+allowed.get(k,0)
assert new['counts']['whole_continuation_understanding_confirmed']==0
now=datetime.now(timezone.utc).isoformat()
rec={'adopted_by':'main','adopted_at_utc':now,'source_directory':str(p),'changed_ids':changed,'input_count':len(inputs),'main_checks':'Full concise DIFF and both completed source/review cards personally read. Independently checked live/frozen22input hashes, C140original-copy SHA256/Git blob IDs,151orderedIDs,exact4row changes/147unchanged/97unknown unchanged, allmainoriginal/statusfields unchanged with actual completed-card detail/evidence appended and old entries retained, directflagcounts and exactfour count changes. Initial overbroad all-main-object identity assertion failed only on these legitimate card appendices before any writes; corrected exact invariant after inspection. Not claiming full literalJSONdiff reading.','counts':'54specificmodule/36helperoriginalproof/33actualoriginalreview/97unknown; mainoriginalproof1,wholeC0; supplementaryworker7,anyreader36','source_status':'C140originalcorrectreview restored at exactversion; not new mathematical verification. Oldsidecar/workerunknown provenance preserved.','later_reading_not_precredited':'sub58 newweighted-inverse source reading, n22 C054 originalproof/review and b13 whole gate preparation source reading not in this frozen delta.'}
new['status']='MAIN_ADOPTED_C140_FINAL59_ACTUAL_READING_DELTA; no mathematical reclassification'
new['main_adoption_c140_final59']=rec
md=(p/'C001_C151_READ_COVERAGE.md').read_text();lines=md.splitlines()
lines[0]='# C001—C151 实际阅读覆盖：main采用C140与final sub59增量'
md='\n'.join(lines)+'\n\n**main已采用本增量：'+now+'。** 仅C043/C137/C139/C140四行，C140实际原审与助手承重原proof补齐；54/36/33/97，main原proof指定模块1，整C完整理解0。147其它行、97未知、所有main原读信用及旧reader记录保持。不是151轮全部了解；不是本次重证。具体采用记录control/launch-20261021/COVERAGE_C140_FINAL59_MAIN_ADOPTION.json。较晚的实际阅读另行记录，不预记。\n'
for name,data in [('C001_C151_READ_COVERAGE.json',json.dumps(new,ensure_ascii=False,indent=2)+'\n'),('C001_C151_READ_COVERAGE.md',md)]:
 tmp=Path(name+'.main-adoption.tmp');tmp.write_text(data);os.replace(tmp,name)
Path('control/launch-20261021/COVERAGE_C140_FINAL59_MAIN_ADOPTION.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(rec,ensure_ascii=False))
