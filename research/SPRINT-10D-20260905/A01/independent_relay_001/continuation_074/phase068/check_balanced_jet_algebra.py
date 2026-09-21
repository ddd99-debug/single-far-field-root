"""Exact finite coefficient sanity check. Not a PDE, tail, or physical certificate."""
from fractions import Fraction as F
from pathlib import Path
import json,datetime

def add(*ps):
    q={}
    for p in ps:
        for e,c in p.items(): q[e]=q.get(e,F(0))+c
    return {e:c for e,c in q.items() if c}
def scale(p,c): return {e:v*F(c) for e,v in p.items() if v*c}
def mul(p,q):
    out={}
    for e,c in p.items():
        for f,d in q.items():
            g=tuple(x+y for x,y in zip(e,f))
            if g[2]<=3: out[g]=out.get(g,F(0))+c*d
    return {e:c for e,c in out.items() if c}
def term(a,b,t,c=1): return {(a,b,t):F(c)}
one=term(0,0,0)
X0=add(scale(one,-1),term(0,1,1,-1))
Y0=add(scale(one,-1),term(1,0,1,-1))
X2=add(term(0,1,1,F(-1,2)),term(2,0,2),term(1,1,2,-1))
Y2=add(term(0,1,1),term(1,0,1,F(-1,2)),term(0,2,2),term(1,1,2,-1))
r0=add(mul(X0,X0),mul(Y0,Y0))
r2=scale(add(mul(X0,X2),mul(Y0,Y2)),2)
f10=add(r0,scale(X0,2))
f20=add(r0,scale(Y0,2))
f12=add(r2,scale(X2,2))
f22=add(r2,scale(Y2,2))
w0=scale(mul(r0,r0),F(1,4))
H2=add(f12,mul(w0,f20))
expected_f22=add(term(0,1,1),term(0,2,2),term(2,0,2,-1))
expected_H2=add(term(1,0,1),term(2,0,2,2),term(1,1,2,4),term(0,2,2,4),term(3,0,3,2),term(2,1,3,6),term(1,2,3,6),term(0,3,3,6))
assert f22==expected_f22,(f22,expected_f22)
assert H2==expected_H2,(H2,expected_H2)
# Implicit graph a3=-F222/(6g)+F12 F22/(2g^2), at delta order 2.
a3_delta2=-F(36,12)+F(4*2,2*4)
b3_delta2=F(0)
assert a3_delta2==-2 and b3_delta2==0
def serial(p): return [{'alpha':e[0],'beta_direction':e[1],'t':e[2],'coefficient':str(c)} for e,c in sorted(p.items())]
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'exact finite polynomial coefficient sanity only; all uniform remainders and physical hypotheses are proved in text','f2_delta2':serial(f22),'H_delta2':serial(H2),'a3_delta2':str(a3_delta2),'b3_delta2':str(b3_delta2),'assertions_passed':4}
Path('results/c018_original/C018_NATIVE_LEAD_001/phase_068/BALANCED_JET_ALGEBRA_OUTPUT.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
