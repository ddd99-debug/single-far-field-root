from pathlib import Path
import importlib.util, json, hashlib, time

P=Path(__file__).resolve().parent
src=P.parent/'two_ball_normal_zero'/'two_ball.py'
spec=importlib.util.spec_from_file_location('two_ball_search_readonly',src)
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
np=mod.np
rows=[]

def solve(a1,a2,g,mu,N=36):
    for it in range(22):
        if not 0.05<g<40 or not -.99999<mu<.99999:return None
        obj=mod.TwoBall(a1,a2,g,N=N,M=4*N+24)
        f=complex(obj.q(0,mu));eh=1e-4;em=2e-5
        if abs(f)<2e-11:return g,mu,abs(f),it,obj
        fg=(mod.TwoBall(a1,a2,g+eh,N=N,M=4*N+24).q(0,mu)-mod.TwoBall(a1,a2,g-eh,N=N,M=4*N+24).q(0,mu))/(2*eh)
        fm=(obj.q(0,mu+em)-obj.q(0,mu-em))/(2*em)
        jac=np.array([[fg.real,fm.real],[fg.imag,fm.imag]])
        try:step=np.linalg.solve(jac,[f.real,f.imag])
        except np.linalg.LinAlgError:return None
        step/=max(1,abs(step[0])/.65,abs(step[1])/.08)
        g-=step[0];mu-=step[1]
    return None

def record(a1,a2,result,branch,N=36):
    if result is None:
        r={'branch':branch,'a1':a1,'a2':a2,'status':'newton_not_converged'}
    else:
        g,mu,res,it,obj=result;ratios=[]
        for h in [1e-3,3e-4]:
            m2,m1,v,p1,p2=[complex(obj.q(0,mu+j*h)) for j in [-2,-1,0,1,2]]
            q1=(m2-8*m1+8*p1-p2)/(12*h)
            q2=(-p2+16*p1-30*v+16*m1-m2)/(12*h*h)
            ratios.append({'step':h,'q1':[q1.real,q1.imag],'q2':[q2.real,q2.imag],'phase_product':float((q2*q1.conjugate()).imag),'ratio':[float((q2/q1).real),float((q2/q1).imag)]})
        r={'branch':branch,'a1':a1,'a2':a2,'gap':g,'mu':mu,'q_abs':res,'iterations':it,'N':N,'derivatives':ratios,'status':'DIAGNOSTIC_ONLY'}
    rows.append(r);print(json.dumps(r),flush=True)
    (P/'RESULTS.json').write_text(json.dumps({'status':'DIAGNOSTIC_ONLY','source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'rows':rows,'limitations':'Finite Galerkin/finite quadrature and finite differences. No rigorous root, phase sign, branch convergence, absence or equal-farfield assertion.'},indent=2)+'\n')
    return r

if __name__=='__main__':
    started=time.time()
    seeds=json.loads((P.parent/'two_ball_normal_zero'/'roots_diagnostic.json').read_text())
    for si,s in enumerate(seeds):
        a1,a2=s['a1'],s['a2'];g,mu=s['root'][:2]
        base=solve(a1,a2,g,mu)
        record(a1,a2,base,f'seed_{si}')
        if base is None:continue
        for direction in [-1,1]:
            g,mu=base[:2]
            for step in range(1,41):
                radius=a2+direction*step*.2
                if radius<=.5:break
                result=solve(a1,radius,g,mu)
                record(a1,radius,result,f'seed_{si}_direction_{direction}')
                if result is None:break
                g,mu=result[:2]
    print(json.dumps({'finished':True,'elapsed_seconds':time.time()-started,'records':len(rows)}),flush=True)
