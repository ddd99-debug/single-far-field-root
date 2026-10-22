"""Stage09 author audit. New script, no old computation reused.
Input: symbolic n and independent real scalar jets a,e,b,f,c,g,d1,d2,x,y,tau;
all derivatives through order two as used. tau != 0, n positive even in use.
Checks rational identities for indeterminate n, not interpolation in n.
The written proof must contain the identities; this execution is only evidence.
"""
import sympy as s
from pathlib import Path
out = Path(__file__).with_name('rational_output.txt')
lines = []
def emit(v):
    lines.append(str(v)); print(v, flush=True)
    out.write_text('\n'.join(lines)+'\n')
n = s.Symbol('n')
names = ['a','e','b','f','c','g','d1','d2','x','y','t']
j = {k:s.symbols(k+' '+k+'p '+k+'pp') for k in names}
a,e,b,f,c,g,d1,d2,x,y,t = [j[k][0] for k in names]
def ds(z):
    return s.expand(sum(s.diff(z,vs[i])*vs[i+1] for vs in j.values() for i in range(2)))
tp=j['t'][1]; tpp=j['t'][2]
K=x*x+y*y; k2=s.Symbol('k2'); V0=k2+K/4
delta=b+f; v=(f-b)/2; l0=-tp/(2*t); u=delta/t
M=n+1; N=(n+1)*(n+3); ell=l0-M*u
def nab(z): return ds(z)+ell*z
xi1=ds(x)-t*y; xi2=ds(y)+t*x
eta1=ds(xi1)-t*xi2; eta2=ds(xi2)+t*xi1
S=x*xi2+y*xi1; E=x*xi1-y*xi2; T2=x*eta2+y*eta1
Ctau=2*t*ell+tp
FH=ds(ell)+ell**2-n*n*t*t; FC=-n*Ctau
p=-(FH+V0)/(4*M); q=n*Ctau/(4*M); Bn=n*(v+M*a*e)
Da=nab(a)-M*t*e; De=nab(e)+M*t*a
Ua=nab(nab(a))-M*M*t*t*a-M*(2*t*nab(e)+tp*e)
Ue=nab(nab(e))-M*M*t*t*e+M*(2*t*nab(a)+tp*a)
SPC=n*(Ua+V0*a)+y*FH-x*FC+xi2*ell+n*t*xi1+(K*y+eta2)/4
SPH=n*(Ue+V0*e)-x*FH-y*FC-xi1*ell+n*t*xi2-(K*x+eta1)/4
SMC=-y*FH-x*FC-xi2*ell+n*t*xi1-(K*y+eta2)/4
SMH=-x*FH+y*FC-xi1*ell-n*t*xi2-(K*x+eta1)/4
Ac=(n*n+3*n-1)/3
T1=n*(-c+M*e*b-a*p-Ac*a**3)
T2w=n*(-g-M*a*f-e*p-Ac*e**3)
Z1=SPH/2-SMH/(2*M)-(n+3)*T2w
Z2=(n+3)*T1-SPC/2-SMC/(2*M)
Sigma=n*(d1-d2)+n*(n*n+5*n-2)*(a*a*b-e*e*f)/2-n*M*(e*c+a*g)+n*n*M*(n-1)*a*e*(a*a+e*e)/6+n*p*(b-f)-M*((n-2)*q*(a*a-e*e)+(n+2)*Bn*(a*a+e*e))/2+a*Z1-e*Z2
Zop=x*Ua-y*Ue+xi1*Da-xi2*De+((K*x+eta1)*a-(K*y+eta2)*e)/4
VB=nab(nab(Bn))+(V0-(n+2)**2*t*t)*Bn
G=x*y*FH+S*ell+(2*n+3)*t*E+K*x*y/4+T2/4+5*xi1*xi2/12+(2*n+3)*Ctau*(x*x-y*y)/2
Fn=Sigma/n-VB/(2*n*(n+3))+Zop/(2*(n+3))+G/(2*N)
Vs=V0-t*t-tpp/(2*t)+3*tp*tp/(4*t*t)
def J(z): return ds(ds(z))-2*tp*ds(z)/t+(K-9*t*t-2*tpp/t+3*(tp/t)**2)*z
Gm=x*y*(ds(l0)+l0*l0-t*t)+S*l0+t*E+K*x*y/4+T2/4+5*xi1*xi2/12
R=(v/2-a*e)*Vs+(-a*J(x)+e*J(y))/8+3*t*(a*ds(y)+e*ds(x))/4-tp*(a*y+e*x)/8+Gm/4
B=2*(a*g+e*c)+(-2*a*e+3*v)*(a*a+e*e)-delta*(a*a-e*e)/2+t*(a*ds(a)-e*ds(e))-a*e*t*t-ds(a)*ds(e)-t*(ds(a)*y+ds(e)*x)-3*delta*(a*y+e*x)-delta*(x*x-y*y)-t*t*x*y/2+(delta/t)**2*(-2*a*e-a*x+e*y+v+x*y/2)+(delta/t)*(-2*ds(a*e)-ds(a)*x+ds(e)*y+ds(v))+v*t*t
Lc=delta*(a*a-e*e)+t*(a*ds(a)-e*ds(e))
Va=ds(a*e)/t+(ds(a)*x-ds(e)*y)/(2*t)+(ds(b)-ds(f))/(4*t)+(delta/t**2)*(2*a*e+a*x-e*y+(b-f)/2-x*y/2)+3*(a*y+e*x)/2+(x*x-y*y)/2
Sd=t*ds(Va)+2*delta*Va
emit('Input: indeterminate n; independent wall/frame jets; tau nonzero. No finite-n interpolation.')
emit('Check full rational numerator after multiplying by N:')
lhs=s.cancel(N*(Fn-(d1-d2)))
poly=s.Poly(s.expand(lhs),n)
emit('degree in n = '+str(poly.degree()))
expected={3:Lc,2:4*Lc+B,1:3*Lc+4*B+Sd,0:3*B+2*R+Sd}
for degree in range(3,-1,-1):
    diff=s.cancel(poly.nth(degree)-expected[degree])
    emit('coefficient n^%d difference = %s'%(degree,diff))
    assert diff==0
emit('Weighted Lcal derivative difference = '+str(s.cancel(Lc/t-(ds((a*a-e*e)/2)+2*u*(a*a-e*e)/2))))
emit('Weighted Sder derivative difference = '+str(s.cancel(Sd/t-(ds(Va)+2*u*Va))))
emit('Potential-only constant correction from n V0 a,n V0 e = a*e*V0 (by a Z1-e Z2).')
emit('All written identities checked symbolically. This is supporting evidence, not native acceptance.')
