from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1];F=ROOT/'results/frozen/MAIN_005'
specs=[('FINAL_MATHEMATICAL_ADJUDICATION_005.md','FULL_FINAL_FROZEN_TEXT_READ','006688d2a15a3b8542b7badd27ed2c8ade9b536f1afeaa201c4004f06679ece0'),('RESULT_005.md','FULL_FINAL_FROZEN_TEXT_READ','131e79f2c4758a60ad02783ea2e395d62f63b2ccc1b6d99cecdb500664dff4ae'),('STATE_DELTA_005.json','FULL_FINAL_FROZEN_METADATA_READ',None),('READ_LEDGER_005.json','PARTIAL_TEXT_READ_PLUS_STRUCTURED_METADATA_VALIDATION; raw metadata output was truncated; not counted as new proof reads',None)]
rows=[]
for name,scope,sha in specs:
 b=(F/name).read_bytes();h=hashlib.sha256(b).hexdigest()
 if sha:assert h==sha
 rows.append({'path':(F/name).relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':h,'read_scope':scope,'independent_acceptance':False})
ledger=json.loads((F/'READ_LEDGER_005.json').read_text(encoding='utf-8'))
checks={'actual_input_checks':all(x['match'] for x in ledger['actual_input_checks']),'role_manifest_subset_checks':all(x['matches_role_manifest'] for x in ledger['role_manifest_subset_checks']),'prior_output_integrity':all(x['unchanged'] for x in ledger['prior_output_integrity']),'verified_prior_read_reuse':all(x['hash_matches_prior'] for x in ledger['verified_prior_read_reuse'])};assert all(checks.values())
obj={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','files':rows,'structured_metadata_checks':checks,'adjudication':'Retain D/CHECKPOINT, zero actual excluded classes; no T/S/I, no full branch acceptance; reviewer additions retain unreviewed boundary. No alteration to old reports or MAIN004 pending record.'}
with (ROOT/'results/coordinator/READ_LEDGER_011.json').open('x',encoding='utf-8') as f:json.dump(obj,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'files':len(rows),'metadata_checks':checks}))
