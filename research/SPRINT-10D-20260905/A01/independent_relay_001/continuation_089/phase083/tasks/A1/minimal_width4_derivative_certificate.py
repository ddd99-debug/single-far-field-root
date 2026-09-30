"""Whole-wall exact certificate of the selected actual radial Jacobian source.
No sampled residual or inverse matrix is used as a proof bound.
Reuse the unchanged interval/jet arithmetic of phase074, loaded as source.
All file reads stay in the generation workspace; all writes stay in A1.
"""
from pathlib import Path
import json, math, hashlib, time
OUT=Path(__file__).resolve().parent
base_source=OUT/'minimal_width4_interval_jets.py'
exec(compile(base_source.read_text(encoding='utf-8'),str(base_source),'exec'),globals())
out=OUT
fixture=json.loads((OUT/'MINIMAL_WIDTH4_INPUT.json').read_text())
cur={s:{'control':d['current_control'],'coeffs':d['current_coeffs']} for s,d in fixture['sides'].items()}
upd={'new_response':{s:{'control':d['new_control'],'coeffs':d['new_coeffs']} for s,d in fixture['sides'].items()}}
started=time.time()
records=[]
def powc(a,n):
 r=I(1)
 for _ in range(n):r=r*a
 return r
def derivative_cauchy(co,wc,eta):
 ku=2*(1+RHO); kw=I()
 for n,(cn,wn) in enumerate(zip(co,wc)):
  pol=I();dpol=I()
  for m in range(n+1):
   term=I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))
   pol=pol+term;dpol=dpol+term*(1+I.rat(5*(m+1),28))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  fac=2*I(invb,invb,True)*I.rat(5**n,4**n)
  kw=kw+crabs(wn)*fac*pol;ku=ku+crabs(cn)*fac*dpol
 eb=max(e.abs().h for e in eta)
 return kw+I(eb,eb,True)*powc(1+RHO,8)*ku
for si,side in enumerate(['plus','minus']):
 beta=[dec(v) for v in cur[side]['control']]
 newbeta=[dec(v) for v in upd['new_response'][side]['control']]
 eta=[n-b for n,b in zip(newbeta,beta)]
 co=[C(dec(z[0]),dec(z[1])) for z in cur[side]['coeffs']]
 wc=[C(dec(z[0]),dec(z[1])) for z in fixture['sides'][side]['selected_derivative_coeffs']]
 M=len(co)-1;hc=hconstants(M);pw=radial_power(beta)
 epw=radial_power(eta);epw[0]=epw[0]-6
 K=derivative_cauchy(co,wc,eta);ratio=I.rat(64,CELLS)
 rem=K*powc(ratio,NJ+1)/(1-ratio)
 maxv=0;largest=None
 for cell in range(CELLS):
  x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
  rj=radial_jet(pw,x0);ej=radial_jet(epw,x0);invr=ji(rj);eir=je(js(rj,C(0,1)))
  pj=je(js(jm(rj,xj),C(0,1)))
  R0=js(jm(eir,invr),C(0,-1)/hc[0]);R1=js(jm(eir,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1)/hc[1])
  P0=jc(1);P1=xj
  dr0=jm(ja(jc(C(0,1)),js(invr,-1)),R0)
  dr1=ja(js(R0,hc[0]/hc[1]),js(jm(invr,R1),-2))
  ur=ja(js(jm(xj,pj),C(0,1)),ja(js(dr0,co[0]),js(jm(dr1,P1),co[1])))
  wj=ja(js(R0,wc[0]),js(jm(R1,P1),wc[1]))
  for n in range(1,M):
   R2=ja(js(jm(invr,R1),(2*n+1)*hc[n]/hc[n+1]),js(R0,-hc[n-1]/hc[n+1]))
   P2=js(ja(js(jm(xj,P1),2*n+1),js(P0,-n)),I.rat(1,n+1))
   dr2=ja(js(R1,hc[n]/hc[n+1]),js(jm(invr,R2),-(n+2)))
   ur=ja(ur,js(jm(dr2,P2),co[n+1]));wj=ja(wj,js(jm(R2,P2),wc[n+1]))
   R0,R1=R1,R2;P0,P1=P1,P2
  defect=ja(wj,jm(ej,ur));delta=I.rat(1,CELLS)
  vb=sum((crabs(v)*powc(delta,j) for j,v in enumerate(defect)),I())+rem
  if vb.h>maxv:maxv=vb.h;largest=cell
  if cell%128==0:print(json.dumps({'side':side,'cell':cell,'elapsed':time.time()-started}),flush=True)
 rec={'side':side,'M':M,'control':'exact decimal newbeta minus exact decimal beta', 'eta_linf_upper':I(0,max(e.abs().h for e in eta),True).record(),'cauchy_majorant':K.record(),'cauchy_tail':rem.record(),'source_defect_sup_upper':I(0,maxv,True).record(),'largest_cell':largest}
 records.append(rec);print(json.dumps(rec),flush=True)
 (OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE_PARTIAL.json').write_text(json.dumps(records,indent=2))
result={'scope':'Exact outward whole-wall W+eta*d_r V bound for selected width-4 C089 departure; actual J error requires base V residual and physical reciprocal estimate','dyadic_bits':P,'cells':CELLS,'jet_order':NJ,'rho':'1/64','records':records,'input_sha256':{str(p.relative_to(OUT.parents[5])):hashlib.sha256(p.read_bytes()).hexdigest() for p in [base_source,OUT/'MINIMAL_WIDTH4_INPUT.json']},'elapsed_seconds':time.time()-started}
(OUT/'MINIMAL_WIDTH4_DERIVATIVE_SOURCE_CERTIFICATE.json').write_text(json.dumps(result,indent=2))
print(json.dumps({'done':True,'elapsed':time.time()-started}),flush=True)
