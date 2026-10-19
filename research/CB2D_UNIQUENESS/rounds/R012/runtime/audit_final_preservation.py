from pathlib import Path
import json,hashlib,datetime
R=Path(__file__).resolve().parents[1]
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows=[]
for a,b in [('MAIN_001','MAIN_002'),('MAIN_002','MAIN_003'),('C_002','C_003'),('C_003','C_004')]:
 for e in load(R/'results/frozen'/a/'FROZEN_MANIFEST.json')['files']:
  p=R/'results/frozen'/b/e['path'];rows.append({'prior':a,'later':b,'path':e['path'],'equal':p.is_file() and sha(p)==e['sha256']})
first=[]
for number in ['003','004']:
 a=R/f'reviews/C{number}_FIRST_REPORT_FROZEN/FIRST_REPORT_{number}.md';b=R/f'results/frozen/C_{number}/FIRST_REPORT_{number}.md'
 first.append({'review':f'C_{number}','equal_pre_reply_snapshot':a.read_bytes()==b.read_bytes(),'sha256':sha(a)})
live=[]
for e in load(R/'runtime/COORDINATOR_READ_RECEIPT_006.json')['files']:
 p=R/'results/frozen/C_004'/Path(e['path']).name
 live.append({'file':p.name,'read_sha256':e['sha256'],'frozen_sha256':sha(p),'equal':sha(p)==e['sha256']})
mainread=load(R/'runtime/COORDINATOR_READ_RECEIPT_007.json')
mainproof=R/'results/frozen/MAIN_003/PERSONAL_CONFLUENCE_003.md'
maincheck={'read_sha256':mainread['sha256'],'frozen_sha256':sha(mainproof),'equal':sha(mainproof)==mainread['sha256'],'final_decision_result_case_files':'Also actually read in full after freeze; no final completion inferred from the live proof.'}
warn=[]
for p in sorted((R/'runtime/dispatches').glob('*/stderr.log')):
 lines=p.read_text(encoding='utf-8',errors='replace').splitlines()
 durable=[x for x in lines if 'durable rollout' in x or 'project durable' in x]
 warn.append({'stage':p.parent.name,'stderr_sha256':sha(p),'durable_projection_warning_count':len(durable),'durable_projection_lines':durable,'other_warning_line_count':sum('WARN' in x for x in lines)-sum('WARN' in x for x in durable),'cause':'UNKNOWN; no database or service repair attempted','memory_success_inferred':False})
report={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'previous_native_result_files':rows,'all_previous_files_unchanged':all(x['equal'] for x in rows),'first_reports':first,'all_primary_reports_unchanged':all(x['equal_pre_reply_snapshot'] for x in first),'C004_live_proof_reads_equal_frozen':live,'all_C004_live_reads_equal':all(x['equal'] for x in live),'MAIN003_live_proof_read_equal_frozen':maincheck,'native_persistence_warnings':warn,'old_R001_missing_plaintext_recreated':False,'native_memory_restored_or_append_claimed':False,'mathematical_acceptance_from_hashes':False}
with (R/'FINAL_PRESERVATION_AND_PERSISTENCE_AUDIT.json').open('x',encoding='utf-8') as f:json.dump(report,f,ensure_ascii=False,indent=2);f.write('\n')
assert report['all_previous_files_unchanged'] and report['all_primary_reports_unchanged'] and report['all_C004_live_reads_equal'] and maincheck['equal']
print(json.dumps({'prior_files_checked':len(rows),'all_preserved':True,'first_reports_preserved':True,'native_warning_stages':[e['stage'] for e in warn if e['durable_projection_warning_count']]}))
