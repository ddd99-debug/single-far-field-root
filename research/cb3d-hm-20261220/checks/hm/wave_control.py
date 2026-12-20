from wave_check import *
def matrices(K=8.,n=36,m=26,shrink=.21,params=None):
    log,sol,test=check(n,m,K,shrink,params,fit=2.0,reg=1.e-6,full=True)
    S,W,X,N,w,c,q,response,diag=sol
    Tc,XC,NC,wc,qc,xx,Rx,P,G,D,F,Fm,v=test
    base=collar(W[0],X[:,2],extra=True)
    vcoef=response(-(q*N[:,0])[:,None]*base)
    H=collar(Tc[0],XC[:,2],extra=True)
    A10=np.concatenate([kernel(mirror(XC[idx]),S,K)@vcoef for idx in np.array_split(np.where(xx)[0],10)])+(NC[xx,0]*qc[xx])[:,None]*H[xx]
    err=np.concatenate([kernel(XC[idx],S,K)@vcoef for idx in np.array_split(np.arange(len(XC)),10)])+(NC[:,0]*qc)[:,None]*H
    Gp=kernel(P,S,K,np.tile([1.,0,0],(len(P),1)))@vcoef
    Fp=(far(D,S,K)-far(mirror(D),S,K))@vcoef
    qrot=np.conj(qc[xx])/np.maximum(abs(qc[xx]),1.e-15)
    obs=[(G.real,Gp.real,np.ones(len(G))),(G,Gp,np.ones(len(G))),(Rx,A10,wc[xx]),((qrot*Rx).imag,(qrot[:,None]*A10).imag,wc[xx]),(F-Fm,Fp,v)]
    sd=1.e-5
    def metrics(y):
        scores=[float(norm(r+a@y,b)) for r,a,b in obs]
        scores.extend([norm(err@y,wc),norm(H@y,wc),abs(H@y).max()])
        par=y if params is None else y+params
        Y,NY,wy=wall(Tc,par)
        scores.extend([np.einsum('ij,ij->i',Y-[.42,0,0],NY).min(),abs(NY-NC).max()])
        return scores
    return log,obs,H,metrics
def probe(K,n,m,out,rerun=True):
    def report(*rows):
        out.write(json.dumps(rows)+'\n')
        out.flush()
    log,obs,H,met=matrices(K,n,m)
    report('center',log,met(np.zeros(66)))
    label=['L','G','R','Q','T']
    for ix in (0,2,3):
        r,a,b=obs[ix]
        Q,R=la.qr(H/np.sqrt(len(H)),mode='economic')
        z=a@la.inv(R)*np.sqrt(b/b.sum())[:,None]
        t=-r*np.sqrt(b/b.sum())
        M=np.vstack([z.real,z.imag])
        rhs=np.r_[t.real,t.imag]
        u,s,v=la.svd(M,full_matrices=False)
        report('sv',label[ix],s.tolist(),(u.T@rhs).tolist())
        for reg in [0.,.01,1,4,12,30]:
            y=la.solve_triangular(R,v.T@((s/(s**2+reg**2))*(u.T@rhs)))
            sc=met(y)
            report('step',label[ix],reg,sc)
            if reg==4 and rerun:
                a0=min(1.,.025/sc[7],.15/sc[9])
                report('recenter',label[ix],a0,y.tolist(),met(a0*y))
                re=check(n,m,K,.21,a0*y,fit=2.,reg=1.e-6,full=True)[0]
                report('trial',label[ix],re)
if __name__=='__main__':
    with open('wave_result.jsonl','w') as L:
        for n,m in [(24,18),(36,26),(46,33)]:
            probe(8.,n,m,L)
