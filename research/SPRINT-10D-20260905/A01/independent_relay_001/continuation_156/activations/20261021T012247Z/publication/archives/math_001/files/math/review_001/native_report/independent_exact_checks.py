"""Exact arithmetic spot checks of displayed identities, not an analytic proof oracle."""
from fractions import Fraction as F
import json
from pathlib import Path

def add(a,b):
    c=list(a)+[F(0)]*max(0,len(b)-len(a))
    for i,v in enumerate(b): c[i]+=v
    while len(c)>1 and c[-1]==0: c.pop()
    return c
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def scale(a,s): return [x*s for x in a]
def power(a,n):
    c=[F(1)]
    for _ in range(n): c=mul(c,a)
    return c

checks={}
r=F(25,28)
c1=r**3/3
c2=r**5/3+8*r**3/27
d1=F(31,140)*(F(12,5)*c1+F(4,5)*c2)
eps=F(550,273)*d1
checks['D0_lower']=F(151,100)**2<F(1691,735)
checks['Rb_upper']=F(200,251)<r**2
checks['rstar_lower']=(2*F(39,50)**2+1)**2<5
checks['D1_exact']=d1==F(640634375,3252759552)
checks['epsilon_exact']=eps==F(176174453125,444001678848)
checks['epsilon_less_than_two_fifths']=eps<F(2,5)
checks['root_improves_old']=F(37234,21609)**2<3

# C154 positive quartic decomposition.
factored=add(mul(power([F(-23,80),F(1)],2),[F(4899,800),F(59,5),F(8)]),[F(1397,204800),F(269,16000)])
checks['C154_positive_decomposition']=factored==[F(41039,80000),F(-2529,1000),F(0),F(36,5),F(8)]
checks['C154_positive_remainder']=F(1397,204800)>0 and F(269,16000)>0
s=F(129,25)
checks['G_upper_endpoint']=2*s**3-15*s**2+24*s+1==F(3628,15625)
checks['G_integer_values']=[2*s**3-15*s**2+24*s+1 for s in (3,4,5)]==[-8,-15,-4]

# C152 a(t)=(t+2/5)/sqrt(2): use a^2 exactly.
a2=scale(power([F(2,5),F(1)],2),F(1,2))
poly=add(add(power(a2,2),a2),[F(-1),F(0),F(0),F(0),F(-1)])
checks['C152_path_polynomial']=poly==[F(-571,625),F(58,125),F(37,50),F(2,5),F(-3,4)]
square=add(scale(power([F(-293,275),F(0),F(1)],2),F(-11,20)),[F(-7871,137500)])
checks['C152_negative_square']=square==[F(-426,625),F(0),F(293,250),F(0),F(-11,20)]

# FT.16, after extracting the displayed powers of pi and sqrt(pi).
def cmul(z,w): return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
checks['FT16_Cz_equals_two']=cmul((F(1),F(1)),(F(1),F(-1)))==(F(2),F(0))
Fz=(F(1,2),F(-1,2))
checks['FT16_optical_cancellation_in_units_pi']=4*(Fz[0]**2+Fz[1]**2)+4*Fz[1]==0

report={'arithmetic':'exact integers and fractions only','checks':checks,'all_passed':all(checks.values()),'limitations':'These checks verify only the named finite identities and inequalities; they do not evaluate any quartic eigenspace, candidate, residual or scattering field.'}
text=json.dumps(report,indent=2)
Path(__file__).with_name('exact_checks.log').write_text(text+'\n',encoding='utf-8')
print(text)
assert report['all_passed']
