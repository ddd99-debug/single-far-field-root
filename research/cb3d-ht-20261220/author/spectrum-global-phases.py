from fractions import Fraction as Q
from math import prod
# Gaussian rational pair arithmetic
def add(x,y):return x[0]+y[0],x[1]+y[1]
def scale(x,a):return x[0]*a,x[1]*a
def div(x,y):
    u,v=y; d=u*u+v*v
    return (x[0]*u+x[1]*v)/d,(x[1]*u-x[0]*v)/d
def imul(x):return -x[1],x[0]
R=Q(6)
N=40
def E(t):
    p,q=Q(1),t
    a,b=(0,-1/R),(-1/R,-1/R**2)
    z=div((Q(1),0),a);phase=(0,Q(1))
    for n in range(1,N+1):
        z=add(z,scale(div(phase,b),(2*n+1)*q))
        p,q=q,((2*n+1)*t*q-n*p)/(n+1)
        a,b=b,add(scale(b,(2*n+1)/R),scale(a,-1))
        phase=imul(phase)
    return scale(imul(z),-1/R**2)
err=2*(2*N+3)*R**N/prod(range(1,2*N+2,2))
assert err<Q(1,10**20)
centers=[(Q(-4,5),169,-29),(Q(-1,2),-22,122),(Q(-1,5),-69,-48)]
for t,X,Y in centers:
    x,y=E(t)
    assert abs(100*x-X)+100*err<1 and abs(100*y-Y)+100*err<1
for (_,X,Y),(_,U,V) in zip(centers,centers[1:]+centers[:1]):
    # Each coordinate has error strictly below one after multiplication by 100.
    assert X*V-Y*U>abs(X)+abs(V)+abs(Y)+abs(U)+2
print("three phase boxes and positive determinants certified")
