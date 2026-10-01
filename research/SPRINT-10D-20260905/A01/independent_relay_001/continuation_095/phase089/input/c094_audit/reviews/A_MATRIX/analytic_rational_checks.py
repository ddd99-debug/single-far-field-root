"""Exact rational inequalities completing the analytic tail constants."""
from fractions import Fraction as F
from pathlib import Path
import json

root=Path(__file__).resolve().parent
cert=json.loads((root/'INDEPENDENT_CERTIFICATE.json').read_text())

def odd(n):
    result=1
    for j in range(1,n+1,2): result*=j
    return result

t=F(4*7**65,odd(65)*odd(63))
rho=F(1,10**18)
correction=(1+t*t)**2/(1-t*t)**2
checks={
    'regular_absolute_series_upper':1/(1-F(49,134)),
    'R_step_loss_upper':F(49,1)/(65*63*F(97,100)),
    'all_future_normalized_y_loss_upper':F(49,1)/(2*F(97,100)*63),
    't32':t,
    'ei_over_er_upper':2*t/(1-t*t),
    'er_successive_ratio_lower':F(1,10)*F(97,100)/correction,
    'er_successive_ratio_upper':F(101,1000)/F(97,100)*correction,
    'er_normalized_lower':F(1,4)*(1-t*t)/(1+t*t),
    'E_normalized_modulus_squared_upper':16*(1+t*t),
    'D_normalized_lower':F(1,10)*8*F(1,5)*F(5,16)*(1-F(1001,1000)*rho),
    'forcing_constant_upper':F(5928,100)/(F(49,1000)*F(1,10)),
    'G_successive_ratio_at35':F(70,71),
    'rho_over_G_successive_ratio_at32':F(49,70*67)
}
assert checks['regular_absolute_series_upper']<2
assert checks['R_step_loss_upper']<F(3,100)
assert checks['all_future_normalized_y_loss_upper']<F(1,2)
assert t<F(4169,10**38)
assert checks['ei_over_er_upper']<rho and checks['ei_over_er_upper']<4*t
assert checks['er_successive_ratio_lower']>F(96,1000)
assert checks['er_successive_ratio_upper']<F(105,1000)
assert checks['er_normalized_lower']>F(1,5)
assert checks['E_normalized_modulus_squared_upper']<36
assert checks['D_normalized_lower']>F(49,1000)
assert checks['forcing_constant_upper']<20000
assert checks['G_successive_ratio_at35']<1
assert checks['rho_over_G_successive_ratio_at32']<1
assert F(cert['gamma'][1])<-2
assert F(cert['preconditioners'][0]['contraction_upper'])<F(351069,1000000)
assert F(cert['preconditioners'][0]['P_norm_upper'])<F(5623,1000)
assert F(cert['endpoints'][0]['determinant'][0])>111320
assert F(cert['endpoints'][0]['determinant'][1])<111322
assert F(cert['endpoints'][1]['determinant'][0])>53365
assert F(cert['endpoints'][1]['determinant'][1])<53367
assert F(cert['endpoints'][2]['determinant'][0])>-41184
assert F(cert['endpoints'][2]['determinant'][1])<-41181
output={
    'scope':'Finite exact rational inequalities in the analytic all-degree induction; not another full inverse check',
    'all_assertions_satisfied':True,
    'checks':{key:[str(value.numerator),str(value.denominator)] for key,value in checks.items()},
    'all_n_leading_M_bound_polynomial':'8(n+1)(n+2)(n+3)-(2n+1)(2n+3)(2n+5)=12n^2+42n+33>0 for n>=0',
    'all_n_rho_over_G_ratio':'49/[70(2n+3)] tends to zero',
    'additional_full_inverse_checks':0
}
(root/'ANALYTIC_RATIONAL_CHECKS.json').write_text(json.dumps(output,indent=2)+'\n',encoding='utf-8')
print('All exact rational analytic-tail inequalities satisfied.')
