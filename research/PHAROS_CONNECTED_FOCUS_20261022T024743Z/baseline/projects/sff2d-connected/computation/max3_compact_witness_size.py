"""One exact-parameter high-precision diagnostic; not the sign proof."""
import mpmath as m
m.mp.dps=60
eps=m.mpf(1)/1000
delta=m.mpf(9)/100000
def f(th, outer):
    c,y=m.cos(th),m.sin(th); u=c*c
    h=1+m.mpf(89)/24*u*u-m.mpf(81)/40*u**3
    hp=-y*(m.mpf(89)/6*c**3-m.mpf(243)/20*c**5)
    p=m.mpf(32)/15*y*c**3*(27*u-20)
    pp=m.mpf(32)/15*u*(162*u*u-215*u+60)
    fh=1+m.mpf(89)/2*u-m.mpf(931)/8*u*u+m.mpf(567)/8*u**3
    fp=-32*y*c*(8-56*u+63*u*u)
    H=1+(eps*h if outer else delta*p)
    Hp=eps*hp if outer else delta*pp
    rho=1+(eps*fh if outer else delta*fp)
    x=-H*c+Hp*y; yy=H*y+Hp*c
    return m.exp(2*(15*x-yy))*(-15*c-y)*c*c*rho
points=[-m.pi/2,-m.pi/3,0,m.pi/3,m.pi/2]
v=m.quad(lambda th:f(th,True)-f(th,False),points)
print('sigma_J_difference=',m.nstr(v,55))
print('J_difference=',m.nstr(v/m.sqrt(226),55))
