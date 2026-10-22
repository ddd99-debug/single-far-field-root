"""Exact large-p degree audit of the correlated p+9 background; no roots."""
import json
from pathlib import Path
import sympy as s
root=Path(__file__).resolve().parent
raw=json.loads((root/'max2_round13_ninth_residual.json').read_text())
p=s.symbols('p', positive=True, integer=True)
kap,t,a1,a2,b=s.symbols('kap t a1 a2 b')
z=s.sqrt(3)/2
loc={'p':p,'kap':kap,'t':t,'a1':a1,'a2':a2,'sqrt':s.sqrt}
def lam(n):return -kap**2*b*(n+1)*(n+2)
def aa(n):return 3*kap*n*(n+7)/(16*(n+1)*(n+2)*(n+3))
def ss(n,e):
    return 3*a1*n*(5*n*n+30*n+37)/(e*z*(n+3)*(n+1)*(n+2))-kap*n*(3*t+kap**2*((b-1)*n*n+(18*b-6)*n+29*b+7))/(8*(n+3)*(n+1)*(n+2))
def ff(n,e):
    l=lam(n); a_2=e*a1-kap**3*z*b/8
    R=-kap*n*(3*n+5)*(a1+e*a_2/2)*l/(8*(n+1)*(n+2))
    R-=e*z*kap**2*n*l*(-6*t+2*kap**2*(n*n+6*n-7)-3*l*(n+7))/(128*(n+1)*(n+2)*(n+4)*(n+5))
    R+=3*kap*n*a1*(3*n+13)*l/(16*(n+4)*(n+5))
    return s.cancel(-8*(n+4)*(n+5)*R/(e*kap*z*(n+3)))
def leading(expr):
    numerator,denominator=s.fraction(s.cancel(expr))
    np,dp=s.Poly(numerator,p),s.Poly(denominator,p)
    degree=np.degree()-dp.degree()
    quotient,rem=s.div(np,dp)
    return {'degree':degree,'leading':str(s.factor(np.LC()/dp.LC())),
            'polynomial_part':str(s.factor(quotient.as_expr())),
            'expression':str(s.factor(expr))}
out={}
for e in [-1,1]:
    base=0
    for word,c in raw[str(e)]['9'].items():
        if set(word)<=set('LI'):
            exponent=0 if word=='I' else len(word)
            base+=s.sympify(c,locals=loc)*lam(p)**exponent
    base=s.cancel(base.subs(a2,e*a1-kap**3*z*b/8))
    normalized=s.cancel(-8*(p+7)*(p+8)*base/(kap*z*(p+6)))
    physical=s.cancel(normalized+(ss(p+3,e)-aa(p+3)*lam(p))*ff(p,e))
    transformed=s.cancel(normalized+aa(p+3)*6*kap**2*b*(p+6)*ff(p,e))
    out[str(e)]={'normalized_C':leading(normalized),'physical_reduced':leading(physical),'transformed_reduced':leading(transformed),'f_p':leading(ff(p,e))}
    for k,v in out[str(e)].items():print('eta',e,k,'degree',v['degree'],'leading',v['leading'],flush=True)
(root/'max2_round13_actual_background.json').write_text(json.dumps(out,indent=2))
