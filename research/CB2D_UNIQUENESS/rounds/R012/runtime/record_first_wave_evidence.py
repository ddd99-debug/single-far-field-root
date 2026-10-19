from pathlib import Path
import json,hashlib,datetime
R=Path(__file__).resolve().parents[1]
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
paths=[
'results/frozen/MAIN_001/PERSONAL_DERIVATION_001.md',
'results/frozen/A_001/PERSONAL_DERIVATION_001.md',
'results/frozen/A_001/AUTHOR_SELFCHECK_001.md',
'results/frozen/B_002/PERSONAL_DERIVATION_002.md',
'results/frozen/C_002/PERSONAL_DERIVATION_002.md',
'results/frozen/C_002/NONLEADING_CHALLENGE_002.md',
'results/frozen/C_002/GLUING_CALIBRATION_ADDENDUM_002.md']
rows=[]
for name in paths:
    b=(R/name).read_bytes();rows.append({'path':name,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'scope':'full final frozen text actually read by outer coordinator; not a fresh full-branch independent audit'})
with (R/'runtime/COORDINATOR_READ_RECEIPT_003.json').open('x',encoding='utf-8') as f:
    json.dump({'at_utc':now,'prior_live_A_read_not_silently_reused':'A final bytes changed; final proof was read again in full','files':rows},f,ensure_ascii=False,indent=2);f.write('\n')
warnings=[]
for stage in ['MAIN_001','A_001','B_001','C_001','B_002','C_002']:
    p=R/'runtime/dispatches'/stage/'stderr.log';b=p.read_bytes();lines=b.decode('utf-8',errors='replace').splitlines()
    projection=[x for x in lines if 'failed to project durable rollout' in x]
    warnings.append({'stage':stage,'stderr_bytes':len(b),'stderr_sha256':hashlib.sha256(b).hexdigest(),'history_projection_warning_count':len(projection),'first_projection_warning':projection[0] if projection else None})
with (R/'runtime/NATIVE_PERSISTENCE_WARNINGS_001.json').open('x',encoding='utf-8') as f:
    json.dump({'at_utc':now,'scope':'actual first-wave stderr observations; cause UNKNOWN; no database or shared-service repair attempted','identity_basis':'actual native thread.started and supported original binding interfaces, separately recorded','fixed_file_archiving_is_not_native_memory_success':True,'stages':warnings},f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'reads':len(rows),'warning_stages':[x['stage'] for x in warnings if x['history_projection_warning_count']]}))
