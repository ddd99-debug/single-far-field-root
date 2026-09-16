from pathlib import Path
import json,importlib.util,sys
import mpmath as mp
import numpy as np
from scipy.linalg import lu_factor,lu_solve
root=Path('/mnt/data/WEB_B01_RELAY_20260913/WEB-B01-R026')
p=root/'v017_goal20_paired_complex_correction'
spec=importlib.util.spec_from_file_location('ar',p/'inputs/interval_helpers_original.py');ar=importlib.util.module_from_spec(spec);spec.loader.exec_module(ar)
mp.mp.dps=110
conv=lambda i:mp.mpf(i.lo+i.hi)/(2*ar.SCALE)
j=json.loads((p/'run1/paired_complex_certificate.json').read_text());rawconst=json.loads((p/'inputs/auxiliary_constants_certificate_original.json').read_text())['constants']
ci={k:ar.I(int(v['lo_integer']),int(v['hi_integer']),raw=True) for k,v in rawconst.items()}
const={k:conv(v) for k,v in ci.items()};a,b,q,alpha,beta,s0=[const[k] for k in ['a','b','q','alpha','beta','s0']]
u=mp.mpf('1.545345');v=mp.mpf('.1');N=220
# interval phases, not a new inverse/root computation. Midpoints feed only this diagnostic.
print('PHASES',flush=True)
esI=[ar.pol(n,ci['b'])/ar.pol(n,ci['a']) for n in range(N+12)]
es=[mp.mpc(conv(x.r),conv(x.i)) for x in esI];es[0]=mp.mpc(1);es[3]=mp.mpc(es[3].real)
M=lambda l,j:conv(ar.M(l,j))
qp={n:q**n for n in range(-6,14)}
rows=[];der=[]
for l in range(N+6):
 row={};drow={}
 for z in range(max(0,l-6),l+7):
  m=M(l,z);mjm=sum(M(l,r)*qp[r-l+3]*es[r].imag*M(r,z) for r in range(max(0,l-3),l+4))
  rr=v*m*(alpha*qp[3]*es[l].real-beta*qp[z-l+3]*es[z].real) if m else 0
  d= m*(alpha*qp[3]*es[l].imag+beta*qp[z-l+3]*es[z].imag) if m else 0
  val=s0*(rr+(alpha*qp[3]*es[l].imag if l==z else 0)+u*d+beta*(u*u+v*v)*mjm)
  dv=s0*(d+2*u*beta*mjm)
  if val:row[z]=val
  if dv:drow[z]=dv
 rows.append(row);der.append(drow)
# Complete source derivatives from frozen approximants, source column itself reconstructed from equation + complete known R low.
ap=json.loads(Path('/mnt/data/research/WEB_B01_RELAY_20260913/WEB-B01-R026/v014_goal20_secondary_bifurcation/data/approximants_200.json').read_text())
X=np.array([[mp.mpf(str(s)) for s in r] for r in ap['X'][0]],dtype=object)
print('ap keys',ap.keys(), 'X range',max(abs(x) for x in X.flat),flush=True)
# accurate full plane source coefficient using entire series, no truncation for mp diagnostic.
wa=[mp.mpf(1)];wS=[mp.mpf(1)]
for n in range(1,N+12):wa.append(wa[-1]*a/(2*n-1));wS.append(wS[-1]*(b/q)/(2*n-1))
jn=lambda n,x: mp.hyper([], [mp.mpf(n)+mp.mpf('1.5')], -x*x/4)
V=[1j**n*(q*q*wS[n]*jn(n,b)-q**3*wa[n]*jn(n,a)*es[n]) for n in range(N+12)]
V[0]=V[3]=mp.mpc(0)
R=[];Rp=[]
for l in range(N+6):
 mv=sum(V[r]*M(l,r)*qp[r-l] for r in range(max(0,l-3),l+4))
 cc=alpha*V[l]+beta*(u-1j*v)*mv;dc=beta*mv
 R.append([cc.imag,cc.real]);Rp.append([dc.imag,dc.real])
cand=json.loads((p/'inputs/candidate_M256_original.json').read_text());kap=list(map(mp.mpf,cand['unknowns'][:64]));zc=list(map(mp.mpf,cand['unknowns'][65:67]));zphys=[z/mp.mpf(10)**17 for z in zc]
# derivative of K_u kappa - source(z) wrt u, kept as actual sphere-model column
D=[]
for l in range(N+3):D.append(sum(x*kap[k] for k,x in der[l].items() if k<64)-sum(Rp[l][a]*zphys[a] for a in range(2)))
# normalized high forcing midpoint stored weighted by rho^n
rho=mp.mpf('1.002');pref=j['full_high_pre_correction']['normalized_high_forcing_weighted_prefix']
y=[mp.mpf(int(x['lo_integer'])+int(x['hi_integer']))/(2*ar.SCALE)/rho**n for n,x in enumerate(pref)]
y+=(N-len(y))*[mp.mpf(0)]
# use numerical inverse only to obtain candidates. No claim of rigorous interval validation in this diagnostic.
A=np.zeros((N,N));G=rows[3:N+3]
for n,row in enumerate(G):
 for k,x in row.items():
  if k<N:A[n,k]=float(x)
fac=lu_factor(A)
rh=[R[3+n]+[D[3+n],y[n]] for n in range(N)]
x=np.array([[mp.mpf(0) for _ in range(4)] for n in range(N)],dtype=object)
for it in range(9):
 residual=np.array([[rh[n][a]-sum(val*x[k,a] for k,val in row.items() if k<N) for a in range(4)] for n,row in enumerate(G)],dtype=object)
 scales=[max(abs(residual[n,a]) for n in range(N)) or mp.mpf(1) for a in range(4)]
 rr=np.array([[float(residual[n,a]/scales[a]) for a in range(4)] for n in range(N)])
 dd=lu_solve(fac,rr)
 for n in range(N):
  for a0 in range(4):x[n,a0]+=mp.mpf(float(dd[n,a0]))*scales[a0]
 print('refine',it,[mp.nstr(s,8) for s in scales],flush=True)
# equation -G dk + R dz - D du = -y => dk=G^-1 y + X dz - Q du.
# low: -Alow dk+Rlow dz-Dlow du=-ylow
# => C dz + (A Q-D)du= A w-ylow
# amplitude dk36=0 => X36 dz -Q36 du=-w36
# source scaled zeta=1e17 dz. scale low eq by1e17 for readout
# get low y all from full gpoly exact conversion supplied later; compute now mpoly by mp polynomial integral recurrence
from fractions import Fraction
pol=j['full_high_pre_correction']['whole_phase_weighted_polynomial'];H=mp.mpf('9.95')
cs=[mp.mpf(int(s))/ar.SCALE/H**m for m,s in enumerate(pol['midpoint_integers'][:160])]
# exact integral T_m P_l using power recurrences limited l<=2 and cos integral
intT=lambda n: mp.mpf(0) if n%2 else mp.mpf(2)/(1-n*n)
I0=sum(cs[m]*intT(m) for m in range(len(cs)))/2
I1=sum(cs[m]*(intT(m+1)+intT(abs(m-1)))/2 for m in range(len(cs)))*mp.mpf(3)/2
I2=sum(cs[m]*(mp.mpf(3)/8*(intT(m+2)+intT(abs(m-2)))+mp.mpf(1)/4*intT(m)) for m in range(len(cs)))*mp.mpf(5)/2
lowY=[q*q*I0,q*I1,I2]
mat=mp.matrix(3,3);rhs=mp.matrix(3,1)
for i,l in enumerate([1,2]):
 for k in range(2):mat[i,k]=R[l][k]-sum(val*x[n,k] for n,val in rows[l].items())
 mat[i,2]=mp.mpf(10)**17*(sum(val*x[n,2] for n,val in rows[l].items())-D[l])
 rhs[i]=mp.mpf(10)**17*(sum(val*x[n,3] for n,val in rows[l].items())-lowY[l])
for k in range(2):mat[2,k]=x[36,k]/mp.mpf(10)**17
mat[2,2]=-x[36,2];rhs[2]=-x[36,3]
sol=mp.lu_solve(mat,rhs)
print('matrix',mat,'rhs',rhs,'solution',sol,'det',mp.det(mat),flush=True)
dk=[x[n,3]+sum(x[n,k]*sol[k]/mp.mpf(10)**17 for k in range(2))-x[n,2]*sol[2] for n in range(N)]
print('dk max',mp.nstr(max(abs(z) for z in dk),20),'d0 d1 d2',[mp.nstr(sum(abs(z)*n**j for n,z in enumerate(dk)),20) for j in range(3)],flush=True)
print('x36',list(x[36]),flush=True)
out={'status':'NONRIGOROUS_DIAGNOSTIC_NOT_CURRENT_DF','N':N,'solutions':[[mp.nstr(v,105) for v in row] for row in x],'matrix':[[mp.nstr(mat[i,k],105) for k in range(3)] for i in range(3)],'rhs':[mp.nstr(a,105) for a in rhs],'delta':[mp.nstr(a,105) for a in sol],'delta_kappa':[mp.nstr(a,105) for a in dk],'g_low':[mp.nstr(a,105) for a in lowY]}
Path('/mnt/data/work_round05/bordered_diagnostic.json').write_text(json.dumps(out,indent=2))
# Exact-model adjoint functionals for the two low rows and the amplitude.
colrows=[{} for _ in range(N)]
for n,row in enumerate(G):
 for k,val in row.items():
  if k<N:colrows[k][n]=val
ell=[[rows[l].get(n,mp.mpf(0)) if k<2 else mp.mpf(int(n==36)) for k,l in enumerate([1,2,0])] for n in range(N)]
adj=np.array([[mp.mpf(0) for _ in range(3)] for n in range(N)],dtype=object)
for it in range(9):
 residual=np.array([[ell[n][k]-sum(v*adj[t,k] for t,v in colrows[n].items()) for k in range(3)] for n in range(N)],dtype=object)
 scales=[max(abs(residual[n,k]) for n in range(N)) or mp.mpf(1) for k in range(3)]
 rr=np.array([[float(residual[n,k]/scales[k]) for k in range(3)] for n in range(N)])
 dd=lu_solve(fac,rr,trans=1)
 for n in range(N):
  for k in range(3):adj[n,k]+=mp.mpf(float(dd[n,k]))*scales[k]
 print('adjoint refine',it,[mp.nstr(s,8) for s in scales],flush=True)
out['adjoints']=[[mp.nstr(z,105) for z in row] for row in adj]
Mi=mat**-1
out['border_inverse_approx']=[[mp.nstr(Mi[i,k],105) for k in range(3)] for i in range(3)]
Path('/mnt/data/work_round05/bordered_diagnostic.json').write_text(json.dumps(out,indent=2))
