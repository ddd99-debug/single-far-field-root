"""Exploratory ONLY: axial g=r exp(-ir) U at k=1.
A finite collocation zero is NOT a solution. Interlace nodes and track lost translation.
No output is an enclosure. numpy only. Actual incident is the unaltered unit plane unless blend !=0.
"""
import numpy as np,sys
leg=np.polynomial.legendre
def matrices(t,r,n):
    r=np.asarray(r)
    Q=np.zeros((len(t),n),complex);D=Q.copy()
    Q[:,0]=1
    if n>1: Q[:,1]=1/r-1j;D[:,1]=-r**-2
    for l in range(1,n-1):
        Q[:,l+1]=(2*l+1)/r*Q[:,l]-Q[:,l-1]
        D[:,l+1]=(2*l+1)/r*(D[:,l]-Q[:,l]/r)-D[:,l-1]
    P=leg.legvander(t,n-1)
    return Q*P,D*P
def plane(t,r):
    p=np.exp(1j*r*(t-1))
    return r*p,(1+1j*r*(t-1))*p
def physical(t,a,b):
    n=len(t)
    A,Da=matrices(t,a,n); B,Db=matrices(t,b,n)
    scale=np.linalg.norm(A,axis=0); A=A/scale;B=B/scale
    pa,pa1=plane(t,a);pb,pb1=plane(t,b)
    c=np.linalg.solve(A,-pa)/scale
    T=np.linalg.solve(A.T,B.T).T
    f=pb+B@(c*scale)
    qa=pa1+Da@c; qb=pb1+Db@c
    y=f/b
    J=np.column_stack((-T*qa,np.diag(qb-y)))/b[:,None]
    return y,J,c,qa,qb,np.linalg.cond(A)
def interlace(t,a,b,c,count=7):
    n=len(t); x=np.cos(np.linspace(np.pi,0,count*n+1)); gauss=leg.legvander(t,n-1)
    def chk(r):
        f=leg.legval(x,np.linalg.solve(gauss,r))
        M,D=matrices(x,f,n); g,h=plane(x,f)
        return f,(g+M@c)/f
    A,u=chk(a);B,v=chk(b)
    return np.array([A.min(),(B-A).min(),np.max(np.abs(u)),np.max(np.abs(v))])
def trial(amin,bmin,n,osc,seed,loops=55):
    t,wt=leg.leggauss(n); x=np.arccos(t)
    rng=np.random.default_rng(seed)
    basis=np.cos(x[:,None]*np.arange(7))
    rough=(basis@np.diag([0,1,1,0.6,.4,.2,.1])@rng.normal(size=(7,2)))*osc
    a=amin+rough[:,0];b=bmin+rough[:,1]
    # no vanishing size or closing gaps in exploratory runs
    if a.min()<.5 or np.min(b-a)<1.:return None
    w=np.sqrt(np.r_[wt,wt]/2)
    smooth=leg.legvander(t,n-1)*np.sqrt(2*np.arange(n)+1)
    smooth=smooth/(1+(np.arange(n)/(3+n/7))**4)
    P=np.kron(np.eye(2),smooth)
    def evalat(a,b):
        f,J,c,qa,qb,cond=physical(t,a,b)
        y=w*np.r_[f.real,f.imag]
        L=w[:,None]*np.vstack([J.real,J.imag])
        return np.linalg.norm(y),y,L@P,c,cond
    lmb=.03
    norm,y,L,c,cond=evalat(a,b)
    for _ in range(loops):
        u,s,vt=np.linalg.svd(L,full_matrices=False)
        step=P@(vt.T@((s/(s*s+lmb*lmb))*(u.T@y)))
        step*=min(1,.9/max(1.e-14,max(abs(step))))
        trial1=a-step[:n];trial2=b-step[n:]
        if min(trial1)>.4 and min(trial2-trial1)>1 and max(trial2)<max(1.8*bmin,bmin+6) and max(trial1)-min(trial1)<min(10,1.3*amin+1):
            candidate=evalat(trial1,trial2)
            if candidate[0]<norm and candidate[4]<5e8:
                a,b=trial1,trial2
                norm,y,L,c,cond=candidate
                lmb=max(lmb*.63,1.e-11)
                if norm<1.e-10:break
                continue
        lmb*=2
        if lmb>1000:break
    checks=interlace(t,a,b,c)
    return norm,checks,cond,a,b,c
def run():
    trials=[]
    for n in (5,8,11,16,22):
        bank=[]
        for j,(a,b) in enumerate([(1.14,7.42),(2.,5.5),(4.,8.),(5.,11.5),(9,13),(13,17),(20,23.5),(26.,33.)]):
            for seed in range(7):
                v=trial(a,b,n,.15*(seed%4),seed)
                if v is not None:
                    r,h,g,*_=v; bank.append((r,j,seed,h,g))
        bank.sort()
        print('n',n,'| samples',len(bank),'| best grid rms, start ID, seed, [minA,minGap,holdout A,holdout B], scaled conditioning')
        for z in bank[:4]: print('%.6g %d %d'%z[:3],z[3],'%.5g'%z[4])
        print('minimum max(grid,holdoutA,holdoutB)',min(max(z[0],z[3][2],z[3][3]) for z in bank),flush=True)
if __name__=='__main__':run()
