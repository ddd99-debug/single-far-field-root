"""Propagate exact whole-wall enclosures to CURRENT actual PDE quantities."""
from interval_support import *
d=json.loads((out/'CURRENT_RESPONSE.json').read_text())
w=json.loads((out/'CURRENT_WALL_CERTIFICATE.json').read_text())['records']
n=json.loads((out/'CURRENT_NORM_CERTIFICATE.json').read_text())
assert len(w)==4
def load_i(rec):
 assert rec['denominator_power_two']==256
 return I(int(rec['lo_num']),int(rec['hi_num']),True)
def upper(rec):return I(0,int(rec['hi_num']),True)
base_b=[I.rat(13,10**13),I.rat(75,10**12)]
base_b1=[I.rat(18,10**10),I.rat(119,10**9)]
Ebase=512*sum((I.rat(40,29)*a+8*b for a,b in zip(base_b1,base_b)),I())
Eder=I()
for s in range(2):
 H=max(abs(Fraction(v)) for v in d['eta_rational'][9*s:9*(s+1)])
 Eder=Eder+8192*(upper(w[s]['sup_value'])+dec(str(H))*(I.rat(45,29)*base_b1[s]+7*base_b[s]))
Eend=512*sum((I.rat(40,29)*upper(row['sup_dmu'])+8*upper(row['sup_value']) for row in w[2:]),I())
bn=load_i(n['current_norm']);wn=load_i(n['derivative_trial_norm']);ln=load_i(n['linear_trial_norm']);en=load_i(n['endpoint_trial_norm']);rn=load_i(n['endpoint_linear_remainder_trial_norm']);sl=load_i(n['selected_half_J_slope_trial'])
slope_error=Ebase*wn+(bn+Ebase)*Eder
actual={'current_norm':bn.enlarge(Ebase),'derivative_norm':wn.enlarge(Eder),'linear_norm':ln.enlarge(Ebase+Eder),'J_prime':2*sl.enlarge(slope_error),'endpoint_norm':en.enlarge(Eend),'nonlinear_remainder_norm':rn.enlarge(Ebase+Eder+Eend)}
def between(z,a,b):return z.l>dec(a).h and z.h<dec(b).l
checks={'current_15_15_to_15_16':between(actual['current_norm'],'15.15','15.16'),'derivative_1_71_to_1_72':between(actual['derivative_norm'],'1.71','1.72'),'linear_15_05_to_15_07':between(actual['linear_norm'],'15.05','15.07'),'J_prime_minus6_to_minus5_7':between(actual['J_prime'],'-6','-5.7'),'endpoint_14_96_to_14_97':between(actual['endpoint_norm'],'14.96','14.97'),'remainder_0_15_to_0_17':between(actual['nonlinear_remainder_norm'],'0.15','0.17')}
result={'scope':'Author rigorous enclosures for complete current physical fields via analytic PDE estimates and whole-wall/all-angle rational certificates; not original target or verifier acceptance','errors':{'base':Ebase.record(),'derivative':Eder.record(),'endpoint':Eend.record(),'half_J_pairing':slope_error.record()},'actual':{k:v.record() for k,v in actual.items()},'checks':checks}
(out/'ACTUAL_PHYSICAL_BOUNDS.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
if not all(checks.values()):raise SystemExit(2)
