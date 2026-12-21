"""Exploratory single-body axisymmetric ring sources. Not a certificate."""
import numpy as np
import scipy.linalg as la
from scipy.special import roots_legendre,eval_legendre,j0
from scipy.optimize import least_squares
from numpy.polynomial.chebyshev import chebval
def fun(t,k):
    if k>0:return eval_legendre(k,t)
    if k<-30:return ((1+t)/2)**(-k-30)
    if k<0:return chebval(t,[0]*(-k)+[1])
    return t
def geom(t,k,u):
    r=1+u*fun(t,k)
    dr=u*(fun(t+1e-19j,k).imag*1e19 if k<=0 else k*(eval_legendre(k-1,t)-t*eval_legendre(k,t))/(1-t*t))
    sn=np.sqrt(1-t*t)
    s=dr/r*sn
    return r*sn,r*t,(sn+s*t)/np.sqrt(1+s*s),(t-s*sn)/np.sqrt(1+s*s)
def grid(n):return np.cos((np.arange(n)+.5)*np.pi/n)
def src(n,k,u,h,R,method):
    t=grid(n)
    a,b,p,q=geom(t,k,u)
    if method==0:
        return R*a*(1-h),R*b*(1-h)
    if method==1:
        return R*(a-h*p),R*(b-h*q)
    if method==2:
        return R*a*(1-h),R*b*(1-h)
def kernel(a,b,d,e,m,p=None,q=None):
    box=(a*a+b*b)[:,None]+(d*d+e*e)[None,:]-2*b[:,None]*e[None,:]
    size=2*a[:,None]*d[None,:]
    z=np.cos((np.arange(m)+.5)*np.pi/m)
    R=np.sqrt(box[:,:,None]-size[:,:,None]*z)
    K=np.exp(1j*R)/R
    if p is None:return K.mean(2)
    dot0=(a*p+b*q)[:,None]-q[:,None]*e[None,:]
    dot1=p[:,None]*d[None,:]
    G=(dot0[:,:,None]-dot1[:,:,None]*z)*(1j-1/R)/R*K
    return K.mean(2),G.mean(2)
def solve(R,k,u,N=60,M=40,h=.17,method=0,fit=1.4):
    d,e=src(N,k,u,h,R,method)
    t=grid(round(N*fit))
    a,b,p,q=geom(t,k,u)
    a,b=R*a,R*b
    X,Xn=kernel(a,b,d,e,M,p,q)
    c=-np.exp(1j*b)
    scale=la.norm(X,axis=0)
    co,res,rank,sv=la.lstsq(X/scale,c,cond=1e-13)
    co/=scale
    Q=Xn@co-c*1j*q
    r0=R*(1+u)
    r1=np.hypot(d,r0-e)
    P=np.exp(1j*r1)*(1j-1/r1)*(r0-e)/r1**2
    i=2**-.5
    pole=P@(la.lstsq(X/scale,-np.exp(1j*b*i)*j0(i*a),cond=1e-13)[0]/scale)+1j*i*np.exp(1j*i*r0)
    return t,Q,q,max(abs(c-X@co)),sv[0]/sv[-1],pole
def search(R,k,NN=50,MM=36,h=.19,method=0,umin=-.4,umax=.4,step=26):
    u=np.linspace(umin,umax,step)
    p=[]
    err=[]
    for a in u:
        t,Q,q,e,d,pole=solve(R,k,a,NN,MM,h,method)
        p.append(Q)
        err.append(e)
    p=np.array(p)
    d=np.angle(np.roll(p,-1,1)/p)
    e=np.angle(np.roll(p,-1,0)/p)
    wind=(d-e+np.roll(e,-1,1)-np.roll(d,-1,0))[:-1,:-1]
    out=[]
    for i,j in np.argwhere(abs(wind)>3):
        v,s=(u[i]+u[i+1])/2,(t[j]+t[j+1])/2
        NZ=geom(s,k,v)[3]
        if abs(NZ)<.78:
            out.append((float(v),float(s),float(NZ),float(max(err[i:i+2]))))
    return out
