"""Independent finite-t full outgoing collocation, same fixed exact beta2.
Every azimuthal retained mode is coupled through actual moved WHOLE-wall data.
Binary64 diagnostic; no finite trace is called a physical certificate.
"""
import sys,runpy,math,cmath,json,time
from pathlib import Path
OUT=Path(__file__).resolve().parent
ns=runpy.run_path(str(OUT/'actual_m2_hessian.py'))
for k in ['M','Q','X','W','HA','PH','BETA_STRINGS','leg','assoc','factor','solve','hankel','geometry','ev']:
 globals()[k]=ns[k]
AMAX=int(sys.argv[3]) if len(sys.argv)>3 else 8
NP=6*AMAX+12
DIR=[[.59,-.42,.19,.01,-.11],[-.59,.39,.24,-.78,.35]]
INDEX=[(a,l) for a in range(AMAX+1) for l in range(2*a,M+1)]
def solve_side(t,side):
 st=time.time();mat=[];rhs=[]
 for x,w in zip(X,W):
  h=(1-x*x)*sum(c*p for c,p in zip(DIR[side],leg(x,4)));r0=geometry(BETA_STRINGS[side],x)
  b={a:assoc(x,M,2*a)[2*a:] if a else leg(x,M) for a in range(AMAX+1)}
  for j in range(NP):
   phi=math.pi*(j+.5)/NP;r=r0+t*h*math.cos(2*phi);hr=hankel(r,M);cw=[math.cos(2*a*phi) for a in range(AMAX+1)]
   fac=math.sqrt(w/NP)
   mat.append([fac*cw[a]*b[a][l-2*a]*hr[l]/HA[l] for a,l in INDEX]);rhs.append(-fac*cmath.exp(1j*r*x))
 print('matrix',t,side,len(mat),len(INDEX),'seconds',time.time()-st,flush=True)
 qr=factor(mat);co=solve(qr,rhs)
 # Least-squares residual on collocation grid; then independent shifted dense grid.
 train=max(abs(sum(c*z for c,z in zip(co,row))-b) for row,b in zip(mat,rhs))
 independent=0.
 for qi in range(97):
  x=-1+2*qi/96;h=(1-x*x)*sum(c*p for c,p in zip(DIR[side],leg(x,4)));r0=geometry(BETA_STRINGS[side],x)
  b={a:assoc(x,M,2*a)[2*a:] if a else leg(x,M) for a in range(AMAX+1)}
  for j in range(37):
   phi=math.pi*j/36;r=r0+t*h*math.cos(2*phi);hr=hankel(r,M);cw=[math.cos(2*a*phi) for a in range(AMAX+1)]
   val=cmath.exp(1j*r*x)+sum(c*cw[a]*b[a][l-2*a]*hr[l]/HA[l] for c,(a,l) in zip(co,INDEX))
   independent=max(independent,abs(val))
 far={a:[] for a in range(AMAX+1)}
 for x in X:
  b={a:assoc(x,M,2*a)[2*a:] if a else leg(x,M) for a in range(AMAX+1)}
  for a in range(AMAX+1):far[a].append(sum(c*b[a][l-2*a]*(-1j)**(l+1)/HA[l] for c,(aa,l) in zip(co,INDEX) if aa==a))
 print('solved',t,side,'independent_sample',independent,'seconds',time.time()-st,flush=True)
 return {'far':far,'coefficients':[[z.real,z.imag] for z in co],'train_weighted_max':train,'independent_trace_sample':independent,'min_pivot':min(abs(qr[1][i][i]) for i in range(len(INDEX)))}
rows=[]
for t in [float(v) for v in sys.argv[4:]] or [.5,1.]:
 ss=[solve_side(t,s) for s in [0,1]];norms={}
 for theta in [0.,math.pi/2,math.pi]:
  val=0.;mode={}
  for a in range(AMAX+1):
   v=(2 if a==0 else 1)*math.pi*sum(w*(abs(p*fp)**2+abs(fm/p)**2-2*math.cos(a*theta)*(p*fp*(fm/p).conjugate()).real) for w,p,fp,fm in zip(W,PH,ss[0]['far'][a],ss[1]['far'][a]))
   val+=v;mode[str(2*a)]=math.sqrt(max(v,0))
  norms[str(theta)]={'full_trial_norm':math.sqrt(val),'mode_norms':mode}
 row={'t':t,'norms':norms,'sides':[{k:v for k,v in s.items() if k!='far'} for s in ss]};rows.append(row);print(json.dumps({k:v for k,v in row.items() if k!='sides'}),flush=True)
 rec={'scope':'UNVALIDATED finite actual-family outgoing trial, independent of Taylor recursion; not physical response certificate','M':M,'Q':Q,'amax':AMAX,'NP':NP,'beta_exact_strings':BETA_STRINGS,'direction_hundredths':[[59,-42,19,1,-11],[-59,39,24,-78,35]],'index':INDEX,'rows':rows}
 (OUT/f'DIRECT_OVER_M{M}_Q{Q}_A{AMAX}.json').write_text(json.dumps(rec,indent=2))

