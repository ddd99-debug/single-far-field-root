from pathlib import Path
import importlib.util,json,time
from decimal import Decimal as D,getcontext
from fractions import Fraction as F
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
root=p.parents[3]
old=root/'results/c018_original/C018_NATIVE_LEAD_001/phase_002_complex_dipole/inputs/shape_all_mode_probe/PROBE.py'
src=old.read_text(encoding='utf-8').split('def solve(')[0]
p.joinpath('rad.py').write_bytes(src.encode('utf-8'))
spec=importlib.util.spec_from_file_location('rad17',p/'rad.py'); rad=importlib.util.module_from_spec(spec);spec.loader.exec_module(rad)
getcontext().prec=100
A,B=rad.A,rad.B
def run(N,eps):
    lim=N+15;ja,ya=rad.jy(A,lim);jb,yb=rad.jy(B,lim)
    er=[];ei=[]
    for l in range(lim+1):
        den=ja[l]**2+ya[l]**2
        er.append((jb[l]*ja[l]+yb[l]*ya[l])/den);ei.append((yb[l]*ja[l]-jb[l]*ya[l])/den)
    ei[0]=ei[3]=D(0)
    er[0]=A/B
    er[3]=(A/B)**4*(15-6*B*B)/(15-6*A*A)
    alpha=-1/(A*B);beta=-1/(B*B*er[3]);gamma=-1/(A*A)
    M=[rad.zmul_column(l) for l in range(lim+1)]
    def m(r,c):return M[c].get(r,D(0)) if 0<=c<=lim else D(0)
    fr=[];fi=[]
    for l in range(lim+1):
        u=jb[l]-er[l]*ja[l];v=-ei[l]*ja[l]
        if l in (0,3):u=v=D(0)
        u*=2*l+1;v*=2*l+1
        fr.append((u,-v,-u,v)[l%4]);fi.append((v,u,-v,-u)[l%4])
    def rhs(r):return (alpha*fi[r]-eps*beta*sum(m(r,c)*fr[c] for c in range(max(0,r-3),r+4)))/gamma
    def entry(r,c):
        x=alpha*ei[r] if r==c else D(0)
        x+=eps*(alpha*er[r]-beta*er[c])*m(r,c)
        x+=eps**2*beta*sum(m(r,z)*ei[z]*m(z,c) for z in M[c])
        return x
    rows=[];g=[];norms=[]
    for n in range(N+1):
        r=n+3;diag=entry(r,n)
        row={c:-entry(r,c)/diag for c in range(max(0,r-6),r+7) if c!=n and entry(r,c)!=0}
        rows.append(row);g.append(rhs(r)/diag);norms.append(sum(map(abs,row.values())))
    h=[D(0)]*(N+1);hist=[]
    for it in range(2000):
        v=[g[n]+sum(c*h[j] for j,c in row.items() if j<=N) for n,row in enumerate(rows)]
        err=max(abs(x-y) for x,y in zip(v,h));h=v
        if it in [0,1,2,5,10,20,50,100,500,1000]:hist.append([it,str(err)])
        if err<D('1e-75'):break
        if err>D('1e200'):break
    defects=[sum(entry(r,c)*h[c] for c in range(min(N,r+6)+1))-rhs(r) for r in [0,1,2]]
    return {'N':N,'eps':str(eps),'a':str(A),'b':str(B),'q':str(A/B),'alpha':str(alpha),'beta':str(beta),'gamma':str(gamma),'qnorm_max':str(max(norms)),'qnorm_first15':[str(x) for x in norms[:15]],'qnorm_last':str(norms[-1]),'iterations':it+1,'history':hist,'h_first10':[str(x) for x in h[:10]],'h_last6':[str(x) for x in h[-6:]],'defects_rows012':[str(x) for x in defects],'g_max':str(max(map(abs,g))),'g_first10':[str(x) for x in g[:10]],'scope':'EXPLORATORY finite computation only; no infinite norm or range claim'}
if __name__=='__main__':
    out=[run(n,D('0.1')) for n in [12,24,48]]
    p.joinpath('probe.json').write_bytes((json.dumps(out,indent=2)+'\n').encode('utf-8'))
    for o in out:print(json.dumps({k:v for k,v in o.items() if k not in ['history','g_first10','h_last6']}),flush=True)
