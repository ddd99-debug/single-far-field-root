"""Outward rational whole-wall certificate for current derivative and new endpoint."""
from interval_support import *
import sys
from functools import lru_cache
hconstants=lru_cache(maxsize=None)(hconstants)
data=json.loads((out/'REPAIR_RESPONSE.json').read_text(encoding='utf-8'))
def decode(z):return [C(dec(c[0]),dec(c[1])) for c in z]
def jets(beta,x0,co,wco=None,eta=None):
 M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 xj=jc(x0);xj[1]=C(1)
 rj=radial_jet(pw,x0);ir=ji(rj);eir=je(js(rj,C(0,1)))
 p=je(js(jm(rj,xj),C(0,1)))
 R=[js(jm(eir,ir),C(0,-1)/hc[0]),js(jm(eir,ja(ir,js(jm(ir,ir),C(0,1)))),-C(1)/hc[1])]
 Ps=[jc(1),xj]
 for n in range(1,M):
  R.append(ja(js(jm(ir,R[-1]),(2*n+1)*hc[n]/hc[n+1]),js(R[-2],-hc[n-1]/hc[n+1])))
  Ps.append(js(ja(js(jm(xj,Ps[-1]),2*n+1),js(Ps[-2],-n)),I.rat(1,n+1)))
 if wco is None:
  val=p
  for n in range(M+1):val=ja(val,js(jm(R[n],Ps[n]),co[n]))
  return val
 ur=js(jm(xj,p),C(0,1));wv=jzero()
 for n in range(M+1):
  dr=jm(ja(jc(C(0,1)),js(ir,-1)),R[0]) if n==0 else ja(js(R[n-1],hc[n-1]/hc[n]),js(jm(ir,R[n]),-(n+1)))
  ur=ja(ur,js(jm(dr,Ps[n]),co[n]));wv=ja(wv,js(jm(R[n],Ps[n]),wco[n]))
 epw=radial_power(eta);epw[0]=epw[0]-6
 ej=radial_jet(epw,x0)
 return ja(wv,jm(ej,ur))
def radial_derivative_majorant(co):
 K=I(3)
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):
   term=I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
   pol=pol+term*(1+I.rat(5*(m+1),28))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  K=K+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return K
records=[];start=time.time()
for mode in ['derivative','endpoint']:
 for side in range(2):
  if mode=='derivative':
   beta=[dec(v) for v in data['current_beta_strings'][side*9:(side+1)*9]]
   co=decode(data['base'][side]['coeffs']);wco=decode(data['selected_derivative_coeffs'][side]);eta=[dec(v) for v in data['eta_rational'][side*9:(side+1)*9]]
   etaH=max(Fraction(v) if Fraction(v)>=0 else -Fraction(v) for v in data['eta_rational'][side*9:(side+1)*9])
   etaK=dec(str(etaH))*I.rat(65**8,64**8)
   K=cauchy_bound(wco,hconstants(len(wco)-1))-2+etaK*radial_derivative_majorant(co)
  else:
   row=data['rows'][-1];beta=[dec(v) for v in row['beta_rational'][side*9:(side+1)*9]];co=decode(row['shapes'][side]['coeffs']);wco=None;eta=None
   K=cauchy_bound(co,hconstants(len(co)-1))
  ratio=I.rat(64,CELLS);rem=K*power(ratio,NJ+1)/(1-ratio)
  drem=K*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
  mv=0;md=0;delta=I.rat(1,CELLS)
  for cell in range(CELLS):
   x0=I.rat(2*cell+1-CELLS,CELLS);val=jets(beta,x0,co,wco,eta)
   vb=sum((crabs(v)*power(delta,j) for j,v in enumerate(val)),I())+rem
   db=sum((crabs(val[j])*j*power(delta,j-1) for j in range(1,NJ+1)),I())+drem
   mv=max(mv,vb.h);md=max(md,db.h)
  rec={'mode':mode,'side':['plus','minus'][side],'K':K.record(),'sup_value':I(0,mv,True).record(),'sup_dmu':I(0,md,True).record(),'tail_value':rem.record(),'tail_dmu':drem.record(),'elapsed_seconds':time.time()-start}
  records.append(rec);print(json.dumps(rec),flush=True)
  (out/'REPAIR_WALL_CERTIFICATE.json').write_text(json.dumps({'scope':'outward integer rational Taylor jets whole meridian incl poles and complex Cauchy tails','records':records},indent=2),encoding='utf-8')
