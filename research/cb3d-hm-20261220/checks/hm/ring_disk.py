from ring_energy import *
def disk(E,D,a,b,rings,M,L=72,N=512):
    n=np.arange(M+1)
    t,w=np.polynomial.legendre.leggauss(L)
    t=(1+t)*a/2
    w=w*a/2*t
    # barycentric vectors [1,x_1,...] -> incident and constrained amplitudes
    b0,B,A,P,H,c0,factors,conds=D
    V=np.concatenate((b0[:,:,None],B),axis=2)
    I=np.einsum('mij,mjk,mkl->mil',V.conj().transpose(0,2,1),H,V)
    Pp=np.einsum('mi,mij->mj',c0,V)
    I[:,0,:]+=0.5j*Pp
    I[:,:,0]-=0.5j*Pp.conj()
    G=np.zeros_like(I)
    mass=np.zeros_like(I)
    for u,cw in zip(t,w):
        nr=np.array([radial_rows(u,c,M,N=N,J=1) for c in rings]).transpose(2,1,0)
        f=nr@V
        f[:,:,0]+=np.array([jv(u,M,d) for d in range(2)]).T
        G+=cw*(f[:,1,:,None].conj()*f[:,1,None,:]+((n/u)**2-1)[:,None,None]*f[:,0,:,None].conj()*f[:,0,None,:])
        mass+=cw*f[:,0,:,None].conj()*f[:,0,None,:]
    return I,G,mass
def opt(H):
    A=H[:,1:,1:]
    mi=np.linalg.eigvalsh(A)[:,0]
    x=-np.linalg.solve(A,H[:,1:,:1])[:,:,0]
    return mi,x, H[:,0,0].real+(H[:,0,1:]*x).sum(axis=1).real
def quad(H,x):
    v=np.column_stack([np.ones(len(x)),x])
    return (v.conj()*(H@v[:,:,None])[:,:,0]).sum(axis=1).real
