"""R2: small exact algebra checks, standard-library only; no PDE solve.

Run with the user-specified Python executable, argument this file.
No input file is executed. All coefficients below are integers or Fractions.
"""
from fractions import Fraction as F
import json

class P:
    """Sparse Q[i][x,y,z], with i^2=-1; exponents may be integers."""
    def __init__(self, terms=None):
        self.d = {k: F(v) for k, v in (terms or {}).items() if v}
    @staticmethod
    def c(v):
        return P({(0, 0, 0, 0): v})
    @staticmethod
    def var(n):
        key = [0, 0, 0, 0]
        key[n] = 1
        return P({tuple(key): 1})
    def __add__(self, other):
        other = other if isinstance(other, P) else P.c(other)
        d = dict(self.d)
        for k, v in other.d.items():
            d[k] = d.get(k, F(0)) + v
        return P(d)
    __radd__ = __add__
    def __neg__(self):
        return P({k: -v for k, v in self.d.items()})
    def __sub__(self, other):
        return self + (-other if isinstance(other, P) else -P.c(other))
    def __rsub__(self, other):
        return -self + other
    def __mul__(self, other):
        other = other if isinstance(other, P) else P.c(other)
        d = {}
        for k, v in self.d.items():
            for l, w in other.d.items():
                key = tuple(k[t] + l[t] for t in range(3))
                im = k[3] + l[3]
                key += (im % 2,)
                d[key] = d.get(key, F(0)) + (-1 if im >= 2 else 1)*v*w
        return P(d)
    __rmul__ = __mul__
    def __pow__(self, n):
        r = P.c(1)
        for _ in range(n):
            r = r*self
        return r

checks = {}
def zero(name, p):
    checks[name] = not p.d
    assert not p.d, (name, p.d)

j, u, v, I = (P.var(t) for t in range(4))
q = j*(j+1)
qp = 1-(2*j+3)*(j+1)*u**2+I*(2*j+3)*v*u
qm = 1-j*(2*j-1)*u**2-I*(2*j-1)*v*u
d2 = 1+4*I*v*u+((4*q-3)*v**2-(4*q+3))*u**2+I*(4*q-3)*v*u**3+q*(4*q-3)*u**4
n2 = 1+I*v*u+q*(v**2-F(5,2))*u**2+I*q*v*u**3+q**2*u**4
zero('two_step_denominator', qp*qm-d2)
weight_den = 2*(2*j+1)*(2*j-1)*(2*j+3)
weighted_num = (3*j*(j-1)*(2*j+3)*qp
                +2*q*(2*j+1)*qp*qm
                +3*(j+1)*(j+2)*(2*j-1)*qm)
zero('Gaunt_E2_rational_identity', weight_den*n2-weighted_num)

# x now denotes lambda, y=u, z=eta, with q=2 lambda/u.
lam, u, eta = j, u, v
q = 2*lam*P({(0,-1,0,0): 1})
v0 = 1-lam*u+eta*u**2
d1 = v0**2+I*v0*u+q*u**2
d2 = 1+4*I*v0*u+((4*q-3)*v0**2-(4*q+3))*u**2+I*(4*q-3)*v0*u**3+q*(4*q-3)*u**4
n2 = 1+I*v0*u+q*(v0**2-F(5,2))*u**2+I*q*v0*u**3+q**2*u**4
p1, p2 = 1+I*u, 1+3*I*u-3*u**2
den = p2*d2*p1*d1
num = n2*p1*d1-3*v0*p2*d2+2*den
coefficient = -12+9*I*lam+3*lam**2+3*eta
defect = num-coefficient*u**2*den
checks['rational_Taylor_order_at_least_three'] = all(k[1] >= 3 for k in defect.d)
assert checks['rational_Taylor_order_at_least_three']

# Exact numerator of the physical K anchor, allowing a,b independent here.
a,b = P.var(0), P.var(1)
Qa,Qb = a*a+3*I*a-3, b*b+3*I*b-3
anchor_num = 2*I*(a+b)*(a*b-6)-3*(a*a+b*b)-11*a*b+12
zero('sphere_anchor_numerator', Qa*Qb-(a*b+3)*(a+I)*(b+I)-anchor_num)

# Independent ordered-word expansion of the complete Taylor recurrence.
# Coefficients are Q[i], words in f,S,L; L=-Delta (C convention).
def nc(word='', h=0, im=0, coeff=1):
    return {(word,h,im%2): F(coeff)*(-1 if im%4 >= 2 else 1)}
def plus(*es):
    d = {}
    for e in es:
        for k,val in e.items():
            d[k] = d.get(k,F(0))+val
    return {k:val for k,val in d.items() if val}
def times(*es):
    d = nc()
    for e in es:
        r = {}
        for (w,h,im),val in d.items():
            for (w2,h2,im2),val2 in e.items():
                k = (w+w2,h+h2,(im+im2)%2)
                r[k] = r.get(k,F(0)) + val*val2*(-1 if im+im2 >= 2 else 1)
        d = {k:val for k,val in r.items() if val}
    return d
def scale(c,e):
    return {k:F(c)*val for k,val in e.items() if c*val}
f,S,L,h,imag = nc('f'),nc('S'),nc('L'),nc(h=1),nc(im=1)
T = plus(imag,scale(-1,h),S)
D2 = plus(scale(-2,times(h,T)),nc(coeff=-1),times(h,h,L))
U3 = plus(nc(coeff=-1),scale(6,times(h,h)),times(h,h,L))
b1 = scale(-1,f)
b2 = plus(times(f,T,f),times(h,f,f))
six_b3 = plus(scale(-6,times(f,T,b2)),scale(-3,times(f,f,D2,b1)),scale(-1,times(f,f,f,U3)))
expected = plus(scale(4,times(f,f,f)),scale(-6,times(imag,f,f,S,f)),
                scale(-6,times(imag,f,S,f,f)),scale(-6,times(f,S,f,S,f)),
                scale(3,times(h,h,f,f,L,f)),scale(-1,times(h,h,f,f,f,L)))
checks['noncommuting_complete_cubic'] = not plus(six_b3,scale(-1,expected))
assert checks['noncommuting_complete_cubic']

# Exact rational bounds on the displayed complex disk, with triangle inequalities.
r = F(1,10000)
vabs = 1+36*r+684*r*r
vm1 = 36*r+684*r*r
v2m1 = vm1*(vabs+1)
D1dev = v2m1+vabs*r+72*r
D2dev = 4*vabs*r+288*v2m1*r+3*(vabs*vabs+1)*r*r+288*vabs*r*r+3*vabs*r**3+20736*r*r+216*r**3
Nabs = 1+vabs*r+72*(vabs*vabs+F(5,2))*r+72*vabs*r*r+5184*r*r
checks['Cauchy_disk_D1'] = D1dev < F(15,1000)
checks['Cauchy_disk_D2'] = D2dev < F(1,1000)
checks['Cauchy_disk_N'] = Nabs < F(103,100)

# Finite-radius comparisons require no evaluation of the enormous frozen integer.
c = F(157985,4)
CQ = [60*234**2+1500000+800*38+450, 30*c+120*234*c+800*468+30*17532, 60*c*c]
checks['CQ_exact_coefficients'] = CQ == [F(4816210),F(2222279895,2),F(374388903375,4)]
checks['CQ_coefficient_sum_lt_2e11'] = sum(CQ) < 200000000000
checks['CQ_CB_ratio'] = 3888*2**36 > 20000000000000
checks['frozen_a_gt_1e50'] = 497664*8**108 > 10**50*3**108
checks['R_lt_1e27'] = 110000*c*3**36 < 10**27
checks['E_row_defect_lt_one'] = F(10**27+77*4*10**11,10**50)+F(5992,10**25) < 1
checks['cubic_lt_1e_minus_8'] = 2560000*10**8 < 497664*3*2**28
checks['quartic_plus_correction_lt_one_third'] = F(1,10**8)+F(51,56*3) < F(1,3)
checks['quadratic_plus_high_remainder_lt_one'] = F(1,800*3)+F(1,3) < 1
assert all(checks.values()), checks

print(json.dumps({'arithmetic':'exact integer and Fraction; sparse symbolic and ordered-word identities',
                  'checks':checks, 'check_count':len(checks),
                  'Cauchy_majorants':{'D1_minus_one':str(D1dev),'D2_minus_one':str(D2dev),'N':str(Nabs)},
                  'six_times_cubic':[{'word':k[0]+'Q','a_inverse_power':k[1],'i_power':k[2],'coefficient':str(val)} for k,val in sorted(six_b3.items())],
                  'PDE_or_geometric_scan':False},indent=2))
