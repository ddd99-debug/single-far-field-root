"""Two exact circular trace rows per rim before truncation. K=1, cos azimuth."""
import numpy as np
from numpy import pi
from scipy import special as sp, linalg as la, optimize as so
import json
def radial_rows(r,c,M,N=1024,J=4,tilt=.78):
    # Fourier coefficient by shifted trapezoidal contour. phi=psi-i*tau
    R=max(r,c); q=min(r,c)/R
    tau=-tilt*np.log(q)
    phi=np.arange(N)*(2*pi/N)-1j*tau
    D=[r*r+c*c-2*r*c*np.cos(phi),2*(r-c*np.cos(phi)),1.]
    L=[np.sqrt(D[0])]
    F=[np.exp(1j*L[0])/L[0]]
    for n in range(1,J+1):
        L.append(((D[n] if n<3 else 0)-sum(L[j]*L[n-j] for j in range(1,n)))/(2*L[0]))
        # L F'=(iL-1)L' F
        ll=sum((j+1)*L[j+1]*F[n-1-j] for j in range(n))
        conv=sum(L[h]*(j+1)*L[j+1]*F[n-1-j-h] for h in range(n) for j in range(n-h))
        F.append((1j*conv-ll-sum(L[h]*(n-h)*F[n-h] for h in range(1,n)))/(n*L[0]))
    return np.fft.fft(np.asarray(F),axis=1)[:,:M+1]/N*np.exp(-tau*np.arange(M+1))[None,:]*sp.factorial(np.arange(J+1))[:,None]
def optical(rings,M):
    # int sinc(D), stable even at r=c
    x,w=np.polynomial.legendre.leggauss(96)
    w=w/2
    J=sp.jv(np.arange(M+1)[:,None,None],rings[None,:,None]*np.sqrt(1-x*x)[None,None,:])
    return (J*w)@J.transpose(0,2,1)
def jv(r,M,j=0):
    n=np.arange(M+1)
    return 1j**n*sp.jvp(n,r,j)
def data(a=7.,b=13.,rings=None,M=30,N=1024,tilt=.78):
    if rings is None:rings=np.array([8.,9.,10.,11.,12.])
    rr=[a,b]; nj=len(rings)
    A=np.array([[radial_rows(r,c,M,N,4,tilt) for c in rings] for r in rr]).transpose(3,0,2,1)
    P=np.array([[jv(r,M,d) for d in range(5)] for r in rr]).transpose(2,0,1)
    use=[0,1,nj-2,nj-1]; free=list(range(2,nj-2)); dim=len(free)
    n=np.arange(M+1)
    pinv=[]; conds=[]
    for m in n:
        mm=A[m,:,:2,:].reshape(4,nj)
        h=mm[:,use]
        scale=la.norm(h,axis=0)
        C=h/scale
        conds.append(np.linalg.cond(C))
        pinv.append(la.inv(C)/scale[:,None])
    pinv=np.array(pinv)
    b0=np.zeros((M+1,nj),complex)
    b0[:,use]=-np.einsum('mij,mj->mi',pinv,P[:,:,:2].reshape(M+1,4))
    B=np.zeros((M+1,nj,dim),complex)
    B[:,free]=np.eye(dim)
    B[:,use]=-pinv@A[:,:,:2,:].reshape(M+1,4,nj)[:,:,free]
    H=optical(rings,M)
    c0=np.array([jv(c,M).conj() for c in rings]).T
    factors=np.where(n==0,1.,2.)
    def evals(x):
        sig=b0+np.einsum('mij,mj->mi',B,x)
        rows=P+np.einsum('nijk,nk->nij',A,sig)
        fw=4*pi*np.sum(np.einsum('mi,mi->m',sig,c0)*factors)
        scat=4*pi*np.einsum('m,mij,mj,mi->',factors,H,sig,sig.conj()).real
        return sig,rows,fw,scat
    return evals,(b0,B,A,P,H,c0,factors,np.array(conds))
if __name__=='__main__':
    for M in [18,26,36,46,56]:
        E,D=data(M=M)
        sig,T,fw,scat=E(np.zeros((M+1,1)))
        print(M,la.norm(sig),la.norm(T[:,:,:2]),fw,scat,D[-1].max(),la.norm(D[1],axis=1).max())
