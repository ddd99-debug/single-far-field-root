"""Exact rational current-geometry constants, reusing prior whole-wall bounds."""
import json, math, hashlib
from fractions import Fraction as F
from pathlib import Path
HERE=Path(__file__).resolve().parent
OLD=HERE.parents[2]/'phase_074'
raw=json.loads((OLD/'UPDATED_FINITE_RESPONSE.json').read_text(encoding='utf-8'),parse_float=str)['rows'][1]
tr=json.loads((OLD/'UPDATED_WHOLE_TRACE_CERTIFICATE.json').read_text(encoding='utf-8'))['records']
def product(a,b):
 m=len(a)-1;n=len(b)-1;v=[F(0)]*(m+n+1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):v[i+j]+=x*y*F(math.comb(m,i)*math.comb(n,j),math.comb(m+n,i+j))
 return v
def split(a):
 l=[a[0]];r=[a[-1]]
 while len(a)>1:
  a=[(x+y)/2 for x,y in zip(a,a[1:])];l.append(a[0]);r.append(a[-1])
 return l,r[::-1]
def upper(a,depth=8):
 cells=[a]
 for _ in range(depth):cells=[v for a in cells for v in split(a)]
 return max(max(a) for a in cells)
def ceil100(q):return F(-((-q.numerator*100)//q.denominator),100)
def sqrtup(q):return F(math.isqrt((q.numerator*10000)//q.denominator)+1,100)
def sqrtlow(q):return F(math.isqrt((q.numerator*10000)//q.denominator)-1,100)
def rec(q):return {'numerator':str(q.numerator),'denominator':str(q.denominator),'display':float(q)}
records=[]
for side,t in zip(['plus','minus'],tr):
 beta=[F(x) for x in raw[side+'_control']]
 r=[6+x for x in beta]
 dr=[4*(y-x) for x,y in zip(beta,beta[1:])]
 q=product([F(0),F(2),F(0)],product(dr,dr))
 rb=upper(r);gb2=upper(q)
 R=ceil100(rb)+F(1,100);G=sqrtup(gb2);rmin=F(29,5)
 a0=sqrtlow(rmin**4/(rmin*rmin+G*G))
 C1=ceil100(2*R/a0+sqrtup(R/a0));C0=ceil100(2*(1+R)/a0)
 Api=ceil100(4*R*sqrtup(R*R+G*G))
 scale=F(9,10)*Api # A/sqrt(4pi) < (9/10)Api because sqrt(pi)<9/5.
 b=F(int(t['sup_value_upper']['hi_num']),2**256)
 bmu=F(int(t['sup_dmu_upper']['hi_num']),2**256)
 E=scale*(C1/rmin*bmu+(C0+1)*b)
 rho=scale*(1+C1+C0)
 feedback=rho*((C1+1)/rmin*bmu+C0*b)
 normal_feedback=rho*(C1/rmin*bmu+C0*b)
 req=sum((x*F(math.comb(8,j),256) for j,x in enumerate(r)),F(0))
 dreq=sum((x*F(math.comb(7,j),128) for j,x in enumerate(dr)),F(0))
 # Inward plus velocity is -e3, inward minus is +e3; at mu=0, eta=-sigma r'/r.
 equatorial_inward=(1 if side=='plus' else -1)*dreq/req
 translation_rho=b+bmu/rmin
 translation_H=1+G/rmin
 translation_general_error=rho*translation_rho+feedback*translation_H
 records.append({'side':side,'radial_upper_bernstein':rec(rb),'spherical_gradient_squared_upper_bernstein':rec(gb2),
   'R':rec(R),'G':rec(G),'a0':rec(a0),'C1':rec(C1),'C0':rec(C0),'area_over_pi_upper':rec(Api),
   'whole_response_error_upper':rec(E),'derivative_residual_coefficient':rec(rho),
   'derivative_error_per_unit_radial_amplitude':rec(feedback),
   'derivative_error_per_unit_normal_amplitude':rec(normal_feedback),
   'inward_equatorial_radial_velocity':rec(equatorial_inward),
   'translation_whole_wall_source_residual_upper':rec(translation_rho),
   'translation_radial_amplitude_upper':rec(translation_H),
   'translation_error_from_general_certificate':rec(translation_general_error),
   'translation_error_from_exact_covariance':rec(2*E),
   'hostile_sphere_velocity_zero_is_wrong':equatorial_inward!=0,
   'checks':{'E_bound':E<(F(1444,10**10) if side=='plus' else F(1933,10**8)),
             'residual_coefficient':rho<(980 if side=='plus' else 1923),
             'radial_feedback':feedback<(F(1281,10**9) if side=='plus' else F(2015,10**7))}})
result={'scope':'Exact second Bernstein endpoint; outward rational Bernstein bounds, no PDE solver or unchanged certificate rerun.',
 'subdivision_depth':8,'input_sha256':{f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in [OLD/'UPDATED_FINITE_RESPONSE.json',OLD/'UPDATED_WHOLE_TRACE_CERTIFICATE.json']},'records':records}
(HERE/'CURRENT_GEOMETRY_FEEDBACK.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
