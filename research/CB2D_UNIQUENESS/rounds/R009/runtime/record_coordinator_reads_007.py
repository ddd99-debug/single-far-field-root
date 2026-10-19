from pathlib import Path
import json,hashlib,datetime
ROOT=Path(__file__).resolve().parents[1]
old=json.loads((ROOT/'results/coordinator/READ_LEDGER_006.json').read_text(encoding='utf-8'))
prior={('MAIN_003' if x['role']=='generation' else x['role']+'_003'):x for x in old['files']}
expected={'MAIN_003':'25da61f1b1e44d9f2e3f05c876ef7648ff6af31642e23a5be669c4aa83701ea9','A_003':'6180f34b6b086d16cd07b537a874bdebb470ac6ea590b4fdb4e1636e38e62bd0','B_003':'d07164cb06cc4fd94f4f27d7e6bffdc66e770d22c3d0b9d50d723cdf7de6cffe','C_003':'3a1ccdf47932c9385834f65070145773fa6f53b4adf1f9430f15f10b7be6a852'}
rows=[]
for stage,sha in expected.items():
 p=ROOT/'results/frozen'/stage/'PERSONAL_DERIVATION_003.md';b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==sha
 same=sha==prior[stage]['sha256']
 rows.append({'stage':stage,'path':p.relative_to(ROOT).as_posix(),'bytes':len(b),'sha256':sha,'same_as_preseal_full_read':same,'scope':('Full preseal read in READ_LEDGER_006; final frozen bytes now confirmed identical.' if same else 'Full final frozen text reread visibly after freeze, individually without output truncation. B: 26399 bytes; C: 26354 bytes including complete piecewise Green jump calculation.'),'independent_acceptance':False})
out={'recorded_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'reader':'outer coordinator /root','files':rows,'note':'Earlier combined read exceeded outer output budget; no full-read credit was assigned to that truncated output. Both changed proofs subsequently reread separately in full.'}
with (ROOT/'results/coordinator/READ_LEDGER_007.json').open('x',encoding='utf-8') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
print(json.dumps({'frozen_final_bodies_covered':len(rows),'new_independent_acceptance':False}))
