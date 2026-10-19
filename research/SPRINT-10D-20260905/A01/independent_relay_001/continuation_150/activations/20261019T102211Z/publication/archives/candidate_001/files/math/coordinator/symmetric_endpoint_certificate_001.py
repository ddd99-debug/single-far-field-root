"""Exact rational Rouche/interval certificate for a mechanism test, NOT a scattering pair."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
def z(x=0,y=0):return(F(x),F(y))
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def sub(a,b):return(a[0]-b[0],a[1]-b[1])
def mul(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def sc(a,c):return(a[0]*c,a[1]*c)
def div(a,b):return sc(mul(a,(b[0],-b[1])),1/(b[0]**2+b[1]**2))
def pw(a,n):
 r=z(1)
 for _ in range(n):r=mul(r,a)
 return r
def n1(a):return abs(a[0])+abs(a[1])
def low(a):return max(abs(a[0]),abs(a[1]))
def poly(c,a):return sumz(sc(pw(a,j),x) for j,x in enumerate(c))
def sumz(v):
 r=z()
 for a in v:r=add(r,a)
 return r
def deriv_coeff(c,a,j):return sumz(sc(pw(a,l-j),F(comb(l,j))*c[l]) for l in range(j,len(c)))
c=[F(10),F(0),F(-6),F(14),F(-3),F(0),F(3)]
vc=z(F(8186650263,10**10),F(8227773198,10**10))
xc=z(F(6965866855,10**10),F(3348639031,10**10))
rv=F(1,10**8);rx=F(1,10**6)
pc=poly(c,vc);dpc=deriv_coeff(c,vc,1)
rem=n1(pc)+sum(n1(deriv_coeff(c,vc,j))*rv**j for j in range(2,7))
linear=low(dpc)*rv
assert rem<linear
den=sub(add(pw(vc,3),z(2)),z())
den_lower=low(den)-3*(n1(vc)+rv)**2*rv
assert den_lower>0
gc=div(sub(vc,z(1)),den)
g_deriv_upper=(2*(n1(vc)+rv)**3+3*(n1(vc)+rv)**2+2)/den_lower**2
g_error=rv*g_deriv_upper
sqrt_rem=n1(sub(pw(xc,2),gc))+g_error+rx**2
sqrt_linear=2*low(xc)*rx
assert sqrt_rem<sqrt_linear
w0=mul(sub(z(1),vc),xc)
ew=n1(sub(z(1),vc))*rx+(n1(xc)+rx)*rv
sqrt2_lo=F(141421356237,10**11);sqrt2_hi=F(141421356238,10**11)
assert sqrt2_lo**2<2<sqrt2_hi**2
rlo=w0[0]-ew;rhi=w0[0]+ew
slo=(-w0[1]-ew)/sqrt2_hi;shi=(-w0[1]+ew)/sqrt2_lo
h_re_lo=xc[0]-rx-rhi;h_re_hi=xc[0]+rx-rlo
h_im_lo=xc[1]-rx;h_im_hi=xc[1]+rx
assert 0<slo<shi<rlo<rhi
f=lambda x:x**4+x**2
assert f(rhi)+2*f(shi)<1
clo=F(813,1000);chi=F(815,1000)
assert clo**2<rlo**2+F(1,2) and rhi**2+F(1,2)<chi**2
rp_lo=2*f(slo+clo/sqrt2_hi)-1-(2*rhi**2+F(1,2))**2
# Negative axis value uses |s-c/sqrt2|; the following enclosing max is exact.
minus_abs=max(abs(slo-chi/sqrt2_lo),abs(shi-clo/sqrt2_hi))
rm_hi=2*f(minus_abs)-1-(2*rlo**2+F(1,2))**2
assert rp_lo>0 and rm_hi<0
assert h_re_lo>0 and h_im_lo>0
# A=(r,1/10,1/10) is strictly inside K and the global coordinate cube.
assert F(1,10)<rlo and f(rhi)+2*f(F(1,10))<1
def rat(q):return str(q.numerator)+'/'+str(q.denominator)
def dec_bounds(lo,hi,scale=10**9):
 L=(lo.numerator*scale)//lo.denominator
 H=-((-hi.numerator*scale)//hi.denominator)
 return [str(F(L,scale)),str(F(H,scale))]
report={
 'status':'EXACT_RATIONAL_ROUCHE_AND_INTERVAL_CHECKS',
 'scope':'Symmetric C0=0 algebraic/support-geometry calibration only; no physical same-far-field pair, field singularity, Hartogs failure, or C0!=0 transport claim',
 'sextic_coefficients_ascending':[rat(v) for v in c],
 'v_center':[rat(v)for v in vc],'v_radius':rat(rv),'x_center':[rat(v)for v in xc],'x_radius':rat(rx),
 'rouche_v_linear_lower':rat(linear),'rouche_v_remainder_upper':rat(rem),
 'denominator_abs_lower':rat(den_lower),'g_derivative_upper':rat(g_deriv_upper),
 'rouche_sqrt_linear_lower':rat(sqrt_linear),'rouche_sqrt_remainder_upper':rat(sqrt_rem),
 'r_enclosure':dec_bounds(rlo,rhi),'s_enclosure':dec_bounds(slo,shi),
 'Re_h_enclosure':dec_bounds(h_re_lo,h_re_hi),'Im_h_enclosure':dec_bounds(h_im_lo,h_im_hi),
 'support_gap_lower':rat(rlo-shi),'P_S_upper':rat(f(rhi)+2*f(shi)-1),
 'R_plus_1_lower':rat(rp_lo),'R_minus_1_upper':rat(rm_hi),
 'all_rational_checks_pass':True,
 'analytic_step_required':'Rouche theorem and root-count/lift proof, plus exact supplied eliminant identities, must accompany this executable certificate',
 'physical_source_density_created':False,'actual_U_extension_claimed':False,'native_review':'NOT_SUBMITTED'
}
out=Path(__file__).with_name('SYMMETRIC_ENDPOINT_CERTIFICATE_001.json')
out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf8')
print(json.dumps({k:report[k]for k in ['status','r_enclosure','s_enclosure','Re_h_enclosure','Im_h_enclosure','all_rational_checks_pass','scope']},indent=2))

