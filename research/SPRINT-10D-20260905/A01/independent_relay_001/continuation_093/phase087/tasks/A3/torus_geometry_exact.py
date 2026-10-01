"""Fraction-only hostile checks of the exact torus kernel geometry identities."""
from fractions import Fraction as Q
from datetime import datetime, timezone
import itertools,json

def circle(t):
    return ((1-t*t)/(1+t*t),2*t/(1+t*t))
samples=[Q(-2),Q(-1,2),Q(0),Q(1,3),Q(1),Q(3)]
count=0
for ps,pt,pp in itertools.product(samples,repeat=3):
    cs,ss=circle(ps);ct,st=circle(pt);cp,sp=circle(pp)
    a=Q(2,7);A=Q(137,5)
    rs=A+a*cs;rt=A+a*ct
    ys=(rs*cp,rs*sp,a*ss);xt=(rt,Q(0),a*st)
    diff=tuple(ys[i]-xt[i] for i in range(3))
    nu=(cs*cp,cs*sp,ss)
    distance2=sum(v*v for v in diff)
    delta2=a*a*((cs-ct)**2+(ss-st)**2)
    u2=2*rs*rt*(1-cp)
    assert distance2==delta2+u2
    normal_numerator=sum(nu[i]*diff[i] for i in range(3))
    assert normal_numerator==delta2/(2*a)+cs*u2/(2*rs)
    count+=1
print(json.dumps({'utc':datetime.now(timezone.utc).isoformat(),
                  'scope':'EXACT_RATIONAL_GEOMETRY_IDENTITY_TEST_NOT_SCATTERING_NUMERICS',
                  'cases':count,'all_exact_assertions_passed':True},indent=2))
