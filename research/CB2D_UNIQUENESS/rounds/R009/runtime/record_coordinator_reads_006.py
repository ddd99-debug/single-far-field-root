from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
rows=[]
expected={'generation':23384,'A':25452,'B':26202,'C':24322}
for role,size in expected.items():
 sub='R009_MAIN' if role=='generation' else 'R009_'+role
 p=ROOT/'native'/role/'results'/sub/'PERSONAL_DERIVATION_003.md';b=p.read_bytes()
 assert len(b)==size,'Body changed since visible full-text read; inspect the change before recording it'
 rows.append({'role':role,'path':p.relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'scope':'Full visible mathematical body read by outer coordinator; author stage not yet frozen at this read. Compare final frozen hash before inheriting this coverage.'})
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','independent_acceptance':False,'files':rows}
with (ROOT/'results/coordinator/READ_LEDGER_006.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'full_bodies':len(rows),'not_frozen_at_read':True}))
