"""Independent exact algebra checks. No scattering computation or floating scan."""
from fractions import Fraction as F
from pathlib import Path
import json
from math import factorial

r=F(25,28)
c1=r**3/3
c2=r**5/3+F(8,27)*r**3
d1=F(31,140)*(F(12,5)*c1+F(4,5)*c2)
eps=F(550,273)*d1
G=lambda s:2*s**3-15*s**2+24*s+1
def mul(a,b):
    ans=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): ans[i+j]+=x*y
    return ans
sos=mul([F(23,80)**2,-F(23,40),F(1)],[F(4899,800),F(59,5),F(8)])
sos[0]+=F(1397,204800)
sos[1]+=F(269,16000)
checks={
 'D0_lower':F(151,100)**2<F(1691,735),
 'D0_from_cosh':F(7,3)-F(8,5)*(F(50,49)-1)==F(1691,735),
 'Rstrip_upper':F(200,251)<r**2,
 'rstar_lower':(2*F(39,50)**2+1)**2<5,
 'epsilon_bound':eps<F(2,5),
 'D1_value':str(d1),
 'epsilon_value':str(eps),
 'chord_margin':1-2*F(2,5)-F(2,5)**2==F(1,25),
 'ratio_improves_old':F(37234,21609)**2<3,
 'ratio_radicand':1+F(125,147)**2==F(37234,21609),
 'rho_new_less_one':F(147,125)**2/2<1,
 'b0_above_rc_lower_certificate':F(3,4)*F(19,20)**2>F(1,2),
 'G3':str(G(F(3))), 'G4':str(G(F(4))),
 'G5':str(G(F(5))), 'G129_25':str(G(F(129,25))),
 'quartic_SOS':sos==[F(41039,80000),-F(2529,1000),F(0),F(36,5),F(8)],
 'h_exponential_majorant':F(1,5)+F(1,50)/(1-F(1,15))==F(31,140),
 'cosh_majorant':1/(1-F(1,50))==F(50,49),
}
# Finite spot checks corroborate the general algebraic reindexing, not an all-n proof.
for n in range(0,21):
    odd=F(factorial(2*n),2**n*factorial(n))
    for j in range(n+1):
        by_dlmf=F(factorial(2*n-j),2**(n-j)*factorial(n-j)*factorial(j))/odd
        product=F(1,factorial(j))
        for h in range(j):product*=F(2*(n-h),2*n-h)
        assert by_dlmf==product and 0<=product<=F(1,factorial(j))
checks['hankel_reindexing_n_0_through_20']=True
assert all(v is not False for v in checks.values())
output=Path(__file__).with_name('exact_checks.json')
output.write_text(json.dumps(checks,indent=2)+'\n',encoding='utf-8')
print(json.dumps(checks,indent=2))
