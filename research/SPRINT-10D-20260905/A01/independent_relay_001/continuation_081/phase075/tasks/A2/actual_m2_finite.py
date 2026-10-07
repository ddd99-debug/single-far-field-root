"""Finite actual-beta2 m2 radial family: outgoing Taylor trial, not certificate.
No field is evaluated across the other obstacle. Physical fields not identified
with these finite trials until an independent whole-wall error bound is proved.
"""
import runpy,sys,math,cmath,json,time
from pathlib import Path
OUT=Path(__file__).resolve().parent
ns=runpy.run_path(str(OUT/'actual_m2_hessian.py'))
for k in ['M','Q','X','W','HA','PH','BETA_STRINGS','leg','assoc','factor','solve','hankel','geometry','ev']:
 globals()[k]=ns[k]
ORDER=int(sys.argv[3]) if len(sys.argv)>3 else 8
DIR=[[.59,-.42,.19,.01,-.11],[-.59,.39,.24,-.78,.35]]
def jetmul(a,b,n):return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(n+1)]
def hankel_jets(r,N,order):
 inv=[(-1)**s/r**(s+1) for s in range(order+1)];exp=[cmath.exp(1j*r)*1j**s/math.factorial(s) for s in range(order+1)]
 h0=[-1j*z for z in jetmul(exp,inv,order)]
 inv2=jetmul(inv,inv,order);h1=jetmul(exp,[-a-1j*b for a,b in zip(inv,inv2)],order)
 hs=[h0,h1]
 for l in range(1,N):hs.append([(2*l+1)*a-b for a,b in zip(jetmul(inv,hs[-1],order),hs[-2])])
 return hs[:N+1]
def side_run(side):
 st=time.time();rads=[geometry(BETA_STRINGS[side],x) for x in X]
 hv=[hankel_jets(r,M,ORDER) for r in rads]
 h=[(1-x*x)*sum(c*p for c,p in zip(DIR[side],leg(x,4))) for x in X]
 bas={a:[assoc(x,M,2*a)[2*a:] if a else leg(x,M) for x in X] for a in range(ORDER+1)}
 matrices={a:[[p[l-2*a]*hh[l][0]/HA[l] for l in range(2*a,M+1)] for p,hh in zip(bas[a],hv)] for a in range(ORDER+1)}
 qr={a:factor([[math.sqrt(w)*z for z in row] for w,row in zip(W,b)]) for a,b in matrices.items()}
 coeffs=[];jets=[]
 for n in range(ORDER+1):
  sources={a:[0j]*Q for a in range(-n,n+1,2)}
  if n==0:sources[0]=[-cmath.exp(1j*r*x) for r,x in zip(rads,X)]
  else:
   for s in range(1,n+1):
    for a,prior in jets[n-s].items():
     for j in range(s+1):
      shift=s-2*j;fac=math.comb(s,j)/2**s;arr=sources[a+shift]
      for q in range(Q):arr[q]-=fac*h[q]**s*prior[q][s]
  co={};jet={}
  for a in range(n%2,n+1,2):
   co[a]=solve(qr[a],[math.sqrt(w)*z for w,z in zip(W,sources[a])])
   jet[a]=[[sum(c*row[l-2*a]*hh[l][s]/HA[l] for l,c in zip(range(2*a,M+1),co[a])) for s in range(ORDER-n+1)] for row,hh in zip(bas[a],hv)]
   if n==0:
    for q,(r,x) in enumerate(zip(rads,X)):
     for s in range(ORDER+1):jet[a][q][s]+=cmath.exp(1j*r*x)*(1j*x)**s/math.factorial(s)
   if a:co[-a]=co[a];jet[-a]=jet[a]
  coeffs.append(co);jets.append(jet)
  print('side',side,'Taylor order',n,'elapsed',time.time()-st,flush=True)
 far=[]
 for n,co in enumerate(coeffs):
  far.append({a:[sum(c*row[l-2*abs(a)]*(-1j)**(l+1)/HA[l] for l,c in zip(range(2*abs(a),M+1),cc)) for row in bas[abs(a)]] for a,cc in co.items()})
 return dict(coeffs=coeffs,far=far,h=h)
S=[side_run(0),side_run(1)]
def full_far(t,phase):
 out={}
 for a in range(-ORDER,ORDER+1):
  vals=[]
  for q,p in enumerate(PH):
   plus=sum(t**n*s['far'][n].get(a,[0j]*Q)[q] for n in range(ORDER+1) for s in S[:1])
   minus=sum(t**n*S[1]['far'][n].get(a,[0j]*Q)[q] for n in range(ORDER+1))*cmath.exp(1j*a*phase)
   vals.append(p*plus-minus/p)
  out[a]=vals
 return out
def normfar(f):return math.sqrt(2*math.pi*sum(w*sum(abs(vals[q])**2 for vals in f.values()) for q,w in enumerate(W)))
def trace(t,side):
 # Independent grid, includes polar points. Diagnostic maximum, not whole-wall enclosure.
 maxval=0.;arg=None
 coeff={a:[sum(t**n*S[side]['coeffs'][n].get(a,[0j]*(M-2*abs(a)+1))[j] for n in range(ORDER+1)) for j in range(M-2*abs(a)+1)] for a in range(0,ORDER+1)}
 for qi in range(97):
  x=-1+2*qi/96;h=(1-x*x)*sum(c*p for c,p in zip(DIR[side],leg(x,4)));r0=geometry(BETA_STRINGS[side],x)
  bs={a:(assoc(x,M,2*a)[2*a:] if a else leg(x,M)) for a in range(ORDER+1)}
  for j in range(25):
   phi=math.pi*j/24;r=r0+t*h*math.cos(2*phi);hv=hankel(r,M)
   val=cmath.exp(1j*r*x)
   for a,co in coeff.items():val+=(1 if a==0 else 2*math.cos(2*a*phi))*sum(c*bs[a][l-2*a]*hv[l]/HA[l] for l,c in zip(range(2*a,M+1),co))
   if abs(val)>maxval:maxval=abs(val);arg=[x,phi]
 return {'sampled_sup':maxval,'arg':arg}
rows=[]
for t in [0.,.125,.25,.5,.75,1.]:
 f=full_far(t,0.);row={'t':t,'trial_full_L2':normfar(f),'by_mode_norm':{str(a):math.sqrt(2*math.pi*sum(w*abs(v)**2 for w,v in zip(W,vals))) for a,vals in f.items() if a>=0},'relative_phase_pi_norm':normfar(full_far(t,math.pi)),'relative_phase_pi2_norm':normfar(full_far(t,math.pi/2)),'trace':[trace(t,s) for s in [0,1]]};rows.append(row);print(json.dumps(row),flush=True)
serialized=[{str(n):{str(a):[[z.real,z.imag] for z in co] for a,co in row.items()} for n,row in enumerate(s['coeffs'])} for s in S]
rec={'scope':'UNVALIDATED outgoing Taylor trials on genuine analytic radial family from actual second Bernstein endpoint; no theorem or physical residual certificate','M':M,'Q':Q,'order':ORDER,'beta_exact_strings':BETA_STRINGS,'direction_exact_hundredths':[[59,-42,19,1,-11],[-59,39,24,-78,35]],'rows':rows,'coefficients':serialized}
(OUT/f'FINITE_M{M}_Q{Q}_T{ORDER}.json').write_text(json.dumps(rec,indent=2))
