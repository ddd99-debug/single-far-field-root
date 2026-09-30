"""Exact checks of A2 authored reach addendum and exact-step repair."""
from fractions import Fraction as F
from pathlib import Path
from decimal import Decimal
import json,hashlib
out=Path(__file__).resolve().parent
author=out.parent.parent/'tasks'/'A2'
names=['GEOMETRY.md','GEOMETRY_REACH_ADDENDUM.md','EXACT_STEPS.json','CERT_INPUTS.json']
hashes={name:hashlib.sha256((author/name).read_bytes()).hexdigest() for name in names}
steps=json.loads((author/'EXACT_STEPS.json').read_text(encoding='utf8'),parse_float=Decimal)
cert=json.loads((author/'CERT_INPUTS.json').read_text(encoding='utf8'),parse_float=Decimal)
exact=lambda x:F(str(x))
comparisons=[]
for rec in steps['rows']:
 old=list(map(exact,cert[rec['old_case']]['beta']));new=list(map(exact,cert[rec['new_case']]['beta']))
 eta=[F(int(n),int(d)) for n,d in rec['eta_numerator_denominator']]
 cost=F(*map(int,rec['linf_cost_numerator_denominator']))
 comparisons.append({'step':rec['step'],'eta_equals_endpoint_difference':eta==[a-b for a,b in zip(new,old)],'cost_equals_max_exact_eta':cost==max(map(abs,eta))})
weights=[F(1),F(2),F(4),F(7)]
second=[F(1),F(4),F(13),F(34)]
added_second=max(a/b for a,b in zip(second,weights))/100
Xsecond=F(64)+added_second+2*F('8.01')+F('7.81')
reach=4*F('5.79')**2/(88*10)
result={'scope':'Independent audit of authored repair; no reviewer-authored replacement proof',
 'input_hashes':hashes,'second_derivative_budget_upper':str(added_second),'X_second_upper':str(Xsecond),
 'X_second_less_88':Xsecond<88,'reach_lower_using_pi_squared_less_10':str(reach),
 'reach_strictly_greater_3_over20':reach>F(3,20),'exact_step_checks':comparisons}
(out/'geometry_repair_checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
print(json.dumps(result,indent=2))
