from pathlib import Path
import hashlib,json,datetime
r=Path(__file__).resolve().parents[1]
files=[
 ('results/frozen/MAIN_002/MAIN002/PERSONAL_DERIVATION.md','FULL: personally checked weak translated-source pairing, all contact/tangency terms, signs, frozen Fourier source and both true source changes; no independent acceptance'),
 ('results/frozen/MAIN_002/MAIN002/EXECUTION_NOTES.md','FULL actual display/edit failures and no-replay record'),
 ('results/frozen/MAIN_002/MAIN002/RESULT.md','FULL classification and limited route decision'),
 ('results/frozen/P_002/P002/PERSONAL_DERIVATION.md','FULL: conjugated square and factor 4 tau, both material normals, all real phases, large-weight compatibility, nonzero outgoing derivative wall terms and growing cap; no independent acceptance'),
 ('results/frozen/P_002/P002/WORKING_RECORD.md','FULL route selection and scope record'),
 ('results/frozen/P_002/P002/RESULT.md','FULL conditional-screen status and limited route decision'),
 ('results/frozen/P_002/P002/FAILURES_AND_SOURCES.json','FULL failure/source record; new BigInt arithmetic not a repair of missing P001 Python evidence'),
]
o={'at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'coordinator/root','independent_acceptance':False,'readings':[],'cross_stage_preservation':[]}
for rel,scope in files:
 b=(r/rel).read_bytes();o['readings'].append({'path':rel,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'scope':scope})
for before,after in [('MAIN_001','MAIN_002'),('P_001','P_002'),('R_001','R_002')]:
 a=json.loads((r/'results/frozen'/before/'FROZEN_MANIFEST.json').read_text())
 b=json.loads((r/'results/frozen'/after/'FROZEN_MANIFEST.json').read_text())
 lookup={x['path']:x for x in b['files']}
 bad=[x['path'] for x in a['files'] if x['path'] not in lookup or lookup[x['path']]['sha256']!=x['sha256'] or lookup[x['path']]['bytes']!=x['bytes']]
 o['cross_stage_preservation'].append({'before':before,'after':after,'prior_files':len(a['files']),'all_prior_bytes_equal':not bad,'mismatches':bad})
assert all(x['all_prior_bytes_equal'] for x in o['cross_stage_preservation'])
with (r/'results/COORDINATOR_READ_LEDGER_004.json').open('x',encoding='utf-8') as f:json.dump(o,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'full_read_files':len(files),'prior_packets_unchanged':True}))
