from ring_root import *
from ring_solve import nodes
def pars(x):
    a=x[2]
    c=np.cumsum(x[3:])+a
    return x[:2],c[:-1],a,c[-1]
def mlow(rings,ends,N,P=30):
    z,w=nodes(P)
    R=np.asarray(ends)[:,None,None];c=rings[None,:,None]
    W=np.sqrt((R-c)**2+2*R*c*(1-z))
    U=np.exp(1j*W)/W
    Ur=U*(1j-1/W)*(R-c*z)/W
    n=np.arange(N+1)
    T=np.stack((U,Ur),axis=1).reshape(4,len(rings),len(z))@(w[:,None]*np.cos(np.arccos(z)[:,None]*n))
    H=T.transpose(2,0,1)
    P0=np.array([jv(v,N,i) for v in ends for i in range(2)]).T
    d=np.linalg.solve(H[:,:,[0,1,4,5]],-np.concatenate([P0[:,:,None],H[:,:,[2,3]]],axis=2))
    res=np.zeros((N+1,6,3),complex)
    res[:,[0,1,4,5],:]=d
    res[:,2:4,1:]=np.eye(2)
    return res[:,:,0],res[:,:,1:3]
def params(x,N,seed,P=30):
    h,r,a,b=pars(x)
    D=mlow(r,[a,b],N,P)
    st=starts(h,r,D,(seed,))[0]
    u,d,log,c=march(h,r,D,st,N)
    err=np.concatenate([v*2.**(i+j) for i,j,v in log if j>=2])
    sig=D[0][:-1]+np.einsum('mij,mj->mi',D[1][:-1],u)
    return err,sig,u,st[0],d,c
g,w=sp.roots_legendre(26)
def obs(x,sig):
    h,r,a,b=pars(x)
    M=len(sig)
    FF=sp.jv(np.arange(M)[:,None,None],np.sqrt(1-g*g)[None,:,None]*r[None,None,:])
    sc=(FF*sig[:,None,:]).sum(axis=2)*np.sqrt(w[None,:]/2)
    fw=(sig*np.array([jv(c,M-1).conj() for c in r]).T).sum(axis=1)
    v=np.sum(abs(sc)**2,axis=1)-fw.imag
    return 2*v.sum()-v[0]
def solvelevel(x,N,seed,weight,maxn=52):
    def resid(x):
        try:err,sig,p,tilt,d,cond=params(x,N,seed)
        except (IndexError,ValueError,la.LinAlgError):
            return 1.e4*np.ones(2*sum(j//2-1 for j in range(4,N+1))+2)
        v=obs(x,sig)
        return np.r_[err,weight*max(0,v-26)/50,weight*la.norm(sig)*1.e-4]
    return so.least_squares(resid,x,xtol=1e-13,ftol=5.e-13,gtol=1e-13,max_nfev=maxn,
        bounds=([.6,7.,4.,.08,.35,.35,.35,.35,.35,.08],
        [15.,28.,12.,1.7,2.7,2.7,2.7,2.7,2.7,1.7]),x_scale='jac')
def relog(f,row):
    f.write(json.dumps(row)+'\n');f.flush()
def run(log,x,seed):
    for N,wt in [(4,.01),(5,.012),(6,.008),(6,.0004),(6,.0),(7,.0)]:
        t=solvelevel(x,N,seed,wt)
        x=t.x
        err,sig,p,tilt,d,cond=params(x,N,seed,60)
        h,r,a,b=pars(x)
        E,D=data(a,b,r,46,8192,.3)
        I,G,L=disk(E,D,a,b,r,46,N=1536,L=90)
        relog(log,[N,wt,x.tolist(),err.tolist(),float(obs(x,sig)),la.norm(sig),
            [physical_tail(p,D,I,G,u) for u in (.01,.15,.5,1,2)],tilt.tolist(),cond.tolist()])
        seed=tilt
if __name__=='__main__':
    with open('ring_levels.jsonl','w') as f:
        for h in [(3.,15.),(5.2,15.8),(11.5,19.1)]:
            try:run(f,np.r_[h,7.,.4,np.repeat(1.04,5),.4],(.2,.52))
            except Exception as err:relog(f,['fail',h,str(err)])
