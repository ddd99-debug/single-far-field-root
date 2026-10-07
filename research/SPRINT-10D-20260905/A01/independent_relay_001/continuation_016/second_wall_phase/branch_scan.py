from pathlib import Path
import importlib.util,json,hashlib
P=Path(__file__).resolve().parent
src=P.parent/'two_ball_normal_zero/two_ball.py'
spec=importlib.util.spec_from_file_location('two_ball_branch',src)
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
rows=[]
for branch,aa in [('decreasing',[3-i/20 for i in range(21)]),('increasing',[3+i/10 for i in range(51)])]:
    g,mu=2.71056433896696,0.789490405837654
    for a in aa:
        result=mod.root(a,a,g,mu,0,N=36)
        if result is None:
            rows.append({'branch':branch,'a':a,'root':'not_converged'});break
        g,mu=result[0],result[1]
        obj=mod.TwoBall(a,a,g,N=36,M=120)
        h=1e-3
        fm2,fm1,f0,fp1,fp2=[complex(obj.q(0,mu+j*h)) for j in [-2,-1,0,1,2]]
        qp=(fm2-8*fm1+8*fp1-fp2)/(12*h)
        qpp=(-fp2+16*fp1-30*f0+16*fm1-fm2)/(12*h*h)
        row={'branch':branch,'a':a,'gap':g,'mu':mu,'q_abs':abs(f0),'imag_q_second_over_first':(qpp/qp).imag,'real_q_second_over_first':(qpp/qp).real,'jacobian_determinant':result[3]}
        rows.append(row);print(json.dumps(row),flush=True)
(P/'BRANCH_SCAN.json').write_text(json.dumps({'status':'DIAGNOSTIC_ONLY','source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'rows':rows,'limitations':'Finite Newton continuation can miss or switch branches; no existence, absence, root or interval certificate.'},indent=2)+'\n',encoding='utf-8')
