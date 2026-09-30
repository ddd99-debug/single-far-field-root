"""UNVALIDATED all-smooth radial tube estimate using exact trial reciprocity.
Sampling helps choose a later rigorous tube certificate; no sampling is certified.
"""
import json,math,cmath,time
from pathlib import Path
import adjoint_probe as a
O=Path(__file__).resolve().parent
s=json.loads((O/'ADJOINT_PROBE.json').read_text());wc=a.dec(s['w_coefficients'])
x,w=a.gauss(240);ha=a.hankels(6,72)
def expansion(mu,r,co,regular=False):
 p,dp=a.legd(mu,len(co)-1)
 v=[a.jn(n,r) for n in range(len(co))] if regular else a.hankels(r,len(co)-1)
 v1=([-v[1]] if regular else [(1j-1/r)*v[0]])+[v[n-1]-(n+1)/r*v[n] for n in range(1,len(co))]
 v2=[-2*v1[n]/r-(1-n*(n+1)/(r*r))*v[n] for n in range(len(co))]
 return (sum(c*t*l for c,t,l in zip(co,v,p)),sum(c*t*l for c,t,l in zip(co,v1,p)),sum(c*t*l for c,t,l in zip(co,v,dp)),sum(c*t*l for c,t,l in zip(co,v2,p)),sum(c*t*l for c,t,l in zip(co,v1,dp)))
def translate(c):
 return [(2*n+1)/2*sum(wi*cmath.exp(-1j*c*t)*sum(z*a.leg(t,24)[j] for j,z in enumerate(wc)).conjugate()*a.leg(t,60)[n] for wi,t in zip(w,x)) for n in range(61)]
records=[]
for H in [.05,.1,.15,.2,.25,.3,.4,.5]:
 for Lfactor in [1,2,4,8]:
  L=Lfactor*H;total=0;ss=[]
  for sh in s['shapes']:
   c=sh['center_z'];co=[v/h for v,h in zip(a.dec(sh['forward_coefficients']),ha)];ao=[v/h for v,h in zip(a.dec(sh['adjoint_coefficients']),ha)]
   bi=[4*math.pi*(-1j)**n*z for n,z in enumerate(translate(c))]
   GP=VW=GW=NT=0
   for mu,wi in zip(x,w):
    r0,rp=a.radial(mu,sh['beta']);st=math.sqrt(1-mu*mu);m=(r0+H)*math.sqrt((r0+H)**2+(abs(rp)*st+L)**2)
    Ar=Br=Dn=Nr=0
    for u in range(17):
     r=r0-H+2*H*u/16
     po=expansion(mu,r,co);qq=cmath.exp(1j*(c+r*mu));pr=po[1]*cmath.exp(1j*c)+1j*mu*qq
     vo=expansion(mu,r,ao);vi=expansion(mu,r,bi,True);v=[t+u for t,u in zip(vo,vi)]
     Ar=max(Ar,abs(pr));Br=max(Br,abs(v[1]));Dn=max(Dn,st*abs(v[4]+rp*v[3]));Nr=max(Nr,math.sqrt(abs(v[1])**2+(1-mu*mu)*abs(v[2])**2/r**2))
    GP+=2*math.pi*wi*m*(H*Ar)**2;VW+=2*math.pi*wi*m*(H*Br)**2
    GW+=2*math.pi*wi*m*((H*Dn+L*Br)/5.8)**2;NT+=2*math.pi*wi*m*Nr**2
   vals=[math.sqrt(v) for v in [GP,VW,GW,NT]];cost=vals[0]*(vals[3]+8*vals[2]+7*vals[1]);total+=cost
   ss.append(dict(side=sh['side'],GP=vals[0],VW=vals[1],GW=vals[2],NT=vals[3],cost=cost))
  rec=dict(H=H,gradient_budget=L,lower_pairing=s['real_pairing']-total,side=ss);records.append(rec);print(json.dumps(rec),flush=True)
(O/'NONLINEAR_TUBE_PROBE.json').write_text(json.dumps({'status':'UNVALIDATED_SAMPLING','records':records},indent=2))
