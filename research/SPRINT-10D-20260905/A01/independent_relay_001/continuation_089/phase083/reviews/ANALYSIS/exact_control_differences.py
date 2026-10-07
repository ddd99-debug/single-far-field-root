from pathlib import Path
from fractions import Fraction as F
import json
p=Path(__file__).resolve().parent/'early_snapshot'
base=json.loads((p/'CURRENT_00.json').read_text(),parse_float=str)
out=[]
for n in range(3):
    row=json.loads((p/f'UPDATE_{n:02}.json').read_text(),parse_float=str)
    new=row['new_response']; eta=[F(b)-F(a) for a,b in zip(base['beta'],new['beta'])]
    out.append({'step':n,'exact_eta_max':str(max(map(abs,eta))),'upper_half_excess':str(max(map(abs,eta))-F(1,2)),'indices_gt_half':[i for i,e in enumerate(eta) if abs(e)>F(1,2)],'float_eta_vs_exact_endpoint_max_difference':str(max(abs(e-F(f)) for e,f in zip(eta,row['eta']))),'beta_box_exact':all(F(-1,5)<=F(b)<=F(9,5) for b in new['beta'])})
    base=new
r={'scope':'Exact rational endpoint differences from frozen JSON decimal tokens, not approximate arithmetic','steps':out}
(p.parent/'EXACT_CONTROL_DIFFERENCES.json').write_text(json.dumps(r,indent=2))
print(json.dumps(r,indent=2))
