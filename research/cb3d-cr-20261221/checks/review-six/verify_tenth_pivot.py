"""Formal one-dimensional adjoint calculation for H.8 through J.17."""
from sympy import symbols, Function, diff, sin, cos, cot, Rational as R, simplify, expand, series
x,a,b=symbols('x a b')
D=Function('D')(x)
u=cos(x)
w=diff(u,x)
def L0(t):return diff(t,x,2)+t/4
def H(c):return L0(L0(c*D))/24-L0(D*L0(c))/18+D*L0(L0(c))/48
im=expand(H(u)-u*H(R(1)))
print('H.8 transverse part:', im)
assert simplify(im.coeff(D.diff(x,3))-w/6)==0
assert simplify(im.coeff(D.diff(x,2))-R(7,36)*w.diff(x))==0
def L(f):return diff(f,x,4)+diff(f,x,2)
F=Function('F')(x)
comm=expand(L(u*F)-u*L(F))
print('commutator:',comm)
assert simplify(comm-4*w*F.diff(x,3)-6*w.diff(x)*F.diff(x,2)+2*w*F.diff(x))==0
weight=1/sin(x)**2
def adjoint(expr, f, start, stop):
    e=expand(expr)
    return sum((-1)**(j-start)*diff(e.coeff(diff(f,x,j)),x,j-start) for j in range(start,stop+1))
co=simplify(adjoint(weight*comm,F,1,3))
fp=D.diff(x,3)/8-R(7,48)*cot(x)*D.diff(x,2)+(a+R(1,24))*D.diff(x)+b*cot(x)*D
first=adjoint(co*fp,D,0,3)
second=adjoint(L(weight)*(w*D.diff(x)/2-u*D/6),D,0,1)
print('coefficient on F prime:',series(co,x,0,0))
f1=series(x**6*first,x,0,3).removeO().expand()/x**6
f2=series(x**6*second,x,0,3).removeO().expand()/x**6
print('coefficient on D, first term:',expand(f1))
print('coefficient on D, second term:',expand(f2))
s=expand(f1+f2)
assert s.coeff(x,-6)==-R(1235,3) and s.coeff(x,-5)==0
print('J.17 leading term:',s.coeff(x,-6))
