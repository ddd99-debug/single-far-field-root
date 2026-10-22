#!/usr/bin/env python3
"""Derive an explicit weighted derivative certificate for all symbolic n.
Mathematical input: this session's own density_difference.txt only.
"""
from pathlib import Path
import sympy as S
import json
OUT=Path(__file__).resolve().parent
n=S.Symbol('n',integer=True,positive=True);k2=S.Symbol('k2',real=True)
names=['x','y','tau','a','b','c','d1','e','f','g','d2','ell','zeta']
J={nm:[S.Symbol(nm if j==0 else nm+str(j),real=True) for j in range(6)] for nm in names}
local={str(v):v for seq in J.values() for v in seq};local.update(n=n,k2=k2)
varmap={v:J[nm][j+1] for nm in names for j,v in enumerate(J[nm][:-1])}
x,y,tau,a,b,c,d1,e,f,g,d2,ell,zeta=[J[z][0] for z in names]
def cl(q):return S.cancel(S.expand(q))
def ds(q):return S.expand(sum(S.diff(q,v)*varmap[v] for v in q.free_symbols if v in varmap))
def W(q):return cl(ds(q)+(2*(b+f)/tau-J['tau'][1]/tau)*q)
diff=S.sympify((OUT/'density_difference.txt').read_text(),locals=local)
Q=n*tau*(a*a-e*e)/2+(ds(a*e)+(J['a'][1]*x-J['e'][1]*y)/2+(J['b'][1]-J['f'][1])/4)/(n+3)
res=cl(diff-W(Q));steps=[]
for nm in ['a','e','b','f','x','y']:
    co=cl(S.diff(res,J[nm][1]))
    assert all(z not in co.free_symbols for seq in J.values() for z in seq[1:])
    if co!=0:
        qq=cl(S.integrate(co,J[nm][0]))
        steps.append({'variable':nm,'coefficient':str(co),'primitive_added':str(qq)})
        Q=cl(Q+qq);res=cl(res-W(qq))
co=cl(S.diff(res,J['tau'][1]))
if co!=0:
    qq=cl(tau*S.integrate(co/tau,tau))
    steps.append({'variable':'tau','coefficient':str(co),'primitive_added':str(qq)})
    Q=cl(Q+qq);res=cl(res-W(qq))
(OUT/'weighted_primitive.txt').write_text(str(S.factor(Q))+'\n')
(OUT/'weighted_remainder.txt').write_text(str(S.factor(res))+'\n')
(OUT/'weighted_steps.json').write_text(json.dumps(steps,indent=2))
print('Q =',S.factor(Q),flush=True)
print('remainder =',S.factor(res),flush=True)
print('identity verified =',res==0,flush=True)
assert res==0
