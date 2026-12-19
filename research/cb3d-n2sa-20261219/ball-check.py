"""Floating check only. No certification and no inference of connectedness."""
from math import sin,cos
from cmath import exp
def hank(x,n):
    h=[-1j*exp(1j*x)/x,-exp(1j*x)*(1+1j/x)/x]
    for i in range(1,n):
        h.append((2*i+1)*h[-1]/x-h[-2])
    return h
def axial(x,n):
    r=2.
    j=[0.]*(n+61)
    j[-2]=1.
    for i in range(len(j)-2,0,-1):
        j[i-1]=(2*i+1)*j[i]/r-j[i+1]
    norm=(sin(r)/r)/j[0]
    h=hank(x,n)
    h0=hank(r,n)
    c=[-(2*i+1)*1j**i*(j[i]*norm)/h0[i] for i in range(n)]
    v=sum(c[i]*h[i] for i in range(n))
    dv=sum(c[i]*(i*h[i]/x-h[i+1]) for i in range(n))
    return abs(v)-1,(v.conjugate()*dv).real/abs(v)
print("terms  |v(2.1)|-1   |v(2.3)|-1   derivative at north pole")
for n in [18,32,50]:
    print(n,*(format(t,'.12f') for t in [axial(2.1,n)[0],axial(2.3,n)[0],axial(2.,n)[1]]))
