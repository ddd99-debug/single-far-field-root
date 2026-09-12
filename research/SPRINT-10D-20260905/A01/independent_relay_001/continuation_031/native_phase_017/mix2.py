from pathlib import Path
import importlib.util,json
from decimal import Decimal as D
p=Path(__file__).resolve().parent
s=p.joinpath('mixlib.py').read_text(encoding='utf-8')
s=s.replace('u=jb[l]-er[l]*ja[l];v=-ei[l]*ja[l]','fu=jb[l]-er[l]*ja[l];fv=-ei[l]*ja[l]').replace('if l in (0,3):u=v=D(0)','if l in (0,3):fu=fv=D(0)').replace('u*=2*l+1;v*=2*l+1','fu*=2*l+1;fv*=2*l+1').replace('fr.append((u,-v,-u,v)[l%4]);fi.append((v,u,-v,-u)[l%4])','fr.append((fu,-fv,-fu,fv)[l%4]);fi.append((fv,fu,-fv,-fu)[l%4])')
s=s.replace('    defects=[','    last_iteration_error=err\n    defects=[').replace("'iterations':it+1,","'iterations':it+1,'last_iteration_error':str(last_iteration_error),")
p.joinpath('mixlib2.py').write_bytes(s.encode('utf-8'))
spec=importlib.util.spec_from_file_location('mixlib217',p/'mixlib2.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
out=[]
for u,eps in [(D(0),D('.1')),(D('.1'),D('.1')),(D('-.1'),D('.1')),(D('.3'),D('.1')),(D('-.3'),D('.1')),(D(0),D('.3'))]:
    r0=m.run(64,eps,u,False);r1=m.run(64,eps,u,True)
    a,b=map(D,r0['defects_rows012'][1:]);c,d=map(D,r1['defects_rows012'][1:])
    r={'u':str(u),'v':str(eps),'max_row_sum':r0['qnorm_max'],'defect_matrix':[[str(a),str(c)],[str(b),str(d)]],'det':str(a*d-b*c),'iterations':[r0['iterations'],r1['iterations']],'last_iteration_error':[r0['last_iteration_error'],r1['last_iteration_error']],'scope':'DIAGNOSTIC ONLY; no infinite or nonlinear conclusion'}
    out.append(r);print(json.dumps(r),flush=True)
p.joinpath('mix2.json').write_bytes((json.dumps(out,indent=2)+'\n').encode('utf-8'))
p.joinpath('MIX_FAIL.md').write_bytes('''# Preserved exploratory mixing-code failure

mix.py/mixlib.py/mix.json are retained. The parameter u=Re(zeta) was unintentionally overwritten by the local real plane coefficient variable named u. Thus the reported varying-u experiments did not vary the intended real mixing parameter and are rejected. The u=0 phase pair remains separately reproduced in probe and corrected mix2. No old finite output was used as an infinite-system verdict. mix2.py/mixlib2.py rename the plane coefficient temporaries and retain the final iteration error; nonconvergence is not treated as physical nonexistence.
'''.encode('utf-8'))
