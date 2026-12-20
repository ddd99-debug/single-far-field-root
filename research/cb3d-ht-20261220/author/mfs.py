"""Fixed-plane, continuous-kernel search. Exploratory floating point only.
Python 3.12, numpy 2.3.5, scipy 1.17.1. All lengths at unit frequency.
Usage: python mfs.py R delta L shape_degree regularizer iterations prefix Ns depth [seed.npz].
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

alpha=.45
pi=np.pi
Ns=int(sys.argv[8]);depth=float(sys.argv[9])
def mfs_sources():
    # Chart t = X, Y = sqrt(1-t²) sin(phi), Z = sqrt(1-t²) cos(phi)
    # Four reflected copies impose X-even and Y-even U. Body is Y-even only.
    t=np.sin((np.arange(Ns)+.5)*pi/(2*Ns))
    phi=(np.arange(2*Ns)+.5)*pi/(2*Ns)
    x,y=np.meshgrid(t,phi,indexing='ij')
    x=x.ravel();y=y.ravel()
    b=x/np.sqrt(1+(x/delta)**2)
    r=R*np.exp(-b*(1+alpha*x)-depth)
    return np.array([x,np.sqrt(1-x*x)*np.sin(y),np.sqrt(1-x*x)*np.cos(y)])*r
Src=mfs_sources()
class Grid:
    def __init__(self,nt,ns,check=False):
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
        self.B=np.array([ss.sph_harm_y(i,j,np.arccos(t),u).real
                  for i in range(J+1) for j in range(i+1)]).T
        dirs=np.array([t,np.sqrt(1-t*t)*np.sin(u),self.z]).T
        self.P=[(dirs*[i,j,1])@Src for i in (-1,1) for j in (-1,1)]
        self.rad=np.sum(Src**2,axis=0)
    def geo(self,p):
        y=np.tanh(self.B@p)
        lg=self.base*(1+alpha*self.t*y)
        self.jg=(self.base*alpha*self.t*(1-y*y))[:,None]*self.B
        return R*np.exp(lg),lg
    def field(self,r):
        V=0;W=0
        r=r[:,None]
        for proj in self.P:
            d=np.sqrt(r*r+self.rad[None,:]-2*r*proj)
            g=np.exp(1j*d)/d
            V=V+g
            W=W+g*(1j-1/d)*r*(r-proj)/d
        return V,W
    def solve(self,p):
        r,lg=self.geo(p)
        V,W=self.field(r)
        b=np.exp(1j*self.z*r)
        w=self.weight[:,None]
        A=np.vstack((V*w,lam*np.eye(V.shape[1])))
        y=np.r_[b*w[:,0],np.zeros(A.shape[1])]
        Q,Rm=la.qr(A,mode='economic',check_finite=False)
        c=la.solve_triangular(Rm,-Q.conj().T@y,check_finite=False)
        res=A@c+y
        D=(w*(W@c+1j*self.z*r*b)[:,None])*self.jg
        U=Q[:len(r)]
        F=W.conj().T@((w[:,0]*res[:len(r)])[:,None]*self.jg)
        D=np.vstack((D,np.zeros((len(c),len(p)))))
        D-=Q@(U.conj().T@D[:len(r)]+la.solve_triangular(Rm.conj().T,F,lower=True,check_finite=False))
        self.res=np.concatenate([res.real,res.imag,.0005*p])
        self.jac=np.vstack([D.real,D.imag,.0005*np.eye(len(p))])
        self.c=c;self.p=p.copy()
        self.error=la.norm(res[:len(r)])
        return self.res
    def diff(self,p):
        if not np.array_equal(p,self.p): self.solve(p)
        return self.jac
grid=Grid(2*L,L+1)
p=np.zeros(grid.B.shape[1])
if len(sys.argv)>10:
    pp=np.load(sys.argv[10])['p']
    p[:len(pp)]=pp
f=grid.solve(p)
direction=np.random.default_rng(1).standard_normal(len(p))
d0=grid.jac@direction
e=1.e-6;d1=(grid.solve(p+e*direction)-grid.solve(p-e*direction))/(2*e)
print('derivative relative difference',la.norm(d1-d0)/la.norm(d0))
grid.solve(p)
print('initial',R,delta,L,J,lam,'residual',grid.error,'norm',la.norm(grid.c),'Ns',Ns,'depth',depth,flush=True)
sol=least_squares(grid.solve,p,jac=grid.diff,max_nfev=steps,ftol=1e-10)
p=sol.x
grid.solve(p)
print('final status',sol.status,sol.nfev,'train',grid.error,'norm',la.norm(grid.c),'opt',sol.optimality,flush=True)
np.savez(name+'.npz',p=p,c=grid.c,params=[R,delta,L,J,lam,steps,Ns,depth])
val=Grid(83,51,True)
r,lg=val.geo(p)
v,_=val.field(r)
z=np.exp(1j*val.z*r)+v@grid.c
imx=abs(z).argmax()
print('grid min max gap',r.min(),r.max(),np.min(np.sign(val.t)*lg-.55*abs(val.base)))
print('grid rms max argmax',la.norm(z)/np.sqrt(len(z)),abs(z[imx]),val.t[imx],val.u[imx])
for lo,hi in [(0,.15),(.15,.5),(.5,1.01)]:
    a=(abs(val.t)>=lo)&(abs(val.t)<hi)
    print('t band',lo,hi,'max',abs(z[a]).max())
