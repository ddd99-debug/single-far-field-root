"""Exact polynomial checks for the wall sign and seed determinant. No PDE claims."""
from itertools import product
from fractions import Fraction as Q

def check():
    # At a wall divide by p and write mu=u+i v, beta=Y.n, gamma=Y.d,
    # z=d.n, a real coefficient, b imaginary coefficient in the multiplier.
    # Products of two real pairs represent the complex multiplication.
    # Each real indeterminate below has degree at most two. Values at three
    # distinct nodes in every variable certify the polynomial identity.
    def reprod(x,y):
        return x[0]*y[0]-x[1]*y[1]
    count=0
    for beta,gamma,z,a,b,k,u,v in product((-1,0,1),repeat=8):
        mu=(u,v)
        normal=(u,v-k*z)
        factor=(beta*u-a,-beta*v+k*gamma-b)
        val=2*reprod(factor,normal)-beta*(u*u+v*v-2*k*z*v)
        expected=beta*(u*u+v*v)-2*reprod((a,b-k*gamma),mu)-2*k*z*(b-k*gamma)
        if val!=expected:raise AssertionError((beta,gamma,z,a,b,k,u,v))
        count+=1
    # In the radial C095 seed, endpoints x,y have equal trigonometric data.
    # The following numerator has degree at most 3 in each variable.
    for x,y in product((-2,-1,1,2),repeat=2):
        left=(15-6*x*x)*(y**3-15*y)-(15-6*y*y)*(x**3-15*x)
        right=(y-x)*(15*(y-x)**2-45*x*y-225-6*(x*y)**2)
        if left!=right: raise AssertionError((left,right))
    # Exact constants. Use only the elementary bounds 3<pi<22/7.
    gap=1+Q(2*36,3)-(1+7/(1-Q(12,36)))
    if not gap>4*Q(22,7): raise AssertionError(gap)
    print("normal-flux identity",count,"nodes; seed determinant 16 nodes; gap >",4*Q(22,7))

if __name__=="__main__":
    check()
