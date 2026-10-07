"""Exact current-beta3 derivative error before endpoint certification finishes."""
from interval_support import *
d=json.loads((out/'REPAIR_RESPONSE.json').read_text(encoding='utf-8'))
w=json.loads((out/'REPAIR_WALL_CERTIFICATE.json').read_text(encoding='utf-8'))['records']
n=json.loads((out/'REPAIR_NORM_CERTIFICATE.json').read_text(encoding='utf-8'))
old=json.loads((out.parent/'CURRENT_WALL_CERTIFICATE.json').read_text(encoding='utf-8'))['records'][2:]
assert len(w)>=2 and all(r['mode']=='derivative' for r in w[:2])
def read_i(r):return I(int(r['lo_num']),int(r['hi_num']),True)
def upper(r):return I(0,int(r['hi_num']),True)
E0=512*sum((I.rat(40,29)*upper(r['sup_dmu'])+8*upper(r['sup_value']) for r in old),I())
EA=I()
for side in range(2):
 H=max(abs(Fraction(v)) for v in d['eta_rational'][side*9:(side+1)*9])
 EA=EA+8192*(upper(w[side]['sup_value'])+dec(str(H))*(I.rat(45,29)*upper(old[side]['sup_dmu'])+7*upper(old[side]['sup_value'])))
bn=read_i(n['current_norm']);wn=read_i(n['derivative_trial_norm']);sn=read_i(n['selected_half_J_slope_trial'])
pe=E0*wn+(bn+E0)*EA
jp=2*sn.enlarge(pe)
result={'scope':'Actual current beta3 derivative for prescribed repair only; endpoint is not a premise','E0':E0.record(),'EA':EA.record(),'actual_J_prime':jp.record(),'check_minus19_to_minus18_5':jp.l>I(-19).h and jp.h<dec('-18.5').l}
(out/'CURRENT_REPAIR_DERIVATIVE_BOUNDS.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
assert result['check_minus19_to_minus18_5']
