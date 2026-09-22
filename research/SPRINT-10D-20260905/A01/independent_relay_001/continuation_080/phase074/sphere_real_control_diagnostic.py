import json,sys,math,time
import numpy as np
from scipy.special import spherical_jn,spherical_yn
from numpy.polynomial.legendre import leggauss,legvander
from pathlib import Path
out=Path(__file__).resolve().parent
M=80; Q=512; a=6.0; c=2.0
x,w=leggauss(Q); V=legvander(x,M); n=np.arange(M+1)
h=spherical_jn(n,a)+1j*spherical_yn(n,a)
j=spherical_jn(n,a)
fcoef=1j*(2*n+1)*j/h
gcoef=(1j)**(n-1)*(2*n+1)/(a*a*h)
f=V@fcoef; g=V@gcoef
phase=np.exp(1j*c*(1-x)); delta=(phase-1/phase)*f
norm=lambda z:float(np.sqrt(2*np.pi*np.sum(w*np.abs(z)**2)))
mult=(-1j)**(n+1)/h
proj=lambda z:(2*n+1)/2*(V.T@(w*z))
Ap=[]; Am=[]
for ell in range(33):
 b=-proj(V[:,ell]*g)
 base=V@(mult*b)
 Ap.append(phase*base); Am.append(-base/phase)
Ap=np.stack(Ap,axis=1);Am=np.stack(Am,axis=1)
Dplus=proj(delta/phase);Dminus=proj(delta*phase)
qp=np.real(-g*(V@(mult*np.conj(Dplus))))
qm=np.real(g*(V@(mult*np.conj(Dminus))))
B=float(2*np.pi*np.sum(w*(np.abs(qp)+np.abs(qm))))
rows=[]
weight=np.sqrt(2*np.pi*w)
for L in [2,4,8,12,16,24,32]:
 A=np.concatenate([Ap[:,:L+1],Am[:,:L+1]],axis=1)
 Astack=np.concatenate([weight[:,None]*A.real,weight[:,None]*A.imag],axis=0)
 target=np.concatenate([-weight*delta.real,-weight*delta.imag])
 coeff,_,rank,sv=np.linalg.lstsq(Astack,target,rcond=1e-13)
 hp=V[:,:L+1]@coeff[:L+1];hm=V[:,:L+1]@coeff[L+1:]
 residual=delta+A@coeff
 qtest=float(np.real(2*np.pi*np.sum(w*np.conj(delta)*(A@coeff))))
 qdirect=float(2*np.pi*np.sum(w*(hp*qp+hm*qm)))
 rows.append(dict(L=L,rank=int(rank),relative_residual=norm(residual)/norm(delta),max_hplus=float(max(abs(hp))),max_hminus=float(max(abs(hm))),hplus_north=float(sum(coeff[:L+1])),hminus_south=float(sum(coeff[L+1:]*(-1.)**np.arange(L+1))),coefficient_l2=float(np.linalg.norm(coeff)),smallest_sv=float(sv[-1]),dual_identity_error=qtest-qdirect,coeff=coeff.tolist()))
trans=[]
for cnew in [2.,1.95,1.9,1.75,1.5,1.,0.5,0.]:
 dn=2j*np.sin(cnew*(1-x))*f
 trans.append(dict(center=cnew,residual=norm(dn),relative=norm(dn)/norm(delta),exclusive_axial_margin=6+cnew-7.75))
record=dict(scope='BINARY64 finite quadrature/mode diagnostic; no tail/interval/nonlinear certificate',M=M,Q=Q,radius=a,centers=[c,-c],norm_delta=norm(delta),norm_f=norm(f),dual_B=B,quarter_control_lower_diagnostic=.75*norm(delta)**2/B,half_control_lower_diagnostic=.5*norm(delta)**2/B,rows=rows,translation=trans)
(out/'SPHERE_REAL_CONTROL_DIAGNOSTIC.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in record.items() if k!='rows'},indent=2))
for row in rows: print(json.dumps({k:v for k,v in row.items() if k!='coeff'}))
