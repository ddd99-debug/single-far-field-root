"""Exploratory Decimal diagnostics for the exact infinite tridiagonal reduction.

No interval certification in this file. Reads staged predecessor arithmetic only.
All outputs are in the current lane. No packages, services, or external runtimes.
"""
import sys
sys.dont_write_bytecode = True
import importlib.util
from pathlib import Path
import json

BASE = Path(__file__).resolve().parents[3]
SPEC = importlib.util.spec_from_file_location('staged_arithmetic', BASE/'data/relay001/continuation_016_all_mode.refs/spectral_diagnostics.py')
AR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AR)
D, C = AR.D, AR.C

def solve(matrix, rhs):
    a = [list(row)+[value] for row,value in zip(matrix,rhs)]
    n = len(rhs)
    for j in range(n):
        k = max(range(j,n), key=lambda k:a[k][j].norm())
        a[j],a[k] = a[k],a[j]
        v = a[j][j]
        a[j] = [z/v for z in a[j]]
        for k in range(n):
            if k != j:
                v = a[k][j]
                a[k] = [z-v*w for z,w in zip(a[k],a[j])]
    return [row[-1] for row in a]

def coefficients(nmax):
    a,b = AR.j1root('4.5'),AR.j1root('7.7')
    ja,ya,ha=AR.bessel(a,nmax+4)
    jb,yb,hb=AR.bessel(b,nmax+4)
    # Use the exact defining identities j_1(a)=j_1(b)=0.
    ja[1]=jb[1]=D(0)
    ha[1],hb[1]=C(0,ya[1]),C(0,yb[1])
    q=[hb[j]/ha[j] for j in range(nmax+5)]
    delta=[C(0,2*(yb[j]*ja[j]-jb[j]*ya[j])/(ja[j]**2+ya[j]**2)) for j in range(nmax+5)]
    kap=[D(j*(j-1))/D(2*(2*j+1)) for j in range(nmax+5)]
    aa=[kap[j]*delta[j] for j in range(nmax+5)]
    gg=[AR.phase_coefficient(j,True)/C(2*j+1)*ha[j]*delta[j]/C(4) for j in range(nmax+5)]
    dd=[q[j+2].conj()-q[j].conj() for j in range(nmax+3)]
    pp=[aa[j]/dd[j] for j in range(nmax+3)]
    tt=[-(aa[j+2]+delta[j+2])/dd[j] for j in range(nmax+3)]
    ff=[(gg[j]-gg[j+2])/dd[j] for j in range(nmax+3)]
    return a,b,ja,ha,q,dd,pp,tt,ff

def run(nmax):
    a,b,ja,ha,q,dd,pp,tt,ff=coefficients(nmax)
    mat=[[C() for _ in range(nmax-1)] for _ in range(nmax-1)]
    rhs=[]
    rows=[]
    for n in range(2,nmax+1):
        i=n-2
        mat[i][i]=C(1)-tt[n-2]+pp[n]
        if n>=4: mat[i][i-2]=-pp[n-2]
        if n+2<=nmax: mat[i][i+2]=tt[n]
        rhs.append(ff[n-2]-ff[n])
        rows.append({'n':n,'p_previous':pp[n-2].output(),'t_previous':tt[n-2].output(),'p':pp[n].output(),'t':tt[n].output(),'row_abs_A_minus_I':format(pp[n-2].norm()+(pp[n]-tt[n-2]).norm()+tt[n].norm(),'.12E'),'forcing':rhs[-1].output()})
    xx=[C(),C()]+solve(mat,rhs)
    ee=[xx[n]/ha[n] for n in range(nmax+1)]
    cc=[]
    residual=[]
    for j in range(nmax+1):
        tail=sum((xx[l] for l in range(j+2,nmax+1,2)),C())
        cb=(-j*(j-1)*xx[j]+2*(2*j+1)*tail-AR.phase_coefficient(j,True)*ja[j])/ha[j].conj()
        cc.append(cb.conj())
        # Eliminated M at two radii; normalized to avoid q decay.
        left=sum(((q[l]-q[j].conj())*xx[l] for l in range(j+2,nmax+1,2)),C())
        right=D(j*(j-1))/D(2*(2*j+1))*(q[j]-q[j].conj())*xx[j]+AR.phase_coefficient(j,True)/C(2*j+1)*ha[j]*(q[j]-q[j].conj())/C(4)
        residual.append((left-right).norm()/q[j].norm())
    inverse_cols=[solve(mat,[C(int(i==j)) for i in range(nmax-1)]) for j in range(nmax-1)] if nmax<=40 else []
    norm_inv=max((sum((inverse_cols[j][i].norm() for j in range(nmax-1)),D(0)) for i in range(nmax-1)),default=D(0))
    return {'N':nmax,'alpha':str(a),'beta':str(b),'rows':rows,'x':[z.output() for z in xx],'e':[z.output() for z in ee],'c':[z.output() for z in cc],'finite_inverse_infinity_norm':str(norm_inv),'max_normalized_eliminated_residual':str(max(residual)),'residuals':[str(z) for z in residual],'min_abs_q_difference':str(min(z.norm() for z in dd))}

if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 32
    report=run(n)
    dest=BASE/f'logs/relay001/continuation_016_all_mode/normalized_N{n}.json'
    dest.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'N':n,'e2':report['e'][2],'inverse_norm':report['finite_inverse_infinity_norm'],'max_residual':report['max_normalized_eliminated_residual'],'selected_rows':[row for row in report['rows'] if row['n'] in (2,3,4,8,12,16,20,24,28,32,40,60)],'output':str(dest)},indent=2))
