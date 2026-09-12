from pathlib import Path
p=Path(__file__).resolve().parent
s=p.joinpath('probe.py').read_text(encoding='utf-8')
s=s.replace('def run(N,eps):','def run(N,eps,u=D(0),phase90=False):')
s=s.replace('    def rhs(r):return (alpha*fi[r]-eps*beta*sum(m(r,c)*fr[c] for c in range(max(0,r-3),r+4)))/gamma','    if phase90: fr,fi=fi,[-x for x in fr]\n    def rhs(r):return (alpha*fi[r]+u*beta*sum(m(r,c)*fi[c] for c in range(max(0,r-3),r+4))-eps*beta*sum(m(r,c)*fr[c] for c in range(max(0,r-3),r+4)))/gamma')
s=s.replace('x+=eps**2*beta*sum','x+=u*(alpha*ei[r]+beta*ei[c])*m(r,c)\n        x+=(u*u+eps**2)*beta*sum')
s=s.replace("'eps':str(eps),","'eps':str(eps),'u':str(u),'phase90':phase90,")
s=s.split("if __name__=='__main__':")[0]
p.joinpath('mixlib.py').write_bytes(s.encode('utf-8'))
import importlib.util,json
spec=importlib.util.spec_from_file_location('mixlib17',p/'mixlib.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
from decimal import Decimal as D
out=[]
for u,eps in [(D(0),D('0.1')),(D('.1'),D('.1')),(D('-.1'),D('.1')),(D(0),D('.3')),(D(0),D('1')),(D(0),D('3')),(D(1),D('.3'))]:
    r0=m.run(64,eps,u,False);r1=m.run(64,eps,u,True)
    a,b=map(D,r0['defects_rows012'][1:]);c,d=map(D,r1['defects_rows012'][1:])
    r={'u':str(u),'v':str(eps),'max_row_sum':r0['qnorm_max'],'defect_matrix':[[str(a),str(c)],[str(b),str(d)]],'det':str(a*d-b*c),'iterations':[r0['iterations'],r1['iterations']],'scope':'DIAGNOSTIC ONLY; divergent iteration not interpreted as infinite-system nonexistence'}
    out.append(r);print(json.dumps(r),flush=True)
p.joinpath('mix.json').write_bytes((json.dumps(out,indent=2)+'\n').encode('utf-8'))
