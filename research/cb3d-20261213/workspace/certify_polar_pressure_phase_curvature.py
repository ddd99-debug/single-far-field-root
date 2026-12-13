"""Exact signs of the angular phase curvatures of the two true polar pressures."""
from fractions import Fraction as F
from certify_opposite_polar_pressures import (
    add, neg, inv, mul, point, cadd, cneg, cscale, cmul, recip,
)

def phase_curvatures(t):
    zero, one = point(0), point(1)
    prev, cur = (one, zero), (inv(t), point(-1))
    powers = (one, zero)
    g = [(zero,zero),(zero,zero)]
    curvature = [(zero,zero),(zero,zero)]
    for ell in range(14):
        term = cscale(point(2*ell+1),cmul(powers,recip(prev)))
        for p,sign in enumerate((1, (-1)**ell)):
            signed = term if sign == 1 else cneg(term)
            g[p] = cadd(g[p],signed)
            curvature[p] = cadd(curvature[p],cscale(point(-F(ell*(ell+1),4)),signed))
        powers = (neg(powers[1]),powers[0])
        nxt = cadd(cscale(mul(point(2*ell+3),inv(t)),cur),cneg(prev))
        prev,cur = cur,nxt
    assert prev[0][0] > 10**13 and cur[0][0] > 2*prev[0][1]
    # From ell=14 onward 1/|H_ell| <= 1/(10^13*2^(ell-14)).
    # The ratio of successive cubic numerator factors is <= (17/14)^3 < 2.
    # The sharper elementary ratio bound below gives a rational geometric sum.
    a = F(29*14*15,4)
    ratio = F(31,29)*F(16,14)/2
    assert ratio < F(2,3)
    tail = 3*a/F(10**13)
    err=(-tail,tail)
    result=[]
    for h,b in zip(g,curvature):
        h=cadd(h,(err,err))
        b=cadd(b,(err,err))
        result.append(cmul(b,recip(h))[1])
    return result

if __name__ == "__main__":
    for j in range(720,780):
        n,s=phase_curvatures((F(j,1000),F(j+1,1000)))
        assert n[1] < -F(9,10) and s[0] > F(2,5)
    print("On [18/25,39/50], Im(g_N,2/g_N)<-9/10 and Im(g_S,2/g_S)>2/5.")

