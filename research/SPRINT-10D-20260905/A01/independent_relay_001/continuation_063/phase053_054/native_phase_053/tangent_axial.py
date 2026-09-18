"""Repair: linearized full-field mass AND shell volume equality from outset.
Finite test only, with all response derivatives recomputed and bounded steps.
"""
from joint_response import *

def constrained_direction(H,g,C,rhs,x,bd,damping):
    free=list(range(len(x)))
    while True:
        n=len(free);a=[[H[i][j]+(damping*max(1.,H[i][i]) if i==j else 0) for j in free]+[c[i] for c in C] for i in free]
        a += [[c[j] for j in free]+[0.]*len(C) for c in C]
        sol=solve_real(a,[-g[j] for j in free]+rhs);dx=[0.]*len(x)
        for j,v in zip(free,sol[:n]):dx[j]=v
        bad=[j for j in free if (x[j]<=bd[j][0]+1e-9 and dx[j]<0) or (x[j]>=bd[j][1]-1e-9 and dx[j]>0)]
        if not bad:return dx,free
        free=[j for j in free if j not in bad]
        if len(free)<len(C)+1:raise ArithmeticError('too few free parameters for mass-volume tangent')

def run_tangent(name='tangent_c',steps=12):
    x=json.loads((P/'tangent_b.json').read_text())['x'];model=Joint();bd=bounds();r,mm=model.evaluate(x);M0,V0=mm['mass'],mm['volume'];history=[];lam=.01;t0=time.time()
    for it in range(steps):
        r,meta=model.evaluate(x);M,V=meta['mass'],meta['volume'];massres=math.log(M/M0);volres=math.log(V/V0)
        merit=sum(v*v for v in r)+100*(massres**2+volres**2);cols=[];dm=[];dv=[]
        h=2e-5
        for j in range(len(x)):
            xp=x[:];xm=x[:];xp[j]+=h;xm[j]-=h
            rp,mp=model.evaluate(xp);rm,mn=model.evaluate(xm)
            cols.append([(a-b)/(2*h) for a,b in zip(rp,rm)])
            dm.append((math.log(mp['mass'])-math.log(mn['mass']))/(2*h));dv.append((math.log(mp['volume'])-math.log(mn['volume']))/(2*h))
        H=[[sum(a*b for a,b in zip(c,d)) for d in cols] for c in cols];g=[sum(a*b for a,b in zip(c,r)) for c in cols]
        if it==0:
            resp=model.response(x);frozen=[]
            for j in range(len(x)):
                xp=x[:];xm=x[:];xp[j]+=h;xm[j]-=h
                vp=model.targets(xp,response=resp);vm=model.targets(xm,response=resp)
                frozen.append([(a-b)/(2*h) for a,b in zip(vp,vm)])
            n=model.nout;cmp=[]
            for j in range(len(x)):
                full=[complex(cols[j][i],cols[j][n+i])*math.sqrt(n) for i in range(n)]
                cmp.append({'parameter':j,'full_target_derivative_l2_sample':math.sqrt(sum(abs(v)**2 for v in full)/n),'frozen_response_derivative_l2_sample':math.sqrt(sum(abs(v)**2 for v in frozen[j])/n),'omitted_response_l2_sample':math.sqrt(sum(abs(a-b)**2 for a,b in zip(full,frozen[j]))/n)})
            (P/'JACOBIAN_AXIAL.json').write_text(json.dumps({'x':x,'columns':cols,'mass_log_derivative':dm,'volume_log_derivative':dv,'frozen_comparison':cmp,'config':model.config(),'scope':'central finite differences of full discrete refit; not physical shape derivative certification'},indent=2))
        trials=[];accepted=False
        for q in range(9):
            try:dx,free=constrained_direction(H,g,[dm,dv],[-massres,-volres],x,bd,lam)
            except ArithmeticError as e:trials.append({'damping':lam,'error':str(e)});lam*=5;continue
            scale=min(1.,.12/max(1e-30,max(map(abs,dx))))
            for v,w,(lo,hi) in zip(x,dx,bd):
                if w>0:scale=min(scale,max(0.,(hi-v)/w))
                elif w<0:scale=min(scale,max(0.,(lo-v)/w))
            xx=[a+scale*b for a,b in zip(x,dx)];geom=model.geometry(xx)
            if geom['separation_bound_float']<.25:trials.append({'damping':lam,'rejected':'geometry','geometry':geom});lam*=5;continue
            rr,new=model.evaluate(xx);nm=math.log(new['mass']/M0);nv=math.log(new['volume']/V0);meritnew=sum(v*v for v in rr)+100*(nm*nm+nv*nv)
            pred=[a+scale*sum(c[i]*dx[j] for j,c in enumerate(cols)) for i,a in enumerate(r)]
            trials.append({'damping':lam,'scale':scale,'free_parameters':free,'predicted_trace_cost':sum(v*v for v in pred),'actual_trace_cost':sum(v*v for v in rr),'prediction_error':math.sqrt(sum((a-b)**2 for a,b in zip(rr,pred))),'mass_log_error':nm,'volume_log_error':nv,'merit':meritnew,'meta':new})
            if meritnew<merit:x=xx;lam=max(1e-8,lam*.5);accepted=True;break
            lam*=5
        row={'iteration':it,'before':meta,'merit_before':merit,'gradient_inf':max(map(abs,g)),'accepted':accepted,'trials':trials,'elapsed':time.time()-t0};history.append(row);print(json.dumps(row),flush=True)
        with (P/(name+'.log')).open('a') as f:f.write(json.dumps(row)+'\n')
        (P/(name+'.json')).write_text(json.dumps({'status':'RUNNING','x':x,'M0':M0,'V0':V0,'history':history,'config':model.config()},indent=2))
        if not accepted:break
    report=model.report(x)
    (P/(name+'.json')).write_text(json.dumps({'status':'FINITE_DIAGNOSTIC_ONLY','x':x,'M0':M0,'V0':V0,'history':history,'config':model.config(),'report':report,'elapsed':time.time()-t0},indent=2))
    print(json.dumps({'final':{k:v for k,v in report.items() if not isinstance(v,list)}}),flush=True)


BaseJoint=Joint
class Joint(BaseJoint):
    def geometry(self,x,n=2049):
        mus=[math.cos(PI*j/(n-1)) for j in range(n)]
        low=min(self.radii(x,u)[1]*u for u in mus)
        high=x[14]+max(self.cr(x,u)*u for u in mus)
        Ra=math.exp(x[0]+sum(map(abs,x[1:5])));Rb=math.exp(x[5]+sum(map(abs,x[6:10])));Rc=math.exp(x[10]+sum(map(abs,x[11:14])))
        La=Ra*sum(abs(x[l])*l*(l+1)/2 for l in range(1,5));Lb=Rb*sum(abs(x[5+l])*l*(l+1)/2 for l in range(1,5));Lc=Rc*sum(abs(x[10+l])*l*(l+1)/2 for l in range(1,4))
        margin=(La+Lb+Ra+1+Rb+Lc+Rc)*PI/(2*(n-1))
        return {'target_min_z_sample':low,'common_max_z_sample':high,'separation_bound_float':low-high-margin,'lipschitz_margin_float':margin,'bound_type':'axial planes; floating evaluation, not interval certificate'}

if __name__=='__main__':run_tangent(steps=int(sys.argv[1]) if len(sys.argv)>1 else 12)
