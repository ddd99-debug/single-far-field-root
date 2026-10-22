"""Exact algebra audit of the zero-twist first-successor row.

Evidence only. No field search, roots, radii, or numerical geometry.
All s-jets are independent; n is symbolic. Run only with pharos compute.
"""
import json
import sympy as s

n, k = s.symbols('n k', real=True)
names = ['A', 'a', 'b', 'c', 'd1', 'e', 'g', 'd2', 'x', 'y']
j = {name: s.symbols(name + '0:5', real=True) for name in names}
def ds(expr):
    return s.expand(sum(s.diff(expr, vals[r])*vals[r+1]
                        for vals in j.values() for r in range(4)))
def d2(expr):
    return ds(ds(expr))
A,a,b,c,d1,e,g,d2w,x,y = [j[name][0] for name in names]
M=n+1
L=n+3
N=M*L
K=x*x+y*y
V0=k*k+K/s.Integer(4)
lap=lambda u:d2(u)+V0*u
Rx=lambda u:x*d2(u)+ds(x)*ds(u)+(K*x+d2(x))*u/4
Ry=lambda u:y*d2(u)+ds(y)*ds(u)+(K*y+d2(y))*u/4
P=-lap(A)/(4*M)
Bn=n*(-b+M*a*e)*A
ac=(n*n+3*n-1)/3
spc=n*lap(a*A)+Ry(A)
sph=n*lap(e*A)-Rx(A)
smc=-Ry(A)
smh=-Rx(A)
T1=n*((-c+M*e*b-ac*a**3)*A-a*P)
T2=n*((-g+M*a*b-ac*e**3)*A-e*P)
Z1=sph/2-smh/(2*M)-L*T2
Z2=L*T1-spc/2-smc/(2*M)
Sigma=n*(d1-d2w)*A+n*(n*n+5*n-2)*b*(a*a+e*e)*A/2
Sigma+=-n*M*(e*c+a*g)*A+n*n*M*(n-1)*a*e*(a*a+e*e)*A/6
Sigma+=2*n*b*P-M*(n+2)*Bn*(a*a+e*e)/2+a*Z1-e*Z2
G=x*y*d2(A)+ds(x*y)*ds(A)
G+=(K*x*y/4+(x*d2(y)+y*d2(x))/4+5*ds(x)*ds(y)/12)*A
raw=Sigma/n-lap(Bn)/(2*n*L)+(Rx(a*A)-Ry(e*A))/(2*L)+G/(2*N)
C=-2*a*e-b-a*x+e*y+x*y/2
D=2*ds(a*e)+ds(b)+x*ds(a)-y*ds(e)
B=d1-d2w+2*(a*g+e*c)-(2*a*e+3*b)*(a*a+e*e)-ds(a)*ds(e)
V=K*C/4-(2*a*e+b)*k*k+(-a*d2(x)+e*d2(y))/4
V+=(x*d2(y)+y*d2(x))/8+5*ds(x)*ds(y)/24
target=C*d2(A)+(ds(C)+(n+2)*D)*ds(A)+(N*B+M*ds(D)/2+V)*A
check=s.cancel(s.expand(N*raw-target))
assert check==0, check
coefficients={str(j['A'][r]):str(s.factor(s.diff(target,j['A'][r]))) for r in range(3)}
result={'check':'N * normalized complete raw row equals displayed L_n for symbolic n',
        'difference':str(check),'status':'PASS','amplitude_coefficients':coefficients,
        'warning':'Computational evidence only; written manuscript carries proof.'}
print(json.dumps(result,indent=2))
