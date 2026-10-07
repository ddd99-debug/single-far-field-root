"""New exact current-beta2 calculation; reuse phase074 arithmetic, no solver rerun.
All finite decimal input strings are treated as exact rationals. Standard library.
"""
import json, math, hashlib
from fractions import Fraction
from pathlib import Path

HERE=Path(__file__).resolve().parent
OLD=HERE.parents[2]/'phase_074'
foundation=OLD/'finite_all_angle_norms_certificate.py'
text=foundation.read_text(encoding='utf-8')
# Complete unchanged definitions and finite-polynomial setup, before old experiments.
exec(compile(text.split("s1=json.loads",1)[0],str(foundation),'exec'))
out=HERE
raw=json.loads((OLD/'UPDATED_FINITE_RESPONSE.json').read_text(encoding='utf-8'),parse_float=str)
row=raw['rows'][1]
fp=trialpoly(row['plus']); fm=trialpoly(row['minus'])

def fracI(q):
 q=Fraction(q);return I.rat(q.numerator,q.denominator)
def expq(q):
 q=Fraction(q); qi=fracI(q); z=C(1);total=C(1)
 for n in range(1,121):
  z=(z*C(0,qi)).scale(I.rat(1,n));total=total+z
 # All q here have |q| <= 5. Exact uniform absolute remainder.
 assert abs(q)<=5
 tail=I.rat(3**5*5**121,math.factorial(121))
 return C(total.r.enlarge(tail),total.i.enlarge(tail))
MOM={}
def moment(q,n):
 q=Fraction(q)
 if q not in MOM:MOM[q]=[]
 mm=MOM[q]
 if len(mm)<=n:
  terms=[C(1)]
  for j in range(1,121):terms.append((terms[-1]*C(0,-fracI(q))).scale(I.rat(1,j)))
  tail=I.rat(3**5*5**121,math.factorial(121))
  for r in range(len(mm),n+1):
   z=sum((v.scale(I.rat(2,r+j+1)) for j,v in enumerate(terms) if (r+j)%2==0),C())
   mm.append(C(z.r.enlarge(2*tail),z.i.enlarge(2*tail)))
 return mm[n]
def oscillatory(poly,q):return sum((v*moment(q,n) for n,v in enumerate(poly)),C())
def inner(poly1,poly2,q):
 return expq(q)*oscillatory(pmul(poly1,[v.conj() for v in poly2]),q)
def allnorm(terms):
 # Sum every ordered pair, with all observation angles and translation phases.
 z=C()
 for c,p in terms:
  for d,q in terms:z=z+inner(p,q,Fraction(c)-Fraction(d))
 return (2*pi*z.r).sqrt()

trace=json.loads((OLD/'UPDATED_WHOLE_TRACE_CERTIFICATE.json').read_text(encoding='utf-8'))
def enclosure(r):return I(int(r['lo_num']),int(r['hi_num']),True)
eps=[]
base_feedback=[]
for record in trace['records']:
 b=enclosure(record['sup_value_upper']);b1=enclosure(record['sup_dmu_upper'])
 ej=512*(I.rat(40,29)*b1+8*b)
 eps.append(ej)
 # Coefficient of ||eta||infinity in general radial derivative feedback theorem.
 dj=8192*(I.rat(45,29)*b1+7*b)
 base_feedback.append({'side':record['side'],'actual_farfield_error_upper':ej.record(),
                       'radial_derivative_error_per_unit_amplitude':dj.record()})
E=eps[0]+eps[1]
a=[C(1),C(-1)]
afp=pmul(a,fp);afm=pmul(a,fm)
wp=pscale(afp,C(0,1));wm=pscale(afm,C(0,1))
trial_current=allnorm([(2,fp),(-2,pscale(fm,-1))])
trial_deriv=allnorm([(2,wp),(-2,wm)])
Jprime=(8*pi*inner(pmul(a,fp),fm,Fraction(4)).i)
Jprime_err=2*(E*trial_deriv+2*E*trial_current+2*E*E)
Jprime_actual=Jprime.enlarge(Jprime_err)
deriv_actual=trial_deriv.enlarge(2*E)
cur_actual=trial_current.enlarge(E)
weighted_speeds=[]
for poly,ej in [(afp,eps[0]),(afm,eps[1])]:
 weighted_speeds.append(allnorm([(0,poly)]).enlarge(2*ej))
path_speed=weighted_speeds[0]+weighted_speeds[1]
protected_path_lower=cur_actual-I.rat(1,20)*path_speed
a2fp=pmul(a,afp)
Jsecond_trial=16*pi*inner(a2fp,fm,Fraction(4)).r
Jsecond_error=8*(2*eps[0]*weighted_speeds[1]+2*eps[1]*weighted_speeds[0]+4*eps[0]*eps[1])
Jsecond_actual=Jsecond_trial.enlarge(Jsecond_error)
Jthird_bound=32*weighted_speeds[0]*weighted_speeds[1]
Jprime_uniform_lower=Jprime_actual-I.rat(1,20)*Jsecond_actual.abs()-I.rat(1,800)*Jthird_bound
rows=[]
for t in [Fraction(-1,40),Fraction(1,40),Fraction(-1,20),Fraction(1,20)]:
 ti=fracI(t)
 trial=allnorm([(2+t,fp),(-2-t,pscale(fm,-1))])
 actual=trial.enlarge(E)
 linear=allnorm([(2,padd(fp,pscale(wp,ti))),(-2,padd(pscale(fm,-1),pscale(wm,ti)))])
 rem_terms=[(2+t,fp),(-2-t,pscale(fm,-1)),
            (2,pscale(padd(fp,pscale(wp,ti)),-1)),
            (-2,padd(fm,pscale(wm,-ti)))]
 rem=allnorm(rem_terms)
 remerr=2*ti.sq()*E
 remactual=rem.enlarge(remerr)
 rows.append({'t':str(t),'trial_norm':trial.record(),'actual_norm':actual.record(),
              'trial_linear_norm':linear.record(),'trial_nonlinear_remainder':rem.record(),
              'actual_nonlinear_remainder':remactual.record(),
              'strict_descent_from_current':actual.h<cur_actual.l,
              'simple_protected_geometry_certified':abs(t)<=Fraction(1,40)})
checks={'current_norm_between_15_153_15_154':cur_actual.l>I.rat(15153,1000).h and cur_actual.h<I.rat(15154,1000).l,
 'positive_outward_current_Jprime_76_79_76_82':Jprime_actual.l>I.rat(7679,100).h and Jprime_actual.h<I.rat(7682,100).l,
 'uniform_protected_inward_path_norm_gt_13_8':protected_path_lower.l>I.rat(69,5).h,
 'objective_derivative_uniformly_positive_through_contact':Jprime_uniform_lower.l>0,
 'contact_norm_gt_15_05':int(rows[2]['actual_norm']['lo_num'])>I.rat(301,20).h}
# All carrying comparisons use integer endpoints.
rn=rows[0]['actual_norm'];rr=rows[0]['actual_nonlinear_remainder']
checks['legal_inward_step_norm_between_15_096_15_097']=int(rn['lo_num'])>I.rat(15096,1000).h and int(rn['hi_num'])<I.rat(15097,1000).l
checks['legal_inward_step_remainder_between_00611_00612']=int(rr['lo_num'])>I.rat(611,100000).h and int(rr['hi_num'])<I.rat(612,100000).l
result={'scope':'Actual beta2 opposite axial translations; complete angular norms, inherited whole-wall errors, current physical derivative and nonlinear remainder. No original endpoint claim.',
 'input_sha256':{str(f.relative_to(OLD)):hashlib.sha256(f.read_bytes()).hexdigest() for f in [foundation,OLD/'UPDATED_FINITE_RESPONSE.json',OLD/'UPDATED_WHOLE_TRACE_CERTIFICATE.json']},
 'geometry_coefficients_exact':{side:row[side+'_control'] for side in ['plus','minus']},
 'arithmetic_bits':P,'base_feedback':base_feedback,'pair_farfield_error':E.record(),
 'current_norm':cur_actual.record(),'current_translation_derivative_norm':deriv_actual.record(),
 'current_translation_Jprime':Jprime_actual.record(),
 'current_translation_Jsecond':Jsecond_actual.record(),
 'translation_Jthird_absolute_upper':Jthird_bound.record(),
 'translation_Jprime_uniform_lower_for_abs_t_le_1_over_20':Jprime_uniform_lower.record(),
 'individual_weighted_speed_norms':[v.record() for v in weighted_speeds],
 'uniform_protected_inward_path_norm_lower':protected_path_lower.record(),
 'rows':rows,'checks':checks}
(HERE/'CURRENT_TRANSLATION_CERTIFICATE.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
