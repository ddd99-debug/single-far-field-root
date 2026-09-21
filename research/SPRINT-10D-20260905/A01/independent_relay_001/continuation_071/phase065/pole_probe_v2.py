from pathlib import Path
import json,math,cmath
P=Path(__file__).resolve().parent
f=lambda x:(1+2*x*x)*math.sin(x)-x*math.cos(x)
lo,hi=3.28,3.29
for _ in range(45):
    m=(lo+hi)/2
    if f(m)>0:lo=m
    else:hi=m
k=(lo+hi)/2
def js(l,x):
    d=math.prod(range(1,2*l+2,2)); term=1.; s=1.
    for n in range(1,80):
        term*= -x*x/(2*n*(2*l+2*n+1));s+=term
    return x**l/d*s
def sh(x,N):
    a=[-1j/x,-1/x-1j/x**2]
    for l in range(1,N):a.append((2*l+1)/x*a[-1]-a[-2])
    return a
rows=[]
for N in (20,30,40):
    a=sh(k,N+1);b=sh(2*k,N+1);row={'N':N}
    for mu in (1,-1):
        T=cmath.exp(2j*k*mu);D=1j*k*mu*T
        for l in range(N+1):
            c=(2*l+1)*1j**l*mu**l*js(l,k)*cmath.exp(1j*k)/a[l]
            T-=c*b[l];D-=c*(l/2*b[l]-k*b[l+1])
        q=(T.conjugate()*(D+T/2)).real
        row[str(mu)]={'T':[T.real,T.imag],'D':[D.real,D.imag],'q':q}
    row['q_difference']=row['1']['q']-row['-1']['q'];rows.append(row)
out={'status':'binary64 diagnostic only, not certificate','kappa':k,'rows':rows}
(P/'pole_probe_v2.json').write_bytes(json.dumps(out,indent=2).encode('utf8'));print(json.dumps(out))
