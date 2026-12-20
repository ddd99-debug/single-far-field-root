from ring_modes import *
def minimize(D,rho=0.):
    b0,B,A,P,H,c0,factors,conds=D
    K=H+rho*np.eye(H.shape[1])
    M=B.conj().transpose(0,2,1)
    h=M@K@B
    f=(M@((K@b0[:,:,None])-0.5j*c0.conj()[:,:,None]))
    return -np.linalg.solve(h,f)[:,:,0]
def optrow(S,D):
    b0,B,A,P,H,c0,factors,conds=D
    return 4*pi*factors*(np.einsum('mij,mj,mi->m',H,S,S.conj()).real-np.sum(S*c0,axis=1).imag)
def evaluate(E,D,x,radii=(7.,13.),Mobs=256):
    sig,T,fw,scat=E(x)
    factors=D[6]
    m=np.arange(len(T))
    phi=pi*(np.arange(Mobs)+.5)/Mobs
    mat=np.cos(np.outer(phi,m))*factors
    J2=mat@T[:,:,2]
    J3=mat@T[:,:,3]
    J4=mat@(T[:,:,4]-T[:,:,2]*(m[:,None]/np.array(radii))**2)
    ratio=[np.linalg.norm((J2.conj()*J).imag,axis=0)/np.maximum(np.linalg.norm(J2.conj()*J,axis=0),1.e-16) for J in (J3,J4)]
    score=lambda z:list(np.round(z,7))
    return [float(np.sqrt(np.sum(factors[:,None]*abs(sig)**2))),float(scat-fw.imag),float(scat),float(fw.imag),float(np.linalg.norm(T[:,:,:2])),score(abs(J2).min(axis=0)),score(ratio[0]),score(ratio[1])]
