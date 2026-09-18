"""One full-response mass-tangent correction with nonlinear retraction.
Finite diagnostics only. Not a function-space range/inverse theorem.
"""
import math,json,time,hashlib
from pathlib import Path
from coupled_peak import Coupled,cheb
from kernel_reference import solve_real
P=Path(__file__).resolve().parent
def run():
    raw=(P/'COUPLED_PEAK.json').read_bytes();previous=json.loads(raw)
    if previous['status']!='FINITE_DIAGNOSTIC_ONLY':raise RuntimeError('wait for actual prior completion')
    C=Coupled();y=previous['y'];start=time.time();v,e,base=C.evaluate(y,True);M=base['mass'];weights=[max(.08,(abs(z)/base['target_max'])**3) for z in v]
    r=C.residual(v,e,weights);cols=[];mass=[]
    for j in range(len(y)):
        h=2e-5;yp=y[:];ym=y[:];yp[j]+=h;ym[j]-=h
        vp,ep,mp=C.evaluate(yp);vm,em,mm=C.evaluate(ym)
        rp=C.residual(vp,ep,weights);rm=C.residual(vm,em,weights)
        cols.append([(a-b)/(2*h) for a,b in zip(rp,rm)]);mass.append((math.log(mp['mass'])-math.log(mm['mass']))/(2*h))
    H=[[sum(a*b for a,b in zip(c,d)) for d in cols] for c in cols];g=[sum(a*b for a,b in zip(c,r)) for c in cols]
    # One REAL old-geometry coordinate gives a local scalar retraction. Its
    # derivative is measured by the full response, and recomputed each time.
    control=max(range(10),key=lambda i:abs(mass[i]));rows=[]
    (P/'MASS_JACOBIAN.json').write_text(json.dumps({'prior_sha256':hashlib.sha256(raw).hexdigest(),'y':y,'base':base,'columns':cols,'logmass_gradient':mass,'gradient':g,'H':H,'retraction_control':control},indent=2))
    for lam in [.001,.01,.1,1.]:
        HH=[row[:]+[mass[j]] for j,row in enumerate(H)]
        for j in range(len(y)):HH[j][j]+=lam*max(1.,H[j][j])*(1 if j<10 else 1+((j-10)/10)**4)
        HH.append(mass[:]+[0.]);dy=solve_real(HH,[-a for a in g]+[0.])[:-1]
        du=max(abs(sum(dy[10+l]*a for l,a in enumerate(cheb(u,C.L)))) for u in C.mu)
        scale=min(1.,.08/max(1e-30,max(map(abs,dy[:10]))),.15/max(1e-30,du));dy=[scale*a for a in dy]
        for fraction in [1.,.5]:
            yy=[a+fraction*b for a,b in zip(y,dy)];retract=[];ok=False;initial_control=yy[control]
            for q in range(6):
                geo=C.geometry(yy)
                if geo['inner_gap_bound_float']<.35 or geo['axial_separation_bound_float']<.35:break
                vv,ee,mm=C.evaluate(yy,True);err=math.log(mm['mass']/M);retract.append({'iteration':q,'log_mass_error':err,'meta':mm,'control_value':yy[control]})
                if abs(err)<1e-7:ok=True;break
                h=2e-5;yp=yy[:];ym=yy[:];yp[control]+=h;ym[control]-=h
                mp=C.evaluate(yp)[2]['mass'];mn=C.evaluate(ym)[2]['mass'];dm=(math.log(mp)-math.log(mn))/(2*h)
                if abs(dm)<1e-8:break
                correction=-err/dm
                if abs(yy[control]+correction-initial_control)>.05:break
                yy[control]+=correction
            row={'damping':lam,'fraction':fraction,'linear_mass_constraint':sum(a*b*fraction for a,b in zip(mass,dy)),'retraction_succeeded':ok,'retraction':retract,'y':yy}
            if ok:
                row['final']=mm;row['peak_improved']=mm['target_max']<base['target_max'] and mm['independent_target_max']<base['independent_target_max']
            rows.append(row);print(json.dumps({k:a for k,a in row.items() if k not in ['y','retraction']}),flush=True)
    good=[a for a in rows if a.get('peak_improved')]
    best=min(good,key=lambda a:a['final']['independent_target_max']) if good else None
    out={'status':'FINITE_MASS_RETRACTION_DIAGNOSTIC','prior_sha256':hashlib.sha256(raw).hexdigest(),'base':base,'rows':rows,'best':best,'elapsed':time.time()-start,'all_sources_resolved':False}
    (P/'MASS_PROBE.json').write_text(json.dumps(out,indent=2));print(json.dumps({'best_peak':best['final']['independent_target_max'] if best else None,'elapsed':out['elapsed']}),flush=True)
if __name__=='__main__':run()
