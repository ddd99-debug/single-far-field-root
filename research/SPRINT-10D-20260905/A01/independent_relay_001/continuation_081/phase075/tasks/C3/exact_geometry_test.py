"""Rational part of the wavy-torus hostile test; symbolic identities are in the proof."""
from fractions import Fraction
from pathlib import Path
import json
a,R=3,6
assert Fraction(2*a,3)>0 and Fraction(4*a,3)<R
tau_prime_over_pi=Fraction(-R,6*(R+a)**3)
assert tau_prime_over_pi==Fraction(-1,729)
delta_at_zero=Fraction(0)
assert delta_at_zero==0 and tau_prime_over_pi!=0
out={
 'a':a,'R':R,'epsilon':'pi/2',
 'exact_tube_radius_bounds':['2','4'],
 'contact':'3 theta+(pi/2) cos phi=pi/2',
 'theta_on_contact':'pi*(1-cos(phi))/6',
 'tau_at_phi0':'0',
 'tau_arclength_derivative_at_phi0':'-pi/729',
 'delta_at_phi0':'0, by exact reflection exchanging the two normal axes and walls',
 'old_phase069_B2_required':'delta must have exact order zero when tau has order one',
 'diagnostic':'Requirement fails exactly; rational arithmetic does not independently verify the old physical theorem.',
 'scope':'New explicit geometry, old theorem application; original target unresolved'
}
Path('tasks/C3/EXACT_GEOMETRY_TEST.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
