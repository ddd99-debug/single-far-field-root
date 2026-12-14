"""Resolution-controlled two-graph search. Uncertified discovery only.
All trials with plane_weight == 1 are coefficient-one experiments.
The run also solves exact mixed spherical tests for calibration.
"""
import importlib.util
import json
from pathlib import Path
root=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('axial',root/'two-wall-axial-variable-projection-16.py')
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
np=m.np

def vals(r,n):
    v=np.empty((len(r),n+1),dtype=complex)
    v[:,0]=-1j*np.exp(1j*r)/r
    v[:,1]=(1/r-1j)*v[:,0]
    for i in range(1,n):
        v[:,i+1]=((2*i+1)/r)*v[:,i]-v[:,i-1]
    return v

class Dense(m.Match):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.span=self.center*np.array([.215,.77])
        self.reg*=7.
    def assemble(self,x):
        h=np.tanh(self.T@x.reshape(2,-1).T)
        u=self.center+self.span*h
        a,g=u.T
        r=np.r_[a,a+g]
        d=((1-h*h)*self.span).T[:,:,None]*self.T
        Dr=np.block([[d[0],np.zeros_like(d[0])],[d[0],d[1]]])
        W=vals(r,len(self.L))
        V=W[:,:-1]*self.table/self.baseH
        D=(W[:,:-1]*(self.L/r[:,None])-W[:,1:])*self.table/self.baseH
        p=np.exp(1j*r*self.mu)
        dp=1j*self.mu*p
        if self.eps!=1:
            z=(W[:,0].real+1j*W[:,self.l].real*self.table[:,self.l])
            dz=-W[:,1].real+1j*(self.l/r*W[:,self.l].real-W[:,self.l+1].real)*self.table[:,self.l]
            p=self.eps*p+(1-self.eps)*z
            dp=self.eps*dp+(1-self.eps)*dz
        return V,D,p,dp,Dr,u

def evaluate(pair,ell,n,deg,x,eps,trial):
    obj=Dense(pair,n,deg,6*n+13,ell,eps)
    seed_residual=m.summary(obj.fit(x)[0])
    if eps==0:
        assert max(seed_residual)<1.e-8
    x,steps,opt=obj.run(x,36)
    res,J,c,u,cond=obj.fit(x)
    alt=m.Match(pair,n,deg,11*n+19,ell,eps,.291)
    alt.span=obj.span.copy()
    V,_,p,_,_,uv=alt.assemble(x)
    held=V@c+p
    check=m.Match(pair,n+9,deg,7*n+29,ell,eps,.293)
    check.span=obj.span.copy()
    V0,_,p0,*_=check.assemble(x)
    M=V0[:len(check.t)]
    norm=np.linalg.norm(M,axis=0)
    b=np.linalg.lstsq(M/norm,-p0[:len(check.t)],rcond=1e-12)[0]/norm
    ck=m.Match(pair,n+9,deg,14*n+39,ell,eps,.731)
    ck.span=obj.span.copy()
    V1,_,p1,*_=ck.assemble(x)
    actual=V1@b+p1
    outer=actual[len(ck.t):]
    r=dict(degree=deg,order=ell,trial=trial,terms=n,steps=steps,gradient=opt,
           plane_weight=eps,reference=pair,start=seed_residual,train=m.summary(res),
           check=m.summary(held),inner_only=m.summary(actual),condition=cond,
           peak_cosine=float(ck.t[np.argmax(abs(outer))]),
           rim=np.round([np.sqrt(np.mean(abs(a)**2)) for a in np.array_split(outer,6)],6).tolist(),
           min_r_gap=uv.min(axis=0).tolist(),max_r_gap=uv.max(axis=0).tolist(),x=x.tolist())
    return x,r

if __name__=='__main__':
    target=root/'free-axial-dense-16'
    target.mkdir(exist_ok=True)
    rng=np.random.default_rng(16)
    for ell in [3,5,7,8,10,12,15,17]:
        pair=m.radii(ell,2)[-1]
        if pair[0]>18: continue
        deg=7
        n=int(np.ceil(pair[1]))+16
        for trial in range(3):
            rows=[]
            x=np.zeros((2,deg+1))
            if trial==2:
                x[:,:4]=rng.normal(scale=.22,size=(2,4))
            x=x.ravel()
            for eps in ([0.,.05,.35,.75,1.] if trial==0 else [1.]):
                x,r=evaluate(pair,ell,n,deg,x,eps,trial)
                rows.append(r)
            print(ell,trial,np.round(r['check'],4),np.round(r['inner_only'],4),'maxloc',round(r['peak_cosine'],3),flush=True)
            (target/f"ell{ell}_trial{trial}.json").write_text(json.dumps(rows,indent=2))
