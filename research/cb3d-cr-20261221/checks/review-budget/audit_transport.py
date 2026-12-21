"""Symbolic checks of the arbitrary-grade identities, exponents and nonzero pivots."""
import sympy as S
m,h=S.symbols("m h")
q=S.Rational
def equal(v,t):
    assert S.cancel(v-t)==0,(v,t)
p=-1/(4*(m-1)); n=-1/(2*(m-2)); h3=m/(4*(m-2)*(m-1))
equal(-p+n+h3,0)
equal((m+1)*p+(m-1)*n-(m-3)*h3,-m/(m-1))
ep=(-2*p+1/(m-1))/((m-5)**2-(m+1)**2)
en=(-2*n+1/(m-1))/((m-5)**2-(m-1)**2)
e3=(-2*h3)/((m-5)**2-(m-3)**2)
a=2*(2*(m-2)*ep+4*en-2*(m-4)*e3)
b=q(1,3)*m/(m-1)+q(2,3)*m/(2*(m-1))
equal(a,-m/((m-3)*(m-1)))
equal(b,2*m/(3*(m-1)))
equal(4*(m-4)/6+6+b/a,q(16,3))
print('L2-L3',S.factor(a),S.factor(b),S.factor(4*(m-4)/6+6+b/a))
equal(6*q(1,24)-q(1,18),q(7,36))
equal(-20*60*q(1,8)+20*20*q(7,48)-120*q(5,2)-120*q(1,6),-q(1235,3))
H=q(8,3)
Y=-2*(H+1+q(2,3))/(H+1-q(2,3))
equal(Y+1,-q(17,9))
equal(-(4*H+2)*(Y+1)-2*(H+3)+q(2,3),q(358,27))
print('H.9, J.17 and M.6 factors',q(7,36),-q(1235,3),q(358,27))
# scaled M2 relative second sign after projection
equal(m/(2*(m-1))-m/6, m*(4-m)/(6*(m-1)))
equal(2*m*(m-4)/(6*(m-1)),8*(m-4)*m/(2*12*(m-1)))
