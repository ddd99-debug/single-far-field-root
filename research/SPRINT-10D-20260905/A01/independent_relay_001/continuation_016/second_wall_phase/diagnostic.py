from pathlib import Path
import importlib.util, json, hashlib
P=Path(__file__).resolve().parent
src=P.parent/'two_ball_normal_zero/two_ball.py'
spec=importlib.util.spec_from_file_location('two_ball_current',src)
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
g=2.71056433896696;mu=0.789490405837654
rows=[]
for N in [22,28,36,48]:
    obj=mod.TwoBall(3,3,g,N=N,M=4*N+24)
    for h in [1e-3,3e-4,1e-4,3e-5]:
        fm2,fm1,f0,fp1,fp2=[complex(obj.q(0,mu+j*h)) for j in [-2,-1,0,1,2]]
        qp=(fm2-8*fm1+8*fp1-fp2)/(12*h)
        qpp=(-fp2+16*fp1-30*f0+16*fm1-fm2)/(12*h*h)
        ratio=qpp/qp
        normal_graph_coefficient=((1-mu*mu)*ratio-2*mu)/54
        rows.append({'N':N,'step':h,'q_abs':abs(f0),'q_prime':[qp.real,qp.imag],'q_second_over_first':[ratio.real,ratio.imag],'second_wall_mu_t2_coefficient':[normal_graph_coefficient.real,normal_graph_coefficient.imag]})
out={'status':'DIAGNOSTIC_ONLY','source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'root_approximation':{'gap':g,'mu':mu},'rows':rows,'limitations':'Finite Galerkin/quadrature solution and floating finite differences; neither root nor phase gap has an interval certificate.'}
(P/'OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
for row in rows:print(json.dumps(row))
