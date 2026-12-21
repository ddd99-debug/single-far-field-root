"""Search only. Gauss quadrature on a target-adapted sphere. Unit incident plane."""
import numpy as np
import scipy.linalg as la
from scipy.special import j0,j1,eval_legendre,roots_legendre
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebval,chebder
from numpy.polynomial.legendre import legval,legder
from functools import lru_cache
@lru_cache(None)
def gg(N,L,M):
    mu,w=roots_legendre(L)
    d=mu+1
    z=(1-d*d/2)
    c=np.cos(np.pi*(np.arange(M)+.5)/M)
    x=np.cos(np.arange(N)*np.pi/(N-1))[:,None,None]
    y=x*z[None,:,None]+np.sqrt((1-x*x)*(1-z*z)[None,:,None])*c[None,None,:]
    return x,y,d[None,:,None],w[None,:,None],z[None,:,None]
def G(t,k):
    if isinstance(k,int):
        if k==0:return np.zeros_like(t),np.zeros_like(t)
        if k>0:
            c=[0]*k+[1]
            return legval(t,c),legval(t,legder(c))
        if k<-30:
            p=-k-30
            return ((1+t)/2)**p,.5*p*((1+t)/2)**(p-1)
        c=[0]*(-k)+[1]
    else:c=k
    return chebval(t,c),chebval(t,chebder(c))
def Xmat(k,u,N=36,L=38,M=32):
    x,y,d,w,z=gg(N,L,M)
    a,da=G(x,k);a=1+u*a;da*=u
    b,db=G(y,k);b=1+u*b;db*=u
    na=np.sqrt(1+(1-x*x)*(da/a)**2)
    nb=np.sqrt(1+(1-y*y)*(db/b)**2)
    r=np.sqrt((a-b)**2+a*b*d*d)
    dd=(a-b*z+(b*da/a)*(y-z*x))/na
    W=(b*b*nb)*d*w/(2*M*r)
    return (x[:,0,0],a[:,0,0],da[:,0,0],na[:,0,0],r,dd,W)
@lru_cache(maxsize=4)
def interp(N,L,M):
    x,y,*_=gg(N,L,M)
    dd=y.reshape(-1,1)-x[:,0,0]
    z=np.argwhere(abs(dd)<1e-14)
    dd[abs(dd)<1e-14]=1.
    b=(-1.)**np.arange(N);b[0]*=.5;b[-1]*=.5
    w=b/dd
    if len(z):
        w[z[:,0]]=0.
        w[z[:,0],z[:,1]]=1.
    return np.ascontiguousarray(w/w.sum(1)[:,None])
def mat(R,k,u,N=36,L=38,M=32,pack=None):
    if pack is None:pack=Xmat(k,u,N,L,M)
    x,a,da,na,r,dd,W=pack
    k1=np.exp(1j*(R*r))*W*((1j*R-1/r)*(dd/r)-1j*R)
    B=interp(N,L,M)
    J=np.einsum('ij,ijk->ik',k1.reshape(N,-1),B.reshape(N,-1,N),optimize=False)
    J[np.diag_indices(N)]+=.5
    return x,a,da,na,J
def q(R,k,u,sig=1.,N=36,L=38,M=32,pack=None):
    x,a,da,na,J=mat(R,k,u,N,L,M,pack)
    g=np.atleast_1d(sig)
    f=np.sqrt(1-g*g)
    s=np.sqrt(1-x*x);z=x*a
    nr=(1+x*da/a)*s/na
    nz=(x-da*(1-x*x)/a)/na
    E=np.exp(1j*R*np.outer(z,g))
    Y=R*np.outer(s*a,f)
    rhs=E*(1j*(np.outer(nz,g)-1)*j0(Y)-np.outer(nr,f)*j1(Y))
    P=la.solve(J,rhs)
    return x,P,nz
def scan(R,k,N=32,L=36,M=28,umin=-.4,umax=.4,step=25):
    u=np.linspace(umin,umax,step)
    z=np.linspace(-.75,.75,61)
    p=[];v=[]
    for a in u:
        t,Q,nz=q(R,k,a,np.append(z,1.),N,L,M)
        p.append(Q[:,-1])
        v.append(Q[0,:-1])
    def wind(p):
        p=np.asarray(p)
        d=np.angle(np.roll(p,-1,1)/p)
        e=np.angle(np.roll(p,-1,0)/p)
        w=(d-e+np.roll(e,-1,1)-np.roll(d,-1,0))[:-1,:-1]
        return np.argwhere(abs(w)>3)
    out=[]
    for i,j in wind(p):
        us,s=(u[i]+u[i+1])/2,(t[j]+t[j+1])/2
        a,da=G(s,k)
        w=us*da/(1+us*a)
        NZ=(s-w*(1-s*s))/np.sqrt(1+(1-s*s)*w*w)
        if abs(NZ)<.78:
            out.append((float(us),float(s),float(NZ)))
    pot=[(float((u[i]+u[i+1])/2),float((z[j]+z[j+1])/2)) for i,j in wind(v)]
    return out,pot
