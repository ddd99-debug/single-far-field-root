"""MT cost. Exploratory floating only. No finite-dimensional root certifies the PDE.
Use numpy 2 and scipy 1.17. Run python -B cost-probe.py with options below.
"""
import os
for name in ("MKL_NUM_THREADS","OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"):
    os.environ[name]='1'
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.spatial.distance import cdist
import scipy.linalg as la
import scipy, sys,json,argparse
P0=np.array([[0.,0.,4.]])
mirror=np.array([-1.,1.,1.])
def basis(u,m=3):
    v,y,z=u.T
    return np.array([v**c*y**a*z**(d-c-a) for d in range(m+1) for c in range(min(1,d)+1) for a in range(d-c+1)]).T
def f(u,t=None):
    v,y,z=u.T
    h=(y+z+y*z+v*y)/8
    if t is not None:h=h+basis(u)@t
    return v+v**2*h
def radius(u,t=None):
    return 4*np.exp(f(u,t))
def grid(n,m,tilt=.4,delta=.5,latitude=False):
    s,g=leggauss(n)
    v=(s+tilt)/(1+tilt*s)
    w=g*(1-tilt**2)/(1+tilt*s)**2
    h=np.sqrt(1-v*v)
    y=[max(1,int(np.rint(np.sqrt(1-a*a)*m))) if latitude else m for a in s]
    a=np.concatenate([(np.arange(k)+delta)*2*np.pi/k for k in y])
    return np.column_stack((np.repeat(v,y),np.repeat(h,y)*np.sin(a),np.repeat(h,y)*np.cos(a))),np.repeat(w*2*np.pi/np.array(y),y)
def wall(u,t=None):
    # differentiate log radius as a polynomial in ambient u
    a=radius(u,t)
    p=np.column_stack([f(u+1.e-20j*d,t).imag*1.e20 for d in np.eye(3)])
    nv=u*(1+np.sum(u*p,axis=1))[:,None]-p
    norm=la.norm(nv,axis=1)
    return u*a[:,None],nv/norm[:,None],a*a*norm
def points(j,D,plus=False,b=4):
    m=(j&-j).bit_length()-1
    angle=np.pi/(12*(1+m))
    w=2*j+int(plus)
    return np.array([0.,0.,b])+np.array([0.,np.sin(angle),np.cos(angle)])/(D+np.cbrt(w))
def kernel(X,S,d=None):
    r=cdist(X,S)
    A=np.exp(1j*r)/r
    if d is not None:
        A*=(1j-1/r)/r*(np.sum(X*d,axis=1)[:,None]-d@S.T)
    return A
def FF(Q,S):
    return (4*np.pi)*np.exp(-1j*(Q@S.T))
def rms(x,w):
    return np.sqrt(np.sum(abs(x)**2*w)/np.sum(w))
def dirs(x,k=0):
    return np.broadcast_to(np.eye(3)[k],x.shape)
def batch(x,s,t,d=None):
    return np.concatenate([kernel(x[i:i+200],s,None if d is None else d[i:i+200])@t for i in range(0,len(x),200)])
def solve(n,D,t=None,shrink=.32,center=4.,tilt=.36,fit=1.6,der=True,rows=8,full=True,reg=1e-10):
    m=2*n
    a,b=round(n*fit),round(m*fit)
    u,w=grid(a,b,tilt,delta=.16)
    X,N,A=wall(u,t)
    q=np.sqrt(w*A)
    u0,_=grid(n,m,tilt,delta=.47,latitude=True)
    S=wall(u0,t)[0]*(1-shrink)+np.array([center*shrink,0,0])
    d=la.norm(S,axis=1)
    clearance=radius(S/d[:,None],t)-d
    assert clearance.min()>0
    C=kernel(X,S)
    C*=q[:,None]
    Q,R=la.qr(C,mode='economic',overwrite_a=True,check_finite=False)
    diag=abs(R.diagonal())
    ranktest=float(diag.max()/diag.min())
    if ranktest<=1/reg:
        def apply(rhs):return la.solve_triangular(R,Q.conj().T@(q[:,None]*rhs),check_finite=False)
    else:
        a0,d0,b0=la.svd(R,full_matrices=False)
        T=(b0.conj().T*(d0/(d0*d0+(reg*d0[0])**2)))@a0.conj().T
        def apply(rhs):return T@(Q.conj().T@(q[:,None]*rhs))
    c=apply(-np.exp(1j*X[:,2:3]))[:,0]
    def press(x,norm):
        return 1j*norm[:,2]*np.exp(1j*x[:,2])+batch(x,S,c,norm)
    def total(x):
        return np.exp(1j*x[:,2])+batch(x,S,c)
    if der:
        speed=np.sum(X*N,axis=1)*u[:,0]**2
        E=apply(-(press(X,N)*speed)[:,None]*basis(u))
    del C,apply,Q,R
    P=np.vstack([points(j,D,l) for j in range(1,rows+1) for l in [0,1]]+[P0.flatten(),[0.,.21,4.3]])
    xk=kernel(P,S,dirs(P))
    L=xk@c
    Pn=wall(np.array([[0.,0.,1.]]),t)[1]
    q0=press(P0,Pn)[0]
    meta=dict(n=n,D=D,t=None if t is None else t.tolist(),shrink=shrink,center=center,tilt=tilt,fit=fit,regularizer=reg,
              source_count=len(S),fit_count=len(X),qr_ratio=ranktest,c_norm=la.norm(c),source_radial_margin=clearance.min(),
              q0=[q0.real,q0.imag],u0=[total(P0)[0].real,total(P0)[0].imag],real=L.real.tolist(),imag=L.imag.tolist())
    if der:
        J=xk@E
        meta.update(d_real=J.real.tolist(),d_imag=J.imag.tolist())
    if full:
        V,y=grid(round(n*1.91),round(m*1.91),tilt-.04,delta=.37)
        B,M,H=wall(V,t)
        y*=H
        u2,w2=grid(round(n*1.91),round(m*1.91),0.,delta=.37)
        a2=u2[:,0].copy()
        u2[:,0]=(a2+1)/2
        u2[:,1:]*=np.sqrt((1-u2[:,0]**2)/(1-a2**2))[:,None]
        w2*=.5
        X2,_,A2=wall(u2,t)
        U=total(B)
        Uref=total(X2*mirror)
        V1,w1=grid(42,83,0.)
        fd=FF(V1,S)@c
        mirror_diff=fd-FF(V1*mirror,S)@c
        opt=(FF(np.array([[0.,0.,1.]]),S)@c)[0].imag-rms(fd,w1)**2/(4*np.pi)
        meta.update(fresh_rms=rms(U,y),fresh_max=abs(U).max(),far_rms=rms(fd,w1),ff4_diff_rms=rms(mirror_diff,w1),optical_defect=opt,reflected_rms=rms(Uref,w2*A2),
                    V_delta=2*np.sum(w2*(radius(u2,t)**3-radius(u2*mirror,t)**3))/3)
        if der:
            expected=-(press(B,M)*np.sum(B*M,axis=1)*V[:,0]**2)[:,None]*basis(V)
            mis=batch(B,S,E)-expected
            meta.update(shape_dirichlet_rms=np.sqrt(np.sum(y[:,None]*abs(mis)**2,axis=0)/y.sum()).tolist())
    return meta

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--n',type=int,nargs='+',default=[12,16,20])
    p.add_argument('--D',type=float,required=True)
    p.add_argument('--shrink',type=float,default=.32)
    p.add_argument('--tilt',type=float,default=.36)
    p.add_argument('--center',type=float,default=4.)
    p.add_argument('--fit',type=float,default=1.6)
    p.add_argument('--no-der',action='store_true')
    args=p.parse_args()
    print(json.dumps(['environment',np.__version__,scipy.__version__,sys.version.split()[0]]))
    for n in args.n:
        r=solve(n,args.D,tilt=args.tilt,shrink=args.shrink,center=args.center,fit=args.fit,der=not args.no_der)
        print(json.dumps(r,allow_nan=False),flush=True)
