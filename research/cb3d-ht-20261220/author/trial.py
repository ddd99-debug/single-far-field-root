"""Fixed-plane, half-turn constrained search. Exploratory floating point only.
Python 3.12, numpy 2.3.5, scipy 1.17.1. All lengths at unit frequency.
Usage: python trial.py R delta L shape_degree regularizer iterations prefix.
"""
import os,sys
for name in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:
    os.environ[name]='1'
import numpy as np
import scipy.special as ss
import scipy.linalg as la
from scipy.optimize import least_squares
from pathlib import Path
R,delta=float(sys.argv[1]),float(sys.argv[2])
L,J=int(sys.argv[3]),int(sys.argv[4])
lam,steps=float(sys.argv[5]),int(sys.argv[6])
name=sys.argv[7]
Rc=R*np.exp(-delta-.15)
pi=np.pi

def waves(r,d):
    r=np.atleast_1d(r).astype(float)
    H=np.empty((len(r),d+2),complex)
    H[:,0]=-1j*np.exp(1j*r)/r
    H[:,1]=(1/r-1j)*H[:,0]
    for l in range(1,d+1):
        H[:,l+1]=(2*l+1)*H[:,l]/r-H[:,l-1]
    return H[:,:-1], H[:,:-1]*np.arange(d+1)[None,:]-r[:,None]*H[:,1:]

def setup(N):
    # The last two degrees when m is large provide the exact two seam rows.
    mn=[]; c0=[]; Z=[]
    H,G=waves([Rc,R],N+2)
    for m in range(N+1):
        l=np.arange(m,max(m+2,N)+1,2)
        mn.extend((i,m) for i in l)
        factor=1 if m==0 else np.sqrt(2)
        a=ss.sph_harm_y(l,m,pi/2,0).real*factor/H[0,l]
        T=np.array([a*H[1,l],a*G[1,l]])
        b=-(1 if m==0 else 2)*(1j**m)*np.array([ss.jv(m,R),R*ss.jvp(m,R)])
        q,r=la.qr(T.conj().T,mode='full')
        vec=q[:,:2]@la.solve_triangular(r[:2].conj().T,b,lower=True)
        c0.append(vec)
        Z.append(q[:,2:])
    l,m=np.array(mn).T
    return l,m,np.concatenate(c0),la.block_diag(*Z),H[0]

class Grid:
    def __init__(self,nt,ns,N,check=False):
        l,m,c0,Z,H=setup(N)
        self.l=l; self.c0=c0; self.Z=Z
        if check:
            t=np.linspace(-1,1,nt)
            theta=np.linspace(0,pi,ns)
            a=np.ones(nt)/nt
        else:
            t,a=np.polynomial.legendre.leggauss(nt); a/=2
            theta=pi*(np.arange(ns)+.5)/ns
        t,u=np.meshgrid(t,theta,indexing='ij')
        self.weight=np.sqrt(np.repeat(a/ns,ns))
        self.t=t=t.ravel();self.u=u=u.ravel()
        self.z=np.sqrt(1-t*t)*np.cos(u)
        self.base=t/np.sqrt(1+(t/delta)**2)
        self.B=np.array([t*t*ss.sph_harm_y(i,j,np.arccos(t),u).real
                  for i in range(J+1) for j in range(i+1)]).T
        self.Y=ss.sph_harm_y(l[None,:],m[None,:],np.arccos(t)[:,None],u[:,None]).real
        self.Y=self.Y*np.where(m==0,1,np.sqrt(2))/H[l]
        self.N=N
    def geo(self,p):
        log_r=self.base+self.B@p
        return R*np.exp(log_r),log_r
    def field(self,r):
        H,G=waves(r,self.N+2)
        E=np.exp(-1j*self.z*r)[:,None]*self.Y
        V=E*H[:,self.l]
        return V,E*G[:,self.l]-1j*(self.z*r)[:,None]*V
    def solve(self,p):
        r,lg=self.geo(p)
        V,W=self.field(r)
        A=V@self.Z; b=1+V@self.c0
        w=self.weight[:,None]
        A=np.vstack((A*w,lam*np.eye(A.shape[1])))
        b=np.r_[b*w[:,0],np.zeros(A.shape[1])]
        Q,Rm=la.qr(A,mode='economic',check_finite=False)
        y=la.solve_triangular(Rm,-Q.conj().T@b,check_finite=False)
        c=self.c0+self.Z@y
        res=A@y+b
        # Golub-Pereyra derivative, including the moving orthogonal projection.
        D=(w*(W@c)[:,None])*self.B
        U=Q[:len(r)]
        F=(W@self.Z).conj().T@((w[:,0]*res[:len(r)])[:,None]*self.B)
        D=np.vstack((D,np.zeros((len(y),len(p)))))
        D-=Q@(U.conj().T@D[:len(r)]+la.solve_triangular(Rm.conj().T,F,lower=True,check_finite=False))
        constraints=[];jac=[]
        # Soft numerical barriers. Actual margin and interval ordering checked separately.
        for gap,M in [(lg-delta-.12,self.B),(-lg-delta-.12,-self.B),
                      (.76*np.abs(self.base)-np.sign(self.t)*lg,-np.sign(self.t)[:,None]*self.B)]:
            v=125*w[:,0]*(gap>0)
            constraints.append(v*gap)
            jac.append(v[:,None]*M)
        self.res=np.concatenate([res.real,res.imag,*constraints,.0001*p])
        self.jac=np.vstack([D.real,D.imag,*jac,.0001*np.eye(len(p))])
        self.c=c; self.y=y; self.p=p.copy()
        self.error=la.norm(res[:len(r)])
        return self.res
    def diff(self,p):
        if not np.array_equal(p,self.p): self.solve(p)
        return self.jac

grid=Grid(max(28,2*L+4),max(18,L+5),L)
p=np.zeros(grid.B.shape[1])
if len(sys.argv)>8:p[:]=np.load(sys.argv[8])['p']
f=grid.solve(p)
direction=np.random.default_rng(1).standard_normal(len(p))
d0=grid.jac@direction
e=1.e-6;d1=(grid.solve(p+e*direction)-grid.solve(p-e*direction))/(2*e)
print('derivative relative difference',la.norm(d1-d0)/la.norm(d0))
grid.solve(p)
print('initial',R,delta,L,J,lam,'residual',grid.error,'norm',la.norm(grid.c),'Rc',Rc,flush=True)
sol=least_squares(grid.solve,p,jac=grid.diff,max_nfev=steps,ftol=1e-10)
p=sol.x
grid.solve(p)
print('final status',sol.status,sol.nfev,'train',grid.error,'norm',la.norm(grid.c),'opt',sol.optimality,flush=True)
np.savez(name+'.npz',p=p,c=grid.c,params=[R,delta,L,J,lam,steps])
val=Grid(71,49,L,True)
r,lg=val.geo(p)
v,_=val.field(r)
z=1+v@grid.c
imx=abs(z).argmax()
print('grid min max gap',r.min(),r.max(),np.min(np.sign(val.t)*lg-.76*abs(val.base)))
print('grid rms max argmax',la.norm(z)/np.sqrt(len(z)),abs(z[imx]),val.t[imx],val.u[imx])
for lo,hi in [(0,.15),(.15,.5),(.5,1.01)]:
    a=(abs(val.t)>=lo)&(abs(val.t)<hi)
    print('t band',lo,hi,'max',abs(z[a]).max())
