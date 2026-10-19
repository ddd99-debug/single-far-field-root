"""Exact symbolic check of original-plane annihilator boundary jets.

Run from the workspace root. No numerical sampling, source fitting, or physics
certificate. The only formal geometric relation is a**2+b**2=1.
"""
import sympy as sp

s, r, k = sp.symbols('s r k', real=True)
a, b, c, q = [sp.Function(n)(s) for n in ('a', 'b', 'c', 'q')]
U = r*q-r**2*c*q/2+r**3*((2*c**2-k**2)*q-sp.diff(q,s,2))/6

def T(f):
    return a*sp.diff(f,r)+b/(1+c*r)*sp.diff(f,s)-sp.I*k*f

rules = {sp.diff(a,s):c*b, sp.diff(b,s):-c*a}
v = T(U)
w = T(v)
g1 = (a*q)
h1 = b*sp.diff(q,s)-c*a*q-sp.I*k*q
g2 = 2*a*b*sp.diff(q,s)+(c*(b**2-a**2)-2*sp.I*k*a)*q
h2 = ((b**2-a**2)*sp.diff(q,s,2)
      +(-6*a*b*c-2*sp.I*k*b)*sp.diff(q,s)
      +(2*c**2*(a**2-b**2)-k**2*(a**2+1)
        -2*a*b*sp.diff(c,s)+2*sp.I*k*c*a)*q)

aa, bb = sp.symbols('aa bb')
def reduced(expr):
    expr=sp.expand(expr.subs(r,0).subs(rules).subs({a:aa,b:bb}))
    return sp.simplify(sp.rem(expr,aa**2+bb**2-1,aa))

checks = {
    'first_trace': reduced(v-g1),
    'first_normal_trace': reduced(sp.diff(v,r)-h1),
    'second_trace': reduced(w-g2),
    'second_normal_trace': reduced(sp.diff(w,r)-h2),
}
for name, residual in checks.items():
    print(f'{name}: {residual}')
assert all(v == 0 for v in checks.values())
print('PASS: exact formal boundary jets only; no N2/M or numerical certification.')
