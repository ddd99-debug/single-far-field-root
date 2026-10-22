"""Exact degree audit of ALL five Fourier shifts in the p+6,p reduced row.

Written from the right-remainder identities, not from on-kernel evaluation.
Run only through pharos compute DEFAULT; output stays in computation/.
"""
import json
from pathlib import Path
import sympy as s
root=Path(__file__).resolve().parent
raw=json.loads((root/'max2_round13_ninth_residual.json').read_text())
p=s.symbols('p',positive=True,integer=True)
kap,t,a1,a2,b,eps,r,ell=s.symbols('kap t a1 a2 b eps r ell')
x=s.symbols('x',nonzero=True)
zeta=s.sqrt(3)/2
loc=dict(p=p,kap=kap,t=t,a1=a1,a2=a2,sqrt=s.sqrt)
def lam(u):return -kap**2*b*(u+1)*(u+2)
def ca(u,e):return 2*u*(u+4)/(kap*e*zeta*(u+3))
def ga(u,e):return 4*ca(u,e)/(u+1)
def aa(u):return 3*kap*u*(u+7)/(16*(u+1)*(u+2)*(u+3))
def ss(u,e):
    return (3*a1*u*(5*u*u+30*u+37)/(e*zeta*(u+3)*(u+1)*(u+2))
            -kap*u*(3*t+kap**2*((b-1)*u*u+(18*b-6)*u+29*b+7))
            /(8*(u+3)*(u+1)*(u+2)))
def ds(v):return s.I*r*x*s.diff(v,x)
def info(v):
    v=s.cancel(v)
    if v==0:return {'degree':None,'leading':'0','expression':'0'}
    nu,de=s.fraction(v)
    np,dp=s.Poly(nu,p),s.Poly(de,p)
    return {'degree':np.degree()-dp.degree(),'leading':str(s.factor(np.LC()/dp.LC())),
            'expression':str(s.factor(v))}
g=eps*(x+x**-1)/2
gp,gpp,g3,g4=ds(g),ds(ds(g)),ds(ds(ds(g))),ds(ds(ds(ds(g))))
lp=lam(p)
nu=lp/kap**2-s.Rational(1,4)
rem={
  'G':g,
  'LG':lp*g+kap**2*gpp+2*kap**2*gp*s.I*ell,
  'GL':lp*g,
  'GLL':lp**2*g,
  'LGL':lp**2*g+lp*kap**2*gpp+2*lp*kap**2*gp*s.I*ell,
  'LLG':lp**2*g+(6*lp*kap**2-kap**4)*gpp+kap**4*g4
         +(4*lp*kap**2*gp+4*kap**4*g3)*s.I*ell,
}
out={}
for e in [-1,1]:
    nrem=0
    for word,co in raw[str(e)]['9'].items():
        cv=s.sympify(co,locals=loc).subs(a2,e*a1-kap**3*zeta*b/8)
        val=(1 if word=='I' else lp**len(word)) if set(word)<=set('LI') else rem[word]
        nrem+=cv*val
    h0=lp*ss(p,e)+ca(p,e)*kap**2*gpp-ga(p,e)*(t+lp)*g
    h1=2*ca(p,e)*kap**2*gp
    fac=ss(p+3,e)-aa(p+3)*lp-ga(p+3,e)*g
    sh0=fac*h0-aa(p+3)*kap**2*(ds(ds(h0))+2*nu*ds(h1))
    sh1=fac*h1-aa(p+3)*kap**2*(2*ds(h0)+ds(ds(h1)))
    expr=s.expand(-8*(p+7)*(p+8)*nrem/(kap*zeta*(p+6))+sh0+s.I*ell*sh1)
    # Normalize the Laurent polynomial before coefficient extraction:
    # expand() alone can leave x in a factored rational denominator.
    laurent=s.Poly(s.cancel(expr*x**2),x)
    assert laurent.degree()<=4
    data={}
    for h in range(-2,3):
        co=s.cancel(laurent.nth(h+2))
        ce=s.Poly(co,ell)
        assert ce.degree()<=1 or co==0
        split={}
        for u in [0,1]:
            v=ce.nth(u)
            split[str(u)]={'general':info(v),'a1_zero':info(v.subs(a1,0))}
        data[str(h)]=split
        print('eta',e,'shift',h,[(u,split[str(u)]['general']['degree'],
            split[str(u)]['a1_zero']['degree']) for u in [0,1]],flush=True)
    out[str(e)]=data
(root/'max2_round14_complete_cosine_row_v2.json').write_text(json.dumps(out,indent=2))
