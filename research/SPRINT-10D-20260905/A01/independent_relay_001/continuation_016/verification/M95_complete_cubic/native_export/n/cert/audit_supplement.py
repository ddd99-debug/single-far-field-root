from pathlib import Path
from fractions import Fraction as F
from math import factorial
import hashlib
import json
import runpy

base = Path(__file__).resolve().parent
code = base / 'root/results/relay001/continuation_016_quadratic_continue/certify_blocks.py'
assert hashlib.sha256(code.read_bytes()).hexdigest() == 'a2be3d3d92ab4ca24a957beed23229958e3d090ffbd5db90b33a8f578d32d4ae'
ns = runpy.run_path(str(code), run_name='certificate_audit_import')
I, Z, Q = ns['I'], ns['Z'], ns['Q']
a, sa = ns['root_interval']('4.4934094579090641753078809272803220822155838722900408028958239619269503')
b, sb = ns['root_interval']('7.7252518369377071641950689330629866263781593046107911866493282167296450')
ja, ya, ha = ns['bessel'](a, 133)
jb, yb, hb = ns['bessel'](b, 133)
q = [hb[j]/ha[j] for j in range(134)]
ds = [q[j+2].conj()-q[j].conj() for j in range(132)]
drecords = []
for j, d in enumerate(ds):
    denominator = d.r*d.r + d.i*d.i
    assert denominator.lo > 0
    drecords.append({'degree': j, 'd_rectangle': d.out(),
                     'interval_squared_modulus': denominator.out(),
                     'strictly_positive_lower_endpoint': True})
pivots = []
for mode in ['02','13','24','35']:
    cert = json.loads((base / ('root/logs/relay001/continuation_016_quadratic_continue/block_'+mode+'_certificate.json')).read_bytes())
    top = 0
    for parity in cert['blocks']:
        for degree, pair in zip(parity['degrees'], parity['pivots']):
            r, i = [I(*map(int, p), raw=True) for p in pair]
            den = r*r+i*i
            assert den.lo > 0
            pivots.append({'block':mode, 'degree':degree, 'parity':parity['parity'],
                           'squared_modulus_lower_numerator':str(den.lo)})
        top = max(top, *map(int, parity['inverse_row_bound_numerators']))
    assert top == int(cert['computed_inverse_bound_numerator'])

# Exact arctangent alternating-series enclosure, independent of source sincos.
def atan_interval(x, n=12):
    value = sum((-1)**k*x**(2*k+1)/F(2*k+1) for k in range(n))
    nxt = (-1)**n*x**(2*n+1)/F(2*n+1)
    return min(value,value+nxt), max(value,value+nxt)
al, au = atan_interval(F(1,5))
bl, bu = atan_interval(F(1,239))
pil, piu = 16*al-4*bu, 16*au-4*bl
assert F(31,10)<pil<piu<F(22,7)
assert piu < F(a.lo,Q) < F(a.hi,Q) < F(3,2)*pil
assert 2*piu < F(b.lo,Q) < F(b.hi,Q) < F(5,2)*pil
# Verify the rational tangent identity underlying the Machin enclosure.
tan_double = lambda t: 2*t/(1-t*t)
tan_four_a = tan_double(tan_double(F(1,5)))
assert (tan_four_a-F(1,239))/(1+tan_four_a/F(239)) == 1

ratios = {'sine_first_omitted_to_last_retained': F(64,362*363),
          'cosine_first_omitted_to_last_retained': F(64,361*362),
          'bessel_worst_first_omitted_to_last_retained': F(64,362*363)}
assert all(v<F(1,2) for v in ratios.values())
exp_two_thirds_upper = sum(F(2,3)**n/F(factorial(n)) for n in range(4)) + F(2,3)**4/F(24)/(1-F(2,15))
assert exp_two_thirds_upper<2
assert F(64,130)+F(81,512)<F(2,3)
assert F(9,25)*2 == F(18,25) < F(3,4)
E128=F(2*8**257, ns['doublefact'](255)*ns['doublefact'](257))
assert F(64,257*259)<F(1,1000)
# At n=130 tail-row bound is 64*(n+6)*E[n-2], and thereafter
# its successive ratio is <=(137/136)/1000<1.
assert F(137,136)*F(1,1000)<1
assert 64*136 < 10**5
# Last two finite head rows have upper couplings t_128, t_129;
# ||t_j||_1 <= 8*(j+6)*E[j+2] <= 8*135*E128 for these j.
assert 8*135 < 10**5
assert 10**5*E128 < F(1,10**100)
assert 4*134*E128 < F(1,10**100)
result = {'scope': 'Supplementary exact denominator, pivot and rational-bound audit; no global verdict',
          'arithmetic_scale':str(Q), 'd_nonzero_checks':drecords,
          'pivot_positivity_checks':pivots,
          'tail_rational':[str((10**5*E128).numerator), str((10**5*E128).denominator)],
          'taylor_ratios':{k:str(v) for k,v in ratios.items()},
          'machin_pi_interval':[str(pil),str(piu)],
          'both_root_intervals_in_designated_tangent_branches':True,
          'exp_two_thirds_upper_exact':str(exp_two_thirds_upper),
          'tail_row_maximum_coefficient':64*136,
          'head_coupling_maximum_coefficient':8*135,
          'strict_tail_bound':True}
(base/'supplemental_exact_checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'all_132_d_denominators_strictly_positive': True,
                  'pivot_count': len(pivots), 'all_pivots_strictly_positive': True,
                  'root_branch_checks': True, 'taylor_remainder_checks': True,
                  'tail_bound': True}, indent=2))
