from pathlib import Path
import json,hashlib,datetime
R=Path(__file__).resolve().parents[1]
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
prior=load(R/'runtime/COORDINATOR_READ_RECEIPT_004.json')
checks=[]
for e in prior['reads']:
 name=Path(e['path']).name
 if '/generation/' in e['path']:dst=R/'results/frozen/MAIN_002'/name
 elif '/C/' in e['path']:dst=R/'results/frozen/C_003'/name
 else:dst=R/e['path']
 checks.append({'read_path':e['path'],'frozen_path':dst.relative_to(R).as_posix(),'read_sha256':e['sha256'],'frozen_sha256':sha(dst),'equal':sha(dst)==e['sha256']})
pres=[]
for old,new in [('MAIN_001','MAIN_002'),('C_002','C_003')]:
 for e in load(R/'results/frozen'/old/'FROZEN_MANIFEST.json')['files']:
  p=R/'results/frozen'/new/e['path']
  pres.append({'prior_stage':old,'next_stage':new,'path':e['path'],'equal':p.is_file() and sha(p)==e['sha256']})
first=R/'reviews/C003_FIRST_REPORT_FROZEN/FIRST_REPORT_003.md'
first_equal=first.read_bytes()==(R/'results/frozen/C_003/FIRST_REPORT_003.md').read_bytes()
report={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'live_reads_equal_final_freezes':checks,'all_live_reads_equal':all(x['equal'] for x in checks),'previous_role_files_unchanged':pres,'all_preserved':all(x['equal'] for x in pres),'C003_first_report_equal_pre_reply_root_snapshot':first_equal,'first_report_timestamp_scope':'Author header time, filesystem time and root copy time remain distinct in reviews/C003_FIRST_REPORT_FROZEN; no historical/backdated acceptance.'}
with (R/'runtime/COORDINATOR_READ_RECEIPT_005_FROZEN_CHECK.json').open('x',encoding='utf-8') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
assert report['all_live_reads_equal'] and report['all_preserved'] and first_equal
print(json.dumps({'live_reads_equal':True,'prior_files_unchanged':len(pres),'first_report_preserved':True}))
