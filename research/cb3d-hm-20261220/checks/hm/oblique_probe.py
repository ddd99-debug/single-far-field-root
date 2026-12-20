"""Exploratory spectral Galerkin on an interior graph and exact half-space end.
Floating point only. Lengths in disk radii. Cosine modes for y reflection.
The x coordinate is normal to the mirror, z=r cos(phi), y=r sin(phi).
"""
import numpy as np
import scipy.linalg as la
import scipy.special as sp
from numpy.polynomial.legendre import leggauss

def cardinal(P):
    # Closed Chebyshev nodes. Gauss quadrature stays clear of the axis.
    v=(1-np.cos(np.arange(P+1)*np.pi/P))/2
    q,w=leggauss(P+3)
    q=(q+1)/2
    w=w/2
    def mat(x):
        return np.polynomial.legendre.legvander(2*x-1,P)
    inv=la.inv(mat(v))
    D=np.polynomial.legendre.legder(inv,axis=0)
    return v,q,w,mat(q)@inv,2*mat(q)[:,:P]@D

def sph_logder(k,R,l):
    s=k*R
    return k*(sp.spherical_jn(l,s,True)+1j*sp.spherical_yn(l,s,True))/(sp.spherical_jn(l,s)+1j*sp.spherical_yn(l,s))

def graph(r,H,power=2):
    a=1-r*r
    return -.5*a+H*a**power,r-2*power*H*r*a**(power-1)

class Block:
    def __init__(self,P=9,m=0,R=1.8,odd=True):
        self.P,self.m,self.R,self.odd=P,m,R,odd
        v,q,w,N,D=cardinal(P)
        n=P+1
        # Square 0<=r,t<=1, x=-t+(1-t)f, and two fans to hemisphere.
        nodes={}
        def idx(x,t):
            key=(round(float(x),10),round(float(t),10))
            if key not in nodes:nodes[key]=len(nodes)
            return nodes[key]
        a,b=np.meshgrid(v,v,indexing='ij')
        layout=[]
        for j in range(3):
            if j==0:r,t=a,b
            else:
                z=(1-b)+b*R/(1+a*a)**.5
                r,t=(z,a*z) if j==1 else (a*z,z)
            layout.append(np.array([idx(r0,t0) for r0,t0 in zip(r.flat,t.flat)]))
        self.layout=layout
        self.nodes=xy=np.array(list(nodes))
        ok=np.ones(len(nodes),bool)
        if odd:ok[(xy[:,1]==0)&(xy[:,0]>=1)]=False
        if m:ok[xy[:,0]==0]=False
        self.ok=ok
        B,Da,Db=np.kron(N,N),np.kron(D,N),np.kron(N,D)
        a,b=np.meshgrid(q,q,indexing='ij');a=a.ravel();b=b.ravel()
        self.base=(a,b,np.kron(w,w)*a,B,Da,Db)
        self.edge=(q,w,N,D,layout[0].reshape(n,n)[:,0])
        self.endtilt=layout[0].reshape(n,n)[:,-1]
        self.K=np.zeros((len(nodes),len(nodes)));self.B=np.zeros_like(self.K)
        l=np.arange(m+((1 if odd else 0)),m+4*P+7,2)
        self.l=l
        self.proj=np.zeros((len(l),len(nodes)))
        for j in (1,2):
            z=(1-b)+b*R/(1+a*a)**.5
            za=-b*R*a/(1+a*a)**1.5
            zb=R/(1+a*a)**.5-1
            dr=(a*za+z)*0 # overwritten below
            dnormal=(-a[:,None]*Da+((z+a*za)/zb)[:,None]*Db)/z[:,None]
            dtrans=(Da-(za/zb)[:,None]*Db)/z[:,None]
            r=z if j==1 else a*z
            weight=r*z*zb*np.kron(w,w)
            ix=np.ix_(layout[j],layout[j])
            self.K[ix]+=dnormal.T@(weight[:,None]*dnormal)+dtrans.T@(weight[:,None]*dtrans)+B.T@((weight*m*m/r**2)[:,None]*B)
            self.B[ix]+=B.T@(weight[:,None]*B)
            # On the hemisphere use mu=t/R. Norm on 0..1 is one.
            c=(1+q*q)**-.5
            mu=(q if j==1 else 1)*c
            dmu=(1 if j==1 else q)*c**3
            end=layout[j].reshape(n,n)[:,-1]
            T=sp.lpmv(m,l[:,None],mu[None,:])
            T*=np.sqrt((2*l+1)*np.exp(sp.gammaln(l-m+1)-sp.gammaln(l+m+1)))[:,None]
            self.proj[:,end]+=(T*(dmu*w)[None,:])@N
    def pencil(self,H,power=2):
        a,b,w,B,Dr,Dt=self.base
        f,g=graph(a,H,power)
        J=1+f
        D1=Dr+((1-b)*g/J)[:,None]*Dt
        K=self.K.copy();M=self.B.copy()
        ix=np.ix_(self.layout[0],self.layout[0])
        K[ix]+=Dt.T@((w/J)[:,None]*Dt)+D1.T@((w*J)[:,None]*D1)+B.T@((w*J*(self.m/a)**2)[:,None]*B)
        M[ix]+=B.T@((w*J)[:,None]*B)
        q,w,N,D,j=self.edge
        if self.odd:
            K[np.ix_(j,j)]+=D.T@((w*q*graph(q,H,power)[1])[:,None]*N)
        else:
            raise ValueError('use the odd graph derivative pencil')
        ix=np.ix_(self.ok,self.ok)
        return K[ix],M[ix],self.proj[:,self.ok]
    def mat(self,k,pencil):
        K,M,F=pencil
        A=K-k*k*M
        return A-F.T@((self.R**2*sph_logder(k,self.R,self.l))[:,None]*F)
    def load(self):
        q,w,N,D,j=self.edge
        b=np.zeros(len(self.nodes))
        b[j]=(w*q**(self.m+1)*(1-q))@N
        return b[self.ok]
    def scan(self,k,H,power=2):
        pencil=self.pencil(H,power)
        b=self.load()
        A=self.mat(k,pencil)
        return 1/(b@la.solve(A,b,check_finite=False))
    def primitive(self,u,H,power=2):
        # Integral of V from x=-1 to x=f, still missing the exterior portion.
        v,q,w,N,D=cardinal(self.P)
        f,g=graph(q,H,power)
        vals=np.zeros(len(self.nodes),complex)
        vals[self.ok]=u
        pol=N@vals[self.layout[0]].reshape(N.shape[1],-1)@(N.T@w)
        return q,(1+f)*pol

    def determinant(self,k,pencil,H,power=2):
        # Ratio against standard outgoing mixed problem, Neumann on the tray.
        A=self.mat(k,pencil)
        q,w,N,D,j=self.edge
        inds=np.flatnonzero(np.isin(np.flatnonzero(self.ok),j))
        sel=self.ok[j]
        E=D[:,sel].T@((w*q*graph(q,H,power)[1])[:,None]*N[:,sel])
        rhs=np.zeros((A.shape[0],len(inds)))
        rhs[inds]=E
        A[np.ix_(inds,inds)]-=E
        return la.det(np.eye(len(inds))+la.solve(A,rhs,check_finite=False)[inds])
def winding(m=0,P=6,power=2,kmin=2,kmax=15,Hmin=.501,Hmax=2.4,Nk=59,NH=26):
    b=Block(P,m)
    ks=np.linspace(kmin,kmax,Nk)
    hs=np.linspace(Hmin,Hmax,NH)
    v=[]
    for H in hs:
        pencil=b.pencil(H,power)
        v.append([b.determinant(k,pencil,H,power) for k in ks])
    v=np.array(v)
    d=np.angle(v[1:]/v[:-1]);e=np.angle(v[:,1:]/v[:,:-1])
    w=(d[:,:-1]-d[:,1:]+e[1:]-e[:-1])/(2*np.pi)
    ii,jj=np.nonzero(np.abs(w)>.5)
    return v,[(ks[j],hs[i],int(round(w[i,j]))) for i,j in zip(ii,jj)]
