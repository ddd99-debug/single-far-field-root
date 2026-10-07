"""Exact outward integer certificate for the frozen GLOBAL polynomial witness.
Run uses only standard library. No floating numerical claim is a premise.
"""
import json, math, time
from pathlib import Path
import interval_primitives as z
from interval_primitives import I,C,ii,cc,cip,dec,crabs,padd,pscale,pmul,integ,pcomb,jc,ja,js,jm,ji,je,jzero,power,radial_power,radial_jet,hconstants,odddf,S,P,NJ
O=Path(__file__).resolve().parent
src=json.loads((O/'ADJOINT_PROBE.json').read_text())
CELLS=512;NL=60

def atan_inv(n):
 a=I()
 for m in range(160):a=a+I.rat((-1)**m,(2*m+1)*n**(2*m+1))
 return a.enlarge(I.rat(1,321*n**321))
PI=16*atan_inv(5)-4*atan_inv(239)
def ephase(c,NT=110):
 return [cip(-n).scale(I.rat(c**n,math.factorial(n))) for n in range(NT+1)]
def pleg(N):
 p=[[C(1)],[C(),C(1)]]
 for n in range(1,N):p.append(pscale(padd([C()]+pscale(p[-1],C(2*n+1)),pscale(p[-2],C(-n))),C(I.rat(1,n+1))))
 return p[:N+1]
LP=pleg(max(NL,len(src['w_coefficients'])-1))
wc=[C(dec(a),dec(b)) for a,b in src['w_coefficients']]
W=sum((crabs(w) for w in wc),I())
wp=pcomb(LP[:len(wc)],wc)
wnorm2=4*PI*sum(((w.r.sq()+w.i.sq())*I.rat(1,2*n+1) for n,w in enumerate(wc)),I())
wnorm=wnorm2.sqrt()

def translate(c):
 # Conjugate global density times exp(-i c mu), projected exactly through a
 # finite exponential Taylor polynomial plus explicit integral remainder.
 poly=pmul(ephase(c),[v.conj() for v in wp])
 tail=I.rat(9*2**111,math.factorial(111))*W
 out=[]
 for n,p in enumerate(LP):
  v=integ(pmul(poly,p)).scale(I.rat(2*n+1,2))
  er=tail*(2*n+1)
  out.append(C(v.r.enlarge(er),v.i.enlarge(er)))
 return out

def hrad_cauchy(co):
 k=I()
 for n,cn in enumerate(co):
  pol=I()
  for m in range(n+1):
   pol=pol+I.rat(math.factorial(n+m)*5**(m+1),2**m*math.factorial(m)*math.factorial(n-m)*28**(m+1))*(1+I.rat(5*(m+1),28))
  invb=min(I(6).h,I.rat(6**(n+1),odddf(2*n-1)).h)
  k=k+2*crabs(cn)*I(invb,invb,True)*I.rat(5**n,4**n)*pol
 return k

def jet_eval(jet,delta,rem,deriv=False):
 if deriv:
  v=jet[1];rad=sum((crabs(jet[n])*n*power(delta,n-1) for n in range(2,NJ+1)),I())+rem
 else:
  v=jet[0];rad=sum((crabs(jet[n])*power(delta,n) for n in range(1,NJ+1)),I())+rem
 return C(v.r.enlarge(rad),v.i.enlarge(rad))

def jet_out_and_rad(rj,xj,co,hc):
 invr=ji(rj);ei=je(js(rj,C(0,1)))
 hh=[js(jm(ei,invr),C(0,-1)),js(jm(ei,ja(invr,js(jm(invr,invr),C(0,1)))),-C(1))]
 pp=[jc(1),xj]
 val=jzero();rad=jzero()
 for n in range(len(co)):
  if n>=2:
   hh.append(ja(js(jm(invr,hh[-1]),2*n-1),js(hh[-2],-1)))
   pp.append(js(ja(js(jm(xj,pp[-1]),2*n-1),js(pp[-2],-(n-1))),I.rat(1,n)))
  der=ja(js(hh[0],C(0,1)),js(jm(invr,hh[0]),-1)) if n==0 else ja(hh[n-1],js(jm(invr,hh[n]),-(n+1)))
  val=ja(val,js(jm(hh[n],pp[n]),co[n]/hc[n]));rad=ja(rad,js(jm(der,pp[n]),co[n]/hc[n]))
 return val,rad,pp

def jet_regular(rj,xj,b):
 invr=ji(rj);ep=je(js(rj,C(0,1)));em=je(js(rj,C(0,-1)))
 sin=js(ja(ep,js(em,-1)),C(0,I.rat(-1,2)));cos=js(ja(ep,em),I.rat(1,2))
 jj=[jm(sin,invr),ja(jm(sin,jm(invr,invr)),js(jm(cos,invr),-1))]
 pp=[jc(1),xj];val=jzero();rad=jzero()
 for n in range(len(b)):
  if n>=2:
   jj.append(ja(js(jm(invr,jj[-1]),2*n-1),js(jj[-2],-1)))
   pp.append(js(ja(js(jm(xj,pp[-1]),2*n-1),js(pp[-2],-(n-1))),I.rat(1,n)))
  der=js(jj[1],-1) if n==0 else ja(jj[n-1],js(jm(invr,jj[n]),-(n+1)))
  factor=cip(-n)*b[n]*4*PI
  val=ja(val,js(jm(jj[n],pp[n]),factor));rad=ja(rad,js(jm(der,pp[n]),factor))
 return val,rad

def complex_pairing():
 value=C()
 for sg,sh in zip([1,-1],src['shapes']):
  co=[C(dec(a),dec(b)) for a,b in sh['forward_coefficients']];hc=hconstants(len(co)-1)
  fp=pcomb(pleg(len(co)-1),[v*cip(-n-1)/hc[n] for n,v in enumerate(co)])
  c=int(sh['center_z']); integrand=pmul(pmul(fp,[v.conj() for v in wp]),ephase(c))
  value=value+integ(integrand)*z.expi(c)*sg*8*PI*PI
  # all factors finite; exponential integral error times crude polynomial sup.
  F=sum((crabs(v/hc[n]) for n,v in enumerate(co)),I())
  er=I.rat(9*2**111,math.factorial(111))*F*W*16*PI*PI
  value=C(value.r.enlarge(er),value.i.enlarge(er))
 return value.r

def run():
 start=time.time();records=[];B=I();pair=complex_pairing()
 ratio=I.rat(64,CELLS);delta=I.rat(1,CELLS)
 # Global analytic regular-wave tail after NL=60 on real radius<=8.
 n0=NL+1
 tt=I.rat((2*n0+1)*8**n0,odddf(2*n0+1))*2*4*PI*W
 tailv=tt/(1-I.rat(8,2*n0+1))
 # Composed mu derivative: |r'|<=8, |P_n'|<=n(n+1)/2.
 taild=tailv*(I.rat(8*(n0+2),5)+n0*(n0+1)) * 2
 tailrad=tailv*I.rat(n0+3,5)*2
 for sh in src['shapes']:
  beta=[dec(v) for v in sh['beta']];pw=radial_power(beta);c=int(sh['center_z'])
  co=[C(dec(a),dec(b)) for a,b in sh['forward_coefficients']]
  ca=[C(dec(a),dec(b)) for a,b in sh['adjoint_coefficients']]
  hc=hconstants(len(co)-1);bc=translate(c);phase=z.expi(c)
  # |Im y(z)|<2 on 1/64 tube; exact Herglotz bound <=36*pi*W.
  Ki=36*PI*W
  kf=z.cauchy_bound(co,hc);ka=z.cauchy_bound(ca,hc)-2+Ki
  kfr=hrad_cauchy(co)+3;kar=hrad_cauchy(ca)+3*Ki
  def rm(k):return k*power(ratio,NJ+1)/(1-ratio)
  def drm(k):return k*64*power(ratio,NJ)*((NJ+1)-NJ*ratio)/(1-ratio).sq()
  rf,raf,rrf,rra=rm(kf),rm(ka),rm(kfr),rm(kar)
  df,da=drm(kf),drm(ka)
  maxef=maxgf=maxea=maxga=0
  bsum=I();qn2=I();tn2=I()
  for cell in range(CELLS):
   x0=I.rat(2*cell+1-CELLS,CELLS);xj=jc(x0);xj[1]=C(1)
   rj=radial_jet(pw,x0);fo,fr,_=jet_out_and_rad(rj,xj,co,hc)
   ao,ar,_=jet_out_and_rad(rj,xj,ca,hc);ai,air=jet_regular(rj,xj,bc)
   plane=je(js(jm(rj,xj),C(0,1)))
   fj=js(ja(fo,plane),phase);frj=js(ja(fr,js(jm(xj,plane),C(0,1))),phase)
   aj=ja(ao,ai);arj=ja(ar,air)
   ef=jet_eval(fj,delta,rf);gf=jet_eval(fj,delta,df,True)
   ea=jet_eval(aj,delta,raf+tailv);ga=jet_eval(aj,delta,da+taild,True)
   vf=jet_eval(frj,delta,rrf);va=jet_eval(arj,delta,rra+tailrad)
   maxef=max(maxef,crabs(ef).h);maxgf=max(maxgf,crabs(gf).h)
   maxea=max(maxea,crabs(ea).h);maxga=max(maxga,crabs(ga).h)
   xx=I(x0.l-delta.h,x0.h+delta.h,True)
   ri=jet_eval(rj,delta,I()).r;rpi=jet_eval(rj,delta,I(),True).r
   sin2=1-xx.sq();ss=(ri.sq()+sin2*rpi.sq()).sqrt()
   qf=(vf*ss/ri)-(gf*sin2*rpi/(ri*ss))
   qa=(va*ss/ri)-(ga*sin2*rpi/(ri*ss))
   measure=4*PI*delta*ri*ss
   bsum=bsum+measure*(qf*qa).r.abs()
   qn2=qn2+measure*(qf.r.sq()+qf.i.sq());tn2=tn2+measure*(qa.r.sq()+qa.i.sq())
   if cell%64==0:print(json.dumps({'side':sh['side'],'cell':cell,'elapsed':time.time()-start}),flush=True)
  area=(512*PI).sqrt()
  eq=area*(I(0,maxgf,True)*I.rat(40,29)+I(0,maxef,True)*7)
  et=area*(I(0,maxga,True)*I.rat(40,29)+I(0,maxea,True)*7)
  qn=qn2.sqrt();tn=tn2.sqrt()
  berr=eq*tn+et*qn+eq*et
  pairerr=area*I(0,maxef,True)*(tn+et)
  B=B+bsum+berr;pair=pair.enlarge(pairerr)
  rec={'side':sh['side'],'forward_trace_sup':I(0,maxef,True).record(),'forward_trace_deriv_sup':I(0,maxgf,True).record(),'adjoint_trace_sup':I(0,maxea,True).record(),'adjoint_trace_deriv_sup':I(0,maxga,True).record(),'primal_normal_error_L2':eq.record(),'adjoint_normal_error_L2':et.record(),'primal_trial_normal_L2':qn.record(),'adjoint_trial_normal_L2':tn.record(),'trial_density_L1':bsum.record(),'density_product_error':berr.record(),'actual_pairing_error':pairerr.record(),'cauchy_forward':kf.record(),'cauchy_adjoint':ka.record()}
  records.append(rec);print(json.dumps(rec),flush=True)
 result={'status':'EXACT_INTEGER_OUTPUT_REQUIRES_PROOF_REVIEW','bits':P,'cells':CELLS,'jet_order':NJ,'local_regular_cutoff':NL,'global_w_degree':len(wc)-1,'w_norm':wnorm.record(),'actual_pairing':pair.record(),'density_L1_sum':B.record(),'cost_lower':(I(pair.l,pair.l,True)/I(B.h,B.h,True)).record(),'regular_tail_value':tailv.record(),'regular_tail_derivative':taild.record(),'records':records,'elapsed':time.time()-start}
 result['budget_bounds']=[{'H':str(H),'lower':((I(pair.l,pair.l,True)-dec(H)*I(B.h,B.h,True))/wnorm).record()} for H in ['0.05','0.1','0.25','0.5','1']]
 (O/'ADJOINT_CERTIFICATE.json').write_text(json.dumps(result,indent=2))
 print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2),flush=True)
if __name__=='__main__':run()
