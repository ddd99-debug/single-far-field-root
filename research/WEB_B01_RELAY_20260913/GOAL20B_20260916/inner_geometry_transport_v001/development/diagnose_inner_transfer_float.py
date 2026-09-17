import json,math
from pathlib import Path
import numpy as np
W=Path('/mnt/data/goal20b_work05/web')
def f(x):
 if isinstance(x,dict):
  if 'hi_integer' in x:return int(x['hi_integer'])/2**x.get('binary_scale',512)
  if 'numerator' in x:return int(x['numerator'])/int(x['denominator'])
 return float(x)
same=json.loads((W/'WEB-B01-R026/v024_goal20_same_phase_fredholm/run1/same_phase_certificate.json').read_text());src=same['source'];a=f(src['a']);al=abs(f(src['alpha']));u=f(src['u']);z=complex(f(src['z_real']),f(src['z_imag']));v=.1;c=complex(u,v);d0=f(same['normal_correction']['d0']);s=1.0006
b1=json.loads((W/'GOAL20B_20260916/density_jet_v001/run1/density_jet_certificate.json').read_text())
gap=json.loads((W/'WEB-B01-R026/v026_goal20_exact_phase_lift/inputs/input_gap_certificate.json').read_text());eg=f(gap['value_first_second_weighted_sum_upper'][0]);du,dx,dy=map(f,gap['source_du_dx_dy_discrepancy_upper']);dz=dx+dy
rec=json.loads((W/'WEB-B01-R026/v026_goal20_exact_phase_lift/run1/lift/phase_lift_certificate.json').read_text());lip=1.0003*f(rec['epsilon_true_D_s'])/(1.0003-5e-5);dr=eg/(1-lip);dw=1.0003/a*dr;dm=dw*(1+(1.0003-5e-5)**-2)/2
raw=(W/'WEB-B01-R026/v031_goal20_schur_feedback/inputs/head128_source_outgoing.txt').read_text().split();sc=np.array(list(map(float,raw[2:]))).reshape(192,3,2);sc=sc[:,:,0]+1j*sc[:,:,1]
raw=(W/'WEB-B01-R026/v031_goal20_schur_feedback/run1/feedback256/schur_X.txt').read_text().split();X=np.array(list(map(float,raw[2:]))).reshape(256,259)
y=np.zeros((256,259));x=y.copy();y[:128,:128]=np.eye(128);x[:128,128:256]=np.eye(128);y[128:]=-X[:128];x[128:]=-X[128:]
weights=np.array([8]*128+[1]*128+[1e6,100,10]);coeff=np.abs(x+c*y)+du*np.abs(y)
Rlo=a-d0;B0=1+math.exp(a)*(math.exp(2*d0)-1);B1=2*math.exp(a+2*d0);B2=4*math.exp(a+2*d0)
def vals(s):
 n=np.arange(256);pref=1.0003**(-n)*np.sqrt(n+.5)*(a/Rlo)**(n+1)*s**n
 M0=pref*B0;M1=pref*(B1+(n+1)/Rlo*B0);M2=pref*(B2+2*(n+1)/Rlo*B1+(n+1)*(n+2)/Rlo**2*B0);MA=M0*n*(n+1)/2;MRA=M1*n*(n+1)/2
 xx=(s+1/s)/2;P=(5/16)*(s**3+s**-3)+(3/16)*(s+s**-1);Pd=(15*xx**2+3)/2
 J0=1/a**2/(1-2*d0/Rlo-d0*d0);J3=1/a**2/(1-2*d0/Rlo-d0*d0*(1+12/Rlo**2));F0=(2/Rlo+d0)*J0;F3=(2/Rlo+d0*(1+12/Rlo**2))*J3;pe=math.exp((a+d0)*xx)
 bg=np.abs(sc[:,0]+c*sc[:,1]+z*sc[:,2])+du*np.abs(sc[:,1])+dz*np.abs(sc[:,2]);bc=np.sum(bg*M1[:192])+J0+abs(c)*J3*P+abs(z)*xx*pe
 brr=np.sum(bg*M2[:192])+F0+abs(c)*F3*P+abs(z)*xx**2*pe
 brm=np.sum(bg*MRA[:192])+abs(c)*J3*Pd+abs(z)*(1+(a+d0)*xx)*pe
 bu=np.sum(np.abs(sc[:,1])*M1[:192])+J3*P;bp=np.sum(np.abs(sc[:,2])*M1[:192])+xx*pe
 V=coeff.T@M0;Vr=coeff.T@M1;Vm=coeff.T@MA;Y=np.abs(y).T@M0
 V[256]+=d0*J3*P;Vr[256]+=J3*P;Vm[256]+=d0*J3*Pd;V[257:]+=pe*1e-17;Vr[257:]+=xx*pe*1e-17;Vm[257:]+=(a+d0)*pe*1e-17
 return bc,brr,brm,bu,bp,V,Vr,Vm,Y
bc,brr,brm,bu,bp,V,Vr,Vm,Y=vals(s)
db=dr*brr+dm*brm+du*bu+dz*bp;deltaV=dr*Vr+dm*Vm+du*Y
phase=(db*V+bc*deltaV)/v
phase_sum=weights@phase
print('eg,dr,dm,du,b,rr,rm,bu,bp,db',eg,dr,dm,du,bc,brr,brm,bu,bp,db)
print('total weighted V,deltaV,phase',weights@V,weights@deltaV,phase_sum)
bc,brr,brm,bu,bp,V,Vr,Vm,Y=vals(1)
db=eg*brr+du*bu+dz*bp;dv=eg*Vr+du*Y;cp=(1+u/v)/al;dd=cp*db+du/(al*v)*bc;dmin=9.6245;dcent=dmin-dd;deltaN=cp*dv+du/(al*v)*V
amp=73*(deltaN/dmin+cp*V*dd/(dmin*dcent));amp_sum=weights@amp
rows=[]
for r in b1['preconditioned_inner_phase_rows']:
 p=f(r['inner_phase_l2_upper']);ai=f(r['amplitude_coefficient_abs']);rows.append((p*phase_sum+ai*amp_sum,p*phase_sum,ai*amp_sum))
i=max(range(259),key=lambda i:rows[i][0]);print('amp',amp_sum,'maxrow',i,rows[i])
# Actual finite-background projection-root at the saved central source: no scalar root solver.
b=f(src['b']);beta=f(src['beta']);H=9.92;h0=2.3704443992397601e-10;rad=2e-12;rlo=b-h0-rad;de=h0+rad
b2p=Path('/mnt/data/GOAL20B_round02_payload/research/WEB_B01_RELAY_20260913/GOAL20B_20260916/outer_radial_transfer_v001/run1/outer_radial_certificate.json');b2=json.loads(b2p.read_text())
rat=[]
for t in b2['all_256_exact_reference_radial_ratios']:
 def ivabs(q):return max(abs(f(q['lower'])),abs(f(q['upper'])))
 rat.append(ivabs(t['v_b_over_v_a_real'])+ivabs(t['v_b_over_v_a_imag']))
vr=np.array(rat[:192])+2*math.exp(b+2*de)*de;v1=np.zeros(192);v2=np.zeros(192)
v1[0]=1;v2[0]=1
for n in range(1,192):v1[n]=b*math.exp(a)*rat[n-1]/(2*n-1)
for n in range(1,192):v2[n]=math.exp(a)*rat[n-1]/(2*n-1)+b/(2*n-1)*v1[n-1]*math.exp(a)
v1+=4*math.exp(b+2*de)*de;v2+=8*math.exp(b+2*de)*de
n=np.arange(192);pf=np.sqrt(n+.5)*1.0003**(-n)*(a/rlo)**(n+1)*H**n
BB0=pf*vr;BB2=pf*(v2+2*(n+1)/rlo*v1+(n+1)*(n+2)/rlo**2*vr)
H0=np.abs(sc[:,0])@BB0;H1=np.abs(sc[:,1])@BB0;H2=np.abs(sc[:,2])@BB0
Pbound=math.exp((b+de)*H)+H2 # too crude exp69; use mu AH=(H+H^-1)/2? norm mu=H, not H/2, yes.
Pbound=math.exp((b+de)*H)+H2
rest=H0+abs(c)*H1+abs(z)*Pbound
sourcegap=du*(cp*H1+rest/(al*v))+cp*dz*Pbound
print('root source bounds',H0,H1,H2,Pbound,rest,sourcegap)
Pplane=math.exp(b*(10-1/10)/2)*(1+2*H/(10-H))*math.exp(de*H)
Pbound=Pplane+H2;rest=H0+abs(c)*H1+abs(z)*Pbound
sourcegap=du*(cp*H1+rest/(al*v))+cp*dz*Pbound
mw=1.543879647479e-14;dv=2.321e-21;wr=1.543886966866e-10;drdel=6.437e-20
eta=cp*(mw/(1-h0/1e-4)+dv)+sourcegap
H0r=(np.abs(sc[:,0])*pf*(v1+(n+1)/rlo*vr)).sum();H1r=(np.abs(sc[:,1])*pf*(v1+(n+1)/rlo*vr)).sum();H2r=(np.abs(sc[:,2])*pf*(v1+(n+1)/rlo*vr)).sum()
qsource=du*(cp*H1r+(H0r+abs(c)*H1r+abs(z)*(Pplane*H+H2r))/(al*v))+cp*dz*(Pplane*H+H2r)
aux_den0=1-2*de/rlo-de**2;aux_den3=1-2*de/rlo-de**2*(1+12/rlo**2)
J0=al/aux_den0;J3=beta/aux_den3;Haux0=(2/rlo+de)*J0;Haux3=(2/rlo+de*(1+12/rlo**2))*J3
normP3=(5/8)*H**3+(3/8)*H
Brr=Haux0+abs(c)*Haux3*normP3+(np.abs(sc[:,0]+c*sc[:,1]+z*sc[:,2])*BB2).sum()+abs(z)*H**2*Pplane
qroot=3.966907e-5+cp*(wr+drdel)+qsource+rad*cp*Brr
print('root via Cauchy',Pplane,sourcegap,eta,'Br2',Brr,'qroot',qroot,'self',eta+qroot*rad, 'r',rad)
