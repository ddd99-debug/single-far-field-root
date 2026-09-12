"""Minimal full-tail velocity certificate for the new affine crossing test."""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
ns={'__file__':str(p/'core.py'),'__name__':'core_for_velocity'}
exec(compile((p/'core.py').read_text(encoding='utf-8'),str(p/'core.py'),'exec'),ns)
R,C,F,rat,D=map(ns.get,['R','C','F','rat','D'])
fact=ns['factorial'];a,b=ns['a'],ns['b'];X=ns['xtail'];T=ns['t']
H={l:ns['core_exact'][l-2] for l in range(2,66)}
for l in [66,67]:
 e=(R(X)*rat(F(16**l,fact(l)))).hi;H[l]=C(R(-e,e),R(-e,e))
G={l:H[l]-H[l+2] for l in range(2,66)}
def deriv(l,m):
 if l<m or (l-m)%2:return F(0)
 return F((-1)**((l-m)//2)*fact(l+m),2**l*fact((l-m)//2)*fact((l+m)//2))
assert F(16,67)*F(70,69)**6<F(1,3)
Ev=(20*R(X)*rat(F(16**66*69**6,fact(66)))).hi
sa,ca=ns['sincos'](a);sb,cb=ns['sincos'](b)
vals={}
for label,den,tt in [('a',a*ca,[C(1)]*70),('b',b*cb,T)]:
 assert den.sq().lo>D('.81')
 z=-sum((tt[l]*G[l]*C(rat(deriv(l,2))) for l in G),C())/C(den)
 vals[label]=C(z.re+R(-Ev,Ev),z.im+R(-Ev,Ev))
gap=C(b)*vals['b']-C(a)*vals['a']
assert gap.re.lo>D(711) and gap.im.lo>D(185)
out={'scope':'Exact full-tail canonical latitude velocity difference; no coefficient truncation assumption', 'tail_X':str(X),'tail_velocity_each_component':str(Ev),'alpha':{k:v.ser() for k,v in vals.items()},'Ab_minus_Aa':gap.ser(),'all_assertions_passed':True}
(p/'v.json').write_bytes(json.dumps(out,indent=2).encode('utf-8'))
print(json.dumps(out,indent=2))
