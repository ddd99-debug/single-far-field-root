import sympy as S
from pathlib import Path
x,y,B,k2=S.symbols('x y B k2', real=True)
z=x+S.I*y

def harm(d):
    w=S.expand(z**d)
    return S.expand(S.re(w)),S.expand(S.im(w))

def invlap(F,d):
    out=0; term=F
    for j in range(d//2+1):
        term=S.integrate(S.integrate(term,x),x)
        out += term
        term=-S.diff(term,y,2)
        if term==0: break
    return S.expand(out)

rows=[]
for q in (3,4,5,6):
    alpha=S.pi/q
    co,si=S.cos(alpha),S.sin(alpha)
    n=q
    W={n:harm(n)[1]}
    for r in range(1,q+1):
        d=n+r
        F=0
        for j in range(r-1):
            v=((-1)**j*(j+1)*B*x**j)+(k2 if j==0 else 0)
            F-=v*W[d-2-j]
        P=invlap(S.expand(F),d)
        p1=S.expand(P.subs({x:1,y:0}))
        p2=S.simplify(S.expand(P.subs({x:co,y:si})))
        C,H=harm(d)
        c=S.cos(d*alpha); s=S.sin(d*alpha)
        if r<q:
            W[d]=S.expand(P-p1*C+S.simplify((-p2+c*p1)/s)*H)
        else:
            R=S.factor(S.simplify(-p2+c*p1))
            rows.append(f'q={q}, n={n}: {R}')
            print(rows[-1],flush=True)
Path('computation/stage11r2b_circle_resonance_probe.out').write_text('\n'.join(rows)+'\n')
