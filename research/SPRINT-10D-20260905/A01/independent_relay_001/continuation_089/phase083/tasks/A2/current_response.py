"""C089 actual-geometry outgoing trials, real Jacobian, nonlinear re-solves.
All floating results UNVALIDATED. Exact decimal trial fields subsequently certify.
Normalization exported as f=4pi FF1, k-normalized coordinates only.
"""
import math,cmath,json,time,argparse
from pathlib import Path
from solver_core import leg,gauss,jn,hankels,factor,rhs_solve
OUT=Path(__file__).resolve().parent
START=[-.03787222063511271,.8769244502230195,-.2,-.2,-.2,-.2,-.2,-.2,-.2,-.2,.6123484839476737,-.2,-.2,-.2,-.2,-.2,1.6397690588037537,1.8]
def bern(mu,j):
 t=(mu+1)/2
 return math.comb(8,j)*t**j*(1-t)**(8-j)
def radius(mu,beta):return 6+sum(b*bern(mu,j) for j,b in enumerate(beta))
def radial_mu(mu,beta):
 t=(mu+1)/2
 return 4*sum((beta[j+1]-beta[j])*math.comb(7,j)*t**j*(1-t)**(7-j) for j in range(8))
def norm(a,w):return math.sqrt(2*math.pi*sum(ww*abs(v)**2 for ww,v in zip(w,a)))
def pair(a,b,w):return 2*math.pi*sum(ww*(x*y.conjugate()).real for ww,x,y in zip(w,a,b))
def complex_data(a):return [[z.real,z.imag] for z in a]
def solve(beta,L=72,Q=240,derivatives=True):
 x,w=gauss(Q);V=[leg(mu,L) for mu in x];H6=hankels(6,L)
 radii=[radius(mu,beta) for mu in x];Hs=[hankels(r,L) for r in radii]
 mat=[[math.sqrt(ww)*p[n]*hr[n]/H6[n] for n in range(L+1)] for ww,p,hr in zip(w,V,Hs)]
 qr=factor(mat)
 coeff=rhs_solve(qr,[-math.sqrt(ww)*cmath.exp(1j*r*mu) for ww,r,mu in zip(w,radii,x)])
 def far(c,mu):return 4*math.pi*sum(cn*pn*(-1j)**(n+1)/H6[n] for n,(cn,pn) in enumerate(zip(c,leg(mu,L))))
 f=[far(coeff,mu) for mu in x]
 ur=[]
 for r,mu,p,hr in zip(radii,x,V,Hs):
  dh=[(1j-1/r)*hr[0]]+[hr[n-1]-(n+1)/r*hr[n] for n in range(1,L+1)]
  ur.append(1j*mu*cmath.exp(1j*r*mu)+sum(coeff[n]*dh[n]/H6[n]*p[n] for n in range(L+1)))
 dc=[];df=[]
 if derivatives:
  for ell in range(9):
   cc=rhs_solve(qr,[-math.sqrt(ww)*bern(mu,ell)*u for ww,mu,u in zip(w,x,ur)])
   dc.append(cc);df.append([far(cc,mu) for mu in x])
 hold=0
 for i in range(1025):
  mu=-1+2*i/1024;r=radius(mu,beta);hr=hankels(r,L);p=leg(mu,L)
  hold=max(hold,abs(cmath.exp(1j*r*mu)+sum(coeff[n]*p[n]*hr[n]/H6[n] for n in range(L+1))))
 record={'control':beta,'coeffs':complex_data(coeff),'derivative_coeffs':[complex_data(c) for c in dc],
 'radial_total_derivative':complex_data(ur),'far_local':complex_data(f),'far_forward':complex_data([far(coeff,1)])[0],
 'sampled_boundary_max':hold,'minimum_QR_pivot':min(abs(qr[1][i][i]) for i in range(L+1))}
 return record,f,df
def bundle(beta,L=72,Q=240,derivatives=True):
 p,fp,dp=solve(beta[:9],L,Q,derivatives);m,fm,dm=solve(beta[9:],L,Q,derivatives)
 x,w=gauss(Q);phase=[cmath.exp(2j*(1-mu)) for mu in x]
 ap=[ph*f for ph,f in zip(phase,fp)];am=[f/ph for ph,f in zip(phase,fm)]
 R=[a-b for a,b in zip(ap,am)];M=[(a+b)/2 for a,b in zip(ap,am)]
 J=[[ph*v for ph,v in zip(phase,col)] for col in dp]+[[-v/ph for ph,v in zip(phase,col)] for col in dm]
 c=1/(16*math.pi**2)
 optical=[complex(*s['far_forward']).imag-c*norm(ff,w)**2 for s,ff in [(p,ap),(m,am)]]
 rec={'scope':'UNVALIDATED complete outgoing trials on actual complete geometry; full physical error pending','beta':beta,'L':L,'Q':Q,'mu':x,'weights':w,'plus':p,'minus':m,'R':complex_data(R),'M':complex_data(M),'Jcolumns':[complex_data(col) for col in J], 'Rnorm_f':norm(R,w),'Rnorm_FF1':norm(R,w)/(4*math.pi),'optical_defect':optical}
 return rec,R,M,J,w
def calibrate():
 L=72;Q=240;r=6;x,w=gauss(Q);hh=hankels(r,L)
 fc=[4*math.pi*1j*(2*n+1)*jn(n,r)/hh[n] for n in range(L+1)]
 f=[sum(a*p for a,p in zip(fc,leg(mu,L))) for mu in x]
 rec,fs,ds=solve([0.]*9,L,Q,True)
 exactq=[1j**(n-1)*(2*n+1)/(r*r*hh[n]) for n in range(L+1)]
 # all-beta equal increment is radius variation, outgoing trace -q.
 dr=[sum(col[i] for col in ds) for i in range(Q)]
 exactdr=[4*math.pi*sum(-q*(-1j)**(n+1)/hh[n]*pn for n,(q,pn) in enumerate(zip(exactq,leg(mu,L)))) for mu in x]
 n=33
 odd=math.prod(range(1,2*n+2,2));oddprev=math.prod(range(1,2*n,2))
 first=(2*n+1)*r**(2*n+1)/(odd*oddprev)*math.exp(r*r/(2*(2*n+3)))
 # T_(n+1)/T_n <= r²/(2n+1)²; the factor (2n+1) in T_n matters.
 ratio=r*r/((2*n+1)*(2*n+1))
 return {'scope':'binary64 calibration; analytic all-mode FF1 tail formula stated, final interval arithmetic separate','r':r,'L':L,'normalization_f':'4pi FF1','far_error_l2':norm([a-b for a,b in zip(fs,f)],w),'radial_derivative_error_l2':norm([a-b for a,b in zip(dr,exactdr)],w),'optical_defect':sum(fc).imag-norm(f,w)**2/(16*math.pi**2),'analytic_FF1_sup_tail_n_ge33_majorant':first/(1-ratio),'sample_wall':rec['sampled_boundary_max']}
def optimize(beta,R,J,w,lam=1e-3,iterations=12000,maxstep=.5):
 H=[[pair(a,b,w) for b in J] for a in J];g=[pair(R,a,w) for a in J]
 # lambda uses physical f normalization; box plus per-step trust maxstep.
 lip=sum(H[i][i] for i in range(18))+lam
 lo=[max(-.2-b,-maxstep) for b in beta];hi=[min(1.8-b,maxstep) for b in beta]
 eta=[0.]*18;y=eta[:];tt=1
 for it in range(iterations):
  grad=[g[i]+sum(H[i][j]*y[j] for j in range(18))+lam*y[i] for i in range(18)]
  en=[max(lo[i],min(hi[i],y[i]-grad[i]/lip)) for i in range(18)]
  tn=(1+math.sqrt(1+4*tt*tt))/2;y=[en[i]+(tt-1)/tn*(en[i]-eta[i]) for i in range(18)];eta=en;tt=tn
 return eta,{'lambda':lam,'iterations':iterations,'trust_max_coefficient':maxstep,'gradient':g,'control_linf':max(map(abs,eta)),'control_l2':math.sqrt(sum(e*e for e in eta))}
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--steps',type=int,default=3);parser.add_argument('--L',type=int,default=72);parser.add_argument('--Q',type=int,default=240);args=parser.parse_args()
 cal=calibrate();(OUT/'CALIBRATION.json').write_text(json.dumps(cal,indent=2));print(json.dumps({'calibration':cal}),flush=True)
 beta=START[:];history=[]
 for step in range(args.steps):
  rec,R,M,J,w=bundle(beta,args.L,args.Q,True)
  (OUT/f'CURRENT_{step:02d}.json').write_text(json.dumps(rec,indent=2));print(json.dumps({'step':step,'current_f_norm':rec['Rnorm_f'],'current_FF1_norm':rec['Rnorm_FF1'],'wall_samples':[rec[s]['sampled_boundary_max'] for s in ['plus','minus']]}),flush=True)
  eta,opt=optimize(beta,R,J,w)
  pred=[sum(e*c[i] for e,c in zip(eta,J)) for i in range(len(R))]
  # The plus/minus derivative convention is J=ap-am, so C=(ap+am)/2.
  aa=[sum(eta[j]*J[j][i] for j in range(9)) for i in range(len(R))]
  bb=[-sum(eta[j]*J[j][i] for j in range(9,18)) for i in range(len(R))]
  CC=[(a+b)/2 for a,b in zip(aa,bb)]
  candidates=[]
  for fraction in [1.]:
   bn=[b+fraction*e for b,e in zip(beta,eta)]
   new,RR,MM,_,ww=bundle(bn,args.L,args.Q,False)
   linear=[r+fraction*j for r,j in zip(R,pred)]
   row={'step':step,'fraction':fraction,'eta':eta,'optimization':opt,'before_f_norm':norm(R,w),'predicted_f_norm':norm(linear,w),'after_f_norm':norm(RR,w),'nonlinear_remainder_f_norm':norm([a-b for a,b in zip(RR,linear)],w),'Jnorm_f':norm(pred,w),'Cnorm_f':norm(CC,w),'slope_pairing':pair(R,pred,w),'C_R_pairing':pair(CC,R,w),'new_response':new}
   (OUT/f'UPDATE_{step:02d}.json').write_text(json.dumps(row,indent=2));print(json.dumps({k:v for k,v in row.items() if k not in ['new_response','eta','optimization']}),flush=True);candidates.append(row)
  chosen=min(candidates,key=lambda x:x['after_f_norm']);history.append({k:v for k,v in chosen.items() if k!='new_response'})
  if chosen['after_f_norm']>=chosen['before_f_norm']:break
  beta=chosen['new_response']['beta']
 (OUT/'HISTORY.json').write_text(json.dumps({'scope':'UNVALIDATED','history':history,'final_beta':beta},indent=2))
if __name__=='__main__':main()
