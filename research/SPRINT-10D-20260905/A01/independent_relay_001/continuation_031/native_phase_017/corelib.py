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
def run(N,eps,u=D(0),phase90=False):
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
        fu=jb[l]-er[l]*ja[l];fv=-ei[l]*ja[l]
        if l in (0,3):fu=fv=D(0)
        fu*=2*l+1;fv*=2*l+1
        fr.append((fu,-fv,-fu,fv)[l%4]);fi.append((fv,fu,-fv,-fu)[l%4])
    if phase90: fr,fi=fi,[-x for x in fr]
    def rhs(r):return (alpha*fi[r]+u*beta*sum(m(r,c)*fi[c] for c in range(max(0,r-3),r+4))-eps*beta*sum(m(r,c)*fr[c] for c in range(max(0,r-3),r+4)))/gamma
    def entry(r,c):
        x=alpha*ei[r] if r==c else D(0)
        x+=eps*(alpha*er[r]-beta*er[c])*m(r,c)
        x+=u*(alpha*ei[r]+beta*ei[c])*m(r,c)
        x+=(u*u+eps**2)*beta*sum(m(r,z)*ei[z]*m(z,c) for z in M[c])
        return x
    rows=[];g=[];norms=[]
    for n in range(N+1):
        r=n+3;diag=entry(r,n)
        row={c:-entry(r,c)/diag for c in range(max(0,r-6),r+7) if c!=n and entry(r,c)!=0}
        rows.append(row);g.append(rhs(r)/diag);norms.append(sum(map(abs,row.values())))
    mat=[[(-rows[i].get(j,D(0))+(D(1) if i==j else D(0))) for j in range(N+1)]+[g[i]] for i in range(N+1)]
    det=D(1);pivot_min=None
    for j in range(N+1):
        z=max(range(j,N+1),key=lambda i:abs(mat[i][j]))
        if z!=j:mat[z],mat[j]=mat[j],mat[z];det=-det
        pv=mat[j][j];det*=pv;pivot_min=abs(pv) if pivot_min is None else min(pivot_min,abs(pv))
        if pv==0:raise ArithmeticError('zero finite pivot')
        for i in range(j+1,N+1):
            fac=mat[i][j]/pv
            if fac:
                for c in range(j,N+2):mat[i][c]-=fac*mat[j][c]
    h=[D(0)]*(N+1)
    for j in range(N,-1,-1):h[j]=(mat[j][-1]-sum(mat[j][c]*h[c] for c in range(j+1,N+1)))/mat[j][j]
    err=max(abs(h[i]-g[i]-sum(v*h[j] for j,v in rows[i].items() if j<=N)) for i in range(N+1));it=0;hist=[]
    original_det_sign=1
    for nn in range(N+1):
        if entry(nn+3,nn)<0:original_det_sign=-original_det_sign
    if det<0:original_det_sign=-original_det_sign
    last_iteration_error=err
    defects=[sum(entry(r,c)*h[c] for c in range(min(N,r+6)+1))-rhs(r) for r in [0,1,2]]
    return {'N':N,'bulk_det_sign':original_det_sign,'normalized_det':str(det),'pivot_min':str(pivot_min),'eps':str(eps),'u':str(u),'phase90':phase90,'a':str(A),'b':str(B),'q':str(A/B),'alpha':str(alpha),'beta':str(beta),'gamma':str(gamma),'qnorm_max':str(max(norms)),'qnorm_first15':[str(x) for x in norms[:15]],'qnorm_last':str(norms[-1]),'iterations':it+1,'last_iteration_error':str(last_iteration_error),'history':hist,'h_first10':[str(x) for x in h[:10]],'h_last6':[str(x) for x in h[-6:]],'defects_rows012':[str(x) for x in defects],'g_max':str(max(map(abs,g))),'g_first10':[str(x) for x in g[:10]],'scope':'EXPLORATORY finite computation only; no infinite norm or range claim'}
