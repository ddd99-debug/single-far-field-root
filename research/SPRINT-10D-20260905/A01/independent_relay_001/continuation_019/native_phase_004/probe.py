"""Diagnostic only: complete first-field coefficient enclosures sampled at midpoints.
The omitted infinite tail is NOT certified by this floating-point probe.
"""
from pathlib import Path
import json,math,cmath
p=Path(chr(92)*2+'?'+chr(92)+str(Path(__file__).resolve().parent))
old=p.parent/'phase_002_complex_dipole'
c=json.loads((old/'TAIL_CORE_CERTIFICATE.json').read_text())
a=float(c['a']['bracket'][0]); b=float(c['b']['bracket'][0])
H={r['index']:complex(sum(map(float,r['enclosure']['re']))/2,sum(map(float,r['enclosure']['im']))/2) for r in c['H2_through_H65_enclosures']}
G={l:H.get(l,0)-H.get(l+2,0) for l in range(2,66)}
def jy(x,n):
 j=[]
 lead=1.
 for l in range(n+1):
  if l:lead*=x/(2*l+1)
  term=1.; sm=1.
  for q in range(1,150):
   term*=-x*x/(2*q*(2*l+2*q+1)); sm+=term
   if abs(term)<1e-18*max(1,abs(sm)):break
  j.append(lead*sm)
 y=[-math.cos(x)/x,-math.cos(x)/(x*x)-math.sin(x)/x]
 for l in range(1,n):y.append((2*l+1)*y[l]/x-y[l-1])
 return [complex(j[l],y[l]) for l in range(n+1)]
ha=jy(a,65);hb=jy(b,65);t=[hb[l]/ha[l] for l in range(66)]
def pd(mu,n):
 v=[[1.,0.,0.,0.],[mu,1.,0.,0.]]
 for l in range(1,n):
  v.append([((2*l+1)*(mu*v[l][d]+(d*v[l][d-1] if d else 0))-l*v[l-1][d])/(l+1) for d in range(4)])
 return v
rows=[]
for mu in [0.,.2,.4,.6,-.2,-.4,-.6]:
 P=pd(mu,65)
 aa=-sum(G[l]*P[l][2] for l in G)/(a*math.cos(a))
 ap=-sum(G[l]*P[l][3] for l in G)/(a*math.cos(a))
 bb=-sum(t[l]*G[l]*P[l][2] for l in G)/(b*math.cos(b))
 bp=-sum(t[l]*G[l]*P[l][3] for l in G)/(b*math.cos(b))
 def L(x,xp,y,yp):return (1-mu*mu)*xp*yp-mu*(xp*y+x*yp)-x*y
 A=L(aa,ap,aa,ap);B=L(aa,ap,bb,bp);C=L(bb,bp,bb,bp)
 rat=B*B/(A*C)
 rows.append({'mu':mu,'alpha_a':[aa.real,aa.imag],'alpha_a_prime':[ap.real,ap.imag],'alpha_b':[bb.real,bb.imag],'alpha_b_prime':[bp.real,bp.imag],'asymptotic_angle_ratio':[rat.real,rat.imag]})
out={'scope':'floating midpoint diagnostic only, no infinite-tail or interval claim','rows':rows}
(p/'probe.json').write_text(json.dumps(out,indent=2),encoding='utf-8'); print(json.dumps(out,indent=2))
