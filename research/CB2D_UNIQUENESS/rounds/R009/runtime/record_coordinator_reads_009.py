from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
expected={
'native/generation/results/R009_MAIN/PERSONAL_CONFLUENCE_004.md':'953f8f8eb560e452212afdf0370a0071662a9711f2105e4e4585e6e42d2625a5',
'native/R2/results/R009_R2/PERSONAL_RECONSTRUCTION_004.md':'80e27493b8b1e95d4c1d539701e41ed43ca0dad3662af4800b7f17dc6a5e0546'}
rows=[]
for rel,sha in expected.items():
 b=(ROOT/rel).read_bytes();assert hashlib.sha256(b).hexdigest()==sha
 rows.append({'path':rel,'bytes':len(b),'sha256':sha,'scope':'Full visible text read from one byte snapshot with hash, no output truncation. Stage still running; compare final frozen hash before retaining full-read coverage.','independent_acceptance':False})
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','files':rows,'read_failure_preserved':{'action':'first read-only Python print of MAIN004','exit_code':1,'reason':'UnicodeEncodeError: GBK stdout could not encode superscript character','mutation':False,'correction':'Reread same bytes with Python -X utf8; successful full visible output and hash.'}}
with (ROOT/'results/coordinator/READ_LEDGER_009.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'preseal_full_texts':len(rows)}))
