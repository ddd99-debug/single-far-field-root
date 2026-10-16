"""Exact formal Taylor check; not a numerical or physical counterexample search."""
import sympy as s
x,y,k,a,z=s.symbols('x y k a z', real=True)

def transform(poly, degree):
    ans=0
    for (m,),coef in s.Poly(poly,z).terms():
        for n in range((degree-m)//2+1):
            ans += coef*(-k*k/s.Integer(4))**n*s.factorial(m)/(
                s.factorial(n)*s.factorial(m+n))*(x-s.I*y)**n*(x+s.I*y)**(m+n)
    return s.expand(s.im(s.expand(ans)))

f=z*z+a*z**3
u=transform(f,10)
v=transform(s.expand(f*f),10)
c2,c3,c4,c5,c6=s.symbols('c2:7',real=True)
curve=c2*y**2+c3*y**3+c4*y**4+c5*y**5+c6*y**6
sub=s.series(u.subs(x,curve),y,0,9).removeO().expand()
sol={}
for degree,coeff in zip(range(3,8),[c2,c3,c4,c5,c6]):
    sol[coeff]=s.solve(sub.coeff(y,degree).subs(sol),coeff)[0]
print('curve_coefficients =',sol)
v_on=s.series(v.subs(x,curve.subs(sol)),y,0,9).removeO().expand()
print('v_on_u_zero_arc_through_order_8 =',s.factor(v_on))
print('coefficient_y7 =',s.factor(v_on.coeff(y,7)))
print('L_u_coefficients_total_degree_le_8 =',s.Poly(s.expand(s.diff(u,x,2)+s.diff(u,y,2)+k*k*u),x,y).terms())
