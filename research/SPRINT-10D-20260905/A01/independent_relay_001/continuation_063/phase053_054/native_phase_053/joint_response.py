"""Finite diagnostic only. Refit both old components at every evaluation.
No floating fit is identified with actual Dirichlet scattering. k=1, plane=e^iz.
"""
import math,cmath,json,time,sys
from pathlib import Path
from kernel_reference import leg,qrsolve,solve_real
P=Path(__file__).resolve().parent;PI=math.pi

class Joint:
    def __init__(self,ni=40,nc=28,nfi=101,nfc=81,nout=65,nphi=96,reg=1e-16):
        self.ni,self.nc,self.nfi,self.nfc,self.nout,self.nphi=ni,nc,nfi,nfc,nout,nphi
        self.reg=reg;self.cos=[math.cos(2*PI*(j+.5)/nphi) for j in range(nphi)];self.cache=None;self.calls=0
        self.outer=[math.cos(PI*j/(nout-1)) for j in range(nout)]
    def radii(self,x,mu):
        ls=leg(mu,4);a=math.exp(sum(v*q for v,q in zip(x[:5],ls)));b=a+1+math.exp(sum(v*q for v,q in zip(x[5:10],ls)))
        return a,b
    def cr(self,x,mu):return math.exp(sum(v*q for v,q in zip(x[10:14],leg(mu,3))))
    def row(self,rho,z,src):
        out=[]
        for a,b in src:
            aa=rho*rho+a*a+(z-b)**2;bb=2*rho*a
            out.append(sum(cmath.exp(1j*(r:=math.sqrt(max(1e-30,aa-bb*c))))/r for c in self.cos)/self.nphi)
        return out
    def response(self,x):
        key=tuple(x[:5]+x[10:])
        if self.cache and self.cache[0]==key:return self.cache[1]
        src=[];nodes=[]
        for n,common in [(self.ni,False),(self.nc,True)]:
            for j in range(n):
                th=PI*(j+.5)/n;mu=math.cos(th);r=.8*(self.cr(x,mu) if common else self.radii(x,mu)[0])
                src.append((r*math.sin(th),r*mu+(x[14] if common else 0)))
        for n,common in [(self.nfi,False),(self.nfc,True)]:
            for j in range(n):
                th=PI*j/(n-1);mu=math.cos(th);r=self.cr(x,mu) if common else self.radii(x,mu)[0]
                nodes.append((r*math.sin(th),r*mu+(x[14] if common else 0)))
        A=[self.row(r,z,src) for r,z in nodes];b=[-cmath.exp(1j*z) for r,z in nodes]
        c,qd,cs=qrsolve(A,b,self.reg);err=[sum(a*v for a,v in zip(row,c))-bb for row,bb in zip(A,b)]
        data=(src,c,err,qd,cs);self.cache=(key,data);self.calls+=1;return data
    def value(self,rho,z,response):
        src,c,*_=response
        return cmath.exp(1j*z)+sum(a*b for a,b in zip(self.row(rho,z,src),c))
    def targets(self,x,mu=None,response=None):
        mu=self.outer if mu is None else mu;response=self.response(x) if response is None else response
        return [self.value((r:=self.radii(x,u)[1])*math.sqrt(max(0,1-u*u)),r*u,response) for u in mu]
    def mass(self,x,response,nmu=16,nr=4):
        M=0.;vol=0.
        for j in range(nmu):
            mu=-1+2*(j+.5)/nmu;a,b=self.radii(x,mu);sa=math.sqrt(1-mu*mu)
            vol+=4*PI/nmu*(b**3-a**3)/3
            for q in range(nr):
                r=a+(b-a)*(q+.5)/nr;w=4*PI/nmu*(b-a)/nr*r*r
                M+=w*abs(self.value(r*sa,r*mu,response))**2
        return M,vol
    def evaluate(self,x,baseline=None,power=1):
        response=self.response(x);vals=self.targets(x,response=response);err=response[2];M,V=self.mass(x,response)
        n=len(vals);weighted=[v*abs(v)**(power-1)/math.sqrt(n) for v in vals]
        res=[v.real for v in weighted]+[v.imag for v in weighted]
        res += [300*v.real/math.sqrt(len(err)) for v in err]+[300*v.imag/math.sqrt(len(err)) for v in err]
        if baseline:
            M0,V0=baseline
            res += [10*max(0,math.log(.95*M0/max(M,1e-30))),10*max(0,math.log(V/(1.05*V0)))]
        meta={'target_max':max(map(abs,vals)),'target_rms':math.sqrt(sum(abs(v)**2 for v in vals)/n),'inner_max':max(map(abs,err[:self.nfi])),'common_max':max(map(abs,err[self.nfi:])),'mass':M,'volume':V,'qr_min':response[3],'coef_scaled_max':response[4]}
        return res,meta
    def geometry(self,x,n=1025):
        mus=[math.cos(PI*j/(n-1)) for j in range(n)]
        maxb=max(self.radii(x,u)[1] for u in mus);maxc=max(self.cr(x,u) for u in mus)
        # Lipschitz upper margin on whole sphere; floating evaluation is NOT an interval certificate.
        ai=x[:5];bi=x[5:10];ci=x[10:14]
        Ra=math.exp(ai[0]+sum(map(abs,ai[1:])));Rb=math.exp(bi[0]+sum(map(abs,bi[1:])))
        La=Ra*sum(abs(ai[l])*l*(l+1)/2 for l in range(1,5));Lb=Rb*sum(abs(bi[l])*l*(l+1)/2 for l in range(1,5))
        Rc=math.exp(ci[0]+sum(map(abs,ci[1:])));Lc=Rc*sum(abs(ci[l])*l*(l+1)/2 for l in range(1,4))
        margin=(La+Lb+Lc)*PI/(2*(n-1))
        return {'target_radius_sample':maxb,'common_radius_sample':maxc,'separation_bound_float':-x[14]-maxb-maxc-margin,'lipschitz_margin_float':margin}
    def report(self,x,ncheck=257):
        resp=self.response(x);mu=[-1+2*j/(ncheck-1) for j in range(ncheck)];v=self.targets(x,mu,resp);vi=[];vc=[]
        for u in mu:
            sn=math.sqrt(max(0,1-u*u));a,_=self.radii(x,u);r=self.cr(x,u)
            vi.append(self.value(a*sn,a*u,resp));vc.append(self.value(r*sn,x[14]+r*u,resp))
        M,V=self.mass(x,resp,32,8)
        return {'inner_max':max(map(abs,vi)),'common_max':max(map(abs,vc)),'target_max':max(map(abs,v)),'target_rms':math.sqrt(sum(abs(z)**2 for z in v)/len(v)),'mass':M,'volume':V,'target_values':[[u,z.real,z.imag] for u,z in zip(mu,v)],'inner_values':[[u,z.real,z.imag] for u,z in zip(mu,vi)],'common_values':[[u,z.real,z.imag] for u,z in zip(mu,vc)],'geometry':self.geometry(x),'source':resp[0],'coefficients':[[z.real,z.imag] for z in resp[1]],'config':self.config()}
    def config(self):return {a:getattr(self,a) for a in ['ni','nc','nfi','nfc','nout','nphi','reg']}

def bounds():
    return [(math.log(1.2),math.log(5))]+[(-.28,.28)]*4+[(math.log(.25),math.log(4))]+[(-.4,.4)]*4+[(math.log(1),math.log(6))]+[(-.3,.3)]*3+[(-24.,-9.)]

def run(name,steps=12,power=1,startfile=None):
    model=Joint();base=json.loads((P/'seed_peak.json').read_text())['x']
    x=base+[math.log(4.),0.,0.,0.,-12.111413679595558]
    if startfile:x=json.loads((P/startfile).read_text())['x']
    _,initial=model.evaluate(x);baseline=(initial['mass'],initial['volume']);history=[];lam=.01;bd=bounds();start=time.time()
    for it in range(steps):
        r,meta=model.evaluate(x,baseline,power);cost=sum(v*v for v in r);cols=[]
        for j in range(len(x)):
            h=2e-5;xx=x[:];xx[j]+=h;rr,_=model.evaluate(xx,baseline,power);cols.append([(a-b)/h for a,b in zip(rr,r)])
        H=[[sum(a*b for a,b in zip(c,d)) for d in cols] for c in cols];g=[sum(a*b for a,b in zip(c,r)) for c in cols]
        accepted=False;trials=[]
        for q in range(9):
            HH=[row[:] for row in H]
            for j in range(len(x)):HH[j][j]+=lam*max(1.,H[j][j])
            dx=solve_real(HH,[-a for a in g]);scale=min(1.,.12/max(1e-30,max(map(abs,dx))))
            xx=[min(hi,max(lo,a+scale*b)) for a,b,(lo,hi) in zip(x,dx,bd)];geom=model.geometry(xx)
            if geom['separation_bound_float']<.25:
                trials.append({'damping':lam,'rejected':'geometric separation','geometry':geom});lam*=5;continue
            rr,mm=model.evaluate(xx,baseline,power);nc=sum(v*v for v in rr)
            pred=[a+sum(c[i]*(xx[j]-x[j]) for j,c in enumerate(cols)) for i,a in enumerate(r)]
            mismatch=math.sqrt(sum((a-b)**2 for a,b in zip(rr,pred)))
            trials.append({'damping':lam,'cost':nc,'predicted_cost':sum(v*v for v in pred),'full_residual_prediction_error':mismatch,'meta':mm})
            if nc<cost:x=xx;lam=max(1e-8,lam*.5);accepted=True;break
            lam*=5
        row={'iteration':it,'before':meta,'cost_before':cost,'accepted':accepted,'trials':trials,'gradient_inf':max(map(abs,g)),'elapsed':time.time()-start}
        history.append(row);print(json.dumps(row),flush=True)
        with (P/(name+'.log')).open('a') as f:f.write(json.dumps(row)+'\n')
        (P/(name+'.json')).write_text(json.dumps({'status':'RUNNING','name':name,'x':x,'baseline':baseline,'history':history,'config':model.config()},indent=2))
        if not accepted:break
    data={'status':'FINITE_DIAGNOSTIC_ONLY','name':name,'x':x,'baseline':baseline,'history':history,'config':model.config(),'power':power,'report':model.report(x),'elapsed':time.time()-start,'calls':model.calls}
    (P/(name+'.json')).write_text(json.dumps(data,indent=2));print(json.dumps({'final':{k:v for k,v in data['report'].items() if not isinstance(v,list)},'elapsed':data['elapsed']}),flush=True)

if __name__=='__main__':run(sys.argv[1] if len(sys.argv)>1 else 'joint_a',int(sys.argv[2]) if len(sys.argv)>2 else 12,int(sys.argv[3]) if len(sys.argv)>3 else 1,sys.argv[4] if len(sys.argv)>4 else None)
