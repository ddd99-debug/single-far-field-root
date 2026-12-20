"""Exploratory full real-wall scattering and affine mirror control. No intervals."""
import numpy as np
import scipy.special as sp, scipy.linalg as la
from scipy.spatial.distance import cdist
from numpy.polynomial.legendre import leggauss
from scipy.linalg import blas
import json
C=.4
A=np.sqrt(1-C*C)
def collar(t,z,params=None,extra=False):
    s=t+C
    pos=np.abs(s)>1e-20
    d=np.where(pos,abs(s),1.)
    h=(.001/d)**(1/3)
    ell=np.where(pos,np.exp(-h),0)
    v=(.0005/d)**(1/3)
    w=(.02/d)**(1/3)
    # analytic on each open signed side
    M=(2.32-1.04*t)*np.exp(.074*z/(1+z*z*.3))*ell+.2*np.where(pos,np.exp(-v)*np.sin(w),0)
    X=(s*(2*C-s)+s*s*M)/(2*A)
    if params is None and not extra:return X
    # smooth on the actual folded sphere; faster than the oscillating term
    base=s*s*ell/(.08+s*s)
    r=np.sqrt(1-t*t)
    angle=np.arccos(np.clip(z/r,-1,1))
    columns=[]
    for m in range(11):
        a=base*r**m*np.cos(m*angle)
        for j in range(11-m):
            columns.append(a*sp.eval_jacobi(j,m,m,t))
    G=np.array(columns).T
    return G if extra else X+G@params
def grid(n,M,mirror=False,split=(),offset=0):
    a,b=leggauss(n)
    if len(split):
        rows=[];ws=[]
        for l,r in zip([-1,*split],[*split,1]):
            p=max(3,round(n*(np.arccos(l)-np.arccos(r))/np.pi))
            t,w=leggauss(p)
            rows.append((l+r)/2+(r-l)*t/2)
            ws.append(w*(r-l)/2)
        a,b=np.concatenate(rows),np.concatenate(ws)
    phi=(np.arange(M)+.5+offset)*np.pi/M
    return np.repeat(a,M),np.tile(phi,len(a)),np.repeat(b,M)*(2*np.pi/M)
def coords(t,ph):
    r=np.sqrt(1-t*t)
    return r*np.sin(ph),r*np.cos(ph)
def wall(points,params=None):
    t,ph,w=points
    r=np.sqrt(1-t*t)
    y,z=coords(t,ph)
    x=collar(t,z,params)
    # partials at fixed t,z
    dt=1e-6*np.minimum(1.,50*(1-abs(t)))
    dz=1.e-6
    a=(collar(t+dt,z,params)-collar(t-dt,z,params))/(2*dt)
    q=(collar(t,z+dz,params)-collar(t,z-dz,params))/(2*dz)
    n=np.column_stack([t,y*a,z*a-t*q])
    # oriented area vector per dt dphi
    J=la.norm(n,axis=1)
    return np.column_stack([x,y,z]), n/J[:,None], J*w


def mirror(X):
    return X*[-1,1,1]
def kernel(X,S,k,d=None):
    mat=0.
    for sign in [1,-1]:
        src=S*[1,sign,1]
        r=cdist(X,src)
        v=np.exp((1j*k)*r)/r # factor 1/(4pi) absorbed
        if d is not None:
            v*=((1j*k)-1/r)/r*(np.sum(X*d,axis=1)[:,None]-d@src.T)
        mat=mat+v
    return mat
def plane(X,k,d=None):
    a=np.exp((1j*k)*X[:,2])
    return a if d is None else (1j*k*d[:,2])*a
def far(X,S,k):
    return (np.exp((-1j*k)*(X@S.T))+np.exp((-1j*k)*(X@(S*[1,-1,1]).T)))*(4*np.pi)
def visible(n,m,a=A+.025,b=2.25):
    r=np.geomspace(a,b,n)
    tt,p=np.meshgrid(r,np.pi*(np.arange(m)+.5)/m)
    return np.column_stack([np.zeros(tt.size),(tt*np.sin(p)).ravel(),(tt*np.cos(p)).ravel()])
def norm(a,w=None):
    if w is None:return np.sqrt(np.mean(abs(a)**2))
    return np.sqrt((abs(a)**2@w)/np.sum(w))
def outgoing(X,S,k,coef,d=None):
    return plane(X,k,d)+kernel(X,S,k,d)@coef
def solve(n=20,m=14,k=8.,shrink=.21,params=None,fit=1.55,reg=1.e-11,normal=0.):
    W=grid(round(n*fit),round(m*fit),split=(-C,))
    X,N,w=wall(W,params)
    s,sn,_=wall(grid(n,m),params)
    center=np.array([.42,0.,0.])
    S=s-shrink*((1-normal)*(s-center)+normal*sn*.45)
    sw=np.sqrt(w)
    M=sw[:,None]*kernel(X,S,k)
    Q,R=la.qr(M,mode='economic')
    diag=np.abs(np.diag(R))
    if diag.min()<reg*diag.max():
        sv,v,h=la.svd(R,full_matrices=False)
        B=(h.T.conj()*(v/(v**2+(reg*v[0])**2)))@sv.T.conj()
    else:B=None
    def response(f):
        y=Q.T.conj()@(sw[:,None]*f if f.ndim==2 else sw*f)
        return B@y if B is not None else la.solve_triangular(R,y)
    c=response(-plane(X,k))
    q=outgoing(X,S,k,c,N)
    return S,W,X,N,w,c,q,response,diag.max()/diag.min()


def batch(X,S,k,c,d=None):
    return np.concatenate([outgoing(X[l:l+400],S,k,c,None if d is None else d[l:l+400]) for l in range(0,len(X),400)])
def check(n,m,k,shrink,params=None,fit=1.5,reg=1.e-10,normal=0.,full=False):
    S,W,X,N,w,c,q,response,diag=solve(n,m,k,shrink,params,fit,reg,normal)
    Tc=grid(round(n*1.9),round(m*2),split=(-.85,-C,0,.75),offset=.09)
    XC,NC,wc=wall(Tc,params)
    r=batch(XC,S,k,c)
    qc=batch(XC,S,k,c,NC)
    xx=Tc[0]>-C
    Rx=batch(mirror(XC[xx]),S,k,c)
    y=np.sqrt(np.maximum(0,1.-np.sum(S[:,1:]**2,axis=1)))
    left=S[:,0]-collar(-y,S[:,2],params)
    right=collar(y,S[:,2],params)-S[:,0]
    P=visible(32,28)
    G=batch(P,S,k,c,np.tile([1.,0,0],(len(P),1)))
    t,phi,v=grid(32,24)
    y,z=coords(t,phi)
    D=np.column_stack([t,y,z])
    F=far(D,S,k)@c
    Fm=far(mirror(D),S,k)@c
    Ft=(far(np.array([[0.,0.,1.]]),S,k)@c)[0]
    opt=np.imag(Ft)-k*norm(F,v)**2/(4*np.pi)
    result=dict(n=n,m=m,k=k,shrink=shrink,normal=normal,diag=diag,sMargin=min(left.min(),right.min()),strength=la.norm(c),fresh=norm(r,wc),maxFresh=abs(r).max(),q=norm(qc,wc),R=norm(Rx,wc[xx]),L=norm(G.real),G=norm(G),F=norm(F,v),T=norm(F-Fm,v),opt=opt,optFrac=opt/abs(Ft))
    if full:return result,(S,W,X,N,w,c,q,response,diag),(Tc,XC,NC,wc,qc,xx,Rx,P,G,D,F,Fm,v)
    print(json.dumps(result),flush=True)
    return result

if __name__=='__main__':check(18,12,8.,.20)
