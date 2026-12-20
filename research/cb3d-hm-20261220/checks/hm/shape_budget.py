"""Damped update on the pulled-back mixed system. No interval guarantee."""
from graph_steps import test,check,profiles,height,la,np,record
def metric(nmax,jmax):
    x,w=np.polynomial.legendre.leggauss(66)
    r=(1+x[:,None])/2
    phi=(np.arange(56)+.5)*np.pi/56
    d,dr,dp=profiles(r,phi,nmax,jmax)
    g=np.vstack([((v*np.sqrt(w[:,None]*r*np.pi/56)).reshape(len(v),-1)).T for v in (d,dr/7.,dp/r/7.)])
    return g.T@g
def optimize(P=8,M=8,nmax=10,jmax=5):
    r=np.linspace(.00001,.999999,390)[:,None]
    phi=(np.arange(96)+.5)*np.pi/96
    vals=height(r,phi,1,.27,2,.001)
    fields=profiles(r,phi,nmax,jmax)
    x=np.zeros(len(fields[0]))
    def shape(a):
        h,hr,hp=[B+(a@G.reshape(len(a),-1)).reshape(B.shape) for B,G in zip(vals,fields)]
        gr=np.sqrt(hr**2+hp**2/r**2)
        return [h.min(),h.max(),gr.max(),h[0].min(),(hr[r[:,0]>.92]).min(),
                hr[(np.abs(h)<.014)&(r<.92)].max(initial=-1),np.sum(np.diff(h>0,axis=0),axis=0).max()]
    def valid(diag):
        lo,hi,m,s,h1,h0,cnt=diag
        return lo>-.53 and hi<.54 and m<6 and s>.03 and h1>.2 and h0<-.055 and cnt==1
    L=la.cholesky(metric(nmax,jmax))
    def solve(x,m=M,p=P):
        v,g,*_=test(P=p,M=m,nmax=nmax,jmax=jmax,active=x)
        return np.hstack([v.real,v.imag]),np.vstack([g.real,g.imag])
    v,g=solve(x)
    record(dict(P=P,M=M,nmax=nmax,jmax=jmax,initial=la.norm(v),diag=shape(x)))
    for step in range(18):
        rr=la.solve_triangular(L.T,g.T,lower=True).T
        U,s,Vh=la.svd(rr,full_matrices=False)
        for reg in (.05,.3,1.,3.,8.,16.,50.):
            da=la.solve_triangular(L,-Vh.T@((s/(s*s+reg**2))*(U.T@v)))
            for damping in (.7,.35,.175,.0875,.04375,.021875,.0109375):
                d=damping*da
                y=x+d
                diag=shape(y)
                if not valid(diag):continue
                w,h=solve(y)
                if la.norm(w)>la.norm(v)*.999:continue
                break
            else:continue
            break
        else:
            record(dict(step=step,reason="no paid step with improvement"))
            break
        record(dict(step=step,reg=reg,damping=damping,linear=la.norm(v+g@d),actual=la.norm(w),
                    metric=la.norm(L@y),smin=s[-1],diag=diag,coeff=y))
        x,v,g=y,w,h
    for p,m in ((P,14),(12,13)):
        w,_=solve(x,m,p)
        W=w.reshape(2,-1)
        record(dict(recheck_P=p,recheck_M=m,below=la.norm(W[:,:M+1]),unpriced=la.norm(W[:,M+1:]),total=la.norm(w)))
if __name__=='__main__':optimize()
