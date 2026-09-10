"""Independent finite evaluation of the two forms of the actual commutator.
This checks signs/normalizations numerically; it does not certify QTAIL.
"""
import sys
sys.dont_write_bytecode=True
import json
from pathlib import Path
import quadratic_base as q
D,C=q.D,q.C
q.getcontext().prec=400
N=120
a,b=q.root('4.5'),q.root('7.7')
e,c,x=q.first(N,a,b)
def L(z,n):
    return -n*(n-1)*z[n]+2*(2*n+1)*sum(z[n+2::2],C())
reports=[]
for r in (a,b):
    j,y,h,dj,dh=q.bessel(r,N)
    lam=[dh[n]/h[n] for n in range(N+1)]
    X=[e[n]*h[n] for n in range(N+1)]
    Xp=[e[n]*dh[n] for n in range(N+1)]
    direct=[]; comm=[]
    for n in range(N+1):
        uprime=(2*n+1)*q.phase(n)*dj[n]+c[n]*dh[n]
        direct.append(L(Xp,n)-uprime.conj())
        term=-n*(n-1)*(lam[n]-lam[n].conj())*X[n]
        term+=2*(2*n+1)*sum(((lam[l]-lam[n].conj())*X[l] for l in range(n+2,N+1,2)),C())
        term-=C(0,1)*(2*n+1)*q.phase(n).conj()/(r*r*h[n].conj())
        comm.append(term)
    selected=[]
    for n in (20,40,60,80,100):
        if r==a:
            lead=2*(b*b/a)**2/(a*n)*X[n]
        else:
            df=D(1)
            for z in range(2*n-3,0,-2): df*=z
            lead=-q.phase(n).conj()*b**(n-1)/df
        selected.append({'n':n,'B_over_asymptotic':(comm[n]/lead).out()})
    reports.append({'radius':str(r),
        'max_absolute_direct_minus_commutator':str(max((v-w).mag() for v,w in zip(direct,comm))),
        'selected':selected})
result={'status':'ROUNDED_FINITE_SIGN_AND_ASYMPTOTIC_CHECK','N':N,'reports':reports,
    'scope':'Outer discrepancy includes finite wall mismatch. No actual-source infinite lower bound.'}
dest=Path(__file__).resolve().parents[3]/'logs/relay001/continuation_016_tail_attack/commutator_N120.json'
if dest.exists(): raise FileExistsError(dest)
dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
