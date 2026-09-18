"""AUTHOR NUMERICAL RESEARCH. Peak-focused real-wall/full-response test.
No identification with the exact Dirichlet solution or inverse certificate.
"""
import math,cmath,json,time,sys
from pathlib import Path
from joint_response import Joint
from kernel_reference import solve_real
P=Path(__file__).resolve().parent
OLD=[0,1,2,3,4,10,11,12,13,14]
def cheb(u,L):
    a=[1.,u]
    for j in range(1,L):a.append(2*u*a[-1]-a[-2])
    return a[:L+1]

class Coupled:
    def __init__(self,L=24,config=None):
        self.seed=json.loads((P/'seed.json').read_text())['x'];self.L=L
        self.model=Joint(**(config or {'ni':48,'nc':32,'nfi':129,'nfc':101,'nout':65,'nphi':128,'reg':1e-17}))
        self.mu=[math.cos(math.pi*j/64) for j in range(65)]
    def split(self,y):
        x=self.seed[:]
        for i,j in enumerate(OLD):x[j]=y[i]
        return x,y[10:]
    def radius(self,u,c):return self.model.radii(self.seed,u)[1]+sum(a*b for a,b in zip(c,cheb(u,self.L)))
    def values(self,y,mus=None):
        x,c=self.split(y);resp=self.model.response(x);mus=self.mu if mus is None else mus
        return [self.model.value((r:=self.radius(u,c))*math.sqrt(max(0,1-u*u)),r*u,resp) for u in mus],resp
    def mass(self,y,resp,nmu=20,nr=6):
        x,c=self.split(y);M=V=0.
        for j in range(nmu):
            u=-1+2*(j+.5)/nmu;a=self.model.radii(x,u)[0];b=self.radius(u,c);sn=math.sqrt(1-u*u)
            V+=4*math.pi/nmu*(b**3-a**3)/3
            for i in range(nr):
                r=a+(b-a)*(i+.5)/nr;v=self.model.value(r*sn,r*u,resp)
                M+=4*math.pi/nmu*(b-a)/nr*r*r*abs(v)**2
        return M,V
    def geometry(self,y,n=2049):
        x,c=self.split(y);mus=[-1+2*j/(n-1) for j in range(n)]
        a0=self.seed[:5];b0=self.seed[5:10]
        RA=math.exp(a0[0]+sum(map(abs,a0[1:])));RG=math.exp(b0[0]+sum(map(abs,b0[1:])))
        LD=RA*sum(abs(a0[l])*l*(l+1)/2 for l in range(1,5))+RG*sum(abs(b0[l])*l*(l+1)/2 for l in range(1,5))+sum(l*l*abs(c[l]) for l in range(1,len(c)))
        RR=RA+1+RG+sum(map(abs,c));ri=math.exp(x[0]+sum(map(abs,x[1:5])))
        LA=ri*sum(abs(x[l])*l*(l+1)/2 for l in range(1,5))
        RC=math.exp(x[10]+sum(map(abs,x[11:14])));LC=RC*sum(abs(x[10+l])*l*(l+1)/2 for l in range(1,4))
        gaps=[self.radius(u,c)-self.model.radii(x,u)[0] for u in mus]
        zz=[self.radius(u,c)*u for u in mus];cc=[x[14]+self.model.cr(x,u)*u for u in mus]
        return {'inner_gap_bound_float':min(gaps)-(LD+LA)/(n-1),'axial_separation_bound_float':min(zz)-max(cc)-(RR+LD+RC+LC)/(n-1),'target_radius_upper_float':RR,'target_dmu_upper_float':LD,'target_curvature_proxy':sum(l**4*abs(c[l]) for l in range(1,len(c)))}
    def evaluate(self,y,checks=False):
        vals,resp=self.values(y);M,V=self.mass(y,resp)
        meta={'target_max':max(map(abs,vals)),'target_rms':math.sqrt(sum(abs(z)**2 for z in vals)/len(vals)),'target_p8':(sum(abs(z)**8 for z in vals)/len(vals))**.125,'inner_fit_max':max(map(abs,resp[2][:self.model.nfi])),'common_fit_max':max(map(abs,resp[2][self.model.nfi:])),'mass':M,'volume':V,'geometry':self.geometry(y)}
        if checks:
            vv,_=self.values(y,[-1+2*j/128 for j in range(129)])
            meta['independent_target_max']=max(map(abs,vv));meta['independent_target_rms']=math.sqrt(sum(abs(z)**2 for z in vv)/len(vv))
        return vals,resp[2],meta
    def residual(self,vals,err,weights):
        z=[v*w/math.sqrt(len(vals)) for v,w in zip(vals,weights)]
        return [v.real for v in z]+[v.imag for v in z]+[100*v.real/math.sqrt(len(err)) for v in err]+[100*v.imag/math.sqrt(len(err)) for v in err]

def run(steps):
    C=Coupled();y=[C.seed[j] for j in OLD]+[0.]*(C.L+1);start=time.time();history=[]
    _,_,m0=C.evaluate(y,True);M0=m0['mass'];lam=.02
    for it in range(steps):
        vals,err,meta=C.evaluate(y,True);vmax=meta['target_max'];weights=[max(.08,(abs(z)/vmax)**3) for z in vals]
        r=C.residual(vals,err,weights);cols=[]
        for j in range(len(y)):
            h=2e-5;yp=y[:];ym=y[:];yp[j]+=h;ym[j]-=h
            vp,ep,_=C.evaluate(yp);vm,em,_=C.evaluate(ym)
            rp=C.residual(vp,ep,weights);rm=C.residual(vm,em,weights);cols.append([(a-b)/(2*h) for a,b in zip(rp,rm)])
        H=[[sum(a*b for a,b in zip(c,d)) for d in cols] for c in cols];g=[sum(a*b for a,b in zip(c,r)) for c in cols]
        trials=[];accepted=False
        for q in range(9):
            HH=[row[:] for row in H]
            for j in range(len(y)):
                penalty=1 if j<10 else 1+((j-10)/10)**4
                HH[j][j]+=lam*max(1.,H[j][j])*penalty
            dy=solve_real(HH,[-v for v in g]);du=max(abs(sum(dy[10+l]*a for l,a in enumerate(cheb(u,C.L)))) for u in C.mu)
            scale=min(1.,.10/max(1e-30,max(map(abs,dy[:10]))),.20/max(1e-30,du));yy=[a+scale*b for a,b in zip(y,dy)]
            geo=C.geometry(yy)
            if geo['inner_gap_bound_float']<.35 or geo['axial_separation_bound_float']<.35 or geo['target_radius_upper_float']>18:
                trials.append({'damping':lam,'rejected':'geometry','geometry':geo});lam*=4;continue
            vv,ee,mm=C.evaluate(yy,True);pred=[a+sum(c[i]*scale*dy[j] for j,c in enumerate(cols)) for i,a in enumerate(r)];rr=C.residual(vv,ee,weights)
            trial={'damping':lam,'scale':scale,'meta':mm,'prediction_error':math.sqrt(sum((a-b)**2 for a,b in zip(pred,rr))),'weighted_predicted':sum(a*a for a in pred),'weighted_actual':sum(a*a for a in rr),'mass_ratio':mm['mass']/M0};trials.append(trial)
            if mm['independent_target_max']<meta['independent_target_max'] and mm['target_max']<meta['target_max'] and mm['mass']>.7*M0 and mm['inner_fit_max']<.01 and mm['common_fit_max']<.01:
                y=yy;lam=max(1e-6,lam*.6);accepted=True;break
            lam*=4
        row={'iteration':it,'before':meta,'accepted':accepted,'trials':trials,'gradient_inf':max(map(abs,g)),'elapsed':time.time()-start};history.append(row)
        print(json.dumps(row),flush=True)
        (P/'COUPLED_PEAK.json').write_text(json.dumps({'status':'RUNNING','y':y,'L':C.L,'history':history,'initial':m0,'config':C.model.config()},indent=2))
        if not accepted:break
    v,e,meta=C.evaluate(y,True);x,c=C.split(y)
    out={'status':'FINITE_DIAGNOSTIC_ONLY','y':y,'x':x,'target_chebyshev_displacement':c,'L':C.L,'history':history,'initial':m0,'final':meta,'target_values':[[u,z.real,z.imag] for u,z in zip(C.mu,v)],'elapsed':time.time()-start,'config':C.model.config()}
    (P/'COUPLED_PEAK.json').write_text(json.dumps(out,indent=2));print(json.dumps({'final':meta,'elapsed':out['elapsed']}),flush=True)
if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 6)
