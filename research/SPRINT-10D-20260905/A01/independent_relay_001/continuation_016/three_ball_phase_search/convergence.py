from pathlib import Path
import json,importlib.util
P=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('three_ball_search',P/'search.py')
s=importlib.util.module_from_spec(spec);spec.loader.exec_module(s)
data=json.loads((P/'RESULTS.json').read_text())['rows']
good=[r for r in data if r['status']=='DIAGNOSTIC_ONLY']
cases=[min(good,key=lambda r:r['phase_ratio']),max(good,key=lambda r:r['phase_ratio']),good[-1]]
rows=[]
for case in cases:
    for N in [28,36,48]:
        ans=s.root(case['rleft'],case['gleft'],case['gright'],case['mu'],N=N)
        if ans is None:
            rows.append({'N':N,'case':case,'status':'not_converged'});continue
        g,mu,obj,res,it=ans;d1,d2=s.derivatives(obj,mu)
        grid=s.np.linspace(-1,1,1001);errors=[]
        for i in range(3):
            radius=obj.a[i];u=s.np.exp(1j*(obj.c[i]+radius*grid))
            for j in range(3):
                delta=obj.c[i]-obj.c[j]
                rr=s.np.sqrt(radius*radius+delta*delta+2*radius*delta*grid)
                mj=(radius*grid+delta)/rr
                u+=s.np.sum(obj.b[j]*s.m.hankel(rr,N)[0]/obj.ha[j]*s.m.leg(mj,N)[0],axis=-1)
            errors.append(float(abs(u).max()))
        row={'rleft':case['rleft'],'gleft':case['gleft'],'gright':g,'mu':mu,'N':N,'q_abs':res,'phase_ratio':float((d2/d1).imag),'whole_boundary_sample_residuals':errors,'status':'DIAGNOSTIC_ONLY'}
        rows.append(row);print(json.dumps(row),flush=True)
(P/'CONVERGENCE.json').write_text(json.dumps({'rows':rows,'scope':'Independent truncation changes and dense boundary samples at three selected cases. Finite samples do not certify an infinite tail, any exact root or a complete-boundary bound.'},indent=2)+'\n')
