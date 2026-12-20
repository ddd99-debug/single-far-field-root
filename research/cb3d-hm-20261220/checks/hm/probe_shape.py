"""Derivative of the fully pulled-back finite mixed graph equations.
Diagnostics only. Height variations are real and preserve the rim jets.
"""
import mixed_probe as m
import numpy as np
import scipy.linalg as la
import scipy.special as sp
from scipy.sparse.linalg import splu

def profiles(r,phi,nmax,jmax,flat=.001):
    s=1-r*r
    v=(flat/s)**(1/3)
    a=s*s*np.exp(-v)
    ap=-2*r*a*(2+v/3)/s
    collection=[]
    for n in range(nmax+1):
        cs,sn=np.cos(n*phi),-n*np.sin(n*phi)
        for j in range(jmax+1):
            poly=sp.eval_jacobi(j,4,n,2*r*r-1)
            deriv=0 if not j else 2*r*(j+5+n)*sp.eval_jacobi(j-1,5,n+1,2*r*r-1)
            grad=(ap+a*n/r)*poly+a*deriv
            collection.append((cs*r**n*a*poly,cs*r**n*grad,sn*r**n*a*poly))
    return [np.stack(arr,axis=0) for arr in zip(*collection)]

def test(P=9,M=8,k=5,H=1,e=.27,nmax=11,jmax=4,power=2,flat=.001,ripple=0.,active=None,loc=1):
    nphi=4*M+2*nmax+14
    arg=(H,e,power,flat,ripple)
    original=m.height
    if active is not None:
        def changed(r,phi,*args):
            return tuple(L+(active@z.reshape(len(active),-1)).reshape(L.shape)
                    for L,z in zip(original(r,phi,*args),profiles(r,phi,nmax,jmax,flat)))
        changed.wide=True
        m.height=changed
    try:
        A,F,blocks,keep=m.system(P,M,k,*arg,nphi=nphi)
    finally:
        m.height=original
    G=splu(A)
    b=blocks[0]
    q,t,w,B,Dr,Dt=b.base
    r=q[:,None]
    phi=(np.arange(nphi)+.5)*np.pi/nphi
    h,hr,hp=original(r,phi,*arg)
    d,dr,dp=profiles(r,phi,nmax,jmax,flat)
    if active is not None:
        for p,z in zip([h,hr,hp],[d,dr,dp]):
            p+=(active@z.reshape(len(active),-1)).reshape(h.shape)
    edge=b.layout[1].reshape(P+1,P+1)[0,loc]
    eps=b.nodes[edge,0]-1
    samples=np.zeros((M+1,A.shape[0]))
    start=0
    for j,sel in enumerate(keep):
        assert sel[edge]
        samples[j,start+sum(sel[:edge])]=eps**(-2/3)
        start+=sum(sel)
    coeff=G.solve(F)
    val=samples@coeff
    # Actual adjoint of the finite bilinear system is the transpose.
    C=G.solve(samples.T.astype(complex),trans="T")
    def interior(x):
        start=0
        U=[]
        for j,sel in enumerate(keep):
            v=np.zeros((len(sel),x.shape[1]),complex)
            v[sel]=x[start:start+sum(sel)];start+=sum(sel)
            U.append(v[b.layout[0]])
        U=np.array(U)
        ang,angd=[np.array(z) for z in zip(*[m.angular(j,phi) for j in range(M+1)])]
        return [np.einsum("mni,qn,mp->iqp",U,Z,Y,optimize=True) for Z,Y in [(B,ang),(Dr,ang),(Dt,ang),(B,angd)]]
    u,ur,ut,up=interior(coeff[:,None])
    a,ar,at,ap=interior(C)
    J=1+h
    l=1-t[:,None]
    r2=r**2
    coeff1=(ur*ar+up*ap/r2-k*k*u*a-(1+l*l*(hr**2+hp**2/r2))/J**2*ut*at)
    coeff2=l*(ur*at+ar*ut)+2*l*l*hr/J*ut*at
    coeff3=(l*(up*at+ap*ut)+2*l*l*hp/J*ut*at)/r2
    def pair(v,d):
        return (v*(2*np.pi/nphi)*w[None,:,None]).reshape(len(v),-1)@d.reshape(len(d),-1).T
    jac=-pair(coeff1,d)-pair(coeff2,dr)-pair(coeff3,dp)
    gram=pair(d,d)
    return val,jac,gram,eps,la.norm(A@coeff-F)/la.norm(F),h.min(),h.max()

def cost(v,L,G,n=None):
    # least projected L² norm for exact real-linear cancellation
    B=la.cholesky(G)
    T=np.vstack((L[:n].real,L[:n].imag))
    a=np.hstack((v[:n].real,v[:n].imag))
    R=la.solve_triangular(B.T,T.T,lower=True).T
    z,_,rank,s=la.lstsq(R,-a)
    x=la.solve_triangular(B,z)
    return la.norm(z),s[0],s[-1],rank,la.norm(T@x+a),x

if __name__=='__main__':
    for P in [7,10,13]:
        v,L,G,h,r,y,z=test(P=P)
        print(P,"offset",h,"linear residual",r,"amplitude",la.norm(v),"extrema",y,z)
        for n in (2,4,6,9):
            c=cost(v,L,G,n)
            print(n,*c[:-1])
