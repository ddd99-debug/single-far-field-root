"""Exact hostile test for the spectral-only arrow; no numerical certificate."""
import json
import sympy as s

a,b,delta=s.symbols('a b delta',positive=True,real=True)
j0=lambda r:s.sin(r)/r
y0=lambda r:-s.cos(r)/r
j1=lambda r:(s.sin(r)-r*s.cos(r))/r**2
y1=lambda r:(-s.cos(r)-r*s.sin(r))/r**2
D0=s.trigsimp(a*b*(j0(b)*y0(a)-j0(a)*y0(b)))
D1=s.trigsimp(a*a*b*b*(j1(b)*y1(a)-j1(a)*y1(b)))
target0=-s.sin(b-a)
target1=(b-a)*s.cos(b-a)-(1+a*b)*s.sin(b-a)
assert s.trigsimp(D0-target0)==0
assert s.trigsimp(D1-target1)==0
dd=5*s.pi/4
aa=(-dd+s.sqrt(dd**2+4*dd-4))/2
bb=aa+dd
assert s.simplify(1+aa*bb-dd)==0
det1=s.simplify(target1.subs({a:aa,b:bb}))
det0=s.simplify(target0.subs({a:aa,b:bb}))
assert det1==0
assert det0==s.sqrt(2)/2
phase_increment=s.simplify(s.exp(-2*s.I*dd))
assert phase_increment==-s.I
coefficient_factor=s.simplify((phase_increment-1)/2)
assert s.simplify(s.Abs(coefficient_factor)**2)==s.Rational(1,2)
wronskian0=s.simplify(j0(b)*s.diff(y0(b),b)-s.diff(j0(b),b)*y0(b))
assert wronskian0==1/b**2
result={
 'scope':'Exact spectral-only bridge countertest; NOT a same-data counterpair.',
 'delta':str(dd),'a':str(aa),'b':str(bb),
 'scaled_l0_shell_determinant':str(det0),
 'scaled_l1_shell_determinant':str(det1),
 'l1_real_eigenspace_dimension_at_least':3,
 'l0_outgoing_coefficient_difference':'exp(-2*I*a)*('+str(coefficient_factor)+')',
 'l0_coefficient_difference_squared_modulus':'1/2',
 'j0_y0_wronskian':str(wronskian0),
 'status':'All symbolic assertions passed'
}
print(json.dumps(result,indent=2))
