"""Re-execute the embedded directed radial checks without historical paths."""
from pathlib import Path
import json

here = Path(__file__).resolve().parent
scope = {}
source = (here / 'embedded_radial_definitions.py').read_text(encoding='utf-8')
exec(compile(source, 'candidate_001_embedded_radial_definitions', 'exec'), scope)
a, b, jy = scope['a'], scope['b'], scope['jy']
ja, ya = jy(a, 6)
jb, yb = jy(b, 6)
values = {}
for ell in (1, 2, 4, 5, 6):
    phi = jb[ell] * ya[ell] - yb[ell] * ja[ell]
    assert not phi.lo <= 0 <= phi.hi
    values[str(ell)] = phi.out()
upper = scope['UP'].multiply(b.hi, b.hi)
assert upper < scope['D'](49)
out = {'status': 'passed', 'phi_l_b': values, 'b_squared_upper': str(upper),
       'scope': 'Directed interval evaluation for the five finite extra-resonance candidates; all ell >= 7 require the proof energy argument.'}
(here / 'RADIAL_RERUN.json').write_text(json.dumps(out, indent=2) + '\n', encoding='utf-8')
print(json.dumps(out))
