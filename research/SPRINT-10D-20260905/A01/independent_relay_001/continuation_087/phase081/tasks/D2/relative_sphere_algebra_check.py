"""Exact scalar calibration, not an original plane-wave pair computation."""
from fractions import Fraction as Q
import json

def div_i(z):
    a,b=z
    return b,-a

cases=[]
for delta,z,expected in [
    ('pi/4',(Q(0),Q(-1)),(Q(-1),Q(1))),
    ('3pi/4',(Q(0),Q(1)),(Q(1),Q(1))),
    ('pi',(Q(1),Q(0)),(Q(0),Q(0)))]:
    # z=exp(-2i delta), cK=(z-1)/i.
    cK=div_i((z[0]-1,z[1]))
    assert cK==expected
    cases.append({'kt':delta,'relative_S':[str(t) for t in z],
                  'cK':[str(t) for t in cK], 'exact_check':True})

# 4pi from volume element times 4pi from normalized incident density,
# times integral_0^(pi/k) sin^2(ks) ds = pi/(2k).
mass_coefficient=Q(4)*Q(4)*Q(1,2)
assert mass_coefficient==8
print(json.dumps({'status':'EXACT_ALGEBRA',
    'scope':'actual nested balls, normalized constant Herglotz channel; not original plane',
    'cases':cases,
    'resonance_L2_mass_times_k3_over_pi3':str(mass_coefficient),
    'resonance_bi_mass':'8*pi^3*(1+k^2)/k^3',
    'finite_mode_data_matching_claim':False},indent=2))
