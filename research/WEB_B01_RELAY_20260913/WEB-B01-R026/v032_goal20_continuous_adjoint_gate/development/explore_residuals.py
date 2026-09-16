from pathlib import Path
import numpy as np
b=Path('/mnt/data/WEB_B01_RELAY_20260913/WEB-B01-R026/v031_goal20_schur_feedback/run1')
def load(p):return np.loadtxt(p,skiprows=1,ndmin=2)
f=b/'feedback256';Q=load(f/'schur_inverse.txt');Xp=load(f/'schur_X.txt');Yr=load(f/'schur_Y.txt').T
p=load(f/'schur_primal_shell.txt');s=load(f/'schur_dual_shell.txt').T
w=np.array([8]*128+[1]*128+[1e6,100,10],float)
pnorm=np.maximum(np.linalg.norm(p[:128],axis=0)/8,np.linalg.norm(p[128:],axis=0))
qs=(Q@s)/w[:,None]
snorm=8*np.linalg.norm(qs[:,:128],axis=1)+np.linalg.norm(qs[:,128:],axis=1)
print('dims',p.shape,s.shape,Q.shape)
print('shell pn max weighted',np.max(pnorm*w),'sum weighted',np.sum(pnorm*w))
print('Q s maximum dual',np.max(snorm),'row',np.argmax(snorm))
print('product gate (diagnostic, shell only)',22.318*np.max(snorm)*np.sum(pnorm*w))
print('qs peak',np.unravel_index(np.argmax(abs(qs)),qs.shape),np.max(abs(qs)))
print('Xnorm',np.max(abs(Xp)),np.max(abs(Yr)))
print('qs norms tail block',snorm[-3:]);print('raw qsr norm',np.linalg.norm(qs@p*w[None,:],np.inf))
np.savez('/mnt/data/work_round19/explore_residuals.npz',p=p,s=s,Q=Q,X=Xp,Y=Yr,w=w,pnorm=pnorm,snorm=snorm,qs=qs)
