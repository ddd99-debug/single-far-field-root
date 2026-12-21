"""Exploratory oblique-plane incidence on axisymmetric star-shaped bodies.
Candidate search only, no certificate. """
import numpy as np
import scipy.linalg as la
from scipy.special import spherical_jn,spherical_yn,eval_legendre,roots_legendre
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebval
def pert(t,k):
    if k>0:return eval_legendre(k,t)
    if k<-30:return ((1+t)/2)**(-k-30)
    if k<0:return chebval(t,[0]*(-k)+[1])
    return t
def fixed(R,k,u,N=48,L=70,t=None):
    if t is None:t,w=roots_legendre(3*N)
    else:w=np.ones_like(t)
    t=t[:,None]
    a=R*(1+u*pert(t,k))
    m=np.arange(N)
    l=np.arange(L)
    H=spherical_jn(m,a)+1j*spherical_yn(m,a)
    F=H*eval_legendre(m,t)
    G=spherical_jn(l,a)*eval_legendre(l,t)
    r0=R*(1+u)
    def h(r):return spherical_jn(m,r)+1j*spherical_yn(m,r)
    Dp=spherical_jn(l,r0,True)
    Hp=spherical_jn(m,r0,True)+1j*spherical_yn(m,r0,True)
    w=np.sqrt(w)[:,None]
    s=la.norm(F*w,axis=0)
    A=F*w/s
    B=G*w
    co,res,rank,sv=la.lstsq(A,-B,cond=1e-14)
    coef=co/s[:,None]
    vec=(Dp+Hp@coef)*(1j**l*(2*l+1))
    return vec,coef,sv[0]/sv[-1],G+F@coef
def val(R,k,u,g,N=48,L=70):
    v,c,d,r=fixed(R,k,u,N,L)
    b=eval_legendre(np.arange(L),g)
    co=c@(b*1j**np.arange(L)*(2*np.arange(L)+1))
    err=r@(b*1j**np.arange(L)*(2*np.arange(L)+1))
    return (v@b,co,d,max(abs(err)))
def cross(R,k,N=48,L=70,ulim=.21,gmax=.707):
    u=np.linspace(-ulim,ulim,33)
    z=np.linspace(-gmax,gmax,101)
    Z=eval_legendre(np.arange(L)[:,None],z[None])
    p=np.array([fixed(R,k,u0,N,L)[0]@Z for u0 in u])
    d=np.angle(np.roll(p,-1,1)/p)
    e=np.angle(np.roll(p,-1,0)/p)
    wind=(d-e+np.roll(e,-1,1)-np.roll(d,-1,0))[:-1,:-1]
    return [(float((u[i]+u[i+1])/2),float((z[j]+z[j+1])/2)) for i,j in np.argwhere(abs(wind)>3)]
def root(R,k,u,g,N=48,L=70):
    def fun(x):
        p=val(R,k,*x,N,L)[0]
        return [p.real,p.imag]
    r=least_squares(fun,[u,g],xtol=1e-12,gtol=1e-12,ftol=1e-12,max_nfev=24,diff_step=3e-5)
    p,co,cond,err=val(R,k,*r.x,N,L)
    return r.x,abs(p),cond,err,la.svdvals(r.jac)
