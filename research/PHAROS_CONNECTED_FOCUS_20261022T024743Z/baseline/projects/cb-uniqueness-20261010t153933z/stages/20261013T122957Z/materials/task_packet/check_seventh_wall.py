"""Finite sign checks, not a proof of the full n+6 obstruction."""
import json
from pathlib import Path
import sympy as s

def main():
    X, Y, t, u1, u2 = s.symbols('X Y t u1 u2', real=True)
    rows = []
    for n in (2, 4, 6, 8):
        H = s.im(s.expand((X+s.I*Y)**n)).expand()
        a = s.expand(H.subs({X:t, Y:u1*t**7})).coeff(t,n+6)
        b = s.expand(H.subs({X:-u2*t**7, Y:t})).coeff(t,n+6)
        sig = (-1)**((n+6)//2)
        residual = s.expand((n+6)*(a-sig*b))
        expected = n*(n+6)*(u1+u2)
        assert s.expand(residual-expected)==0
        rows.append({'n':n, 'raw_seventh_wall_contribution':str(residual), 'passed':True})
    n=s.symbols('n', positive=True, integer=True)
    assert s.cancel(n*(n+6)/((n+4)*(n+6)/(n+5))-n*(n+5)/(n+4))==0
    out={'scope':'Only seventh-wall sign and normalization; no lower-state row or new theorem verified.',
         'finite_checks':rows,'symbolic_normalization_difference':'0'}
    path=Path(__file__).with_name('seventh_wall_checks.json')
    path.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(path.read_text(encoding='utf-8'))
if __name__=='__main__':
    main()
