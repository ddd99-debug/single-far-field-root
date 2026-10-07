"""Exact Bernstein whole-sphere norms of actual two segment material velocities."""
from fractions import Fraction as F
from math import comb,isqrt
from pathlib import Path
import json
P=Path(__file__).resolve().parent
beta1p=list(map(F,['.1010388239708876','.24435517818900607','.02077310557637992','-.2','-.2','-.2','-.2','-.2','-.2']))
beta1m=list(map(F,['-.2','.6602796505357917','-.2','-.2','-.2','-.2','-.2','-.2','1.8']))
row=json.loads((P.parents[2]/'phase_074/UPDATED_FINITE_RESPONSE.json.review_fixture.json').read_text())['rows'][1]
beta2p=list(map(F,row['plus_control'])); beta2m=list(map(F,row['minus_control']))
def deriv(a):return [(len(a)-1)*(a[j+1]-a[j]) for j in range(len(a)-1)]
def prod(a,b):
 m=len(a)-1;n=len(b)-1
 return [sum((a[i]*b[k-i]*F(comb(m,i)*comb(n,k-i),comb(m+n,k)) for i in range(max(0,k-n),min(m,k)+1)),F(0)) for k in range(m+n+1)]
def add(a,b):
 assert len(a)==len(b)
 return [x+y for x,y in zip(a,b)]
def half(a):
 left=[a[0]];right=[a[-1]]
 while len(a)>1:
  a=[(x+y)/2 for x,y in zip(a,a[1:])];left.append(a[0]);right.append(a[-1])
 return left,list(reversed(right))
def absbound(a,depth=9):
 cells=[a]
 for _ in range(depth):cells=[x for c in cells for x in half(c)]
 lo=max(abs(c[0]) for c in cells);lo=max(lo,abs(cells[-1][-1]))
 hi=max(abs(v) for c in cells for v in c)
 return lo,hi
def sqrtbound(x,upper):
 den=10**12;n=isqrt((x.numerator*den**2)//x.denominator)
 return F(n+int(upper and F(n,den)**2<x),den)
def rec(x):return {'numerator':str(x.numerator),'denominator':str(x.denominator),'display':float(x)}
def norms(a):
 d=deriv(a);dd=deriv(d)
 q=prod([F(0),F(1,2),F(0)],prod(d,d))
 az=[-x/2 for x in prod([F(-1),F(1)],d)]
 mer=add(prod([F(0),F(1,2),F(0)],dd),az)
 z=absbound(a);g2=absbound(q);g=(sqrtbound(g2[0],False),sqrtbound(g2[1],True))
 azb=absbound(az);merb=absbound(mer)
 h=(max(azb[0],merb[0]),max(azb[1],merb[1]))
 return {'C0':z,'C1':(max(z[0],g[0]),max(z[1],g[1])),'C2':(max(z[0],g[0],h[0]),max(z[1],g[1],h[1]))}
segments=[]
for name,p,m in [('0_to_beta1',beta1p,beta1m),('beta1_to_beta2',[x-y for x,y in zip(beta2p,beta1p)],[x-y for x,y in zip(beta2m,beta1m)])]:
 sides=[norms(p),norms(m)]
 ns={k:(max(s[k][0] for s in sides),max(s[k][1] for s in sides)) for k in ['C0','C1','C2']}
 segments.append({'segment':name,'norms':ns})
total={k:(sum(s['norms'][k][0] for s in segments),sum(s['norms'][k][1] for s in segments)) for k in ['C0','C1','C2']}
out={'scope':'Whole angular norm and exact path-integrated costs for the original actual Bernstein coefficient segments, not a new PDE correction or finite angular fit. Max pair norm; C2 uses geodesic Hessian operator norm.', 'dyadic_subdivision_depth':9,'segments':[{'segment':s['segment'],'norms':{k:{'lower':rec(v[0]),'upper':rec(v[1])} for k,v in s['norms'].items()}} for s in segments],'total':{k:{'lower':rec(v[0]),'upper':rec(v[1])} for k,v in total.items()}}
(P/'CUMULATIVE_COSTS.json').write_text(json.dumps(out,indent=2))
print(json.dumps({'segments':[{'segment':s['segment'],'norms':{k:list(map(float,v)) for k,v in s['norms'].items()}} for s in segments],'total':{k:list(map(float,v)) for k,v in total.items()}},indent=2))
