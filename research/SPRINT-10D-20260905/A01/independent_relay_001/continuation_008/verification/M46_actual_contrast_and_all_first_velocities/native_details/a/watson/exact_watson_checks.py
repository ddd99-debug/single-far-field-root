"""Exact finite counterchecks; the analytic proof, not this script, proves tails."""
from fractions import Fraction as Q
from math import factorial, comb
from pathlib import Path
import json, hashlib, sys

def rising(a, n):
    r = Q(1)
    for j in range(n): r *= a + j
    return r

def odd_df(l):
    r = 1
    for j in range(1, l+1): r *= 2*j-1
    return r

def clean(p): return {j: Q(a) for j, a in p.items() if a}
def add(p, q, c=Q(1)):
    r = dict(p)
    for j, a in q.items(): r[j] = r.get(j, Q(0)) + c*a
    return clean(r)
def shift(p, d): return {j+d: a for j, a in p.items()}
def deriv(p): return clean({j-1: j*a for j, a in p.items() if j})
def theta(p): return add(shift(p, 1), {j: Q(j,3)*a for j,a in p.items()})
def residual(p):
    return add(add(theta(theta(theta(p))), theta(p), -Q(1,4)), shift(p,3), -1)

checks = []
def check(name, actual, expected):
    ok = actual == expected
    checks.append({'name':name, 'passed':ok})
    if not ok: raise AssertionError((name, actual, expected))

# Independently construct Legendre polynomials by their three-term recurrence.
leg = [{0: Q(1)}, {1: Q(1)}]
for n in range(1,34):
    leg.append({j: a/Q(n+1) for j,a in add(
        {j: (2*n+1)*a for j,a in shift(leg[n],1).items()},leg[n-1],-n).items()})

for n in range(33):
    check(f'triplication_n{n}', factorial(3*n),
          3**(3*n)*factorial(n)*rising(Q(1,3),n)*rising(Q(2,3),n))
    # Whole polynomial, including every lower angular monomial.
    angular = {}
    for r in range(n//2+1):
        moment = rising(Q(1,2),r)/rising(Q(3),r)
        for q in range(r+1):
            degree = n-2*r+2*q
            value = Q(comb(n,2*r)*comb(r,q)*(-1)**(r-q))*moment
            angular[degree] = angular.get(degree,Q(0)) + value
    angular = clean({j: a*3*rising(Q(5),n)/factorial(n) for j,a in angular.items()})
    check(f'whole_shifted_angular_n{n}', angular, deriv(deriv(leg[n+2])))
    # Integral generating-function coefficient, not just leading angular power.
    r = n
    check(f'generating_moment_r{r}',
          rising(Q(5),2*r)*rising(Q(1,2),r)/(factorial(2*r)*rising(Q(3),r)),
          rising(Q(5,2),r)/factorial(r))
    if n >= 2:
        d = Q(n*(n-1),2*(2*n+1))
        p7 = Q(n*(n-1)*(2*n-1)*(n+1)*(n+2)*(n+3)*(n+4),48)
        p4 = Q(n*(n-1)*(2*n-1)*(2*n+3),2)
        check(f'H_polynomial_n{n}', d*(2*n-1)*rising(Q(5),n)/rising(Q(1,2),n),
              p7*rising(Q(1),n)/rising(Q(3,2),n))
        check(f'double_factorials_n{n}', odd_df(n-1)*odd_df(n)*odd_df(n+1),
              8**n*rising(Q(1,2),n)**2*rising(Q(3,2),n)/(2*n-1))
        check(f'principal_Taylor_n{n}',
              d*angular[n]/(odd_df(n-1)*odd_df(n)*odd_df(n+1)),
              p4/(4**n*factorial(n)*rising(Q(1,2),n)*rising(Q(3,2),n)))

# The formal equation is an independent arithmetic test of the integral result.
for p in range(-12,13):
    expected = clean({p+2:Q(p+1), p+1:Q(12*p*p+12*p-5,36),
                      p:Q(p*(4*p*p-9),108)})
    check(f'formal_ODE_power_p{p}',residual({p:Q(1)}),expected)

a1,a2,b1,b2=Q(1,3),Q(2,3),Q(1,6),Q(5,6)
linear=(1-a1)*b1+(1-a2)*b2
quadratic=(-b1*(b1+1)-b2*(b2+1)+b1*b2)/3
check('linear_beta_correction',linear,Q(7,18))
check('quadratic_beta_correction',quadratic,-Q(19,36))
check('total_beta_correction',linear+quadratic,-Q(5,36))
c1,c2=-Q(5,36),-Q(35,2592)
res = residual({-1:Q(1),-2:c1,-3:c2})
check('formal_first_remainder_order', all(j<=-2 for j in res), True)

f={-1:Q(1),-2:c1}
for m in range(13):
    check(f'theta_F_leading_m{m}', f.get(m-1,Q(0)), Q(1))
    check(f'theta_F_first_m{m}', f.get(m-2,Q(0)), c1+Q(m*(m-3),6))
    f=theta(f)

kernel={3:Q(1),2:Q(19,36)}
ordinary=dict(kernel)
for m in range(13):
    check(f'theta_K_first_m{m}',kernel.get(m+2,Q(0)),Q(19,36)+Q(m*(m+5),6))
    check(f'ordinary_K_first_m{m}',ordinary.get(m+2,Q(0)),Q(19,36)+Q(m*(4-m),3))
    kernel=theta(kernel)
    ordinary=add(theta(ordinary),ordinary,-m)
check('P_Q_over_P_W_first', (c1+Q(2,3)-1)-(c1+Q(2,3)), Q(-1))
check('K_scaling_sigma_power', Q(2)+Q(3,3), Q(3))
check('angular_endpoint_total',Q(5,2)+Q(1,6)+Q(5,6)+Q(1,2),Q(4))
check('angular_relative_error_power', -6+4-3,-5)

payload={'status':'PASS', 'check_count':len(checks), 'checks':checks,
         'scope':'Finite exact algebra only; no numerical/asymptotic/tail certificate.',
         'python':sys.version, 'executable':sys.executable,
         'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
         'beta_first_correction':str(linear+quadratic),
         'F_second_formal_coefficient':str(c2),
         'K_first_correction':'19/36'}
out=Path(__file__).with_name('exact_watson_checks.json')
out.write_text(json.dumps(payload,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in payload.items() if k!='checks'},ensure_ascii=False))

