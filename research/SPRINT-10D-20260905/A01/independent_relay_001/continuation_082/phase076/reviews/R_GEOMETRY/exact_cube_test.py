from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

# Exact finite Fourier algebra: Gaussian rational coefficients (real, imaginary).
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def scale(a,t): return (a[0]*t,a[1]*t)
def clean(a): return {m:c for m,c in a.items() if c!=(0,0)}
def plus(a,b):
    r=dict(a)
    for m,c in b.items(): r[m]=add(r.get(m,(Q(0),Q(0))),c)
    return clean(r)
def times(a,b):
    r={}
    for m,c in a.items():
        for n,d in b.items():
            p=tuple(x+y for x,y in zip(m,n))
            r[p]=add(r.get(p,(Q(0),Q(0))),mul(c,d))
    return clean(r)
def scalar(a,c): return clean({m:mul(v,c) for m,v in a.items()})
def trig(axis,n,cosine=False):
    r={}
    for sign in (-1,1):
        m=[0,0,0]; m[axis]=sign*n
        r[tuple(m)]=(Q(1,2),Q(0)) if cosine else (Q(0),Q(-sign,2))
    return r
s=[trig(j,1) for j in range(3)]
f=times(times(s[0],s[1]),s[2])
real=times(times(trig(0,2),s[1]),s[2])
imag=times(times(s[0],trig(1,2)),s[2])
u=plus(real,scalar(imag,(Q(0),Q(1))))
factored=scalar(times(f,plus(trig(0,1,True),scalar(trig(1,1,True),(Q(0),Q(1))))),(Q(2),Q(0)))
residual=clean({m:scale(c,Q(6-sum(t*t for t in m))) for m,c in u.items()})
assert u==factored
assert not residual
assert len(u)==16
result={
    'arithmetic':'fractions.Fraction over Gaussian rational coefficients',
    'fourier_mode_count':len(u),
    'all_squared_mode_frequencies':sorted(set(sum(t*t for t in m) for m in u)),
    'factorization_exact':u==factored,
    'helmholtz_residual_exactly_zero':not residual,
    'scope':'Auxiliary entire field only; no physical outgoing assertion',
    'coefficients':[{ 'mode':m,'real':str(c[0]),'imag':str(c[1])} for m,c in sorted(u.items())]
}
print(json.dumps(result,indent=2))
Path(__file__).with_name('exact_cube_output.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
