# Floating diagnostic ONLY. Not an acceptance certificate.
from pathlib import Path
import json, math, numpy as np
from fractions import Fraction as F
root=Path('/mnt/data/work_round08/research/WEB_B01_RELAY_20260913');g=root/'GOAL20B_20260916'
def load(v,p):return json.loads((g/v/p).read_text())
def fl(o):
 if isinstance(o,(float,int,str)):return float(o)
 if 'lower'in o:return max(abs(fl(o['lower'])),abs(fl(o['upper'])))
 if 'numerator'in o:return float(F(int(o['numerator']),int(o['denominator'])))
 if 'binary_scale'in o:return float(F(int(o['hi_integer']),1<<o['binary_scale']))
 raise TypeError(list(o))
b2=load('outer_radial_transfer_v001','run1/outer_radial_certificate.json');b3=load('zero_trace_moments_v001','run1/zero_trace_certificate.json');b4=load('representation_bridge_v001','run1/representation_bridge_certificate.json');b5=load('inner_geometry_transport_v001','run1/inner_geometry_certificate.json');b7=load('source_covariance_v001','run1/transfer/source_transfer_certificate.json')
src=b5['source_intervals'];a,b,alpha,beta=[fl(src[k]) for k in ['a','b','alpha','beta']];am=abs(alpha);v=.1;A=1.0003;BC=A*b/a
u=fl(b5['exact_projected_background_root']['source_centre']['u']);z=complex(*[fl(b5['exact_projected_background_root']['source_centre'][k]) for k in ['z_real','z_imag']]);c=u+1j*v;uc=1.545345
DU=fl(b5['source_gap']['du']);DZ=sum(fl(b5['source_gap'][k]) for k in ['dx','dy']);CP=(1+u/v)/am
h0=fl(b2['fixed_constants']['height']);hg=2e-12;hb=h0+hg;rlo=b-hb;dn=.99967
fn=root/'WEB-B01-R026/v031_goal20_schur_feedback/inputs/head128_source_outgoing.txt';t=fn.read_text().split();sc=np.array([complex(float(t[i]),float(t[i+1])) for i in range(2,len(t),2)]).reshape((192,3));coeff=sc[:,0]+c*sc[:,1]+z*sc[:,2]
fn=root/'WEB-B01-R026/v031_goal20_schur_feedback/run1/feedback256/schur_X.txt';xx=np.array(list(map(float,fn.read_text().split()[2:]))).reshape((256,259));ww=np.array([8]*128+[1]*128+[1e6,100,10]);xs=np.r_[np.ones(128),abs(xx[128:])@ww];ys=np.r_[8*np.ones(128),abs(xx[:128])@ww]
p=np.array([[fl(x) for x in row['coefficients']] for row in b2['all_259_exact_exterior_rows']])
qR=np.array([abs(fl(x['v_b_over_v_a_real'])) for x in b2['all_256_exact_reference_radial_ratios']]);qI=np.array([abs(fl(x['v_b_over_v_a_imag'])) for x in b2['all_256_exact_reference_radial_ratios']]);q=qR+qI
n=np.arange(256);dv=2*math.exp(b+2*hb)*hb;dvp=4*math.exp(b+2*hb)*hb
Wdict={fl(x['radius']):fl(x['complete_W_value_upper']) for x in b3['complete_trace_kernel_contours']}
print('b4 circle keys',[(k,len(vv)) for k,vv in b4.items() if isinstance(vv,list)])
DD=b4['all512_coefficients'] if 'all512_coefficients'in b4 else None
print('delta keys',list(b4))
circles=[]
remainders=[]
for rho in sorted(Wdict):
 s=BC*rho;xm=(s+1/s)/2;sm=(s+1/s)/2;P3=5/16*(s**3+s**-3)+3/16*(s+s**-1);Pd=(15*xm*xm+3)/2
 H=am*v+beta*v*abs(uc-u)*P3;Hp=beta*v*abs(uc-u)*Pd;Hd=beta*v*P3;Hdp=beta*v*Pd
 pref=np.sqrt(n+.5)*a/rlo*(a*s/(A*rlo))**n
 ar=pref*(qR+dv);ai=pref*(qI+dv)
 der=np.r_[1,b*math.exp(a)*q[:-1]/(2*n[1:]-1)]+dvp
 ar1=pref*der+(n+1)*ar/rlo;ai1=pref*der+(n+1)*ai/rlo
 # second derivative from full Helmholtz radial ODE (same angular mode)
 ar2=2*ar1/rlo+(1+n*(n+1)/rlo**2)*ar;ai2=2*ai1/rlo+(1+n*(n+1)/rlo**2)*ai
 arM=n*(n+1)/2*ar;aiM=n*(n+1)/2*ai;ar1M=n*(n+1)/2*ar1;ai1M=n*(n+1)/2*ai1
 plane=math.exp((b+hb)*(s-1/s)/2+hb*xm);plane1=xm*plane;plane2=xm*xm*plane
 def restI(rr,ii,pp):return (abs(coeff.real)*ii[:192]+abs(coeff.imag)*rr[:192]).sum()+abs(z)*pp
 def restAbs(rr,ii,pp):return (abs(coeff)*(rr[:192]+ii[:192])).sum()+abs(z)*pp
 RI=restI(ar,ai,plane);RIR=restI(ar1,ai1,plane1);RIRR=restI(ar2,ai2,plane2);RIM=restI(arM,aiM,(b+hb)*plane);RIRM=restI(ar1M,ai1M,(1+(b+hb)*xm)*plane)
 RA1=restAbs(ar1,ai1,plane1);RA2=restAbs(ar2,ai2,plane2)
 Jaux=1/(1-2*hb/rlo-hb*hb*(1+12/rlo**2));f3b=Jaux*hb;f3r=Jaux;f3rr=(2/rlo+hb*(1+12/rlo**2))*Jaux
 M=beta*f3b*P3+RI/v;Mr=beta*f3r*P3+RIR/v;Mrr=beta*f3rr*P3+RIRR/v;Mmu=beta*f3b*Pd+RIM/v;Mrmu=beta*f3r*Pd+RIRM/v
 # projected derivative radial uses auxiliary cancellation.
 dr=(2/rlo+hb)*Jaux+CP*RA2
 wprime=6/rlo**2*Jaux*hb*hb/(1-2*hb/rlo-hb*hb);w2=2/rlo*wprime+hb*wprime+12/rlo**2*f3b
 qb=beta*P3*wprime+RIR/v+beta*P3*CP*RA1
 qbr=beta*P3*w2+RIRR/v+beta*P3*CP*RA2
 cb=H*(beta*P3+qb/dn);cr=H*(qbr/dn+qb*dr/dn**2)
 em=(Hp*M+H*Mmu)/dn;erm=(Hp*Mr+H*Mrmu)/dn+(Hp*M+H*Mmu)*dr/dn**2
 # Sums of trial I and P; source p-m/alpha cancellation is kept.
 def trials(rr,ii):
  L=(xs*ii/v+ys*(rr+u*ii/v)).sum()+110e-17*plane/v
  P=(xs*(rr+u*ii/v)+ys*abs(c)**2*ii/v).sum()/am+110e-17*CP*plane
  return L,P
 L,P=trials(ar,ai);Lr,Pr=trials(ar1,ai1);Lm,Pm=trials(arM,aiM)
 # replace plane factors for derivatives above
 Lr+=110e-17*(plane1-plane)/v;Pr+=110e-17*CP*(plane1-plane)
 Lm+=110e-17*((b+hb)*plane-plane)/v
 Jsum=P+1e6*RI/(am*v);Jrsum=Pr+1e6*RIR/(am*v)
 v0r=H*Lr+Hd*Mr*1e6
 v0m=Hp*L+H*Lm+(Hdp*M+Hd*Mmu)*1e6
 e0=v0r+cr*Jsum+cb*Jrsum+sm/rlo*(v0m+erm*Jsum+em*Jrsum)+sm/rlo**2*em*Jsum
 e1=cb*Jsum/rlo+sm/rlo**2*em*Jsum
 # bound actual root gap using W and finite Delta plus source projector; use 4.452e-20 globally (safe only inner? use ext global 2.321e-21)
 def sourceI(j,rr,ii):return (abs(sc[:,j].real)*ii[:192]+abs(sc[:,j].imag)*rr[:192]).sum()
 sourceerr=DU/(am*v)*(sourceI(0,ar,ai)+(u+fl(src['u']))*sourceI(1,ar,ai)+abs(z)*((abs(sc[:,2])*(ar[:192]+ai[:192])).sum()+plane))+CP*DZ*((abs(sc[:,2])*(ar[:192]+ai[:192])).sum()+plane)
 gap=min(hg,(CP*(Wdict[rho]+2.321e-21)+sourceerr)/dn)
 gm=(A/a*(b+hb)/s)
 bounds=np.array([gap*(e0+m*e1)*gm**m for m in range(1,259)])
 print('rho',rho,'gap',gap,'E0',e0,'source_v0r',Hd*Mr*1e6,'bnd1',bounds[0], 'bnd18',bounds[17])
 circles.append(bounds)
 rem0=e0-Hd*Mr*1e6+Hd*(beta*f3rr*hb*P3+RIR/v)*1e6
 rem=np.array([gap*(rem0+m*e1)*gm**m for m in range(1,259)])
 remainders.append(rem)
 print('remainder E0',rem0)
bs=np.min(circles,axis=0);rows=abs(p)@bs
print('max full root bound',max(rows),'row',np.argmax(rows),'row256',rows[256]);print('freq contrib163',[(i+1,abs(p[163,i])*bs[i]) for i in range(20)])

rb=np.min(remainders,axis=0);rrows=abs(p)@rb
print('root exact rankone remainder bound',max(rrows), 'row',np.argmax(rrows),'row256',rrows[256])
print('remainder contrib163',[(i+1,abs(p[163,i])*rb[i]) for i in range(20)])
