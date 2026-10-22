"""Exact full e3 reduction using both actual second-inverse coefficients.
Only pharos compute DEFAULT. Computational evidence; written proof separate.
"""
from pathlib import Path
import json
import sympy as s
src=Path(__file__).with_name('stage11b_round04_highcoeff_optimized.py').read_text()
exec(src.split('Vs=[{0:')[0])
loc={str(z):z for z in jets};loc.update(sym)
def read(name):
    z=json.loads(Path(__file__).with_name(name).read_text())['coefficients']
    return {int(p):s.sympify(vv,locals=loc) for p,vv in z.items()}
ee=read('stage11b_round05_highcoeff_ring_d5.json')
gg=read('stage11b_round05_second_ring_d5.json')
F2=s.expand(-gg[2]-gg[3]+4*gg[4])
F1=s.expand(-gg[1]-gg[2]+4*gg[3]-16*gg[4])
HH=6*a*a-e*e+(u*u-tau*tau)/4
free={K1:0,K2:0,dx(K1):0,dx(K2):0}
red=s.expand(ee[3].subs(free)+(a*a/2)*F1+(HH-I)*F2)
print('reduced terms',len(s.Add.make_args(red)),flush=True)
variables=[I,dx(I),dx(dx(I)),J,dx(J),V,dx(V)]
polyred=s.Poly(red,*variables)
lines=[]
for powers,co in polyred.terms():
    lines.append(str(powers)+' : '+str(s.factor(co)))
Path(__file__).with_suffix('.txt').write_text('\n\n'.join(lines)+'\n')
Path(__file__).with_suffix('.json').write_text(json.dumps({'F2':str(F2),'F1':str(F1),'reduced':str(red)},indent=2)+'\n')
print('saved reduction',len(lines),'groups',flush=True)
