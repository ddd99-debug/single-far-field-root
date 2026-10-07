"""Exact coefficients for the smooth nonradiating surface-energy test."""
from fractions import Fraction as Q
from pathlib import Path
import json
# cot at integer odd multiples of pi/4: cot(pi/4)=cot(5pi/4)=1;
# cot(3pi/4)=cot(7pi/4)=-1.
def cot_quarter(n):
    assert n%2==1
    return Q(1 if n%4==1 else -1)
R_quarters=6
rows=[]
for a_quarters in (1,3):
    b_quarters=R_quarters-a_quarters
    coefficient=-4*(cot_quarter(a_quarters)+cot_quarter(b_quarters))
    rows.append({'ka_over_pi':str(Q(a_quarters,4)),
                 'k_R_minus_a_over_pi':str(Q(b_quarters,4)),
                 'energy_over_pi_k':str(coefficient)})
assert rows[0]['energy_over_pi_k']=='-8'
assert rows[1]['energy_over_pi_k']=='8'
out={'arithmetic':'exact Fraction and exact special-angle identities',
     'scope':'compact nonradiating smooth surface sources; not physical obstacle pairs',
     'fixed_outer_kR':'3*pi/2','cases':rows}
Path(__file__).with_name('exact_surface_energy_output.json').write_text(
    json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))

