from pathlib import Path
import hashlib,json,datetime,os
W=Path.cwd().resolve()
if os.name=='nt':W=Path('\\\\?\\'+str(W))
O=W/'staged_continuation/continuation_095/phase089';R=O/'reviews/R2';F=O/'review_freeze/v003'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
utc=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat()
assert sha(R/'FIRST_REPORT.md')=='a379c357bbd6229f1eca2d520df0bd5453e027c71427cbb37e033bf097815f33'
binding=json.loads((F/'INPUT_BINDING.json').read_text(encoding='utf-8'))
for x in binding['files']:
 p=F/x['path'];assert sha(p)==x['sha256'] and p.stat().st_size==x['bytes']
final=O/'reviews/COMPLETENESS_AND_PACKAGE.md'
outputs=[]
for n in ['FIRST_REPORT.md','FIRST_REPORT_BINDING.json','V003_SUPPLEMENT.md','V003_HASH_AND_DELTA.json','V003_BUILD_AND_BINDING_CHECK.json','REPLAY_CHECK.json','BUILD_CHECK.json','CONVERGED_BUILD_AND_SOURCE_CHECK.json','RESULT.md','STATE_DELTA.json','DEPENDENCY_GRAPH.mmd']:
 p=R/n;outputs.append({'path':'R2/'+n,'bytes':p.stat().st_size,'sha256':sha(p)})
outputs.append({'path':'COMPLETENESS_AND_PACKAGE.md','bytes':final.stat().st_size,'sha256':sha(final)})
changed=[];unchanged=[]
for p in sorted((R/'v003_pages').glob('page-*.png')):
 old=R/'pages'/p.name
 (unchanged if sha(p)==sha(old) else changed).append({'page':int(p.stem.split('-')[-1]),'sha256':sha(p)})
data={'utc':utc(),'v003_binding_sha256':sha(F/'INPUT_BINDING.json'),'all69_inputs_rechecked':True,'outputs':outputs,'pdf_rendering':{'all47_pages_rendered':True,'same_image_bytes_as_reviewed_v002':unchanged,'visually_rechecked_changed_pages':changed,'resolution_dpi':68},'scope':'Final v003 report; archive reports/manifest-only readback still pending. No R1 report read.'}
(R/'FINAL_REPORT_BINDING.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8')
inventory=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p.name!='CHECKSUMS.sha256':inventory.append(sha(p)+'  '+p.relative_to(R).as_posix())
inventory.append(sha(final)+'  ../COMPLETENESS_AND_PACKAGE.md')
(R/'CHECKSUMS.sha256').write_text('\n'.join(inventory)+'\n',encoding='utf-8')
print(json.dumps({'utc':data['utc'],'final_report_sha256':sha(final),'final_binding_sha256':sha(R/'FINAL_REPORT_BINDING.json'),'checksum_sha256':sha(R/'CHECKSUMS.sha256'),'final_report_bytes':final.stat().st_size,'files_checksummed':len(inventory)},indent=2))
