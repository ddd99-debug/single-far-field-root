"""Axis traces for the six-carrier symmetric candidate. k=1."""
from ring_axis import *
from math import comb,factorial
from functools import lru_cache
def starts(h,r,D,seeds=((.35,.6),(-1,-1),(1,-1),(-1,1),(1.5,1.5))):
    w,v,vv,z,zv=jet(h,r)
    p=la.solve(w@D[1][0],-1-w@D[0][0]); s0=D[0][0]+D[1][0]@p
    e=v@s0;ee=vv@s0
    p1=1j+z@D[0][1];p2=z@D[1][1]
    C=la.solve(p2,-p1)
    C2=la.solve(p2,-np.diag(e))
    R=(zv@(D[0][1]+D[1][1]@C)/e).imag
    A=((zv@D[1][1]@C2)/e[:,None]).imag
    B=(ee/e).imag
    def res(d):return B*(d*d-1)+2*d*(R+A@d)
    found=[]
    for seed in seeds:
        sol=so.root(res,seed,tol=3.e-12)
        if la.norm(res(sol.x))<1e-9 and all(la.norm(sol.x-l[0])>1e-6 for l in found):
            found.append((sol.x,np.stack([p,C+C2@sol.x]),e))
    return found
@lru_cache(None)
def factors(N):
    idx=[]; data=[]
    for k in range(N+1):
        for p in range(N+1-k):
            for q in range(N+1-k-p):
                for h in range(k//2+1):
                    for l in range(min(p,q)+1):
                        n=k+p+q-h-l
                        idx.append((k,p,q,n,k-2*h,p+q-2*l))
                        data.append(factorial(n)//(factorial(h)*factorial(l)*factorial(p-l)*factorial(q-l)*factorial(k-2*h)))
    return np.array(idx).T,np.array(data)
def tensor(N,h,r):
    R=np.hypot(h[:,None],r)
    g=[np.exp(1j*R)/R]
    g.append(g[0]*(1j-1/R)/(2*R))
    for j in range(N-1):
        g.append(-((4*j+6)*(j+1)*g[-1]+g[-2])/(4*R**2*(j+1)*(j+2)))
    Q=np.zeros((N+1,N+1,N+1,2,len(r)),complex)
    (k,p,q,n,dx,dr),u=factors(N)
    np.add.at(Q,(k,p,q),np.array(g)[n]*((2*h[None,:])**dx[:,None]*u[:,None])[:,:,None]*(-r[None,None,:])**dr[:,None,None])
    return Q
def poly(Q,s):
    N=Q.shape[0]-1
    i=np.arange(N+1)
    P=(Q*s[np.abs(i[:,None]-i[None,:])][None,:,:,None,:]).sum(axis=-1)
    b=(.5j)**i/sp.factorial(i)
    P[0]+=(b[:,None]*b[None,:])[:,:,None]
    return P
def coeff(P,d,i,j):
    # d has shape [N+1,N+1,2] with zero constant
    # Horner evaluation truncated to requested coefficient
    Z=P[i+j,:i+1,:j+1].copy()
    idx=np.argwhere(np.any(d[:i+1,:j+1]!=0,axis=2))
    for k in range(i+j-1,-1,-1):
        T=P[k,:i+1,:j+1].copy()
        for l,m in idx:
            T[l:,m:]+=Z[:i+1-l,:j+1-m]*d[l,m]
        Z=T
    return Z[i,j]
def physical_tail(par,D,I,G,g):
    k=len(par);H=I+g*G
    mi,x,m=opt(H)
    down=quad(H[:k],par)@D[6][:k]
    return down+m[k:]@D[6][k:] if np.all(mi[k:]>0) else -np.inf
def march(h,r,D,start,N=7):
    Q=tensor(N,h,r)
    z,par,e=start
    A,B=D[:2]
    d=np.zeros((N+1,N+1,2))
    d[1,0]=d[0,1]=z/2
    u=np.zeros((N+1,2),complex)
    u[:2]=par
    def evaluate():
        return poly(Q,A[:N+1]+np.einsum('mij,mj->mi',B[:N+1],u))
    P=evaluate()
    e1=P[1,0,0]
    assert np.max(abs(e-e1))<1e-7
    w=coeff(P,d,1,1)/e
    d[1,1]=-w.real
    log=[(1,1,w.imag)]
    cond=[]
    for n in range(2,N):
        v=coeff(P,d,n,0)
        H=Q[0,n,0]@B[n]
        p=la.solve(H,-v)
        X=la.solve(H,-np.diag(e))
        a=d[0,1]
        C=Q[1,n,0]@B[n]
        w=coeff(P,d,n,1)+a*(C@p)
        Z=a[:,None]*(C@X)+np.diag(2*a*P[2,0,0]+P[1,0,1])
        mat=(Z/e[:,None]).imag
        dh=la.solve(mat,-(w/e).imag)
        cond.append((np.linalg.cond(H), np.linalg.cond(mat)))
        u[n]=p+X@dh
        d[n,0]=d[0,n]=dh
        P=evaluate()
        log.append((n,0,coeff(P,d,n,0)/e))
        for j in range(1,(n+1)//2+1):
            i=n+1-j
            w=coeff(P,d,i,j)/e
            d[i,j]=d[j,i]=-w.real
            log.append((i,j,w.imag))
    return u[:N],d,log,np.array(cond)
