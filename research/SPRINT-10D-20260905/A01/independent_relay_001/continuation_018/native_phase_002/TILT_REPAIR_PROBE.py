"""Actual diagnostic of endpoint-preserving dipole tilt. Not a no-range proof."""
from pathlib import Path
from decimal import Decimal as D,getcontext
import json,sys
sys.dont_write_bytecode=True
base=Path(__file__).resolve().parent
ns={'__file__':str(base/'certify_tail_core.py'),'__name__':'interval_definitions'}
exec(compile((base/'certify_tail_core.py').read_text().split('\nJ=64\n')[0],str(base/'certify_tail_core.py'),'exec'),ns)
R=ns['R']
ja,ya=ns['jy'](ns['a'],50)
diag=json.loads((base/'support_second_order/OUTPUT_EXTENDED.json').read_text())['sections'][-1]
rows=[]
for row in diag['self_phase_rows']:
    l=row['ell']
    if l<8 or l%2 or l>48:continue
    x=R(row['required_real_inner_coefficient'])
    # Coefficient of Im(c_z) in the leading explicit Hankel term at even l.
    coeff=ya[l]*(2*l+1)*((-1)**(l//2))
    quotient=x/coeff
    rows.append({'ell':l,'x_from_noncertified_N80':row['required_real_inner_coefficient'],
                 'explicit_tilt_hankel_coefficient_interval':coeff.ser(),
                 'ratio_x_over_explicit_tilt_coefficient_diagnostic':quotient.ser()})
out={'scope':'Noncertified N80 second-order diagnostic divided by rigorously enclosed exact radial tilt coefficient. No infinite-tail lower bound or no-range claim.',
     'exact_formula':'delta x_l=-Re[c_z(2l+1)(-i)^l h_l(a)]-2Re[c_z((l*l-1)G_l-(2l+1)H_(l+2))]',
     'rows':rows,'original_problem_solved':False}
(base/'TILT_REPAIR_OUTPUT.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
