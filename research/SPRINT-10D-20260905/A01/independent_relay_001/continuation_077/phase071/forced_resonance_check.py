import json
import sympy as s
X,Y,t,K,kappa,B=s.symbols('X Y t K kappa B', real=True)
m=s.symbols('m', integer=True)
H=lambda n:s.expand((X+s.I*Y)**n).as_real_imag()[1]
r2=X*X+Y*Y
Lm=kappa**2*(s.Rational(1,4)-m*m)
D=-7*kappa**3*s.sqrt(3)/256
V6=B*H(6)
V7=s.sqrt(3)*H(7)
V8=-(K+Lm)*B*r2*H(6)/28
W9=-(K+Lm)*s.sqrt(3)*r2*H(7)/32-kappa*Lm*B*(r2*H(7)/32+r2**2*H(5)/56)
lap=lambda f:s.diff(f,X,2)+s.diff(f,Y,2)
ray=lambda f:s.simplify(f.subs({X:t/2,Y:s.sqrt(3)*t/2}))
checks={'V8_pde':s.simplify(lap(V8)+(K+Lm)*V6),'V9_pde':s.simplify(lap(W9)+(K+Lm)*V7+2*kappa*Lm*X*V6),'V7_ray':s.simplify(ray(V7)-3*t**7/2)}
T9=-3*(K-35*kappa**2/4)/32
equation=s.simplify(ray(W9)/t**9+6*D*B-T9)
solution=s.solve(equation,B)[0]
claimed=7*(K+kappa**2*(m*m-s.Rational(71,4)))/(kappa**3*s.sqrt(3)*(s.Rational(99,4)-m*m))
checks['B_formula']=s.simplify(solution-claimed)
assert all(v==0 for v in checks.values())
print(json.dumps({'status':'EXACT_SYMBOLIC_FINITE_IDENTITIES_ONLY','checks':{k:str(v) for k,v in checks.items()},'B_formula':str(s.factor(solution)),'m2':str(s.factor(solution.subs(m,2))),'m4':str(s.factor(solution.subs(m,4))),'physical_scope':'No convergent local solution or actual unit-plane correction certified'},indent=2))
