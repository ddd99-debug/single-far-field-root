from pathlib import Path
import json

folder = Path(__file__).resolve().parent
prefix = (folder / 'base_cert.py').read_text(encoding='utf-8').split('L=32;N=200;lim=N+18', 1)[0]
ns = {}
exec(compile(prefix, 'supplied_radial_definitions', 'exec'), ns)
a, b, jy = ns['a'], ns['b'], ns['jy']
ja, ya = jy(a, 6)
jb, yb = jy(b, 6)
values = {}
for degree in [1, 2, 4, 5, 6]:
    value = jb[degree] * ya[degree] - yb[degree] * ja[degree]
    assert not value.lo <= 0 <= value.hi
    values[str(degree)] = value.out()
assert ns['UP'].multiply(b.hi, b.hi) < ns['D'](49)
payload = {
    'scope': 'Independent replay of five extra-resonance exclusions using the complete supplied radial definitions; the analytical l>=7 argument is checked separately.',
    'phi_l_b': values,
    'b_squared_upper': str(ns['UP'].multiply(b.hi, b.hi)),
}
(folder / 'RADIAL.json').write_text(json.dumps(payload, indent=2) + '\n', encoding='utf-8')
print(json.dumps(payload))
