"""Exact rational tests of the scalar transverse-fiber algebra only.
These are not physical scattering computations or obstacle constructions.
"""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json

cases=0; points=0
for qr,qi,br,bi in product(range(-2,3),repeat=4):
    det=Q(qi*br-qr*bi)
    if not det: continue
    # A=[q,-b], determinant=-Im(b conjugate(q)).
    assert det==-Q(bi*qr-br*qi)
    inv=((Q(-bi)/det,Q(br)/det),(Q(-qi)/det,Q(qr)/det))
    norm1=max(abs(inv[0][0])+abs(inv[1][0]),abs(inv[0][1])+abs(inv[1][1]))
    kappa=Q(1)/(2*norm1)
    for s,a in product((Q(-1),Q(-1,2),Q(0),Q(1,2),Q(1)),repeat=2):
        fr=qr*s-br*a; fi=qi*s-bi*a
        assert fr*fr+fi*fi>=kappa*kappa*(abs(s)+abs(a))**2
        points+=1
    cases+=1

# Exact hostile reduced models (not asserted Helmholtz fields).
degenerate=[{'a':str(a),'s':str(a),'F_s_minus_a':str(a-a)} for a in (Q(1,2),Q(1,10),Q(1,100))]
two_controls=[{'a':str(a),'s':'0','t':str(a),'real':'0','imaginary':str(-a+a)} for a in (Q(1,2),Q(1,10),Q(1,100))]
result={'classification':'EXACT_AUXILIARY_LOCAL_ALGEBRA',
        'nonzero_determinant_cases':cases,'rational_test_points':points,
        'determinant_sign_verified':True,'inverse_norm_coercivity_verified':True,
        'zero_transverse_coefficient_countertest':degenerate,
        'second_old_control_countertest':two_controls,
        'physical_counterpair':False,'original_problem_solved':False}
Path(__file__).with_name('LOCAL_PHASE_exact_test.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
