"""Independent n=2 polynomial PDE/wall audit, including the zero mode.

No physical searches. Computational evidence, not a written proof.
"""
import json
from pathlib import Path
import sympy as sp

X,Y,t,k=sp.symbols('X Y t k',real=True)
names=['A','Z','a','b','c','d1','e','g','d2','x','y']
j={name:tuple(sp.Symbol(name+'_'+str(r),real=True) for r in range(5))
   for name in names}
def ds(expr):
    return sp.expand(sum(sp.diff(expr,vals[r])*vals[r+1]
                         for vals in j.values() for r in range(4)))
A,Z,a,b,c,d1,e,g,d2,x,y=[j[name][0] for name in names]
K=x*x+y*y
V0=k*k+K/4
rho=x*X+y*Y
beta=ds(rho)
beta2=ds(beta)
def op0(W):return ds(ds(W))+V0*W
def op1(W):return 2*rho*ds(ds(W))+2*beta*ds(W)+(K*rho+beta2)*W/2
def op2(W):return 3*rho*rho*ds(ds(W))+6*rho*beta*ds(W)+(3*K*rho*rho/4+3*rho*beta2/2+5*beta*beta/4)*W
def C(r):return sp.expand_complex((X+sp.I*Y)**r).as_real_imag()[0].expand()
def H(r):return sp.expand_complex((X+sp.I*Y)**r).as_real_imag()[1].expand()
def ray(W,which):return sp.expand(W.subs({X:1 if which==1 else 0,Y:0 if which==1 else 1}))
f1=a*t*t+b*t**3+c*t**4+d1*t**5
f2=e*t*t-b*t**3+g*t**4+d2*t**5
def shift(W,r,which):
    total=sp.S.Zero
    for (i,h),v in sp.Poly(W,X,Y).terms():
        if which==1 and i+2*h<=r:
            total+=v*sp.expand(f1**h).coeff(t,r-i)
        if which==2 and 2*i+h<=r:
            total+=v*(-1)**i*sp.expand(f2**i).coeff(t,r-h)
    return sp.expand(total)
def right_inverse(G):
    out=sp.S.Zero
    for q in range(sp.Poly(G,Y).degree()//2+1):
        row=sp.diff(G,Y,2*q)
        for _ in range(2*q+2):row=sp.integrate(row,X)
        out+=(-1)**q*row
    return sp.expand(out)
n=2
sections={n:A*H(n)}
results=[]
for r in range(n+1,n+5):
    source=sp.S.Zero
    for offset,op in [(2,op0),(3,op1),(4,op2)]:
        source-=op(sections.get(r-offset,sp.S.Zero))
    source=sp.expand(source)
    particular=sp.S.Zero if source==0 else right_inverse(source)
    assert sp.expand(sp.diff(particular,X,2)+sp.diff(particular,Y,2)-source)==0
    S1=sum(shift(W,r,1) for W in sections.values())
    S2=sum(shift(W,r,2) for W in sections.values())
    cosine=-S1-ray(particular,1)
    if r%2:
        sine=(-S2-ray(particular,2))/((-1)**((r-1)//2))
        sections[r]=sp.expand(particular+cosine*C(r)+sine*H(r))
    else:
        sigma=(-1)**(r//2)
        raw=sp.expand(r*(S1-sigma*S2+ray(particular,1)-sigma*ray(particular,2)))
        if r==n+2:
            assert raw==0,raw
            sections[r]=sp.expand(particular+cosine*C(r)+Z*H(r))
            results.append({'degree':r,'raw':'0','arbitrary_Z':'retained'})
        else:
            Cg=-2*a*e-b-a*x+e*y+x*y/2
            Dg=2*ds(a*e)+ds(b)+x*ds(a)-y*ds(e)
            Bg=d1-d2+2*(a*g+e*c)-(2*a*e+3*b)*(a*a+e*e)-ds(a)*ds(e)
            Vg=K*Cg/4-(2*a*e+b)*k*k+(-a*ds(ds(x))+e*ds(ds(y)))/4
            Vg+=(x*ds(ds(y))+y*ds(ds(x)))/8+5*ds(x)*ds(y)/24
            target=Cg*ds(ds(A))+(ds(Cg)+(n+2)*Dg)*ds(A)
            target+=((n+1)*(n+3)*Bg+(n+1)*ds(Dg)/2+Vg)*A
            check=sp.expand(raw-sp.Rational(n*(n+4),(n+1)*(n+3))*target)
            assert check==0,check
            assert not any(raw.has(zz) for zz in j['Z'])
            results.append({'degree':r,'difference':'0','Z_and_all_derivatives':'absent',
                            'method':'monomial Laplacian inverse plus BOTH exact wall substitutions'})
result={'status':'PASS','n':n,'rows':results,'warning':'Evidence only; manuscript carries the all-n proof.'}
text=json.dumps(result,indent=2)+'\n'
Path(__file__).with_suffix('.json').write_text(text)
print(text,end='')
