from pathlib import Path
import sys,importlib.util,json
from decimal import Decimal as D,getcontext
from math import factorial,comb
sys.dont_write_bytecode=True
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
old=p.parent/'phase_017'
spec=importlib.util.spec_from_file_location('p18old',old/'c2lib.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
getcontext().prec=300
root=json.loads((old/'C2_ROOT.json').read_text(encoding='utf-8'))
u=D(root['iterations'][-1][0]);eq=m.Eq(200);hs,C=eq.run(u)
cs=C[1][1];sn=-C[1][0];norm=(cs*cs+sn*sn).sqrt();cs/=norm;sn/=norm
h=[cs*x+sn*y for x,y in zip(hs[0],hs[1])]
q=m.a/m.b;typ=m.b/q;delta=eq.be-eq.al*q**3;K=-eq.be/(m.eps*eq.ga*delta*q)
def df(n):
 r=1
 for j in range(n,0,-2):r*=j
 return D(r)
def kap(n):return [-(u*sn+m.eps*cs),u*cs-m.eps*sn,u*sn+m.eps*cs,-u*cs+m.eps*sn][n%4]
def laurent(n):return sum(h[n+2*j]*D(comb(2*(n+j),n+j))*D(comb(2*j,j))/D(4)**(n+2*j) for j in range((len(h)-1-n)//2+1))
rows=[]
for n in [60,61,100,101,140,141,180,181]:
 pred=K*kap(n)*typ**n/df(2*n-1)
 lp=K*kap(n)*(typ/2)**n/D(factorial(n))
 rows.append({'n':n,'h_ratio':str(h[n]/pred),'laurent_ratio':str(laurent(n)/lp),'kappa':str(kap(n))})
out={'scope':'Finite diagnostic only; no interval/root/infinite residual claim. Infinite asymptotics are proved separately. N=200, no cutoff escalation.','u':str(u),'cos_chi':str(cs),'sin_chi':str(sn),'type_C':str(typ),'K':str(K),'q':str(q),'rows':rows}
(p/'PROBE.json').write_bytes(json.dumps(out,indent=2).encode('utf-8'));print(json.dumps(out))
